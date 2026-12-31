**[Rust backend architecture · Formal academic edition](README.md) / 05 · Transactions and concurrent writers / Entry 6 of 26**

**[← Previous](04-domain-boundaries.md) · [Index](README.md) · [Next →](06-reliability.md)**

---

# 05 · Transactions and concurrent writers

The validation of a request in memory does not preclude a subsequent race between writers in storage. Two workers may read the same state before either writes. A correct design identifies the invariant and places its enforcement where all relevant writers must obey it.

## The check-then-insert race

Suppose that two requests seek to reserve seat 12. Both query the database and see no reservation. Both then insert a row. Without a constraint or suitable coordination, both inserts may succeed. A mutex in one process does not prevent another process from performing the same sequence.

A unique constraint on the seat identifier can enforce one reservation per seat in a simple schema.

```sql
CREATE TABLE reservations (
    reservation_id bigint GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    seat text NOT NULL UNIQUE
);
```

The database checks uniqueness for concurrent writes. The application should handle the conflict as an expected outcome. If the domain permits canceled reservations or multiple events with the same seat number, the key or constraint must reflect that scope. For example, uniqueness might apply to an event and seat pair.

## Atomic changes

A transaction groups operations within a common boundary of commitment or rollback. If a reservation also changes an inventory count, both changes may need to occur in one transaction. Atomicity prevents a partial commit. Isolation determines which concurrent changes a transaction can observe and which interleavings can succeed.

PostgreSQL's default Read Committed isolation gives each statement a view of data committed before that statement began, with additional rules for concurrent updates. A transaction that reads a quota and later inserts a usage row can race with another transaction performing the same steps. Merely placing those statements in a transaction does not enforce the quota.

One approach is a guarded update of a single quota row.

```sql
UPDATE quotas
SET used = used + 1
WHERE account_id = $1 AND used < capacity
RETURNING used;
```

If the row exists and the update returns a value, the transaction can insert the associated usage record. If no row is returned, the caller must distinguish an exhausted quota from a missing account as needed. Both the update and usage insert belong in the same transaction. The schema and all writers must preserve the assumptions about the quota row.

Another approach is serializable isolation with retry handling. PostgreSQL can abort a transaction when concurrent execution cannot be reconciled with a serial order. The application must retry the entire transaction where appropriate, with a bounded policy. External side effects inside a retryable transaction require special care.

## What happens when the insert conflicts

A unique constraint on the seat key prevents concurrent inserts from both committing the same key. One may wait for the other transaction to finish. If the first commits, the second encounters a conflict. If the first rolls back, the second may proceed. The application maps the outcome to the domain contract.

PostgreSQL also supports conflict-handling syntax for inserts. Its precise effect depends on whether the statement does nothing or updates an existing row. An update on conflict is appropriate only when updating the existing record is a valid domain action. Blindly replacing another reservation would violate the intended rule even though the uniqueness constraint remains satisfied.

## Idempotency and stored results

A unique request key may identify the same logical operation across successive attempts. The service should associate the key with the request's meaning and durable outcome. If two requests use the same key with different payloads, silently returning the first result hides an error. If the key is stored only after the business write, a crash between those steps can permit a duplicate.

Where possible, record the key, the business change and the result in the same transaction. A real implementation must also define key scope, retention and behavior when another request is still processing the same key. These choices determine how long a retry remains safe.

[PostgreSQL's transaction tutorial](https://www.postgresql.org/docs/current/tutorial-transactions.html), [constraints](https://www.postgresql.org/docs/current/ddl-constraints.html) and [isolation documentation](https://www.postgresql.org/docs/current/transaction-iso.html) describe the underlying guarantees.

## Analytical synthesis

The interval between observation and modification is the source of the check-then-insert race. A transaction alone does not necessarily eliminate that interval as observed by another transaction. The unique constraint supplies a rule to which every writer of the relevant key is subject.

---

**[← Previous](04-domain-boundaries.md) · [Index](README.md) · [Next →](06-reliability.md)**
