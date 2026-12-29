**[Rust backend architecture · Reader-centered edition](README.md) / 22 · An integrated service design and review / Entry 23 of 26**

**[← Previous](21-durable-work.md) · [Index](README.md) · [Next →](23-channels-and-workers.md)**

---

# 22 · An integrated service design and review

We now have enough pieces to review a service as a whole. We'll trace a successful reservation, a duplicate, overload and shutdown, paying attention to the limits of the evidence at each boundary. This is a worked design under stated assumptions, and a production deployment would need its own verification.

## Requirements before components

Begin with the rules the service must preserve. A seat has at most one active committed reservation, and only an authorized account may request or inspect its own reservation. A client retrying the same operation after a lost response should recover the original result while its idempotency record is retained. When a reservation commits, the system should eventually attempt to notify the customer. The service should remain responsive under bounded load and reject or defer excess work according to a documented policy.

These requirements leave decisions open. Does a canceled reservation free the seat immediately? Can a staff member reserve on behalf of a customer? How long is a retry key retained? What delivery delay is acceptable for notification? The design must answer those questions with its product owner. The following example assumes one active reservation per event and seat, a key scoped to account and endpoint, and a durable notification event that may be delivered more than once.

## Trace one successful operation

| Boundary | Action | Responsibility and limitation |
| --- | --- | --- |
| Edge and transport | Enforce configured connection/body limits; parse a request | A parsed request is not yet authorized or a valid reservation. |
| Identity and policy | Establish principal and authorize this account for the event | Trust only validated identity from a configured source; apply policy on every path. |
| Admission | Acquire a bounded permit within the remaining deadline | The permit limits its defined region; it does not necessarily bound buffered bodies or external work. |
| Application/domain | Validate labels, form a scoped key and canonical request representation | Syntax validation does not establish seat availability. |
| Database | Atomically record the reservation, idempotency result and outbox event | Uniqueness and transaction scope protect local invariants; external delivery remains separate. |
| Response and relay | Return the stored outcome; a relay later sends the event | The response can be lost after commit; relay delivery can duplicate. |
| Telemetry | Record bounded outcomes and timings across the operation | Sampling and telemetry failures limit what can be inferred from missing data. |

A uniqueness constraint for the seat is the final arbiter of competing inserts across service instances. Another uniqueness constraint on the scoped idempotency key coordinates duplicate submissions. The application must distinguish their violations. The database transaction records the outcome needed for a retry. A relay sends the outbox event using a stable event ID; the consumer's duplicate policy is specified separately.

## Trace a duplicate and a competing request

Now let client A lose the reply after key `K` commits for seat A7. Its retry must pass authorization and match the stored request before receiving the recorded result. A retry with K and a different seat is rejected according to the API contract. This behavior assumes the key has not expired and the store is available.

Client B submits a different key for A7. B's request is a different operation, so idempotency deduplication must not merge it with A's. The seat constraint prevents two committed reservations. The application maps the specific seat conflict to its documented conflict outcome; it does not label every database failure as a seat conflict. Whether B's conflict result is stored under B's idempotency key is a product and protocol decision that should be explicit, including the consequences if the seat becomes available later.

## Trace overload and shutdown

During a burst, all admission permits may be busy. The service needs a bounded waiting or rejection policy and must record what happened. New requests are rejected promptly or wait in a bounded queue under a deadline, depending on the chosen policy. Metrics report offered requests, admitted requests, rejections, queue age and completion outcomes. A retry response cannot create capacity, so clients must use a bounded retry policy appropriate to the operation.

A deployment begins while some transactions are active. The instance becomes unready under the deployment platform's semantics, stops new admission and waits for tracked work within a drain deadline. If a write's response disappears during shutdown, the client uses the same key to recover. If the process is killed, the database transaction either commits or rolls back according to its actual state; a client that lost the commit response may need to query the durable key result. The outbox relay resumes work after recovery, and consumers tolerate documented duplicate delivery.

## Decide what evidence is sufficient

Choose evidence for each claim. Unit tests can inspect domain decisions, while integration tests can examine competing writes and durable recovery. Integration tests using the real selected database can run competing seat writes, duplicate keys, transaction rollback and outbox recovery. An authorization test must verify that another account cannot retrieve a stored idempotency result. Controlled failure injection can simulate a lost response after commit and a relay crash after downstream acceptance. A load test measures admission behavior, throughput, error rate and latency for the documented workload.

Those tests have boundaries. A local database test does not establish production failover behavior. A mock notification provider cannot establish that an actual provider honors its idempotency contract. One load test cannot establish capacity for every traffic mix. Review the schema, transaction and task ownership in addition to observed tests, and record which external assumptions require their own verification.

## Evaluate alternative designs

Compare the alternatives at the boundary they actually protect. A process-local lock cannot enforce uniqueness across replicas, and a direct notification can be lost after commit. An outbox improves durability at the cost of a relay, lag, monitoring and duplicate-handling requirements. A very high admission limit can improve utilization at low contention but worsen queueing and database overload. These alternatives should be judged against the specified correctness and service objectives, not against a universal preference for more layers.

The design review is complete only when its assumptions and open decisions are visible: data retention, authorization policy, migration and rollback compatibility, provider guarantees, retry budgets, operational ownership and tested failure boundaries. The [track criteria](../../docs/proficiency/T76-rust-backend-architecture.md) describe the intended working knowledge. Reading this case study supports understanding; it does not itself establish implementation skill or a proficiency grade.

## How the pieces fit

Review each guarantee against the component that can enforce it. The database protects the seat invariant, the request protocol recovers a result and the durable handoff survives a sender crash.

---

**[← Previous](21-durable-work.md) · [Index](README.md) · [Next →](23-channels-and-workers.md)**
