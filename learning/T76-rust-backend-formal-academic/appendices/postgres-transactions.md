# PostgreSQL transaction lab

> Reference record from the original track. Dates, measurements and verification claims below refer to that record.

This lab gives a concrete database counterpart to the in-memory [reservation lab](reservation-lab.md). It accompanies [transactions and isolation](../16-isolation-transactions.md), the [reservation-service case](../08-reservation-service.md) and [durable work](../21-durable-work.md).

The [schema](../../T76-rust-backend/examples/postgres-transactions/schema.sql) has a seat uniqueness constraint, a scoped idempotency-result key, and an outbox row. The [check program](../../T76-rust-backend/examples/postgres-transactions/check.py) connects to a PostgreSQL server using `psql` and exercises two cases:

1. A reservation, result and outbox row are inserted in one transaction. Rollback leaves none of the three; commit leaves all three. A duplicate idempotency key is rejected. PostgreSQL sequences are not rolled back, so the test does not assume identity values are consecutive.
2. Transaction A inserts a seat and remains open. A second connection attempts the same seat; the test observes it waiting for a lock before A commits, then checks that B receives unique-violation SQLSTATE `23505` and exactly A's reservation remains.
3. The `reserve_once` teaching function stores an account-scoped key and request fields. Tests cover replay of the same result, a changed request under the same key, another account reusing the key, a competing seat, and rollback before a retry. Another test holds an uncommitted claim and observes a concurrent duplicate wait, then return the same result after commit. A second concurrent test rolls the first claim back and observes the waiting request take ownership and commit.

The sleep in A deliberately holds the transaction open. The harness waits for PostgreSQL to report A sleeping and B waiting on a lock; it does not assume an arbitrary client-side delay alone guarantees overlap. It is a controlled example of one observed ordering, not proof of all schedules.

## Run with an isolated PostgreSQL instance

You need `psql`, Python 3, and a **disposable test database**. The connected user must be allowed to create schemas and view its own sessions in `pg_stat_activity`. Configure the usual PostgreSQL client variables (`PGHOST`, `PGPORT`, `PGUSER`, `PGDATABASE`, and a password supplied through a suitable local mechanism), then run:

```sh
python3 learning/T76-rust-backend/examples/postgres-transactions/check.py
```

The program creates a randomly named `t76_lab_…` schema, runs the examples within it, and drops that same generated schema afterward. It does not drop the database or alter existing schemas. If the process is interrupted abruptly, its test schema may remain and need cleanup in the disposable database. Never point it at a database whose owner has not authorized test schema creation and removal.

The `reserve_once` function illustrates an atomic, account-scoped **local** idempotency operation at PostgreSQL read-committed isolation. It compares the supplied event and seat directly, stores a successful or seat-conflict outcome, and keeps claim, reservation and outbox writes in one transaction. A repeated conflict remains a conflict even if the seat later becomes available; use a new logical operation and key when appropriate. The caller commits or rolls back the enclosing transaction. The caller must authorize the account, validate and normalize input, define key retention, handle retries for serialization or connection failures, and protect the function from direct untrusted use. This is a teaching implementation, not a complete HTTP or production protocol. The outbox row illustrates a local transaction boundary; it does not implement external delivery. No broker, delivery, consumer deduplication, HTTP service, failover, load benchmark or production deployment is exercised. The lab uses explicit test credentials only in its isolated GitHub Actions service; it does not store real credentials.
