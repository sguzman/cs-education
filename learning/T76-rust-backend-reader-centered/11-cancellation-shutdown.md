**[Rust backend architecture · Reader-centered edition](README.md) / 11 · Cancellation, task ownership and shutdown / Entry 12 of 26**

**[← Previous](10-bounded-concurrency.md) · [Index](README.md) · [Next →](12-repeatable-delivery.md)**

---

# 11 · Cancellation, task ownership and shutdown

When a request disappears, we need to trace three separate lifetimes. The caller may have stopped waiting, local work may still be running and a remote change may already have committed. The same distinction helps us plan a server shutdown.

These distinctions build on [chapter 03](03-cancellation.md). Here we follow ownership through several concrete control flows, then assemble a shutdown procedure for the reservation service. The examples describe Tokio where named; other runtimes and libraries may offer different guarantees.

## Cancellation is a change in who drives a future

An ordinary Rust future can be canceled by dropping it and stopping its polling. Look at which values it owns across suspension points to see what is released. The compiler-generated future stores values needed across suspension points; dropping it drops the values it owns. A guard can release a lock or permit when dropped. A network connection object can close or return resources according to its implementation. Rust does not provide a general guarantee that dropping an arbitrary future undoes its external effects.

Imagine a future that has already written a complete request to a remote server and is waiting for its response. Dropping the future may stop the local wait and run local destructors. The remote server may already be executing the request, have committed it, or never have received it. Those possibilities remain distinct until the protocol provides evidence about the outcome. A client-side timeout is an observation about the client's wait, not a remote rollback command.

Dropping an enclosing future also drops futures it owns directly. It does **not** automatically stop every task ever started by that future. A spawned task has its own runtime-managed lifecycle. In Tokio, dropping its `JoinHandle` detaches it: the task may continue even though the former caller can no longer await that handle. Calling `abort` requests cancellation of an asynchronous task, but cancellation is not a synchronous proof that the task has already stopped; await the handle when you need to observe termination. A running `spawn_blocking` closure generally cannot be aborted. Consult the specific API documentation for exceptions and shutdown behavior.

## Trace a timeout through a write

Follow seat A7 after a client sends key `K` and the service submits a database transaction. The deadline can expire at several different points. There are several materially different timelines:

| Point reached when the caller stops waiting | Possible durable outcome | Next step |
| --- | --- | --- |
| The operation has not sent its write | No write from that operation has reached the database | A retry may proceed, subject to the contract. |
| The database received work, but commit status is unknown to the caller | It may later commit or roll back | Resolve using the same idempotency key and the durable result; do not assume failure. |
| Reservation and idempotency result committed together | The reservation exists even if the response was lost | A matching retry returns the stored result. |
| The transaction rolled back | Neither change took effect, under the stated atomic transaction design | A retry may attempt the operation again. |

The middle row is the dangerous one. A retry-safe implementation needs a scoped key, a uniqueness constraint for that scope, a way to reject the same key with a different logical request, and a stored outcome that is committed atomically with the local effect. Retention also matters: after the key expires, an old retry may no longer be recognized. When a second external provider is involved, the local transaction cannot atomically cover the provider; use the provider's own documented idempotency or a reconciliation process and describe the remaining uncertainty.

## `select!` and partially completed operations

A `select!` can wait for a message or a shutdown signal. When one branch wins, the other branch's future may be dropped. The following is schematic and leaves application-specific error handling out:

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

Here the `select!` invocation polls both branches until one completes. The unchosen branch future is dropped. If the message branch wins, this particular example then awaits `handle(message)` before the loop selects again. A shutdown signal arriving during `handle` is not observed by the loop until `handle` finishes. That may be desirable if each accepted message should finish, but it is a policy, not an automatic property of `select!`.

Repeatedly dropping and recreating an operation is safe only if the operation's documented cancellation behavior allows it. For example, an operation that reads some bytes and then loses the partially filled local buffer on drop may cause a restarted operation to miss that progress. Another API may keep the data in a caller-owned buffer or explicitly guarantee cancellation safety in a loop. Inspect the actual method's documentation instead of assuming all reads, writes, channels or locks behave alike. Tokio's [`select!` documentation](https://docs.rs/tokio/latest/tokio/macro.select.html) identifies cancellation-safety considerations for common methods.

Compare this with combining two child futures using `try_join!`. If one branch returns an error, the macro can return early and drop the unfinished branch future. That may be the desired policy for a pair of reads, but it matters for a partially completed write. If a branch instead starts a separate task and returns a join handle, dropping the handle can detach that task. Error propagation therefore needs a corresponding decision about task ownership and side effects; changing a combinator can change the observable lifetime of work.

The [Tokio cancellation lab](../T76-rust-backend/examples/tokio-cancellation/README.md) illustrates these task-ownership distinctions with runnable tests; it does not model remote side effects.

For example, a loop that repeatedly drops a partially completed `read_exact` can lose track of how many bytes were read. Check the method's cancellation guarantees, or keep the buffer and progress in state that survives the selection. The same concern applies to a partially completed `write_all`.

## Design a graceful shutdown in phases

Imagine replacing one server instance while the others keep serving traffic. Graceful shutdown needs an ordered sequence of steps. A practical sequence can be:

1. **Stop admission.** Mark the instance unready according to the deployment environment, and stop accepting new work after allowing for the actual load balancer's propagation behavior. Readiness is a routing signal, not proof that traffic has already stopped.
2. **Notify owned tasks.** Send a cancellation signal to request-independent loops and task groups that are designed to cooperate. Closing a channel may also indicate that no more work will arrive.
3. **Drain within a deadline.** Await tracked in-flight requests and background work for a bounded interval. Decide which operations should finish, which may stop at safe boundaries, and how remaining time is shared.
4. **Escalate and report.** Request cancellation of remaining abortable async tasks, await their termination where practical, and report work that could not be confirmed stopped. A blocking closure already running or a remote operation may continue beyond the local request's lifetime.
5. **Release process resources.** Close listeners and pools according to the libraries' documented behavior, flush necessary telemetry within a bounded time, and exit. Durable recovery after a crash must not depend solely on this orderly path.

The deployment system can terminate a process abruptly or before a long drain finishes. Durable queues, transactions and idempotency records therefore carry correctness across process loss; graceful shutdown improves the common case but cannot replace crash recovery. If multiple replicas exist, another replica can handle new work only if shared capacity and routing actually permit it.

The [Tokio cancellation lab](../T76-rust-backend/examples/tokio-cancellation/README.md) includes tests that close admission and wait for a controlled in-flight job and buffered jobs. A separate loopback TCP case also tests a drain deadline followed by abort. It does not establish cancellation of remote side effects.

## A task ownership table

For each task, write down who owns it, how it stops and what event tells the owner it has ended.

| Work | Owner and normal completion | Shutdown decision |
| --- | --- | --- |
| HTTP request | Server/request scope; response or error ends it | Stop new admission, then drain within the request and server deadlines. |
| Reservation transaction | Request or explicitly tracked worker owns it | Wait or cancel locally according to driver guarantees; recover unknown commit outcomes by key. |
| Cache refresh loop | Application task group owns its handle | Notify it to stop, let an in-progress refresh reach a defined boundary, then join. |
| CPU-heavy blocking job | A bounded blocking worker owns the closure | Stop admitting new jobs; a running closure needs cooperative stop checks if it must end early. |
| Durable external job | Queue/worker protocol, not only an in-memory handle | Acknowledge only according to the queue contract; use leases or recovery and tolerate redelivery where applicable. |

The table does not require a particular task-tracking library. It makes an architectural obligation visible: if no component owns a handle or records the durable job state, no component can reliably report whether that work finished. Conversely, some deliberately detached work is acceptable when loss or delayed completion is explicitly allowed and resource use is bounded.

## Cancellation-safe state transitions

For a reservation, name the durable states first. A design might use `absent` and `completed`, or also persist `in_progress` with a recovery rule. The transition rules depend on the transaction boundary. If the key record and reservation are written in one transaction, an aborted transaction rolls them back together. If an in-progress record is committed before contacting an external provider, a crash can leave it behind; the design then needs an owner, lease or recovery rule and a way to reconcile the provider's actual outcome.

Do not label an in-memory sequence as atomic just because it is inside one async function. An await can suspend, a process can crash, and the remote side can receive a request independently. The durable atomicity boundary is supplied by the storage or protocol, not by the function's indentation. Likewise, compensating actions can be useful but are additional operations that can themselves fail; they are not equivalent to a distributed rollback.

## Observe shutdown without inventing certainty

During shutdown, record when admission stopped, how many tasks drained and what remained at the deadline. Separate “task returned an error,” “cancellation was requested,” and “termination was observed.” These events answer different questions. Log a stable operation identifier or trace identifier rather than a secret, and avoid placing authentication material or raw personal request bodies into logs.

An integration test can exercise a controlled boundary: hold a transaction before commit, signal shutdown, then allow it to continue or roll back and examine the durable records. A separate test can simulate a lost response after commit and retry the same key. Neither proves behavior for every driver, database failover or deployment platform; those dependencies should be named and tested in the environment where their guarantees matter.

The [Tokio graceful shutdown guide](https://tokio.rs/tokio/topics/shutdown) covers notification and task tracking. The [`JoinHandle` reference](https://docs.rs/tokio/latest/tokio/task/struct.JoinHandle.html) describes detachment and abort behavior, and the [`CancellationToken` reference](https://docs.rs/tokio-util/latest/tokio_util/sync/struct.CancellationToken.html) describes one cooperative notification mechanism. These are building blocks; the application's effect boundaries and recovery policy remain its own responsibility.

## How the pieces fit

Stopping the caller's wait, requesting cancellation and observing task termination are separate events. A remote commit may survive all three, so shutdown needs a recovery story as well as a timer.

## Reflection

Shutdown can feel abrupt because several kinds of work end at different times. Naming the lifetimes gives us a calmer way to decide what must be observed before stopping.

---

**[← Previous](10-bounded-concurrency.md) · [Index](README.md) · [Next →](12-repeatable-delivery.md)**
