**[Victorian reading edition](README.md) / 10 · Entry 11 of 26**

**[← Previous](09-task-scheduling.md) · [Index](README.md) · [Next →](11-cancellation-shutdown.md)**

# 10 · Of bounded concurrency and the press of work

The dimensions of a waiting room become apparent on an evening when the house is full and the attendants are already engaged. A service likewise must reckon with the number of operations it can usefully undertake. An unbounded waiting room merely postpones the moment at which its dimensions become apparent.

## Three measures of demand

Concurrency is the number of operations in progress. Throughput is the number completed per unit of time. Latency is the time an individual operation spends in the chosen interval, including any wait within it. Greater concurrency can improve throughput while resources are idle. Once the scarce resource is saturated, further concurrency can increase waiting and contention.

Suppose ten database connections are available and each transaction occupies a connection for an average of 100 milliseconds. If the connections work independently and continuously, the simple capacity estimate is ten completions per second per connection, or about 100 in total. Database CPU, locks, network delay and other users can lower the actual rate. Two thousand tasks waiting for those connections cannot enlarge the pool.

If 120 requests arrive each second and only 100 can sustainably finish, the backlog grows by about 20 per second until a limit or failure intervenes. A short burst may be absorbed by the waiting room. Where the excess persists, each enlargement of the room merely puts off the hour at which it is full.

Little's Law relates averages for a stable population with consistently measured boundaries. At 80 completions per second and 0.2 seconds in the system, the average number in the system is about 16. The relation does not prescribe a semaphore size or predict a tail percentile. During an expanding backlog its steady-state assumptions may fail.

## The queue that has no name

An HTTP server may create a task for each request, only for every task to wait for a database connection. The pool limits active database work. It does not limit the number of waiting tasks, each of which can retain a body, a timer and tracing context. An admission gate placed after a large body has been buffered cannot undo that allocation.

Follow a request through reading, admission, connection acquisition, transaction and response. Each boundary may need a separate size or time limit. A body limit protects input memory. A permit protects a defined region of expensive work. A connection pool protects the number of connections used by its clients. None alone bounds all the others.

## The permit in the working paper

The schematic Rust passage acquires a permit without waiting. When none is available, the operation returns an overload outcome. A closed semaphore may require a different response from temporary exhaustion. The guard remains owned through the protected operation and is released on leaving scope, including an early return.

An alternative waits for a permit. A brief wait can absorb a burst, but the waiting population itself needs a bound. Suppose twenty permits serve forty additional queued requests and a request has 500 milliseconds in all. After 480 milliseconds in the queue, only twenty remain. Unless the remaining operation can plausibly finish in that time, admitting it may waste scarce capacity.

There remains the question of fairness. FIFO order may favour the earlier arrivals, while a single tenant’s burst may occupy the entire queue. Per-tenant limits or separate pools can protect other callers, at the cost of tuning and possible unused capacity. Priority policies must account for starvation.

## The life of the permit

A caller may cease waiting while the protected work continues. If a spawned task owns the permit, it can retain it until its work ends. If the caller releases it on timeout while the task continues, more than the intended number of operations can be active. A local permit cannot prove that an external system has stopped after a request was sent.

Retries can swell the traffic. Of 100 initial requests per second, suppose a quarter time out and each retries once. The service receives 125 attempts for 100 logical operations. Further retries can amplify the burden. Use a shared deadline, bounded attempts, backoff and jitter, and a retry-safe contract for writes.

## Choosing a limit from observation

Identify the scarce resource and measure arrival rate, successful completions, queue age, active permits, rejection and timeout counts. Increase offered load gradually with representative payloads, dependency delays and contention. Observe where throughput ceases to rise and where the tail grows. Leave headroom for bursts and failure.

A limit is usually local to an instance. Ten permits on each of eight instances allow up to eighty protected operations before other clients are counted. Scaling the front end can therefore increase pressure on a shared database. A global limiter may help in some designs, but it introduces a dependency whose own failure policy must be understood.

## Follow one permit through the service

In the working paper the attempt to acquire a permit occurs before the protected operation. The guard remains in the local scope through the await. On an ordinary return or cancellation of the owning future, destruction releases it. That observation concerns the local guard. If the operation has started an independent task or sent a command to a remote system, its work may continue after the guard has disappeared.

Suppose the stated limit is twenty and a request starts a detached job before its own deadline expires. If the request alone owns the permit, the timeout can return it to the pool while the job continues. A succession of such requests defeats the intended limit. Transfer ownership to the task that actually performs the protected work, or measure and limit that work at its true boundary. Where the remote operation cannot be canceled, state explicitly what the local limit can guarantee.

## A trial under a sudden press of work

Begin with a stable arrival rate and record accepted requests, completed requests, rejections, queue age and the time spent waiting for a connection. Increase the offered rate for a defined interval. Observe whether the queue drains after the burst. A queue that continues to grow at a steady offered rate indicates that the accepted work exceeds the available capacity, or that the assumed stability of the workload is false.

Measure logical operations separately from attempts. A client that retries every timeout may raise the offered rate precisely as the service becomes slow. In a test, retain the same idempotency key for a repeated write and compare the number of attempts with the number of committed operations. A service that rejects promptly can preserve useful throughput while a service that accepts every request exhausts its memory.

## Choosing where to reject

An early gate saves parsing and allocation but has less information about the work. A later gate can distinguish expensive operations, provided the earlier stages have their own bounds. A per-account policy requires an authenticated account and a bounded way to track it. State the order of the gates, the response at each and the effect of a closed limiter during shutdown. A limit chosen for one instance must be reconsidered when the number of instances changes.

## Working papers

This schematic passage shows the lifetime of an admission permit. Its application-specific types and operations are omitted.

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

## Authorities and related examples

- [`Semaphore` documentation](https://docs.rs/tokio/latest/tokio/sync/struct.Semaphore.html)
- [Tokio channels tutorial](https://tokio.rs/tokio/tutorial/channels)
- [Contemporary edition of this chapter](../T76-rust-backend/10-bounded-concurrency.md)

---

**[← Previous](09-task-scheduling.md) · [Index](README.md) · [Next →](11-cancellation-shutdown.md)**
