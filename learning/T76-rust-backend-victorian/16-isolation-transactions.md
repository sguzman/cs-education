**[Victorian reading edition](README.md) / 16 · Entry 17 of 26**

**[← Previous](15-http-contracts.md) · [Index](README.md) · [Next →](17-schema-evolution.md)**

# 16 · Of transactions, isolation and the preservation of a rule

Several changes may be bound together in a transaction, while the judgment which prompted them remains exposed to the interference of another writer. It does not follow that every decision made within the transaction was protected from another writer. The distinction is particularly clear when a decision rests upon several rows.

## Two writers and one seat

The rule permits at most one committed reservation for a given event and seat. A PostgreSQL unique constraint on the pair can enforce it when both columns are non-null. Default uniqueness permits multiple nulls unless configured otherwise. Foreign keys, deletion rules and the meaning of an active reservation remain separate schema decisions.

Two transactions may both observe A7 as free. Without a constraint or another effective protocol, both can insert. With the constraint, a conflicting insert may wait for the first transaction. If the first commits, the second cannot commit the same key. If the first rolls back, the second may proceed. The figure below shows the first of these outcomes.

A local mutex protects only the callers who share it. The database constraint applies to other service instances and administrative writers subject to the schema. The reservation lab's in-memory book illustrates the narrower case.

![Two transactions contend for the same seat. A uniqueness constraint prevents both conflicting inserts from committing.](../T76-rust-backend/assets/16-transaction-race.svg)

The figure shows one possible order of events. If the first transaction rolls back, the second may proceed.

## The successive views of Read Committed

PostgreSQL's default Read Committed isolation takes a new snapshot for each command. A plain select sees changes committed before that statement began, together with the transaction's own prior changes. If another transaction commits between two reads, the second read may differ from the first.

An update meeting a concurrently changed row may wait and re-evaluate its condition against the updated row in the relevant cases. A guarded quota update can make use of this behavior. The guarantee follows from the statement and the schema, not from the mere presence of a transaction.

## A rule spanning two rows

Suppose Ada and Bo are both on duty and at least one must remain. Transaction A reads that Bo is on duty and sets Ada off duty. Transaction B reads that Ada is on duty and sets Bo off duty. With snapshots of the original state and updates to different rows, both may commit under snapshot-based isolation. The final state violates the rule although each decision was reasonable on its own view.

A shared coordination row can serialize the decisions if every writer follows the protocol. A guarded representation can bring the invariant into one row. PostgreSQL Repeatable Read supplies a transaction-level snapshot but can admit write skew. Serializable isolation monitors dependencies and may abort an execution that cannot be reconciled with a serial order.

## Beginning again after a failure

A serialization failure requires a new transaction, including the reads and the decision. Repeating only the final update would preserve the stale judgment. Classify the driver's structured error, bound attempts and use a shared deadline. Backoff may ease contention without guaranteeing success.

A lost connection during commit is different from an explicit serialization failure. The caller may not know whether the commit occurred. Recover the result using the same durable key rather than starting an unrelated operation. External calls made before an aborted transaction may already have taken effect and may be duplicated by a retry.

## The reach of a lock

A row lock can coordinate writers of an existing row. A query returning no rows does not automatically lock a nonexistent seat. Lock an existing seat or coordination row, use an appropriate constraint, or adopt another documented protocol. Long transactions and inconsistent lock ordering increase waiting and deadlock risk.

A constraint states an invariant of the data, a lock coordinates the writers who participate in its use, and serializable isolation limits the histories which may be admitted. The mechanisms can be combined. Their guarantees vary by database, so the name of an isolation level alone is insufficient evidence.

## What the test can establish

Run competing operations against the actual schema and database version, then inspect responses and committed state. For the duty example, arrange overlapping decisions and observe whether the chosen protection preserves the rule or aborts a transaction. The PostgreSQL lab records selected controlled schedules. Passing those schedules supplies evidence without proving every possible interleaving.

## Read the crossing of the two transactions

The figure accompanying this chapter depicts the moment at which two writers seek the same seat. Both may first see it free. The first insert remains uncommitted while the second encounters the conflicting key. The second may wait. If the first commits, the uniqueness rule prevents both from committing that key. If the first rolls back, the second may proceed. The drawing describes one possible schedule and its alternative must be tested separately.

Under Read Committed, repeat a plain select after another transaction commits. The later statement can see the newly committed state. A transaction does not, merely by existing, give every statement the same snapshot. Conversely, a transaction-level snapshot can preserve a view while permitting two transactions to change different rows in a way that violates a shared rule.

## Write skew in the duty register

Ada and Bo are both on duty. A reads that Bo is on duty and removes Ada. B reads that Ada is on duty and removes Bo. Each updates a different row. If both commit from the original view, neither remains. A lock on an existing common coordination row can serialize the decisions when every writer follows the protocol. Serializable isolation may instead reject a transaction whose dependencies cannot be placed in a serial order.

The retry must include the original reads. Repeating the final update alone would carry forward the very judgment that has been rejected. Inspect the driver's structured failure information, bound the number of retries and retain the original request's deadline. An external notice sent before the abort may already have reached its recipient.

## Choosing the place of enforcement

A query which finds no reservation does not automatically lock the absent row. Lock an existing seat row, use a suitable uniqueness constraint or employ another protocol whose treatment of absence is explicit. When several locks are needed, a consistent acquisition order can reduce deadlocks. Long transactions keep other work waiting and should not ordinarily contain independent network calls.

The laboratory can arrange selected overlaps and inspect the resulting rows. Record whether the test established the overlap or merely started two clients together. A passing schedule supplies evidence for that schedule. The invariant's general argument still depends upon the database's documented behavior and upon every writer respecting the chosen boundary.

## Authorities and related examples

- [PostgreSQL transaction isolation](https://www.postgresql.org/docs/current/transaction-iso.html)
- [constraints](https://www.postgresql.org/docs/current/ddl-constraints.html)
- [serialization failure handling](https://www.postgresql.org/docs/current/mvcc-serialization-failure-handling.html)
- [Two transactions observe a free seat; the unique constraint allows at most one conflicting reservation to commit.](../T76-rust-backend/assets/16-transaction-race.svg)
- [reservation lab](../T76-rust-backend/examples/reservation-lab/README.md)
- [PostgreSQL transaction lab](../T76-rust-backend/examples/postgres-transactions/README.md)
- [Contemporary edition of this chapter](../T76-rust-backend/16-isolation-transactions.md)

---

**[← Previous](15-http-contracts.md) · [Index](README.md) · [Next →](17-schema-evolution.md)**
