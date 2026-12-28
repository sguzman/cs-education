**[Victorian reading edition](README.md) / 23 · Entry 24 of 26**

**[← Previous](22-integrated-architecture.md) · [Index](README.md) · [Next →](24-queries-and-indexes.md)**

# 23 · Of channels, workers and the ownership of work

A keeper entrusted with a single instrument can often spare a company of callers the confusion of attempting to handle it together. In an asynchronous program a worker can own a resource and receive commands through a channel. The arrangement gives a definite place to examine the order of work, although the keeper's capacity remains finite.

## The command and its answer

A command carries the data needed for an operation. A response channel can return the result to the caller. The worker receives a command, performs the operation and attempts to send the answer. Ownership of the resource stays with the worker. Define which errors belong to the operation and which indicate that the worker has stopped or the reply was lost.

A bounded channel limits the number of queued messages. It does not by itself bound the bytes in each message or the memory retained by callers waiting to send. Limit payload size and admission where those resources matter. A successful send attests that the command entered the channel under its contract. Of the completion of the operation it gives no assurance.

## The queue under unequal rates

Suppose a worker completes 50 commands each second while callers offer 80. In a simplified steady account the queue grows by 30 commands per second. A queue of 300 fills in about ten seconds from empty. Thereafter senders must wait or fail according to policy. A larger queue postpones saturation and can lengthen the time spent waiting. Real arrival variation and service times change this estimate.

Measure queue occupancy, send wait, service time and rejection. A deadline may expire while the command is still queued. If the caller drops its reply receiver, the worker may discover that no one awaits the answer. That fact does not undo an operation already performed. Define whether queued work can be canceled before it starts and how a caller can recover the result of an uncertain write.

## Closure and fairness

In common channel designs the receiver observes closure only after all sending handles have been dropped and buffered messages have been drained. A forgotten sender clone can keep a worker alive indefinitely. Arrange explicit shutdown ownership, decide whether to drain or reject remaining commands, and bound the time allowed for either course. Test a shutdown with a sender still held by a background task.

A single queue may allow one busy account to dominate the service. Where fairness is required, consider per-account admission limits or an explicit scheduling policy. The choice must preserve the ordering guarantees the resource needs. An unbounded collection of per-account queues can itself become a resource problem.

## When a worker is useful

A lock may be simpler for a short, synchronous update with a well-defined critical section. A worker can suit a resource whose operations must be serialized or whose protocol has a natural owner. A slow command then delays those behind it. Consider whether independent operations can safely proceed elsewhere. A channel within one process supplies no durable record of its commands. If commands must survive a crash, record them in a durable system and define recovery.

## The command whose answer is lost

A caller sends a command to change a record and then drops its reply receiver. The worker may have completed the change before it notices the missing receiver. A failed reply send tells us only that the answer could not be delivered through that channel. To recover an uncertain durable write, use the operation's stable key and its recorded result.

If commands may be canceled while queued, define a point at which the worker checks their deadline or cancellation state. Once an operation has begun, its own protocol determines whether it can stop safely. A deadline checked before a database command cannot guarantee that a remote commit will be prevented afterward.

For a worker with several kinds of command, a long operation may delay short ones. Measure service times by bounded command category. Separate independent resources when the ordering contract permits it, or impose a fair scheduling rule. A queue which remains full can conceal starvation even while the aggregate completion rate looks respectable.

## Authorities and related examples

- [Tokio channels tutorial](https://tokio.rs/tokio/tutorial/channels)
- [synchronization module](https://docs.rs/tokio/latest/tokio/sync/)
- [reservation lab worker](../T76-rust-backend/examples/reservation-lab/README.md)
- [Contemporary edition of this chapter](../T76-rust-backend/23-channels-and-workers.md)

---

**[← Previous](22-integrated-architecture.md) · [Index](README.md) · [Next →](24-queries-and-indexes.md)**
