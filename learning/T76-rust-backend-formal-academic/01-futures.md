**[Rust backend architecture · Formal academic edition](README.md) / 01 · Futures, polling and tasks / Entry 2 of 26**

**[← Previous](00-prologue.md) · [Index](README.md) · [Next →](02-shared-state.md)**

---

# 01 · Futures, polling and tasks

A future represents a computation whose result may become available at a later point. In Rust, an async function returns a future. Calling the function constructs that value. Its body makes progress when the future is polled. This separation lets the caller decide when and where the work runs.

## From a call to a result

A small example exhibits the distinction between the construction of a future and the production of its result.

```rust
async fn double(value: u32) -> u32 {
    value * 2
}

async fn total() -> u32 {
    let future = double(7);
    future.await + 1
}
```

The expression `double(7)` constructs the future whose result is required by `total`. The enclosing future must itself be polled for the await to drive the computation. In this instance the result may be produced immediately. A network operation, by comparison, may return pending while arranging for the task to be awakened when the socket can make progress.

A wakeup indicates that a task may again be capable of progress. The executor may subsequently poll it, although the resource for which it waits need not remain available until that poll occurs.

## What polling means

The result of a poll is either a completed value or a pending indication. In the latter case control returns to the caller, and the future must arrange a wakeup when progress may be possible. Wakeups may be coalesced, and a subsequent poll may again return pending.

A socket read may find no bytes available on its first poll. The I/O machinery registers interest in readiness, allowing the task to yield. When readiness is reported, the executor can poll the task again and the read can be attempted. The notification warrants a further attempt without guaranteeing that bytes will be obtained.

An await expression participates in the polling of its enclosing future. It creates no separate task. An async block constructed and immediately dropped generally does not execute its body, although the evaluation of arguments or captures before construction may already have had effects.

## Sequential awaits

Successive await expressions ordinarily impose a corresponding sequence upon the operations they await.

```rust,ignore
// Schematic: load_left and load_right stand for application functions.
async fn load_pair() -> (u32, u32) {
    let left = load_left().await;
    let right = load_right().await;
    (left, right)
}
```

The call to `load_right` occurs after the first await has completed. When the operations are independent, `tokio::join!` may poll both within the same task, allowing their waits to overlap. This arrangement does not imply parallel execution of CPU instructions. Where the second operation depends upon the first result, the sequential form expresses that dependency directly.

## Tasks and threads

A task is a unit of work scheduled by the runtime. A thread, by contrast, is an operating-system execution resource. A multithreaded Tokio runtime may move a suspended task between worker threads when its type requirements permit. The creation of a task does not imply the creation of a dedicated thread.

A task that continues computing without yielding may delay other tasks assigned to the same worker. A blocking filesystem call may occupy the worker while it waits. Tokio's `spawn_blocking` moves such work to a blocking pool, whose use must still be bounded. Sustained CPU work may warrant a dedicated compute pool.

## A request timeline

Consider a handler that validates input, awaits a database query and subsequently formats a response. While the query is pending, the task may be suspended and another ready task may use the worker. A wakeup makes the first task eligible for polling once more. Under load, an appreciable interval may elapse between readiness and resumption.

The elapsed time attributable to external I/O should be distinguished from the time spent awaiting a scheduling opportunity. An async function may perform synchronous work, and its signature alone affords no assurance that each operation in its body will yield promptly.

## Spawning and type requirements

A spawned task is scheduled independently of the caller's subsequent awaits. Tokio's multithreaded spawning interface requires a `Send` future that does not borrow short-lived caller data. Moving owned values into an `async move` block may satisfy the lifetime requirement. The transfer of a reference, however, does not extend the lifetime of its referent.

Values retained by a future across suspension points contribute to its thread-safety requirements. If a non-`Send` value remains live across an await, the compiler may reject a spawn that would permit the future to move between worker threads. A local executor can accommodate certain non-`Send` futures on one thread, although blocking work remains a concern.

A join handle permits the caller to observe the completion of a spawned task. Responsibility for ownership of that handle and for shutdown should be assigned explicitly, since detached work may outlive the request and continue to consume resources.

## Boundaries of the example

The arithmetic example omits overflow handling. Multiplication may overflow for sufficiently large inputs, with behaviour dependent upon the operation and build settings. The scheduling distinction does not depend upon using this arithmetic in a production handler. The subsequent chapters address deadlines and error propagation.

[The Rust async book](https://rust-lang.github.io/async-book/) develops futures and executors in more detail. [Tokio's spawning chapter](https://tokio.rs/tokio/tutorial/spawning) explains task creation.

## Analytical synthesis

The distinction between construction and polling explains why the mere presence of an async expression does not establish concurrent execution. A future may complete in a single poll, or it may return pending and require a subsequent wakeup. The point of suspension, where one occurs, belongs to the behaviour of the awaited computation.

---

**[← Previous](00-prologue.md) · [Index](README.md) · [Next →](02-shared-state.md)**
