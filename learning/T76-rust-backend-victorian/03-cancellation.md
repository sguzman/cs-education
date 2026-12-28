**[Victorian reading edition](README.md) / 03 · Entry 4 of 26**

**[← Previous](02-shared-state.md) · [Index](README.md) · [Next →](04-domain-boundaries.md)**

# 03 · Of deadlines, cancellation and the unanswered letter

Of the uncertainties attending an exchange of messages, perhaps the most troublesome is the silence which follows a completed act. The absence of an answer tells the sender something about the wait, and very little about what the recipient has done. The distinction is the beginning of sound cancellation design.

## What the timeout observes

A service sends a ledger write to another system. The remote system commits it, but the reply is delayed. The caller's deadline expires. If it now sends the same operation with a new identifier, a second entry may be created. The timeout has set a term to the caller’s patience. The first write, meanwhile, may remain in full force.

Dropping an ordinary Rust future releases the local values it owns according to their implementations. A partially transmitted request may already have crossed the process boundary. A spawned task may also outlive the future that waited for it. Tokio's join handle can be dropped without stopping the task, while abort requests cancellation of an async task. A blocking closure already running generally cannot be stopped in this fashion.

Some operations are safe to cancel and recreate within a select loop. Others may have consumed bytes or written part of a message before their local state was dropped. The documentation of the particular operation determines what progress survives. The protocol must retain any state that is needed for a safe continuation.

## One deadline for the whole journey

Suppose a request has 500 milliseconds to reach a result. Validation and queueing have consumed 80. At most 420 remain, and some of that time must be reserved for the response. Giving each of three successive calls a fresh 500 milliseconds can exceed the original budget considerably.

A deadline is an absolute point in the chosen clock's time scale. A timeout often describes the duration of one wait. Carrying the remaining budget through the service makes the total easier to account for. A retry draws upon that same allowance, however fresh the inquiry may appear to the caller.

## A record of the operation

For a ledger write, the caller can retain one key for the logical operation. The service records the key, the meaning of the request and its outcome in the same transaction as the ledger entry. A matching retry returns the stored outcome. Reusing the key with different input is rejected. Once the record expires, the service may no longer recognize an old retry.

An external payment provider lies outside this local transaction. Its own documented idempotency protocol, if available, and a durable record of uncertain attempts are needed for reconciliation. A local success marker alone cannot establish what happened at the provider.

## The cost of repeated inquiries

An immediate retry adds traffic at the very moment a dependency may be struggling. Bounded exponential backoff increases the interval between attempts, while jitter prevents many callers from returning together. Neither creates capacity. The service must also bound admission and define which outcomes may safely be retried. A maximum attempt count or shared deadline prevents an unsuccessful inquiry from continuing without end.

## The cancellation point

Imagine a reader consuming the first half of a framed message when another branch of a selection becomes ready. If the unfinished read is dropped and recreated without preserving the consumed bytes, the next attempt may interpret the second half as the beginning of a new frame. Whether this can happen depends upon the exact API. Check the cancellation-safety documentation for the operation and runtime version in use.

A spawned task presents a different question. Its handle is an observation and control mechanism. Dropping the handle in Tokio detaches the task. An abort request to an async task takes effect when the runtime can cancel it, and a running blocking closure generally continues. Arrange for the task owner to observe completion when the outcome matters.

## A deadline in the caller's account

A retry should consume the same remaining time as the original attempt. At each boundary, compare the current monotonic time with the deadline and allow for the work still required to return an answer. Across machines, a local monotonic instant cannot simply be transmitted as a universally meaningful timestamp. Use a protocol that defines how remaining time or wall-clock deadlines are conveyed and how clock uncertainty is handled.

In a test, withhold the response only after recording the commit. Then repeat the original key. A test which merely delays the start of the first write examines a different case. Record the recovered outcome and the number of durable effects, for a timeout by itself establishes neither.

## Authorities and related examples

- [Tokio's join handle documentation](https://docs.rs/tokio/latest/tokio/task/struct.JoinHandle.html)
- [Tokio's select tutorial](https://tokio.rs/tokio/tutorial/select)
- [HTTP semantics](https://www.rfc-editor.org/rfc/rfc9110.html#section-9.2)
- [Tokio cancellation lab](../T76-rust-backend/examples/tokio-cancellation/README.md)
- [Contemporary edition of this chapter](../T76-rust-backend/03-cancellation.md)

---

**[← Previous](02-shared-state.md) · [Index](README.md) · [Next →](04-domain-boundaries.md)**
