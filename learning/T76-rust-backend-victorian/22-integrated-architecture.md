**[Victorian reading edition](README.md) / 22 · Entry 23 of 26**

**[← Previous](21-durable-work.md) · [Index](README.md) · [Next →](23-channels-and-workers.md)**

# 22 · An account of the service as a whole

We are now in a position to trace the fortunes of a reservation through the several offices whose separate duties have occupied us. The value of the exercise lies in the passage between the instruments. A guarantee made at one boundary may cease at the next, and the engineer must be able to point to the place where its authority ends.

## Begin with the promises

The caller may request a seat for an account and repeat the request when the answer is lost. Two callers may contend for the same seat. The service must prevent conflicting confirmed reservations, recognize a repetition of the same request and preserve the obligation to announce a committed change. It must also bound the work admitted under load. State the scope of each promise before selecting a component to fulfill it.

The working table follows the successful operation through transport, identity, admission, domain logic, storage and delivery. Notice that a well-formed request has yet to earn permission, and permission does not establish availability. A permit bounds only the region it encloses. A database commit establishes the local facts, while the relay may still have work before it.

## Two callers and one seat

Give the first caller a scoped idempotency key and a canonical representation of the request. The transaction attempts the reservation under the database's chosen uniqueness or locking rule. It records the result and outbox event together. If the response disappears after commit, the caller can repeat the key and receive the recorded outcome. Reuse of the key for a different request is a conflict which must be reported.

The second caller may use a different key for the same seat. Idempotency alone cannot prevent that conflict. The database must enforce the seat invariant across both transactions. One operation may succeed while the other receives a defined conflict. The application must distinguish the conflict from a transient database failure and avoid claiming a success it has not established.

## Pressure and departure

When the admission limit is reached, wait only within the request's remaining deadline or reject according to the public contract. Bound the body and queued work as well as the active operations. If shutdown begins, stop admitting new work and give in-flight operations a finite opportunity to finish. A caller who disconnects may leave behind a committed reservation. The stored result is the means of resolving that uncertainty.

The relay operates independently of the response. If its acknowledgment is lost, duplicate delivery is possible and the consumer's own transaction must handle it. Telemetry should identify the stages and outcomes without using unbounded identifiers as metric labels. Missing sampled traces leave uncertainty which other evidence must address.

## What would convince us

Use domain tests for validation and key comparison, database integration tests for competing transactions, and HTTP tests for status and response contracts. Exercise the interval after commit and before response, and the interval after delivery and before acknowledgment. Load tests should measure admission wait, pool use, tail latency and the behavior of rejected requests. A deployment rehearsal should cover mixed versions and shutdown.

A modular service can keep the local transaction simple and the deployment modest. Splitting responsibilities among services may permit independent scaling or ownership, while introducing additional network failures and consistency boundaries. Compare designs against the same promises and operating costs. The architecture is most persuasive when its limitations can be stated as clearly as its successes.

## The account of a failed passage

Suppose the first caller's response disappears after commit. The second attempt reaches another instance. It must find the same scoped result in durable storage and compare the meaning of the request. If the record is still being created, the service follows its declared wait or in-progress policy. A local cache of completed replies may assist, but cannot be the sole witness to a result written on another instance.

Now suppose a second caller uses a different key for the same seat. The key constraint cannot settle the contest. The seat constraint or other chosen transaction protocol must do so. Record the resulting conflict according to the contract, and make a repeated request with that key behave consistently within the retention period.

Finally, suppose the relay stops after the recipient has accepted the event. Recovery may deliver it again. The consumer must protect its own effect with its own transaction. An end-to-end claim of exactly one effect requires stating which effects are covered, for how long, and which independent systems participate. The local commit alone supplies no such universal assurance.

## Tables of the inquiry

The table follows one successful operation and states the limits of each boundary.

| Boundary | Action | Responsibility and limitation |
| --- | --- | --- |
| Edge and transport | Enforce configured connection/body limits; parse a request | A parsed request is not yet authorized or a valid reservation. |
| Identity and policy | Establish principal and authorize this account for the event | Trust only validated identity from a configured source; apply policy on every path. |
| Admission | Acquire a bounded permit within the remaining deadline | The permit limits its defined region; it does not necessarily bound buffered bodies or external work. |
| Application/domain | Validate labels, form a scoped key and canonical request representation | Syntax validation does not establish seat availability. |
| Database | Atomically record the reservation, idempotency result and outbox event | Uniqueness and transaction scope protect local invariants; external delivery remains separate. |
| Response and relay | Return the stored outcome; a relay later sends the event | The response can be lost after commit; relay delivery can duplicate. |
| Telemetry | Record bounded outcomes and timings across the operation | Sampling and telemetry failures limit what can be inferred from missing data. |

## Authorities and related examples

- [Contemporary edition of this chapter](../T76-rust-backend/22-integrated-architecture.md)

---

**[← Previous](21-durable-work.md) · [Index](README.md) · [Next →](23-channels-and-workers.md)**
