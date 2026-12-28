**[Victorian reading edition](README.md) / 05 · Entry 6 of 26**

**[← Previous](04-domain-boundaries.md) · [Index](README.md) · [Next →](06-reliability.md)**

# 05 · Of transactions and the contention of writers

It is possible for two clerks, each having made a perfectly truthful observation, to enter upon the register a palpable contradiction. At the instant of looking, each has reported the truth. Should both then enter a reservation, the register itself will bear witness to a contradiction. The remedy must reach the place where all writers meet.

## A constraint upon the record

The first SQL paper defines a unique, non-null seat column. PostgreSQL coordinates conflicting inserts so that two rows with the same key cannot both commit. If one transaction has not yet finished, another may wait. A commit by the first can produce a conflict for the second, while a rollback may allow the second to proceed.

A real theatre has more than one performance. The key must then include the event as well as the seat, and the schema must express the intended meaning of canceled reservations. A process-local mutex protects only the callers sharing it. Administrative scripts and other service instances are outside that protection.

## Transactions and guarded changes

A transaction groups changes that commit or roll back together. If a reservation and its inventory count must agree, both belong in the same transaction. Isolation determines what concurrent statements can observe and which histories may succeed.

Under PostgreSQL Read Committed, a plain query sees data committed before that statement began, together with its own transaction's changes. A later query may see a newer state. Two transactions which separately read a quota and then insert usage can therefore both act on an obsolete decision.

The second SQL paper puts the condition used < capacity into the update itself. If the row is returned, the transaction may insert the associated usage record. If no row is returned, the account may be absent or its quota exhausted. The application must distinguish those cases if its contract requires it. All writers must preserve the assumptions about the quota row.

Serializable isolation offers another approach. PostgreSQL may abort a transaction whose concurrent history cannot be reconciled with a serial execution. The application retries the whole transaction, including its reads, within a bounded policy. An external side effect performed before the abort may already have happened.

## A name for the logical request

A unique idempotency key can identify a request across retries. Its scope should include the relevant caller and operation. The service records the request's meaning and outcome with the business change in one transaction. A matching retry can then recover the result, while a different payload under the same key must be rejected.

The key itself can be contested by concurrent requests. A read followed by an unprotected insert repeats the clerks' original mistake. A uniqueness constraint and a defined conflict path are needed for the key as well. Retention sets the period during which the service can recognize a retry. No local transaction can by itself make an independent provider's action atomic.

## The constraint as a witness

The first SQL paper uses a unique, non-null seat. The non-null requirement matters because the ordinary uniqueness behavior of PostgreSQL allows multiple null values. For a theatre with several events, the intended key would ordinarily include the event. If canceled reservations remain in the table, decide whether uniqueness applies to all rows or only to active ones. A partial unique index may express the latter rule, subject to the precise schema and database behavior.

Let transaction A insert the contested key and remain open. Transaction B's insertion may wait for A's outcome. If A commits, B encounters the uniqueness conflict. If A rolls back, B may proceed. A test should exercise both outcomes and impose a deadline so that an abandoned transaction cannot hang the suite.

## The guarded counter

The second paper places the quota condition in the update. Suppose capacity is two and used is one. Two callers attempt the update. A successful update returns the new value, and the associated usage entry belongs in the same transaction. The competing update must satisfy the condition against the row version it is permitted to update. A returned row is the witness of success. If no row is returned, its absence must be interpreted according to the contract of the application.

The argument assumes the counter is initialized correctly and every relevant writer follows the rule. An administrative update which bypasses it can break the invariant. Where the invariant spans a set of rows or a predicate, a single guarded row may be insufficient. Choose constraints, explicit locking or serializable transactions according to the rule, and test the competing histories.

## Working papers

The first paper places uniqueness in the schema. The second puts the quota test in the update itself.

```sql
CREATE TABLE reservations (
    reservation_id bigint GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    seat text NOT NULL UNIQUE
);
```

```sql
UPDATE quotas
SET used = used + 1
WHERE account_id = $1 AND used < capacity
RETURNING used;
```

## Authorities and related examples

- [PostgreSQL's transaction tutorial](https://www.postgresql.org/docs/current/tutorial-transactions.html)
- [constraints](https://www.postgresql.org/docs/current/ddl-constraints.html)
- [isolation documentation](https://www.postgresql.org/docs/current/transaction-iso.html)
- [Contemporary edition of this chapter](../T76-rust-backend/05-data-correctness.md)

---

**[← Previous](04-domain-boundaries.md) · [Index](README.md) · [Next →](06-reliability.md)**
