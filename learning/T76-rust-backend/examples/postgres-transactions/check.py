#!/usr/bin/env python3
"""Exercise concrete PostgreSQL transactions in a disposable, isolated schema.

Uses psql and PGHOST/PGPORT/PGUSER/PGDATABASE/PGPASSWORD from the environment.
The connected user must be able to create schemas and inspect its own sessions.
No database or pre-existing schema is dropped. Tests create and drop only a
randomly named t76_lab_<hex> schema after validating that generated name.
"""
from __future__ import annotations

import os
import re
import subprocess
import time
import unittest
import uuid
from pathlib import Path

HERE = Path(__file__).resolve().parent
SCHEMA = "t76_lab_" + uuid.uuid4().hex
assert re.fullmatch(r"t76_lab_[0-9a-f]{32}", SCHEMA)


def env_for(app="t76_lab"):
    env = os.environ.copy()
    env["PGAPPNAME"] = app
    env["PGOPTIONS"] = f"-c search_path={SCHEMA},public"
    return env


def psql(sql, *, app="t76_lab", check=True, timeout=15):
    result = subprocess.run(
        ["psql", "-X", "-qAt", "-v", "ON_ERROR_STOP=1", "-v", "VERBOSITY=verbose", "-c", sql],
        env=env_for(app), text=True, capture_output=True, timeout=timeout,
    )
    if check and result.returncode:
        raise AssertionError(f"psql failed ({result.returncode}): {result.stderr}")
    return result


def spawn(sql, app):
    return subprocess.Popen(
        ["psql", "-X", "-qAt", "-v", "ON_ERROR_STOP=1", "-v", "VERBOSITY=verbose", "-c", sql],
        env=env_for(app), text=True, stdout=subprocess.PIPE, stderr=subprocess.PIPE,
    )


def wait_for(predicate, description, timeout=5):
    deadline = time.monotonic() + timeout
    while time.monotonic() < deadline:
        if predicate():
            return
        time.sleep(0.05)
    raise AssertionError(f"timed out waiting for {description}")


class TransactionChecks(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        isolation = psql("SHOW default_transaction_isolation").stdout.strip()
        if isolation != "read committed":
            raise RuntimeError(f"lab requires default read committed isolation, got {isolation!r}")
        psql(f"CREATE SCHEMA {SCHEMA}")
        try:
            psql((HERE / "schema.sql").read_text(encoding="utf-8"))
        except Exception:
            psql(f"DROP SCHEMA {SCHEMA} CASCADE")
            raise

    @classmethod
    def tearDownClass(cls):
        psql(f"DROP SCHEMA {SCHEMA} CASCADE")

    def setUp(self):
        psql("TRUNCATE outbox, idempotency_results, idempotency_claims, reservations RESTART IDENTITY")

    def test_commit_and_rollback_apply_to_all_three_rows(self):
        # Each CTE returns the inserted reservation's id for both dependent rows.
        insert = """
            WITH r AS (
                INSERT INTO reservations (event_id, seat, account_id)
                VALUES (42, 'A7', 10) RETURNING id
            ), i AS (
                INSERT INTO idempotency_results (account_id, request_key, request_seat, reservation_id)
                SELECT 10, 'key-1', 'A7', id FROM r RETURNING reservation_id
            )
            INSERT INTO outbox (event_id, reservation_id)
            SELECT 'event-1', reservation_id FROM i;
        """
        counts = "SELECT (SELECT count(*) FROM reservations) || ',' || (SELECT count(*) FROM idempotency_results) || ',' || (SELECT count(*) FROM outbox)"
        psql("BEGIN; " + insert + " ROLLBACK;")
        self.assertEqual(psql(counts).stdout.strip(), "0,0,0")
        psql("BEGIN; " + insert + " COMMIT;")
        self.assertEqual(psql(counts).stdout.strip(), "1,1,1")
        result = psql("SELECT i.request_seat || ',' || r.seat FROM idempotency_results i JOIN reservations r ON r.id=i.reservation_id WHERE i.account_id=10 AND i.request_key='key-1'").stdout.strip()
        self.assertEqual(result, "A7,A7")
        # The database constraint rejects a duplicate key; it does not implement
        # canonicalization, payload comparison, expiry, or an HTTP retry policy.
        dup = psql("INSERT INTO idempotency_results SELECT 10, 'key-1', 'B2', id FROM reservations", check=False)
        self.assertNotEqual(dup.returncode, 0)
        self.assertIn("23505", dup.stderr)
        self.assertEqual(psql(counts).stdout.strip(), "1,1,1")

    def test_idempotent_replay_mismatch_conflict_and_account_scope(self):
        first = psql("SELECT result || ',' || reserved_id FROM reserve_once(10,'key-1',42,'A7')").stdout.strip()
        self.assertRegex(first, r"^reserved,[0-9]+$")
        replay = psql("SELECT result || ',' || reserved_id FROM reserve_once(10,'key-1',42,'A7')").stdout.strip()
        self.assertEqual(replay, first)
        mismatch = psql("SELECT result FROM reserve_once(10,'key-1',42,'B2')").stdout.strip()
        self.assertEqual(mismatch, "key_mismatch")
        scoped = psql("SELECT result FROM reserve_once(11,'key-1',42,'B2')").stdout.strip()
        self.assertEqual(scoped, "reserved")
        conflict = psql("SELECT result FROM reserve_once(11,'key-2',42,'A7')").stdout.strip()
        self.assertEqual(conflict, "seat_taken")
        self.assertEqual(psql("SELECT result FROM reserve_once(11,'key-2',42,'A7')").stdout.strip(), "seat_taken")
        counts = psql("SELECT (SELECT count(*) FROM reservations) || ',' || (SELECT count(*) FROM idempotency_claims) || ',' || (SELECT count(*) FROM outbox)").stdout.strip()
        self.assertEqual(counts, "2,3,2")

    def test_rolled_back_claim_can_be_retried(self):
        psql("BEGIN; SELECT * FROM reserve_once(10,'rollback-key',42,'C3'); ROLLBACK;")
        counts = "SELECT (SELECT count(*) FROM reservations) || ',' || (SELECT count(*) FROM idempotency_claims) || ',' || (SELECT count(*) FROM outbox)"
        self.assertEqual(psql(counts).stdout.strip(), "0,0,0")
        self.assertEqual(psql("SELECT result FROM reserve_once(10,'rollback-key',42,'C3')").stdout.strip(), "reserved")
        self.assertEqual(psql(counts).stdout.strip(), "1,1,1")

    def test_concurrent_same_key_replays_one_result(self):
        app_a, app_b = SCHEMA + "_key_a", SCHEMA + "_key_b"
        a = spawn("BEGIN; SELECT result || ',' || reserved_id FROM reserve_once(10,'same-key',42,'D4'); SELECT pg_sleep(8); COMMIT;", app_a)
        b = None
        try:
            wait_for(lambda: psql(f"SELECT count(*) FROM pg_stat_activity WHERE application_name='{app_a}' AND wait_event='PgSleep'").stdout.strip() == "1", "first request to hold the claim")
            b = spawn("SELECT result || ',' || reserved_id FROM reserve_once(10,'same-key',42,'D4');", app_b)
            wait_for(lambda: psql(f"SELECT count(*) FROM pg_stat_activity WHERE application_name='{app_b}' AND wait_event_type='Lock'").stdout.strip() == "1", "duplicate request to wait on the claim")
            aout, aerr = a.communicate(timeout=12)
            self.assertEqual(a.returncode, 0, aerr)
            bout, berr = b.communicate(timeout=12)
            self.assertEqual(b.returncode, 0, berr)
            self.assertRegex(aout.strip(), r"^reserved,[0-9]+$")
            self.assertEqual(bout.strip(), aout.strip())
            counts = psql("SELECT (SELECT count(*) FROM reservations) || ',' || (SELECT count(*) FROM idempotency_claims) || ',' || (SELECT count(*) FROM outbox)").stdout.strip()
            self.assertEqual(counts, "1,1,1")
        finally:
            for process in (a, b):
                if process is not None and process.poll() is None:
                    process.terminate()
                    process.communicate(timeout=5)

    def test_waiting_duplicate_proceeds_when_first_claim_rolls_back(self):
        app_a, app_b = SCHEMA + "_rollback_a", SCHEMA + "_rollback_b"
        a = spawn("BEGIN; SELECT result FROM reserve_once(10,'rollback-race',42,'E5'); SELECT pg_sleep(8); ROLLBACK;", app_a)
        b = None
        try:
            wait_for(lambda: psql(f"SELECT count(*) FROM pg_stat_activity WHERE application_name='{app_a}' AND wait_event='PgSleep'").stdout.strip() == "1", "first request to hold a claim")
            b = spawn("SELECT result FROM reserve_once(10,'rollback-race',42,'E5');", app_b)
            wait_for(lambda: psql(f"SELECT count(*) FROM pg_stat_activity WHERE application_name='{app_b}' AND wait_event_type='Lock'").stdout.strip() == "1", "duplicate request to wait for the first claim")
            _, aerr = a.communicate(timeout=12)
            self.assertEqual(a.returncode, 0, aerr)
            bout, berr = b.communicate(timeout=12)
            self.assertEqual(b.returncode, 0, berr)
            self.assertEqual(bout.strip(), "reserved")
            counts = psql("SELECT (SELECT count(*) FROM reservations) || ',' || (SELECT count(*) FROM idempotency_claims) || ',' || (SELECT count(*) FROM outbox)").stdout.strip()
            self.assertEqual(counts, "1,1,1")
        finally:
            for process in (a, b):
                if process is not None and process.poll() is None:
                    process.terminate()
                    process.communicate(timeout=5)

    def test_two_concurrent_inserts_one_conflicts_after_commit(self):
        app_a, app_b = SCHEMA + "_a", SCHEMA + "_b"
        a = spawn("BEGIN; INSERT INTO reservations (event_id,seat,account_id) VALUES (42,'A7',10); SELECT pg_sleep(8); COMMIT;", app_a)
        b = None
        try:
            def waiting_in_sleep():
                sql = f"SELECT count(*) FROM pg_stat_activity WHERE application_name='{app_a}' AND wait_event='PgSleep'"
                return psql(sql).stdout.strip() == "1"
            wait_for(waiting_in_sleep, "transaction A to hold the uncommitted insert")
            b = spawn("INSERT INTO reservations (event_id,seat,account_id) VALUES (42,'A7',11);", app_b)
            def waiting_for_lock():
                sql = f"SELECT count(*) FROM pg_stat_activity WHERE application_name='{app_b}' AND wait_event_type='Lock'"
                return psql(sql).stdout.strip() == "1"
            wait_for(waiting_for_lock, "transaction B to wait on A's conflicting insert")
            _, aerr = a.communicate(timeout=12)
            self.assertEqual(a.returncode, 0, aerr)
            _, berr = b.communicate(timeout=12)
            self.assertNotEqual(b.returncode, 0, "competing insert unexpectedly succeeded")
            self.assertIn("23505", berr)
            rows = psql("SELECT event_id || ',' || seat || ',' || account_id FROM reservations").stdout.strip()
            self.assertEqual(rows, "42,A7,10")
        finally:
            for process in (a, b):
                if process is not None and process.poll() is None:
                    process.terminate()
                    process.communicate(timeout=5)


if __name__ == "__main__":
    unittest.main(verbosity=2)
