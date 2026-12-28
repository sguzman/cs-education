**[Victorian reading edition](README.md) / 17 · Entry 18 of 26**

**[← Previous](16-isolation-transactions.md) · [Index](README.md) · [Next →](18-observability.md)**

# 17 · Of changing schemas and the coexistence of versions

A migration presents a singular difficulty to the engineer who is obliged to keep the service in operation while altering the form of its records. The living service affords a less tranquil spectacle. One instance has been replaced, another has not, and a third, which we had hoped to retire, may be restored in the event of an alarm. All three may write into the same table. It is this interval of divided allegiance which the author of the migration must govern.

## Two accounts of one customer

Let a reservation have hitherto recorded a customer name. We now desire to keep a customer identifier, with a foreign key to the customer table. The identifier is stable within its defined scope, whereas a name may be shared by several persons or altered in the course of a life. We must first ascertain what the old field meant. Was it the name given at the time of booking, or was it meant always to reflect the present name? The two meanings require different treatment. A historical name may properly remain unchanged after a customer changes it.

Add the identifier in a form that permits old rows and old writers to remain valid. Introduce readers which understand either representation and writers which maintain the required relationship. In the interval when the old writers remain, arrange for their changes to be captured or reconciled. A database mechanism may serve, provided its mapping is unambiguous and its behavior has been tested. An alternative is to restrict old writes for a controlled interval. Merely teaching the new program to write both fields leaves the old program free to create discrepancies.

## The work of the backfill

Consider a row with a name and no identifier. If the authoritative mapping yields one customer, the job may fill the identifier. If it yields none or several, the job records the case for resolution. It must never select the first candidate merely because the database happens to return that candidate first.

Move through a stable key in bounded batches, recording the last completed position and the failures. A restart must be safe even if a batch committed just before its progress record was written. Conditional updates or an idempotent work queue can help. The job must also account for a row changed after it was read. A revision check can prevent an outdated mapping from overwriting a newer change. Revisit conflicts and reconcile changes made behind the cursor. Selecting only null identifiers will miss a non-null identifier rendered stale by an old writer.

## Advancing and retreating

Before requiring the field, verify that all required rows have valid references and that every active writer maintains them. Examine table locks, validation scans, replication lag and the duration of the operation on a representative database. Even an additive change may wait behind a long transaction and in turn obstruct other work. Arrange a way to pause a migration whose effects exceed the agreed limits.

The old field may be removed in a later release, when the several jobs, reporting tools and binaries retained for rollback have ceased to depend upon it. The same principle applies to values within a column. An old binary may reject a newly introduced status although the table itself has not changed. Delay writing that value until the supported readers can understand it, or provide a tested compatibility path.

## A rehearsal across versions

Run old and new binaries against the expanded schema, each reading and writing rows produced by the other. Interrupt the backfill after a commit, resume it, and change a row while the job is examining it. Include duplicate names, a missing customer and a rejected constraint. Rehearse the proposed rollback after the new binary has written data. Record the last point at which retreat remains safe and the cases that require a forward repair. A backup and a tested restoration procedure have their own place in this account. Neither supplies a missing interpretation for an ambiguous historical name.

## A troublesome afternoon in the register

Suppose the old service writes a reservation under the name Morgan. The backfill finds two customers of that name. Its proper entry in the migration report is an unresolved case, with sufficient controlled context for an authorized resolution. From the spelling alone it can discover nothing of the person whom the clerk intended. Once the case is resolved, a conditional update can check that the reservation's revision has not changed since the examination.

Suppose next that an old service changes a name after the job has assigned an identifier. The row is no longer among the nulls, yet its two representations may disagree. Reconciliation must examine such changes or the old writer must be brought within a compatible write protocol. A report of zero remaining nulls would otherwise offer a most reassuring and quite misleading conclusion.

A release review can record, for each phase, the binaries allowed to run, the values they may write and the checks that must pass before advancement. Keep the destructive step separate. If a new status has already been stored which the old binary cannot read, a simple reversal of the deployment may be impossible even though the database migration itself was additive.

## Tables of the inquiry

| Phase | Writers and readers | Condition before advancing |
| --- | --- | --- |
| Expanded schema | O continues using the name. N can tolerate a missing ID. | Existing requests work against the expanded schema. |
| Compatible writes | N writes both fields. O may still write only names. | A defined mechanism captures or reconciles O's writes. Ambiguous names are recorded for review. |
| Backfill | A bounded job fills IDs for eligible rows and records conflicts. | Recheck changes made during backfill and verify all required IDs. |
| Switch | N reads IDs once all active writers maintain them. | Old readers and writers have retired, or a tested compatibility path remains. |
| Contract | Remove the old field in a later release. | No supported rollback or external consumer still needs the field. |

## Authorities and related examples

- [PostgreSQL's `ALTER TABLE` reference](https://www.postgresql.org/docs/current/sql-altertable.html)
- [index creation documentation](https://www.postgresql.org/docs/current/sql-createindex.html)
- [Contemporary edition of this chapter](../T76-rust-backend/17-schema-evolution.md)

---

**[← Previous](16-isolation-transactions.md) · [Index](README.md) · [Next →](18-observability.md)**
