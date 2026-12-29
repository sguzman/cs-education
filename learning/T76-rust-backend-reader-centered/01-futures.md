**[Rust backend architecture · Reader-centered edition](README.md) / 01 · Futures, polling and tasks / Entry 2 of 26**

**[← Previous](00-prologue.md) · [Index](README.md) · [Next →](02-shared-state.md)**

---

# 01 · Futures, polling and tasks

When you call an async function in Rust, you get a future, a value representing work that can progress when it is polled. The call constructs the future. To understand when the work happens, follow who polls it and what happens when the work has to wait.

## From a call to a result

Start with a small example, where you can see the difference between making a future and waiting for its value.

```rust
async fn double(value: u32) -> u32 {
    value * 2
}

async fn total() -> u32 {
    let future = double(7);
    future.await + 1
}
```

The call to `double(7)` creates a future. The await expression drives that future until it produces a value, subject to the executor polling the enclosing future. In this example the work can finish immediately when polled. A network operation may need to wait for a socket to become ready. The future can report that it is pending and arrange for the task to be woken when progress is possible.

A pending future must arrange an appropriate wakeup. A wakeup tells the executor that the task may be able to progress. It does not guarantee that the next poll will finish. The executor may poll the task again, and the future can remain pending if the required resource is still unavailable.

## What polling means

A poll gives the caller one of two answers. The future has finished, or it is still pending and must arrange to wake the task when progress may be possible. A pending result gives control back to the caller. The executor can then poll the task again. A wakeup can be coalesced with others, and a poll after a wakeup can still return pending.

Consider a socket read. On the first poll, no bytes may be available. The I/O machinery registers interest in readiness and the task yields. When the socket becomes ready, the runtime wakes the task. The next poll attempts the read again. Readiness is a signal to retry, so code must still handle the possibility that no progress can be made.

An await expression participates in this process within the enclosing future. It does not create a new task on its own. An async block that is constructed and immediately dropped generally never runs its body. Capturing or evaluating arguments before constructing the future can still have effects, so the distinction is about the async body.

## Sequential awaits

When you place two awaits in sequence, the second operation generally begins after the first finishes.

```rust,ignore
// Schematic: load_left and load_right stand for application functions.
async fn load_pair() -> (u32, u32) {
    let left = load_left().await;
    let right = load_right().await;
    (left, right)
}
```

Here `load_right` is called after the first await completes. If both operations are independent, a runtime facility such as `tokio::join!` can poll both within the same task. The operations can make progress while the other waits. They do not necessarily execute CPU instructions in parallel. If the second operation depends on the first result, sequential awaits express that dependency directly.

## Tasks and threads

It helps to keep two names apart here. A task is what the runtime schedules, while a thread is an operating-system resource. A multithreaded Tokio runtime can move a task between worker threads when the task is suspended, subject to the task's type requirements. Spawning a task does not create a dedicated thread.

A task that spends a long time computing without yielding can delay other tasks on the same worker. A blocking filesystem call can also occupy that worker while it waits. The runtime provides `spawn_blocking` for blocking work. Bound the number of such operations and consider a dedicated compute pool for sustained CPU work. Moving work to a blocking pool changes where the wait occurs. It does not make resource consumption unlimited.

## A request timeline

Follow a handler through validation, a database wait and response formatting. The wait can release the worker for other ready work. When the query becomes ready, a wakeup makes the first task eligible to be polled again. The time between readiness and resumption can matter under load, particularly when workers are busy.

A service should therefore distinguish time spent waiting for external I/O from time spent waiting to be scheduled. An async function can still perform synchronous work. The presence of `async` in a signature provides no guarantee that every operation inside it yields promptly.

## Spawning and type requirements

Spawning gives the runtime a separate task to schedule. That changes who owns the work and what data it may safely hold. In Tokio's multithreaded spawning API, the future must be Send and must not borrow short-lived caller data. Moving owned values into an async move block is a common way to satisfy the lifetime requirement. Moving a reference does not extend the lifetime of the data it points to.

A future may hold values across suspension points. If a non-Send value remains live across an await, moving that future between worker threads would be unsafe. The compiler can reject the spawn. A local executor can run some non-Send futures on one thread, but that choice changes the scheduling model and does not remove the need to avoid blocking.

A join handle lets the caller observe a spawned task's completion. Keep track of who owns the handle and who is responsible for shutdown. Detached work can otherwise outlive a request and continue consuming resources.

## Boundaries of the example

One detail in the arithmetic deserves a boundary of its own. The example leaves overflow handling out, and large inputs can overflow. The scheduling explanation does not require that arithmetic to be used in a production handler. Real services also need deadlines and error propagation, developed in the following chapters.

[The Rust async book](https://rust-lang.github.io/async-book/) develops futures and executors in more detail. [Tokio's spawning chapter](https://tokio.rs/tokio/tutorial/spawning) explains task creation.

## How the pieces fit

A future describes work, a task gives the runtime something to schedule, and a thread supplies execution time. When an await becomes pending, that distinction explains how another task can use the worker.

---

**[← Previous](00-prologue.md) · [Index](README.md) · [Next →](02-shared-state.md)**
