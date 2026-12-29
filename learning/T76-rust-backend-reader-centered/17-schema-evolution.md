**[Rust backend architecture · Reader-centered edition](README.md) / 17 · Schema evolution and mixed-version deployments / Entry 18 of 26**

**[← Previous](16-isolation-transactions.md) · [Index](README.md) · [Next →](18-observability.md)**

---

# 17 · Schema evolution and mixed-version deployments

During a rolling release, old and new service instances may share one database. We'll follow a change from customer names to customer IDs and see why deployment, backfill and rollback all need a compatibility plan.

## The shape of an incompatible change

Suppose the reservation table stores `customer_name` and the next version needs `customer_id`. Dropping the old field immediately can break instances still running the old code. A direct migration that drops `customer_name`, adds a non-null `customer_id` and deploys new code afterward can break old instances as soon as they try to read or write the dropped column. Deploying the new code first can fail because the new column does not yet exist. Even if both steps are fast in a test, a real deployment has a period where versions overlap.

The relevant compatibility matrix has at least three states: old code with the expanded schema, new code with the expanded schema, and, if rollback is offered, old code after new code has been running. A destructive final schema is only safe after the old version and all other dependent clients have stopped using the removed representation. Other clients include jobs, reporting tools and ad hoc integrations, not only the main web server.

## Expand, migrate, contract

A staged change first expands the schema, then migrates data and readers, and finally removes the old representation when it is safe.

1. **Expand:** add a nullable `customer_id` and the new supporting structures in a way compatible with old code. Check how long the database operation can lock a table and the impact on traffic; the word “additive” does not imply “free.”
2. **Introduce compatible writes and reads:** deploy code that can understand both representations. Decide precisely how it handles old rows with no ID and how it writes both representations while old readers exist.
3. **Backfill:** derive IDs for existing rows in bounded batches. Record progress, error cases and a restart point; avoid an unbounded transaction that overwhelms the database or holds locks for an unacceptable period.
4. **Verify and constrain:** check that every required row has a valid ID, resolve exceptions and add or validate the desired constraints using procedures suitable for the specific database version and workload.
5. **Switch and contract:** stop reading or writing the old field only after all consumers are ready; remove it in a later change when rollback and retention requirements permit.

This sequence is a pattern, not a universally safe migration recipe. The exact SQL and lock levels depend on the database, version and schema. A foreign key validation may scan data; an index build's locking and transactional behavior depend on how it is performed. Check the primary documentation and rehearse against realistic data volumes.

## Work through a mixed-version release

Let old code O write names while new code N can read either field. The migration depends on whether names can be mapped unambiguously to customer IDs. The compatibility checks depend on how names map to customers and on the rules for ambiguous names.

| Phase | Writers and readers | Condition before advancing |
| --- | --- | --- |
| Expanded schema | O continues using the name. N can tolerate a missing ID. | Existing requests work against the expanded schema. |
| Compatible writes | N writes both fields. O may still write only names. | A defined mechanism captures or reconciles O's writes. Ambiguous names are recorded for review. |
| Backfill | A bounded job fills IDs for eligible rows and records conflicts. | Recheck changes made during backfill and verify all required IDs. |
| Switch | N reads IDs once all active writers maintain them. | Old readers and writers have retired, or a tested compatibility path remains. |
| Contract | Remove the old field in a later release. | No supported rollback or external consumer still needs the field. |

If O changes a name after a row has been backfilled, the existing ID can become inconsistent. A backfill that only selects null IDs will miss this case. A temporary synchronization mechanism must handle updates as well as inserts, or reconciliation must compare both representations against an authoritative mapping. If names are ambiguous, hold the affected rows for resolution before enforcing the new constraint.

## The hard part: keeping two representations consistent

Dual-write logic introduces its own invariant: whenever a reservation changes, `customer_id` and `customer_name` must describe the same intended customer according to the chosen historical semantics. If one is written and the other is not, readers of different versions can disagree. Writing both fields in the same database transaction can protect a local atomic update, but it does not solve concurrent changes to customer identity, the meaning of a renamed customer, or writes made by old code that never sets the new field.

A migration plan must account for old writers during the backfill. Options can include a temporary database-side mechanism, a compatibility service layer, repeated reconciliation or temporarily limiting old writes, depending on the environment. Each has failure modes. If old writers can create rows without an ID after a backfill passes, a one-time scan cannot establish completeness. Before making the column required, verify both that historical rows are covered and that remaining writers maintain the new invariant.

Avoid claiming that an ID is derivable from a name when names are not unique or can change. Ambiguous records need a defined exception path rather than an invented match. A backfill should be idempotent or otherwise safely resumable, use a stable cursor or explicit work queue, and state how it handles rows modified while it is running. Count successes and unresolved records; a completed process is not proof that every row was correctly migrated.

## Rollback is a data compatibility problem

A rollback brings old code back into contact with data written by new code. A new status such as `transferred` can break an old reader that rejects unknown values. If old code rejects unknown values, returning to the old binary can break reads even though the schema is unchanged. Feature-gating the new value until all rollback candidates can tolerate it is one possible approach. A down migration that drops a new column may destroy data and cannot automatically reconstruct the earlier meaning of a changed representation.

A useful rollback plan names the last safe point, the data transformations that are reversible, the conditions that require a forward fix, and the backup or recovery procedure. Before changing live systems, test that procedure on representative copies and measure its time. A backup is useful only if restoration is possible within the actual recovery requirements; retention and restore testing are separate from schema migration.

## Test across versions and data states

Test both application versions against the expanded schema, including interrupted backfills, concurrent changes and rows written by each version. Check an interrupted backfill and resume, rows concurrently modified during backfill, unknown enum values, failed constraint validation, and the rollback path. Large data sets and concurrent workload matter because a correct migration on ten rows can still cause unacceptable locks or replication lag on millions.

Instrumentation should show migration batch duration, affected and failed rows, lock waits and application errors. A deployment can pause when error budgets or resource limits are exceeded. Do not delete the old field simply because a backfill counter reached zero: confirm relevant readers and writers have moved and that the chosen consistency checks passed.

[PostgreSQL's `ALTER TABLE` reference](https://www.postgresql.org/docs/current/sql-altertable.html) and [index creation documentation](https://www.postgresql.org/docs/current/sql-createindex.html) describe operation-specific behavior. Consult the documentation for the deployed version; this chapter's staged example is a design model, not a ready-to-run production migration.

## How the pieces fit

During a rollout, compatibility includes what old and new code can read and write at the same time. Removing the old field becomes safe only after the old readers and writers are gone and rollback has been considered.

---

**[← Previous](16-isolation-transactions.md) · [Index](README.md) · [Next →](18-observability.md)**
