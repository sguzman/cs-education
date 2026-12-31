**[Rust backend architecture · Formal academic edition](README.md) / 23 · Channels, workers and ownership of shared work / Entry 24 of 26**

**[← Previous](22-integrated-architecture.md) · [Index](README.md) · [Next →](24-queries-and-indexes.md)**

---

# 23 · Channels, workers and ownership of shared work

Tasks may coordinate their access to a resource through a mutex or through a worker that owns the resource and receives commands by channel. This approach makes some state transitions easier to follow: one task owns the resource and decides the order in which it handles messages. It also introduces a queue, a worker lifecycle and a protocol for reporting results. Message passing moves the coordination boundary; it does not eliminate it.

## A worker around a resource

Consider a connection to a legacy reservation system that cannot safely process concurrent operations upon one session. A single task owns the connection, and other tasks submit commands such as “reserve seat A7” through a channel. The worker receives a command, writes the request, reads the response and returns the result through a one-use response channel.

The command should carry the owned data required by the operation, an operation identifier or idempotency key where the downstream system supports it, and a means of returning a typed result. Ownership of the data prevents the worker from depending upon a request buffer that may be dropped before execution finishes. A channel sender may be cloned and shared without creating another worker or connection.

The worker serializes commands through the resource. Such serialization may be required by the protocol, although it becomes a throughput limitation when the resource can safely handle independent operations. A pool increases parallelism only where the downstream system and business invariants permit it. Commands for the same key may require ordering, while those for independent keys may proceed concurrently.

## Bounded channels and backpressure

An unbounded channel permits a producer to enqueue without waiting for a fixed capacity. Where producers consistently outpace the consumer, queued messages and their payloads may exhaust memory. A bounded channel provides a finite buffer, upon filling which a producer may wait, reject or defer the send. A bound on message count does not constitute a complete memory bound when individual payloads have unrestricted size.

Suppose that a worker processes 50 commands per second while 80 arrive. A buffer of 300 commands absorbs a temporary mismatch, although at sustained rates the backlog grows by approximately 30 per second and fills the buffer in about ten seconds from empty. This estimate assumes steady rates and ignores variability. Increasing the buffer postpones exhaustion and increases possible waiting time without changing sustainable throughput.

A sender awaiting space requires a deadline and a cancellation policy. If a client disconnects while its command is queued, the worker's choice to skip, execute or consult durable state depends upon what acceptance promised and whether the operation may safely be abandoned. Loss of the response channel does not necessarily cancel a command already received.

## A response channel is not a transaction

A one-use response channel may convey the worker's result to the waiting task. A timeout may cause the receiver to be dropped, whereupon the worker's attempt to send a reply can fail despite the success of the external operation. The failed send establishes the absence of the local recipient. A stable operation key and a recovery protocol are required when the result must remain available after the caller disappears.

A process-local channel provides no durability. Messages held only in memory are lost upon process failure. Where accepted work must survive that failure, a durable database outbox or queue with documented acknowledgement and recovery rules is appropriate. Durability, duplicate delivery and ordering require distinct guarantees, as examined in [chapter 21](21-durable-work.md).

## Shutdown and fairness

The worker requires an owner who tracks its task and determines its termination policy. During shutdown the service may stop admission, close the relevant sending handles and drain queued commands, or reject queued work according to its contract. A receiver may not observe closure while sender clones remain. A bounded drain deadline prevents indefinite waiting upon a stalled downstream system, but also requires a recovery policy for unfinished work.

FIFO queueing may suit a single resource, although fairness among tenants remains a separate question. A high-volume producer can fill the queue and delay other callers. Per-tenant limits, separate queues or weighted scheduling may improve isolation, provided that total resource consumption and starvation are controlled. Latency and rejection metrics should reflect the priority policy.

The [reservation lab worker](../T76-rust-backend/examples/reservation-lab/README.md) demonstrates a bounded synchronous channel, a reply channel and draining on close. It runs on an OS thread and deliberately uses blocking calls; it is not a Tokio worker or a production-ready deadline implementation.

## Choosing between a lock and a worker

A short synchronous mutex around an in-memory counter may be simpler than a worker and request-response protocol. A worker is useful where operations naturally belong to one owner, the resource cannot be shared concurrently or asynchronous command processing requires an explicit queue. A mutex held across complex I/O can serialize callers for a long period. A worker makes the serialization explicit without removing it. Neither mechanism enforces a cross-process database invariant.

Queue depth, oldest-message age, handler time and rejected sends provide evidence of the worker's behaviour. If the worker panics or exits, callers need a defined means of learning of the failure, and a supervisor may need to restart it. Restart without durable state may lose queued commands, while repeating an external operation without a stable identity may duplicate effects. The [Tokio channels tutorial](https://tokio.rs/tokio/tutorial/channels) and [synchronization module](https://docs.rs/tokio/latest/tokio/sync/) describe the primitives upon which the application protocol is built.

## Analytical synthesis

A channel establishes a means of communication between a producer and an owner of a resource. The lifetime of the response receiver may end before the owner's operation is complete. A durable outcome requires a recovery mechanism whose scope extends beyond the local channel.

---

**[← Previous](22-integrated-architecture.md) · [Index](README.md) · [Next →](24-queries-and-indexes.md)**
