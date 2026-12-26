**[Rust backend architecture](README.md) / 03 · Deadlines, cancellation and uncertain outcomes / Entry 4 of 26**

**[← Previous](02-shared-state.md) · [Index](README.md) · [Next →](04-domain-boundaries.md)**

---

# 03 · Deadlines, cancellation and uncertain outcomes

A timeout bounds how long a caller waits. It does not prove that every operation underneath the wait has stopped. This distinction is central to networked services, where the caller and the remote system can observe different parts of the same request.

## Local and remote events

Suppose a handler sends a ledger write to another service. The remote service commits the write, but the response is delayed. The caller's deadline expires. From the caller's perspective, no successful response arrived. From the remote service's perspective, the write may already be durable. Retrying with a new request identifier can create a duplicate.

Cancellation in Rust often occurs by dropping a future that is no longer being polled. Dropping it releases the local resources owned by that future according to their implementations. It cannot generally undo messages already sent to another process. A spawned task can also outlive the future that was waiting for its result. Tokio's join handles and cancellation APIs have distinct behavior, so ownership of background work should be explicit.

## What dropping a wait can leave behind

A Tokio join handle represents a spawned task. Dropping the handle detaches the task, so the task can continue running. Aborting a task requests cancellation. A blocking task that has already started generally cannot be stopped by aborting its handle. Design shutdown around the actual lifetime of the work.

For an async operation, dropping its future may discard local progress. Some operations are cancellation-safe in a select loop and others can lose progress when repeatedly restarted. A partially completed write, for example, can leave a peer with a prefix of the message. Inspect the operation's documented guarantees and keep protocol state where it survives the relevant cancellation boundary.

The [Tokio cancellation lab](examples/tokio-cancellation/README.md) illustrates these task-ownership distinctions with runnable tests; it does not model remote side effects.

## A deadline budget

A service might allow 500 milliseconds for an entire request. If validation and queueing consume 80 milliseconds, the downstream call has at most the remaining budget, with some time reserved for response handling. Giving each of three sequential calls a new 500 millisecond timeout can exceed the original budget substantially.

A deadline is an absolute point by which work should finish. A timeout is often a duration applied to one wait. Passing a remaining budget through layers makes the total limit easier to reason about. When a retry is allowed, it must fit within the same budget.

## Safe retries

An operation is idempotent when repeating it has the same intended effect as performing it once. HTTP defines idempotent method semantics for methods such as GET and PUT, but an application must still implement those semantics correctly. A POST can be made retry-safe through an application-specific idempotency key.

For a ledger write, the client supplies the same key on every retry of the same logical operation. The service records the key, a representation of the request and the result atomically with its own ledger entry. Reuse of the key with different input is rejected. If the original operation has committed, a later retry can return the stored result.

This description assumes the key and ledger update share an atomic storage boundary. If the charge is performed by an external payment provider, a local database transaction cannot atomically commit that provider's action. The design needs the provider's idempotency support, durable state describing the attempt and a reconciliation process for uncertain outcomes.

## Backoff and overload

Immediate retries can amplify a transient outage. Bounded exponential backoff increases the delay between attempts. Jitter varies those delays across callers so they do not all retry at the same instant. A retry policy should set a maximum attempt count or time budget and restrict retries to operations that can safely be repeated.

A timeout can be a symptom of overload. Repeated retries increase load precisely when the dependency has less capacity. The system may need admission limits and load shedding in addition to a retry policy.

[Tokio's join handle documentation](https://docs.rs/tokio/latest/tokio/task/struct.JoinHandle.html) describes task cancellation and detachment. [Tokio's select tutorial](https://tokio.rs/tokio/tutorial/select) explains cancellation of selected branches. [HTTP semantics](https://www.rfc-editor.org/rfc/rfc9110.html#section-9.2) defines safe and idempotent methods.

---

**[← Previous](02-shared-state.md) · [Index](README.md) · [Next →](04-domain-boundaries.md)**
