**[Rust backend architecture · Formal academic edition](README.md) / 03 · Deadlines, cancellation and uncertain outcomes / Entry 4 of 26**

**[← Previous](02-shared-state.md) · [Index](README.md) · [Next →](04-domain-boundaries.md)**

---

# 03 · Deadlines, cancellation and uncertain outcomes

A timeout limits the duration of the caller's wait without establishing that every operation underlying the wait has ceased. This distinction is central to networked services, where the caller and the remote system can observe different parts of the same request.

## Local and remote events

Suppose that a handler submits a ledger write to another service. The remote service commits the write, but the response is delayed until the caller's deadline has expired. The caller has received no successful response, although the remote write may already be durable. A retry under a new request identifier may consequently create a duplicate.

Rust commonly expresses cancellation by dropping a future that is no longer polled. The resources owned by the future are released according to their implementations. Such release cannot generally undo a message already sent to another process. A spawned task may also outlive the future awaiting its result, making explicit ownership of background work necessary.

## What dropping a wait can leave behind

A Tokio join handle represents a spawned task. Upon the dropping of the handle, the task is detached and may continue executing. Aborting an asynchronous task requests cancellation, while a blocking task that has already started generally cannot be stopped by aborting its handle. Shutdown must take account of the actual lifetime of the work.

The dropping of an async operation's future may discard local progress. Some operations are cancellation-safe in a select loop, whereas repeated restart of others may lose progress. A partially completed write, for example, may leave the peer with a prefix of the message. The operation's documented guarantees must govern the placement of protocol state that needs to survive cancellation.

The [Tokio cancellation lab](../T76-rust-backend/examples/tokio-cancellation/README.md) illustrates these task-ownership distinctions with runnable tests; it does not model remote side effects.

## A deadline budget

Suppose that a service assigns 500 milliseconds to an entire request. If validation and queueing consume 80 milliseconds, no more than 420 milliseconds remain for the downstream call and response handling together. Giving each of three sequential calls a fresh 500-millisecond timeout may substantially exceed the original budget.

A deadline specifies the point by which work should finish, whereas a timeout commonly specifies the duration of an individual wait. The propagation of the remaining budget through successive layers makes the total limit explicit. Any permitted retry must fit within that same budget.

## Safe retries

An operation is termed idempotent when its repetition has the same intended effect as its single execution. HTTP assigns idempotent semantics to methods such as GET and PUT, although the application must implement those semantics correctly. An application-specific idempotency key may make a POST safe to retry.

For a ledger write, the client supplies the same key on each attempt at the same logical operation. The service records the key, a representation of the request and the result atomically with the ledger entry. Reuse of the key with different input is rejected. A subsequent attempt may return the stored result if the original transaction committed.

This argument presupposes that the key and ledger update share an atomic storage boundary. Where an external payment provider performs the charge, a local database transaction cannot commit the provider's action atomically. The design then requires the provider's idempotency support, durable records of the attempt and a means of reconciling uncertain outcomes.

## Backoff and overload

Immediate retries may aggravate a transient outage. Bounded exponential backoff increases the delay between attempts, while jitter varies that delay among callers to reduce simultaneous retries. The retry policy should impose an attempt count or time budget and restrict repetition to operations for which it is safe.

A timeout may be evidence of overload. Repeated retries increase demand at the very time when the dependency has less capacity to serve it. Admission limits and load shedding may therefore be required in addition to the retry policy.

[Tokio's join handle documentation](https://docs.rs/tokio/latest/tokio/task/struct.JoinHandle.html) describes task cancellation and detachment. [Tokio's select tutorial](https://tokio.rs/tokio/tutorial/select) explains cancellation of selected branches. [HTTP semantics](https://www.rfc-editor.org/rfc/rfc9110.html#section-9.2) defines safe and idempotent methods.

## Analytical synthesis

The expiration of a wait supplies evidence concerning the caller's observation, whereas a durable result supplies evidence concerning the operation. An idempotency record can connect the two only within its documented scope and retention period. The distinction becomes particularly important when a second system owns the side effect.

---

**[← Previous](02-shared-state.md) · [Index](README.md) · [Next →](04-domain-boundaries.md)**
