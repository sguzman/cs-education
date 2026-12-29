# Rust backend architecture · Reader-centered edition · Complete volume

This complete volume collects the reading index, every chapter and all Markdown appendices and lab notes. Links between included documents lead to sections of this volume. Linked source files and external references remain available at their original locations.

## Volume contents

- [Reading index](#reading-index)
- [Chapter 00 · Prologue — What Rust backend architecture involves](#chapter-00)
- [Chapter 01 · Futures, polling and tasks](#chapter-01)
- [Chapter 02 · Shared state, locks and ownership](#chapter-02)
- [Chapter 03 · Deadlines, cancellation and uncertain outcomes](#chapter-03)
- [Chapter 04 · Ownership and service boundaries](#chapter-04)
- [Chapter 05 · Transactions and concurrent writers](#chapter-05)
- [Chapter 06 · Latency, saturation and diagnosis](#chapter-06)
- [Chapter 07 · Repeatable tests and technical evaluation](#chapter-07)
- [Chapter 08 · A reservation service from request to recovery](#chapter-08)
- [Chapter 09 · From futures to scheduled tasks](#chapter-09)
- [Chapter 10 · Bounded concurrency and overload](#chapter-10)
- [Chapter 11 · Cancellation, task ownership and shutdown](#chapter-11)
- [Chapter 12 · Reproducible builds and trustworthy tests](#chapter-12)
- [Chapter 13 · Ownership, lifetimes and domain models](#chapter-13)
- [Chapter 14 · Typed errors across service boundaries](#chapter-14)
- [Chapter 15 · HTTP contracts, validation and retry semantics](#chapter-15)
- [Chapter 16 · Transactions, isolation and concurrent invariants](#chapter-16)
- [Chapter 17 · Schema evolution and mixed-version deployments](#chapter-17)
- [Chapter 18 · Observability: signals, context and service objectives](#chapter-18)
- [Chapter 19 · Performance investigation and capacity decisions](#chapter-19)
- [Chapter 20 · Service identity, authorization and operational configuration](#chapter-20)
- [Chapter 21 · Durable work, outboxes and duplicate delivery](#chapter-21)
- [Chapter 22 · An integrated service design and review](#chapter-22)
- [Chapter 23 · Channels, workers and ownership of shared work](#chapter-23)
- [Chapter 24 · Query plans, indexes and data access patterns](#chapter-24)
- [Chapter 25 · Caches, consistency and stale observations](#chapter-25)
- [Appendix 01 · T76 · Coverage and verification review](#appendix-01)
- [Appendix 02 · Loopback service measurement](#appendix-02)
- [Appendix 03 · PostgreSQL transaction lab](#appendix-03)
- [Appendix 04 · Reservation lab: ownership and local concurrency](#appendix-04)
- [Appendix 05 · A measured in-memory reservation workload](#appendix-05)
- [Appendix 06 · Tokio cancellation lab](#appendix-06)
- [Appendix 07 · T76 reading-unit verification](#appendix-07)

---

## Reading index

### Rust backend architecture · Reader-centered edition

[Complete Markdown volume](#rust-backend-architecture--reader-centered-edition--complete-volume)

English · Conversational explanatory register

Follow a reservation from the first request to the durable result. We'll use the same technical examples as the [contemporary edition](../T76-rust-backend/README.md), with a conversational explanation of the decisions and their consequences. The async chapters connect futures, scheduling, limits, cancellation and worker ownership to the rest of the service.

This is a provisional reading edition. Technical terms, code, qualifications and reference links retain their modern meanings. Reflections appear separately where they add something to the explanation. Reading does not establish a proficiency grade, and assessments remain separate.

#### Reading order

| Entry | Subject |
| --- | --- |
| [00 · Prologue — What Rust backend architecture involves](#chapter-00) | Chapter 00 |
| [01 · Futures, polling and tasks](#chapter-01) | Chapter 01 |
| [02 · Shared state, locks and ownership](#chapter-02) | Chapter 02 |
| [03 · Deadlines, cancellation and uncertain outcomes](#chapter-03) | Chapter 03 |
| [04 · Ownership and service boundaries](#chapter-04) | Chapter 04 |
| [05 · Transactions and concurrent writers](#chapter-05) | Chapter 05 |
| [06 · Latency, saturation and diagnosis](#chapter-06) | Chapter 06 |
| [07 · Repeatable tests and technical evaluation](#chapter-07) | Chapter 07 |
| [08 · A reservation service from request to recovery](#chapter-08) | Chapter 08 |
| [09 · From futures to scheduled tasks](#chapter-09) | Chapter 09 |
| [10 · Bounded concurrency and overload](#chapter-10) | Chapter 10 |
| [11 · Cancellation, task ownership and shutdown](#chapter-11) | Chapter 11 |
| [12 · Reproducible builds and trustworthy tests](#chapter-12) | Chapter 12 |
| [13 · Ownership, lifetimes and domain models](#chapter-13) | Chapter 13 |
| [14 · Typed errors across service boundaries](#chapter-14) | Chapter 14 |
| [15 · HTTP contracts, validation and retry semantics](#chapter-15) | Chapter 15 |
| [16 · Transactions, isolation and concurrent invariants](#chapter-16) | Chapter 16 |
| [17 · Schema evolution and mixed-version deployments](#chapter-17) | Chapter 17 |
| [18 · Observability: signals, context and service objectives](#chapter-18) | Chapter 18 |
| [19 · Performance investigation and capacity decisions](#chapter-19) | Chapter 19 |
| [20 · Service identity, authorization and operational configuration](#chapter-20) | Chapter 20 |
| [21 · Durable work, outboxes and duplicate delivery](#chapter-21) | Chapter 21 |
| [22 · An integrated service design and review](#chapter-22) | Chapter 22 |
| [23 · Channels, workers and ownership of shared work](#chapter-23) | Chapter 23 |
| [24 · Query plans, indexes and data access patterns](#chapter-24) | Chapter 24 |
| [25 · Caches, consistency and stale observations](#chapter-25) | Chapter 25 |

#### Examples and evidence

The [reservation lab](../T76-rust-backend/examples/reservation-lab/README.md), [Tokio cancellation lab](../T76-rust-backend/examples/tokio-cancellation/README.md) and [PostgreSQL transaction lab](../T76-rust-backend/examples/postgres-transactions/README.md) remain the runnable companions. The chapters identify schematic code where applicable. The [coverage review](../T76-rust-backend/coverage-review.md) and [verification notes](../T76-rust-backend/verification.md) describe the original labs and their limits.

The [track criteria](../../docs/proficiency/T76-rust-backend-architecture.md) describe the wider goals. This edition shares the original track's examples and criteria.

#### Reference appendices

The volume also includes the original lab guides, coverage review and dated measurement and verification records. These records retain their original scope and evidence. Runnable source files remain in the [original track](../T76-rust-backend/README.md).

- [Tokio cancellation lab](#appendix-06)
- [Reservation lab](#appendix-04)
- [PostgreSQL transaction lab](#appendix-03)
- [Coverage review](#appendix-01)
- [Verification notes](#appendix-07)
- [In-memory measurement](#appendix-05)
- [Loopback measurement](#appendix-02)

**[Back to volume contents](#volume-contents)**

---

## Chapter 00

**[Rust backend architecture · Reader-centered edition](#reading-index) / 00 · Prologue — What Rust backend architecture involves / Entry 1 of 26**

**[← Previous](#reading-index) · [Index](#reading-index) · [Next →](#chapter-01)**

---

### 00 · Prologue — What Rust backend architecture involves

You send a request to reserve a seat. From the outside it looks like one small action. Inside the service, someone must interpret the request, check the rules, change durable data and record what happened. Rust gives us ways to make ownership and shared access explicit. As we follow the request through the service, we'll also see where those tools stop and where a database or a protocol must take responsibility.

Rust brings a particular set of tools to this work. Its ownership and borrowing rules constrain how values can be accessed and how long references remain valid. Its type system can express distinctions between valid and invalid states. Its concurrency primitives make shared access explicit. These tools help prevent important classes of memory errors, but they do not establish that a reservation is unique or that a remote write happened exactly once. Those properties depend on the service's design and its environment.

#### How the ideas developed

Let's start with an old difficulty in systems programming. How do independently moving pieces of work coordinate when they need to exchange information? Threads allow multiple flows of control within a process. Shared memory makes communication convenient, while introducing the need to coordinate access. Research on communicating processes explored a different way to reason about concurrency through explicit communication. Both approaches appear in modern services. Tasks can exchange messages through channels or share data under a lock.

Network services add a second problem. A request can cross a process or machine boundary, and a missing response leaves the caller uncertain about what happened remotely. Database transactions and HTTP's method semantics address different parts of this uncertainty. Neither makes arbitrary operations across independent systems automatically atomic. This distinction becomes important when a client retries a write.

Hoare's 1978 paper on communicating sequential processes described parallel composition with explicit input and output between processes. Its model made communication visible in the program's structure. A Rust channel is a practical communication primitive, although its buffering, ownership and scheduling rules differ from the paper's model.

Another question is how to specify an object when operations overlap. Herlihy and Wing's work on linearizability formalized the idea that completed concurrent operations can be understood as taking effect at points between invocation and response, in an order consistent with real time. For a process-local reservation book protected by one mutex, the insertion or conflict decision inside the critical section can serve as the point for reasoning about a call. This argument assumes every relevant access uses that mutex. It does not establish the same property for independent processes or an external service.

Rust's async and await syntax became stable in Rust 1.39 in 2019. It expresses computations that can suspend while waiting for work such as network I/O. An executor polls futures and can run other ready tasks while one is waiting. The model lets many operations share a smaller set of worker threads. It also makes blocking calls, lock lifetimes and cancellation important design concerns.

#### A service viewed from the outside

From the client's side, the sequence looks quite simple. You send a seat and a request identifier, then wait for the result. The service validates the request, attempts to reserve the seat, and records a result. A second submission with the same request identifier should have a defined meaning. If the first response disappeared, the client needs a safe way to learn the original outcome.

A handler can parse HTTP input without deciding every business rule. A domain component can enforce the meaning of a reservation. A database can enforce uniqueness across all service instances. Instrumentation can show how long requests waited for a connection and how long the database spent executing a query. The architecture connects these responsibilities and states which guarantees each one provides.

#### Why architecture is a separate skill

A small function can give a perfectly accurate answer and still leave the service with an incorrect outcome. A function might check that a seat is free and return true. Another request can reserve the seat before the first caller writes its result. The function's answer was accurate when it ran, while the overall operation violated the reservation rule. Architecture requires us to identify the interval over which a claim must remain true and to decide which component can enforce it.

A similar distinction appears in performance. Making a handler asynchronous can free a worker during I/O waits. It does not increase the number of connections a database can serve. If more requests reach the database than it can process, the service still needs limits and a policy for overload.

For a technical evaluation, these distinctions determine what evidence is useful. A unit test can establish that a validation function rejects an empty identifier. A concurrent integration test can establish that two requests cannot both reserve the same seat under the tested conditions. Reviewing the schema and transaction logic helps explain why the observed result should generalize.

#### Reading this unit

We'll start with the mechanics of futures and shared state, then follow a reservation through cancellation, storage and recovery. Familiarity with functions, structs and basic control flow is useful. The ownership and error chapters explain the Rust-specific concepts used in later examples. They address the largest gap in the baseline. The next chapters cover cancellation, ownership and service boundaries, data correctness, reliability, and repeatable evaluation. Chapter 08 joins the ideas in a worked reservation flow. Chapters 09–11 return to the async and concurrency foundations in greater depth, from executor scheduling to admission control and shutdown; chapter 12 develops reproducible delivery and integration testing. Chapters 13–22 then develop domain design, error handling, HTTP contracts, transactional isolation, schema changes, observability, performance, operational security, durable messaging and an integrated architectural review. Chapters 23–25 examine channel-driven workers, query planning, and cache consistency.

The unit targets working knowledge and selected advanced situations. A multiple-choice result cannot establish implementation skill or production experience. The examples explain mechanisms and assumptions directly, with no exercises required. A fuller role textbook can extend the treatment to additional design alternatives, operational practice and implementation details.

#### Sources for context

- [Herlihy and Wing's work on linearizability](https://www.cs.columbia.edu/~wing/publications/CMU-CS-90-151.pdf) develops a correctness condition for concurrent objects.
- [Rust's async/await RFC](https://rust-lang.github.io/rfcs/2394-async_await.html) explains the language design.
- [Rust 1.39 release discussion](https://blog.rust-lang.org/2019/11/07/Async-await-stable) describes the stabilization of async and await.
- [Hoare's 1978 paper on communicating sequential processes](https://www.cs.cmu.edu/afs/cs/user/crary/www/819-f09/Hoare78.pdf) describes communication as a structuring principle for concurrent programs.
- [The Rust Book on concurrency](https://doc.rust-lang.org/book/ch16-00-concurrency.html) introduces threads and shared state.
- [Tokio's tutorial](https://tokio.rs/tokio/tutorial) explains an executor and its tasks.
- [PostgreSQL transaction documentation](https://www.postgresql.org/docs/current/tutorial-transactions.html) describes transaction boundaries.

#### How the pieces fit

Keep the reservation's rule in view as we go. The handler can understand the request, but only the component coordinating all writers can enforce uniqueness across service instances.

#### Reflection

A service can look almost effortless from the outside. Seeing the work behind a small request can make the system feel less mysterious, and the next boundary easier to approach.

---

**[← Previous](#reading-index) · [Index](#reading-index) · [Next →](#chapter-01)**

**[Back to volume contents](#volume-contents)**

---

## Chapter 01

**[Rust backend architecture · Reader-centered edition](#reading-index) / 01 · Futures, polling and tasks / Entry 2 of 26**

**[← Previous](#chapter-00) · [Index](#reading-index) · [Next →](#chapter-02)**

---

### 01 · Futures, polling and tasks

When you call an async function in Rust, you get a future, a value representing work that can progress when it is polled. The call constructs the future. To understand when the work happens, follow who polls it and what happens when the work has to wait.

#### From a call to a result

Start with a small example, where you can see the difference between making a future and waiting for its value.

```rust
async fn double(value: u32) -> u32 {
    value * 2
}

async fn total() -> u32 {
    let future = double(7);
    future.await + 1
}
```

The call to `double(7)` creates a future. The await expression drives that future until it produces a value, subject to the executor polling the enclosing future. In this example the work can finish immediately when polled. A network operation may need to wait for a socket to become ready. The future can report that it is pending and arrange for the task to be woken when progress is possible.

A pending future must arrange an appropriate wakeup. A wakeup tells the executor that the task may be able to progress. It does not guarantee that the next poll will finish. The executor may poll the task again, and the future can remain pending if the required resource is still unavailable.

#### What polling means

A poll gives the caller one of two answers. The future has finished, or it is still pending and must arrange to wake the task when progress may be possible. A pending result gives control back to the caller. The executor can then poll the task again. A wakeup can be coalesced with others, and a poll after a wakeup can still return pending.

Consider a socket read. On the first poll, no bytes may be available. The I/O machinery registers interest in readiness and the task yields. When the socket becomes ready, the runtime wakes the task. The next poll attempts the read again. Readiness is a signal to retry, so code must still handle the possibility that no progress can be made.

An await expression participates in this process within the enclosing future. It does not create a new task on its own. An async block that is constructed and immediately dropped generally never runs its body. Capturing or evaluating arguments before constructing the future can still have effects, so the distinction is about the async body.

#### Sequential awaits

When you place two awaits in sequence, the second operation generally begins after the first finishes.

```rust,ignore
// Schematic: load_left and load_right stand for application functions.
async fn load_pair() -> (u32, u32) {
    let left = load_left().await;
    let right = load_right().await;
    (left, right)
}
```

Here `load_right` is called after the first await completes. If both operations are independent, a runtime facility such as `tokio::join!` can poll both within the same task. The operations can make progress while the other waits. They do not necessarily execute CPU instructions in parallel. If the second operation depends on the first result, sequential awaits express that dependency directly.

#### Tasks and threads

It helps to keep two names apart here. A task is what the runtime schedules, while a thread is an operating-system resource. A multithreaded Tokio runtime can move a task between worker threads when the task is suspended, subject to the task's type requirements. Spawning a task does not create a dedicated thread.

A task that spends a long time computing without yielding can delay other tasks on the same worker. A blocking filesystem call can also occupy that worker while it waits. The runtime provides `spawn_blocking` for blocking work. Bound the number of such operations and consider a dedicated compute pool for sustained CPU work. Moving work to a blocking pool changes where the wait occurs. It does not make resource consumption unlimited.

#### A request timeline

Follow a handler through validation, a database wait and response formatting. The wait can release the worker for other ready work. When the query becomes ready, a wakeup makes the first task eligible to be polled again. The time between readiness and resumption can matter under load, particularly when workers are busy.

A service should therefore distinguish time spent waiting for external I/O from time spent waiting to be scheduled. An async function can still perform synchronous work. The presence of `async` in a signature provides no guarantee that every operation inside it yields promptly.

#### Spawning and type requirements

Spawning gives the runtime a separate task to schedule. That changes who owns the work and what data it may safely hold. In Tokio's multithreaded spawning API, the future must be Send and must not borrow short-lived caller data. Moving owned values into an async move block is a common way to satisfy the lifetime requirement. Moving a reference does not extend the lifetime of the data it points to.

A future may hold values across suspension points. If a non-Send value remains live across an await, moving that future between worker threads would be unsafe. The compiler can reject the spawn. A local executor can run some non-Send futures on one thread, but that choice changes the scheduling model and does not remove the need to avoid blocking.

A join handle lets the caller observe a spawned task's completion. Keep track of who owns the handle and who is responsible for shutdown. Detached work can otherwise outlive a request and continue consuming resources.

#### Boundaries of the example

One detail in the arithmetic deserves a boundary of its own. The example leaves overflow handling out, and large inputs can overflow. The scheduling explanation does not require that arithmetic to be used in a production handler. Real services also need deadlines and error propagation, developed in the following chapters.

[The Rust async book](https://rust-lang.github.io/async-book/) develops futures and executors in more detail. [Tokio's spawning chapter](https://tokio.rs/tokio/tutorial/spawning) explains task creation.

#### How the pieces fit

A future describes work, a task gives the runtime something to schedule, and a thread supplies execution time. When an await becomes pending, that distinction explains how another task can use the worker.

---

**[← Previous](#chapter-00) · [Index](#reading-index) · [Next →](#chapter-02)**

**[Back to volume contents](#volume-contents)**

---

## Chapter 02

**[Rust backend architecture · Reader-centered edition](#reading-index) / 02 · Shared state, locks and ownership / Entry 3 of 26**

**[← Previous](#chapter-01) · [Index](#reading-index) · [Next →](#chapter-03)**

---

### 02 · Shared state, locks and ownership

Imagine two tasks reaching the same cache entry. Each can be correct about what it saw, yet together they can make a change that violates the service's rule. We'll decide what must remain true while the tasks overlap, then choose a way to protect that rule.

#### Ownership and access

First, consider what an additional owner actually receives from `Arc<T>`. It shares the allocation through reference counting, while the contained type still determines which thread-safety guarantees are available. Cloning an Arc creates another owner of the same allocation. It does not clone the underlying value and does not by itself permit arbitrary mutation. The type's thread-safety properties still depend on the contained type.

A mutex provides exclusive access while a guard is held. The guard releases the lock when it is dropped. A read-write lock permits multiple readers or one writer. The choice depends on the access pattern and contention, and a read-write lock can still produce long waits when held for too long.

```rust
use std::sync::{Arc, Mutex};

fn increment(counter: &Arc<Mutex<u64>>) {
    let mut value = counter.lock().expect("counter lock poisoned");
    *value += 1;
}
```

The lock returns a guard that can be used to access the protected number. The increment occurs while the guard exists. When the function returns, the guard is dropped. The example assumes the counter will not overflow and treats a poisoned lock as a failure. Production code must decide how to handle those cases.

An atomic integer can support simple operations such as increments without a mutex around a separate read and write. An atomic read followed by an atomic write is not necessarily an atomic increment. Use an atomic read-modify-write operation when that is the required invariant. Memory ordering determines how operations relate to other memory accesses. Relaxed ordering can be sufficient for an independent statistics counter, but it does not publish unrelated state.

#### Choosing a synchronization boundary

Suppose the count and the cached value must change together. The synchronization boundary needs to cover the pair if readers must never see them out of step. If only the count matters, an atomic increment may suffice. If the count and cache entry must change together, separate atomic operations do not automatically make the pair indivisible. A mutex around the combined state can express that invariant more directly.

The lock's scope should cover the smallest operation that must appear indivisible to other users of the same lock. Holding it while formatting a response or waiting for a network call increases contention without protecting additional shared memory. Releasing it too early can also be wrong if another task can invalidate the decision before the update.

The type system prevents many data races in safe Rust. It does not prevent logical races such as checking a value under a lock, releasing the lock, and later acting on an outdated decision. The distinction is visible in the cache example below.

#### Locks across suspension

Picture a task holding a guard while it waits for I/O. Other tasks may need that same guard before they can proceed. A blocking mutex can be especially dangerous if a task blocks an executor worker trying to acquire the lock. If the holder needs that worker to resume and release it, progress can stop.

One useful pattern is to extract the data needed for an external operation while holding the lock, release the guard, then await the operation.

```rust
use std::sync::Mutex;

async fn publish_name(name: &Mutex<String>) {
    let snapshot = {
        let guard = name.lock().expect("name lock poisoned");
        guard.clone()
    };
    publish(snapshot).await;
}

async fn publish(name: String) {
    // Stand-in for an asynchronous I/O operation.
    println!("{name}");
}
```

The inner scope makes the guard's lifetime visible. The handler awaits publication after releasing the lock. The example's publish function only prints the value, while a real implementation might wait for I/O. The snapshot may become stale if another task changes the value. If correctness depends on the value remaining unchanged, the design needs a version check or another coordination strategy before applying the result.

An asynchronous mutex can wait without blocking a worker thread. It can be held across an await when its API permits, but long critical sections can still serialize requests. The choice between a short synchronous lock, an async lock and message passing depends on the operations performed while access is exclusive.

#### A snapshot and a version

A version number gives us a way to recognize that the world changed while we were away from the lock. A task reads both under a lock, then releases the lock while computing an update. Another task may change the entry during that computation. On returning, the first task can reacquire the lock and compare the current version with its snapshot. If the version differs, it must reconsider the update.

This approach avoids holding a lock during slow work. It introduces a conflict path that must be handled. The version must change on every relevant update, and the comparison and write must occur under the same protection. A version that can wrap or be reused requires additional care.

The [reservation lab](../T76-rust-backend/examples/reservation-lab/README.md) shows a check and insert under one `Mutex` and runs two competing threads against the same process-local state. It does not replace a database constraint.

Suppose the snapshot was version 4 and the current entry is version 5. An update computed from version 4 may overwrite someone else's work. Compare and update under the same lock, and make sure every relevant writer advances the version. If versions can be reused, equality alone can hide an intervening change.

#### Coordinating a cache

Now imagine ten requests arriving for the same missing key. We can let one loader do the work and let the others wait for its result. Requests for different keys can continue independently. The design must remove or complete the entry when loading fails or the loader is canceled. Otherwise later requests can wait indefinitely.

This is a local coordination mechanism. Separate service processes have separate memory unless the system explicitly coordinates them. A process-local mutex cannot enforce a database invariant across all instances.

[Tokio's shared-state discussion](https://tokio.rs/tokio/tutorial/shared-state) covers lock scope and task scheduling. [The Rust Book](https://doc.rust-lang.org/book/ch16-03-shared-state.html) explains shared state and mutexes.

#### How the pieces fit

Choose the boundary around the invariant. A lock that protects one value cannot keep a related value consistent unless the update covers both.

#### Reflection

It can be unsettling to see two perfectly reasonable actions produce an impossible result together. Giving the shared rule a clear home makes that uncertainty more manageable.

---

**[← Previous](#chapter-01) · [Index](#reading-index) · [Next →](#chapter-03)**

**[Back to volume contents](#volume-contents)**

---

## Chapter 03

**[Rust backend architecture · Reader-centered edition](#reading-index) / 03 · Deadlines, cancellation and uncertain outcomes / Entry 4 of 26**

**[← Previous](#chapter-02) · [Index](#reading-index) · [Next →](#chapter-04)**

---

### 03 · Deadlines, cancellation and uncertain outcomes

A timeout tells you how long the caller waited. Suppose a ledger write has already committed and its reply is delayed. When the caller's wait expires, the outcome remains uncertain. We'll follow what can still be running, then work out how to recover an answer safely.

#### Local and remote events

Follow the write across the process boundary. The remote service commits, its reply is delayed and the caller's deadline expires. That expired wait cannot undo the entry. Retrying with a new request identifier can create a duplicate.

Cancellation in Rust often occurs by dropping a future that is no longer being polled. Dropping it releases the local resources owned by that future according to their implementations. It cannot generally undo messages already sent to another process. A spawned task can also outlive the future that was waiting for its result. Tokio's join handles and cancellation APIs have distinct behavior, so ownership of background work should be explicit.

#### What dropping a wait can leave behind

To see what cancellation reaches, distinguish a spawned task from the handle used to observe it. Dropping a Tokio join handle detaches the task. Aborting a task requests cancellation. A blocking task that has already started generally cannot be stopped by aborting its handle. Design shutdown around the actual lifetime of the work.

For an async operation, dropping its future may discard local progress. Some operations are cancellation-safe in a select loop and others can lose progress when repeatedly restarted. A partially completed write, for example, can leave a peer with a prefix of the message. Inspect the operation's documented guarantees and keep protocol state where it survives the relevant cancellation boundary.

The [Tokio cancellation lab](../T76-rust-backend/examples/tokio-cancellation/README.md) illustrates these task-ownership distinctions with runnable tests; it does not model remote side effects.

For a concrete split, imagine the handler drops its local wait after sending the write. The ledger can still commit. A retry with a fresh key would look like a second operation, so the caller needs a way to ask about the first one.

#### A deadline budget

Give the entire request 500 milliseconds. If validation and queueing take 80, at most 420 remain for the downstream call and response handling. Giving each of three sequential calls a new 500 millisecond timeout can exceed the original budget substantially.

A deadline is an absolute point by which work should finish. A timeout is often a duration applied to one wait. Passing a remaining budget through layers makes the total limit easier to reason about. When a retry is allowed, it must fit within the same budget.

#### Safe retries

A safe retry starts with the meaning of repetition. An idempotent operation has the same intended effect when repeated as when performed once. HTTP defines idempotent method semantics for methods such as GET and PUT, but an application must still implement those semantics correctly. A POST can be made retry-safe through an application-specific idempotency key.

For a ledger write, the client supplies the same key on every retry of the same logical operation. The service records the key, a representation of the request and the result atomically with its own ledger entry. Reuse of the key with different input is rejected. If the original operation has committed, a later retry can return the stored result.

This description assumes the key and ledger update share an atomic storage boundary. If the charge is performed by an external payment provider, a local database transaction cannot atomically commit that provider's action. The design needs the provider's idempotency support, durable state describing the attempt and a reconciliation process for uncertain outcomes.

#### Backoff and overload

Consider a busy dependency receiving immediate retries from every caller. The extra work can prolong the very delay that triggered those retries. Bounded exponential backoff increases the delay between attempts. Jitter varies those delays across callers so they do not all retry at the same instant. A retry policy should set a maximum attempt count or time budget and restrict retries to operations that can safely be repeated.

A timeout can be a symptom of overload. Repeated retries increase load precisely when the dependency has less capacity. The system may need admission limits and load shedding in addition to a retry policy.

[Tokio's join handle documentation](https://docs.rs/tokio/latest/tokio/task/struct.JoinHandle.html) describes task cancellation and detachment. [Tokio's select tutorial](https://tokio.rs/tokio/tutorial/select) explains cancellation of selected branches. [HTTP semantics](https://www.rfc-editor.org/rfc/rfc9110.html#section-9.2) defines safe and idempotent methods.

#### How the pieces fit

The expired wait tells us little about the remote commit. A retained idempotency record can connect a retry to the earlier result, within the scope and lifetime of that record.

#### Reflection

A missing reply leaves an awkward space after a careful effort. There is some relief in knowing we can often return to the same recorded attempt and find out what happened.

---

**[← Previous](#chapter-02) · [Index](#reading-index) · [Next →](#chapter-04)**

**[Back to volume contents](#volume-contents)**

---

## Chapter 04

**[Rust backend architecture · Reader-centered edition](#reading-index) / 04 · Ownership and service boundaries / Entry 5 of 26**

**[← Previous](#chapter-03) · [Index](#reading-index) · [Next →](#chapter-05)**

---

### 04 · Ownership and service boundaries

A request enters as bytes and eventually becomes a decision about a reservation. Follow it through the transport, domain and storage layers with us. At each boundary, ask what the next component owns, which rules have already been checked and which failures it can meaningfully report.

#### Borrowing and ownership

When a function receives `&str`, it borrows a view into UTF-8 text owned elsewhere. A `String` owns its buffer, which matters if the value must survive the request. Borrowing is useful when a function only needs to inspect text during a call. When a record must outlive the request buffer, the record needs owned data or another owner whose lifetime is sufficient.

```rust
struct Reservation {
    seat: String,
}

fn make_reservation(seat: &str) -> Reservation {
    Reservation { seat: seat.to_owned() }
}
```

The conversion allocates owned text for the record. If the caller already owns a String and no longer needs it, a function that accepts a String can move it into the record instead. The appropriate interface depends on whether callers can transfer ownership and whether the function must retain the value.

Lifetimes describe relationships between references and their owners. Adding a lifetime annotation cannot make a temporary buffer live longer. Likewise, reserving capacity does not make arbitrary future mutation safe while shared references remain live. Rust's borrowing rules protect the validity of those references.

#### An interface expresses a promise

The parameter type gives a caller a useful clue about the promise being made. A borrowed view is limited by its owner's lifetime, while an owned `String` can be retained. A function returning a reference must tie the output to an owner whose lifetime the compiler can check.

This choice becomes visible when a handler creates a request body buffer and passes a slice to another component. A background task cannot retain a borrow after the buffer is destroyed. Moving an owned string into the task makes the ownership transfer explicit. Cloning is another option with an allocation cost that depends on the amount of data. Shared ownership can avoid copying a large immutable buffer.

#### Domain rules and transport

Imagine using the reservation rule from a command-line tool as well as an HTTP handler. A dependency on framework request types would make that harder. A reservation rule concerns seat identifiers and whether a reservation can be made.

A domain function can accept a validated value and return a domain result. The transport layer translates incoming data and maps errors to HTTP responses. Validation of a business invariant must occur at a boundary that every caller uses. Checking only the HTTP handler leaves other entry points free to bypass the rule.

#### Errors as data

A caller needs to distinguish a conflict from invalid input or an unavailable store. `Result<T, E>` gives those outcomes an explicit place in the interface. Those cases can require different responses and different logging.

```rust
enum ReservationError {
    InvalidSeat,
    AlreadyReserved,
    StorageUnavailable,
}
```

An error enum exposes meaningful cases to callers. A public library may mark an enum `#[non_exhaustive]` when future variants are expected. Downstream code must then include a fallback when matching it. That choice preserves room for evolution while requiring callers to decide how to handle unfamiliar cases.

#### Crate boundaries

One possible workspace puts domain rules, service wiring and the storage adapter in separate crates. Follow the dependencies to see which changes can remain local. The domain crate defines rules without depending on an HTTP framework. The service crate wires requests to the rules. The adapter translates persistence operations into the chosen database interface.

These boundaries have costs. Additional crates can complicate builds and introduce interfaces that change together anyway. Start with boundaries that reflect actual responsibilities, and split further when independent reuse or dependency control justifies the extra structure.

[The Rust Book on ownership](https://doc.rust-lang.org/book/ch04-00-understanding-ownership.html) and [recoverable errors](https://doc.rust-lang.org/book/ch09-02-recoverable-errors-with-result.html) provide the language foundations.

#### How the pieces fit

Let transport interpret the request, the domain enforce its rules and the adapter handle persistence. The types can make the handoff explicit without making every layer depend on the same framework.

---

**[← Previous](#chapter-03) · [Index](#reading-index) · [Next →](#chapter-05)**

**[Back to volume contents](#volume-contents)**

---

## Chapter 05

**[Rust backend architecture · Reader-centered edition](#reading-index) / 05 · Transactions and concurrent writers / Entry 6 of 26**

**[← Previous](#chapter-04) · [Index](#reading-index) · [Next →](#chapter-06)**

---

### 05 · Transactions and concurrent writers

Two workers can both check a seat and both see it free. If they then write independently, each check may have been accurate while the final state breaks the rule. We'll follow that race into the database and locate the point where every writer must obey the same constraint.

#### The check-then-insert race

Let both requests check seat 12 before either inserts. Each sees no row, so each proceeds. Without a constraint or coordination, both inserts may succeed. A mutex in one process does not prevent another process from performing the same sequence.

A unique constraint on the seat identifier can enforce one reservation per seat in a simple schema.

```sql
CREATE TABLE reservations (
    reservation_id bigint GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    seat text NOT NULL UNIQUE
);
```

The database checks uniqueness for concurrent writes. The application should handle the conflict as an expected outcome. If the domain permits canceled reservations or multiple events with the same seat number, the key or constraint must reflect that scope. For example, uniqueness might apply to an event and seat pair.

#### Atomic changes

A reservation and its inventory adjustment may need to commit together. A transaction gives those changes one commit or rollback boundary. Atomicity prevents a partial commit. Isolation determines which concurrent changes a transaction can observe and which interleavings can succeed.

PostgreSQL's default Read Committed isolation gives each statement a view of data committed before that statement began, with additional rules for concurrent updates. A transaction that reads a quota and later inserts a usage row can race with another transaction performing the same steps. Merely placing those statements in a transaction does not enforce the quota.

One approach is a guarded update of a single quota row.

```sql
UPDATE quotas
SET used = used + 1
WHERE account_id = $1 AND used < capacity
RETURNING used;
```

If the row exists and the update returns a value, the transaction can insert the associated usage record. If no row is returned, the caller must distinguish an exhausted quota from a missing account as needed. Both the update and usage insert belong in the same transaction. The schema and all writers must preserve the assumptions about the quota row.

Another approach is serializable isolation with retry handling. PostgreSQL can abort a transaction when concurrent execution cannot be reconciled with a serial order. The application must retry the entire transaction where appropriate, with a bounded policy. External side effects inside a retryable transaction require special care.

#### What happens when the insert conflicts

With a unique seat constraint, the second insert may have to wait for the first transaction. The first transaction's outcome determines whether the second conflicts or can proceed. One may wait for the other transaction to finish. If the first commits, the second encounters a conflict. If the first rolls back, the second may proceed. The application maps the outcome to the domain contract.

PostgreSQL also supports conflict-handling syntax for inserts. Its precise effect depends on whether the statement does nothing or updates an existing row. An update on conflict is appropriate only when updating the existing record is a valid domain action. Blindly replacing another reservation would violate the intended rule even though the uniqueness constraint remains satisfied.

#### Idempotency and stored results

A request key can connect a retry to the original operation. Store its meaning and result with the business write so a crash cannot leave an unrecorded success. If two requests use the same key with different payloads, silently returning the first result hides an error. If the key is stored only after the business write, a crash between those steps can permit a duplicate.

Where possible, record the key, the business change and the result in the same transaction. A real implementation must also define key scope, retention and behavior when another request is still processing the same key. These choices determine how long a retry remains safe.

[PostgreSQL's transaction tutorial](https://www.postgresql.org/docs/current/tutorial-transactions.html), [constraints](https://www.postgresql.org/docs/current/ddl-constraints.html) and [isolation documentation](https://www.postgresql.org/docs/current/transaction-iso.html) describe the underlying guarantees.

#### How the pieces fit

Follow the two inserts all the way to commit. A database constraint reaches every writer using that database, while a process-local lock reaches only the participants using that lock.

#### Reflection

The surprising part is how little either worker did wrong on its own. Once the race is visible, the fix has a place to live.

---

**[← Previous](#chapter-04) · [Index](#reading-index) · [Next →](#chapter-06)**

**[Back to volume contents](#volume-contents)**

---

## Chapter 06

**[Rust backend architecture · Reader-centered edition](#reading-index) / 06 · Latency, saturation and diagnosis / Entry 7 of 26**

**[← Previous](#chapter-05) · [Index](#reading-index) · [Next →](#chapter-07)**

---

### 06 · Latency, saturation and diagnosis

Most callers may receive a quick answer while a smaller group waits long enough to notice. We'll look at response times as a distribution, then connect that distribution to resource limits and the evidence available during an incident.

#### Measurements and boundaries

Choose two points before talking about latency. The time from arrival to response answers a different question from the time spent executing a database query. Throughput is the amount of work completed per unit of time. Error rate is the fraction of requests that fail under a defined classification.

A p99 latency is a value at or below which roughly 99 percent of observed requests fall, under the chosen quantile method and window. A small sample makes the estimate unstable. Report request counts and measurement windows alongside percentiles. Aggregating percentiles by averaging them across instances generally does not produce the fleet-wide percentile. Histograms or other suitable distributions support more meaningful aggregation.

#### Locating a delay

Imagine the median staying near 40 milliseconds while p99 rises from 120 to 900. Those illustrative values suggest a worsening tail, and leave the cause open. It does not by itself identify the cause.

A trace can divide the request into spans for queueing, connection acquisition, query execution and response processing. If connection acquisition grows while query execution remains steady, pool saturation is a plausible explanation. If query spans grow, inspect the query plan, locks and database workload. Correlate the observations with the release and with changes in traffic.

#### Reading a latency distribution

Take ten requests, nine near 20 milliseconds and one at 400. The mean is about 58 milliseconds, which gives you a poor picture of the nine fast requests and the one slow one. The median stays near 20 milliseconds. The slow observation still matters to the affected caller. With only ten samples, a high percentile is a poor estimate of a stable tail.

For a real service, compare equivalent time windows and traffic classes. A change in the proportion of expensive requests can shift aggregate percentiles without changing the performance of any one endpoint. Segment by relevant operation and record counts before attributing the shift to a code change.

#### Resource limits

Think about a queue that accepts work indefinitely while its consumer falls behind. Eventually the waiting work can exhaust memory. A bounded queue makes capacity explicit. When full, the service can reject, shed or defer work according to its contract. The response should guide clients toward an appropriate retry policy where applicable.

Increasing a connection pool is not always a remedy. The database may already be saturated, and more concurrent queries can increase contention. A useful mitigation is evaluated against the service's latency and error objectives and the dependency's resource budget.

#### Operational evidence

When an incident unfolds, metrics show the broad pattern, traces connect operations for a request and logs record individual events. Each contributes a different piece of evidence. Correlation identifiers can help join these signals, but logs should avoid secrets and unnecessary personal data.

A reliable investigation records the hypothesis, evidence and effect of a change. If increasing a limit reduces queueing but raises database latency, the bottleneck may have moved. Measure both the service and its dependency before declaring the change successful.

[OpenTelemetry's signal overview](https://opentelemetry.io/docs/concepts/signals/) describes metrics, traces and logs. [Google's handling overload chapter](https://sre.google/sre-book/handling-overload/) discusses overload controls.

#### How the pieces fit

The tail of the latency distribution points to callers whose experience the median can hide. Measure the intervening waits before deciding which resource is responsible.

---

**[← Previous](#chapter-05) · [Index](#reading-index) · [Next →](#chapter-07)**

**[Back to volume contents](#volume-contents)**

---

## Chapter 07

**[Rust backend architecture · Reader-centered edition](#reading-index) / 07 · Repeatable tests and technical evaluation / Entry 8 of 26**

**[← Previous](#chapter-06) · [Index](#reading-index) · [Next →](#chapter-08)**

---

### 07 · Repeatable tests and technical evaluation

A passing test is an observation under particular conditions. To make it useful to someone else, we'll follow the inputs, tools and environment that produced it, then see what a concurrent reservation test can actually establish.

#### Test boundaries

Start with the boundary you want to examine. A unit test can inspect a rule alone, while an integration test can include the handler and PostgreSQL. An end-to-end test may include the deployed service and external dependencies. Each wider boundary covers more interactions while introducing more sources of variation.

For a reservation service, a unit test can check seat identifier validation. An integration test can start a database with the expected schema, issue concurrent reservations for the same seat and verify that only one commits. The latter checks the database constraint and the service's conflict handling together.

#### Isolating state

A test that passes alone can fail beside another test using the same port or database. Give each run isolated resources and arrange cleanup on failure too. Give each test run isolated resources, allocate available ports where practical and initialize fixtures explicitly. Cleanup should run on failure as well as success.

A test can still be nondeterministic if it depends on arbitrary sleeps. Prefer a signal that indicates readiness or completion. Bound waits so a failed dependency produces a useful failure rather than hanging indefinitely.

#### Reproducing a build

For an application, `Cargo.lock` records the resolved dependencies. Committing it and using `--locked` makes an unexpected resolution change visible. The `--locked` option tells Cargo to fail if it would need to change the lockfile.

```sh
cargo test --locked
```

This command checks tests using the locked dependency graph. It does not pin the compiler, operating system, database version or environment variables. Reproducible builds and tests require attention to those inputs as well. A container can capture many of them, but an unpinned base image or a dependency fetched from a changing source can still introduce variation.

A CI configuration should declare the toolchain and service versions, supply nonsecret test configuration and record enough logs to diagnose failures. Credentials belong in the CI secret mechanism where needed. They do not belong in fixtures committed to the repository.

#### A reproducible test boundary

For the race test, prepare a fresh database, apply the real migrations and let two requests contend for the same seat. Inspect both responses and the committed rows. A synchronization point can help both requests reach the contested operation.

The test should verify the invariant independently of which request wins. It can expect one successful reservation and one conflict if that is the documented contract. If both requests share an idempotency key, the expected behavior changes. The test's fixtures and assertions must make that distinction explicit.

A failure should capture enough context to reproduce it without exposing secrets. Record toolchain and dependency versions, relevant configuration, the test identifier and the observed responses. Clean up isolated resources even when an assertion fails.

#### Evaluating a candidate solution

Suppose a candidate implementation passes the supplied tests but duplicates a ledger entry during concurrent retries. The missing evidence concerns the invariant under that interleaving. Compare the implementation with the stated invariant. Construct a controlled test that issues concurrent requests with the same key and checks the number and contents of committed entries. A failure in the test setup must be distinguished from a failure of the implementation.

A different implementation may be correct even when it differs from a reference solution. Review observable behavior, assumptions and resource limits. Record the evidence and any untested cases. A passing test suite supports the tested claims, while code review can reveal gaps in the suite.

[Cargo's build options](https://doc.rust-lang.org/cargo/commands/cargo-build.html) describe locked builds. [The Rust Book on test organization](https://doc.rust-lang.org/book/ch11-03-test-organization.html) explains unit and integration tests.

#### How the pieces fit

A useful test records the conditions under which its claim held. A concurrent database test adds evidence about a race that a domain-only test cannot exercise.

---

**[← Previous](#chapter-06) · [Index](#reading-index) · [Next →](#chapter-08)**

**[Back to volume contents](#volume-contents)**

---

## Chapter 08

**[Rust backend architecture · Reader-centered edition](#reading-index) / 08 · A reservation service from request to recovery / Entry 9 of 26**

**[← Previous](#chapter-07) · [Index](#reading-index) · [Next →](#chapter-09)**

---

### 08 · A reservation service from request to recovery

Let's assemble the pieces around one reservation. The service has several instances, and a client may retry after losing a reply. We'll trace the request from validation to the committed result and see which component can enforce each part of the contract.

#### Define the contract

Begin with the client contract. The request carries an event, a seat and an idempotency key. Parsing establishes that the fields are well formed; the domain still decides whether the operation is allowed. A valid request still may conflict with a reservation made by another user.

The response distinguishes success, an invalid request and an already reserved seat. A storage outage is a service failure. If the service cannot determine whether a write committed, the contract should give the client a way to retry safely or retrieve the outcome.

#### Coordinate durable state

Across several instances, the database can enforce uniqueness for the event and seat. A separate scoped record connects a logical request to its result. The service defines the key's scope so one client's key cannot accidentally select another client's result.

Within a transaction, the service obtains or creates the relevant key record, verifies that any existing request has the same meaning, attempts the reservation and records the outcome. The precise locking or conflict-handling sequence depends on the schema and isolation level. A naive read followed by insert can race, so the key itself also needs a uniqueness constraint and explicit conflict handling.

If a competing transaction owns the same key, the service can wait within its deadline or return a documented in-progress response. It must not treat a key with an unfinished result as a completed success. The design should specify what happens if the owner crashes before committing.

#### Schedule without blocking

While the handler waits for the database, an async-compatible driver can let its worker do other work. Keep blocking work bounded and away from the async workers. Shared in-memory counters can track local statistics, while the database remains responsible for uniqueness across instances.

The service bounds concurrent database work according to measured capacity. A request spends part of its deadline waiting for a connection. If the remaining budget is too small, admitting more work may only increase contention. A bounded queue or explicit rejection makes the behavior predictable under a burst.

#### Recover from a lost response

Now let the transaction commit and the response disappear. The client repeats the same key and input, allowing the service to retrieve the recorded outcome.

If the original transaction rolled back, the retry can attempt the operation again under the same key. If the first operation involved an external system outside the database transaction, the service needs additional reconciliation. A local record alone cannot prove the external side effect occurred exactly once.

#### Trace one failure through the layers

Trace the retry through parsing, domain logic and storage. The stored input must match before the service returns the earlier result. The handler parses the request and passes its validated values to the domain operation. The storage layer finds the committed key and compares the request's meaning with the stored input. The result matches, so it returns the recorded outcome.

Now consider a different client reusing the same key with a different seat. The request meaning does not match. Returning the old success would mislead the client. The service rejects the reuse according to its contract. If keys are scoped per client, the lookup must include that scope.

Finally, suppose the service fails before the transaction commits. The reservation and key record roll back together. A later retry can attempt the operation. This behavior depends on both changes sharing the transaction and on the application handling concurrent inserts for the key. A separate write to an external system would require its own recovery design.

#### Observe and evaluate

To understand the path in operation, measure queue wait, connection wait and query time separately. A trace can connect those intervals for one request. Attach a trace identifier to the operations that make up the request. Avoid placing raw credentials or sensitive request bodies in logs.

An integration test can run two requests for the same seat and inspect the committed rows. Another can repeat a key after simulating a lost response. A controlled failure can interrupt the transaction before commit and verify that a later retry has a defined outcome. These tests are worked examples of the contract's evidence, with isolated storage and bounded waits.

The design is complete only within its stated assumptions. Retention of idempotency records, database failover, schema migration and recovery procedures can change the guarantees. Document those limits so a future change can be evaluated against them.

#### How the pieces fit

The same key connects the retry to the committed reservation, and the unique seat constraint settles competition between different requests. Both guarantees matter when the reply goes missing.

#### Reflection

The quiet after a lost response needn't force a fresh attempt. A durable record can give the caller a way back to the work already done.

---

**[← Previous](#chapter-07) · [Index](#reading-index) · [Next →](#chapter-09)**

**[Back to volume contents](#volume-contents)**

---

## Chapter 09

**[Rust backend architecture · Reader-centered edition](#reading-index) / 09 · From futures to scheduled tasks / Entry 10 of 26**

**[← Previous](#chapter-08) · [Index](#reading-index) · [Next →](#chapter-10)**

---

### 09 · From futures to scheduled tasks

A handler can have several operations in flight while using far fewer worker threads. Let's follow one poll through the handler. We'll see when a worker can move on, when it stays busy and what changes when you spawn separate work.

This chapter follows one request down to the polling boundary and back. It builds on [chapter 01](#chapter-01), which introduced the vocabulary. The purpose is to make it possible to look at a handler and predict where its concurrency comes from, where it does not, and why a seemingly asynchronous service can still become unresponsive.

#### Three entities with different responsibilities

Keep three things in view as we follow the request. A future represents work that can be polled, a task is scheduled by the runtime and an executor chooses runnable tasks. The future's output type says what it produces if it completes. A future may hold state: for example, which part of a request has already been encoded or which child operation is currently waiting. A future is not automatically a thread and, when it is first constructed, its asynchronous body has not necessarily run.

A **task** is a unit the runtime schedules. A task contains a top-level future and bookkeeping that lets the runtime wake and poll it. One task may contain several nested futures: a handler future can await a database future, which in turn awaits a socket-read future. They do not become separate tasks merely because they are nested or because there are several `async fn` calls.

An **executor** decides which runnable tasks to poll. A multithreaded executor can run different tasks on different workers, subject to the runtime's rules and the tasks' thread-safety requirements. A single-threaded executor can interleave tasks but cannot execute two ordinary pieces of Rust code simultaneously on that one thread. Both arrangements can overlap I/O waits.

This distinction changes how we reason about capacity. Ten thousand pending socket operations do not imply ten thousand OS threads. Conversely, one CPU-bound task that monopolizes a worker can delay unrelated tasks even when those tasks use async APIs.

#### Follow a poll through a handler

Imagine the handler reaching `query.await`. Follow the handler alongside the runtime and database in this illustrative timeline. Real drivers also manage connections, buffers and protocol details.

| Moment | Handler and driver | Runtime and external system |
| --- | --- | --- |
| 1 | The executor polls the handler. The handler polls the database future. | A worker is executing this poll. |
| 2 | The driver cannot yet finish the query. It arranges for a wakeup when the relevant resource may progress and returns `Pending`. | The handler also returns `Pending`; its worker can poll another runnable task. |
| 3 | The database sends a response. | The I/O machinery observes readiness and wakes the task. |
| 4 | The executor later polls the task again. The driver attempts to read and decode the response. | A wake makes the task eligible to run; it does not promise immediate scheduling or completion. |
| 5 | Once the child returns `Ready`, the handler continues after the await and formats its response. | The poll finishes when it either completes or reaches another pending operation. |

The last row matters: an `await` is a *possible* suspension point, not an instruction that always yields. If the awaited future is ready when polled, execution can continue in the same poll. If it is pending, the enclosing task can return control to its executor. The readiness notification is not the data itself; an attempted read can still discover that no data is currently available.

The contract for implementing a custom future is more subtle than simply saying “call wake eventually.” A future returning `Pending` must arrange a notification when it can make progress and must use the relevant current waker; races between checking readiness and registering interest require care. Most service code should use an existing runtime and I/O library rather than inventing this machinery. The [standard library's `Future` documentation](https://doc.rust-lang.org/std/future/trait.Future.html) describes `poll` and the waker contract.

#### Sequential, joined and spawned work

Suppose the handler needs both an event and the user's account. Their independence gives us a choice about how to arrange the waits. There are several possible arrangements:

```rust,ignore
// Each line starts after the preceding await completes.
let event = load_event(event_id).await?;
let user = load_user(user_id).await?;
```

If the first call takes 120 ms and the second takes 80 ms, their elapsed waiting time is approximately 200 ms, ignoring local work and scheduling delays. The second function call occurs after the first await completes. That ordering can be useful when the second call requires information obtained from the first, or when the first failure should prevent the second request entirely.

Now construct both futures before waiting for them:

```rust,ignore
let (event_result, user_result) = tokio::join!(
    load_event(event_id),
    load_user(user_id),
);
let event = event_result?;
let user = user_result?;
```

`join!` polls these branches within the **current task**. If both calls spend most of their time waiting independently and both begin promptly, elapsed time may approach the longer wait, around 120 ms in this example. It can also be greater: the operations may contend for the same connection pool, the executor may be busy, or one branch may spend significant time in a single poll. `join!` is concurrent, but its branches are not independently scheduled tasks and cannot run in parallel within that one task. The `?` operators here execute after both branches finish; this example deliberately does not fail fast. A different combinator such as `try_join!` has different early-return and cancellation consequences, discussed in [chapter 11](#chapter-11).

Spawning creates a separately scheduled task:

```rust,ignore
let event_task = tokio::spawn(load_event_owned(event_id));
let user = load_user(user_id).await?;
let event = event_task.await??;
```

These snippets are schematic: identifiers, argument types, error conversions and functions depend on the application. The two `?` operators in the last line represent two different failure layers: the spawned task's join can fail, and the operation inside it can return an application error. In real code those error types must be compatible with, or explicitly converted into, the caller's error type.

Spawning changes ownership and lifecycle, not merely speed. If loading the user fails at `?`, the join handle is dropped before it is awaited. In Tokio, dropping a `JoinHandle` detaches the task; the event load may continue. That may be intentional, but it is not the same behavior as keeping both branches within the parent future. Spawning also requires the spawned future and its output to meet the API's `Send` and `'static` bounds. `'static` means the task cannot contain a non-static borrowed reference that may expire while it is running; it does **not** mean the task or its data must live forever. `async move` transfers captures into the future, but moving a short-lived reference still leaves a short-lived reference.

The [Tokio cancellation lab](../T76-rust-backend/examples/tokio-cancellation/README.md) illustrates these task-ownership distinctions with runnable tests; it does not model remote side effects.

Notice what the two question marks in `event_task.await??` are separating. The first deals with joining the task, and the second with the result returned by the operation inside it. If the user lookup returns early before this await, the task's handle is dropped and the event load can continue.

#### When a worker cannot make room

In the handler below, watch what happens to the worker before it reaches the next await.

```rust,ignore
async fn render_preview(input: PreviewInput) -> Preview {
    let image = expensive_synchronous_render(input);
    store_preview(image).await
}
```

The function is asynchronous as a whole, but the render runs synchronously when the task is polled. Until that call returns, the worker cannot poll other tasks on that thread. If enough workers are occupied, timers and unrelated network tasks can wait even if the machine is otherwise capable of accepting connections. A library that performs blocking disk or network I/O can have the same effect.

`spawn_blocking` moves blocking work to Tokio's blocking pool; it does not turn the computation into nonblocking I/O, nor does it make a running blocking function safely preemptible. That pool can grow up to its configured limit and queue additional work, so CPU-heavy jobs still require explicit concurrency control. A bounded admission mechanism or a separate compute pool can keep image rendering from consuming every core. See [Tokio's blocking-task documentation](https://docs.rs/tokio/latest/tokio/task/fn.spawn_blocking.html).

There is a second, less obvious case: a task may keep making progress without reaching a pending await. For example, a large in-memory loop can stay inside one poll. Yielding occasionally may improve responsiveness, but the right frequency depends on the work and runtime; it is not a substitute for measuring CPU use or bounding admitted work. Rust's `async` keyword by itself does not impose preemption.

#### Diagnosing the timeline rather than guessing

A one-second request and a 20-millisecond median query can both be real. To find the missing time, measure the boundaries between arrival and response. The request might wait 700 ms for a connection before the query starts, spend time in the driver, or be delayed before its task is polled again. It might also be blocked elsewhere.

Instrument the boundaries separately: request start, admission wait, pool acquisition, query duration, and response completion. Record durations for the same population of requests and include error and timeout counts; looking only at successful queries can hide the slowest requests that timed out before executing a query. A trace can join events for an individual request, while a histogram can describe the distribution across requests. Neither a low average nor one healthy trace establishes that tail latency is healthy.

A practical investigation compares two competing accounts. If queue and pool waits grow with load while query execution remains steady, scarce admission or connections are plausible contributors. If CPU is saturated and tasks spend long stretches doing synchronous computation, executor starvation is plausible. These observations guide further measurement; they do not identify a root cause by themselves. [Chapter 10](#chapter-10) turns the queueing question into an explicit design problem.

#### References and limits

The [Tokio spawning tutorial](https://tokio.rs/tokio/tutorial/spawning) explains task bounds, and the [`join!` documentation](https://docs.rs/tokio/latest/tokio/macro.join.html) distinguishes concurrent branches in one task from separately spawned tasks. The examples above illustrate control flow; they omit a particular HTTP framework and database driver, and their numeric durations are hypothetical.

#### How the pieces fit

An await can complete during the current poll or yield when it is pending. A wakeup makes a task eligible to run; the executor still decides when it gets another turn.

#### Reflection

An async program can feel like a room full of activity until one worker gets stuck. Following a single poll gives that confusing pause a shape we can investigate.

---

**[← Previous](#chapter-08) · [Index](#reading-index) · [Next →](#chapter-10)**

**[Back to volume contents](#volume-contents)**

---

## Chapter 10

**[Rust backend architecture · Reader-centered edition](#reading-index) / 10 · Bounded concurrency and overload / Entry 11 of 26**

**[← Previous](#chapter-09) · [Index](#reading-index) · [Next →](#chapter-11)**

---

### 10 · Bounded concurrency and overload

A service that handles one request correctly can still fail when many arrive together. We'll follow the waiting work and decide where to put limits, so a busy service has a defined response when demand exceeds capacity.

The goal of bounded concurrency is not to guarantee that every request is accepted. It is to make resource use and waiting behavior deliberate. A rejection that arrives early and tells a client when to retry can be more useful than accepting work into a queue that cannot possibly meet its deadline.

#### Concurrency, throughput and waiting

**Concurrency** is the number of operations in progress during an interval. **Throughput** is the rate of completed operations, such as 80 requests per second. **Latency** is the elapsed time for an individual operation, including waiting and execution. Increasing concurrency can raise throughput while resources were underused, but it can also increase waiting and contention after a bottleneck is saturated.

Suppose a reservation service owns a pool of ten database connections and each transaction occupies one connection for an average of 100 ms. In an idealized steady state, ten independent connections completing ten transactions per second each suggest an upper bound of about 100 completions per second. This is not a prediction of actual capacity: database CPU, locks, network delays, uneven request durations, other users of the database and pool overhead can all reduce it. The purpose of the arithmetic is to reveal that starting 2,000 transactions at once does not create 2,000 database connections.

If requests arrive at 120 per second while the system can sustainably finish only 100 per second, backlog grows by roughly 20 requests each second until something changes. A finite queue fills; an unbounded queue grows until a different resource becomes the limit. The real system is bursty, so short overload does not necessarily imply sustained failure, but no queue can absorb an indefinitely positive imbalance.

Little's Law relates long-run averages in a stable system: average items in a system `L` equals average arrival rate `λ` times average time in the system `W`, when the same population and boundaries are measured consistently. At 80 completed requests per second and an average in-system duration of 0.2 seconds, the average in-flight population is about 16. This is a relationship among averages under suitable steady-state conditions, not a formula for choosing the exact semaphore size or predicting a percentile. During rapidly growing overload the steady-state assumptions may not apply.

#### The hidden queue in a task-per-request design

A task per request can conceal a queue. Even with a bounded connection pool, many tasks may be waiting for a slot. Each waiting task can hold a request body, captured data, tracing context, timers and other resources. The pool size limits one resource; it does not automatically bound all memory consumed before that resource is acquired.

Draw the sequence as four stages:

1. Accept a request and read some input.
2. Obtain permission to begin the expensive operation.
3. Acquire a database connection and execute the transaction.
4. Return a response and release the resources.

Each stage can have its own queue, limit and deadline. If the server has already buffered a large body before admission, a semaphore around step 3 cannot retroactively prevent that memory use. Body-size limits, connection limits and database permits address different boundaries.

#### Permits express a concurrency limit

Think of a semaphore permit as permission to enter a limited region of work. The Tokio guard releases it when dropped. This is useful with early returns and error propagation because the normal scope exit path does not require a separate manual release.

```rust,ignore
// Schematic: choose application-specific error and response types.
let permit = match limiter.try_acquire() {
    Ok(permit) => permit,
    Err(_) => return Err(ServiceError::Overloaded),
};

let result = reserve_seat(request).await;
drop(permit); // the protected operation has ended
result
```

`try_acquire` does not wait for a permit; this design sheds load immediately when all permits are in use. A production handler needs an explicit mapping from `Overloaded` to its protocol response and should distinguish a temporarily unavailable permit from a closed semaphore if that distinction matters. Also decide whether the permit protects only the database transaction or the whole request. Holding it while formatting a large response can reduce database concurrency for a period when no database work is happening. Releasing it before work actually finishes defeats the bound.

Alternatively, an async acquisition can wait for a permit. Waiting is useful when short bursts are normal and brief queueing improves utilization. But an async wait queue can itself grow, so bound the number of waiting requests elsewhere or choose a finite, explicitly controlled queue. Put a deadline on admission and ensure cancellation releases any resources owned by a canceled waiter. Tokio's [`Semaphore` documentation](https://docs.rs/tokio/latest/tokio/sync/struct.Semaphore.html) specifies permit behavior and queueing semantics for its API.

#### A queue needs a policy, not just a size

Give the service 20 permits and space for 40 waiting requests. The queue still needs a policy for requests whose deadlines are nearly spent. Suppose a request has 500 ms from arrival to response. If its queue wait is already 480 ms, it has little time left for a database transaction and response. Continuing anyway may add load while offering almost no chance of meeting the contract.

One policy is to reject at the queue boundary when it is full. Another is to wait only while a useful portion of the deadline remains. A third separates quick reads from expensive exports so that a batch of exports cannot occupy all slots needed for reservations. These policies make different tradeoffs: immediate rejection favors low latency for admitted work, whereas some queueing can absorb a brief burst. The right limit is measured under representative load and revisited as workload or infrastructure changes.

A finite queue is not automatically fair in the product sense. FIFO ordering can protect earlier arrivals but let one tenant's burst delay everyone else. Per-tenant limits or separate capacity pools can improve isolation, at the cost of additional tuning and the possibility of leaving some capacity unused. Priority rules need an explicit policy for starvation and for the workload that is allowed to preempt another.

#### Timeouts do not erase the work

A timeout after 300 milliseconds of waiting and 200 milliseconds of transaction work leaves a question about the work already sent. If the transaction was already sent to a database, the application must understand the driver's cancellation and connection behavior. If it was handed to an independently spawned task, dropping the wait may leave that task running. A permit owned by the running task must remain held until the protected work really ends; releasing the permit just because the client stopped waiting can allow more underlying work than intended.

This is why **ownership** of the permit and task is part of the resource limit. If the task owns the permit, the permit normally remains occupied for the task's lifetime. If work is handed to an external system, a local permit cannot by itself prove the external operation has stopped. Recovery and reconciliation remain necessary for uncertain remote effects. [Chapter 11](#chapter-11) follows this lifetime through shutdown.

Picture a permit held by a spawned database job. The HTTP caller gives up, but the job is still running. If the caller releases the permit at that moment, another job can enter and the limit no longer describes the amount of work in progress. Put the permit with the work whose lifetime it is meant to bound.

#### Retries can feed the queue

Imagine 100 new requests each second, with a quarter immediately retrying once after a timeout. The service now sees up to 125 attempts per second. Further failures can trigger more retries. Treating every attempt as independent hides this amplification.

A retry policy needs a limit, a shared overall deadline, and an operation safe to repeat. Backoff and jitter spread retry attempts; they do not create capacity. When the server rejects work, clients need a documented response and should avoid retrying immediately in lockstep. For writes, retry safety requires a real idempotency design, not merely the belief that the first attempt probably failed.

#### Measuring and setting a limit

Start with the resource that runs out first. It might be connections, CPU time, a partner quota or memory. Measure arrival rate, completion rate, queue depth and age, active permits, rejection and timeout counts, and resource use. Track latencies as distributions. A rising queue can be an early signal, but averages alone can conceal a small group of requests waiting much longer.

Then run representative controlled loads. A useful load test preserves the important shape of production traffic: endpoint mix, payload sizes, dependency latency, timeouts, retry behavior and state contention. Increase offered load gradually, observe where throughput stops increasing, and inspect what happens to tail latency and failures. A limit chosen below the observed unstable region can provide headroom, but the number is workload-specific. Repeat after meaningful changes to hardware, queries, deployment count or traffic.

A process-local limit must be interpreted at deployment scale. Ten permits per instance across eight instances permit up to 80 concurrent operations from those instances, before counting any other clients. Scaling out the frontend without increasing shared database capacity can make the database problem worse. Conversely, a single global limit may itself become a dependency and requires its own failure policy.

The design is successful when it protects the constrained resource, preserves useful work under bursts and makes overload visible. It cannot promise capacity that does not exist. The [Tokio channels tutorial](https://tokio.rs/tokio/tutorial/channels) provides one building block for message-based coordination; its queue capacity and the application's admission policy still need to be chosen deliberately.

#### How the pieces fit

Permits limit active work, while a queue holds work that has not entered. A deadline and a rejection policy determine whether that waiting work is still useful.

#### Reflection

A busy service cannot make every caller wait indefinitely. Clear limits make the situation easier to reason about, even when some requests must be turned away.

---

**[← Previous](#chapter-09) · [Index](#reading-index) · [Next →](#chapter-11)**

**[Back to volume contents](#volume-contents)**

---

## Chapter 11

**[Rust backend architecture · Reader-centered edition](#reading-index) / 11 · Cancellation, task ownership and shutdown / Entry 12 of 26**

**[← Previous](#chapter-10) · [Index](#reading-index) · [Next →](#chapter-12)**

---

### 11 · Cancellation, task ownership and shutdown

When a request disappears, we need to trace three separate lifetimes. The caller may have stopped waiting, local work may still be running and a remote change may already have committed. The same distinction helps us plan a server shutdown.

These distinctions build on [chapter 03](#chapter-03). Here we follow ownership through several concrete control flows, then assemble a shutdown procedure for the reservation service. The examples describe Tokio where named; other runtimes and libraries may offer different guarantees.

#### Cancellation is a change in who drives a future

An ordinary Rust future can be canceled by dropping it and stopping its polling. Look at which values it owns across suspension points to see what is released. The compiler-generated future stores values needed across suspension points; dropping it drops the values it owns. A guard can release a lock or permit when dropped. A network connection object can close or return resources according to its implementation. Rust does not provide a general guarantee that dropping an arbitrary future undoes its external effects.

Imagine a future that has already written a complete request to a remote server and is waiting for its response. Dropping the future may stop the local wait and run local destructors. The remote server may already be executing the request, have committed it, or never have received it. Those possibilities remain distinct until the protocol provides evidence about the outcome. A client-side timeout is an observation about the client's wait, not a remote rollback command.

Dropping an enclosing future also drops futures it owns directly. It does **not** automatically stop every task ever started by that future. A spawned task has its own runtime-managed lifecycle. In Tokio, dropping its `JoinHandle` detaches it: the task may continue even though the former caller can no longer await that handle. Calling `abort` requests cancellation of an asynchronous task, but cancellation is not a synchronous proof that the task has already stopped; await the handle when you need to observe termination. A running `spawn_blocking` closure generally cannot be aborted. Consult the specific API documentation for exceptions and shutdown behavior.

#### Trace a timeout through a write

Follow seat A7 after a client sends key `K` and the service submits a database transaction. The deadline can expire at several different points. There are several materially different timelines:

| Point reached when the caller stops waiting | Possible durable outcome | Next step |
| --- | --- | --- |
| The operation has not sent its write | No write from that operation has reached the database | A retry may proceed, subject to the contract. |
| The database received work, but commit status is unknown to the caller | It may later commit or roll back | Resolve using the same idempotency key and the durable result; do not assume failure. |
| Reservation and idempotency result committed together | The reservation exists even if the response was lost | A matching retry returns the stored result. |
| The transaction rolled back | Neither change took effect, under the stated atomic transaction design | A retry may attempt the operation again. |

The middle row is the dangerous one. A retry-safe implementation needs a scoped key, a uniqueness constraint for that scope, a way to reject the same key with a different logical request, and a stored outcome that is committed atomically with the local effect. Retention also matters: after the key expires, an old retry may no longer be recognized. When a second external provider is involved, the local transaction cannot atomically cover the provider; use the provider's own documented idempotency or a reconciliation process and describe the remaining uncertainty.

#### `select!` and partially completed operations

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

#### Design a graceful shutdown in phases

Imagine replacing one server instance while the others keep serving traffic. Graceful shutdown needs an ordered sequence of steps. A practical sequence can be:

1. **Stop admission.** Mark the instance unready according to the deployment environment, and stop accepting new work after allowing for the actual load balancer's propagation behavior. Readiness is a routing signal, not proof that traffic has already stopped.
2. **Notify owned tasks.** Send a cancellation signal to request-independent loops and task groups that are designed to cooperate. Closing a channel may also indicate that no more work will arrive.
3. **Drain within a deadline.** Await tracked in-flight requests and background work for a bounded interval. Decide which operations should finish, which may stop at safe boundaries, and how remaining time is shared.
4. **Escalate and report.** Request cancellation of remaining abortable async tasks, await their termination where practical, and report work that could not be confirmed stopped. A blocking closure already running or a remote operation may continue beyond the local request's lifetime.
5. **Release process resources.** Close listeners and pools according to the libraries' documented behavior, flush necessary telemetry within a bounded time, and exit. Durable recovery after a crash must not depend solely on this orderly path.

The deployment system can terminate a process abruptly or before a long drain finishes. Durable queues, transactions and idempotency records therefore carry correctness across process loss; graceful shutdown improves the common case but cannot replace crash recovery. If multiple replicas exist, another replica can handle new work only if shared capacity and routing actually permit it.

The [Tokio cancellation lab](../T76-rust-backend/examples/tokio-cancellation/README.md) includes tests that close admission and wait for a controlled in-flight job and buffered jobs. A separate loopback TCP case also tests a drain deadline followed by abort. It does not establish cancellation of remote side effects.

#### A task ownership table

For each task, write down who owns it, how it stops and what event tells the owner it has ended.

| Work | Owner and normal completion | Shutdown decision |
| --- | --- | --- |
| HTTP request | Server/request scope; response or error ends it | Stop new admission, then drain within the request and server deadlines. |
| Reservation transaction | Request or explicitly tracked worker owns it | Wait or cancel locally according to driver guarantees; recover unknown commit outcomes by key. |
| Cache refresh loop | Application task group owns its handle | Notify it to stop, let an in-progress refresh reach a defined boundary, then join. |
| CPU-heavy blocking job | A bounded blocking worker owns the closure | Stop admitting new jobs; a running closure needs cooperative stop checks if it must end early. |
| Durable external job | Queue/worker protocol, not only an in-memory handle | Acknowledge only according to the queue contract; use leases or recovery and tolerate redelivery where applicable. |

The table does not require a particular task-tracking library. It makes an architectural obligation visible: if no component owns a handle or records the durable job state, no component can reliably report whether that work finished. Conversely, some deliberately detached work is acceptable when loss or delayed completion is explicitly allowed and resource use is bounded.

#### Cancellation-safe state transitions

For a reservation, name the durable states first. A design might use `absent` and `completed`, or also persist `in_progress` with a recovery rule. The transition rules depend on the transaction boundary. If the key record and reservation are written in one transaction, an aborted transaction rolls them back together. If an in-progress record is committed before contacting an external provider, a crash can leave it behind; the design then needs an owner, lease or recovery rule and a way to reconcile the provider's actual outcome.

Do not label an in-memory sequence as atomic just because it is inside one async function. An await can suspend, a process can crash, and the remote side can receive a request independently. The durable atomicity boundary is supplied by the storage or protocol, not by the function's indentation. Likewise, compensating actions can be useful but are additional operations that can themselves fail; they are not equivalent to a distributed rollback.

#### Observe shutdown without inventing certainty

During shutdown, record when admission stopped, how many tasks drained and what remained at the deadline. Separate “task returned an error,” “cancellation was requested,” and “termination was observed.” These events answer different questions. Log a stable operation identifier or trace identifier rather than a secret, and avoid placing authentication material or raw personal request bodies into logs.

An integration test can exercise a controlled boundary: hold a transaction before commit, signal shutdown, then allow it to continue or roll back and examine the durable records. A separate test can simulate a lost response after commit and retry the same key. Neither proves behavior for every driver, database failover or deployment platform; those dependencies should be named and tested in the environment where their guarantees matter.

The [Tokio graceful shutdown guide](https://tokio.rs/tokio/topics/shutdown) covers notification and task tracking. The [`JoinHandle` reference](https://docs.rs/tokio/latest/tokio/task/struct.JoinHandle.html) describes detachment and abort behavior, and the [`CancellationToken` reference](https://docs.rs/tokio-util/latest/tokio_util/sync/struct.CancellationToken.html) describes one cooperative notification mechanism. These are building blocks; the application's effect boundaries and recovery policy remain its own responsibility.

#### How the pieces fit

Stopping the caller's wait, requesting cancellation and observing task termination are separate events. A remote commit may survive all three, so shutdown needs a recovery story as well as a timer.

#### Reflection

Shutdown can feel abrupt because several kinds of work end at different times. Naming the lifetimes gives us a calmer way to decide what must be observed before stopping.

---

**[← Previous](#chapter-10) · [Index](#reading-index) · [Next →](#chapter-12)**

**[Back to volume contents](#volume-contents)**

---

## Chapter 12

**[Rust backend architecture · Reader-centered edition](#reading-index) / 12 · Reproducible builds and trustworthy tests / Entry 13 of 26**

**[← Previous](#chapter-11) · [Index](#reading-index) · [Next →](#chapter-13)**

---

### 12 · Reproducible builds and trustworthy tests

A green test run tells you what happened with a particular set of tools, inputs and conditions. To make that evidence useful to a teammate, we'll follow the build and the test environment all the way to the observed result.

This chapter develops the delivery material introduced in [chapter 07](#chapter-07). We will follow a change to the reservation service from dependency selection through a concurrent integration test and a CI report. The goal is not to prescribe a single platform. It is to expose the boundaries at which apparently identical runs can diverge.

#### What a lockfile does—and does not do

Start with two Cargo files. The manifest states requirements, while the lockfile records the dependency resolution Cargo selected. A lockfile records Cargo's selected dependency resolution for a workspace, including concrete versions and relevant source information. Committing `Cargo.lock` for an application lets later builds use that resolution rather than freely selecting a different compatible set on every run. For a library, the policy may differ because downstream users resolve the library within their own dependency graph; the lockfile used for a library's own CI does not force downstream applications to use it.

In CI, `cargo build --locked` asks Cargo to fail if it would need to update the lockfile. Similarly, `cargo test --locked` checks tests against the existing resolution. This makes an uncommitted dependency change visible. It does not prevent Cargo from accessing the network when required packages are absent from its cache. `--offline` restricts network access but depends on the available local cache; `--frozen` combines the locked and offline constraints. See the [Cargo command documentation](https://doc.rust-lang.org/cargo/commands/cargo-build.html) for the exact flags.

The lockfile is only one part of the build input. Rust toolchain version, target triple, enabled features, build profile, environment variables, native libraries, linker, system headers and build-script inputs can all matter. A dependency may run a build script that reads an external tool or file. A pinned dependency graph therefore improves repeatability but does not alone prove bit-for-bit reproducibility. Even if two binaries are byte-identical, that fact says nothing by itself about whether the program implements the intended requirements.

A practical record for the reservation service might include the source commit, lockfile revision, `rustc` and Cargo versions, target, features, test command and database version. If a build uses a container image, identify it by an immutable digest when the deployment process supports that. Record relevant configuration without printing credentials. When a result changes, this record gives investigators a starting point for distinguishing changed source from changed environment.

#### Workspaces, boundaries and feature selection

A workspace can put the API, domain logic and database adapter in separate packages while sharing a lockfile and, by default, a target directory. Cargo workspaces share a lockfile and, by default, a target directory. The workspace root is also where Cargo recognizes workspace-level profile settings. This organization helps coordinate builds, but a workspace is not itself an architectural boundary: the dependency directions between packages still determine whether transport types leak into the domain or whether a storage adapter can be replaced.

Commands should state what they cover. `cargo test -p domain` exercises one package; `cargo test --workspace` selects the workspace members, subject to Cargo's target and feature behavior. A team may also need targeted commands for integration tests that require external services or nondefault features. Feature combinations matter: a successful build with a feature disabled does not demonstrate that code behind the feature compiles. Testing every combination may be impractical, so record the supported combinations and choose checks according to their risk.

Build profiles are another input. Development and release profiles can differ in optimization, debug information and other settings. Timing a debug build and calling it a release performance result is misleading. Conversely, running only optimized binaries can make some debugging harder. The [Cargo workspace reference](https://doc.rust-lang.org/cargo/reference/workspaces.html) and [profile reference](https://doc.rust-lang.org/cargo/reference/profiles.html) describe Cargo's rules; the service's own documentation should describe its chosen matrix.

#### Different tests answer different questions

Take the rule that an event and seat can have at most one reservation. Different test boundaries can establish different parts of that rule. Consider the rule “at most one reservation exists for a given event and seat.” Several layers can contribute evidence:

| Check | What it can reveal | What it does not establish alone |
| --- | --- | --- |
| Unit test of domain validation | Whether a function rejects malformed identifiers or impossible local values | Whether concurrent database transactions preserve uniqueness |
| Adapter test using a real database | Whether the adapter and schema interact as expected in that database environment | Behavior under every deployment topology or database version |
| API integration test | Whether request parsing, authentication policy, application logic and persistence cooperate in a configured stack | Every failure mode of production networking or external providers |
| Controlled concurrency test | Whether a specified interleaving and invariant hold in the tested setup | Proof for all possible schedules |
| Load test | How the system behaved under the measured workload and environment | Future capacity under a different workload, or complete functional correctness |

A mock can be valuable when it makes a domain rule fast and deterministic. It is weaker evidence for SQL syntax, transaction isolation, unique constraints and real driver behavior. Conversely, putting every check through a database makes feedback slower and can make simple logic failures difficult to localize. The useful question is what boundary the test exercises and what behavior it substitutes.

#### Work through the two-request race

Give two authenticated clients distinct keys for the same event and seat. The unique database constraint makes their writes contend. They use distinct idempotency keys because these are distinct logical requests. A meaningful integration test creates an isolated database state with the event and seat available, then launches both requests with separate connections or clients. A synchronization barrier can align them near a chosen point, but it does not guarantee every possible internal database interleaving.

After both requests complete, inspect both externally visible outcomes and durable state. Under a contract that returns success to the winner and a documented conflict to the loser, one successful result and one conflict are expected; the database must contain exactly one reservation for that seat. If an unexpected timeout or internal error occurs, the test should report it rather than silently counting it as the expected conflict. A separate retry test uses the *same* idempotency key and matching input, checks that the recorded result is returned, and verifies that only one effect exists. A third case reuses that key with different input and verifies the specified rejection.

These tests need careful setup. Shared fixed IDs can collide when tests run in parallel. Give each test an isolated database, schema or namespace as appropriate, and ensure the connection and migration strategy supports that isolation. Use bounded waits so a broken test eventually fails with useful diagnostics instead of hanging indefinitely. Cleanup should not erase evidence before a failure report captures it. A transaction wrapped around the test may be convenient, but a second connection cannot necessarily observe uncommitted setup inside that transaction; choose the isolation method with the test's visibility requirements in mind.

#### Failure injection at a known boundary

A lost-response scenario requires more than “run the request twice.” To test the important case, arrange for the operation to commit and then prevent the original response from reaching the client, using a controlled hook, proxy, or other mechanism appropriate to the test environment. Retry with the same key, observe the returned outcome and inspect the persisted records. The test must know that the first commit occurred; otherwise a passing retry could merely be the first successful attempt.

A different test interrupts the operation *before* commit and checks that a retry can produce the intended result. A third can simulate the application losing access to the database after sending a commit request; the outcome may be uncertain, so the test should exercise recovery rather than assume rollback. Failure hooks themselves change execution, so document where they act and avoid generalizing a simulated boundary to every network or database failure.

Timing-based tests are fragile when they rely only on sleeps. A slow CI machine may miss an assumed window, and a fast machine may complete before the failure is injected. Prefer an observable event, barrier or controllable fake at the boundary being tested, with a timeout to detect a stuck run. When testing actual driver or database semantics, preserve the real component at that boundary instead of replacing it with a mock that already encodes the desired answer.

#### CI results as evidence

A clear CI job records its source revision and runs a defined sequence: prepare the specified toolchain and dependencies, check the lockfile policy, build supported targets, start isolated dependencies, apply migrations, run tests, then collect failure diagnostics and release resources. A database-backed test's result depends on the database version and configuration used by the job; record those alongside the result. Tests that require secrets or external accounts should make those dependencies explicit without exposing the values.

Separate a test failure from an infrastructure failure. If a container fails to start, the test may not have run at all. If the test runs and observes two committed reservations, that is evidence of an invariant violation in the tested configuration. If a timeout occurs, inspect whether it happened while waiting for infrastructure, at a test barrier, or in the service. A green build also needs interpretation: skipped integration tests and unsupported configurations remain unverified.

For performance changes, compare a baseline and candidate using the same documented workload and environment where possible. Report sample size, warm-up, concurrency, duration, throughput, error rate and latency distribution. A faster result achieved by rejecting more requests is not directly comparable unless the error tradeoff is part of the decision. Repeat measurements enough to understand variability; a single run may reflect noise, caching or competing load.

#### A useful reproducibility handoff

A teammate should be able to answer: which revision, which toolchain and dependency versions, which commands, which external services and configuration, what data was prepared, and what result was observed? They should also see what was *not* tested. Those details turn “it works on my machine” into a claim someone else can investigate.

No checklist removes the need for judgment. A real database integration test can validate the configured database behavior while leaving failover untested; a recorded toolchain can enable a repeatable run without proving reproducible binary bytes. The [Cargo lockfile guide](https://doc.rust-lang.org/cargo/guide/cargo-toml-vs-cargo-lock.html) explains the manifest/lockfile distinction, and the [Cargo test documentation](https://doc.rust-lang.org/cargo/commands/cargo-test.html) describes what its command selects.

#### How the pieces fit

A lockfile fixes one part of the build's inputs. Reproducing a result also requires the toolchain, configuration, dependencies, fixtures and the exact test boundary.

---

**[← Previous](#chapter-11) · [Index](#reading-index) · [Next →](#chapter-13)**

**[Back to volume contents](#volume-contents)**

---

## Chapter 13

**[Rust backend architecture · Reader-centered edition](#reading-index) / 13 · Ownership, lifetimes and domain models / Entry 14 of 26**

**[← Previous](#chapter-12) · [Index](#reading-index) · [Next →](#chapter-14)**

---

### 13 · Ownership, lifetimes and domain models

Follow a seat identifier from the request buffer into a durable reservation. Along the way, Rust checks how long references remain valid, while we decide where validation and business rules belong. Those decisions shape the service's ownership boundaries.

This chapter moves from a single value to a service boundary. It complements [chapter 04](#chapter-04): first we trace ownership through a request, then we consider how to encode an invariant and what an abstraction must promise its callers.

#### Moving a value is a transfer of responsibility

Imagine the parser producing a `String` for a seat identifier. Moving it transfers ownership of its UTF-8 buffer to the new binding. A `String` owns its growable UTF-8 buffer. Assigning that value to another binding normally moves ownership: after the move, the original binding can no longer be used unless the value is returned or cloned. The buffer does not need to be copied merely because ownership moved; the `String` value that owns it is transferred. A `clone()` of a `String`, by contrast, creates a separate owned string with a copy of its contents.

A shared reference `&str` borrows a string slice. It provides a view into text owned elsewhere and cannot outlive the referenced data. It is often a useful parameter for code that needs to inspect text but does not need to keep it. `&mut T` grants exclusive mutable access for the duration of a borrow; `&T` allows shared access under Rust's aliasing rules. Non-lexical lifetimes often allow a borrow to end at its last use rather than at the closing brace, but the underlying rule remains that access must be valid while the reference is used.

```rust
fn valid_seat_label(label: &str) -> bool {
    !label.is_empty() && label.len() <= 12 && label.is_ascii()
}

fn main() {
    let label = String::from("A7");
    assert!(valid_seat_label(&label));
    println!("{label}"); // the function borrowed rather than consumed it
}
```

The length test is in **bytes**, as `str::len` specifies; requiring ASCII makes each accepted character one byte. This simple example is not a complete venue's seat-label policy. Its purpose is to show that validation can borrow data without acquiring its ownership. A real system must decide whether to normalize case, which characters are legal and whether equivalent representations should compare equal before it stores an identifier.

#### How long must the input live?

A borrowed field can be useful while the request buffer remains alive. A background task that may outlive the handler needs data with a sufficiently long lifetime. But a background operation that may continue after the handler returns cannot safely borrow a buffer that the handler will drop. The service can instead move an owned request into that operation, or put genuinely shared long-lived data behind an appropriate owner such as `Arc`. The choice should follow the required lifetime; cloning everything can conceal an unclear ownership model and add unnecessary allocations, while borrowing everywhere can make an API impossible to use beyond its caller's scope.

A lifetime annotation describes a relationship; it does not extend the lifetime of a value. For example, a function returning a slice from its input can say that its output is valid no longer than that input. Returning a reference to a local `String` is invalid because the local owner is dropped at return. In an asynchronous function the returned future can hold borrowed inputs across suspension. That is fine while the owner stays alive, but it may not meet the bounds of a separately spawned Tokio task. Chapter 09 explains why moving a reference into `async move` does not make the referred-to value owned.

Do not confuse `Arc` with a deep copy or with mutable access. Cloning an `Arc<T>` adds a shared owner of the same allocation. The contained type must have the necessary thread-safety properties for its intended use. Mutating shared state requires an appropriate synchronization or interior-mutability strategy; the best strategy can instead be to avoid shared mutable state altogether.

#### Construct valid domain values

A raw string can be empty, too long or otherwise invalid for a seat label. A domain type can enforce the rule when it is constructed. A domain type can put validation at construction:

```rust
#[derive(Debug, Clone, PartialEq, Eq)]
struct SeatLabel(String);

#[derive(Debug, PartialEq, Eq)]
enum SeatLabelError { Empty, Invalid }

impl SeatLabel {
    fn parse(raw: &str) -> Result<Self, SeatLabelError> {
        if raw.is_empty() { return Err(SeatLabelError::Empty); }
        if raw.len() > 12 || !raw.bytes().all(|b| b.is_ascii_alphanumeric()) {
            return Err(SeatLabelError::Invalid);
        }
        Ok(Self(raw.to_owned()))
    }
    fn as_str(&self) -> &str { &self.0 }
}
```

The tuple field is private within its module in an actual module design; public code should receive a validated constructor and read-only accessor, not a public field it can fill arbitrarily. The constructor allocates an owned `String` after checking the borrowed input. That cost buys an independent value that can be stored or moved. If the input is already owned, a separate constructor accepting `String` may avoid the copy, but it needs the same invariant checks.

Types protect only the invariant they encode. A syntactically valid seat label does not prove that the seat exists, that the user is authorized to reserve it or that it is still available. Existence and availability depend on external state and can change between a check and a write. Database constraints and transaction design remain necessary. Avoid naming a type `AvailableSeat` if its availability was checked before an unprotected race and can become stale immediately.

#### Layering without smuggling assumptions

One dependency arrangement places the domain at the center. Transport converts input into a command, and the storage adapter translates persistence details. The HTTP layer converts request data into a domain command, the application operation coordinates its dependencies, and the adapter translates database details into the operation's interface. A port may be a Rust trait or a concrete API; a trait is useful when it represents a meaningful variation, not simply because a design diagram has boxes.

Suppose a storage interface promises `reserve(event, seat)` returns either a reservation or `AlreadyReserved`. Its implementation must define which uniqueness violation maps to that domain error. A violation of a different constraint, or a connection failure, cannot safely be rewritten as “seat already reserved.” The interface also needs to document transaction, timeout and retry assumptions. An abstraction that hides these facts can make a call site look simpler while making correctness harder to reason about.

Separate input shape from trust. JSON deserialization can tell you that a field is a string, not that the caller can act for an account. Authentication establishes a principal through a chosen mechanism; authorization decides whether that principal can perform this operation on this resource. These checks need a clear owner and must be enforced on every relevant path, including non-HTTP callers.

The [reservation lab](../T76-rust-backend/examples/reservation-lab/README.md) provides a complete program with this ownership pattern and a local concurrency check. Its in-memory book is intentionally not durable.

#### Follow the public API through the lab

In the reservation lab, follow `SeatLabel::parse` into `ReservationBook::reserve`. The private field keeps construction of valid labels inside the type. The label's inner string is private. A caller uses `SeatLabel::parse` to obtain a valid value, then passes ownership of that value to `reserve`. The book retains a clone in its map and returns an owned reservation. This keeps the returned result independent of the mutex guard, at the cost of copying the label's string.

The `worker` module owns a different boundary. Its command channel transfers a command to a worker thread, and a reply channel carries the result back. Moving the command into the channel allows the sender's local input to go out of scope. The response can outlive the lock guard used by the book. The module still depends on the library's public types, so changes to those types can affect the worker.

A caller that needs to inspect a label without retaining it can borrow `&str`. A caller that needs to queue an operation after the current stack frame ends needs an owner or another lifetime arrangement that keeps the data valid. Choosing a borrowed return value from inside a locked map would tie access to the guard's lifetime. Returning an owned snapshot avoids keeping the lock held by the caller, while the snapshot can become stale after the lock is released.

#### Reviewing unsafe assumptions and costs

Safe Rust protects important memory invariants. The service must still enforce authorization, freshness and database constraints; `unsafe` adds obligations of its own. `unsafe` code adds a narrower obligation: each unsafe block and API must uphold the invariants required by the operations and any unsafe trait implementations. A comment saying “safe because it works” is not enough; it should explain ownership, aliasing, lifetimes, initialization and thread access as relevant. Avoid creating a broad unsafe abstraction when a safe library already supplies the operation. Use the [Rustonomicon](https://doc.rust-lang.org/nomicon/) as background, not as a substitute for reviewing the particular invariants.

An allocation tradeoff is also a measurement question. Borrowing a request body can save a copy but retain a large buffer while one tiny field remains in use. Copying the field can let the buffer be freed earlier. An `Arc` avoids copying the allocation but adds shared ownership and can keep data alive longer than expected. Measure allocations and peak retained memory on representative inputs before treating “zero copy” as automatically cheaper.

The [Rust Book's ownership chapters](https://doc.rust-lang.org/book/ch04-00-understanding-ownership.html) and [lifetime chapter](https://doc.rust-lang.org/book/ch10-03-lifetime-syntax.html) give the language rules behind these examples. The verification record distinguishes compiled lab code from uncompiled chapter snippets; the example's simple validation is educational, not a security policy.

#### How the pieces fit

Ownership answers who keeps a value alive. Domain validation answers which values are allowed. A private constructor can make both decisions visible at the API boundary.

---

**[← Previous](#chapter-12) · [Index](#reading-index) · [Next →](#chapter-14)**

**[Back to volume contents](#volume-contents)**

---

## Chapter 14

**[Rust backend architecture · Reader-centered edition](#reading-index) / 14 · Typed errors across service boundaries / Entry 15 of 26**

**[← Previous](#chapter-13) · [Index](#reading-index) · [Next →](#chapter-15)**

---

### 14 · Typed errors across service boundaries

When a reservation fails, the caller needs enough information to decide what to do next. A conflicting seat, invalid input and an unavailable store call for different actions. We'll trace those distinctions through Rust types and the HTTP boundary.

#### Expected outcomes and exceptional failures

Use `Result<T, E>` when a caller needs to distinguish success from a described failure. `Option<T>` expresses that a value may be absent. Looking up a reservation that may not exist might return `Result<Option<Reservation>, StoreError>`: the database operation can fail, and a successful lookup can find no row. A booking operation might instead treat a missing event as a domain-level failure because that operation cannot proceed.

Not every negative outcome is an infrastructure fault. “Seat already reserved” can be an expected contention result. A malformed seat label is a validation failure. An unavailable database prevents determining the answer. Collapsing all three into one error forces clients and operators to guess; treating every one as a panic can unnecessarily terminate a task or process.

A panic indicates an unrecoverable failure in the current execution context; depending on the build and runtime it may unwind or abort. Libraries should generally use typed errors for expected failures. Invariant violations may justify a panic in some contexts, but avoid using `unwrap` on untrusted input or ordinary network failures. Recovery after a panic is not a substitute for a correct process-level failure strategy.

#### Define a vocabulary at the right boundary

Give the reservation operation a vocabulary such as `InvalidInput`, `EventNotFound`, `SeatTaken` and `StorageUnavailable`. The adapter can translate database details into those categories. These are conceptual categories; actual Rust enums may carry identifiers or sources where appropriate. The adapter translates a database-specific uniqueness violation into `SeatTaken` **only when it identifies the relevant seat constraint**. A unique violation on an unrelated internal identifier, a serialization failure and a broken connection are different events.

The translation point is an information boundary. If every database problem becomes `StorageUnavailable` without retaining a cause, a log may not distinguish a misconfigured schema from a temporary disconnect. On the other hand, returning the driver's complete error text to an HTTP client can reveal table names, SQL and potentially sensitive input. Keep a source chain or structured internal context for authorized diagnostics; return a deliberately designed public message and stable error code.

A versioned public API should not promise that every internal failure maps to a distinct user-facing code. A finite set of documented responses is easier for clients to handle. Log detail and client detail can evolve at different rates, provided the mapping remains consistent with the contract and privacy requirements.

#### Propagation and conversion

The `?` operator propagates an error early and yields the value on success. An applicable conversion, often `From`, can translate the error type. An overly broad conversion may erase a distinction that a higher layer needs.

```rust
#[derive(Debug, PartialEq, Eq)]
enum ParseError { Empty }

fn require_label(raw: &str) -> Result<&str, ParseError> {
    if raw.is_empty() { Err(ParseError::Empty) } else { Ok(raw) }
}

fn first_label(raw: &str) -> Result<String, ParseError> {
    let label = require_label(raw)?;
    Ok(label.to_owned())
}
```

Here both functions use the same error type, and the borrow ends after creating the owned output. In a service, `map_err` can add context or translate one error to another. Be precise about where a source is retained. A custom enum variant can contain a source error; the error's display text, debug representation and structured log fields should be chosen intentionally. Do not put credentials or complete request bodies into those fields.

#### Decide whether a retry is safe

Before retrying a connection failure, ask what may already have happened. A timeout after a write was sent can leave its outcome uncertain. A transient connection error on an idempotent read may be retryable within the remaining deadline. A validation error generally needs corrected input, and a deterministic seat conflict will not be fixed by immediately repeating the same request.

Transaction errors are also specific. PostgreSQL serialization failures require retrying the *whole transaction* from its beginning, including the reads that led to the decision, if retrying is appropriate. Retrying only the final statement can reuse a decision made under an invalidated snapshot. Cap retries, respect the operation deadline and avoid repeating external side effects that are not part of the database transaction. Deadlocks and ambiguous commits have their own handling requirements; classify based on the driver's reliable error metadata and the application's protocol rather than matching arbitrary human-readable messages.

#### Map an outcome to a transport contract

One plausible HTTP mapping for the reservation API is malformed input → `400`, an unauthenticated request → `401` with the required authentication challenge where applicable, authenticated but forbidden → `403`, unavailable event → `404`, seat conflict → `409`, temporary overload → `503`, and unexpected internal failure → `500`. These are choices to document in context, not a universal table. For example, an API may deliberately avoid revealing whether a protected resource exists. A server generating a `401` response must include an appropriate `WWW-Authenticate` challenge; the selected authentication scheme determines its contents.

The error body might contain a stable application code, a human-readable message and a support correlation ID. The message should not expose driver details. Do not assert that every `500` response is safe to retry or that every `409` is permanent. Clients need documented operation-specific semantics. [RFC 9110](https://www.rfc-editor.org/rfc/rfc9110.html) defines HTTP status semantics; the application defines its own error model within them.

#### Evidence from an error path

An increase in conflict responses can mean real competition for seats or a mistaken error mapping. Compare the client response with the internal classification. The spike might reflect normal competition for a popular seat, a deployment that incorrectly maps unrelated database errors to conflict, or repeated retries using fresh keys. Useful diagnostics include the stable error category, the specific constraint identifier internally, operation and trace IDs, and aggregate counts. Check that identifiers do not become unbounded metric labels; a unique request ID belongs in a log or trace, not on every metric time series.

Test each mapping at its own layer. A unit test can check that a known domain error becomes the documented response. An adapter integration test can provoke the seat uniqueness violation and a distinct unrelated violation. A request-level test can confirm that the response does not contain raw SQL. These checks support a particular contract; they do not prove that every driver failure has been modeled.

See [The Rust Book on error handling](https://doc.rust-lang.org/book/ch09-00-error-handling.html), [`Result`](https://doc.rust-lang.org/std/result/), and [PostgreSQL serialization failure handling](https://www.postgresql.org/docs/current/mvcc-serialization-failure-handling.html). The next chapters follow the API and transaction guarantees that these error categories describe.

#### How the pieces fit

An error category helps a caller choose an action, provided the category preserves the distinction between a rejected request and an uncertain write. Keep the diagnostic cause available to the service.

---

**[← Previous](#chapter-13) · [Index](#reading-index) · [Next →](#chapter-15)**

**[Back to volume contents](#volume-contents)**

---

## Chapter 15

**[Rust backend architecture · Reader-centered edition](#reading-index) / 15 · HTTP contracts, validation and retry semantics / Entry 16 of 26**

**[← Previous](#chapter-14) · [Index](#reading-index) · [Next →](#chapter-16)**

---

### 15 · HTTP contracts, validation and retry semantics

An endpoint becomes a useful contract when callers can predict what happens in awkward cases. We'll follow a reservation request through identity, validation, competing updates and a lost response, then consider how the contract changes over time.

#### Follow a request across boundaries

Follow `POST /events/42/reservations` from the edge inward. Before the domain operation, the service needs input limits, authentication, validation and authorization. Before the domain operation runs, the server needs limits on request body size and parsing work. It authenticates the caller under its chosen scheme, validates the input, and authorizes the caller for this event and operation. The exact ordering can depend on the framework and threat model, but none of those checks alone establishes availability. The storage layer must still protect the shared invariant when concurrent requests arrive.

The response should make successful creation distinguishable from rejected input, lack of authorization, a seat conflict, overload and an unexpected failure. It should document a machine-readable error code and any retry guidance. Authentication and authorization errors require care: `401` requires an applicable `WWW-Authenticate` challenge; whether a protected resource's existence is revealed is an application policy. The service should not return database exception text simply because it needs to explain an error.

A documented maximum request size applies at the point bytes enter the service. A validation function that checks the parsed string after a 500 MB body was buffered is too late to bound that memory use. Similar boundaries apply to nesting depth, decompression, query pagination and timeouts. Limits need an explicit response and should be consistent across proxies and application servers.

#### Safe and idempotent are distinct

HTTP calls a method safe when its defined semantics are essentially read-only. Idempotence concerns the intended effect of repetition; incidental logging can still occur. Incidental effects such as access logging can still occur. An idempotent method has the same intended effect when repeated as when performed once; the server may still log every request, and repeated responses need not be identical. `GET`, `HEAD`, `OPTIONS` and `TRACE` are defined as safe; safe methods, `PUT` and `DELETE` are defined as idempotent. These are method semantics, not proof that a particular implementation follows them.

For example, repeating `DELETE /reservations/9` can have the same intended final effect—reservation 9 absent—even if the first response is `204` and the next is `404`, if the API defines that behavior. In contrast, sending a fresh `POST` that creates a reservation twice can produce two effects unless the application has an additional retry-safety design. A client must not assume that a non-idempotent request is safe to retry merely because it received no response. RFC 9110 discusses automatic retries and the distinction between method semantics and implementation.

#### Idempotency keys are a protocol, not a header alone

An idempotency key only works when the service defines its scope and meaning. Associate it with the authenticated account, operation, canonical request and result. The representation needs a documented canonicalization: JSON whitespace and object-key order should not accidentally make semantically equivalent requests different if the contract says they are equivalent. Conversely, omitting a meaningful field can make genuinely different requests appear identical. If a digest is used as a compact representation, the service still needs a specified canonical form and an appropriate established implementation; the digest is not an authorization mechanism.

Consider these events:

1. Client C sends key K to reserve seat A7. The service atomically commits the reservation and its completed idempotency result in one local transaction.
2. The response is lost. C retries the **same logical request** with K. The service finds the completed result and returns the documented equivalent outcome, without creating another reservation.
3. C sends K with seat A8. The service detects the mismatch and rejects reuse; returning A7's success as if A8 were reserved would be incorrect.
4. Another account uses the same textual key K. Whether it is independent depends on the documented scope. A global lookup that ignores the account scope can return another user's result and create a data exposure.

Concurrent duplicate submissions need their own coordination. A unique constraint on the scoped key can establish a single durable owner, but the code must handle the loser of a concurrent insert, an in-progress owner and transaction failure. Whether a second request waits, receives an in-progress response or retries later is a contract choice. Define key retention: after expiration, the service may no longer recognize a very late retry. Effects outside the same transaction require their own provider protocol and reconciliation; a local table does not guarantee exactly-once external execution.

The [PostgreSQL transaction lab](../T76-rust-backend/examples/postgres-transactions/README.md) implements a small local `reserve_once` function and tests concurrent same-key replay and rollback. It does not implement an authenticated HTTP endpoint, canonicalize input or enforce a retention policy.

#### Versions and conditional updates

If two clients edit the same reservation, a version or strong ETag can express which representation each one saw. A conditional update can reject a stale edit. For example, the client reads a representation with a strong ETag, then submits an update with `If-Match` containing the value it observed. If the selected representation no longer matches, the server normally rejects the conditional request with `412 Precondition Failed` rather than silently applying it to the newer state. RFC 9110 defines precondition evaluation and exceptions; an API must choose tags and evaluation consistently with the actual selected representation.

The database must enforce the check and update together. An `UPDATE ... WHERE id = ? AND version = ?` that increments the version can implement a compare-and-update pattern. Checking the version in one query and later updating without the predicate reintroduces a race. Zero updated rows can mean a stale version, a missing object, or an authorization condition depending on the query; the application should not guess without designing how it distinguishes them. A version-based ETag is valid only if it changes whenever the representation relevant to that validator changes; a timestamp with insufficient resolution may not be a safe substitute.

#### Pagination and changing data

A list endpoint needs a limit and stable ordering. When rows change between pages, offsets can shift; a cursor with a unique tie-breaker avoids some of those shifts. A cursor based on a stable, unique ordering key can avoid some shifts; for a nonunique sort key, include a tie-breaker such as an ID. A cursor alone does not create a snapshot. If the contract promises a consistent point-in-time traversal, the storage and retention design must provide that guarantee, and long-lived database snapshots have operational costs.

A response should say whether the cursor expires, whether new items can appear during traversal, and which filters and sort order the cursor applies to. Treat opaque cursors as untrusted input: validate size and structure. If a cursor conveys authorization-relevant state, the server must still validate the caller's current permissions.

#### Evolution without accidental breakage

An added response field can be compatible for clients that ignore unknown fields. Check actual client behavior before relying on that assumption. Removing a field, changing its meaning or turning an optional field into a required input can break existing integrations. Write down the supported compatibility policy and test actual representative consumers. Versioning a URL does not automatically make a semantic change safe; old behavior must remain available for the promised support period.

An API deployment should also account for mixed versions of servers and database schemas. A new server that writes a field the old server cannot interpret may fail during a rolling deployment or rollback. Chapter 17 develops expand-and-contract migration. The [HTTP semantics specification](https://www.rfc-editor.org/rfc/rfc9110.html) is the primary source for method, status and conditional request semantics; the rest of this chapter describes an example application contract, not guarantees provided automatically by HTTP.

#### How the pieces fit

A retry contract needs a scoped key, matching input, a retained result and a defined expiry policy. Conditional updates address a different question about whether the version a client edited is still current.

---

**[← Previous](#chapter-14) · [Index](#reading-index) · [Next →](#chapter-16)**

**[Back to volume contents](#volume-contents)**

---

## Chapter 16

**[Rust backend architecture · Reader-centered edition](#reading-index) / 16 · Transactions, isolation and concurrent invariants / Entry 17 of 26**

**[← Previous](#chapter-15) · [Index](#reading-index) · [Next →](#chapter-17)**

---

### 16 · Transactions, isolation and concurrent invariants

A transaction gives several database changes one commit boundary. To see why that alone may be insufficient, we'll let transactions overlap and follow what each one can see. The rule we want to preserve determines which isolation and coordination tools are needed.

#### One seat, two writers

Start with one rule. An event and seat may have at most one committed reservation. A unique constraint on their non-null identifiers can enforce it. A PostgreSQL table can express this with a unique constraint on `(event_id, seat_id)`, assuming both columns have appropriate `NOT NULL` constraints. This null qualification matters: PostgreSQL's default unique semantics permit multiple null values unless configured otherwise. Identifier types, foreign keys and deletion behavior are additional schema decisions.

Suppose transactions A and B both execute `SELECT` and observe that seat A7 has no reservation. If they then insert without a uniqueness constraint or other effective coordination, both can commit. Even if each transaction is atomic, the separate read-then-write sequence does not protect the invariant. With a unique constraint, the database coordinates conflicting inserts. Depending on timing, one may wait for the other transaction; after resolution, at most one conflicting row can commit. The application must still identify and handle the actual conflict.

![Two transactions observe a free seat; the unique constraint allows at most one conflicting reservation to commit.](../T76-rust-backend/assets/16-transaction-race.svg)

The illustrated outcome assumes A commits first and B attempts the same non-null key; if A rolls back, B may be able to proceed.

A process-local `Mutex` protects only participants that share that mutex. Other server instances, administrative scripts and other database clients do not acquire it. A database constraint is valuable because the database enforces it for all writes subject to that schema, not because it eliminates every other consistency problem.

The [reservation lab](../T76-rust-backend/examples/reservation-lab/README.md) demonstrates a process-local lock. Compare that limited guarantee with the database constraint described here; the lab does not implement a database transaction.

#### Read committed is a sequence of statement snapshots

Under PostgreSQL's `READ COMMITTED`, each statement gets a new snapshot. A later read in the same transaction can see a change committed between the two reads. A plain `SELECT` sees data committed before that statement began, plus the transaction's own earlier changes. If B commits a change between two reads in A, A's second read can see it.

Consider A reading an event's current remaining capacity twice while B commits a reservation between the reads. The values can differ without violating `READ COMMITTED`. An `UPDATE` interacting with a concurrently updated row has additional PostgreSQL-specific behavior, including waiting and re-evaluating conditions against the updated row in relevant cases. Consequently, a read followed by an update should be analyzed from the statements and constraints involved rather than from a generic label such as “MVCC.” Consult the database documentation for the actual isolation level and statement.

#### A multi-row invariant and write skew

Consider two staff members, Ada and Bo, with a rule that at least one must remain on duty. Each transaction can see the other on duty and remove its own member. The database initially has both on duty. Transaction A checks that Bo is on duty and sets Ada off duty. At the same time B checks that Ada is on duty and sets Bo off duty. If both decisions are based on snapshots of the original state and the transactions update different rows, a snapshot-based isolation level can allow both to commit. The final state has nobody on duty, although each transaction observed the other person on duty.

A per-row constraint cannot express this cross-row rule by itself. Options include restructuring the data so the rule is protected by a single guarded row, locking a shared coordination row before deciding, or using PostgreSQL `SERIALIZABLE` with complete transaction retry on serialization failure. Each option has costs and assumptions. A lock works only if all relevant writers participate in the same locking protocol. A count query followed by an unprotected update is not a substitute for that coordination.

PostgreSQL `REPEATABLE READ` supplies a transaction-level snapshot and prevents some anomalies, but it can still admit serialization anomalies such as write skew. `SERIALIZABLE` monitors dependencies and rejects executions that cannot be made consistent with a serial order. It can abort a transaction with a serialization failure, so the application must be prepared to retry the whole logical transaction, including reads and decisions. Other database engines' isolation names and behavior can differ.

#### Retry from a clean boundary

If a serializable transaction fails because of a serialization conflict, begin a new transaction and repeat the whole decision against its new view. Retrying just the final `UPDATE` preserves the stale decision that triggered the anomaly.

A retry loop needs a deadline, an attempt limit and a classification based on the database driver's structured error information. It should not turn a malformed request or an unrelated constraint violation into an endless retry. Backoff can reduce contention but does not guarantee success. If the transaction performed an external action before the failure, retrying the database transaction may repeat that external action. Avoid coupling an unprotected external call to a retryable transaction; use a carefully designed durable handoff and an idempotent receiver when the system needs to coordinate those effects.

A connection failure during commit has a different shape from an explicit serialization failure: the client may not know whether the commit succeeded. Blindly starting a new operation with a new key can duplicate an effect. A durable idempotency key and a way to look up the prior outcome address the uncertainty within the system's stated retention and availability limits.

#### Locks and their limits

Row locks such as `SELECT ... FOR UPDATE` can serialize changes to rows that exist and are locked by all writers using the protocol. A missing row is not automatically a locked seat merely because a query returned no rows. A design for reserving nonexistent rows may lock an existing seat or event row, rely on a unique constraint, or use another suitable mechanism. Long transactions and inconsistent lock order increase waiting and deadlock risk. When a deadlock victim is aborted, the application needs an explicit bounded retry or failure policy.

A uniqueness constraint, a lock and serializable isolation address different things. The constraint expresses a precise data invariant; a lock coordinates access through a protocol; serializable isolation constrains transaction histories and may require retries. They can be combined, but none substitutes for defining the application's meaning and external side effects.

The [PostgreSQL transaction lab](../T76-rust-backend/examples/postgres-transactions/README.md) runs a real constrained insert race and inspects the committed rows. Its test documents which interleaving it observes and its limits.

#### Observe what was actually committed

After two competing operations finish, inspect committed rows as well as responses. The durable state is where the seat invariant must hold. For the on-duty rule, arrange overlapping decisions and verify that the chosen protection either preserves the rule or aborts a transaction. A passing run is evidence for tested schedules; it is not a mathematical proof of all possible interleavings.

[PostgreSQL transaction isolation](https://www.postgresql.org/docs/current/transaction-iso.html), [constraints](https://www.postgresql.org/docs/current/ddl-constraints.html), and [serialization failure handling](https://www.postgresql.org/docs/current/mvcc-serialization-failure-handling.html) are the relevant primary references. The examples in this chapter describe PostgreSQL; do not transfer an isolation guarantee to another database without checking its documentation.

#### How the pieces fit

Atomic commits alone can still permit write skew when decisions use overlapping snapshots. Choose a constraint, lock protocol or isolation level that actually protects the invariant, and retry failed serializable transactions from the beginning.

#### Reflection

The danger of a release can hide in data that looks perfectly ordinary to the new code. Thinking through the return journey helps make a rollback less uncertain.

---

**[← Previous](#chapter-15) · [Index](#reading-index) · [Next →](#chapter-17)**

**[Back to volume contents](#volume-contents)**

---

## Chapter 17

**[Rust backend architecture · Reader-centered edition](#reading-index) / 17 · Schema evolution and mixed-version deployments / Entry 18 of 26**

**[← Previous](#chapter-16) · [Index](#reading-index) · [Next →](#chapter-18)**

---

### 17 · Schema evolution and mixed-version deployments

During a rolling release, old and new service instances may share one database. We'll follow a change from customer names to customer IDs and see why deployment, backfill and rollback all need a compatibility plan.

#### The shape of an incompatible change

Suppose the reservation table stores `customer_name` and the next version needs `customer_id`. Dropping the old field immediately can break instances still running the old code. A direct migration that drops `customer_name`, adds a non-null `customer_id` and deploys new code afterward can break old instances as soon as they try to read or write the dropped column. Deploying the new code first can fail because the new column does not yet exist. Even if both steps are fast in a test, a real deployment has a period where versions overlap.

The relevant compatibility matrix has at least three states: old code with the expanded schema, new code with the expanded schema, and, if rollback is offered, old code after new code has been running. A destructive final schema is only safe after the old version and all other dependent clients have stopped using the removed representation. Other clients include jobs, reporting tools and ad hoc integrations, not only the main web server.

#### Expand, migrate, contract

A staged change first expands the schema, then migrates data and readers, and finally removes the old representation when it is safe.

1. **Expand:** add a nullable `customer_id` and the new supporting structures in a way compatible with old code. Check how long the database operation can lock a table and the impact on traffic; the word “additive” does not imply “free.”
2. **Introduce compatible writes and reads:** deploy code that can understand both representations. Decide precisely how it handles old rows with no ID and how it writes both representations while old readers exist.
3. **Backfill:** derive IDs for existing rows in bounded batches. Record progress, error cases and a restart point; avoid an unbounded transaction that overwhelms the database or holds locks for an unacceptable period.
4. **Verify and constrain:** check that every required row has a valid ID, resolve exceptions and add or validate the desired constraints using procedures suitable for the specific database version and workload.
5. **Switch and contract:** stop reading or writing the old field only after all consumers are ready; remove it in a later change when rollback and retention requirements permit.

This sequence is a pattern, not a universally safe migration recipe. The exact SQL and lock levels depend on the database, version and schema. A foreign key validation may scan data; an index build's locking and transactional behavior depend on how it is performed. Check the primary documentation and rehearse against realistic data volumes.

#### Work through a mixed-version release

Let old code O write names while new code N can read either field. The migration depends on whether names can be mapped unambiguously to customer IDs. The compatibility checks depend on how names map to customers and on the rules for ambiguous names.

| Phase | Writers and readers | Condition before advancing |
| --- | --- | --- |
| Expanded schema | O continues using the name. N can tolerate a missing ID. | Existing requests work against the expanded schema. |
| Compatible writes | N writes both fields. O may still write only names. | A defined mechanism captures or reconciles O's writes. Ambiguous names are recorded for review. |
| Backfill | A bounded job fills IDs for eligible rows and records conflicts. | Recheck changes made during backfill and verify all required IDs. |
| Switch | N reads IDs once all active writers maintain them. | Old readers and writers have retired, or a tested compatibility path remains. |
| Contract | Remove the old field in a later release. | No supported rollback or external consumer still needs the field. |

If O changes a name after a row has been backfilled, the existing ID can become inconsistent. A backfill that only selects null IDs will miss this case. A temporary synchronization mechanism must handle updates as well as inserts, or reconciliation must compare both representations against an authoritative mapping. If names are ambiguous, hold the affected rows for resolution before enforcing the new constraint.

#### The hard part: keeping two representations consistent

Dual-write logic introduces its own invariant: whenever a reservation changes, `customer_id` and `customer_name` must describe the same intended customer according to the chosen historical semantics. If one is written and the other is not, readers of different versions can disagree. Writing both fields in the same database transaction can protect a local atomic update, but it does not solve concurrent changes to customer identity, the meaning of a renamed customer, or writes made by old code that never sets the new field.

A migration plan must account for old writers during the backfill. Options can include a temporary database-side mechanism, a compatibility service layer, repeated reconciliation or temporarily limiting old writes, depending on the environment. Each has failure modes. If old writers can create rows without an ID after a backfill passes, a one-time scan cannot establish completeness. Before making the column required, verify both that historical rows are covered and that remaining writers maintain the new invariant.

Avoid claiming that an ID is derivable from a name when names are not unique or can change. Ambiguous records need a defined exception path rather than an invented match. A backfill should be idempotent or otherwise safely resumable, use a stable cursor or explicit work queue, and state how it handles rows modified while it is running. Count successes and unresolved records; a completed process is not proof that every row was correctly migrated.

#### Rollback is a data compatibility problem

A rollback brings old code back into contact with data written by new code. A new status such as `transferred` can break an old reader that rejects unknown values. If old code rejects unknown values, returning to the old binary can break reads even though the schema is unchanged. Feature-gating the new value until all rollback candidates can tolerate it is one possible approach. A down migration that drops a new column may destroy data and cannot automatically reconstruct the earlier meaning of a changed representation.

A useful rollback plan names the last safe point, the data transformations that are reversible, the conditions that require a forward fix, and the backup or recovery procedure. Before changing live systems, test that procedure on representative copies and measure its time. A backup is useful only if restoration is possible within the actual recovery requirements; retention and restore testing are separate from schema migration.

#### Test across versions and data states

Test both application versions against the expanded schema, including interrupted backfills, concurrent changes and rows written by each version. Check an interrupted backfill and resume, rows concurrently modified during backfill, unknown enum values, failed constraint validation, and the rollback path. Large data sets and concurrent workload matter because a correct migration on ten rows can still cause unacceptable locks or replication lag on millions.

Instrumentation should show migration batch duration, affected and failed rows, lock waits and application errors. A deployment can pause when error budgets or resource limits are exceeded. Do not delete the old field simply because a backfill counter reached zero: confirm relevant readers and writers have moved and that the chosen consistency checks passed.

[PostgreSQL's `ALTER TABLE` reference](https://www.postgresql.org/docs/current/sql-altertable.html) and [index creation documentation](https://www.postgresql.org/docs/current/sql-createindex.html) describe operation-specific behavior. Consult the documentation for the deployed version; this chapter's staged example is a design model, not a ready-to-run production migration.

#### How the pieces fit

During a rollout, compatibility includes what old and new code can read and write at the same time. Removing the old field becomes safe only after the old readers and writers are gone and rollback has been considered.

---

**[← Previous](#chapter-16) · [Index](#reading-index) · [Next →](#chapter-18)**

**[Back to volume contents](#volume-contents)**

---

## Chapter 18

**[Rust backend architecture · Reader-centered edition](#reading-index) / 18 · Observability: signals, context and service objectives / Entry 19 of 26**

**[← Previous](#chapter-17) · [Index](#reading-index) · [Next →](#chapter-19)**

---

### 18 · Observability: signals, context and service objectives

When someone says reservations are slow, we need to know whose requests, over what interval and where the time went. We'll build a way to connect the caller's experience to evidence inside the service.

#### Measurements begin with a question

Start with the question behind “reservations are slow.” Which requests are affected, and how does the interval compare with the baseline? A service-level indicator (SLI) is a measurable aspect of service behavior, such as the proportion of eligible requests completed successfully within 500 ms. A service-level objective (SLO) is a target for that indicator over a specified window, such as 99% over 28 days. The exact eligibility rule matters: excluding timed-out requests or considering only successful requests can make the metric look healthy while users see failures.

An SLO is not a claim that every request is fast. If an objective is 99% over a window with 100,000 eligible requests, the illustrative error budget is 1,000 requests outside the success criterion. A traffic-based budget, a time-based availability budget and a contractual service-level agreement are different things. How to act when a budget is spent is an organizational policy; the number alone does not diagnose an incident.

#### Metrics, logs and traces

Metrics, logs and traces give us different views of the same service. A counter accumulates events, a gauge reports a current value and a histogram summarizes a distribution. A gauge represents a value such as current active permits. A histogram summarizes a distribution such as request duration in buckets or another configured aggregation. These terms do not determine their exact backend implementation, reset semantics or retention.

A structured log records an event with a timestamp and fields. A trace represents a causal path through operations using spans; context propagation can connect spans across services when instrumentation and propagation are configured. One trace can show that a particular request spent time waiting for a database connection, while a metric can show how common that wait was. A trace selected by sampling is not automatically representative of every request. Logs provide detail, but a missing log is not proof that an event did not happen if emission, transport or retention can fail.

All three forms are complementary. A high error rate tells us where to look; a trace can locate a slow boundary; a structured error log can identify the database constraint or internal failure class. A hypothesis still needs comparison against other explanations. [OpenTelemetry's observability primer](https://opentelemetry.io/docs/concepts/observability-primer/) describes signals and context propagation.

#### Instrument the reservation path

Follow one request through admission, connection acquisition, the transaction and the response. Give each interval a clear start and end. Record a completion or failure outcome even for timeouts and rejected requests. Distinguish requests that never obtained a permit from those that acquired one and then failed at the database. If only completed SQL queries are measured, the requests that timed out in the pool queue disappear from the query chart.

A trace could include a root server span and child spans for authorization, acquiring a connection and executing a transaction. A corresponding event can record a stable error class such as `seat_conflict` or `storage_unavailable`. That label describes a category; it should not contain a seat identifier, email address or free-form exception message. Put a trace ID in a log when useful for correlation, subject to retention and access controls. A trace ID may be high cardinality, which is appropriate for identifying traces but generally inappropriate as a metric label.

Labels multiply time series. If a metric has 20 endpoint labels, 5 status classes and 4 deployment regions, their combination can yield up to 400 series before adding other dimensions. Adding a unique user or request identifier can make the number grow with traffic. This increases cost and can strain the monitoring system. Use bounded labels for aggregate metrics; use access-controlled logs or traces for individual investigation. Also avoid putting credentials, session tokens or full request bodies into telemetry by default.

#### Percentiles and aggregation

Imagine 99 requests taking 50 milliseconds and one taking five seconds. The mean is about 99.5 milliseconds, while that last caller waited far longer. The mean is roughly 99.5 ms, which hides the slow request. A percentile gives a distributional view, but its exact value depends on the definition and measurement method. Histograms approximate quantiles based on bucket boundaries and aggregation; a bucket layout that is too coarse around the SLO threshold can make the estimate unhelpful.

Do not average p99 values from individual instances and call the result the fleet p99. Percentiles are not generally composable that way. Aggregate compatible histogram data or use a backend method designed for the underlying distribution. Check units, bucket compatibility, window and sample volume. An instance with very little traffic can have an unstable p99, and a single aggregate can hide a broken minority region.

#### Build an investigation from competing explanations

If p99 rises while mean database execution stays steady, several explanations remain open. Pool waiting and runtime starvation are two worth measuring. One possibility is connection-pool waiting; another is runtime starvation from synchronous CPU work; another is one slow endpoint hidden inside a broad aggregate. Compare end-to-end latency with pool-wait distributions, active connections, CPU saturation, scheduler symptoms and per-endpoint outcomes over the same period. Inspect traces from affected requests, noting whether sampling could bias the view.

If pool waits rise while the database is fully utilized, increasing the number of connections may make contention worse rather than solve it. If pool waits are low but a worker is blocked by synchronous rendering, a database change is unlikely to address the main cause. These are hypotheses to test through controlled changes or further measurements. Correlation with a deployment is a useful lead, not proof that the deployment caused the incident.

#### Alerts that support action

An alert earns its place when someone can act on it. Connect a user-impact signal to the evidence and the person responsible. A high CPU graph may be informative, but a user-facing error-budget burn combined with diagnostic dashboards often better captures impact. Alert thresholds, windows and escalation policies should be tested against actual traffic and operational constraints. Avoid paging on every expected `seat_conflict` if conflicts are normal business outcomes; also avoid hiding an abnormal surge that indicates a bug.

Instrumentation can fail or be delayed. A telemetry pipeline with missing data needs an explicit no-data policy; treating absence as success can silence the very alert that should reveal an outage. Retain enough context to investigate while restricting access and retention according to the sensitivity of the data. The SLO and labels are part of the service contract with operators: document them and revise them when the product's definitions change.

#### How the pieces fit

A trace can locate a slow request, while distributions show how widespread the delay is. Collect failures and timeouts too, so the slowest requests do not disappear from the picture.

#### Reflection

A graph can leave us with a sense that something is wrong and very little to hold onto. A measurement tied to a specific question gives the investigation a place to begin.

---

**[← Previous](#chapter-17) · [Index](#reading-index) · [Next →](#chapter-19)**

**[Back to volume contents](#volume-contents)**

---

## Chapter 19

**[Rust backend architecture · Reader-centered edition](#reading-index) / 19 · Performance investigation and capacity decisions / Entry 20 of 26**

**[← Previous](#chapter-18) · [Index](#reading-index) · [Next →](#chapter-20)**

---

### 19 · Performance investigation and capacity decisions

Before calling an async rewrite faster, decide what improved and under which workload. We'll investigate a release regression by comparing like with like, then consider capacity and rollout decisions.

#### Define the operation and its budget

Set an objective before measuring. Suppose 99% of eligible reservations should succeed within 500 milliseconds; the stages share that budget. Break a request into an illustrative budget: 20 ms for validation and authorization, 40 ms for admission, 60 ms for pool acquisition, 250 ms for the database operation and the remainder for serialization, network and margin. These numbers are design targets, not measurements. Real stages overlap in some designs, and summing independently measured percentiles does not produce a mathematically valid end-to-end percentile.

Measure end-to-end latency directly, then use stage durations to investigate. Record error and timeout rates with latency: a candidate that responds quickly by rejecting half the traffic may have an excellent latency distribution for successes but worse service behavior. Also record offered load and completed throughput. If the load generator waits for each response before issuing the next request, rising latency can reduce offered load and hide the queueing pressure that a real independent arrival stream would produce. Select a load model appropriate to the question and document its limitations.

#### Establish a reproducible baseline

Record source revision, build profile, toolchain, machine resources and limits, instance count, database version and data size, pool and admission settings, client placement and the test's request mix. Warm-up can matter for caches, connection pools and runtime initialization. Keep the warm-up policy consistent; do not discard slow samples merely because they make the candidate look worse.

Run repeated baseline measurements and quantify variability before attributing a small change to the code. A second noisy tenant on shared infrastructure can affect results. Keep raw samples or sufficiently detailed histograms and record the interval, throughput and failures. A comparison on a different data set or with a different concurrency limit is still useful for exploration, but it is not an isolated estimate of the code change's effect.

The load test itself needs scrutiny. A client can saturate its own CPU or sockets before the service reaches capacity. Network placement can add latency. A seed database that fits entirely in memory may behave differently from the intended data set. Check generator utilization and service resource use, and state what the tested environment does and does not represent.

The [recorded in-memory measurement](../T76-rust-backend/examples/reservation-lab/measurement-2026-12-26.md) applies these reporting principles to three observed CI runs. It is not an end-to-end service benchmark. The [loopback comparison](../T76-rust-backend/examples/reservation-lab/http-measurement-2026-12-26.md) extends the boundary to a local TCP client and a toy request handler, and compares two idle polling delays.

#### Diagnose a regression step by step

Suppose p99 rises from 220 to 750 milliseconds after a release at the same offered workload. First confirm the definitions and traffic mix. First confirm the measurement definitions, traffic mix and deployment window. Next, compare request-stage histograms. If pool acquisition time rises and query execution time remains similar, inspect active connections, queue depth, transaction duration and database saturation. A connection may be held during work outside the SQL query, so a stable query timer does not prove that connection occupancy is unchanged.

Now inspect traces from slow requests and compare with fast ones. If the new code holds a connection while awaiting an unrelated network call, it increases occupancy and can create pool wait. A code review can corroborate that mechanism; a controlled change that releases the connection before the unrelated call can test the hypothesis, provided doing so does not break transaction correctness. Measure the candidate under the same workload. Also test concurrency and failure semantics: shortening a transaction must not split operations that need an atomic boundary.

Alternatively, a CPU profile might show repeated serialization on an executor worker. A profile is sampled evidence about where time was spent under a particular workload, not proof that every occurrence is a defect. Distinguish CPU time from waiting, and compare profiles over representative periods. If workers are blocked on synchronous I/O, a CPU flame graph alone can underrepresent the waiting time; runtime and system-level evidence may be needed.

#### Work through a release regression

Imagine three comparable windows of 10,000 eligible requests each. These figures illustrate an incident and do not come from the lab. Count how many requests met the objective in each window. A service objective requires 99% to succeed within 500 ms.

| Window | Within objective | Request p99 | Mean query time | Peak pool use |
| --- | --- | --- | --- | --- |
| Baseline | 9,960 of 10,000 | 90 ms | 28 ms | 8 of 20 |
| Release | 9,720 of 10,000 | 580 ms | 30 ms | 20 of 20 |
| Candidate | 9,950 of 10,000 | 98 ms | 29 ms | 9 of 20 |

The release misses the objective by 180 requests. Query time changes little, while peak pool use reaches the limit. One hypothesis is that the new release holds connections longer. Another is that short bursts or another application increased demand on the same database. A third is that the client mix changed. The table alone cannot distinguish them.

A representative synthetic trace illustrates the first hypothesis. Its stages are sequential, so these particular durations can be added.

| Stage | Baseline trace | Release trace |
| --- | --- | --- |
| Admission | 5 ms | 6 ms |
| Pool acquisition | 17 ms | 285 ms |
| Query and commit | 28 ms | 30 ms |
| Notification wait | 0 ms | 160 ms |
| Response | 8 ms | 9 ms |
| Total | 58 ms | 490 ms |

The trace is one request, not a decomposition of p99. Inspect a population of connection-hold spans and compare arrival mix, database activity and scheduler metrics across the windows. Suppose code review shows the release retains the connection while waiting for a notification after commit. Moving the connection release before that wait is a plausible candidate if the notification no longer needs the connection. If notification must survive a crash, the design also needs the durable handoff described in chapter 21.

The candidate window in this hypothetical example returns inside the objective. That supports the hypothesis only if workload and measurement boundaries were comparable. Check conflict and timeout rates, reservation and notification correctness, and database utilization before rollout. If those checks fail, pause the rollout and investigate the difference. The example does not claim that shortening a connection lifetime always improves latency.

#### Contention and allocation tradeoffs

A single mutex can make a cache simple at low load and contentious under pressure. Alternative designs change both cost and coordination rules. Sharding, a read-write lock, immutable snapshots or per-key coordination may help depending on access patterns, but each changes complexity and semantics. Measure time waiting for the lock and critical-section duration; do not infer contention from the existence of a lock alone. Replacing it with atomics is appropriate only when the invariant can actually be expressed with those atomic operations and memory-ordering requirements.

Allocations matter when their frequency, size, lifetime or copying costs are material. Borrowing a large buffer to avoid a small copy can retain the buffer longer and increase peak memory. Pooling can reduce allocation rate while increasing retained memory or introducing synchronization. Optimizing one function's microbenchmark may not improve end-to-end latency if it is not on the dominant path.

#### Capacity and safe rollout

Increase offered load carefully and watch successful throughput, latency and failures together. The point where capacity saturates depends on the workload. That point is workload-specific and may change with instance count, dependency limits and data distribution. Plan headroom for bursts and failure of an instance or dependency. A connection limit must be considered across all instances: twenty connections on each of ten replicas can consume 200 database connections before other clients are counted.

A staged rollout can compare the candidate with the baseline on a limited portion of traffic while watching error rate, latency, resource consumption and business invariants. The comparison needs enough comparable traffic and a clear stop condition. Rollback may be unsafe after an incompatible data migration, so deployment and schema plans must agree. A canary reduces exposure; it cannot establish correctness for workloads it did not receive.

If an optimization changes a query or concurrency policy, check correctness and capacity together. A smaller connection pool can protect the database but increase queue wait; a cache can reduce reads while introducing staleness. The decision should state the measured benefit, cost, conditions and remaining uncertainty. The [OpenTelemetry signals documentation](https://opentelemetry.io/docs/concepts/signals/) and [PostgreSQL's performance tips](https://www.postgresql.org/docs/current/performance-tips.html) provide implementation context for the measurements and query analysis described here.

#### How the pieces fit

A defensible performance conclusion names the workload, the comparison and the measured outcome. A change that helps one bottleneck can move pressure to the next resource.

---

**[← Previous](#chapter-18) · [Index](#reading-index) · [Next →](#chapter-20)**

**[Back to volume contents](#volume-contents)**

---

## Chapter 20

**[Rust backend architecture · Reader-centered edition](#reading-index) / 20 · Service identity, authorization and operational configuration / Entry 21 of 26**

**[← Previous](#chapter-19) · [Index](#reading-index) · [Next →](#chapter-21)**

---

### 20 · Service identity, authorization and operational configuration

A valid Rust program can still disclose someone else's reservation or start with unsafe operational settings. Follow the request's identity and the service's configuration through the boundaries where each decision is made.

#### Identity and permission are separate decisions

Authentication establishes an identity under a chosen protocol. Authorization decides whether that identity may act on a particular reservation. A valid credential for account C does not by itself authorize C to read another account's reservation. The application must bind the authenticated principal to the requested event and reservation and evaluate its policy at the appropriate boundary.

For example, `GET /reservations/123` receives a valid session for account C. A handler that loads row 123 by identifier and returns it without checking ownership permits access to any reservation whose identifier can be supplied. A safer design includes the account scope in the authorized lookup or performs an equivalent policy check before exposing the result. The exact policy may allow venue staff or administrators broader access, but those roles need explicit conditions and tests. Obscure or random-looking IDs are not an authorization rule.

An idempotency lookup is also an authorization boundary. Scope keys to the relevant principal and operation, and never return a stored response for a different account merely because the textual key matches. A background job that acts for a user needs an explicit model for whose authority it carries and whether permission is re-evaluated at execution time. Long delays, revoked roles and deleted accounts can make the answer different from the moment the job was submitted.

#### Establish a trust boundary

A reverse proxy may terminate the secure connection. The application still needs to know which proxy and forwarded information it can trust. Whether the connection between proxy and application also needs protection depends on the actual network and threat model. The application must know which proxy addresses it trusts before accepting forwarded client IP or scheme headers. If it accepts such headers directly from arbitrary clients, an attacker can supply misleading values; even a trusted proxy needs a clear policy for replacing or appending headers.

Never invent authentication or cryptographic protocols. Use maintained libraries and established protocols appropriate to the deployment. Validate credentials according to the protocol and library's documented requirements, including intended audience, issuer, expiry and signature verification where relevant; the exact requirements depend on the token format and issuer. A service should not accept a token for another service merely because it is syntactically well formed. Plan key or credential rotation using the issuer's documented process, and avoid logging raw credentials.

Transport security protects traffic in transit under its configured trust assumptions. It does not make a caller authorized or sanitize logs after decryption. If the service calls another service, define the identity and permissions of that outbound call separately from the end user's identity. A broad service credential can accidentally turn the service into a confused deputy if the application does not enforce the user's authorization before acting.

#### Input, output and data handling

Treat request fields and stored user-generated text as untrusted when they influence queries or output. Bind SQL values as parameters. Identifiers and sort directions often cannot be supplied as ordinary value parameters; select them from an explicit allowlist rather than interpolating arbitrary input. Validate sizes and expected forms, and apply context-appropriate output encoding if data later appears in HTML.

A validation error should identify what the caller can fix without disclosing internal table structure or credentials. A support correlation ID can help operators find an authorized internal trace. Logs and traces should follow a data classification and retention policy: raw request bodies, access tokens and personal information should not be recorded indiscriminately. Redaction is a control to test, not a promise that every sensitive value has been recognized.

#### Configuration is an input to the service

Read configuration as input. Validate the database endpoint, pool size, deadlines and credentials before accepting traffic where possible. Configuration should be parsed and validated at startup where feasible: reject a negative timeout or a pool setting outside the supported range with a clear, non-secret diagnostic. Make defaults intentional. A missing production credential should not silently select a development database or disable authentication.

Secrets differ from ordinary configuration because their exposure and rotation have direct consequences. Use the deployment's established secret delivery mechanism, restrict access, avoid printing values in startup logs and error messages, and support rotation according to the credential provider's rules. Environment variables can be convenient but are visible to processes and tooling under some circumstances; choosing them requires understanding the environment rather than assuming they are universally secret. A secret manager also has availability and access-control assumptions that must be included in the operational design.

When configuration changes without a code change, record enough non-secret metadata to reproduce a behavior: configuration version or digest, feature flags, deployment revision and relevant limits. A digest of configuration is only a correlation aid; it is not proof that secret material is safe to publish, and low-entropy secrets must not be exposed through guessable representations.

#### Deployment readiness and shutdown

Keep liveness and readiness distinct. One asks whether the process should restart, while the other asks whether it should receive traffic. Making liveness depend on every downstream dependency can cause a fleet to restart repeatedly during an external outage; declaring readiness while the service cannot handle any work can send traffic into failure. Design checks around the real operational behavior and distinguish temporarily degraded features from total inability to serve.

During deployment, stop new admission, account for load-balancer propagation, drain tracked work for a bounded interval and handle the remainder as described in [chapter 11](#chapter-11). An instance can be killed without graceful notice, so durable writes and job processing still need crash recovery. Config changes, database migrations and binary versions must be compatible across the rollout and rollback window.

#### Evidence and limits

Use tests to examine cross-account access, insufficient permission, oversized input and redaction. Integration checks need the real authorization behavior. Integration tests should use the actual authorization integration where its semantics matter; a unit test with a permissive fake cannot establish that a production gateway passes trustworthy identity. Review dependencies and their configuration as well as application code, and avoid treating a dependency update alone as proof of a security property.

The [OWASP authorization guidance](https://cheatsheetseries.owasp.org/cheatsheets/Authorization_Cheat_Sheet.html), [OWASP SQL injection prevention guidance](https://cheatsheetseries.owasp.org/cheatsheets/SQL_Injection_Prevention_Cheat_Sheet.html), and [RFC 9110 authentication semantics](https://www.rfc-editor.org/rfc/rfc9110.html#section-11) provide further context. They do not replace a service-specific threat model, operational policy or review of the selected libraries.

#### How the pieces fit

Identity, permission and trusted configuration each have their own boundary. Readiness and shutdown decisions also affect which requests reach an instance during a release.

#### Reflection

The gap after a commit is easy to overlook because the main operation already succeeded. Keeping the intention to notify lets recovery continue from a fact we can verify.

---

**[← Previous](#chapter-19) · [Index](#reading-index) · [Next →](#chapter-21)**

**[Back to volume contents](#volume-contents)**

---

## Chapter 21

**[Rust backend architecture · Reader-centered edition](#reading-index) / 21 · Durable work, outboxes and duplicate delivery / Entry 22 of 26**

**[← Previous](#chapter-20) · [Index](#reading-index) · [Next →](#chapter-22)**

---

### 21 · Durable work, outboxes and duplicate delivery

A reservation can commit just before the process crashes while sending its notification. Sending first has a different risk. If the transaction then rolls back, the notification can describe a reservation that never existed. We'll follow the gap between the local transaction and external delivery, then see how durable work survives retries.

#### A local atomic boundary

Store the reservation and an outgoing event in one database transaction. The outgoing row, called an outbox entry, records what still needs delivery. If the transaction commits, both the business change and event are durable; if it rolls back, neither is committed. This statement assumes the two writes really share the same database transaction and the database's durability configuration satisfies the service's needs.

A separate relay reads pending outbox entries and sends them to a broker or downstream endpoint. It records a successful send according to the chosen protocol. The relay must deal with crashes and multiple workers. For example, a worker can acquire a lease or use database locking to claim work; the exact query, lock scope, lease duration and recovery policy depend on the database and throughput requirements. A claim that expires too soon can allow concurrent processing; one that never expires can leave work stuck after a crash.

The [PostgreSQL transaction lab](../T76-rust-backend/examples/postgres-transactions/README.md) demonstrates that a reservation and an outbox row can commit or roll back together in one database. It does not send or consume messages.

#### Why a send can be duplicated

Follow the relay after the receiver accepts an event. If the relay crashes before recording acknowledgment, it may send the event again. Follow this sequence:

| Step | Relay | Downstream |
| --- | --- | --- |
| 1 | Reads event E and sends it | Receives E |
| 2 | Awaits acknowledgment | Durably accepts E and acknowledges |
| 3 | Crashes before recording success locally | E is already accepted |
| 4 | After recovery, sees E still pending and sends again | Receives E a second time |

The local database cannot distinguish “downstream accepted but acknowledgment was lost” from “downstream never accepted” solely from the absence of a recorded local acknowledgment. Retrying prevents a permanent loss in one case but creates a duplicate in the other. The event ID must be stable across retries, and the receiver must have a policy for duplicates. Acknowledgment should mean whatever the actual broker or endpoint specifies; receiving bytes is not necessarily the same as durable acceptance.

#### Consumer deduplication and its own transaction

For an internal consumer that updates its own database, one pattern records `(consumer, event_id)` in a uniquely constrained inbox table in the same transaction as the consumer's local state change. The consumer attempts the insert; if the event has already been processed, it avoids applying the local effect again. If the transaction rolls back, both the inbox record and effect roll back, so a later delivery can retry. The consumer acknowledges the message only after the transaction's outcome is known according to the broker's contract.

The order is essential. If the consumer marks the event processed in one transaction and crashes before applying the effect in another, a redelivery may be suppressed and the effect lost. If it applies the effect first and records the marker later, a crash can apply the effect twice. A unique key alone does not establish correctness unless the marker and local effect share the right atomic boundary. Retention of deduplication records must cover the period during which duplicates can legitimately arrive; deleting them too early reopens the duplicate window.

An email provider or payment provider is outside the consumer's database transaction. An inbox row does not make that external call exactly once. If the provider offers an idempotency mechanism, use the same stable operation key under its documented scope and retention. Otherwise track the uncertain state and define reconciliation or an acceptable duplicate/loss tradeoff. Even an acknowledged email request does not necessarily mean the email was delivered to a recipient's inbox.

#### Work through a consumer transaction

Suppose the consumer maintains a reservation count. An inbox insert and the count change need to commit together if a repeated event is to leave the count unchanged. Assume each committed reservation produces one `reservation_created` event with a stable event ID, and the count row already exists. The consumer can use an inbox table with a primary key on `(consumer, event_id)`. For each delivery it begins a transaction and attempts the following insert.

```sql
INSERT INTO processed_events (consumer, event_id)
VALUES ($1, $2)
ON CONFLICT (consumer, event_id) DO NOTHING
RETURNING event_id;
```

If the insert returns no row, the consumer skips the count update. If it returns a row, the consumer performs the update in the **same transaction**.

```sql
UPDATE account_totals
SET reserved_count = reserved_count + 1
WHERE account_id = $3;
```

The application must check that exactly one count row was updated. If it was missing, the consumer rolls back the transaction, including the inbox insert, and follows its failure policy. On success it commits and only then acknowledges the message. These statements illustrate a PostgreSQL protocol with parameters supplied by the application. They are not a complete consumer implementation.

If the commit succeeds and the acknowledgment is lost, the broker may redeliver. The unique inbox key then prevents a second increment while the marker is retained. If the commit outcome is unknown, the consumer must follow the broker and database recovery contracts; it cannot infer rollback from a broken connection. If an event ID can be reused for different content, the protocol also needs to detect and reject that mismatch. The count represents created events only, so a cancellation or correction requires its own defined handling.

#### Ordering and versioning

Delivery can also arrive out of order. A cancellation might reach the consumer before the corresponding creation event. If order matters, define the ordering key—such as one reservation—and use a mechanism that provides the required ordering within that scope, or make handlers tolerate and reconcile out-of-order observations. A global order across every reservation is more restrictive and can limit throughput.

Event schemas evolve while producers and consumers run different versions. Document event type, version, required fields, semantics and compatibility policy. A consumer that ignores unknown optional fields may handle an additive change, but a producer cannot assume every consumer does so. Do not repurpose an existing field with a new meaning while retaining the same apparent schema. The event payload may contain personal data; include only what consumers need and apply access, retention and deletion policies to both outbox and broker copies.

#### Failure handling and operations

Control retry frequency and watch the oldest pending event. A message that always fails needs a defined quarantine or recovery path. A quarantine or dead-letter process can isolate it, but moving an event to another queue is not the same as fixing the business effect. Operators need enough context to inspect the failure, correct the cause and safely replay if the contract permits.

Measure pending outbox size, age of the oldest item, relay successes and errors, consumer lag, deduplication hits and quarantined messages. A small queue can still contain one very old stuck item; queue length alone misses that condition. Alerts should correspond to delivery objectives and name the owner. Protect sensitive payloads in logs and ensure access to replay tools is appropriately controlled.

#### Testing the boundaries

To examine the crash window, commit the outbox entry, interrupt the relay after delivery and restart it. Inspect the receiver's durable state as well as its replies. The receiver should observe the documented duplicate behavior; for the transactional inbox example, the durable business effect should occur once despite two deliveries. Another test rolls back the reservation transaction and verifies that no outbox row exists. A third tests recovery of an expired claim without assuming an active slow worker has stopped.

These tests validate the selected database, transport and receiver configuration under controlled failures. They do not prove that a third-party provider offers exactly-once behavior or that delivery occurs within a fixed time. The application contract must say what is durable, what can be duplicated and how an operator handles uncertainty.

[AWS's transactional outbox pattern](https://docs.aws.amazon.com/prescriptive-guidance/latest/cloud-design-patterns/transactional-outbox.html) describes the dual-write problem and duplicate delivery considerations. [PostgreSQL's INSERT reference](https://www.postgresql.org/docs/current/sql-insert.html) defines the conflict and returning behavior used in the example.

#### How the pieces fit

The outbox preserves the intent to send alongside the local commit. The receiver still needs a way to recognize duplicates and handle ordering where the domain requires it.

---

**[← Previous](#chapter-20) · [Index](#reading-index) · [Next →](#chapter-22)**

**[Back to volume contents](#volume-contents)**

---

## Chapter 22

**[Rust backend architecture · Reader-centered edition](#reading-index) / 22 · An integrated service design and review / Entry 23 of 26**

**[← Previous](#chapter-21) · [Index](#reading-index) · [Next →](#chapter-23)**

---

### 22 · An integrated service design and review

We now have enough pieces to review a service as a whole. We'll trace a successful reservation, a duplicate, overload and shutdown, paying attention to the limits of the evidence at each boundary. This is a worked design under stated assumptions, and a production deployment would need its own verification.

#### Requirements before components

Begin with the rules the service must preserve. A seat has at most one active committed reservation, and only an authorized account may request or inspect its own reservation. A client retrying the same operation after a lost response should recover the original result while its idempotency record is retained. When a reservation commits, the system should eventually attempt to notify the customer. The service should remain responsive under bounded load and reject or defer excess work according to a documented policy.

These requirements leave decisions open. Does a canceled reservation free the seat immediately? Can a staff member reserve on behalf of a customer? How long is a retry key retained? What delivery delay is acceptable for notification? The design must answer those questions with its product owner. The following example assumes one active reservation per event and seat, a key scoped to account and endpoint, and a durable notification event that may be delivered more than once.

#### Trace one successful operation

| Boundary | Action | Responsibility and limitation |
| --- | --- | --- |
| Edge and transport | Enforce configured connection/body limits; parse a request | A parsed request is not yet authorized or a valid reservation. |
| Identity and policy | Establish principal and authorize this account for the event | Trust only validated identity from a configured source; apply policy on every path. |
| Admission | Acquire a bounded permit within the remaining deadline | The permit limits its defined region; it does not necessarily bound buffered bodies or external work. |
| Application/domain | Validate labels, form a scoped key and canonical request representation | Syntax validation does not establish seat availability. |
| Database | Atomically record the reservation, idempotency result and outbox event | Uniqueness and transaction scope protect local invariants; external delivery remains separate. |
| Response and relay | Return the stored outcome; a relay later sends the event | The response can be lost after commit; relay delivery can duplicate. |
| Telemetry | Record bounded outcomes and timings across the operation | Sampling and telemetry failures limit what can be inferred from missing data. |

A uniqueness constraint for the seat is the final arbiter of competing inserts across service instances. Another uniqueness constraint on the scoped idempotency key coordinates duplicate submissions. The application must distinguish their violations. The database transaction records the outcome needed for a retry. A relay sends the outbox event using a stable event ID; the consumer's duplicate policy is specified separately.

#### Trace a duplicate and a competing request

Now let client A lose the reply after key `K` commits for seat A7. Its retry must pass authorization and match the stored request before receiving the recorded result. A retry with K and a different seat is rejected according to the API contract. This behavior assumes the key has not expired and the store is available.

Client B submits a different key for A7. B's request is a different operation, so idempotency deduplication must not merge it with A's. The seat constraint prevents two committed reservations. The application maps the specific seat conflict to its documented conflict outcome; it does not label every database failure as a seat conflict. Whether B's conflict result is stored under B's idempotency key is a product and protocol decision that should be explicit, including the consequences if the seat becomes available later.

#### Trace overload and shutdown

During a burst, all admission permits may be busy. The service needs a bounded waiting or rejection policy and must record what happened. New requests are rejected promptly or wait in a bounded queue under a deadline, depending on the chosen policy. Metrics report offered requests, admitted requests, rejections, queue age and completion outcomes. A retry response cannot create capacity, so clients must use a bounded retry policy appropriate to the operation.

A deployment begins while some transactions are active. The instance becomes unready under the deployment platform's semantics, stops new admission and waits for tracked work within a drain deadline. If a write's response disappears during shutdown, the client uses the same key to recover. If the process is killed, the database transaction either commits or rolls back according to its actual state; a client that lost the commit response may need to query the durable key result. The outbox relay resumes work after recovery, and consumers tolerate documented duplicate delivery.

#### Decide what evidence is sufficient

Choose evidence for each claim. Unit tests can inspect domain decisions, while integration tests can examine competing writes and durable recovery. Integration tests using the real selected database can run competing seat writes, duplicate keys, transaction rollback and outbox recovery. An authorization test must verify that another account cannot retrieve a stored idempotency result. Controlled failure injection can simulate a lost response after commit and a relay crash after downstream acceptance. A load test measures admission behavior, throughput, error rate and latency for the documented workload.

Those tests have boundaries. A local database test does not establish production failover behavior. A mock notification provider cannot establish that an actual provider honors its idempotency contract. One load test cannot establish capacity for every traffic mix. Review the schema, transaction and task ownership in addition to observed tests, and record which external assumptions require their own verification.

#### Evaluate alternative designs

Compare the alternatives at the boundary they actually protect. A process-local lock cannot enforce uniqueness across replicas, and a direct notification can be lost after commit. An outbox improves durability at the cost of a relay, lag, monitoring and duplicate-handling requirements. A very high admission limit can improve utilization at low contention but worsen queueing and database overload. These alternatives should be judged against the specified correctness and service objectives, not against a universal preference for more layers.

The design review is complete only when its assumptions and open decisions are visible: data retention, authorization policy, migration and rollback compatibility, provider guarantees, retry budgets, operational ownership and tested failure boundaries. The [track criteria](../../docs/proficiency/T76-rust-backend-architecture.md) describe the intended working knowledge. Reading this case study supports understanding; it does not itself establish implementation skill or a proficiency grade.

#### How the pieces fit

Review each guarantee against the component that can enforce it. The database protects the seat invariant, the request protocol recovers a result and the durable handoff survives a sender crash.

---

**[← Previous](#chapter-21) · [Index](#reading-index) · [Next →](#chapter-23)**

**[Back to volume contents](#volume-contents)**

---

## Chapter 23

**[Rust backend architecture · Reader-centered edition](#reading-index) / 23 · Channels, workers and ownership of shared work / Entry 24 of 26**

**[← Previous](#chapter-22) · [Index](#reading-index) · [Next →](#chapter-24)**

---

### 23 · Channels, workers and ownership of shared work

Imagine a resource that only one task may use at a time. Other tasks can send it commands through a channel. We'll follow the worker's ownership, the waiting messages and the reply back to each caller.

#### A worker around a resource

A legacy connection may permit only one operation at a time. Give one worker ownership of the session and let other tasks send commands such as “reserve A7.” The worker receives one command, writes the request, reads the response and returns a result to the caller through a one-use response channel.

The messages need a deliberate shape. Each command should carry the operation's necessary owned data, an operation ID or idempotency key when the downstream supports it, and a way to return a typed result. Moving owned data into the message prevents the worker from borrowing a request buffer that may be dropped before the worker finishes. A channel sender can be cloned and shared; cloning a sender does not create another independent worker or connection.

A worker serializes commands through that one resource. This can be appropriate if the protocol requires serialization. It can also become a throughput bottleneck when the resource could handle multiple independent operations. A pool of workers increases parallelism only if the downstream system and business invariants permit it. Messages for the same key may need ordering, while independent keys may be processed concurrently. That policy belongs in the design, not as an accidental consequence of task scheduling.

#### Bounded channels and backpressure

A bounded channel limits the buffered messages. When the buffer fills, a producer can wait for space or the application can choose a nonwaiting send and reject or defer work. A bounded count is not a complete memory bound if each message can contain an arbitrarily large payload; bound payload sizes too.

Suppose a worker can process 50 commands per second while 80 arrive each second. A buffer of 300 commands absorbs a temporary mismatch, but if those rates persist it grows by roughly 30 per second and fills in about ten seconds from empty. This estimate assumes steady rates and ignores variability. A larger buffer delays the visible failure and increases maximum waiting time; it does not change the worker's sustainable processing rate.

A sender waiting for space needs a deadline and a cancellation policy. When the client disconnects while its command is still queued, should the worker skip the command, execute it, or consult durable state? The answer depends on whether acceptance already promised execution and whether the operation is safe to abandon. A caller losing its response channel does not necessarily cancel a command already received by the worker.

#### A response channel is not a transaction

A one-use response channel can carry a result back to the caller. If the caller times out, sending the reply may fail even after the external operation succeeded. That failure means the local recipient is gone; it does not imply the external reservation rolled back. A stable operation key and recovery protocol are needed when the result matters after the caller disappears.

Likewise, a process-local channel is not durable. If the process crashes, messages waiting only in memory are lost. A durable database outbox or queue with a documented acknowledgment and recovery protocol is appropriate when accepted work must survive process loss. Durability, duplicate delivery and ordering each require separate guarantees; chapter 21 examines those boundaries.

Imagine the worker receives command K, commits the reservation and then finds that its reply receiver has gone away. The failed send describes the reply channel. To learn the reservation's outcome, the caller needs the durable result associated with K.

#### Shutdown and fairness

Give the worker an owner who can stop admission and decide whether to drain or reject queued commands. On shutdown, the service can close the relevant sending handles and let the worker drain, or reject queued work according to its contract. A receiver may not observe channel closure while sender clones still exist. Track where those clones live. A bounded drain deadline prevents shutdown from waiting forever on a stalled downstream, but it also requires a recovery policy for work not completed in time.

FIFO queueing may be suitable for a single resource, but fairness across tenants is a separate question. A single high-volume producer can fill the queue and delay everyone else. Per-tenant limits, separate queues or weighted scheduling can improve isolation, but the implementation must avoid indefinite starvation and bound total resource use. Priority is an operational policy that should be reflected in latency and rejection metrics.

The [reservation lab worker](../T76-rust-backend/examples/reservation-lab/README.md) demonstrates a bounded synchronous channel, a reply channel and draining on close. It runs on an OS thread and deliberately uses blocking calls; it is not a Tokio worker or a production-ready deadline implementation.

#### Choosing between a lock and a worker

For a short in-memory counter, a synchronous mutex can be simpler. A worker becomes useful when one owner must coordinate asynchronous access to a resource. A mutex around a complex I/O operation can serialize callers for a long period; a worker makes that serialization explicit but still serializes it. Neither technique automatically enforces a cross-process database invariant.

Measure queue depth, oldest-message age, handler time and rejected sends. If a worker panics or exits, determine how callers learn of it and whether a supervisor restarts it. Restarting a worker without durable state can lose queued commands; restarting an external operation without a stable identity can duplicate effects. The [Tokio channels tutorial](https://tokio.rs/tokio/tutorial/channels) and [synchronization module](https://docs.rs/tokio/latest/tokio/sync/) describe the library primitives; the application supplies the protocol.

#### How the pieces fit

The worker owns the resource and the channel carries commands. Losing a reply does not reverse the worker's action, so a command that changes durable state still needs a recovery protocol.

#### Reflection

A reply can go missing while the worker has done exactly what it was asked. Separating those events helps us avoid turning silence into another action.

---

**[← Previous](#chapter-22) · [Index](#reading-index) · [Next →](#chapter-24)**

**[Back to volume contents](#volume-contents)**

---

## Chapter 24

**[Rust backend architecture · Reader-centered edition](#reading-index) / 24 · Query plans, indexes and data access patterns / Entry 25 of 26**

**[← Previous](#chapter-23) · [Index](#reading-index) · [Next →](#chapter-25)**

---

### 24 · Query plans, indexes and data access patterns

A reservation query can return correct rows and still be too expensive at the intended load. We'll follow the access pattern into an index and a query plan, then examine what the database must pay for that index.

#### Start with an access pattern

Suppose the API lists one account's active reservations, newest first, twenty at a time. The index should be considered against those filters and that ordering. The query filters by account and status, orders by creation timestamp and needs a stable tie-breaker when two rows have the same timestamp. A possible index design begins with the equality filters and then the ordering columns, but the useful order depends on the actual query, selectivity and database planner. A partial index for active rows may be appropriate if the query predicate and workload match; the planner must be able to establish that the query's condition implies the index predicate.

A composite index is not simply a bag of independent indexes. For a B-tree index, the ordering of columns influences which ranges and sort orders it can support efficiently. An index beginning with `account_id` can help restrict work for a particular account; if the query does not constrain that leading column, its effectiveness for another filter can be different. PostgreSQL can combine some indexes with bitmap operations, but that may not preserve an ordering without a sort. Test the actual plan rather than assuming a particular index will be selected.

A cursor for descending pagination can include both `created_at` and a unique ID. The next query requests items strictly after that composite position in the chosen ordering. The timestamp and ID must be compared consistently with the `ORDER BY`, including null behavior. Such a cursor can reduce offset-shift problems, but it does not create a stable snapshot across requests. If the product requires a complete point-in-time export, define a separate snapshot strategy and resource budget.

#### Work through a keyset page

For a keyset page, assume `created_at` and `reservation_id` are non-null and the ID is unique. The pair gives each row a stable place in the ordering. For a fixed account and active status, the first page uses the following order.

```sql
SELECT reservation_id, created_at
FROM reservations
WHERE account_id = $1 AND status = 'active'
ORDER BY created_at DESC, reservation_id DESC
LIMIT 20;
```

For a subsequent page, pass the final row's timestamp and ID as the cursor. In PostgreSQL, a row comparison can express the strict boundary for these two descending columns.

```sql
SELECT reservation_id, created_at
FROM reservations
WHERE account_id = $1 AND status = 'active'
  AND (created_at, reservation_id) < ($2, $3)
ORDER BY created_at DESC, reservation_id DESC
LIMIT 20;
```

If two rows share a timestamp, the ID breaks the tie. For example, after `(12:00, 91)`, a row at `(12:00, 90)` remains eligible. A timestamp-only comparison would skip it. The account filter must come from the authorized request context on every page. Changes to timestamps or membership during traversal can still cause omissions or repeats, so this is not a snapshot.

A candidate partial index for this exact filter and ordering is shown below. Inspect the actual plan with representative data before deciding whether to keep it.

```sql
CREATE INDEX reservations_active_page_idx
ON reservations (account_id, created_at DESC, reservation_id DESC)
WHERE status = 'active';
```

#### Inspect what the planner did

Read a PostgreSQL plan in two stages. `EXPLAIN` describes the planned execution, while `EXPLAIN ANALYZE` actually runs the statement. For statements that modify data, execution has real effects unless an appropriate test setup and rollback strategy are used, and not all effects are necessarily transactional. Use a safe environment and understand the statement before running it. The plan can reveal scans, joins, sorts, row estimates and timing, but its interpretation requires context.

If a plan estimates ten rows and actually processes one million, an inaccurate estimate may cause a poor join or scan choice. Outdated statistics, skew, correlated columns and parameter-specific distributions are possible contributors. An apparently slow plan can also be correct for a different data distribution. Check actual versus estimated rows, buffers or I/O information where available, query parameters, lock waits and concurrent load. Do not infer that the database ignored a useful index merely because a sequential scan appears: for a small table or a query selecting most rows, a sequential scan can be cheaper.

Measure the complete application path as well as the query. A query may execute quickly after a long wait for a connection or a lock. Returning thousands of rows can shift cost into network transfer and deserialization. A query timer that begins after pool acquisition omits queue time; both measurements are useful when named clearly.

#### Indexes impose write costs

Every additional index needs maintenance when rows change. A unique index can enforce a rule, while a read index trades write cost and space for an access path. A unique index can enforce a business invariant; an index used only for a rarely used report may have a different value. Evaluate the read benefit against actual write volume and operational budget.

Index creation on a busy table is a migration with database-specific locking and failure behavior. PostgreSQL's concurrent index build can reduce blocking of writes compared with a standard build, but it has restrictions and can leave an invalid index after certain failures. It cannot be treated as a generic zero-risk step. Consult the documentation for the deployed version and rehearse on representative data.

#### Investigate an N+1 access pattern

Imagine fetching twenty reservations and then looking up each customer separately. That creates twenty-one round trips for one page. A join or a batched lookup can reduce round trips, but the replacement must preserve authorization, handle missing records correctly and avoid unintentionally multiplying rows. A single enormous join can move too much data or create duplicate rows; a batch should have bounded size and a documented ordering strategy.

Measure query count per request, query and pool-wait duration, rows returned and end-to-end latency. If most of the latency comes from pool wait or serialization, reducing one query's execution time may have little effect. Compare before and after on the same data and concurrency, and check both error rate and business behavior. Query plans are evidence within that investigation, not the whole performance result.

#### Test semantics and plans separately

Check pagination and authorization against a fixed data set first. Compare plans and latency separately under a representative workload. Rigidly asserting an exact query plan in a functional test is often brittle because a valid planner can choose a different plan as statistics, data or versions change. If a performance-sensitive invariant needs monitoring, define a measurable threshold and environment rather than assuming one plan string is universally correct.

See PostgreSQL's [using EXPLAIN](https://www.postgresql.org/docs/current/using-explain.html), [multicolumn indexes](https://www.postgresql.org/docs/current/indexes-multicolumn.html) and [CREATE INDEX](https://www.postgresql.org/docs/current/sql-createindex.html). SQL and planner behavior vary by database and version; these examples are a way to reason about a particular workload, not portable optimizer guarantees.

#### How the pieces fit

A good index follows the access pattern and earns its write cost. Verify the rows and authorization independently of whether the planner chose the expected access path.

---

**[← Previous](#chapter-23) · [Index](#reading-index) · [Next →](#chapter-25)**

**[Back to volume contents](#volume-contents)**

---

## Chapter 25

**[Rust backend architecture · Reader-centered edition](#reading-index) / 25 · Caches, consistency and stale observations / Entry 26 of 26**

**[← Previous](#chapter-24) · [Index](#reading-index) · Next →**

---

### 25 · Caches, consistency and stale observations

An event title can sometimes be a few minutes old. A claim that a seat is free needs a different standard of freshness. We'll follow a cached copy through a read, a write and an invalidation to see where stale data can reappear.

#### Choose what the cache means

Suppose the service caches an event title for five minutes. The database holds the authoritative value, and the cache's contract may allow a renamed title to lag. The database remains the source of the authoritative value, while the cache holds a copy with a freshness policy. A time-to-live bounds the age of a cache entry only relative to the cache's own expiration and refresh behavior; upstream replication lag, stale reloads and clock or implementation details can complicate an end-to-end freshness claim.

Now consider seat availability. The service may cache a view for display, but two users can act on the same view. The reservation transaction and its unique constraint must decide which write can commit. Showing “available” is a potentially stale observation; returning “reserved” after a successful transaction is a stronger claim. The API should present the distinction and handle a conflict gracefully when the view becomes stale.

#### The invalidate-after-write race

A cache-aside reader loads from the database after a miss and then fills the cache. Even if a writer invalidates after committing, the reader may still insert an older value. On update, the service commits to the database and invalidates the cache. But consider this interleaving:

1. Reader R misses and reads old value V1 from the database.
2. Writer W commits V2 and invalidates the cache.
3. R stores the previously read V1 in the cache after that invalidation.

The cache now holds V1 even though the invalidation happened after the database commit. A TTL may limit how long this stale value remains, but the invalidation alone did not guarantee freshness. A version-aware cache write, a coordinated protocol, or bypassing the cache for operations that require stronger consistency are possible approaches. Each needs an actual implementation and failure model; merely adding a version field without atomically checking it at the cache boundary does not prevent an older write from winning.

#### Work through a version-aware cache

Let reader R load revision 7 while writer W commits revision 8. Deleting the cache entry alone leaves R free to put revision 7 back. If invalidation simply deletes the entry, R can still write revision 7 into the empty cache. Comparing only against the current cached value cannot detect the problem because the newer value has disappeared.

One possible protocol retains a revision marker when invalidating. W publishes a marker for revision 8, and R may install revision 7 only if an atomic cache operation permits it. A marker at revision 8 rejects that older fill. A later reader can load revision 8 and replace the marker under the same comparison rule.

The marker itself creates obligations. If it expires or is evicted before an older in-flight fill finishes, the old value can reappear. If W commits and crashes before publishing the marker, the cache can still be stale. A durable notification or reconciliation process can improve eventual convergence, while a read requiring the latest committed value needs a stronger protocol or a direct authoritative read. Specify the acceptable stale window, failure behavior and revision scope before choosing a mechanism. A version number by itself supplies none of these guarantees.

#### Stampedes and local coordination

When a popular entry expires, many callers may load it at once. A per-key single-flight mechanism lets one local task load while the others wait. The loader must complete the shared state on success, failure or cancellation so waiters do not remain stuck forever. Failure caching, retry delay and a maximum wait need explicit policies. Local single-flight coordinates only one process; multiple replicas can still load the same key simultaneously.

Serving a stale value while refreshing can protect a dependency from a burst, but only if the data's freshness contract permits it. A bounded stale window, clear metrics and a fallback policy matter. For authorization decisions or rapidly changing access revocations, stale data can have security consequences; determine the acceptable policy with the actual identity system and product requirements. Do not use stale-if-error as an undocumented default for every data type.

#### Invalidation across replicas

Each replica may have its own cache. Invalidation messages can be delayed, lost or reordered, and a restarting instance can miss them entirely. An invalidation message sent to all replicas may be delayed, dropped or processed out of order depending on the transport. A restart can miss messages that were sent while the instance was offline. A shared cache reduces some coordination but becomes another dependency and still requires a consistency and failure policy. When its connection fails, decide whether to bypass it, serve bounded stale data, reject work or degrade a feature; bypassing can overload the database if every instance does it at once.

Versions can help consumers reject an older update after a newer one, provided version assignment and comparison have a well-defined ordering for that key. Do not compare wall-clock timestamps from unsynchronized hosts as though they automatically establish a total order. A database-assigned monotonic revision may be useful, but its scope, transaction boundary and overflow behavior must be specified.

#### Measure the tradeoff

A high hit rate tells us how often the cache served a value. Measure backend load, latency, entry age, refresh failures and observable stale responses too. Record backend request rate, cache latency, entry age where measurable, load and refresh failures, evictions and the rate of stale responses when the system can observe them. A 99% hit rate can hide a correctness problem if the remaining 1% causes a synchronized surge or if popular entries are systematically stale. Test cold starts, simultaneous misses, invalidation races and cache outages against the documented contract.

The correct design follows the value's role. A cached display can be eventually consistent within an explicit tolerance; a transactional write must still enforce its durable invariant; a security decision needs a deliberate freshness and revocation policy. Caching improves performance only when the cost, failure modes and meaning of a stale answer are acceptable for that particular operation.

[Redis's cache-aside guide](https://redis.io/docs/latest/develop/use-cases/cache-aside/) describes the read and invalidation pattern. [Redis client-side caching documentation](https://redis.io/docs/latest/develop/clients/client-side-caching/) explains invalidation tracking and its connection behavior. The revision-marker protocol above is a design example whose atomic operations and recovery rules must be implemented separately.

#### How the pieces fit

Define how stale each cached value may be. Version-aware writes or another coordination protocol can prevent an older read from refilling a newer cache entry, while expiry and invalidation govern the remaining window.

#### Reflection

A quick answer is satisfying until we discover it describes an older world. Once we name how fresh the answer needs to be, the tradeoff becomes easier to judge.

---

**[← Previous](#chapter-24) · [Index](#reading-index) · Next →**

**[Back to volume contents](#volume-contents)**

---

## Appendix 01

### T76 · Coverage and verification review

> Reference record from the original track. Dates, measurements and verification claims below refer to that record.

This is an editorial and verification map for the Rust backend architecture reading unit, not a grade for the learner. It compares the current material with the [five competency criteria](../../docs/proficiency/T76-rust-backend-architecture.md). A chapter's presence means the topic is addressed; it does not establish completeness or evidence of the learner's performance.

| Competency | Reading and worked evidence | Gaps for a deeper treatment |
| --- | --- | --- |
| R1 · Rust design and ownership | Chapters 04, 13 and 14 explain ownership boundaries, validated types and errors. The reservation lab tests owned values and process-local shared state. | Eight self-contained snippets compile in CI. The lab and chapter explain module APIs and ownership tradeoffs. A multi-crate deployment may require additional interface and allocation checks. |
| R2 · Async and concurrency | Chapters 01–03, 09–11 and 23 cover polling, locks, limits, task lifecycle and workers. Tokio tests illustrate drop, detach, abort and draining controlled in-flight and queued work. | Extend the loopback TCP and timeout example to representative service dependencies, worker failure and remote side-effect boundaries. Do not generalize controlled in-memory signals to remote cancellation. |
| R3 · APIs and data | Chapters 05, 15–17, 21, 24 and 25 discuss HTTP contracts, isolation, schema evolution, outboxes, query access and cache consistency. PostgreSQL tests exercise a scoped local idempotency function and observed races. | Extend beyond the local function to authentication, canonicalization and expiration in an actual application boundary; demonstrate retry behavior under serialization failures and external side effects without claiming exactly-once delivery. |
| R4 · Reliability and performance | Chapters 06, 18 and 19 explain telemetry, latency distributions, capacity and an investigation; chapters 24–25 cover queries and caches. | Extend the recorded in-memory measurement into an end-to-end case comparing baseline and candidate. The CI data are observed; the chapter's other numeric scenarios remain illustrative. |
| R5 · Delivery and evaluation | Chapters 07, 12, 17, 20 and 22 describe isolated tests, CI, rollout, configuration and evidence. Separate workflows run the Rust, Tokio and PostgreSQL labs. | Tie the examples into a documented reproducible build and integration environment; evaluate migration and failure-injection limits without treating a green build as production validation. |

#### Acceptance for this literature work

The unit should teach all five competencies from prerequisites through the track's independent and advanced decision criteria, with self-contained explanations and representative worked cases. Claims of observed behavior need named environments and reproducible checks. Examples must say what they omit; links, chapter counts and tests alone do not establish a complete treatment. Assessments remain separate.

The 2026-12-26 editorial review covered the sequence, with additions to the historical prologue, ownership boundaries, transactional inbox, keyset pagination and version-aware cache fills. The [verification record](#appendix-07) separates executed labs from schematic examples. Local link, navigation and site checks passed. The transaction diagram has alternative text. Eight self-contained Rust snippets compile in CI. Schematic examples and SQL protocols have limited verification. Browser smoke checks cover mobile navigation and result display.

The remaining items in the table describe limits of the examples and possible extensions for a particular deployment. They do not imply a learner grade or require a production system to read the unit. The unit covers the five criteria through explanations and worked reasoning, including advanced failure cases. Implementation evidence remains limited to the named labs.

**[Back to volume contents](#volume-contents)**

---

## Appendix 02

### Loopback service measurement

> Reference record from the original track. Dates, measurements and verification claims below refer to that record.

#### Question and boundary

Does reducing the server's idle polling delay from 200 to 50 microseconds change client-observed latency or successful throughput for this specific local workload? The [fixture](../T76-rust-backend/examples/reservation-lab/src/bin/service_measure.rs) uses a nonblocking listener that sleeps after an empty accept. The operating system controls actual sleep duration. A shorter requested sleep may increase idle wakeups and CPU use, which this experiment does not measure.

Each client opens a new loopback TCP connection, sends a small HTTP-shaped POST and reads the response to closure. One server thread accepts and handles connections sequentially against a fresh process-local reservation book. Every measured request uses a distinct valid seat and expects status 201. The fixture has no production HTTP parser, TLS, authentication, database or remote dependencies. It is not suitable for deployment.

#### Reproduce the protocol

From the lab directory run

```sh
cargo test --locked --offline
cargo run --release --locked --offline --bin service_measure
```

Each configuration receives a 200-request warm-up followed by three fresh runs of 2,000 requests. Four client threads issue requests sequentially within each thread. The order alternates between pairs to reduce a fixed ordering effect. Each request includes connection establishment, handler execution and response reading. Label construction and server setup are outside the timed client interval. The wall interval includes releasing the clients and joining their results and the server.

The report counts non-201 responses and I/O errors as failures. Server I/O errors are counted separately. It reports successful responses per elapsed second and nearest-rank p50, p95 and p99 of all client attempts. For sorted samples, nearest rank selects position ceiling(percent × sample count / 100), counting from one. Values are printed in microseconds. The fixture has five-second per-operation socket timeouts and a 30-second server accept deadline. A failed connection can prevent the server from reaching its expected accept count and fail the run.

#### Evidence and interpretation

[GitHub Actions run 52038570311](https://github.com/sguzman/cs-education/actions/runs/52038570311) tested [commit bd323a980505ac3ef232f854241b8c47b71c2d1f](https://github.com/sguzman/cs-education/commit/bd323a980505ac3ef232f854241b8c47b71c2d1f). The runner reported Ubuntu 24.04, Linux x86_64, four available processors and Rust 1.100.1. The six measured runs each completed 2,000 of 2,000 attempts with zero client failures and zero server errors. The two 200-request warm-ups also completed without reported failures.

| Run | Idle delay (µs) | Wall time (ms) | Success/s | p50 (µs) | p95 (µs) | p99 (µs) |
| --- | --- | --- | --- | --- | --- | --- |
| Baseline 1 | 200 | 115.004 | 17,390.7 | 211.601 | 309.879 | 468.775 |
| Candidate 1 | 50 | 107.711 | 18,568.2 | 206.943 | 247.125 | 322.344 |
| Candidate 2 | 50 | 114.070 | 17,533.0 | 221.721 | 257.570 | 289.118 |
| Baseline 2 | 200 | 117.361 | 17,041.4 | 222.618 | 264.511 | 326.194 |
| Baseline 3 | 200 | 113.535 | 17,615.8 | 224.104 | 255.427 | 274.205 |
| Candidate 3 | 50 | 112.436 | 17,787.9 | 220.339 | 255.210 | 289.214 |

In these paired runs the candidate had higher successful throughput each time. Its p99 was lower in the first two pairs and higher in the third. The changing tail values caution against treating the first pair as a stable improvement. The runs are short and share a host, so they do not establish a general speedup. The idle CPU cost was not recorded.

This is a closed-loop workload. Each client waits for a response before sending another request, so slower responses can reduce offered load. Both sides share a host and the same scheduler. The result cannot establish production capacity, database behavior, the cost of extra idle wakeups or a statistically reliable improvement on other machines. An independent arrival stream, resource measurements and representative dependencies would be needed for those questions.

**[Back to volume contents](#volume-contents)**

---

## Appendix 03

### PostgreSQL transaction lab

> Reference record from the original track. Dates, measurements and verification claims below refer to that record.

This lab gives a concrete database counterpart to the in-memory [reservation lab](#appendix-04). It accompanies [transactions and isolation](#chapter-16), the [reservation-service case](#chapter-08) and [durable work](#chapter-21).

The [schema](../T76-rust-backend/examples/postgres-transactions/schema.sql) has a seat uniqueness constraint, a scoped idempotency-result key, and an outbox row. The [check program](../T76-rust-backend/examples/postgres-transactions/check.py) connects to a PostgreSQL server using `psql` and exercises two cases:

1. A reservation, result and outbox row are inserted in one transaction. Rollback leaves none of the three; commit leaves all three. A duplicate idempotency key is rejected. PostgreSQL sequences are not rolled back, so the test does not assume identity values are consecutive.
2. Transaction A inserts a seat and remains open. A second connection attempts the same seat; the test observes it waiting for a lock before A commits, then checks that B receives unique-violation SQLSTATE `23505` and exactly A's reservation remains.
3. The `reserve_once` teaching function stores an account-scoped key and request fields. Tests cover replay of the same result, a changed request under the same key, another account reusing the key, a competing seat, and rollback before a retry. Another test holds an uncommitted claim and observes a concurrent duplicate wait, then return the same result after commit. A second concurrent test rolls the first claim back and observes the waiting request take ownership and commit.

The sleep in A deliberately holds the transaction open. The harness waits for PostgreSQL to report A sleeping and B waiting on a lock; it does not assume an arbitrary client-side delay alone guarantees overlap. It is a controlled example of one observed ordering, not proof of all schedules.

#### Run with an isolated PostgreSQL instance

You need `psql`, Python 3, and a **disposable test database**. The connected user must be allowed to create schemas and view its own sessions in `pg_stat_activity`. Configure the usual PostgreSQL client variables (`PGHOST`, `PGPORT`, `PGUSER`, `PGDATABASE`, and a password supplied through a suitable local mechanism), then run:

```sh
python3 learning/T76-rust-backend/examples/postgres-transactions/check.py
```

The program creates a randomly named `t76_lab_…` schema, runs the examples within it, and drops that same generated schema afterward. It does not drop the database or alter existing schemas. If the process is interrupted abruptly, its test schema may remain and need cleanup in the disposable database. Never point it at a database whose owner has not authorized test schema creation and removal.

The `reserve_once` function illustrates an atomic, account-scoped **local** idempotency operation at PostgreSQL read-committed isolation. It compares the supplied event and seat directly, stores a successful or seat-conflict outcome, and keeps claim, reservation and outbox writes in one transaction. A repeated conflict remains a conflict even if the seat later becomes available; use a new logical operation and key when appropriate. The caller commits or rolls back the enclosing transaction. The caller must authorize the account, validate and normalize input, define key retention, handle retries for serialization or connection failures, and protect the function from direct untrusted use. This is a teaching implementation, not a complete HTTP or production protocol. The outbox row illustrates a local transaction boundary; it does not implement external delivery. No broker, delivery, consumer deduplication, HTTP service, failover, load benchmark or production deployment is exercised. The lab uses explicit test credentials only in its isolated GitHub Actions service; it does not store real credentials.

**[Back to volume contents](#volume-contents)**

---

## Appendix 04

### Reservation lab: ownership and local concurrency

> Reference record from the original track. Dates, measurements and verification claims below refer to that record.

This small, dependency-free Rust example accompanies [ownership and domain models](#chapter-13), [shared state](#chapter-02), [transactions](#chapter-16), and [channels and workers](#chapter-23). It demonstrates an owned validated label, a typed conflict, shared ownership via `Arc`, and a check-and-insert protected by one mutex.

The [library and tests](../T76-rust-backend/examples/reservation-lab/src/lib.rs) show the shared state and typed errors; the [executable](../T76-rust-backend/examples/reservation-lab/src/main.rs) runs a small two-request scenario, and the [bounded worker](../T76-rust-backend/examples/reservation-lab/src/worker.rs) owns a book and processes channel commands.

```sh
cd learning/T76-rust-backend/examples/reservation-lab
cargo run --locked --offline --bin reservation-lab
cargo test --locked --offline
cargo run --release --locked --offline --bin measure
cargo run --release --locked --offline --bin service_measure
```

The `competing_callers_get_one_success_and_one_conflict` test synchronizes two threads before they call the same shared book, then checks both results and the stored winner. The barrier aligns their start, not their precise interleaving; this is a meaningful observed check, not a proof of all schedules.

The worker uses a bounded synchronous channel and a one-use response channel. Its tests check a conflict, clean shutdown, and a dropped response receiver: the first operation still takes effect even if the caller is no longer waiting. The example deliberately has no send, receive or shutdown deadline; these blocking operations are unsuitable as-is for an async runtime worker.

The data is **in memory and process-local**. There is no database, persistence, authentication, async runtime, networking, retry safety or idempotency protocol. Different processes do not share the mutex. It illustrates ownership and local atomicity; the database and distributed guarantees in the chapters require separate implementation and verification. Lock poisoning is represented as `StateUnavailable` for this demonstration, not a general production recovery policy.

#### Measurement exercise

The [measurement program](../T76-rust-backend/examples/reservation-lab/src/bin/measure.rs) prepares unique labels, starts four threads together, and records each process-local reservation call's elapsed time. After a 2,000-operation warm-up it runs three fresh books with 20,000 attempts each. It reports successful throughput over the wall interval and nearest-rank p50, p95 and p99 for all attempts, alongside failures. Label creation is outside the timed region; each reservation still acquires the same mutex and inserts into a growing in-memory map. The interval includes thread release and result collection.

A [recorded run and interpretation](#appendix-05) shows the actual observations and their limits.

This is a closed-loop in-process measurement on a particular host. It has no HTTP, database, remote I/O, controlled arrival process, production-size dataset or injected failures. Timer overhead, scheduling, allocator behavior, CPU limits and host contention can dominate results. Use it to learn to report a workload and variability—not to estimate production capacity or claim one implementation is faster.


#### Loopback comparison

The [service measurement fixture](../T76-rust-backend/examples/reservation-lab/src/bin/service_measure.rs) sends HTTP-shaped requests over loopback TCP to a single-threaded, in-memory reservation handler. It compares two configured idle polling delays using the same request mix. The [measurement protocol and results](#appendix-02) explain the workload and what the comparison can establish. The parser is deliberately limited and is unsuitable for serving untrusted HTTP traffic.

**[Back to volume contents](#volume-contents)**

---

## Appendix 05

### A measured in-memory reservation workload

> Reference record from the original track. Dates, measurements and verification claims below refer to that record.

This is a worked example of reporting measurements and their limits. It is not a benchmark of a networked Rust service, a database or production capacity. The source and commands are in the [reservation lab](#appendix-04).

#### Question and setup

How variable were repeated measurements of this one process-local workload on one CI runner? On 2026-12-26, [GitHub Actions run 52026134292](https://github.com/sguzman/cs-education/actions/runs/52026134292) executed commit `0cde485e3fca018d87448b31603e50e4a7c8e0bd` on the `ubuntu-24.04` runner. The log reports Linux x86_64, `nproc` = 4, Rust 1.100.1 and Cargo 1.100.1. It ran:

```sh
cargo run --release --locked --offline --bin measure
```

The program prepared unique labels outside the timed interval. Four threads shared one mutex-protected in-memory book. After a 2,000-attempt warm-up, it used a fresh book for each of three runs of 20,000 attempts. Each worker issued the next call after its previous call completed: this is a closed-loop workload. Every timed call included `reserve` and its lock acquisition; the overall wall interval included releasing the barrier and collecting thread results. Percentiles use the nearest-rank method on all attempts, in microseconds.

#### Observations

| Run | Attempts | Successes | Failures | Wall time | Successful operations/s | p50 | p95 | p99 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 1 | 20,000 | 20,000 | 0 | 13.064 ms | 1,530,878.5 | 0.450 µs | 9.237 µs | 22.402 µs |
| 2 | 20,000 | 20,000 | 0 | 13.060 ms | 1,531,434.5 | 0.481 µs | 10.850 µs | 21.350 µs |
| 3 | 20,000 | 20,000 | 0 | 10.899 ms | 1,835,107.0 | 0.460 µs | 8.336 µs | 20.748 µs |

These values are transcribed from the linked run, not estimates for another machine. All labels were unique, so conflicts were not part of this workload. The run asserted zero operation errors; a passing result does not establish behavior under a conflict-heavy or failure workload.

#### Interpretation

The three wall times and p95 values differed even though the program and configured workload were the same. The observations show variability in this run; they do not establish its cause. Thread scheduling, CPU allocation, compiler/runtime behavior, allocation, timer overhead and shared-host activity are plausible influences. The test did not isolate any one of them. Three short trials are insufficient for a strong statistical claim or a baseline-versus-candidate conclusion.

Throughput here counts successful in-process calls divided by the full measured wall interval. The per-call p99 is measured around a single call and includes time that a worker may be descheduled. Neither value includes HTTP parsing, network latency, TLS, database connection waits, queries, persistence, authorization or remote services. The test uses a growing in-memory map, not durable storage. The closed-loop clients also reduce their own request rate when calls slow down; an independent-arrival workload can expose queueing differently.

If the question were whether an implementation change improved service performance, the next experiment would fix a representative workload and environment, define correctness and error criteria, compare baseline and candidate across repeated runs, and record both per-stage and end-to-end distributions. The candidate and baseline would need the same semantics and data conditions. This recorded case is the foundation for learning that discipline, not a claim that any change improved performance.

**[Back to volume contents](#volume-contents)**

---

## Appendix 06

### Tokio cancellation lab

> Reference record from the original track. Dates, measurements and verification claims below refer to that record.

This small example accompanies [deadlines and cancellation](#chapter-03), [task scheduling](#chapter-09), and [cancellation and shutdown](#chapter-11). Eight tests distinguish dropping a directly owned future, dropping a spawned task's join handle, requesting abort and observing task termination, signaling and joining a cooperative idle worker, closing admission while draining controlled in-flight and previously buffered jobs, and draining or aborting a local TCP connection.

The [source](../T76-rust-backend/examples/tokio-cancellation/src/lib.rs) uses `oneshot` signals to establish that a task actually started before it is detached or aborted. Deadlines bound the test's waits; the tests do not use a guessed sleep to establish task ordering. The drain example closes its receiver, processes any already buffered jobs, and joins active tasks. A controlled signal holds one job in flight while the test observes admission close; it then releases that job and checks that shutdown completes. A second test queues two jobs before shutdown and checks that both are joined. The separate TCP example accepts a loopback connection, stops admission and either lets that connection finish or aborts the server after a drain deadline. The demo does not impose an active-task limit or reap completed connections until shutdown; it is not a production server design.

```sh
cd learning/T76-rust-backend/examples/tokio-cancellation
cargo test --locked
```

The Tokio version is fixed in the manifest, and the complete dependency resolution is committed in the lockfile. Cargo may need network access the first time to download the locked packages. Tests use Tokio's current-thread test runtime and validate only the illustrated behavior on the tested version. The loopback TCP case does not cancel a remote database transaction or prove a remote operation stopped. A started `spawn_blocking` closure has different cancellation behavior and is not exercised here.

**[Back to volume contents](#volume-contents)**

---

## Appendix 07

### T76 reading-unit verification

> Reference record from the original track. Dates, measurements and verification claims below refer to that record.

This record describes the scope of the checks on the expanded Rust backend architecture unit. The unit is instructional material, not an implementation of a running reservation service. The [index](#reading-index) maps the chapters to the track competencies and identifies further work.

#### Checks performed

- The source Markdown was checked for repository-local links and the site generator built the reading pages; the generated site's local links were checked.
- Entry positions and previous/index/next navigation were checked across the 26 numbered entries. The transaction-race diagram is repository-local SVG with a title, description and Markdown alternative text; its published chapter and rendered diagram were inspected in a browser.
- Claims about Rust ownership and futures, Cargo, Tokio scheduling, PostgreSQL constraints and isolation, HTTP semantics and OpenTelemetry were compared with the primary references linked in the relevant chapters. The examples state when they are hypothetical or specific to a particular database.
- The site's existing scoring tests were run to check that this content update did not disturb assessment scoring.

- On 2026-12-26, the dependency-free [reservation lab](#appendix-04) was built and run in [GitHub Actions](https://github.com/sguzman/cs-education/actions/runs/52019895879) at commit `5c2b891f434c3ff12030fc5286a30731535ace31` using Rust 1.100.1. All three unit tests passed, including the two-thread conflict test, and the executable produced one success followed by a seat conflict. This checks the example in one environment and does not prove all thread schedules.

- On 2026-12-26, the [PostgreSQL transaction lab](#appendix-03) passed both tests on PostgreSQL 16.16 in [GitHub Actions](https://github.com/sguzman/cs-education/actions/runs/52023177475) at commit `ee5b9ccd95154756f456ebbcba0c62f9b1e9abfe`. It verified a rollback and commit across three related rows and an observed concurrent unique-conflict ordering. This is one isolated database and controlled schedule, not verification of complete idempotency, distributed delivery or every interleaving.

- On 2026-12-26, the [Tokio cancellation lab](#appendix-06) passed four tests with its committed dependency lockfile in [GitHub Actions](https://github.com/sguzman/cs-education/actions/runs/52023790857) at commit `9b65483b17f1de8d0024cc72b2c474df03789ed0`. The tests cover drop, detached tasks, observed abort and an idle cooperative worker on Tokio 1.48.0 with Rust 1.100.1. They do not test remote cancellation, blocking tasks, in-flight drain or all schedules.

- On 2026-12-26, the expanded PostgreSQL lab passed six tests on PostgreSQL 16.16 in [GitHub Actions](https://github.com/sguzman/cs-education/actions/runs/52024619718), including concurrent same-key commit and rollback, changed-input rejection and account scoping. The expanded Tokio lab passed six tests in [GitHub Actions](https://github.com/sguzman/cs-education/actions/runs/52024619699), including draining a controlled in-flight job and two buffered jobs. Both runs tested commit `250c3fd274107936fa4b81ad04e1516f55264d71`. The database function is a local teaching implementation; authorization, canonicalization, retention and external delivery are not covered. The Tokio tests do not cover real I/O, drain timeouts or blocking tasks.

- On 2026-12-26, the locked Tokio TCP example passed eight tests in [GitHub Actions](https://github.com/sguzman/cs-education/actions/runs/52026336008) at commit `9345626da1adae14005534299ce6b7df0924c02a`, including finishing an accepted loopback connection during drain and aborting after a deadline. It does not establish remote database cancellation or production shutdown behavior.
- The reservation lab [recorded a measured in-memory workload](#appendix-05) from [GitHub Actions run 52026134292](https://github.com/sguzman/cs-education/actions/runs/52026134292). The report states the workload, environment and limitations; it is not a network-service benchmark or a comparison of two implementations.

- The [loopback comparison](#appendix-02) ran in [GitHub Actions](https://github.com/sguzman/cs-education/actions/runs/52038570311) at commit `bd323a980505ac3ef232f854241b8c47b71c2d1f`. Rust 1.100.1 passed the five existing tests and the new loopback status test. Both configurations completed all requests in three measured runs. The report records latency, throughput and limitations. The fixture has no database or production HTTP stack and did not measure CPU consumption.

- The [snippet check](../../scripts/check-t76-snippets.py) compiled eight self-contained Rust fences independently with Rust 1.100.1 in [GitHub Actions](https://github.com/sguzman/cs-education/actions/runs/52039083679) at commit `efa623ac98cfeb8a2cf4ade737f03047966f7ee3`. Seven schematic fences were excluded by their `rust,ignore` labels. This checks compilation, not behavior. The lab tests provide separate behavioral evidence.

- [Study Catalog browser checks](https://github.com/sguzman/cs-education/actions/runs/52039551735) passed at commit `56ca1afa4a6b366ddbe4a568f5c124ed07719909`. Chromium checked recorded results, a cross-assessment timeline, a track trajectory, IDK scoring, import/export and mobile navigation. This is a smoke test, not a complete visual or accessibility review.

- The [Pages deployment](https://github.com/sguzman/cs-education/actions/runs/52039918623) and [browser checks](https://github.com/sguzman/cs-education/actions/runs/52039918632) passed for commit `fb263354361b381130baf654baaf6c652f052662`. The site now uses content-based asset names to keep the application and its core module in sync. The published [progress page](https://sguzman.github.io/cs-education/progress/index.html?build=fb263354) displayed both recorded results and the timeline in a browser. The T76 record has no recorded date, so it remains listed outside the dated chart.

#### Limitations and next checks

- This workspace had no `rustc`; the lab and self-contained Rust fences were checked in GitHub Actions. Schematic examples intentionally omit surrounding application definitions. SQL teaching snippets and hypothetical protocols have not been independently executed unless explicitly covered by the PostgreSQL lab.
- The bounded-worker extension was compiled and run at commit `3ff10464441390cc3e82ce45a5d32b63c9ea4ad6` in [GitHub Actions](https://github.com/sguzman/cs-education/actions/runs/52020372529) with Rust 1.100.1: five tests passed, including the two worker tests. This single-process synchronous example does not test deadlines, durability, external services or all possible schedules; the separate Tokio lab covers selected async behavior.
- No broker, external provider, production deployment fixture or database failover was exercised. The PostgreSQL lab covers selected local transaction schedules. The in-memory measurement is a local workload, not a production load test.
- The 26 entries were reviewed against the five criteria for explanations, boundaries and navigation. Worked examples were added for transactional inboxes, keyset pagination and revision-aware cache fills. The SQL and revision-marker protocols are instructional and have not been independently run. Mobile navigation was smoke-tested. Full visual and accessibility review remains outside these checks. A successful build and navigation check do not by themselves establish technical completeness or teaching quality.

**[Back to volume contents](#volume-contents)**
