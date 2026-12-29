**[Rust backend architecture · Reader-centered edition](README.md) / 23 · Channels, workers and ownership of shared work / Entry 24 of 26**

**[← Previous](22-integrated-architecture.md) · [Index](README.md) · [Next →](24-queries-and-indexes.md)**

---

# 23 · Channels, workers and ownership of shared work

Imagine a resource that only one task may use at a time. Other tasks can send it commands through a channel. We'll follow the worker's ownership, the waiting messages and the reply back to each caller.

## A worker around a resource

A legacy connection may permit only one operation at a time. Give one worker ownership of the session and let other tasks send commands such as “reserve A7.” The worker receives one command, writes the request, reads the response and returns a result to the caller through a one-use response channel.

The messages need a deliberate shape. Each command should carry the operation's necessary owned data, an operation ID or idempotency key when the downstream supports it, and a way to return a typed result. Moving owned data into the message prevents the worker from borrowing a request buffer that may be dropped before the worker finishes. A channel sender can be cloned and shared; cloning a sender does not create another independent worker or connection.

A worker serializes commands through that one resource. This can be appropriate if the protocol requires serialization. It can also become a throughput bottleneck when the resource could handle multiple independent operations. A pool of workers increases parallelism only if the downstream system and business invariants permit it. Messages for the same key may need ordering, while independent keys may be processed concurrently. That policy belongs in the design, not as an accidental consequence of task scheduling.

## Bounded channels and backpressure

A bounded channel limits the buffered messages. When the buffer fills, a producer can wait for space or the application can choose a nonwaiting send and reject or defer work. A bounded count is not a complete memory bound if each message can contain an arbitrarily large payload; bound payload sizes too.

Suppose a worker can process 50 commands per second while 80 arrive each second. A buffer of 300 commands absorbs a temporary mismatch, but if those rates persist it grows by roughly 30 per second and fills in about ten seconds from empty. This estimate assumes steady rates and ignores variability. A larger buffer delays the visible failure and increases maximum waiting time; it does not change the worker's sustainable processing rate.

A sender waiting for space needs a deadline and a cancellation policy. When the client disconnects while its command is still queued, should the worker skip the command, execute it, or consult durable state? The answer depends on whether acceptance already promised execution and whether the operation is safe to abandon. A caller losing its response channel does not necessarily cancel a command already received by the worker.

## A response channel is not a transaction

A one-use response channel can carry a result back to the caller. If the caller times out, sending the reply may fail even after the external operation succeeded. That failure means the local recipient is gone; it does not imply the external reservation rolled back. A stable operation key and recovery protocol are needed when the result matters after the caller disappears.

Likewise, a process-local channel is not durable. If the process crashes, messages waiting only in memory are lost. A durable database outbox or queue with a documented acknowledgment and recovery protocol is appropriate when accepted work must survive process loss. Durability, duplicate delivery and ordering each require separate guarantees; chapter 21 examines those boundaries.

Imagine the worker receives command K, commits the reservation and then finds that its reply receiver has gone away. The failed send describes the reply channel. To learn the reservation's outcome, the caller needs the durable result associated with K.

## Shutdown and fairness

Give the worker an owner who can stop admission and decide whether to drain or reject queued commands. On shutdown, the service can close the relevant sending handles and let the worker drain, or reject queued work according to its contract. A receiver may not observe channel closure while sender clones still exist. Track where those clones live. A bounded drain deadline prevents shutdown from waiting forever on a stalled downstream, but it also requires a recovery policy for work not completed in time.

FIFO queueing may be suitable for a single resource, but fairness across tenants is a separate question. A single high-volume producer can fill the queue and delay everyone else. Per-tenant limits, separate queues or weighted scheduling can improve isolation, but the implementation must avoid indefinite starvation and bound total resource use. Priority is an operational policy that should be reflected in latency and rejection metrics.

The [reservation lab worker](../T76-rust-backend/examples/reservation-lab/README.md) demonstrates a bounded synchronous channel, a reply channel and draining on close. It runs on an OS thread and deliberately uses blocking calls; it is not a Tokio worker or a production-ready deadline implementation.

## Choosing between a lock and a worker

For a short in-memory counter, a synchronous mutex can be simpler. A worker becomes useful when one owner must coordinate asynchronous access to a resource. A mutex around a complex I/O operation can serialize callers for a long period; a worker makes that serialization explicit but still serializes it. Neither technique automatically enforces a cross-process database invariant.

Measure queue depth, oldest-message age, handler time and rejected sends. If a worker panics or exits, determine how callers learn of it and whether a supervisor restarts it. Restarting a worker without durable state can lose queued commands; restarting an external operation without a stable identity can duplicate effects. The [Tokio channels tutorial](https://tokio.rs/tokio/tutorial/channels) and [synchronization module](https://docs.rs/tokio/latest/tokio/sync/) describe the library primitives; the application supplies the protocol.

## How the pieces fit

The worker owns the resource and the channel carries commands. Losing a reply does not reverse the worker's action, so a command that changes durable state still needs a recovery protocol.

## Reflection

A reply can go missing while the worker has done exactly what it was asked. Separating those events helps us avoid turning silence into another action.

---

**[← Previous](22-integrated-architecture.md) · [Index](README.md) · [Next →](24-queries-and-indexes.md)**
