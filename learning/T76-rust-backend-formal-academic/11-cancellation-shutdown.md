**[Rust backend architecture · Formal academic edition](README.md) / 11 · Cancellation, task ownership and shutdown / Entry 12 of 26**

**[← Previous](10-bounded-concurrency.md) · [Index](README.md) · [Next →](12-repeatable-delivery.md)**

---

# 11 · Cancellation, task ownership and shutdown

The disappearance of a request may leave useful work in progress or may follow an effect that has already occurred. A server may likewise receive a shutdown signal while requests, database writes and background jobs remain active. A robust design distinguishes the caller's continued interest, the execution of local work and the possible outcome of a remote operation.

These distinctions extend the account in [chapter 03](03-cancellation.md). The following control flows trace ownership through concrete cases before developing a shutdown procedure for the reservation service. Where Tokio is named, the guarantees are those of that runtime. Other libraries may differ.

## Cancellation is a change in who drives a future

A common means of cancelling an ordinary Rust future consists in ceasing to poll it and dropping it. The compiler-generated future stores values required across suspension points, and dropping it releases the values it owns. A guard may release a lock or permit, while a connection object may close or return resources according to its implementation. No general guarantee makes the external effects of an arbitrary future reversible upon its destruction.

Suppose that a future has transmitted a complete request and is awaiting the remote response. Dropping the future may terminate the local wait and run local destructors. The remote service may still be executing the request, may have committed it or may never have received it. The protocol must supply evidence to distinguish these outcomes. A client timeout establishes only that the client's wait has ended.

An enclosing future drops the child futures it owns directly. A separately spawned task has a runtime-managed lifecycle and need not terminate when its former caller is dropped. In Tokio, dropping a `JoinHandle` detaches the task. Calling `abort` requests cancellation of an async task, while awaiting the handle permits observation of termination. A running `spawn_blocking` closure generally cannot be aborted. The particular API's documented exceptions and shutdown behaviour remain relevant.

## Trace a timeout through a write

A client may request the reservation of seat A7 under key `K`. The service sends an insert transaction to the database, then its request deadline expires. There are several materially different timelines:

| Point reached when the caller stops waiting | Possible durable outcome | Next step |
| --- | --- | --- |
| The operation has not sent its write | No write from that operation has reached the database | A retry may proceed, subject to the contract. |
| The database received work, but commit status is unknown to the caller | It may later commit or roll back | Resolve using the same idempotency key and the durable result; do not assume failure. |
| Reservation and idempotency result committed together | The reservation exists even if the response was lost | A matching retry returns the stored result. |
| The transaction rolled back | Neither change took effect, under the stated atomic transaction design | A retry may attempt the operation again. |

The row in which the database has received the work but the commit status is unknown presents the central difficulty. A retry-safe implementation requires a scoped key, uniqueness within that scope, rejection of a different logical request under the same key and a result committed atomically with the local effect. An expired record may no longer identify an old retry. Where a second external provider is involved, the local transaction cannot atomically cover its action. The provider's documented idempotency or a reconciliation process is required, with the remaining uncertainty stated explicitly.

## `select!` and partially completed operations

A service may await either a message or a shutdown signal. The following schematic example omits application-specific error handling.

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

The `select!` invocation polls both branches until one completes, after which the unchosen branch future is dropped. In this example, if the message branch wins, the loop awaits `handle(message)` before invoking `select!` again. A shutdown signal arriving during the handler is therefore not observed by the loop until the handler finishes. This behaviour may be desirable when accepted messages should complete, although it is a policy chosen by the program.

The safety of repeatedly dropping and recreating an operation depends upon its documented cancellation behaviour. A read that discards a partially filled local buffer may lose progress when restarted. Another interface may retain data in a caller-owned buffer or explicitly guarantee cancellation safety. The guarantees of the particular read, write, channel or lock operation must be examined. [Tokio's `select!` documentation](https://docs.rs/tokio/latest/tokio/macro.select.html) identifies relevant cases.

A comparison with `try_join!` reveals a related consequence of early return. If one branch returns an error, the macro can drop the unfinished branch future. This may be appropriate for independent reads, while a partially completed write demands closer attention. If a branch returns a separately spawned task's join handle, dropping that handle may detach the task. The choice of combinator therefore affects ownership and the lifetime of side effects.

The [Tokio cancellation lab](../T76-rust-backend/examples/tokio-cancellation/README.md) illustrates these task-ownership distinctions with runnable tests; it does not model remote side effects.

## Design a graceful shutdown in phases

Graceful shutdown consists of an ordered protocol rather than the instantaneous termination of all activity. Consider the replacement of one server instance while other instances continue serving traffic. The following sequence distinguishes admission, notification, draining, escalation and resource release.

1. **Stop admission.** Mark the instance unready according to the deployment environment, and stop accepting new work after allowing for the actual load balancer's propagation behavior. Readiness is a routing signal, not proof that traffic has already stopped.
2. **Notify owned tasks.** Send a cancellation signal to request-independent loops and task groups that are designed to cooperate. Closing a channel may also indicate that no more work will arrive.
3. **Drain within a deadline.** Await tracked in-flight requests and background work for a bounded interval. Decide which operations should finish, which may stop at safe boundaries, and how remaining time is shared.
4. **Escalate and report.** Request cancellation of remaining abortable async tasks, await their termination where practical, and report work that could not be confirmed stopped. A blocking closure already running or a remote operation may continue beyond the local request's lifetime.
5. **Release process resources.** Close listeners and pools according to the libraries' documented behavior, flush necessary telemetry within a bounded time, and exit. Durable recovery after a crash must not depend solely on this orderly path.

The deployment system may terminate a process abruptly or before the drain interval has elapsed. Durable queues, transactions and idempotency records must therefore preserve correctness across process loss. Graceful shutdown improves the usual path without replacing crash recovery. Other replicas can accept new work only insofar as routing and shared capacity permit.

The [Tokio cancellation lab](../T76-rust-backend/examples/tokio-cancellation/README.md) includes tests that close admission and wait for a controlled in-flight job and buffered jobs. A separate loopback TCP case also tests a drain deadline followed by abort. It does not establish cancellation of remote side effects.

## A task ownership table

A small service benefits from writing down who tracks each task and how it stops:

| Work | Owner and normal completion | Shutdown decision |
| --- | --- | --- |
| HTTP request | Server/request scope; response or error ends it | Stop new admission, then drain within the request and server deadlines. |
| Reservation transaction | Request or explicitly tracked worker owns it | Wait or cancel locally according to driver guarantees; recover unknown commit outcomes by key. |
| Cache refresh loop | Application task group owns its handle | Notify it to stop, let an in-progress refresh reach a defined boundary, then join. |
| CPU-heavy blocking job | A bounded blocking worker owns the closure | Stop admitting new jobs; a running closure needs cooperative stop checks if it must end early. |
| Durable external job | Queue/worker protocol, not only an in-memory handle | Acknowledge only according to the queue contract; use leases or recovery and tolerate redelivery where applicable. |

The table makes the assignment of responsibility visible without requiring a particular task-tracking library. A component lacking both a task handle and durable job state cannot reliably report that work has finished. Deliberately detached work can be acceptable where loss or delayed completion is explicitly permitted and resource use is bounded.

## Cancellation-safe state transitions

The analysis of cancellation can begin with the durable states of a logical reservation. A design may use `absent` and `completed`, or may also persist `in_progress` with a recovery rule. The transaction boundary determines which transitions survive interruption. If the key and reservation share a transaction, an abort rolls back both. An independently committed in-progress record may remain after a crash and require an owner, lease or recovery rule together with reconciliation of the provider's outcome.

The placement of operations within one async function does not make their sequence atomic. An await may suspend execution, a process may crash and a remote system may receive a request independently. Durable atomicity is supplied by the storage or protocol boundary. A compensating action is a further operation that may itself fail and therefore does not constitute a distributed rollback.

## Observe shutdown without inventing certainty

The shutdown record should distinguish cessation of admission, the number and duration of draining tasks and the work remaining at the deadline. A returned error, a request for cancellation and observed termination are different events. Logs should identify the task or operation class and its outcome without disclosing authentication material or raw personal request bodies.

An integration test may hold a transaction before commit, signal shutdown and subsequently allow the transaction to continue or roll back. The test can then inspect the reported task state and committed data. A separate timeout case can establish that the server ceases waiting, while the remote outcome still requires the recovery mechanism described above.

The [Tokio graceful shutdown guide](https://tokio.rs/tokio/topics/shutdown) covers notification and task tracking. The [`JoinHandle` reference](https://docs.rs/tokio/latest/tokio/task/struct.JoinHandle.html) describes detachment and abort behavior, and the [`CancellationToken` reference](https://docs.rs/tokio-util/latest/tokio_util/sync/struct.CancellationToken.html) describes one cooperative notification mechanism. These are building blocks; the application's effect boundaries and recovery policy remain its own responsibility.

## Analytical synthesis

The lifetime of a caller's interest, that of a local task and that of a remote operation may differ substantially. An orderly shutdown should specify which of these lifetimes it can observe and which outcomes require durable reconciliation. A signal requesting cancellation is insufficient evidence of termination.

---

**[← Previous](10-bounded-concurrency.md) · [Index](README.md) · [Next →](12-repeatable-delivery.md)**
