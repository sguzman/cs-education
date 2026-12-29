**[Rust backend architecture · Reader-centered edition](README.md) / 08 · A reservation service from request to recovery / Entry 9 of 26**

**[← Previous](07-reproducibility.md) · [Index](README.md) · [Next →](09-task-scheduling.md)**

---

# 08 · A reservation service from request to recovery

Let's assemble the pieces around one reservation. The service has several instances, and a client may retry after losing a reply. We'll trace the request from validation to the committed result and see which component can enforce each part of the contract.

## Define the contract

Begin with the client contract. The request carries an event, a seat and an idempotency key. Parsing establishes that the fields are well formed; the domain still decides whether the operation is allowed. A valid request still may conflict with a reservation made by another user.

The response distinguishes success, an invalid request and an already reserved seat. A storage outage is a service failure. If the service cannot determine whether a write committed, the contract should give the client a way to retry safely or retrieve the outcome.

## Coordinate durable state

Across several instances, the database can enforce uniqueness for the event and seat. A separate scoped record connects a logical request to its result. The service defines the key's scope so one client's key cannot accidentally select another client's result.

Within a transaction, the service obtains or creates the relevant key record, verifies that any existing request has the same meaning, attempts the reservation and records the outcome. The precise locking or conflict-handling sequence depends on the schema and isolation level. A naive read followed by insert can race, so the key itself also needs a uniqueness constraint and explicit conflict handling.

If a competing transaction owns the same key, the service can wait within its deadline or return a documented in-progress response. It must not treat a key with an unfinished result as a completed success. The design should specify what happens if the owner crashes before committing.

## Schedule without blocking

While the handler waits for the database, an async-compatible driver can let its worker do other work. Keep blocking work bounded and away from the async workers. Shared in-memory counters can track local statistics, while the database remains responsible for uniqueness across instances.

The service bounds concurrent database work according to measured capacity. A request spends part of its deadline waiting for a connection. If the remaining budget is too small, admitting more work may only increase contention. A bounded queue or explicit rejection makes the behavior predictable under a burst.

## Recover from a lost response

Now let the transaction commit and the response disappear. The client repeats the same key and input, allowing the service to retrieve the recorded outcome.

If the original transaction rolled back, the retry can attempt the operation again under the same key. If the first operation involved an external system outside the database transaction, the service needs additional reconciliation. A local record alone cannot prove the external side effect occurred exactly once.

## Trace one failure through the layers

Trace the retry through parsing, domain logic and storage. The stored input must match before the service returns the earlier result. The handler parses the request and passes its validated values to the domain operation. The storage layer finds the committed key and compares the request's meaning with the stored input. The result matches, so it returns the recorded outcome.

Now consider a different client reusing the same key with a different seat. The request meaning does not match. Returning the old success would mislead the client. The service rejects the reuse according to its contract. If keys are scoped per client, the lookup must include that scope.

Finally, suppose the service fails before the transaction commits. The reservation and key record roll back together. A later retry can attempt the operation. This behavior depends on both changes sharing the transaction and on the application handling concurrent inserts for the key. A separate write to an external system would require its own recovery design.

## Observe and evaluate

To understand the path in operation, measure queue wait, connection wait and query time separately. A trace can connect those intervals for one request. Attach a trace identifier to the operations that make up the request. Avoid placing raw credentials or sensitive request bodies in logs.

An integration test can run two requests for the same seat and inspect the committed rows. Another can repeat a key after simulating a lost response. A controlled failure can interrupt the transaction before commit and verify that a later retry has a defined outcome. These tests are worked examples of the contract's evidence, with isolated storage and bounded waits.

The design is complete only within its stated assumptions. Retention of idempotency records, database failover, schema migration and recovery procedures can change the guarantees. Document those limits so a future change can be evaluated against them.

## How the pieces fit

The same key connects the retry to the committed reservation, and the unique seat constraint settles competition between different requests. Both guarantees matter when the reply goes missing.

## Reflection

The quiet after a lost response needn't force a fresh attempt. A durable record can give the caller a way back to the work already done.

---

**[← Previous](07-reproducibility.md) · [Index](README.md) · [Next →](09-task-scheduling.md)**
