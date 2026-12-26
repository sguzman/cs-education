-- Run only in the dedicated schema created by check.py.
CREATE TABLE reservations (
    id BIGINT GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    event_id BIGINT NOT NULL,
    seat TEXT NOT NULL,
    account_id BIGINT NOT NULL,
    CONSTRAINT one_reservation_per_seat UNIQUE (event_id, seat)
);

CREATE TABLE idempotency_results (
    account_id BIGINT NOT NULL,
    request_key TEXT NOT NULL,
    request_seat TEXT NOT NULL,
    reservation_id BIGINT NOT NULL REFERENCES reservations(id),
    PRIMARY KEY (account_id, request_key)
);

CREATE TABLE outbox (
    event_id TEXT PRIMARY KEY,
    reservation_id BIGINT NOT NULL REFERENCES reservations(id),
    delivered BOOLEAN NOT NULL DEFAULT FALSE
);

-- A separate teaching model for a retry-safe local operation. Calls and the
-- claim, reservation and outbox writes must share the caller's transaction.
CREATE TABLE idempotency_claims (
    account_id BIGINT NOT NULL,
    request_key TEXT NOT NULL,
    request_event BIGINT NOT NULL,
    request_seat TEXT NOT NULL,
    outcome TEXT NOT NULL CHECK (outcome IN ('pending', 'reserved', 'seat_taken')),
    reservation_id BIGINT REFERENCES reservations(id),
    PRIMARY KEY (account_id, request_key)
);

CREATE FUNCTION reserve_once(p_account BIGINT, p_key TEXT, p_event BIGINT, p_seat TEXT)
RETURNS TABLE(result TEXT, reserved_id BIGINT)
LANGUAGE plpgsql AS $$
DECLARE
    existing idempotency_claims%ROWTYPE;
    inserted_id BIGINT;
BEGIN
    IF p_account IS NULL OR p_account <= 0 OR p_key IS NULL OR p_key = ''
       OR p_event IS NULL OR p_event <= 0 OR p_seat IS NULL OR p_seat = '' THEN
        RAISE EXCEPTION 'invalid arguments' USING ERRCODE = '22023';
    END IF;

    INSERT INTO idempotency_claims(account_id, request_key, request_event, request_seat, outcome)
    VALUES (p_account, p_key, p_event, p_seat, 'pending')
    ON CONFLICT (account_id, request_key) DO NOTHING;

    IF FOUND THEN
        INSERT INTO reservations(event_id, seat, account_id)
        VALUES (p_event, p_seat, p_account)
        ON CONFLICT ON CONSTRAINT one_reservation_per_seat DO NOTHING
        RETURNING id INTO inserted_id;

        IF inserted_id IS NULL THEN
            UPDATE idempotency_claims SET outcome = 'seat_taken'
            WHERE account_id = p_account AND request_key = p_key;
            RETURN QUERY SELECT 'seat_taken'::TEXT, NULL::BIGINT;
        ELSE
            UPDATE idempotency_claims SET outcome = 'reserved', reservation_id = inserted_id
            WHERE account_id = p_account AND request_key = p_key;
            INSERT INTO outbox(event_id, reservation_id)
            VALUES ('reservation-' || inserted_id::TEXT, inserted_id);
            RETURN QUERY SELECT 'reserved'::TEXT, inserted_id;
        END IF;
    ELSE
        SELECT * INTO existing FROM idempotency_claims
        WHERE account_id = p_account AND request_key = p_key;
        IF NOT FOUND THEN
            RAISE EXCEPTION 'claim not visible; retry the transaction';
        END IF;
        IF existing.request_event IS DISTINCT FROM p_event
           OR existing.request_seat IS DISTINCT FROM p_seat THEN
            RETURN QUERY SELECT 'key_mismatch'::TEXT, NULL::BIGINT;
        ELSIF existing.outcome = 'pending' THEN
            RAISE EXCEPTION 'unexpected committed pending claim';
        ELSE
            RETURN QUERY SELECT existing.outcome, existing.reservation_id;
        END IF;
    END IF;
END;
$$;
