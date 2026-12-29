**[Rust backend architecture · Reader-centered edition](README.md) / 03 · Deadlines, cancellation and uncertain outcomes / Entry 4 of 26**

**[← Previous](02-shared-state.md) · [Index](README.md) · [Next →](04-domain-boundaries.md)**

---

# 03 · Deadlines, cancellation and uncertain outcomes

A timeout tells you how long the caller waited. Suppose a ledger write has already committed and its reply is delayed. When the caller's wait expires, the outcome remains uncertain. We'll follow what can still be running, then work out how to recover an answer safely.

## Local and remote events

Follow the write across the process boundary. The remote service commits, its reply is delayed and the caller's deadline expires. That expired wait cannot undo the entry. Retrying with a new request identifier can create a duplicate.

Cancellation in Rust often occurs by dropping a future that is no longer being polled. Dropping it releases the local resources owned by that future according to their implementations. It cannot generally undo messages already sent to another process. A spawned task can also outlive the future that was waiting for its result. Tokio's join handles and cancellation APIs have distinct behavior, so ownership of background work should be explicit.

## What dropping a wait can leave behind

To see what cancellation reaches, distinguish a spawned task from the handle used to observe it. Dropping a Tokio join handle detaches the task. Aborting a task requests cancellation. A blocking task that has already started generally cannot be stopped by aborting its handle. Design shutdown around the actual lifetime of the work.

For an async operation, dropping its future may discard local progress. Some operations are cancellation-safe in a select loop and others can lose progress when repeatedly restarted. A partially completed write, for example, can leave a peer with a prefix of the message. Inspect the operation's documented guarantees and keep protocol state where it survives the relevant cancellation boundary.

The [Tokio cancellation lab](../T76-rust-backend/examples/tokio-cancellation/README.md) illustrates these task-ownership distinctions with runnable tests; it does not model remote side effects.

For a concrete split, imagine the handler drops its local wait after sending the write. The ledger can still commit. A retry with a fresh key would look like a second operation, so the caller needs a way to ask about the first one.

## A deadline budget

Give the entire request 500 milliseconds. If validation and queueing take 80, at most 420 remain for the downstream call and response handling. Giving each of three sequential calls a new 500 millisecond timeout can exceed the original budget substantially.

A deadline is an absolute point by which work should finish. A timeout is often a duration applied to one wait. Passing a remaining budget through layers makes the total limit easier to reason about. When a retry is allowed, it must fit within the same budget.

## Safe retries

A safe retry starts with the meaning of repetition. An idempotent operation has the same intended effect when repeated as when performed once. HTTP defines idempotent method semantics for methods such as GET and PUT, but an application must still implement those semantics correctly. A POST can be made retry-safe through an application-specific idempotency key.

For a ledger write, the client supplies the same key on every retry of the same logical operation. The service records the key, a representation of the request and the result atomically with its own ledger entry. Reuse of the key with different input is rejected. If the original operation has committed, a later retry can return the stored result.

This description assumes the key and ledger update share an atomic storage boundary. If the charge is performed by an external payment provider, a local database transaction cannot atomically commit that provider's action. The design needs the provider's idempotency support, durable state describing the attempt and a reconciliation process for uncertain outcomes.

## Backoff and overload

Consider a busy dependency receiving immediate retries from every caller. The extra work can prolong the very delay that triggered those retries. Bounded exponential backoff increases the delay between attempts. Jitter varies those delays across callers so they do not all retry at the same instant. A retry policy should set a maximum attempt count or time budget and restrict retries to operations that can safely be repeated.

A timeout can be a symptom of overload. Repeated retries increase load precisely when the dependency has less capacity. The system may need admission limits and load shedding in addition to a retry policy.

[Tokio's join handle documentation](https://docs.rs/tokio/latest/tokio/task/struct.JoinHandle.html) describes task cancellation and detachment. [Tokio's select tutorial](https://tokio.rs/tokio/tutorial/select) explains cancellation of selected branches. [HTTP semantics](https://www.rfc-editor.org/rfc/rfc9110.html#section-9.2) defines safe and idempotent methods.

## How the pieces fit

The expired wait tells us little about the remote commit. A retained idempotency record can connect a retry to the earlier result, within the scope and lifetime of that record.

## Reflection

A missing reply leaves an awkward space after a careful effort. There is some relief in knowing we can often return to the same recorded attempt and find out what happened.

---

**[← Previous](02-shared-state.md) · [Index](README.md) · [Next →](04-domain-boundaries.md)**
