**[Rust backend architecture · Reader-centered edition](README.md) / 16 · Transactions, isolation and concurrent invariants / Entry 17 of 26**

**[← Previous](15-http-contracts.md) · [Index](README.md) · [Next →](17-schema-evolution.md)**

---

# 16 · Transactions, isolation and concurrent invariants

A transaction gives several database changes one commit boundary. To see why that alone may be insufficient, we'll let transactions overlap and follow what each one can see. The rule we want to preserve determines which isolation and coordination tools are needed.

## One seat, two writers

Start with one rule. An event and seat may have at most one committed reservation. A unique constraint on their non-null identifiers can enforce it. A PostgreSQL table can express this with a unique constraint on `(event_id, seat_id)`, assuming both columns have appropriate `NOT NULL` constraints. This null qualification matters: PostgreSQL's default unique semantics permit multiple null values unless configured otherwise. Identifier types, foreign keys and deletion behavior are additional schema decisions.

Suppose transactions A and B both execute `SELECT` and observe that seat A7 has no reservation. If they then insert without a uniqueness constraint or other effective coordination, both can commit. Even if each transaction is atomic, the separate read-then-write sequence does not protect the invariant. With a unique constraint, the database coordinates conflicting inserts. Depending on timing, one may wait for the other transaction; after resolution, at most one conflicting row can commit. The application must still identify and handle the actual conflict.

![Two transactions observe a free seat; the unique constraint allows at most one conflicting reservation to commit.](../T76-rust-backend/assets/16-transaction-race.svg)

The illustrated outcome assumes A commits first and B attempts the same non-null key; if A rolls back, B may be able to proceed.

A process-local `Mutex` protects only participants that share that mutex. Other server instances, administrative scripts and other database clients do not acquire it. A database constraint is valuable because the database enforces it for all writes subject to that schema, not because it eliminates every other consistency problem.

The [reservation lab](../T76-rust-backend/examples/reservation-lab/README.md) demonstrates a process-local lock. Compare that limited guarantee with the database constraint described here; the lab does not implement a database transaction.

## Read committed is a sequence of statement snapshots

Under PostgreSQL's `READ COMMITTED`, each statement gets a new snapshot. A later read in the same transaction can see a change committed between the two reads. A plain `SELECT` sees data committed before that statement began, plus the transaction's own earlier changes. If B commits a change between two reads in A, A's second read can see it.

Consider A reading an event's current remaining capacity twice while B commits a reservation between the reads. The values can differ without violating `READ COMMITTED`. An `UPDATE` interacting with a concurrently updated row has additional PostgreSQL-specific behavior, including waiting and re-evaluating conditions against the updated row in relevant cases. Consequently, a read followed by an update should be analyzed from the statements and constraints involved rather than from a generic label such as “MVCC.” Consult the database documentation for the actual isolation level and statement.

## A multi-row invariant and write skew

Consider two staff members, Ada and Bo, with a rule that at least one must remain on duty. Each transaction can see the other on duty and remove its own member. The database initially has both on duty. Transaction A checks that Bo is on duty and sets Ada off duty. At the same time B checks that Ada is on duty and sets Bo off duty. If both decisions are based on snapshots of the original state and the transactions update different rows, a snapshot-based isolation level can allow both to commit. The final state has nobody on duty, although each transaction observed the other person on duty.

A per-row constraint cannot express this cross-row rule by itself. Options include restructuring the data so the rule is protected by a single guarded row, locking a shared coordination row before deciding, or using PostgreSQL `SERIALIZABLE` with complete transaction retry on serialization failure. Each option has costs and assumptions. A lock works only if all relevant writers participate in the same locking protocol. A count query followed by an unprotected update is not a substitute for that coordination.

PostgreSQL `REPEATABLE READ` supplies a transaction-level snapshot and prevents some anomalies, but it can still admit serialization anomalies such as write skew. `SERIALIZABLE` monitors dependencies and rejects executions that cannot be made consistent with a serial order. It can abort a transaction with a serialization failure, so the application must be prepared to retry the whole logical transaction, including reads and decisions. Other database engines' isolation names and behavior can differ.

## Retry from a clean boundary

If a serializable transaction fails because of a serialization conflict, begin a new transaction and repeat the whole decision against its new view. Retrying just the final `UPDATE` preserves the stale decision that triggered the anomaly.

A retry loop needs a deadline, an attempt limit and a classification based on the database driver's structured error information. It should not turn a malformed request or an unrelated constraint violation into an endless retry. Backoff can reduce contention but does not guarantee success. If the transaction performed an external action before the failure, retrying the database transaction may repeat that external action. Avoid coupling an unprotected external call to a retryable transaction; use a carefully designed durable handoff and an idempotent receiver when the system needs to coordinate those effects.

A connection failure during commit has a different shape from an explicit serialization failure: the client may not know whether the commit succeeded. Blindly starting a new operation with a new key can duplicate an effect. A durable idempotency key and a way to look up the prior outcome address the uncertainty within the system's stated retention and availability limits.

## Locks and their limits

Row locks such as `SELECT ... FOR UPDATE` can serialize changes to rows that exist and are locked by all writers using the protocol. A missing row is not automatically a locked seat merely because a query returned no rows. A design for reserving nonexistent rows may lock an existing seat or event row, rely on a unique constraint, or use another suitable mechanism. Long transactions and inconsistent lock order increase waiting and deadlock risk. When a deadlock victim is aborted, the application needs an explicit bounded retry or failure policy.

A uniqueness constraint, a lock and serializable isolation address different things. The constraint expresses a precise data invariant; a lock coordinates access through a protocol; serializable isolation constrains transaction histories and may require retries. They can be combined, but none substitutes for defining the application's meaning and external side effects.

The [PostgreSQL transaction lab](../T76-rust-backend/examples/postgres-transactions/README.md) runs a real constrained insert race and inspects the committed rows. Its test documents which interleaving it observes and its limits.

## Observe what was actually committed

After two competing operations finish, inspect committed rows as well as responses. The durable state is where the seat invariant must hold. For the on-duty rule, arrange overlapping decisions and verify that the chosen protection either preserves the rule or aborts a transaction. A passing run is evidence for tested schedules; it is not a mathematical proof of all possible interleavings.

[PostgreSQL transaction isolation](https://www.postgresql.org/docs/current/transaction-iso.html), [constraints](https://www.postgresql.org/docs/current/ddl-constraints.html), and [serialization failure handling](https://www.postgresql.org/docs/current/mvcc-serialization-failure-handling.html) are the relevant primary references. The examples in this chapter describe PostgreSQL; do not transfer an isolation guarantee to another database without checking its documentation.

## How the pieces fit

Atomic commits alone can still permit write skew when decisions use overlapping snapshots. Choose a constraint, lock protocol or isolation level that actually protects the invariant, and retry failed serializable transactions from the beginning.

## Reflection

The danger of a release can hide in data that looks perfectly ordinary to the new code. Thinking through the return journey helps make a rollback less uncertain.

---

**[← Previous](15-http-contracts.md) · [Index](README.md) · [Next →](17-schema-evolution.md)**
