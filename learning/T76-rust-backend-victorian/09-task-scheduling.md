**[Victorian reading edition](README.md) / 09 · Entry 10 of 26**

**[← Previous](08-reservation-service.md) · [Index](README.md) · [Next →](10-bounded-concurrency.md)**

# 09 · From futures to the scheduling of tasks

It is among the singular economies of an asynchronous service that a great multitude of inquiries may be in progress while comparatively few workers are employed. To understand how this is possible, follow the work at the moment when one inquiry can proceed no further without an answer from elsewhere.

## The future, the task and the executor

A future is a value representing a computation which can be polled. Its output describes what will be produced if it completes. The future may retain the progress already made, such as the portion of a request which has been encoded. A task is the unit which the runtime schedules. It may contain a handler future, a database future and a socket future nested one within another. The nesting does not create three independently scheduled tasks.

An executor polls runnable tasks. One worker can interleave the progress of many tasks while they wait for I/O. Several workers can also execute distinct tasks at the same instant. The first arrangement is concurrency through overlapping waits. The second permits parallel execution of ordinary instructions. The number of pending sockets does not tell us the number of threads in use.

## A request in five moments

At first the handler reaches a database query and polls the driver future. The driver has no result ready. It arranges for a wakeup and returns Pending, which permits the enclosing task to yield its worker.

Next the database sends a response. The I/O machinery observes readiness and wakes the task. The task has become eligible for another poll. The executor may not run it immediately, particularly when other work is ready.

At the next poll the driver attempts to read and decode the response. Readiness is a reason to try, and the attempt can still find no progress possible. Once the driver returns Ready, the handler continues after the await. It may finish within that poll or suspend again at another pending operation.

A custom future must arrange notification using the current waker. The interval between checking readiness and registering interest is delicate. If the event occurs in that interval and the notification is lost, a task may remain asleep despite the resource being ready. Existing runtime primitives ordinarily carry this burden more safely than application code.

## Three ways of arranging work

The first schematic example below awaits the event before calling the user lookup. The second uses Tokio's join macro to poll both branches within the current task. With independent waits of 120 and 80 milliseconds, the first arrangement takes about 200 milliseconds in an idealized account. The second may approach 120 milliseconds when both begin promptly and do not contend for a resource. These are illustrative durations, and neither arrangement promises them.

The question mark in the joined example is applied after both branches complete. A try-join arrangement can return early on an error and drop an unfinished branch. Whether that is desirable depends upon the branch's effects and cancellation behavior.

The third paper spawns the event lookup. The resulting join handle represents separately scheduled work. The two question marks at its end deal with different failures, the join itself and the operation's own result. Their error types must be converted appropriately. If the user lookup fails first and the handle is dropped, the event task can continue. A spawn therefore introduces an obligation to decide who owns the task's lifetime.

## When a worker cannot serve another task

The final example calls a synchronous rendering function inside an async function. Until that call returns, the worker cannot poll a neighbor on that thread. An await whose future is already ready need not yield either. A long loop can monopolize a poll without any blocking system call.

Spawn-blocking moves blocking work to a different pool. It does not make CPU time unlimited or make a running closure safely preemptible. Bound admission to sustained computation and consider a dedicated compute pool. Measure scheduler delay as well as external I/O wait. A short database query can be surrounded by a long wait for a connection or a worker.

In a multithreaded Tokio spawn, the future and its output must satisfy the API's Send and lifetime bounds. A static bound excludes short-lived borrowed data from the independently owned task. It does not require the task to live forever. A local executor can accommodate some non-Send futures on one thread, where blocking remains a concern.

## The wakeup and the worker

There is a useful economy in distinguishing a signal from an undertaking. A wakeup signifies that the executor ought to give the task another opportunity. Of the result itself it carries no account. Several wakeups may be combined, and a task may be polled for reasons other than the readiness of the particular resource one has in mind. A future must therefore examine its state again when polled.

In a custom future, consider the sequence in which a resource becomes ready just after the task checks it but just before the task registers interest. Unless the registration and readiness protocol closes that interval, no later event may arrive to wake the task. This is a lost wakeup. A library primitive may supply an atomic registration protocol or require a second check. Follow that primitive's documented contract rather than inventing a notification scheme from the apparent order of two statements.

## An experiment in overlap

For a controlled comparison, replace the two inquiries by independent timed operations and record the elapsed time with a monotonic clock. Begin both from an equivalent state, repeat the trials and report their variation. Then give both inquiries access to a single permit. The second must wait for the first to release it, even when both futures are polled together. The difference reveals the effect of the scarce resource.

A further trial may arrange an early failure in one branch. A joined pair waits for both results before the question marks are applied. A try-join can finish at the first error and drop the unfinished branch. A separately spawned task requires an explicit decision about its handle and any effects already sent beyond the process. A fair comparison extends to the disposition of the unfinished work after failure, as well as to the time saved when all proceeds well.

## Reading the runtime's evidence

A task that spends a long interval between polls may be waiting for a resource, waiting for the executor, or both. A trace around the query alone cannot separate these causes. Record the pool wait and the query interval separately, and inspect runtime scheduling measurements when available. A CPU profile may reveal synchronous work hidden within an apparently asynchronous handler. Measure on the actual runtime configuration, since a current-thread executor and a multithreaded one offer different opportunities for other work to proceed.

## Working papers

The first three papers compare sequential, joined and spawned work. The last displays a synchronous call inside an async function. These passages are schematic and omit their surrounding application.

```rust,ignore
// Each line starts after the preceding await completes.
let event = load_event(event_id).await?;
let user = load_user(user_id).await?;
```

```rust,ignore
let (event_result, user_result) = tokio::join!(
    load_event(event_id),
    load_user(user_id),
);
let event = event_result?;
let user = user_result?;
```

```rust,ignore
let event_task = tokio::spawn(load_event_owned(event_id));
let user = load_user(user_id).await?;
let event = event_task.await??;
```

```rust,ignore
async fn render_preview(input: PreviewInput) -> Preview {
    let image = expensive_synchronous_render(input);
    store_preview(image).await
}
```

## Tables of the inquiry

| Moment | Handler and driver | Runtime and external system |
| --- | --- | --- |
| 1 | The executor polls the handler. The handler polls the database future. | A worker is executing this poll. |
| 2 | The driver cannot yet finish the query. It arranges for a wakeup when the relevant resource may progress and returns `Pending`. | The handler also returns `Pending`; its worker can poll another runnable task. |
| 3 | The database sends a response. | The I/O machinery observes readiness and wakes the task. |
| 4 | The executor later polls the task again. The driver attempts to read and decode the response. | A wake makes the task eligible to run; it does not promise immediate scheduling or completion. |
| 5 | Once the child returns `Ready`, the handler continues after the await and formats its response. | The poll finishes when it either completes or reaches another pending operation. |

## Authorities and related examples

- [standard library's `Future` documentation](https://doc.rust-lang.org/std/future/trait.Future.html)
- [Tokio's blocking-task documentation](https://docs.rs/tokio/latest/tokio/task/fn.spawn_blocking.html)
- [Tokio spawning tutorial](https://tokio.rs/tokio/tutorial/spawning)
- [`join!` documentation](https://docs.rs/tokio/latest/tokio/macro.join.html)
- [Tokio cancellation lab](../T76-rust-backend/examples/tokio-cancellation/README.md)
- [Contemporary edition of this chapter](../T76-rust-backend/09-task-scheduling.md)

---

**[← Previous](08-reservation-service.md) · [Index](README.md) · [Next →](10-bounded-concurrency.md)**
