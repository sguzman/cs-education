**[Victorian reading edition](README.md) / 01 · Entry 2 of 26**

**[← Previous](00-prologue.md) · [Index](README.md) · [Next →](02-shared-state.md)**

# 01 · Of futures, polling and tasks

An inquiry may be prepared in every particular before the labour of answering it has commenced. In Rust, a call to an async function similarly produces a future. The body of that function makes progress when the future is polled. The distinction is useful because a caller may arrange work before deciding when to drive it.

## The act of polling

In the first working paper below, calling double with seven constructs a future. The await in total drives it as part of the enclosing future. Once polled, double can return fourteen immediately, and total can return fifteen. There need be no suspension between these steps. For arbitrary inputs the multiplication also raises an overflow question, whose answer depends on the operation and build settings.

The poll operation returns either Ready with a value or Pending. In the latter case the future must arrange for the current task to be woken when progress may become possible. A wakeup invites another poll. Whether the operation can then be completed is a question which the future must examine afresh.

Suppose a socket has no bytes available. The I/O machinery registers interest in readiness and the task returns control to the executor. When readiness is reported, the task may be polled again. Another attempt can still find no progress possible. A custom future must take particular care that a change between checking readiness and registering the waker is not lost.

## The order of inquiries

In the second paper, load_pair awaits the left inquiry before calling the right. If the first takes 120 milliseconds and the second 80, their waits add to approximately 200 milliseconds, apart from other work. The names of the two loading functions stand for application operations. Their definitions are omitted from the schematic example.

When the inquiries are independent, Tokio's join macro can poll both within the same task. Their waits may overlap, bringing the elapsed time nearer the longer wait. A shared connection pool or a long synchronous calculation can defeat that expectation. Awaiting one future after another is still the right choice when the second needs the first result.

## Tasks and the workers that serve them

An await does not itself create a task. A spawned Tokio task is independently scheduled and may move between worker threads when its type permits. The multithreaded spawn interface requires a Send future with a sufficiently long lifetime. Moving a reference into an async block does not lengthen the life of the value to which it refers.

A task which computes for a long interval without yielding can delay its neighbors. A blocking file or network call can occupy the worker throughout the wait. Tokio provides spawn_blocking for such operations, but its blocking pool has limits and a running closure cannot generally be stopped by aborting its handle. Sustained CPU work also needs an explicit concurrency budget.

Finally, a join handle gives its owner a means of observing the spawned task. Dropping that handle detaches the task in Tokio. The work may continue after the request which initiated it has gone away. An orderly service therefore records who is to observe its completion and who is responsible for its shutdown.

## An experiment with the first paper

Read the small arithmetic example twice. In the first reading, follow the construction of the outer future and notice which expressions are inside its body. In the second, follow the poll which reaches the inner future. The value fourteen is obtained from the argument seven, and the outer addition produces fifteen. Merely constructing the outer future does not perform that arithmetic. Arguments supplied to the call may, of course, have been evaluated already.

For a more searching trial, imagine that the inner operation must wait for a reply. The outer future retains enough state to continue from the suspension point. It does not begin the whole function afresh on every poll. A hand-written implementation must obey the polling contract, including the handling of wakeups. Ordinary application code can usually rely upon futures supplied by the runtime and its libraries.

## Distinguish suspension from scheduling

A future may be polled and finish without yielding. An await upon a ready value can pass immediately to the next statement. Conversely, a task may yield for reasons other than an external I/O wait. Here we must keep two accounts, one of the computation represented by the future, the other of the runtime’s decision to poll the enclosing task.

To compare the sequential and joined papers, first ask whether either operation requires the other's result. Then consider resource contention. Two independent calls which each need the sole available database connection cannot both occupy it at once. The ideal arithmetic of overlapping waits is a prediction under assumptions, and a measurement should state whether those assumptions held.

## Working papers

The first paper is self-contained arithmetic. The second is schematic and presumes the loading functions and Tokio environment described above.

```rust
async fn double(value: u32) -> u32 {
    value * 2
}

async fn total() -> u32 {
    let future = double(7);
    future.await + 1
}
```

```rust,ignore
// Schematic: load_left and load_right stand for application functions.
async fn load_pair() -> (u32, u32) {
    let left = load_left().await;
    let right = load_right().await;
    (left, right)
}
```

## Authorities and related examples

- [The Rust async book](https://rust-lang.github.io/async-book/)
- [Tokio's spawning chapter](https://tokio.rs/tokio/tutorial/spawning)
- [Contemporary edition of this chapter](../T76-rust-backend/01-futures.md)

---

**[← Previous](00-prologue.md) · [Index](README.md) · [Next →](02-shared-state.md)**
