**[Rust backend architecture · Formal academic edition](README.md) / 09 · From futures to scheduled tasks / Entry 10 of 26**

**[← Previous](08-reservation-service.md) · [Index](README.md) · [Next →](10-bounded-concurrency.md)**

---

# 09 · From futures to scheduled tasks

A service may sustain hundreds of operations in progress upon a much smaller number of worker threads. An operation unable to advance may release its worker for other ready work. Whether two computations execute simultaneously depends upon the executor, the available threads and the manner in which the program composes the operations.

The following account traces a request to the polling boundary and back, using the vocabulary established in [chapter 01](01-futures.md). Its object is to identify the source and limits of the handler's concurrency, including the conditions under which an apparently asynchronous service may cease to respond promptly.

## Three entities with different responsibilities

A **future** is a value representing a computation that may be polled. Its output type specifies the result it produces upon completion. The value may retain state, such as the portion of a request already encoded or the identity of a waiting child operation. Construction of the future implies neither the creation of a thread nor the execution of its async body.

A **task** is a unit scheduled by the runtime. It contains a top-level future and the bookkeeping required to wake and poll that future. A handler may await a database future which in turn awaits a socket read. The nesting of these futures does not, of itself, give rise to separate tasks.

An **executor** selects runnable tasks for polling. Subject to the runtime's rules and the thread-safety requirements of the tasks, a multithreaded executor may run different tasks upon different workers. A single-threaded executor can interleave tasks and overlap their I/O waits, although ordinary instructions cannot execute simultaneously upon that one thread.

The distinction has consequences for capacity. Ten thousand pending socket operations need not entail ten thousand operating-system threads. Conversely, a CPU-bound task that monopolizes a worker may delay unrelated tasks despite their use of asynchronous interfaces.

## Follow a poll through a handler

Suppose that the reservation handler has reached `query.await`. The sequence below abstracts from the connection management, buffering and protocol details of actual drivers.

| Moment | Handler and driver | Runtime and external system |
| --- | --- | --- |
| 1 | The executor polls the handler. The handler polls the database future. | A worker is executing this poll. |
| 2 | The driver cannot yet finish the query. It arranges for a wakeup when the relevant resource may progress and returns `Pending`. | The handler also returns `Pending`; its worker can poll another runnable task. |
| 3 | The database sends a response. | The I/O machinery observes readiness and wakes the task. |
| 4 | The executor later polls the task again. The driver attempts to read and decode the response. | A wake makes the task eligible to run; it does not promise immediate scheduling or completion. |
| 5 | Once the child returns `Ready`, the handler continues after the await and formats its response. | The poll finishes when it either completes or reaches another pending operation. |

An await is a possible point of suspension. If the child future is ready when polled, execution may continue within the same poll. If it is pending, the enclosing future may return control to the executor. Readiness is a notification that an operation may be attempted again, and a subsequent read may still find no data available.

The implementation of a custom future requires more than a promise of eventual notification. A future returning `Pending` must arrange to notify the current waker when progress becomes possible, and a race between testing readiness and registering interest can defeat that arrangement. Service code should ordinarily employ an existing runtime and I/O library. The [standard library's `Future` documentation](https://doc.rust-lang.org/std/future/trait.Future.html) specifies the contract of `poll` and the waker.

## Sequential, joined and spawned work

Suppose that a request requires both an event and the account of the requesting user. The operations are independent until their results are required together. Their composition may consequently take several forms.

```rust,ignore
// Each line starts after the preceding await completes.
let event = load_event(event_id).await?;
let user = load_user(user_id).await?;
```

If the first call takes 120 milliseconds and the second 80, sequential execution entails approximately 200 milliseconds of waiting, apart from local work and scheduling delays. The second function is called only after the first await completes. Such ordering is appropriate when the second call depends upon the first result or when the first failure should prevent the second call.

The alternative is to construct both futures before waiting for them:

```rust,ignore
let (event_result, user_result) = tokio::join!(
    load_event(event_id),
    load_user(user_id),
);
let event = event_result?;
let user = user_result?;
```

The `join!` macro polls the branches within the **current task**. If both calls begin promptly and spend most of their time waiting independently, the elapsed time may approach 120 milliseconds. Contention for a connection pool, executor load or a lengthy poll of one branch may increase that time. The branches are concurrent without constituting independently scheduled tasks capable of parallel execution within the one task. The question-mark operators in this example execute after both branches finish. The `try_join!` combinator has different early-return and cancellation consequences, discussed in [chapter 11](11-cancellation-shutdown.md).

Spawning creates a separately scheduled task:

```rust,ignore
let event_task = tokio::spawn(load_event_owned(event_id));
let user = load_user(user_id).await?;
let event = event_task.await??;
```

The snippets are schematic, since identifiers, argument types, error conversions and functions depend upon the application. The two question-mark operators represent distinct failure layers. Joining the spawned task may fail, and the operation within it may itself return an application error. The caller's error type must accommodate both or provide explicit conversions.

Spawning alters the ownership and lifecycle of the computation. If the user lookup fails at the question-mark operator, the join handle is dropped before it is awaited. Tokio then detaches the task, which may continue the event lookup. This behaviour may be intentional, but it differs from the lifetime of branches retained within the parent future. The spawning interface also requires the future and its output to satisfy the relevant `Send` and `'static` bounds. The latter excludes short-lived borrowed references without requiring the data to exist indefinitely. An `async move` block transfers its captures, including any references whose referents may still have limited lifetimes.

The [Tokio cancellation lab](../T76-rust-backend/examples/tokio-cancellation/README.md) illustrates these task-ownership distinctions with runnable tests; it does not model remote side effects.

## When a worker cannot make room

Consider an async handler that calls a synchronous library:

```rust,ignore
async fn render_preview(input: PreviewInput) -> Preview {
    let image = expensive_synchronous_render(input);
    store_preview(image).await
}
```

Although the function is asynchronous, the rendering call executes synchronously when the task is polled. Until the call returns, the worker cannot poll another task on that thread. If sufficient workers are occupied, timers and unrelated network tasks may be delayed. Blocking disk or network operations can produce the same result.

The `spawn_blocking` operation transfers blocking work to Tokio's blocking pool. It neither makes the computation nonblocking nor renders a running blocking function safely preemptible. The pool may grow to its configured limit and queue further work, so CPU-intensive jobs still require explicit concurrency control. Bounded admission or a separate compute pool may prevent rendering from consuming every core. [Tokio's blocking-task documentation](https://docs.rs/tokio/latest/tokio/task/fn.spawn_blocking.html) describes the interface.

A further case arises when a task continues to make progress without reaching a pending await. A large in-memory loop may remain within a single poll. Occasional yields may improve responsiveness, although their appropriate frequency depends upon the work and runtime. Measuring CPU use and bounding admitted work remain necessary, since the async keyword imposes no preemption.

## Diagnosing the timeline rather than guessing

Suppose that clients report one-second request latency while a database dashboard reports median query execution of 20 milliseconds. The observation leaves open several sources of delay. A request might spend 700 milliseconds awaiting a connection, incur delay in the driver or await another opportunity for its task to be polled.

The intervals from request start through admission, pool acquisition, query execution and response completion should be measured separately. Measurements must concern the same population and include errors and timeouts, since successful queries alone may exclude requests that expired before reaching the database. A trace connects events in one request, while a histogram describes their distribution across requests. Neither a low average nor one healthy trace establishes the condition of the latency tail.

A practical investigation compares competing explanations. Growth in queue and pool waits alongside stable query execution makes scarce admission or connections plausible contributors. Saturated CPU together with long stretches of synchronous computation makes executor starvation plausible. The observations guide further measurement without independently establishing the root cause. [Chapter 10](10-bounded-concurrency.md) develops the queueing question as an explicit design problem.

## References and limits

The [Tokio spawning tutorial](https://tokio.rs/tokio/tutorial/spawning) explains task bounds, and the [`join!` documentation](https://docs.rs/tokio/latest/tokio/macro.join.html) distinguishes concurrent branches in one task from separately spawned tasks. The examples above illustrate control flow; they omit a particular HTTP framework and database driver, and their numeric durations are hypothetical.

## Analytical synthesis

The distinction between readiness and execution accounts for delays that are invisible in a database's query duration. A task may become eligible to run before a worker is available to poll it. Separate measurements of admission, I/O and scheduling are consequently required to locate the interval in question.

---

**[← Previous](08-reservation-service.md) · [Index](README.md) · [Next →](10-bounded-concurrency.md)**
