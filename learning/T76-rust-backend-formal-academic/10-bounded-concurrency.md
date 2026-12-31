**[Rust backend architecture · Formal academic edition](README.md) / 10 · Bounded concurrency and overload / Entry 11 of 26**

**[← Previous](09-task-scheduling.md) · [Index](README.md) · [Next →](11-cancellation-shutdown.md)**

---

# 10 · Bounded concurrency and overload

A service that is correct for an isolated request may fail under an excessive concurrence of requests. The database may have a fixed connection limit, memory may fill with waiting tasks, or requests may expire after doing expensive work whose results nobody can use. These are not separate from architecture: a useful service contract needs to describe what happens when demand exceeds capacity.

The purpose of bounded concurrency is to make resource consumption and waiting behaviour deliberate. An early rejection that communicates an appropriate retry policy may serve a client better than admission to a queue from which the deadline cannot be met.

## Concurrency, throughput and waiting

**Concurrency** measures the number of operations in progress, **throughput** the rate of completion, and **latency** the elapsed time for an individual operation, including waiting and execution. A throughput of 80 requests per second describes a rate of completion, whereas the latency of one request may be measured in milliseconds. Increasing concurrency can raise throughput while resources were underused, but it can also increase waiting and contention after a bottleneck is saturated.

Suppose that a reservation service has ten database connections and that each transaction occupies one for an average of 100 milliseconds. In an idealized steady state, ten independent connections each completing ten transactions per second suggest an upper bound of approximately 100 completions per second. Database CPU, locks, network delay, variation in transaction duration, other database users and pool overhead may all reduce actual capacity. The arithmetic establishes no measured capacity and provides no additional connections merely because 2,000 transactions are started.

If requests arrive at 120 per second and sustainable completions are limited to 100, the backlog grows by approximately 20 requests per second until conditions change. A finite queue fills, whereas an unbounded queue eventually encounters some other resource limit. Bursts may be absorbed for a time, but an indefinitely positive imbalance cannot be accommodated by queueing alone.

Little's Law relates long-run averages in a stable system. With consistent populations and boundaries, the average number of items in the system `L` equals the arrival rate `λ` multiplied by the average time in the system `W`. At 80 completions per second and 0.2 seconds in the system, the average population is approximately 16. This relation neither specifies an exact semaphore size nor predicts a percentile. Its steady-state assumptions may fail during rapidly growing overload.

## The hidden queue in a task-per-request design

An HTTP server may schedule a task for each accepted request. If each task immediately waits for a connection, the pool bounds active database use while leaving a much larger population waiting for a slot. Each waiting task may retain a request body, captured data, tracing context and timers. The pool's bound consequently leaves open the amount of memory consumed before a connection is acquired.

The sequence may be distinguished into four stages.

1. Accept a request and read some input.
2. Obtain permission to begin the expensive operation.
3. Acquire a database connection and execute the transaction.
4. Return a response and release the resources.

Each stage may have its own queue, limit and deadline. If a large request body has already been buffered before admission, a semaphore around the database operation cannot prevent that earlier consumption of memory. Body-size limits, connection limits and database permits govern different boundaries.

## Permits express a concurrency limit

A semaphore maintains a finite supply of permits. An operation acquires a permit before entering the protected region and releases it upon departure. In Tokio the permit guard releases its permit when dropped, so ordinary scope exit also covers early returns and error propagation.

```rust,ignore
// Schematic: choose application-specific error and response types.
let permit = match limiter.try_acquire() {
    Ok(permit) => permit,
    Err(_) => return Err(ServiceError::Overloaded),
};

let result = reserve_seat(request).await;
drop(permit); // the protected operation has ended
result
```

The `try_acquire` operation does not wait for a permit. The example therefore rejects work immediately when permits are unavailable. A production handler needs a defined protocol response for `Overloaded` and may need to distinguish unavailability from a closed semaphore. The intended scope of the permit also matters. Holding it during response formatting may reduce database concurrency unnecessarily, whereas releasing it before the protected work has ended defeats the bound.

An asynchronous acquisition may instead await a permit. Brief queueing can improve utilization during a short burst, although the population of waiting tasks may itself grow without bound. Admission consequently needs a deadline and a separate limit on waiting requests, or an explicitly bounded queue. Cancellation should release resources owned by the waiter. [Tokio's `Semaphore` documentation](https://docs.rs/tokio/latest/tokio/sync/struct.Semaphore.html) specifies permit and queueing behaviour.

## A queue needs a policy, not just a size

Consider a service with 20 permits for expensive operations and room for 40 additional requests. Suppose that a request has 500 milliseconds from arrival to response. A queue wait of 480 milliseconds leaves only 20 for the transaction and response. Further execution may add load with little prospect of meeting the contract.

One policy rejects requests at a full queue; another permits waiting only while a useful portion of the deadline remains. A third separates quick reads from expensive exports, preventing an export batch from occupying every reservation slot. Immediate rejection favours low latency for admitted work, whereas some queueing may absorb a brief burst. The appropriate limit must be measured under representative load and reconsidered as the workload or infrastructure changes.

A finite queue does not in itself establish fairness among tenants. FIFO ordering protects earlier arrivals but may allow one tenant's burst to delay others. Per-tenant limits or separate capacity pools can improve isolation at the cost of tuning and potentially unused capacity. Priority policies must specify the treatment of starvation and which work may preempt other work.

## Timeouts do not erase the work

Suppose that a handler waits 300 milliseconds for a permit, starts a transaction and times out after a further 200 milliseconds. If the transaction has reached the database, the driver's cancellation and connection behaviour must be understood. If an independently spawned task owns the work, dropping the wait may leave the task running. The permit must remain with the work until the protected operation ends.

The ownership of the permit is thus part of the resource bound. A permit held by the task normally remains occupied throughout the task's lifetime. Where work is transferred to an external system, a local permit alone cannot establish that the remote operation has stopped. Uncertain effects still require recovery and reconciliation. [Chapter 11](11-cancellation-shutdown.md) examines the corresponding lifetimes during shutdown.

## Retries can feed the queue

Assume that 100 initial requests arrive per second and that one quarter time out. If each timed-out caller immediately retries once, offered load may rise to 125 attempts per second, although the number of logical user operations remains 100. Further failures may induce further retries. Counting attempts without distinguishing logical operations obscures the amplification.

A retry policy requires a limit, a shared deadline and an operation that can safely be repeated. Backoff and jitter distribute attempts over time without increasing capacity. Clients require a documented response to rejection and should avoid synchronized retries. For writes, safety depends upon an actual idempotency protocol.

## Measuring and setting a limit

The selection of a limit begins with identification of the scarce resource and its owner. The resource may consist of database connections, CPU time, a partner's quota, memory or a combination of these. Arrival and completion rates, queue depth and age, active permits, rejections, timeouts and resource use should be measured. Latencies should be examined as distributions, since averages can conceal a small population of long waits.

Representative controlled loads should preserve the significant properties of production traffic, including endpoint mix, payload sizes, dependency latency, timeouts, retries and contention. Offered load can then be increased gradually while throughput, tail latency and failures are observed. A limit below the unstable region may provide headroom, although its value is workload-specific. Changes in hardware, queries, deployment size or traffic warrant renewed measurement.

A process-local limit must be interpreted at deployment scale. Ten permits on each of eight instances allow up to 80 concurrent operations, before other database clients are counted. Increasing the frontend instance count may therefore aggravate a shared database's resource pressure. A global limit, in turn, introduces a dependency whose failure policy must be specified.

The design is successful when it protects the constrained resource, preserves useful work under bursts and makes overload visible. It cannot promise capacity that does not exist. The [Tokio channels tutorial](https://tokio.rs/tokio/tutorial/channels) provides one building block for message-based coordination; its queue capacity and the application's admission policy still need to be chosen deliberately.

## Analytical synthesis

A concurrency bound has meaning only with respect to the resource and lifetime it governs. A permit released when a caller abandons its wait may cease to constrain work that continues independently. The admission policy must therefore follow the actual ownership of the protected operation.

---

**[← Previous](09-task-scheduling.md) · [Index](README.md) · [Next →](11-cancellation-shutdown.md)**
