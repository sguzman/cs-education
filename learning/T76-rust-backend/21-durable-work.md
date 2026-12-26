**[Rust backend architecture](README.md) / 21 · Durable work, outboxes and duplicate delivery / Entry 22 of 26**

**[← Previous](20-service-security-operations.md) · [Index](README.md) · [Next →](22-integrated-architecture.md)**

---

# 21 · Durable work, outboxes and duplicate delivery

A reservation may need to trigger an email or notify another service after it commits. The transaction that writes the reservation cannot normally atomically commit a change inside a separate email provider or message broker. If the application commits first and then crashes before sending, the notification is lost. If it sends first and then the transaction rolls back, the notification describes a reservation that never committed. A durable handoff addresses this gap, but it does not make all downstream effects exactly once.

## A local atomic boundary

One design stores both the reservation and an outgoing event in the same database transaction. The outgoing row—often called an outbox entry—contains an event ID, event type, relevant payload or reference, and delivery state. If the transaction commits, both the business change and event are durable; if it rolls back, neither is committed. This statement assumes the two writes really share the same database transaction and the database's durability configuration satisfies the service's needs.

A separate relay reads pending outbox entries and sends them to a broker or downstream endpoint. It records a successful send according to the chosen protocol. The relay must deal with crashes and multiple workers. For example, a worker can acquire a lease or use database locking to claim work; the exact query, lock scope, lease duration and recovery policy depend on the database and throughput requirements. A claim that expires too soon can allow concurrent processing; one that never expires can leave work stuck after a crash.

The [PostgreSQL transaction lab](examples/postgres-transactions/README.md) demonstrates that a reservation and an outbox row can commit or roll back together in one database. It does not send or consume messages.

## Why a send can be duplicated

Follow this sequence:

| Step | Relay | Downstream |
| --- | --- | --- |
| 1 | Reads event E and sends it | Receives E |
| 2 | Awaits acknowledgment | Durably accepts E and acknowledges |
| 3 | Crashes before recording success locally | E is already accepted |
| 4 | After recovery, sees E still pending and sends again | Receives E a second time |

The local database cannot distinguish “downstream accepted but acknowledgment was lost” from “downstream never accepted” solely from the absence of a recorded local acknowledgment. Retrying prevents a permanent loss in one case but creates a duplicate in the other. The event ID must be stable across retries, and the receiver must have a policy for duplicates. Acknowledgment should mean whatever the actual broker or endpoint specifies; receiving bytes is not necessarily the same as durable acceptance.

## Consumer deduplication and its own transaction

For an internal consumer that updates its own database, one pattern records `(consumer, event_id)` in a uniquely constrained inbox table in the same transaction as the consumer's local state change. The consumer attempts the insert; if the event has already been processed, it avoids applying the local effect again. If the transaction rolls back, both the inbox record and effect roll back, so a later delivery can retry. The consumer acknowledges the message only after the transaction's outcome is known according to the broker's contract.

The order is essential. If the consumer marks the event processed in one transaction and crashes before applying the effect in another, a redelivery may be suppressed and the effect lost. If it applies the effect first and records the marker later, a crash can apply the effect twice. A unique key alone does not establish correctness unless the marker and local effect share the right atomic boundary. Retention of deduplication records must cover the period during which duplicates can legitimately arrive; deleting them too early reopens the duplicate window.

An email provider or payment provider is outside the consumer's database transaction. An inbox row does not make that external call exactly once. If the provider offers an idempotency mechanism, use the same stable operation key under its documented scope and retention. Otherwise track the uncertain state and define reconciliation or an acceptable duplicate/loss tradeoff. Even an acknowledged email request does not necessarily mean the email was delivered to a recipient's inbox.

## Ordering and versioning

At-least-once delivery can also be out of order. An event saying “reservation canceled” may arrive before “reservation created” after retries or parallel processing. If order matters, define the ordering key—such as one reservation—and use a mechanism that provides the required ordering within that scope, or make handlers tolerate and reconcile out-of-order observations. A global order across every reservation is more restrictive and can limit throughput.

Event schemas evolve while producers and consumers run different versions. Document event type, version, required fields, semantics and compatibility policy. A consumer that ignores unknown optional fields may handle an additive change, but a producer cannot assume every consumer does so. Do not repurpose an existing field with a new meaning while retaining the same apparent schema. The event payload may contain personal data; include only what consumers need and apply access, retention and deletion policies to both outbox and broker copies.

## Failure handling and operations

A retry policy should bound or control retry frequency, use backoff and jitter as appropriate, and expose retry counts and oldest-pending age. A poison message that always fails can block an ordered partition or consume endless capacity. A quarantine or dead-letter process can isolate it, but moving an event to another queue is not the same as fixing the business effect. Operators need enough context to inspect the failure, correct the cause and safely replay if the contract permits.

Measure pending outbox size, age of the oldest item, relay successes and errors, consumer lag, deduplication hits and quarantined messages. A small queue can still contain one very old stuck item; queue length alone misses that condition. Alerts should correspond to delivery objectives and name the owner. Protect sensitive payloads in logs and ensure access to replay tools is appropriately controlled.

## Testing the boundaries

A useful integration test commits a reservation and outbox entry, forces the relay to crash after the receiver accepts the event but before local acknowledgment, then restarts it. The receiver should observe the documented duplicate behavior; for the transactional inbox example, the durable business effect should occur once despite two deliveries. Another test rolls back the reservation transaction and verifies that no outbox row exists. A third tests recovery of an expired claim without assuming an active slow worker has stopped.

These tests validate the selected database, transport and receiver configuration under controlled failures. They do not prove that a third-party provider offers exactly-once behavior or that delivery occurs within a fixed time. The application contract must say what is durable, what can be duplicated and how an operator handles uncertainty.

---

**[← Previous](20-service-security-operations.md) · [Index](README.md) · [Next →](22-integrated-architecture.md)**
