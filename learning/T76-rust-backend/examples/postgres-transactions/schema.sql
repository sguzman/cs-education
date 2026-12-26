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
