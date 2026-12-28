**[Victorian reading edition](README.md) / 08 · Entry 9 of 26**

**[← Previous](07-reproducibility.md) · [Index](README.md) · [Next →](09-task-scheduling.md)**

# 08 · The reservation service from reception to recovery

We may now bring the several offices of the theatre into one connected account, and follow a patron's request from its reception to its recovery. A patron requests A7 for event 42. The service runs on several instances, and the patron may repeat the request when a reply is lost. The intended result is one committed reservation for the seat, together with an answer which a matching retry may recover.

## The first reception

The handler parses the event, seat and request key, enforces input limits and establishes the caller's authority. The domain operation validates the values it receives. A well-formed label is still no proof of availability. In its answers the service must distinguish an invalid input, an occupied seat and a failure of storage. Each leaves the patron in a different situation.

An admission limit protects the expensive database work. Waiting for a connection consumes part of the request's deadline. If the remaining time is insufficient, rejection can be more useful than beginning work which is unlikely to finish. An async driver lets the handler suspend during I/O, while blocking work must be separately limited.

## The durable entry

The database enforces uniqueness on the event and seat. A separate unique key identifies the logical request within the caller's scope. In one transaction the service obtains or creates the key record, compares the request's meaning, attempts the reservation and records the result. The exact conflict handling depends on the schema and isolation level.

If another transaction owns the key, the caller may wait within its deadline or receive a documented in-progress response. An unfinished record must never be returned as a completed success. A design which commits an in-progress record separately must also explain how a crashed owner is recovered.

## The missing reply

The transaction commits, but the network loses the response. The patron repeats the same key and payload. The service finds the committed result, checks that the request means the same thing, and returns the recorded outcome without another reservation. A different payload under the same scoped key is rejected. Another account's identical textual key must not reveal the first account's result.

If the original transaction rolled back, the retry may attempt the operation again. If an external provider was involved, the local rollback says nothing conclusive about that provider. Reconciliation is required at the boundary where the external effect occurred.

## The evidence of recovery

Record admission wait, connection wait, transaction duration, response outcome and a trace identifier. Avoid logging credentials or raw sensitive bodies. Integration tests can contest the seat, replay a committed key after a lost response, and interrupt a transaction before commit. Each test needs isolated state and bounded waits.

Retention, failover and migrations can alter the guarantees. The design should say how long keys are retained and how an uncertain result is recovered when storage is unavailable. The service's correctness rests upon those conditions as well as upon its ordinary successful path.

## An account of the contested seat

Let accounts P and Q request the same seat with different keys. Both requests may pass parsing and authorization. Neither has thereby acquired the seat. The database's uniqueness rule settles the contest. When P commits, Q must receive the defined conflict or another accurately documented outcome. The test should accept either account as the winner and should inspect the durable state.

Now let P send two copies of the same logical request. The scoped key brings the copies together even if they reach different instances. The service compares a canonical account of the request before returning the stored result. If one copy names another seat, the reused key is a conflict. If the first transaction is still in progress, the second must follow the documented waiting or in-progress policy.

## What the office can attest

A committed result, the associated reservation and the outbox entry can be examined together in the local database. Their agreement does not establish that a notice reached an independent recipient. The relay and consumer have their own records and failure intervals. Follow the event identifier through those records when investigating a missing notice.

In a recovery test, arrange the lost response after commit and before the client receives it. On retry, compare the returned reservation identifier with the stored one and count the reservations and outbox events. A matching response alone could conceal a duplicated effect. The laboratory's limits and required services belong in the report of the experiment.

## Authorities and related examples

- [Contemporary edition of this chapter](../T76-rust-backend/08-reservation-service.md)

---

**[← Previous](07-reproducibility.md) · [Index](README.md) · [Next →](09-task-scheduling.md)**
