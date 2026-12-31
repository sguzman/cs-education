**[Rust backend architecture · Formal academic edition](README.md) / 19 · Performance investigation and capacity decisions / Entry 20 of 26**

**[← Previous](18-observability.md) · [Index](README.md) · [Next →](20-service-security-operations.md)**

---

# 19 · Performance investigation and capacity decisions

A claim concerning performance requires a specified workload, a measurement and a basis of comparison. “The async rewrite is faster” leaves open whether it improved throughput, reduced a latency percentile, changed the error rate, or simply measured a different configuration. This chapter develops an investigation from an observed regression to a defensible decision, using the reservation service as the running example.

## Define the operation and its budget

Suppose that the objective is the successful completion of 99% of eligible reservation requests within 500 milliseconds. Break a request into an illustrative budget: 20 ms for validation and authorization, 40 ms for admission, 60 ms for pool acquisition, 250 ms for the database operation and the remainder for serialization, network and margin. These numbers are design targets, not measurements. Real stages overlap in some designs, and summing independently measured percentiles does not produce a mathematically valid end-to-end percentile.

Measure end-to-end latency directly, then use stage durations to investigate. Record error and timeout rates with latency: a candidate that responds quickly by rejecting half the traffic may have an excellent latency distribution for successes but worse service behavior. Also record offered load and completed throughput. If the load generator waits for each response before issuing the next request, rising latency can reduce offered load and hide the queueing pressure that a real independent arrival stream would produce. Select a load model appropriate to the question and document its limitations.

## Establish a reproducible baseline

A reproducible baseline records the source revision, build profile, toolchain, resource limits, deployment size, database state, pool settings, client placement and request mix. Warm-up can matter for caches, connection pools and runtime initialization. Keep the warm-up policy consistent; do not discard slow samples merely because they make the candidate look worse.

Run repeated baseline measurements and quantify variability before attributing a small change to the code. A second noisy tenant on shared infrastructure can affect results. Keep raw samples or sufficiently detailed histograms and record the interval, throughput and failures. A comparison on a different data set or with a different concurrency limit is still useful for exploration, but it is not an isolated estimate of the code change's effect.

The load test itself needs scrutiny. A client can saturate its own CPU or sockets before the service reaches capacity. Network placement can add latency. A seed database that fits entirely in memory may behave differently from the intended data set. Check generator utilization and service resource use, and state what the tested environment does and does not represent.

The [recorded in-memory measurement](../T76-rust-backend/examples/reservation-lab/measurement-2026-12-26.md) applies these reporting principles to three observed CI runs. It is not an end-to-end service benchmark. The [loopback comparison](../T76-rust-backend/examples/reservation-lab/http-measurement-2026-12-26.md) extends the boundary to a local TCP client and a toy request handler, and compares two idle polling delays.

## Diagnose a regression step by step

Suppose that, at an unchanged offered workload, a release raises p99 latency from 220 to 750 milliseconds while throughput and error rate initially remain stable. First confirm the measurement definitions, traffic mix and deployment window. Next, compare request-stage histograms. If pool acquisition time rises and query execution time remains similar, inspect active connections, queue depth, transaction duration and database saturation. A connection may be held during work outside the SQL query, so a stable query timer does not prove that connection occupancy is unchanged.

The next step is to compare traces from slow and fast requests. If the new code holds a connection while awaiting an unrelated network call, it increases occupancy and can create pool wait. A code review can corroborate that mechanism; a controlled change that releases the connection before the unrelated call can test the hypothesis, provided doing so does not break transaction correctness. Measure the candidate under the same workload. Also test concurrency and failure semantics: shortening a transaction must not split operations that need an atomic boundary.

Alternatively, a CPU profile might show repeated serialization on an executor worker. A profile is sampled evidence about where time was spent under a particular workload, not proof that every occurrence is a defect. Distinguish CPU time from waiting, and compare profiles over representative periods. If workers are blocked on synchronous I/O, a CPU flame graph alone can underrepresent the waiting time; runtime and system-level evidence may be needed.

## Work through a release regression

The following figures describe an illustrative incident rather than measurements from the lab. Consider three comparable windows of 10,000 eligible requests each. A service objective requires 99% to succeed within 500 ms.

| Window | Within objective | Request p99 | Mean query time | Peak pool use |
| --- | --- | --- | --- | --- |
| Baseline | 9,960 of 10,000 | 90 ms | 28 ms | 8 of 20 |
| Release | 9,720 of 10,000 | 580 ms | 30 ms | 20 of 20 |
| Candidate | 9,950 of 10,000 | 98 ms | 29 ms | 9 of 20 |

The release misses the objective by 180 requests. Query time changes little, while peak pool use reaches the limit. One hypothesis is that the new release holds connections longer. Another is that short bursts or another application increased demand on the same database. A third is that the client mix changed. The table alone cannot distinguish them.

A representative synthetic trace illustrates the first hypothesis. Its stages are sequential, so these particular durations can be added.

| Stage | Baseline trace | Release trace |
| --- | --- | --- |
| Admission | 5 ms | 6 ms |
| Pool acquisition | 17 ms | 285 ms |
| Query and commit | 28 ms | 30 ms |
| Notification wait | 0 ms | 160 ms |
| Response | 8 ms | 9 ms |
| Total | 58 ms | 490 ms |

The trace is one request, not a decomposition of p99. Inspect a population of connection-hold spans and compare arrival mix, database activity and scheduler metrics across the windows. Suppose code review shows the release retains the connection while waiting for a notification after commit. Moving the connection release before that wait is a plausible candidate if the notification no longer needs the connection. If notification must survive a crash, the design also needs the durable handoff described in chapter 21.

The candidate window in this hypothetical example returns inside the objective. That supports the hypothesis only if workload and measurement boundaries were comparable. Check conflict and timeout rates, reservation and notification correctness, and database utilization before rollout. If those checks fail, pause the rollout and investigate the difference. The example does not claim that shortening a connection lifetime always improves latency.

## Contention and allocation tradeoffs

A shared cache guarded by a single mutex may perform well at low load while serializing numerous requests under contention. Sharding, a read-write lock, immutable snapshots or per-key coordination may help depending on access patterns, but each changes complexity and semantics. Measure time waiting for the lock and critical-section duration; do not infer contention from the existence of a lock alone. Replacing it with atomics is appropriate only when the invariant can actually be expressed with those atomic operations and memory-ordering requirements.

Allocations matter when their frequency, size, lifetime or copying costs are material. Borrowing a large buffer to avoid a small copy can retain the buffer longer and increase peak memory. Pooling can reduce allocation rate while increasing retained memory or introducing synchronization. Optimizing one function's microbenchmark may not improve end-to-end latency if it is not on the dominant path.

## Capacity and safe rollout

Capacity may be examined by increasing offered load until successful throughput ceases to rise proportionally and latency or failures increase. That point is workload-specific and may change with instance count, dependency limits and data distribution. Plan headroom for bursts and failure of an instance or dependency. A connection limit must be considered across all instances: twenty connections on each of ten replicas can consume 200 database connections before other clients are counted.

A staged rollout can compare the candidate with the baseline on a limited portion of traffic while watching error rate, latency, resource consumption and business invariants. The comparison needs enough comparable traffic and a clear stop condition. Rollback may be unsafe after an incompatible data migration, so deployment and schema plans must agree. A canary reduces exposure; it cannot establish correctness for workloads it did not receive.

If an optimization changes a query or concurrency policy, check correctness and capacity together. A smaller connection pool can protect the database but increase queue wait; a cache can reduce reads while introducing staleness. The decision should state the measured benefit, cost, conditions and remaining uncertainty. The [OpenTelemetry signals documentation](https://opentelemetry.io/docs/concepts/signals/) and [PostgreSQL's performance tips](https://www.postgresql.org/docs/current/performance-tips.html) provide implementation context for the measurements and query analysis described here.

## Analytical synthesis

A performance comparison is meaningful when the workload, environment and measured outcome are sufficiently comparable. An improvement in one stage may expose a limit in another, so a decision should consider successful throughput, latency and failure together. The illustrative figures in this chapter do not constitute measurements of a production service.

---

**[← Previous](18-observability.md) · [Index](README.md) · [Next →](20-service-security-operations.md)**
