**[Victorian reading edition](README.md) / 21 · Entry 22 of 26**

**[← Previous](20-service-security-operations.md) · [Index](README.md) · [Next →](22-integrated-architecture.md)**

# 21 · Of durable work and the repetition of delivery

The entry in a ledger and the delivery of a notice concerning it are two events, between which an interval of considerable consequence may intervene. If the messenger is lost, the entry remains. The question is how to preserve the obligation of delivery without pretending that a local transaction can govern an independent recipient.

## An obligation entered with the fact

Within one database transaction, write the reservation, its idempotency result and an outbox record describing the event. If the transaction rolls back, none of the three becomes visible. If it commits, the event remains available to a relay after a process failure. Give the event a stable identifier and a defined payload. The outbox records an intention to deliver. Of the recipient’s progress its presence alone affords no knowledge.

A relay selects pending work, sends the event and records acknowledgment. If the recipient durably accepts the event and the relay crashes before recording success, the relay may send it again after recovery. An acknowledgment can also be lost in transit. A delivery scheme which retries such uncertain sends must admit duplicates.

## The receiving ledger

A consumer can record an event identifier in an inbox table with a uniqueness constraint. In the same local transaction, insert the identifier if absent and apply the intended change only when the insertion succeeds. The first SQL paper illustrates an insertion which returns a row only for a new identifier. The second concerns the state change. If the expected number of rows is not affected, roll back both changes and investigate the discrepancy.

Suppose a new event is inserted and the process fails before the transaction commits. Neither the inbox entry nor the change survives, so a retry can perform both. If the transaction commits and the acknowledgment is lost, the next delivery finds the identifier already present and does not apply the change again. Acknowledge only after the transaction has committed. If the outcome of commit is unknown, retry through the same deduplication path.

This protection covers the effects within the consumer's transaction. An independent email or external payment cannot be made atomic merely by recording an inbox row. Such an effect needs its own durable workflow or an idempotency facility at the recipient. Establish how long identifiers are retained and what happens when a very old event is replayed.

## Order and identity

A repeated identifier must denote the same event. Conflicting payloads under one identifier indicate a defect or a breach of the contract and should be surfaced. For changes to one reservation, an aggregate revision can help detect gaps or out-of-order delivery. A consumer may defer a later revision, reject a stale one or rebuild from an authoritative state. Choose according to the meaning of the event. A complete state replacement and a balance adjustment have different ordering requirements.

## Keeping the passage open

Bound retry frequency and use a delay that prevents a failing recipient from being overwhelmed. Track the age of the oldest pending event, delivery attempts, duplicate rates and permanently failing records. A poison event needs an explicit quarantine and repair procedure. Multiple relays require a tested claim or lease mechanism, with recovery for abandoned claims. A lease may expire while a slow sender is still active, so deduplication remains necessary.

Test the crash points on both sides of commit and acknowledgment. Include duplicate delivery, a consumer failure after inserting the inbox row, a missing target record, an out-of-order revision and a relay restart. The working timeline records the distinct moments at which the parties may disagree about what has happened.

## The contested receipt

Two workers belonging to the same consumer may receive the same event concurrently. The inbox's unique key includes the consumer identity and event identifier. The insertion returns a row only to the transaction which obtains the new entry. The other transaction must follow the database's conflict behavior and must not apply the change merely because its insertion statement completed without an error.

The state update in the second paper must affect the intended account row. If it affects none, roll back the inbox insertion with the update. Otherwise the next delivery might be discarded as already processed although the effect never occurred. A failed update and a duplicate receipt are distinct outcomes. Check the affected-row count and acknowledge only after the transaction's outcome is established.

An event revision can reveal that revision 4 arrived before revision 3. A full replacement may permit skipping the older value under a defined rule. An increment usually cannot be skipped without losing part of the total. Store sufficient information to detect the difference and specify a repair path. Monitor the age of unresolved gaps as well as ordinary delivery lag.

## Working papers

The first statement claims an event identifier. Only a successful new claim permits the second statement, in the same transaction. The application must check its affected-row count.

```sql
INSERT INTO processed_events (consumer, event_id)
VALUES ($1, $2)
ON CONFLICT (consumer, event_id) DO NOTHING
RETURNING event_id;
```

```sql
UPDATE account_totals
SET reserved_count = reserved_count + 1
WHERE account_id = $3;
```

## Tables of the inquiry

The timeline distinguishes durable acceptance from the relay’s later record of success.

| Step | Relay | Downstream |
| --- | --- | --- |
| 1 | Reads event E and sends it | Receives E |
| 2 | Awaits acknowledgment | Durably accepts E and acknowledges |
| 3 | Crashes before recording success locally | E is already accepted |
| 4 | After recovery, sees E still pending and sends again | Receives E a second time |

## Authorities and related examples

- [AWS's transactional outbox pattern](https://docs.aws.amazon.com/prescriptive-guidance/latest/cloud-design-patterns/transactional-outbox.html)
- [PostgreSQL's INSERT reference](https://www.postgresql.org/docs/current/sql-insert.html)
- [PostgreSQL transaction lab](../T76-rust-backend/examples/postgres-transactions/README.md)
- [Contemporary edition of this chapter](../T76-rust-backend/21-durable-work.md)

---

**[← Previous](20-service-security-operations.md) · [Index](README.md) · [Next →](22-integrated-architecture.md)**
