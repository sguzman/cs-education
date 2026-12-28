**[Victorian reading edition](README.md) / 11 · Entry 12 of 26**

**[← Previous](10-bounded-concurrency.md) · [Index](README.md) · [Next →](12-repeatable-delivery.md)**

# 11 · Of cancellation, the ownership of tasks and shutdown

A request, once dismissed from the attention of its author, may yet be actively engaging the servants of the service. A server may receive its notice of departure while several transactions are still in hand. In both cases an orderly account distinguishes the observer, the work and the durable effect.

## Who continues to drive the future

An ordinary future makes progress when polled. Dropping it drops the values it owns. A guard may release a lock or permit, and a connection may close or return to a pool according to its implementation. Nothing in this local act generally reverses bytes already delivered to another process.

A Tokio task has a runtime-managed lifetime. Dropping its join handle detaches it. Calling abort requests cancellation of an async task, and awaiting the handle allows the caller to observe termination. A running blocking closure generally cannot be stopped by aborting its handle. The distinction matters when a shutdown report must say what actually ended.

## The uncertain write

A client requests A7 with key K and its deadline expires. If the service has not sent the write, that operation has made no database change. If the database received the work, the caller may not know whether it will commit. If the reservation and result committed together, a matching retry can recover the stored outcome. If the transaction rolled back, a later retry may attempt the operation again.

The middle case requires care. A broken connection does not disclose the fate of a commit. The service needs a scoped key, a uniqueness constraint, a comparison of request meaning and an outcome stored atomically with the local effect. After retention ends, a late retry may cease to be recognizable. An external provider requires its own protocol and reconciliation.

## Selection and unfinished work

The schematic select loop below waits for either a message or a shutdown signal. The losing branch future is dropped. If the message wins, the loop awaits its handler before selecting again. A signal arriving during that handler will not be observed by this loop until the handler finishes. This may be exactly the desired treatment of accepted work, provided the drain has a bound.

Repeatedly recreating a read or write may lose local progress when the operation stores its partial state in the dropped future. A caller-owned buffer or an operation documented as cancellation-safe may allow a different arrangement. Inspect the particular API. The same care applies to try-join. An early error can drop an unfinished child, while dropping a separately spawned child's handle can leave that task running.

The Tokio lab tests selected cases of drop, detach, abort and cooperative draining. Its loopback case does not establish what a remote database will do after a cancellation request.

## An orderly departure

First mark the instance unready and stop admitting new work, accounting for the load balancer's propagation delay. Readiness is a routing signal. Traffic may still arrive while the signal travels.

Next notify the owned background tasks and close the relevant sending channels. A receiver may not observe closure while another sender remains alive. Await tracked requests and workers within a shared drain deadline. Decide which accepted operations must reach a safe boundary and which may be abandoned.

When the deadline arrives, request cancellation of remaining abortable tasks and observe their termination where practical. Report separately a cancellation request, a task's error and a confirmed termination. A blocking job or remote action may still be in progress. Close pools and listeners and flush necessary telemetry within a bounded interval.

The deployment system may terminate the process without the least notice of its intention. Transactions, durable queues and idempotency records must therefore support recovery independently of the graceful path. A notification to stop is useful, but it is no substitute for a record of accepted work.

## Assigning responsibility

An HTTP request belongs to the server's request scope, while a cache refresh loop may belong to an application task group. A CPU job belongs to its bounded blocking worker until it ends or cooperatively stops. A durable job belongs to the queue's acknowledgment and recovery protocol. For each, identify the owner, normal completion and shutdown policy.

A separately committed in-progress record can survive a crash. It then needs a lease, owner or recovery rule and a way to determine any external outcome. Where the record and reservation share one transaction, an abort rolls both back. The transaction boundary, rather than the indentation of an async function, supplies the local atomicity.

Measure the number of tasks admitted, drained and left unconfirmed. A controlled test can hold work at a known point, signal shutdown and release it before or after the deadline. Such a test describes that interleaving. It cannot certify every driver, deployment platform or remote failure.

## Three endings which resemble one another

A completed task, an aborted task and a task whose observer has departed are readily confused in a report. A join handle can yield a successful result, a task failure or a cancellation result. The loss of the handle proves none of these. A report ought to distinguish with some care the act requested from the event actually observed. In particular, an aborted local future does not establish that a remote transaction rolled back.

In the select paper, the shutdown branch and the receive branch compete while the loop is selecting. Once a message has been chosen, its handler is awaited before the loop selects again. A shutdown notification arriving during that handler will not, by itself, interrupt the handler. If a bounded drain is required, give the handler a deadline or a cooperative cancellation protocol suited to its effects.

## A shutdown exercise

Arrange a worker at a known point before its durable write. Signal shutdown, and allow it to proceed within the drain interval. In a second trial hold it beyond the deadline. Examine the worker's observed termination, the database state and any pending outbox record. The two trials may rightly have different outcomes. The test should distinguish a request to abort from the completion of the abort.

Repeat the experiment with a sender clone deliberately retained. A receiver which waits for channel closure may never finish its drain while that clone exists. Give a task group or shutdown owner responsibility for closing the channel and joining the worker. A deadline on the group prevents a forgotten handle from turning a graceful shutdown into an indefinite one.

## The abrupt end

A process can be killed before its shutdown procedure begins. Recovery must therefore be justified by durable records and transaction boundaries. In a reservation service, a request committed before termination can be recovered by its original key. A recorded outbox item can be delivered after restart. A purely in-memory command has no such protection. State the difference in the service's operational account and verify it with a restart at a known boundary.

## Working papers

The following schematic loop selects a message or shutdown signal. The handler is awaited after selection.

```rust,ignore
loop {
    tokio::select! {
        message = receiver.recv() => {
            match message {
                Some(message) => handle(message).await,
                None => break,
            }
        }
        _ = shutdown.cancelled() => break,
    }
}
```

## Tables of the inquiry

| Point reached when the caller stops waiting | Possible durable outcome | Next step |
| --- | --- | --- |
| The operation has not sent its write | No write from that operation has reached the database | A retry may proceed, subject to the contract. |
| The database received work, but commit status is unknown to the caller | It may later commit or roll back | Resolve using the same idempotency key and the durable result; do not assume failure. |
| Reservation and idempotency result committed together | The reservation exists even if the response was lost | A matching retry returns the stored result. |
| The transaction rolled back | Neither change took effect, under the stated atomic transaction design | A retry may attempt the operation again. |

| Work | Owner and normal completion | Shutdown decision |
| --- | --- | --- |
| HTTP request | Server/request scope; response or error ends it | Stop new admission, then drain within the request and server deadlines. |
| Reservation transaction | Request or explicitly tracked worker owns it | Wait or cancel locally according to driver guarantees; recover unknown commit outcomes by key. |
| Cache refresh loop | Application task group owns its handle | Notify it to stop, let an in-progress refresh reach a defined boundary, then join. |
| CPU-heavy blocking job | A bounded blocking worker owns the closure | Stop admitting new jobs; a running closure needs cooperative stop checks if it must end early. |
| Durable external job | Queue/worker protocol, not only an in-memory handle | Acknowledge only according to the queue contract; use leases or recovery and tolerate redelivery where applicable. |

## Authorities and related examples

- [`select!` documentation](https://docs.rs/tokio/latest/tokio/macro.select.html)
- [Tokio graceful shutdown guide](https://tokio.rs/tokio/topics/shutdown)
- [`JoinHandle` reference](https://docs.rs/tokio/latest/tokio/task/struct.JoinHandle.html)
- [`CancellationToken` reference](https://docs.rs/tokio-util/latest/tokio_util/sync/struct.CancellationToken.html)
- [Tokio cancellation lab](../T76-rust-backend/examples/tokio-cancellation/README.md)
- [Contemporary edition of this chapter](../T76-rust-backend/11-cancellation-shutdown.md)

---

**[← Previous](10-bounded-concurrency.md) · [Index](README.md) · [Next →](12-repeatable-delivery.md)**
