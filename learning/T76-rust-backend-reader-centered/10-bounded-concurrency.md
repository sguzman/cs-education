**[Rust backend architecture · Reader-centered edition](README.md) / 10 · Bounded concurrency and overload / Entry 11 of 26**

**[← Previous](09-task-scheduling.md) · [Index](README.md) · [Next →](11-cancellation-shutdown.md)**

---

# 10 · Bounded concurrency and overload

A service that handles one request correctly can still fail when many arrive together. We'll follow the waiting work and decide where to put limits, so a busy service has a defined response when demand exceeds capacity.

The goal of bounded concurrency is not to guarantee that every request is accepted. It is to make resource use and waiting behavior deliberate. A rejection that arrives early and tells a client when to retry can be more useful than accepting work into a queue that cannot possibly meet its deadline.

## Concurrency, throughput and waiting

**Concurrency** is the number of operations in progress during an interval. **Throughput** is the rate of completed operations, such as 80 requests per second. **Latency** is the elapsed time for an individual operation, including waiting and execution. Increasing concurrency can raise throughput while resources were underused, but it can also increase waiting and contention after a bottleneck is saturated.

Suppose a reservation service owns a pool of ten database connections and each transaction occupies one connection for an average of 100 ms. In an idealized steady state, ten independent connections completing ten transactions per second each suggest an upper bound of about 100 completions per second. This is not a prediction of actual capacity: database CPU, locks, network delays, uneven request durations, other users of the database and pool overhead can all reduce it. The purpose of the arithmetic is to reveal that starting 2,000 transactions at once does not create 2,000 database connections.

If requests arrive at 120 per second while the system can sustainably finish only 100 per second, backlog grows by roughly 20 requests each second until something changes. A finite queue fills; an unbounded queue grows until a different resource becomes the limit. The real system is bursty, so short overload does not necessarily imply sustained failure, but no queue can absorb an indefinitely positive imbalance.

Little's Law relates long-run averages in a stable system: average items in a system `L` equals average arrival rate `λ` times average time in the system `W`, when the same population and boundaries are measured consistently. At 80 completed requests per second and an average in-system duration of 0.2 seconds, the average in-flight population is about 16. This is a relationship among averages under suitable steady-state conditions, not a formula for choosing the exact semaphore size or predicting a percentile. During rapidly growing overload the steady-state assumptions may not apply.

## The hidden queue in a task-per-request design

A task per request can conceal a queue. Even with a bounded connection pool, many tasks may be waiting for a slot. Each waiting task can hold a request body, captured data, tracing context, timers and other resources. The pool size limits one resource; it does not automatically bound all memory consumed before that resource is acquired.

Draw the sequence as four stages:

1. Accept a request and read some input.
2. Obtain permission to begin the expensive operation.
3. Acquire a database connection and execute the transaction.
4. Return a response and release the resources.

Each stage can have its own queue, limit and deadline. If the server has already buffered a large body before admission, a semaphore around step 3 cannot retroactively prevent that memory use. Body-size limits, connection limits and database permits address different boundaries.

## Permits express a concurrency limit

Think of a semaphore permit as permission to enter a limited region of work. The Tokio guard releases it when dropped. This is useful with early returns and error propagation because the normal scope exit path does not require a separate manual release.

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

`try_acquire` does not wait for a permit; this design sheds load immediately when all permits are in use. A production handler needs an explicit mapping from `Overloaded` to its protocol response and should distinguish a temporarily unavailable permit from a closed semaphore if that distinction matters. Also decide whether the permit protects only the database transaction or the whole request. Holding it while formatting a large response can reduce database concurrency for a period when no database work is happening. Releasing it before work actually finishes defeats the bound.

Alternatively, an async acquisition can wait for a permit. Waiting is useful when short bursts are normal and brief queueing improves utilization. But an async wait queue can itself grow, so bound the number of waiting requests elsewhere or choose a finite, explicitly controlled queue. Put a deadline on admission and ensure cancellation releases any resources owned by a canceled waiter. Tokio's [`Semaphore` documentation](https://docs.rs/tokio/latest/tokio/sync/struct.Semaphore.html) specifies permit behavior and queueing semantics for its API.

## A queue needs a policy, not just a size

Give the service 20 permits and space for 40 waiting requests. The queue still needs a policy for requests whose deadlines are nearly spent. Suppose a request has 500 ms from arrival to response. If its queue wait is already 480 ms, it has little time left for a database transaction and response. Continuing anyway may add load while offering almost no chance of meeting the contract.

One policy is to reject at the queue boundary when it is full. Another is to wait only while a useful portion of the deadline remains. A third separates quick reads from expensive exports so that a batch of exports cannot occupy all slots needed for reservations. These policies make different tradeoffs: immediate rejection favors low latency for admitted work, whereas some queueing can absorb a brief burst. The right limit is measured under representative load and revisited as workload or infrastructure changes.

A finite queue is not automatically fair in the product sense. FIFO ordering can protect earlier arrivals but let one tenant's burst delay everyone else. Per-tenant limits or separate capacity pools can improve isolation, at the cost of additional tuning and the possibility of leaving some capacity unused. Priority rules need an explicit policy for starvation and for the workload that is allowed to preempt another.

## Timeouts do not erase the work

A timeout after 300 milliseconds of waiting and 200 milliseconds of transaction work leaves a question about the work already sent. If the transaction was already sent to a database, the application must understand the driver's cancellation and connection behavior. If it was handed to an independently spawned task, dropping the wait may leave that task running. A permit owned by the running task must remain held until the protected work really ends; releasing the permit just because the client stopped waiting can allow more underlying work than intended.

This is why **ownership** of the permit and task is part of the resource limit. If the task owns the permit, the permit normally remains occupied for the task's lifetime. If work is handed to an external system, a local permit cannot by itself prove the external operation has stopped. Recovery and reconciliation remain necessary for uncertain remote effects. [Chapter 11](11-cancellation-shutdown.md) follows this lifetime through shutdown.

Picture a permit held by a spawned database job. The HTTP caller gives up, but the job is still running. If the caller releases the permit at that moment, another job can enter and the limit no longer describes the amount of work in progress. Put the permit with the work whose lifetime it is meant to bound.

## Retries can feed the queue

Imagine 100 new requests each second, with a quarter immediately retrying once after a timeout. The service now sees up to 125 attempts per second. Further failures can trigger more retries. Treating every attempt as independent hides this amplification.

A retry policy needs a limit, a shared overall deadline, and an operation safe to repeat. Backoff and jitter spread retry attempts; they do not create capacity. When the server rejects work, clients need a documented response and should avoid retrying immediately in lockstep. For writes, retry safety requires a real idempotency design, not merely the belief that the first attempt probably failed.

## Measuring and setting a limit

Start with the resource that runs out first. It might be connections, CPU time, a partner quota or memory. Measure arrival rate, completion rate, queue depth and age, active permits, rejection and timeout counts, and resource use. Track latencies as distributions. A rising queue can be an early signal, but averages alone can conceal a small group of requests waiting much longer.

Then run representative controlled loads. A useful load test preserves the important shape of production traffic: endpoint mix, payload sizes, dependency latency, timeouts, retry behavior and state contention. Increase offered load gradually, observe where throughput stops increasing, and inspect what happens to tail latency and failures. A limit chosen below the observed unstable region can provide headroom, but the number is workload-specific. Repeat after meaningful changes to hardware, queries, deployment count or traffic.

A process-local limit must be interpreted at deployment scale. Ten permits per instance across eight instances permit up to 80 concurrent operations from those instances, before counting any other clients. Scaling out the frontend without increasing shared database capacity can make the database problem worse. Conversely, a single global limit may itself become a dependency and requires its own failure policy.

The design is successful when it protects the constrained resource, preserves useful work under bursts and makes overload visible. It cannot promise capacity that does not exist. The [Tokio channels tutorial](https://tokio.rs/tokio/tutorial/channels) provides one building block for message-based coordination; its queue capacity and the application's admission policy still need to be chosen deliberately.

## How the pieces fit

Permits limit active work, while a queue holds work that has not entered. A deadline and a rejection policy determine whether that waiting work is still useful.

## Reflection

A busy service cannot make every caller wait indefinitely. Clear limits make the situation easier to reason about, even when some requests must be turned away.

---

**[← Previous](09-task-scheduling.md) · [Index](README.md) · [Next →](11-cancellation-shutdown.md)**
