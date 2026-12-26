**[Rust backend architecture](README.md) / 09 · From futures to scheduled tasks / Entry 10 of 26**

**[← Previous](08-reservation-service.md) · [Index](README.md) · [Next →](10-bounded-concurrency.md)**

---

# 09 · From futures to scheduled tasks

A service can have hundreds of operations in flight with far fewer worker threads. That observation is sometimes expressed as “async makes requests parallel,” but the useful explanation is more precise. An operation that cannot currently advance can let a worker run something else. Whether two pieces of code actually execute at the same instant depends on the executor, the available threads, and the way the program combines the operations.

This chapter follows one request down to the polling boundary and back. It builds on [chapter 01](01-futures.md), which introduced the vocabulary. The purpose is to make it possible to look at a handler and predict where its concurrency comes from, where it does not, and why a seemingly asynchronous service can still become unresponsive.

## Three entities with different responsibilities

A **future** is a value representing a computation that can be polled. Its output type says what it produces if it completes. A future may hold state: for example, which part of a request has already been encoded or which child operation is currently waiting. A future is not automatically a thread and, when it is first constructed, its asynchronous body has not necessarily run.

A **task** is a unit the runtime schedules. A task contains a top-level future and bookkeeping that lets the runtime wake and poll it. One task may contain several nested futures: a handler future can await a database future, which in turn awaits a socket-read future. They do not become separate tasks merely because they are nested or because there are several `async fn` calls.

An **executor** decides which runnable tasks to poll. A multithreaded executor can run different tasks on different workers, subject to the runtime's rules and the tasks' thread-safety requirements. A single-threaded executor can interleave tasks but cannot execute two ordinary pieces of Rust code simultaneously on that one thread. Both arrangements can overlap I/O waits.

This distinction changes how we reason about capacity. Ten thousand pending socket operations do not imply ten thousand OS threads. Conversely, one CPU-bound task that monopolizes a worker can delay unrelated tasks even when those tasks use async APIs.

## Follow a poll through a handler

Imagine the reservation handler has reached `query.await`. The following timeline is illustrative; real drivers include connection management, buffering, and protocol details.

| Moment | Handler and driver | Runtime and external system |
| --- | --- | --- |
| 1 | The executor polls the handler. The handler polls the database future. | A worker is executing this poll. |
| 2 | The driver cannot yet finish the query. It arranges for a wakeup when the relevant resource may progress and returns `Pending`. | The handler also returns `Pending`; its worker can poll another runnable task. |
| 3 | The database sends a response. | The I/O machinery observes readiness and wakes the task. |
| 4 | The executor later polls the task again. The driver attempts to read and decode the response. | A wake makes the task eligible to run; it does not promise immediate scheduling or completion. |
| 5 | Once the child returns `Ready`, the handler continues after the await and formats its response. | The poll finishes when it either completes or reaches another pending operation. |

The last row matters: an `await` is a *possible* suspension point, not an instruction that always yields. If the awaited future is ready when polled, execution can continue in the same poll. If it is pending, the enclosing task can return control to its executor. The readiness notification is not the data itself; an attempted read can still discover that no data is currently available.

The contract for implementing a custom future is more subtle than simply saying “call wake eventually.” A future returning `Pending` must arrange a notification when it can make progress and must use the relevant current waker; races between checking readiness and registering interest require care. Most service code should use an existing runtime and I/O library rather than inventing this machinery. The [standard library's `Future` documentation](https://doc.rust-lang.org/std/future/trait.Future.html) describes `poll` and the waker contract.

## Sequential, joined and spawned work

Suppose a request needs an event and the requesting user's account. The operations are independent until both results are needed. There are several possible arrangements:

```rust,ignore
// Each line starts after the preceding await completes.
let event = load_event(event_id).await?;
let user = load_user(user_id).await?;
```

If the first call takes 120 ms and the second takes 80 ms, their elapsed waiting time is approximately 200 ms, ignoring local work and scheduling delays. The second function call occurs after the first await completes. That ordering can be useful when the second call requires information obtained from the first, or when the first failure should prevent the second request entirely.

Now construct both futures before waiting for them:

```rust,ignore
let (event_result, user_result) = tokio::join!(
    load_event(event_id),
    load_user(user_id),
);
let event = event_result?;
let user = user_result?;
```

`join!` polls these branches within the **current task**. If both calls spend most of their time waiting independently and both begin promptly, elapsed time may approach the longer wait, around 120 ms in this example. It can also be greater: the operations may contend for the same connection pool, the executor may be busy, or one branch may spend significant time in a single poll. `join!` is concurrent, but its branches are not independently scheduled tasks and cannot run in parallel within that one task. The `?` operators here execute after both branches finish; this example deliberately does not fail fast. A different combinator such as `try_join!` has different early-return and cancellation consequences, discussed in [chapter 11](11-cancellation-shutdown.md).

Spawning creates a separately scheduled task:

```rust,ignore
let event_task = tokio::spawn(load_event_owned(event_id));
let user = load_user(user_id).await?;
let event = event_task.await??;
```

These snippets are schematic: identifiers, argument types, error conversions and functions depend on the application. The two `?` operators in the last line represent two different failure layers: the spawned task's join can fail, and the operation inside it can return an application error. In real code those error types must be compatible with, or explicitly converted into, the caller's error type.

Spawning changes ownership and lifecycle, not merely speed. If loading the user fails at `?`, the join handle is dropped before it is awaited. In Tokio, dropping a `JoinHandle` detaches the task; the event load may continue. That may be intentional, but it is not the same behavior as keeping both branches within the parent future. Spawning also requires the spawned future and its output to meet the API's `Send` and `'static` bounds. `'static` means the task cannot contain a non-static borrowed reference that may expire while it is running; it does **not** mean the task or its data must live forever. `async move` transfers captures into the future, but moving a short-lived reference still leaves a short-lived reference.

The [Tokio cancellation lab](examples/tokio-cancellation/README.md) illustrates these task-ownership distinctions with runnable tests; it does not model remote side effects.

## When a worker cannot make room

Consider an async handler that calls a synchronous library:

```rust,ignore
async fn render_preview(input: PreviewInput) -> Preview {
    let image = expensive_synchronous_render(input);
    store_preview(image).await
}
```

The function is asynchronous as a whole, but the render runs synchronously when the task is polled. Until that call returns, the worker cannot poll other tasks on that thread. If enough workers are occupied, timers and unrelated network tasks can wait even if the machine is otherwise capable of accepting connections. A library that performs blocking disk or network I/O can have the same effect.

`spawn_blocking` moves blocking work to Tokio's blocking pool; it does not turn the computation into nonblocking I/O, nor does it make a running blocking function safely preemptible. That pool can grow up to its configured limit and queue additional work, so CPU-heavy jobs still require explicit concurrency control. A bounded admission mechanism or a separate compute pool can keep image rendering from consuming every core. See [Tokio's blocking-task documentation](https://docs.rs/tokio/latest/tokio/task/fn.spawn_blocking.html).

There is a second, less obvious case: a task may keep making progress without reaching a pending await. For example, a large in-memory loop can stay inside one poll. Yielding occasionally may improve responsiveness, but the right frequency depends on the work and runtime; it is not a substitute for measuring CPU use or bounding admitted work. Rust's `async` keyword by itself does not impose preemption.

## Diagnosing the timeline rather than guessing

Suppose clients report one-second request latency while a database dashboard shows median query execution of 20 ms. That observation does not prove the database is irrelevant. The request might wait 700 ms for a connection before the query starts, spend time in the driver, or be delayed before its task is polled again. It might also be blocked elsewhere.

Instrument the boundaries separately: request start, admission wait, pool acquisition, query duration, and response completion. Record durations for the same population of requests and include error and timeout counts; looking only at successful queries can hide the slowest requests that timed out before executing a query. A trace can join events for an individual request, while a histogram can describe the distribution across requests. Neither a low average nor one healthy trace establishes that tail latency is healthy.

A practical investigation compares two competing accounts. If queue and pool waits grow with load while query execution remains steady, scarce admission or connections are plausible contributors. If CPU is saturated and tasks spend long stretches doing synchronous computation, executor starvation is plausible. These observations guide further measurement; they do not identify a root cause by themselves. [Chapter 10](10-bounded-concurrency.md) turns the queueing question into an explicit design problem.

## References and limits

The [Tokio spawning tutorial](https://tokio.rs/tokio/tutorial/spawning) explains task bounds, and the [`join!` documentation](https://docs.rs/tokio/latest/tokio/macro.join.html) distinguishes concurrent branches in one task from separately spawned tasks. The examples above illustrate control flow; they omit a particular HTTP framework and database driver, and their numeric durations are hypothetical.

---

**[← Previous](08-reservation-service.md) · [Index](README.md) · [Next →](10-bounded-concurrency.md)**
