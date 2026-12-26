# PostgreSQL transaction lab

This lab gives a concrete database counterpart to the in-memory [reservation lab](../reservation-lab/README.md). It accompanies [transactions and isolation](../../16-isolation-transactions.md), the [reservation-service case](../../08-reservation-service.md) and [durable work](../../21-durable-work.md).

The [schema](schema.sql) has a seat uniqueness constraint, a scoped idempotency-result key, and an outbox row. The [check program](check.py) connects to a PostgreSQL server using `psql` and exercises two cases:

1. A reservation, result and outbox row are inserted in one transaction. Rollback leaves none of the three; commit leaves all three. A duplicate idempotency key is rejected. PostgreSQL sequences are not rolled back, so the test does not assume identity values are consecutive.
2. Transaction A inserts a seat and remains open. A second connection attempts the same seat; the test observes it waiting for a lock before A commits, then checks that B receives unique-violation SQLSTATE `23505` and exactly A's reservation remains.

The sleep in A deliberately holds the transaction open. The harness waits for PostgreSQL to report A sleeping and B waiting on a lock; it does not assume an arbitrary client-side delay alone guarantees overlap. It is a controlled example of one observed ordering, not proof of all schedules.

## Run with an isolated PostgreSQL instance

You need `psql`, Python 3, and a **disposable test database**. The connected user must be allowed to create schemas and view its own sessions in `pg_stat_activity`. Configure the usual PostgreSQL client variables (`PGHOST`, `PGPORT`, `PGUSER`, `PGDATABASE`, and a password supplied through a suitable local mechanism), then run:

```sh
python3 learning/T76-rust-backend/examples/postgres-transactions/check.py
```

The program creates a randomly named `t76_lab_…` schema, runs the examples within it, and drops that same generated schema afterward. It does not drop the database or alter existing schemas. If the process is interrupted abruptly, its test schema may remain and need cleanup in the disposable database. Never point it at a database whose owner has not authorized test schema creation and removal.

The example stores a request key and input field, but it is **not a full idempotency implementation**: it omits canonicalization, authorization, expiry and concurrent-key coordination. The outbox row illustrates a local transaction boundary. No broker, delivery, consumer deduplication, HTTP service, failover, load benchmark or production deployment is exercised. The lab uses explicit test credentials only in its isolated GitHub Actions service; it does not store real credentials.
