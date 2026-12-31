# Rust backend architecture · Formal academic edition · Complete volume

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

### Rust backend architecture · Formal academic edition

[Complete Markdown volume](#rust-backend-architecture--formal-academic-edition--complete-volume)

English · Turn-of-the-century formal academic register

This edition develops the Rust backend architecture track through the relations among computation, ownership, persistence and service guarantees. The reservation service supplies a continuous example. The treatment employs the measured syntax and explicit distinctions associated with scholarly English around 1900, while retaining the terminology and semantics of contemporary Rust and networked systems.

The twenty-six chapters preserve the technical examples, qualifications and references of the [contemporary edition](../T76-rust-backend/README.md). The [reader-centered edition](../T76-rust-backend-reader-centered/README.md) and [Victorian edition](../T76-rust-backend-victorian/README.md) remain available. The register is a modern approximation, with no passages presented as historical quotations.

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

#### Reference appendices

The complete volume includes the original lab guides, coverage review, and dated measurement and verification records. Their claims retain the scope of the original evidence. Runnable source remains in the [original track](../T76-rust-backend/README.md).

- [Tokio cancellation lab](#appendix-06)
- [Reservation lab](#appendix-04)
- [PostgreSQL transaction lab](#appendix-03)
- [Coverage review](#appendix-01)
- [Verification notes](#appendix-07)
- [In-memory measurement](#appendix-05)
- [Loopback measurement](#appendix-02)

The [track criteria](../../docs/proficiency/T76-rust-backend-architecture.md) describe the broader goals. Reading does not establish a proficiency grade. Assessments remain separate.

**[Back to volume contents](#volume-contents)**

---

## Chapter 00

**[Rust backend architecture · Formal academic edition](#reading-index) / 00 · Prologue — What Rust backend architecture involves / Entry 1 of 26**

**[← Previous](#reading-index) · [Index](#reading-index) · [Next →](#chapter-01)**

---

### 00 · Prologue — What Rust backend architecture involves

A backend service receives a request, determines the applicable rules, accesses durable state and returns an outcome. A service may have a small public interface while coordinating many moving parts behind it. A request to reserve a seat, for example, may pass through an HTTP handler, domain rules, a database transaction and an audit log. Each step has different failure modes. Architecture is the work of choosing boundaries and responsibilities so that those steps continue to make sense together as the service changes.

Rust brings a particular set of tools to this work. Its ownership and borrowing rules constrain how values can be accessed and how long references remain valid. Its type system can express distinctions between valid and invalid states. Its concurrency primitives make shared access explicit. These tools help prevent important classes of memory errors, but they do not establish that a reservation is unique or that a remote write happened exactly once. Those properties depend on the service's design and its environment.

#### How the ideas developed

The coordination of independently proceeding computations has long presented a central problem in systems programming. Threads allow multiple flows of control within a process. Shared memory makes communication convenient, while introducing the need to coordinate access. Research on communicating processes explored a different way to reason about concurrency through explicit communication. Both approaches appear in modern services. Tasks can exchange messages through channels or share data under a lock.

Network services add a second problem. A request can cross a process or machine boundary, and a missing response leaves the caller uncertain about what happened remotely. Database transactions and HTTP's method semantics address different parts of this uncertainty. Neither makes arbitrary operations across independent systems automatically atomic. This distinction becomes important when a client retries a write.

Hoare's 1978 paper on communicating sequential processes described parallel composition with explicit input and output between processes. Its model made communication visible in the program's structure. A Rust channel is a practical communication primitive, although its buffering, ownership and scheduling rules differ from the paper's model.

Another question is how to specify an object when operations overlap. Herlihy and Wing's work on linearizability formalized the idea that completed concurrent operations can be understood as taking effect at points between invocation and response, in an order consistent with real time. For a process-local reservation book protected by one mutex, the insertion or conflict decision inside the critical section can serve as the point for reasoning about a call. This argument assumes every relevant access uses that mutex. It does not establish the same property for independent processes or an external service.

Rust's async and await syntax became stable in Rust 1.39 in 2019. It expresses computations that can suspend while waiting for work such as network I/O. An executor polls futures and can run other ready tasks while one is waiting. The model lets many operations share a smaller set of worker threads. It also makes blocking calls, lock lifetimes and cancellation important design concerns.

#### A service viewed from the outside

The operation of a reservation API affords a convenient illustration. A client submits a seat identifier and a request identifier. The service validates the request, attempts to reserve the seat, and records a result. A second submission with the same request identifier should have a defined meaning. If the first response disappeared, the client needs a safe way to learn the original outcome.

A handler can parse HTTP input without deciding every business rule. A domain component can enforce the meaning of a reservation. A database can enforce uniqueness across all service instances. Instrumentation can show how long requests waited for a connection and how long the database spent executing a query. The architecture connects these responsibilities and states which guarantees each one provides.

#### Why architecture is a separate skill

The correctness of an individual function provides insufficient assurance of the correctness of the service in which it participates. A function might check that a seat is free and return true. Another request can reserve the seat before the first caller writes its result. The function's answer was accurate when it ran, while the overall operation violated the reservation rule. Architecture requires us to identify the interval over which a claim must remain true and to decide which component can enforce it.

A similar distinction appears in performance. Making a handler asynchronous can free a worker during I/O waits. It does not increase the number of connections a database can serve. If more requests reach the database than it can process, the service still needs limits and a policy for overload.

For a technical evaluation, these distinctions determine what evidence is useful. A unit test can establish that a validation function rejects an empty identifier. A concurrent integration test can establish that two requests cannot both reserve the same seat under the tested conditions. Reviewing the schema and transaction logic helps explain why the observed result should generalize.

#### Reading this unit

The first two chapters establish the concepts of futures, scheduling and shared state. Familiarity with functions, structs and basic control flow is useful. The ownership and error chapters explain the Rust-specific concepts used in later examples. They address the largest gap in the baseline. The next chapters cover cancellation, ownership and service boundaries, data correctness, reliability, and repeatable evaluation. Chapter 08 joins the ideas in a worked reservation flow. Chapters 09–11 return to the async and concurrency foundations in greater depth, from executor scheduling to admission control and shutdown; chapter 12 develops reproducible delivery and integration testing. Chapters 13–22 then develop domain design, error handling, HTTP contracts, transactional isolation, schema changes, observability, performance, operational security, durable messaging and an integrated architectural review. Chapters 23–25 examine channel-driven workers, query planning, and cache consistency.

The unit targets working knowledge and selected advanced situations. A multiple-choice result cannot establish implementation skill or production experience. The examples explain mechanisms and assumptions directly, with no exercises required. A fuller role textbook can extend the treatment to additional design alternatives, operational practice and implementation details.

#### Sources for context

- [Herlihy and Wing's work on linearizability](https://www.cs.columbia.edu/~wing/publications/CMU-CS-90-151.pdf) develops a correctness condition for concurrent objects.
- [Rust's async/await RFC](https://rust-lang.github.io/rfcs/2394-async_await.html) explains the language design.
- [Rust 1.39 release discussion](https://blog.rust-lang.org/2019/11/07/Async-await-stable) describes the stabilization of async and await.
- [Hoare's 1978 paper on communicating sequential processes](https://www.cs.cmu.edu/afs/cs/user/crary/www/819-f09/Hoare78.pdf) describes communication as a structuring principle for concurrent programs.
- [The Rust Book on concurrency](https://doc.rust-lang.org/book/ch16-00-concurrency.html) introduces threads and shared state.
- [Tokio's tutorial](https://tokio.rs/tokio/tutorial) explains an executor and its tasks.
- [PostgreSQL transaction documentation](https://www.postgresql.org/docs/current/tutorial-transactions.html) describes transaction boundaries.

#### Analytical synthesis

The distinction between a local guarantee and a service-wide invariant is fundamental to the ensuing account. A mutex may establish an ordering among threads sharing one allocation, while a database constraint governs independent processes writing to the same database. The scope of the guarantee must therefore be stated whenever a mechanism is proposed as a solution.

---

**[← Previous](#reading-index) · [Index](#reading-index) · [Next →](#chapter-01)**

**[Back to volume contents](#volume-contents)**

---

## Chapter 01

**[Rust backend architecture · Formal academic edition](#reading-index) / 01 · Futures, polling and tasks / Entry 2 of 26**

**[← Previous](#chapter-00) · [Index](#reading-index) · [Next →](#chapter-02)**

---

### 01 · Futures, polling and tasks

A future represents a computation whose result may become available at a later point. In Rust, an async function returns a future. Calling the function constructs that value. Its body makes progress when the future is polled. This separation lets the caller decide when and where the work runs.

#### From a call to a result

A small example exhibits the distinction between the construction of a future and the production of its result.

```rust
async fn double(value: u32) -> u32 {
    value * 2
}

async fn total() -> u32 {
    let future = double(7);
    future.await + 1
}
```

The expression `double(7)` constructs the future whose result is required by `total`. The enclosing future must itself be polled for the await to drive the computation. In this instance the result may be produced immediately. A network operation, by comparison, may return pending while arranging for the task to be awakened when the socket can make progress.

A wakeup indicates that a task may again be capable of progress. The executor may subsequently poll it, although the resource for which it waits need not remain available until that poll occurs.

#### What polling means

The result of a poll is either a completed value or a pending indication. In the latter case control returns to the caller, and the future must arrange a wakeup when progress may be possible. Wakeups may be coalesced, and a subsequent poll may again return pending.

A socket read may find no bytes available on its first poll. The I/O machinery registers interest in readiness, allowing the task to yield. When readiness is reported, the executor can poll the task again and the read can be attempted. The notification warrants a further attempt without guaranteeing that bytes will be obtained.

An await expression participates in the polling of its enclosing future. It creates no separate task. An async block constructed and immediately dropped generally does not execute its body, although the evaluation of arguments or captures before construction may already have had effects.

#### Sequential awaits

Successive await expressions ordinarily impose a corresponding sequence upon the operations they await.

```rust,ignore
// Schematic: load_left and load_right stand for application functions.
async fn load_pair() -> (u32, u32) {
    let left = load_left().await;
    let right = load_right().await;
    (left, right)
}
```

The call to `load_right` occurs after the first await has completed. When the operations are independent, `tokio::join!` may poll both within the same task, allowing their waits to overlap. This arrangement does not imply parallel execution of CPU instructions. Where the second operation depends upon the first result, the sequential form expresses that dependency directly.

#### Tasks and threads

A task is a unit of work scheduled by the runtime. A thread, by contrast, is an operating-system execution resource. A multithreaded Tokio runtime may move a suspended task between worker threads when its type requirements permit. The creation of a task does not imply the creation of a dedicated thread.

A task that continues computing without yielding may delay other tasks assigned to the same worker. A blocking filesystem call may occupy the worker while it waits. Tokio's `spawn_blocking` moves such work to a blocking pool, whose use must still be bounded. Sustained CPU work may warrant a dedicated compute pool.

#### A request timeline

Consider a handler that validates input, awaits a database query and subsequently formats a response. While the query is pending, the task may be suspended and another ready task may use the worker. A wakeup makes the first task eligible for polling once more. Under load, an appreciable interval may elapse between readiness and resumption.

The elapsed time attributable to external I/O should be distinguished from the time spent awaiting a scheduling opportunity. An async function may perform synchronous work, and its signature alone affords no assurance that each operation in its body will yield promptly.

#### Spawning and type requirements

A spawned task is scheduled independently of the caller's subsequent awaits. Tokio's multithreaded spawning interface requires a `Send` future that does not borrow short-lived caller data. Moving owned values into an `async move` block may satisfy the lifetime requirement. The transfer of a reference, however, does not extend the lifetime of its referent.

Values retained by a future across suspension points contribute to its thread-safety requirements. If a non-`Send` value remains live across an await, the compiler may reject a spawn that would permit the future to move between worker threads. A local executor can accommodate certain non-`Send` futures on one thread, although blocking work remains a concern.

A join handle permits the caller to observe the completion of a spawned task. Responsibility for ownership of that handle and for shutdown should be assigned explicitly, since detached work may outlive the request and continue to consume resources.

#### Boundaries of the example

The arithmetic example omits overflow handling. Multiplication may overflow for sufficiently large inputs, with behaviour dependent upon the operation and build settings. The scheduling distinction does not depend upon using this arithmetic in a production handler. The subsequent chapters address deadlines and error propagation.

[The Rust async book](https://rust-lang.github.io/async-book/) develops futures and executors in more detail. [Tokio's spawning chapter](https://tokio.rs/tokio/tutorial/spawning) explains task creation.

#### Analytical synthesis

The distinction between construction and polling explains why the mere presence of an async expression does not establish concurrent execution. A future may complete in a single poll, or it may return pending and require a subsequent wakeup. The point of suspension, where one occurs, belongs to the behaviour of the awaited computation.

---

**[← Previous](#chapter-00) · [Index](#reading-index) · [Next →](#chapter-02)**

**[Back to volume contents](#volume-contents)**

---

## Chapter 02

**[Rust backend architecture · Formal academic edition](#reading-index) / 02 · Shared state, locks and ownership / Entry 3 of 26**

**[← Previous](#chapter-01) · [Index](#reading-index) · [Next →](#chapter-03)**

---

### 02 · Shared state, locks and ownership

Where several tasks have access to shared state, the service must determine which changes are required to occur together. A counter is simple. A cache is more demanding because lookup, loading and insertion may overlap with other requests. The right synchronization strategy follows from the invariant the service needs to preserve.

#### Ownership and access

The type `Arc<T>` provides reference-counted shared ownership of a value. Cloning an Arc creates another owner of the same allocation without copying the underlying value or granting arbitrary mutable access. The thread-safety properties of the Arc remain dependent upon those of its contained type.

A mutex affords exclusive access for the duration of a guard, and the guard releases the lock upon being dropped. A read-write lock permits multiple readers or one writer. The relative merits of these mechanisms depend upon the access pattern and degree of contention, since prolonged read locks may themselves delay writers.

```rust
use std::sync::{Arc, Mutex};

fn increment(counter: &Arc<Mutex<u64>>) {
    let mut value = counter.lock().expect("counter lock poisoned");
    *value += 1;
}
```

The guard returned by the lock provides access to the protected number. The increment takes place during the guard's lifetime, and the guard is dropped upon return from the function. The example assumes that overflow does not occur and treats poisoning as a failure. Production code must determine how each condition is to be handled.

An atomic integer supports operations such as an indivisible increment without a mutex around a separate read and write. A read followed by a write does not in itself constitute an atomic increment. The required read-modify-write operation and memory ordering must be chosen in accordance with the invariant. Relaxed ordering may suffice for an independent statistics counter, although it does not publish unrelated state.

#### Choosing a synchronization boundary

Suppose that a handler increments a request counter and then reads a cached value. If the count alone is relevant, an atomic increment may suffice. If the count and cache entry must change together, separate atomic operations do not make the pair indivisible. A mutex covering the combined state expresses the latter invariant more directly.

The scope of the lock should encompass the smallest operation that must appear indivisible to other users of the same lock. Formatting a response or awaiting a network operation while holding it increases contention without necessarily protecting further shared state. Premature release may nevertheless invalidate a decision before the corresponding update.

Safe Rust prevents many data races through its type system. A logical race may still arise when a task checks a value under a lock, releases the lock and subsequently acts upon a decision that another task has rendered obsolete.

#### Locks across suspension

A guard retained across an await may exclude other tasks from the protected state throughout an I/O wait. A blocking mutex presents an additional risk if its acquisition blocks an executor worker. Should the holder require that worker to resume and release the lock, progress may cease.

One means of limiting the critical section is to extract the data required for an external operation while the lock is held, release the guard and thereafter await the operation.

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

The inner scope exhibits the lifetime of the guard. Publication is awaited only after the guard has been released. The illustrative publication function prints the value, whereas an actual implementation might perform I/O. The snapshot may meanwhile become stale, and correctness may require a version check or another coordination mechanism before the result is applied.

An asynchronous mutex permits a task to wait without blocking an operating-system worker thread. Its API may permit a guard to be held across an await, although a long critical section can still serialize requests. The choice among a short synchronous lock, an asynchronous lock and message passing depends upon the work performed under exclusive access.

#### A snapshot and a version

Consider a configuration entry consisting of a value and a version number. A task reads both under a lock and releases it while computing an update. Another task may alter the entry during that interval. Upon reacquiring the lock, the first task can compare the current version with the snapshot and reconsider the update if they differ.

The avoidance of a long-held lock introduces a possible conflict that must be handled. Every relevant update must change the version, and the comparison and write must occur under the same protection. Version wraparound or reuse requires additional care.

The [reservation lab](../T76-rust-backend/examples/reservation-lab/README.md) shows a check and insert under one `Mutex` and runs two competing threads against the same process-local state. It does not replace a database constraint.

#### Coordinating a cache

Consider ten requests for the same absent cache key. Independent loading may produce ten identical expensive requests. A per-key in-flight entry permits one task to load the value while the others await its result, leaving requests for other keys free to proceed. Failure or cancellation of the loader must complete or remove the entry, lest subsequent requests wait indefinitely.

The coordination described here is local to the process. Separate service processes possess separate memory unless an explicit mechanism coordinates them. A process-local mutex therefore cannot enforce a database invariant across all instances.

[Tokio's shared-state discussion](https://tokio.rs/tokio/tutorial/shared-state) covers lock scope and task scheduling. [The Rust Book](https://doc.rust-lang.org/book/ch16-03-shared-state.html) explains shared state and mutexes.

#### Analytical synthesis

The appropriate unit of synchronization is determined by the invariant. Two individually atomic updates may still expose an intermediate state in which their relationship is false. Where an observer requires the relationship to hold, the protocol must coordinate the pair as a unit or make the intermediate state explicitly admissible.

---

**[← Previous](#chapter-01) · [Index](#reading-index) · [Next →](#chapter-03)**

**[Back to volume contents](#volume-contents)**

---

## Chapter 03

**[Rust backend architecture · Formal academic edition](#reading-index) / 03 · Deadlines, cancellation and uncertain outcomes / Entry 4 of 26**

**[← Previous](#chapter-02) · [Index](#reading-index) · [Next →](#chapter-04)**

---

### 03 · Deadlines, cancellation and uncertain outcomes

A timeout limits the duration of the caller's wait without establishing that every operation underlying the wait has ceased. This distinction is central to networked services, where the caller and the remote system can observe different parts of the same request.

#### Local and remote events

Suppose that a handler submits a ledger write to another service. The remote service commits the write, but the response is delayed until the caller's deadline has expired. The caller has received no successful response, although the remote write may already be durable. A retry under a new request identifier may consequently create a duplicate.

Rust commonly expresses cancellation by dropping a future that is no longer polled. The resources owned by the future are released according to their implementations. Such release cannot generally undo a message already sent to another process. A spawned task may also outlive the future awaiting its result, making explicit ownership of background work necessary.

#### What dropping a wait can leave behind

A Tokio join handle represents a spawned task. Upon the dropping of the handle, the task is detached and may continue executing. Aborting an asynchronous task requests cancellation, while a blocking task that has already started generally cannot be stopped by aborting its handle. Shutdown must take account of the actual lifetime of the work.

The dropping of an async operation's future may discard local progress. Some operations are cancellation-safe in a select loop, whereas repeated restart of others may lose progress. A partially completed write, for example, may leave the peer with a prefix of the message. The operation's documented guarantees must govern the placement of protocol state that needs to survive cancellation.

The [Tokio cancellation lab](../T76-rust-backend/examples/tokio-cancellation/README.md) illustrates these task-ownership distinctions with runnable tests; it does not model remote side effects.

#### A deadline budget

Suppose that a service assigns 500 milliseconds to an entire request. If validation and queueing consume 80 milliseconds, no more than 420 milliseconds remain for the downstream call and response handling together. Giving each of three sequential calls a fresh 500-millisecond timeout may substantially exceed the original budget.

A deadline specifies the point by which work should finish, whereas a timeout commonly specifies the duration of an individual wait. The propagation of the remaining budget through successive layers makes the total limit explicit. Any permitted retry must fit within that same budget.

#### Safe retries

An operation is termed idempotent when its repetition has the same intended effect as its single execution. HTTP assigns idempotent semantics to methods such as GET and PUT, although the application must implement those semantics correctly. An application-specific idempotency key may make a POST safe to retry.

For a ledger write, the client supplies the same key on each attempt at the same logical operation. The service records the key, a representation of the request and the result atomically with the ledger entry. Reuse of the key with different input is rejected. A subsequent attempt may return the stored result if the original transaction committed.

This argument presupposes that the key and ledger update share an atomic storage boundary. Where an external payment provider performs the charge, a local database transaction cannot commit the provider's action atomically. The design then requires the provider's idempotency support, durable records of the attempt and a means of reconciling uncertain outcomes.

#### Backoff and overload

Immediate retries may aggravate a transient outage. Bounded exponential backoff increases the delay between attempts, while jitter varies that delay among callers to reduce simultaneous retries. The retry policy should impose an attempt count or time budget and restrict repetition to operations for which it is safe.

A timeout may be evidence of overload. Repeated retries increase demand at the very time when the dependency has less capacity to serve it. Admission limits and load shedding may therefore be required in addition to the retry policy.

[Tokio's join handle documentation](https://docs.rs/tokio/latest/tokio/task/struct.JoinHandle.html) describes task cancellation and detachment. [Tokio's select tutorial](https://tokio.rs/tokio/tutorial/select) explains cancellation of selected branches. [HTTP semantics](https://www.rfc-editor.org/rfc/rfc9110.html#section-9.2) defines safe and idempotent methods.

#### Analytical synthesis

The expiration of a wait supplies evidence concerning the caller's observation, whereas a durable result supplies evidence concerning the operation. An idempotency record can connect the two only within its documented scope and retention period. The distinction becomes particularly important when a second system owns the side effect.

---

**[← Previous](#chapter-02) · [Index](#reading-index) · [Next →](#chapter-04)**

**[Back to volume contents](#volume-contents)**

---

## Chapter 04

**[Rust backend architecture · Formal academic edition](#reading-index) / 04 · Ownership and service boundaries / Entry 5 of 26**

**[← Previous](#chapter-03) · [Index](#reading-index) · [Next →](#chapter-05)**

---

### 04 · Ownership and service boundaries

The movement of information among transport, domain logic and storage is a principal concern of Rust backend design. The shape of those boundaries influences both correctness and change. A useful design makes it clear which component owns a value, which rules have been checked and which errors a caller can handle.

#### Borrowing and ownership

A borrowed string slice, `&str`, denotes UTF-8 text whose ownership resides elsewhere. A `String` owns its buffer. Borrowing is useful when a function only needs to inspect text during a call. When a record must outlive the request buffer, the record needs owned data or another owner whose lifetime is sufficient.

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

The type of a function's argument expresses a constraint upon its use of the supplied value. A function taking `String` can retain the buffer without another allocation. A function returning a reference must tie the output to an owner whose lifetime the compiler can check.

This choice becomes visible when a handler creates a request body buffer and passes a slice to another component. A background task cannot retain a borrow after the buffer is destroyed. Moving an owned string into the task makes the ownership transfer explicit. Cloning is another option with an allocation cost that depends on the amount of data. Shared ownership can avoid copying a large immutable buffer.

#### Domain rules and transport

The responsibilities of an HTTP handler include the interpretation of request bodies, status codes and headers. A reservation rule concerns seat identifiers and whether a reservation can be made. If the rule directly depends on framework request types, using it from a command-line tool or background task becomes harder.

A domain function can accept a validated value and return a domain result. The transport layer translates incoming data and maps errors to HTTP responses. Validation of a business invariant must occur at a boundary that every caller uses. Checking only the HTTP handler leaves other entry points free to bypass the rule.

#### Errors as data

The type `Result<T, E>` represents the alternatives of a successful value and an error. A typed error can distinguish invalid input, a conflicting reservation and a storage failure. Those cases can require different responses and different logging.

```rust
enum ReservationError {
    InvalidSeat,
    AlreadyReserved,
    StorageUnavailable,
}
```

An error enum exposes meaningful cases to callers. A public library may mark an enum `#[non_exhaustive]` when future variants are expected. Downstream code must then include a fallback when matching it. That choice preserves room for evolution while requiring callers to decide how to handle unfamiliar cases.

#### Crate boundaries

A workspace may contain separate crates for domain rules, service composition and storage adaptation. The domain crate defines rules without depending on an HTTP framework. The service crate wires requests to the rules. The adapter translates persistence operations into the chosen database interface.

These boundaries have costs. Additional crates can complicate builds and introduce interfaces that change together anyway. Start with boundaries that reflect actual responsibilities, and split further when independent reuse or dependency control justifies the extra structure.

[The Rust Book on ownership](https://doc.rust-lang.org/book/ch04-00-understanding-ownership.html) and [recoverable errors](https://doc.rust-lang.org/book/ch09-02-recoverable-errors-with-result.html) provide the language foundations.

#### Analytical synthesis

The ownership of a value and the authority to determine its validity are related design questions. A private domain type may express both, provided that its constructors preserve the stated invariant. The transport layer can then change without transferring the business rule into the HTTP framework.

---

**[← Previous](#chapter-03) · [Index](#reading-index) · [Next →](#chapter-05)**

**[Back to volume contents](#volume-contents)**

---

## Chapter 05

**[Rust backend architecture · Formal academic edition](#reading-index) / 05 · Transactions and concurrent writers / Entry 6 of 26**

**[← Previous](#chapter-04) · [Index](#reading-index) · [Next →](#chapter-06)**

---

### 05 · Transactions and concurrent writers

The validation of a request in memory does not preclude a subsequent race between writers in storage. Two workers may read the same state before either writes. A correct design identifies the invariant and places its enforcement where all relevant writers must obey it.

#### The check-then-insert race

Suppose that two requests seek to reserve seat 12. Both query the database and see no reservation. Both then insert a row. Without a constraint or suitable coordination, both inserts may succeed. A mutex in one process does not prevent another process from performing the same sequence.

A unique constraint on the seat identifier can enforce one reservation per seat in a simple schema.

```sql
CREATE TABLE reservations (
    reservation_id bigint GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    seat text NOT NULL UNIQUE
);
```

The database checks uniqueness for concurrent writes. The application should handle the conflict as an expected outcome. If the domain permits canceled reservations or multiple events with the same seat number, the key or constraint must reflect that scope. For example, uniqueness might apply to an event and seat pair.

#### Atomic changes

A transaction groups operations within a common boundary of commitment or rollback. If a reservation also changes an inventory count, both changes may need to occur in one transaction. Atomicity prevents a partial commit. Isolation determines which concurrent changes a transaction can observe and which interleavings can succeed.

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

A unique constraint on the seat key prevents concurrent inserts from both committing the same key. One may wait for the other transaction to finish. If the first commits, the second encounters a conflict. If the first rolls back, the second may proceed. The application maps the outcome to the domain contract.

PostgreSQL also supports conflict-handling syntax for inserts. Its precise effect depends on whether the statement does nothing or updates an existing row. An update on conflict is appropriate only when updating the existing record is a valid domain action. Blindly replacing another reservation would violate the intended rule even though the uniqueness constraint remains satisfied.

#### Idempotency and stored results

A unique request key may identify the same logical operation across successive attempts. The service should associate the key with the request's meaning and durable outcome. If two requests use the same key with different payloads, silently returning the first result hides an error. If the key is stored only after the business write, a crash between those steps can permit a duplicate.

Where possible, record the key, the business change and the result in the same transaction. A real implementation must also define key scope, retention and behavior when another request is still processing the same key. These choices determine how long a retry remains safe.

[PostgreSQL's transaction tutorial](https://www.postgresql.org/docs/current/tutorial-transactions.html), [constraints](https://www.postgresql.org/docs/current/ddl-constraints.html) and [isolation documentation](https://www.postgresql.org/docs/current/transaction-iso.html) describe the underlying guarantees.

#### Analytical synthesis

The interval between observation and modification is the source of the check-then-insert race. A transaction alone does not necessarily eliminate that interval as observed by another transaction. The unique constraint supplies a rule to which every writer of the relevant key is subject.

---

**[← Previous](#chapter-04) · [Index](#reading-index) · [Next →](#chapter-06)**

**[Back to volume contents](#volume-contents)**

---

## Chapter 06

**[Rust backend architecture · Formal academic edition](#reading-index) / 06 · Latency, saturation and diagnosis / Entry 7 of 26**

**[← Previous](#chapter-05) · [Index](#reading-index) · [Next →](#chapter-07)**

---

### 06 · Latency, saturation and diagnosis

A service may respond promptly to the greater part of its traffic while imposing considerable delay upon a smaller proportion of callers. Understanding the distribution of response times helps explain why users experience a release differently from what an average suggests.

#### Measurements and boundaries

The measurement of latency requires the specification of two points between which elapsed time is observed. Throughput is the amount of work completed per unit of time. Error rate is the fraction of requests that fail under a defined classification. Each answers a different question.

A p99 latency is a value at or below which roughly 99 percent of observed requests fall, under the chosen quantile method and window. A small sample makes the estimate unstable. Report request counts and measurement windows alongside percentiles. Aggregating percentiles by averaging them across instances generally does not produce the fleet-wide percentile. Histograms or other suitable distributions support more meaningful aggregation.

#### Locating a delay

Suppose that the median response time remains near 40 milliseconds while the 99th percentile rises from 120 to 900 milliseconds. These numbers are illustrative. The pattern suggests that some requests encounter an additional wait. It does not by itself identify the cause.

A trace can divide the request into spans for queueing, connection acquisition, query execution and response processing. If connection acquisition grows while query execution remains steady, pool saturation is a plausible explanation. If query spans grow, inspect the query plan, locks and database workload. Correlate the observations with the release and with changes in traffic.

#### Reading a latency distribution

Consider ten requests of which nine complete in approximately 20 milliseconds and one in 400 milliseconds. The mean is around 58 milliseconds, which describes none of the typical requests particularly well. The median stays near 20 milliseconds. The slow observation still matters to the affected caller. With only ten samples, a high percentile is a poor estimate of a stable tail.

For a real service, compare equivalent time windows and traffic classes. A change in the proportion of expensive requests can shift aggregate percentiles without changing the performance of any one endpoint. Segment by relevant operation and record counts before attributing the shift to a code change.

#### Resource limits

An unbounded queue may admit work at a rate exceeding its processing capacity until memory or another resource is exhausted. A bounded queue makes capacity explicit. When full, the service can reject, shed or defer work according to its contract. The response should guide clients toward an appropriate retry policy where applicable.

Increasing a connection pool is not always a remedy. The database may already be saturated, and more concurrent queries can increase contention. A useful mitigation is evaluated against the service's latency and error objectives and the dependency's resource budget.

#### Operational evidence

Metrics summarize service behaviour over time. Traces connect operations along a request path. Logs record discrete events with context. Correlation identifiers can help join these signals, but logs should avoid secrets and unnecessary personal data.

A reliable investigation records the hypothesis, evidence and effect of a change. If increasing a limit reduces queueing but raises database latency, the bottleneck may have moved. Measure both the service and its dependency before declaring the change successful.

[OpenTelemetry's signal overview](https://opentelemetry.io/docs/concepts/signals/) describes metrics, traces and logs. [Google's handling overload chapter](https://sre.google/sre-book/handling-overload/) discusses overload controls.

#### Analytical synthesis

The median and upper percentiles describe different portions of the same distribution. An increase in the latter may indicate contention or queueing, but the distribution by itself does not locate the delay. Measurements at successive boundaries are required to distinguish the competing explanations.

---

**[← Previous](#chapter-05) · [Index](#reading-index) · [Next →](#chapter-07)**

**[Back to volume contents](#volume-contents)**

---

## Chapter 07

**[Rust backend architecture · Formal academic edition](#reading-index) / 07 · Repeatable tests and technical evaluation / Entry 8 of 26**

**[← Previous](#chapter-06) · [Index](#reading-index) · [Next →](#chapter-08)**

---

### 07 · Repeatable tests and technical evaluation

The evidential value of a test depends upon the reproducibility of its result and the intelligibility of its scope. A passing test establishes behavior for the inputs and conditions it exercised. It does not establish every property of a service.

#### Test boundaries

A unit test may examine a domain rule without the intervention of an HTTP server or database. An integration test checks interactions across boundaries, such as a handler writing to PostgreSQL. An end-to-end test may include the deployed service and external dependencies. Each wider boundary covers more interactions while introducing more sources of variation.

For a reservation service, a unit test can check seat identifier validation. An integration test can start a database with the expected schema, issue concurrent reservations for the same seat and verify that only one commits. The latter checks the database constraint and the service's conflict handling together.

#### Isolating state

A test that succeeds in isolation may fail within a suite when tests share a fixed port, database, file or mutable global state. Parallel execution exposes collisions. Give each test run isolated resources, allocate available ports where practical and initialize fixtures explicitly. Cleanup should run on failure as well as success.

A test can still be nondeterministic if it depends on arbitrary sleeps. Prefer a signal that indicates readiness or completion. Bound waits so a failed dependency produces a useful failure rather than hanging indefinitely.

#### Reproducing a build

The file `Cargo.lock` records the resolved versions and sources of packages. For an application, committing the lockfile helps repeat dependency resolution. The `--locked` option tells Cargo to fail if it would need to change the lockfile.

```sh
cargo test --locked
```

This command checks tests using the locked dependency graph. It does not pin the compiler, operating system, database version or environment variables. Reproducible builds and tests require attention to those inputs as well. A container can capture many of them, but an unpinned base image or a dependency fetched from a changing source can still introduce variation.

A CI configuration should declare the toolchain and service versions, supply nonsecret test configuration and record enough logs to diagnose failures. Credentials belong in the CI secret mechanism where needed. They do not belong in fixtures committed to the repository.

#### A reproducible test boundary

A reproducible test of concurrent reservations requires an isolated database or schema, the service migrations and a known event. Start two requests with the same event and seat. A synchronization point can help both requests reach the contested operation. Wait for both with a deadline, then inspect responses and committed rows.

The test should verify the invariant independently of which request wins. It can expect one successful reservation and one conflict if that is the documented contract. If both requests share an idempotency key, the expected behavior changes. The test's fixtures and assertions must make that distinction explicit.

A failure should capture enough context to reproduce it without exposing secrets. Record toolchain and dependency versions, relevant configuration, the test identifier and the observed responses. Clean up isolated resources even when an assertion fails.

#### Evaluating a candidate solution

Suppose that a candidate implementation passes the supplied tests but duplicates ledger entries during concurrent retries. Compare the implementation with the stated invariant. Construct a controlled test that issues concurrent requests with the same key and checks the number and contents of committed entries. A failure in the test setup must be distinguished from a failure of the implementation.

A different implementation may be correct even when it differs from a reference solution. Review observable behavior, assumptions and resource limits. Record the evidence and any untested cases. A passing test suite supports the tested claims, while code review can reveal gaps in the suite.

[Cargo's build options](https://doc.rust-lang.org/cargo/commands/cargo-build.html) describe locked builds. [The Rust Book on test organization](https://doc.rust-lang.org/book/ch11-03-test-organization.html) explains unit and integration tests.

#### Analytical synthesis

A reproducible result is a claim about a specified configuration and a defined observation. A test of a domain function and a test of a database race may both be correct while establishing different propositions. The handoff should preserve that distinction together with the inputs required to repeat the observation.

---

**[← Previous](#chapter-06) · [Index](#reading-index) · [Next →](#chapter-08)**

**[Back to volume contents](#volume-contents)**

---

## Chapter 08

**[Rust backend architecture · Formal academic edition](#reading-index) / 08 · A reservation service from request to recovery / Entry 9 of 26**

**[← Previous](#chapter-07) · [Index](#reading-index) · [Next →](#chapter-09)**

---

### 08 · A reservation service from request to recovery

The reservation example permits the preceding mechanisms to be examined in their relation to a single service. A client wants to reserve a seat for an event. The service runs in several instances, and requests can be retried when responses are lost. The goal is one reservation per event and seat, with a stable outcome for repeated submissions of the same logical request.

#### Define the contract

The client supplies an event identifier, a seat identifier and an idempotency key. The transport layer parses the input and rejects malformed fields. The domain layer checks the rules that apply to every caller. A valid request still may conflict with a reservation made by another user.

The response distinguishes success, an invalid request and an already reserved seat. A storage outage is a service failure. If the service cannot determine whether a write committed, the contract should give the client a way to retry safely or retrieve the outcome.

#### Coordinate durable state

The database maintains a uniqueness constraint upon the event and seat pair. A separate idempotency record identifies the logical request and its result. The service defines the key's scope so one client's key cannot accidentally select another client's result.

Within a transaction, the service obtains or creates the relevant key record, verifies that any existing request has the same meaning, attempts the reservation and records the outcome. The precise locking or conflict-handling sequence depends on the schema and isolation level. A naive read followed by insert can race, so the key itself also needs a uniqueness constraint and explicit conflict handling.

If a competing transaction owns the same key, the service can wait within its deadline or return a documented in-progress response. It must not treat a key with an unfinished result as a completed success. The design should specify what happens if the owner crashes before committing.

#### Schedule without blocking

The HTTP handler awaits database I/O through a driver compatible with asynchronous execution. Any blocking work is moved away from async workers and limited. Shared in-memory counters can track local statistics, while the database remains responsible for uniqueness across instances.

The service bounds concurrent database work according to measured capacity. A request spends part of its deadline waiting for a connection. If the remaining budget is too small, admitting more work may only increase contention. A bounded queue or explicit rejection makes the behavior predictable under a burst.

#### Recover from a lost response

The transaction commits the reservation together with its idempotency result. The response disappears on the network. The client retries with the same key and payload. The service retrieves the stored outcome and returns it without inserting another reservation.

If the original transaction rolled back, the retry can attempt the operation again under the same key. If the first operation involved an external system outside the database transaction, the service needs additional reconciliation. A local record alone cannot prove the external side effect occurred exactly once.

#### Trace one failure through the layers

Suppose that the initial request commits successfully, although its response is lost. The client's retry carries the same key. The handler parses the request and passes its validated values to the domain operation. The storage layer finds the committed key and compares the request's meaning with the stored input. The result matches, so it returns the recorded outcome.

Now consider a different client reusing the same key with a different seat. The request meaning does not match. Returning the old success would mislead the client. The service rejects the reuse according to its contract. If keys are scoped per client, the lookup must include that scope.

Finally, suppose the service fails before the transaction commits. The reservation and key record roll back together. A later retry can attempt the operation. This behavior depends on both changes sharing the transaction and on the application handling concurrent inserts for the key. A separate write to an external system would require its own recovery design.

#### Observe and evaluate

The observation of the service requires separate measurements of request latency, error classification, queue wait, connection wait and query duration. Attach a trace identifier to the operations that make up the request. Avoid placing raw credentials or sensitive request bodies in logs.

An integration test can run two requests for the same seat and inspect the committed rows. Another can repeat a key after simulating a lost response. A controlled failure can interrupt the transaction before commit and verify that a later retry has a defined outcome. These tests are worked examples of the contract's evidence, with isolated storage and bounded waits.

The design is complete only within its stated assumptions. Retention of idempotency records, database failover, schema migration and recovery procedures can change the guarantees. Document those limits so a future change can be evaluated against them.

#### Analytical synthesis

The reservation contract combines two independent guarantees. The event and seat constraint arbitrates distinct requests, while the scoped idempotency record identifies repeated attempts at one request. Neither guarantee supplies the other, even though both may be enforced within the same transaction.

---

**[← Previous](#chapter-07) · [Index](#reading-index) · [Next →](#chapter-09)**

**[Back to volume contents](#volume-contents)**

---

## Chapter 09

**[Rust backend architecture · Formal academic edition](#reading-index) / 09 · From futures to scheduled tasks / Entry 10 of 26**

**[← Previous](#chapter-08) · [Index](#reading-index) · [Next →](#chapter-10)**

---

### 09 · From futures to scheduled tasks

A service may sustain hundreds of operations in progress upon a much smaller number of worker threads. An operation unable to advance may release its worker for other ready work. Whether two computations execute simultaneously depends upon the executor, the available threads and the manner in which the program composes the operations.

The following account traces a request to the polling boundary and back, using the vocabulary established in [chapter 01](#chapter-01). Its object is to identify the source and limits of the handler's concurrency, including the conditions under which an apparently asynchronous service may cease to respond promptly.

#### Three entities with different responsibilities

A **future** is a value representing a computation that may be polled. Its output type specifies the result it produces upon completion. The value may retain state, such as the portion of a request already encoded or the identity of a waiting child operation. Construction of the future implies neither the creation of a thread nor the execution of its async body.

A **task** is a unit scheduled by the runtime. It contains a top-level future and the bookkeeping required to wake and poll that future. A handler may await a database future which in turn awaits a socket read. The nesting of these futures does not, of itself, give rise to separate tasks.

An **executor** selects runnable tasks for polling. Subject to the runtime's rules and the thread-safety requirements of the tasks, a multithreaded executor may run different tasks upon different workers. A single-threaded executor can interleave tasks and overlap their I/O waits, although ordinary instructions cannot execute simultaneously upon that one thread.

The distinction has consequences for capacity. Ten thousand pending socket operations need not entail ten thousand operating-system threads. Conversely, a CPU-bound task that monopolizes a worker may delay unrelated tasks despite their use of asynchronous interfaces.

#### Follow a poll through a handler

Suppose that the reservation handler has reached `query.await`. The sequence below abstracts from the connection management, buffering and protocol details of actual drivers.

| Moment | Handler and driver | Runtime and external system |
| --- | --- | --- |
| 1 | The executor polls the handler. The handler polls the database future. | A worker is executing this poll. |
| 2 | The driver cannot yet finish the query. It arranges for a wakeup when the relevant resource may progress and returns `Pending`. | The handler also returns `Pending`; its worker can poll another runnable task. |
| 3 | The database sends a response. | The I/O machinery observes readiness and wakes the task. |
| 4 | The executor later polls the task again. The driver attempts to read and decode the response. | A wake makes the task eligible to run; it does not promise immediate scheduling or completion. |
| 5 | Once the child returns `Ready`, the handler continues after the await and formats its response. | The poll finishes when it either completes or reaches another pending operation. |

An await is a possible point of suspension. If the child future is ready when polled, execution may continue within the same poll. If it is pending, the enclosing future may return control to the executor. Readiness is a notification that an operation may be attempted again, and a subsequent read may still find no data available.

The implementation of a custom future requires more than a promise of eventual notification. A future returning `Pending` must arrange to notify the current waker when progress becomes possible, and a race between testing readiness and registering interest can defeat that arrangement. Service code should ordinarily employ an existing runtime and I/O library. The [standard library's `Future` documentation](https://doc.rust-lang.org/std/future/trait.Future.html) specifies the contract of `poll` and the waker.

#### Sequential, joined and spawned work

Suppose that a request requires both an event and the account of the requesting user. The operations are independent until their results are required together. Their composition may consequently take several forms.

```rust,ignore
// Each line starts after the preceding await completes.
let event = load_event(event_id).await?;
let user = load_user(user_id).await?;
```

If the first call takes 120 milliseconds and the second 80, sequential execution entails approximately 200 milliseconds of waiting, apart from local work and scheduling delays. The second function is called only after the first await completes. Such ordering is appropriate when the second call depends upon the first result or when the first failure should prevent the second call.

The alternative is to construct both futures before waiting for them:

```rust,ignore
let (event_result, user_result) = tokio::join!(
    load_event(event_id),
    load_user(user_id),
);
let event = event_result?;
let user = user_result?;
```

The `join!` macro polls the branches within the **current task**. If both calls begin promptly and spend most of their time waiting independently, the elapsed time may approach 120 milliseconds. Contention for a connection pool, executor load or a lengthy poll of one branch may increase that time. The branches are concurrent without constituting independently scheduled tasks capable of parallel execution within the one task. The question-mark operators in this example execute after both branches finish. The `try_join!` combinator has different early-return and cancellation consequences, discussed in [chapter 11](#chapter-11).

Spawning creates a separately scheduled task:

```rust,ignore
let event_task = tokio::spawn(load_event_owned(event_id));
let user = load_user(user_id).await?;
let event = event_task.await??;
```

The snippets are schematic, since identifiers, argument types, error conversions and functions depend upon the application. The two question-mark operators represent distinct failure layers. Joining the spawned task may fail, and the operation within it may itself return an application error. The caller's error type must accommodate both or provide explicit conversions.

Spawning alters the ownership and lifecycle of the computation. If the user lookup fails at the question-mark operator, the join handle is dropped before it is awaited. Tokio then detaches the task, which may continue the event lookup. This behaviour may be intentional, but it differs from the lifetime of branches retained within the parent future. The spawning interface also requires the future and its output to satisfy the relevant `Send` and `'static` bounds. The latter excludes short-lived borrowed references without requiring the data to exist indefinitely. An `async move` block transfers its captures, including any references whose referents may still have limited lifetimes.

The [Tokio cancellation lab](../T76-rust-backend/examples/tokio-cancellation/README.md) illustrates these task-ownership distinctions with runnable tests; it does not model remote side effects.

#### When a worker cannot make room

Consider an async handler that calls a synchronous library:

```rust,ignore
async fn render_preview(input: PreviewInput) -> Preview {
    let image = expensive_synchronous_render(input);
    store_preview(image).await
}
```

Although the function is asynchronous, the rendering call executes synchronously when the task is polled. Until the call returns, the worker cannot poll another task on that thread. If sufficient workers are occupied, timers and unrelated network tasks may be delayed. Blocking disk or network operations can produce the same result.

The `spawn_blocking` operation transfers blocking work to Tokio's blocking pool. It neither makes the computation nonblocking nor renders a running blocking function safely preemptible. The pool may grow to its configured limit and queue further work, so CPU-intensive jobs still require explicit concurrency control. Bounded admission or a separate compute pool may prevent rendering from consuming every core. [Tokio's blocking-task documentation](https://docs.rs/tokio/latest/tokio/task/fn.spawn_blocking.html) describes the interface.

A further case arises when a task continues to make progress without reaching a pending await. A large in-memory loop may remain within a single poll. Occasional yields may improve responsiveness, although their appropriate frequency depends upon the work and runtime. Measuring CPU use and bounding admitted work remain necessary, since the async keyword imposes no preemption.

#### Diagnosing the timeline rather than guessing

Suppose that clients report one-second request latency while a database dashboard reports median query execution of 20 milliseconds. The observation leaves open several sources of delay. A request might spend 700 milliseconds awaiting a connection, incur delay in the driver or await another opportunity for its task to be polled.

The intervals from request start through admission, pool acquisition, query execution and response completion should be measured separately. Measurements must concern the same population and include errors and timeouts, since successful queries alone may exclude requests that expired before reaching the database. A trace connects events in one request, while a histogram describes their distribution across requests. Neither a low average nor one healthy trace establishes the condition of the latency tail.

A practical investigation compares competing explanations. Growth in queue and pool waits alongside stable query execution makes scarce admission or connections plausible contributors. Saturated CPU together with long stretches of synchronous computation makes executor starvation plausible. The observations guide further measurement without independently establishing the root cause. [Chapter 10](#chapter-10) develops the queueing question as an explicit design problem.

#### References and limits

The [Tokio spawning tutorial](https://tokio.rs/tokio/tutorial/spawning) explains task bounds, and the [`join!` documentation](https://docs.rs/tokio/latest/tokio/macro.join.html) distinguishes concurrent branches in one task from separately spawned tasks. The examples above illustrate control flow; they omit a particular HTTP framework and database driver, and their numeric durations are hypothetical.

#### Analytical synthesis

The distinction between readiness and execution accounts for delays that are invisible in a database's query duration. A task may become eligible to run before a worker is available to poll it. Separate measurements of admission, I/O and scheduling are consequently required to locate the interval in question.

---

**[← Previous](#chapter-08) · [Index](#reading-index) · [Next →](#chapter-10)**

**[Back to volume contents](#volume-contents)**

---

## Chapter 10

**[Rust backend architecture · Formal academic edition](#reading-index) / 10 · Bounded concurrency and overload / Entry 11 of 26**

**[← Previous](#chapter-09) · [Index](#reading-index) · [Next →](#chapter-11)**

---

### 10 · Bounded concurrency and overload

A service that is correct for an isolated request may fail under an excessive concurrence of requests. The database may have a fixed connection limit, memory may fill with waiting tasks, or requests may expire after doing expensive work whose results nobody can use. These are not separate from architecture: a useful service contract needs to describe what happens when demand exceeds capacity.

The purpose of bounded concurrency is to make resource consumption and waiting behaviour deliberate. An early rejection that communicates an appropriate retry policy may serve a client better than admission to a queue from which the deadline cannot be met.

#### Concurrency, throughput and waiting

**Concurrency** measures the number of operations in progress, **throughput** the rate of completion, and **latency** the elapsed time for an individual operation, including waiting and execution. A throughput of 80 requests per second describes a rate of completion, whereas the latency of one request may be measured in milliseconds. Increasing concurrency can raise throughput while resources were underused, but it can also increase waiting and contention after a bottleneck is saturated.

Suppose that a reservation service has ten database connections and that each transaction occupies one for an average of 100 milliseconds. In an idealized steady state, ten independent connections each completing ten transactions per second suggest an upper bound of approximately 100 completions per second. Database CPU, locks, network delay, variation in transaction duration, other database users and pool overhead may all reduce actual capacity. The arithmetic establishes no measured capacity and provides no additional connections merely because 2,000 transactions are started.

If requests arrive at 120 per second and sustainable completions are limited to 100, the backlog grows by approximately 20 requests per second until conditions change. A finite queue fills, whereas an unbounded queue eventually encounters some other resource limit. Bursts may be absorbed for a time, but an indefinitely positive imbalance cannot be accommodated by queueing alone.

Little's Law relates long-run averages in a stable system. With consistent populations and boundaries, the average number of items in the system `L` equals the arrival rate `λ` multiplied by the average time in the system `W`. At 80 completions per second and 0.2 seconds in the system, the average population is approximately 16. This relation neither specifies an exact semaphore size nor predicts a percentile. Its steady-state assumptions may fail during rapidly growing overload.

#### The hidden queue in a task-per-request design

An HTTP server may schedule a task for each accepted request. If each task immediately waits for a connection, the pool bounds active database use while leaving a much larger population waiting for a slot. Each waiting task may retain a request body, captured data, tracing context and timers. The pool's bound consequently leaves open the amount of memory consumed before a connection is acquired.

The sequence may be distinguished into four stages.

1. Accept a request and read some input.
2. Obtain permission to begin the expensive operation.
3. Acquire a database connection and execute the transaction.
4. Return a response and release the resources.

Each stage may have its own queue, limit and deadline. If a large request body has already been buffered before admission, a semaphore around the database operation cannot prevent that earlier consumption of memory. Body-size limits, connection limits and database permits govern different boundaries.

#### Permits express a concurrency limit

A semaphore maintains a finite supply of permits. An operation acquires a permit before entering the protected region and releases it upon departure. In Tokio the permit guard releases its permit when dropped, so ordinary scope exit also covers early returns and error propagation.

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

The `try_acquire` operation does not wait for a permit. The example therefore rejects work immediately when permits are unavailable. A production handler needs a defined protocol response for `Overloaded` and may need to distinguish unavailability from a closed semaphore. The intended scope of the permit also matters. Holding it during response formatting may reduce database concurrency unnecessarily, whereas releasing it before the protected work has ended defeats the bound.

An asynchronous acquisition may instead await a permit. Brief queueing can improve utilization during a short burst, although the population of waiting tasks may itself grow without bound. Admission consequently needs a deadline and a separate limit on waiting requests, or an explicitly bounded queue. Cancellation should release resources owned by the waiter. [Tokio's `Semaphore` documentation](https://docs.rs/tokio/latest/tokio/sync/struct.Semaphore.html) specifies permit and queueing behaviour.

#### A queue needs a policy, not just a size

Consider a service with 20 permits for expensive operations and room for 40 additional requests. Suppose that a request has 500 milliseconds from arrival to response. A queue wait of 480 milliseconds leaves only 20 for the transaction and response. Further execution may add load with little prospect of meeting the contract.

One policy rejects requests at a full queue; another permits waiting only while a useful portion of the deadline remains. A third separates quick reads from expensive exports, preventing an export batch from occupying every reservation slot. Immediate rejection favours low latency for admitted work, whereas some queueing may absorb a brief burst. The appropriate limit must be measured under representative load and reconsidered as the workload or infrastructure changes.

A finite queue does not in itself establish fairness among tenants. FIFO ordering protects earlier arrivals but may allow one tenant's burst to delay others. Per-tenant limits or separate capacity pools can improve isolation at the cost of tuning and potentially unused capacity. Priority policies must specify the treatment of starvation and which work may preempt other work.

#### Timeouts do not erase the work

Suppose that a handler waits 300 milliseconds for a permit, starts a transaction and times out after a further 200 milliseconds. If the transaction has reached the database, the driver's cancellation and connection behaviour must be understood. If an independently spawned task owns the work, dropping the wait may leave the task running. The permit must remain with the work until the protected operation ends.

The ownership of the permit is thus part of the resource bound. A permit held by the task normally remains occupied throughout the task's lifetime. Where work is transferred to an external system, a local permit alone cannot establish that the remote operation has stopped. Uncertain effects still require recovery and reconciliation. [Chapter 11](#chapter-11) examines the corresponding lifetimes during shutdown.

#### Retries can feed the queue

Assume that 100 initial requests arrive per second and that one quarter time out. If each timed-out caller immediately retries once, offered load may rise to 125 attempts per second, although the number of logical user operations remains 100. Further failures may induce further retries. Counting attempts without distinguishing logical operations obscures the amplification.

A retry policy requires a limit, a shared deadline and an operation that can safely be repeated. Backoff and jitter distribute attempts over time without increasing capacity. Clients require a documented response to rejection and should avoid synchronized retries. For writes, safety depends upon an actual idempotency protocol.

#### Measuring and setting a limit

The selection of a limit begins with identification of the scarce resource and its owner. The resource may consist of database connections, CPU time, a partner's quota, memory or a combination of these. Arrival and completion rates, queue depth and age, active permits, rejections, timeouts and resource use should be measured. Latencies should be examined as distributions, since averages can conceal a small population of long waits.

Representative controlled loads should preserve the significant properties of production traffic, including endpoint mix, payload sizes, dependency latency, timeouts, retries and contention. Offered load can then be increased gradually while throughput, tail latency and failures are observed. A limit below the unstable region may provide headroom, although its value is workload-specific. Changes in hardware, queries, deployment size or traffic warrant renewed measurement.

A process-local limit must be interpreted at deployment scale. Ten permits on each of eight instances allow up to 80 concurrent operations, before other database clients are counted. Increasing the frontend instance count may therefore aggravate a shared database's resource pressure. A global limit, in turn, introduces a dependency whose failure policy must be specified.

The design is successful when it protects the constrained resource, preserves useful work under bursts and makes overload visible. It cannot promise capacity that does not exist. The [Tokio channels tutorial](https://tokio.rs/tokio/tutorial/channels) provides one building block for message-based coordination; its queue capacity and the application's admission policy still need to be chosen deliberately.

#### Analytical synthesis

A concurrency bound has meaning only with respect to the resource and lifetime it governs. A permit released when a caller abandons its wait may cease to constrain work that continues independently. The admission policy must therefore follow the actual ownership of the protected operation.

---

**[← Previous](#chapter-09) · [Index](#reading-index) · [Next →](#chapter-11)**

**[Back to volume contents](#volume-contents)**

---

## Chapter 11

**[Rust backend architecture · Formal academic edition](#reading-index) / 11 · Cancellation, task ownership and shutdown / Entry 12 of 26**

**[← Previous](#chapter-10) · [Index](#reading-index) · [Next →](#chapter-12)**

---

### 11 · Cancellation, task ownership and shutdown

The disappearance of a request may leave useful work in progress or may follow an effect that has already occurred. A server may likewise receive a shutdown signal while requests, database writes and background jobs remain active. A robust design distinguishes the caller's continued interest, the execution of local work and the possible outcome of a remote operation.

These distinctions extend the account in [chapter 03](#chapter-03). The following control flows trace ownership through concrete cases before developing a shutdown procedure for the reservation service. Where Tokio is named, the guarantees are those of that runtime. Other libraries may differ.

#### Cancellation is a change in who drives a future

A common means of cancelling an ordinary Rust future consists in ceasing to poll it and dropping it. The compiler-generated future stores values required across suspension points, and dropping it releases the values it owns. A guard may release a lock or permit, while a connection object may close or return resources according to its implementation. No general guarantee makes the external effects of an arbitrary future reversible upon its destruction.

Suppose that a future has transmitted a complete request and is awaiting the remote response. Dropping the future may terminate the local wait and run local destructors. The remote service may still be executing the request, may have committed it or may never have received it. The protocol must supply evidence to distinguish these outcomes. A client timeout establishes only that the client's wait has ended.

An enclosing future drops the child futures it owns directly. A separately spawned task has a runtime-managed lifecycle and need not terminate when its former caller is dropped. In Tokio, dropping a `JoinHandle` detaches the task. Calling `abort` requests cancellation of an async task, while awaiting the handle permits observation of termination. A running `spawn_blocking` closure generally cannot be aborted. The particular API's documented exceptions and shutdown behaviour remain relevant.

#### Trace a timeout through a write

A client may request the reservation of seat A7 under key `K`. The service sends an insert transaction to the database, then its request deadline expires. There are several materially different timelines:

| Point reached when the caller stops waiting | Possible durable outcome | Next step |
| --- | --- | --- |
| The operation has not sent its write | No write from that operation has reached the database | A retry may proceed, subject to the contract. |
| The database received work, but commit status is unknown to the caller | It may later commit or roll back | Resolve using the same idempotency key and the durable result; do not assume failure. |
| Reservation and idempotency result committed together | The reservation exists even if the response was lost | A matching retry returns the stored result. |
| The transaction rolled back | Neither change took effect, under the stated atomic transaction design | A retry may attempt the operation again. |

The row in which the database has received the work but the commit status is unknown presents the central difficulty. A retry-safe implementation requires a scoped key, uniqueness within that scope, rejection of a different logical request under the same key and a result committed atomically with the local effect. An expired record may no longer identify an old retry. Where a second external provider is involved, the local transaction cannot atomically cover its action. The provider's documented idempotency or a reconciliation process is required, with the remaining uncertainty stated explicitly.

#### `select!` and partially completed operations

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

#### Design a graceful shutdown in phases

Graceful shutdown consists of an ordered protocol rather than the instantaneous termination of all activity. Consider the replacement of one server instance while other instances continue serving traffic. The following sequence distinguishes admission, notification, draining, escalation and resource release.

1. **Stop admission.** Mark the instance unready according to the deployment environment, and stop accepting new work after allowing for the actual load balancer's propagation behavior. Readiness is a routing signal, not proof that traffic has already stopped.
2. **Notify owned tasks.** Send a cancellation signal to request-independent loops and task groups that are designed to cooperate. Closing a channel may also indicate that no more work will arrive.
3. **Drain within a deadline.** Await tracked in-flight requests and background work for a bounded interval. Decide which operations should finish, which may stop at safe boundaries, and how remaining time is shared.
4. **Escalate and report.** Request cancellation of remaining abortable async tasks, await their termination where practical, and report work that could not be confirmed stopped. A blocking closure already running or a remote operation may continue beyond the local request's lifetime.
5. **Release process resources.** Close listeners and pools according to the libraries' documented behavior, flush necessary telemetry within a bounded time, and exit. Durable recovery after a crash must not depend solely on this orderly path.

The deployment system may terminate a process abruptly or before the drain interval has elapsed. Durable queues, transactions and idempotency records must therefore preserve correctness across process loss. Graceful shutdown improves the usual path without replacing crash recovery. Other replicas can accept new work only insofar as routing and shared capacity permit.

The [Tokio cancellation lab](../T76-rust-backend/examples/tokio-cancellation/README.md) includes tests that close admission and wait for a controlled in-flight job and buffered jobs. A separate loopback TCP case also tests a drain deadline followed by abort. It does not establish cancellation of remote side effects.

#### A task ownership table

A small service benefits from writing down who tracks each task and how it stops:

| Work | Owner and normal completion | Shutdown decision |
| --- | --- | --- |
| HTTP request | Server/request scope; response or error ends it | Stop new admission, then drain within the request and server deadlines. |
| Reservation transaction | Request or explicitly tracked worker owns it | Wait or cancel locally according to driver guarantees; recover unknown commit outcomes by key. |
| Cache refresh loop | Application task group owns its handle | Notify it to stop, let an in-progress refresh reach a defined boundary, then join. |
| CPU-heavy blocking job | A bounded blocking worker owns the closure | Stop admitting new jobs; a running closure needs cooperative stop checks if it must end early. |
| Durable external job | Queue/worker protocol, not only an in-memory handle | Acknowledge only according to the queue contract; use leases or recovery and tolerate redelivery where applicable. |

The table makes the assignment of responsibility visible without requiring a particular task-tracking library. A component lacking both a task handle and durable job state cannot reliably report that work has finished. Deliberately detached work can be acceptable where loss or delayed completion is explicitly permitted and resource use is bounded.

#### Cancellation-safe state transitions

The analysis of cancellation can begin with the durable states of a logical reservation. A design may use `absent` and `completed`, or may also persist `in_progress` with a recovery rule. The transaction boundary determines which transitions survive interruption. If the key and reservation share a transaction, an abort rolls back both. An independently committed in-progress record may remain after a crash and require an owner, lease or recovery rule together with reconciliation of the provider's outcome.

The placement of operations within one async function does not make their sequence atomic. An await may suspend execution, a process may crash and a remote system may receive a request independently. Durable atomicity is supplied by the storage or protocol boundary. A compensating action is a further operation that may itself fail and therefore does not constitute a distributed rollback.

#### Observe shutdown without inventing certainty

The shutdown record should distinguish cessation of admission, the number and duration of draining tasks and the work remaining at the deadline. A returned error, a request for cancellation and observed termination are different events. Logs should identify the task or operation class and its outcome without disclosing authentication material or raw personal request bodies.

An integration test may hold a transaction before commit, signal shutdown and subsequently allow the transaction to continue or roll back. The test can then inspect the reported task state and committed data. A separate timeout case can establish that the server ceases waiting, while the remote outcome still requires the recovery mechanism described above.

The [Tokio graceful shutdown guide](https://tokio.rs/tokio/topics/shutdown) covers notification and task tracking. The [`JoinHandle` reference](https://docs.rs/tokio/latest/tokio/task/struct.JoinHandle.html) describes detachment and abort behavior, and the [`CancellationToken` reference](https://docs.rs/tokio-util/latest/tokio_util/sync/struct.CancellationToken.html) describes one cooperative notification mechanism. These are building blocks; the application's effect boundaries and recovery policy remain its own responsibility.

#### Analytical synthesis

The lifetime of a caller's interest, that of a local task and that of a remote operation may differ substantially. An orderly shutdown should specify which of these lifetimes it can observe and which outcomes require durable reconciliation. A signal requesting cancellation is insufficient evidence of termination.

---

**[← Previous](#chapter-10) · [Index](#reading-index) · [Next →](#chapter-12)**

**[Back to volume contents](#volume-contents)**

---

## Chapter 12

**[Rust backend architecture · Formal academic edition](#reading-index) / 12 · Reproducible builds and trustworthy tests / Entry 13 of 26**

**[← Previous](#chapter-11) · [Index](#reading-index) · [Next →](#chapter-13)**

---

### 12 · Reproducible builds and trustworthy tests

A successful test run records an observation under a particular set of inputs, tools and environmental conditions. It does not by itself establish that a colleague can reproduce the run, that a container uses the same dependencies, or that a production database behaves like a mock. To make delivery reliable, a team needs to know what it built, how it tested it, and which assumptions its evidence actually covers.

This chapter develops the delivery material introduced in [chapter 07](#chapter-07). A change to the reservation service may be traced from dependency selection through a concurrent integration test and a CI report. The purpose is to identify the boundaries at which apparently identical runs can diverge.

#### What a lockfile does—and does not do

A Cargo manifest states package metadata and dependency requirements, whereas the lockfile records the dependency resolution selected for the workspace. The lockfile records concrete versions and relevant source information. Committing `Cargo.lock` for an application lets later builds use that resolution rather than freely selecting a different compatible set on every run. For a library, the policy may differ because downstream users resolve the library within their own dependency graph; the lockfile used for a library's own CI does not force downstream applications to use it.

In CI, `cargo build --locked` asks Cargo to fail if it would need to update the lockfile. Similarly, `cargo test --locked` checks tests against the existing resolution. This makes an uncommitted dependency change visible. It does not prevent Cargo from accessing the network when required packages are absent from its cache. `--offline` restricts network access but depends on the available local cache; `--frozen` combines the locked and offline constraints. See the [Cargo command documentation](https://doc.rust-lang.org/cargo/commands/cargo-build.html) for the exact flags.

The lockfile is only one part of the build input. Rust toolchain version, target triple, enabled features, build profile, environment variables, native libraries, linker, system headers and build-script inputs can all matter. A dependency may run a build script that reads an external tool or file. A pinned dependency graph therefore improves repeatability but does not alone prove bit-for-bit reproducibility. Even if two binaries are byte-identical, that fact says nothing by itself about whether the program implements the intended requirements.

A practical record for the reservation service might include the source commit, lockfile revision, `rustc` and Cargo versions, target, features, test command and database version. If a build uses a container image, identify it by an immutable digest when the deployment process supports that. Record relevant configuration without printing credentials. When a result changes, this record gives investigators a starting point for distinguishing changed source from changed environment.

#### Workspaces, boundaries and feature selection

A workspace may comprise several related packages, including an API binary, a domain component and a database adapter. Cargo workspaces share a lockfile and, by default, a target directory. The workspace root is also where Cargo recognizes workspace-level profile settings. This organization helps coordinate builds, but a workspace is not itself an architectural boundary: the dependency directions between packages still determine whether transport types leak into the domain or whether a storage adapter can be replaced.

Commands should state what they cover. `cargo test -p domain` exercises one package; `cargo test --workspace` selects the workspace members, subject to Cargo's target and feature behavior. A team may also need targeted commands for integration tests that require external services or nondefault features. Feature combinations matter: a successful build with a feature disabled does not demonstrate that code behind the feature compiles. Testing every combination may be impractical, so record the supported combinations and choose checks according to their risk.

Build profiles are another input. Development and release profiles can differ in optimization, debug information and other settings. Timing a debug build and calling it a release performance result is misleading. Conversely, running only optimized binaries can make some debugging harder. The [Cargo workspace reference](https://doc.rust-lang.org/cargo/reference/workspaces.html) and [profile reference](https://doc.rust-lang.org/cargo/reference/profiles.html) describe Cargo's rules; the service's own documentation should describe its chosen matrix.

#### Different tests answer different questions

Consider the rule “at most one reservation exists for a given event and seat.” Several layers can contribute evidence:

| Check | What it can reveal | What it does not establish alone |
| --- | --- | --- |
| Unit test of domain validation | Whether a function rejects malformed identifiers or impossible local values | Whether concurrent database transactions preserve uniqueness |
| Adapter test using a real database | Whether the adapter and schema interact as expected in that database environment | Behavior under every deployment topology or database version |
| API integration test | Whether request parsing, authentication policy, application logic and persistence cooperate in a configured stack | Every failure mode of production networking or external providers |
| Controlled concurrency test | Whether a specified interleaving and invariant hold in the tested setup | Proof for all possible schedules |
| Load test | How the system behaved under the measured workload and environment | Future capacity under a different workload, or complete functional correctness |

A mock can be valuable when it makes a domain rule fast and deterministic. It is weaker evidence for SQL syntax, transaction isolation, unique constraints and real driver behavior. Conversely, putting every check through a database makes feedback slower and can make simple logic failures difficult to localize. The useful question is what boundary the test exercises and what behavior it substitutes.

#### Work through the two-request race

Suppose that the actual database schema contains a unique constraint upon `(event_id, seat_id)`. Two independently authenticated clients attempt to reserve the same available seat. They use distinct idempotency keys because these are distinct logical requests. A meaningful integration test creates an isolated database state with the event and seat available, then launches both requests with separate connections or clients. A synchronization barrier can align them near a chosen point, but it does not guarantee every possible internal database interleaving.

After both requests complete, inspect both externally visible outcomes and durable state. Under a contract that returns success to the winner and a documented conflict to the loser, one successful result and one conflict are expected; the database must contain exactly one reservation for that seat. If an unexpected timeout or internal error occurs, the test should report it rather than silently counting it as the expected conflict. A separate retry test uses the *same* idempotency key and matching input, checks that the recorded result is returned, and verifies that only one effect exists. A third case reuses that key with different input and verifies the specified rejection.

These tests need careful setup. Shared fixed IDs can collide when tests run in parallel. Give each test an isolated database, schema or namespace as appropriate, and ensure the connection and migration strategy supports that isolation. Use bounded waits so a broken test eventually fails with useful diagnostics instead of hanging indefinitely. Cleanup should not erase evidence before a failure report captures it. A transaction wrapped around the test may be convenient, but a second connection cannot necessarily observe uncommitted setup inside that transaction; choose the isolation method with the test's visibility requirements in mind.

#### Failure injection at a known boundary

The examination of a lost response requires the first operation to commit before the response is deliberately withheld. Retry with the same key, observe the returned outcome and inspect the persisted records. The test must know that the first commit occurred; otherwise a passing retry could merely be the first successful attempt.

A different test interrupts the operation *before* commit and checks that a retry can produce the intended result. A third can simulate the application losing access to the database after sending a commit request; the outcome may be uncertain, so the test should exercise recovery rather than assume rollback. Failure hooks themselves change execution, so document where they act and avoid generalizing a simulated boundary to every network or database failure.

Timing-based tests are fragile when they rely only on sleeps. A slow CI machine may miss an assumed window, and a fast machine may complete before the failure is injected. Prefer an observable event, barrier or controllable fake at the boundary being tested, with a timeout to detect a stuck run. When testing actual driver or database semantics, preserve the real component at that boundary instead of replacing it with a mock that already encodes the desired answer.

#### CI results as evidence

A well-defined CI job records the source revision and executes a specified sequence of preparation, build and verification steps. A database-backed test's result depends on the database version and configuration used by the job; record those alongside the result. Tests that require secrets or external accounts should make those dependencies explicit without exposing the values.

Separate a test failure from an infrastructure failure. If a container fails to start, the test may not have run at all. If the test runs and observes two committed reservations, that is evidence of an invariant violation in the tested configuration. If a timeout occurs, inspect whether it happened while waiting for infrastructure, at a test barrier, or in the service. A green build also needs interpretation: skipped integration tests and unsupported configurations remain unverified.

For performance changes, compare a baseline and candidate using the same documented workload and environment where possible. Report sample size, warm-up, concurrency, duration, throughput, error rate and latency distribution. A faster result achieved by rejecting more requests is not directly comparable unless the error tradeoff is part of the decision. Repeat measurements enough to understand variability; a single run may reflect noise, caching or competing load.

#### A useful reproducibility handoff

A reproducibility handoff should enable a colleague to identify the revision, toolchain, dependencies, commands, services, fixtures and observed result. They should also see what was *not* tested. Those details turn “it works on my machine” into a claim someone else can investigate.

No checklist removes the need for judgment. A real database integration test can validate the configured database behavior while leaving failover untested; a recorded toolchain can enable a repeatable run without proving reproducible binary bytes. The [Cargo lockfile guide](https://doc.rust-lang.org/cargo/guide/cargo-toml-vs-cargo-lock.html) explains the manifest/lockfile distinction, and the [Cargo test documentation](https://doc.rust-lang.org/cargo/commands/cargo-test.html) describes what its command selects.

#### Analytical synthesis

The lockfile fixes a dependency resolution, while a reproducible observation additionally depends upon the toolchain, configuration, fixtures and execution conditions. A CI result should identify the claim supported by its tests and the boundaries that remain unexamined.

---

**[← Previous](#chapter-11) · [Index](#reading-index) · [Next →](#chapter-13)**

**[Back to volume contents](#volume-contents)**

---

## Chapter 13

**[Rust backend architecture · Formal academic edition](#reading-index) / 13 · Ownership, lifetimes and domain models / Entry 14 of 26**

**[← Previous](#chapter-12) · [Index](#reading-index) · [Next →](#chapter-14)**

---

### 13 · Ownership, lifetimes and domain models

The transfer of a value between bindings ordinarily entails a transfer of ownership. The server receives bytes in a buffer; a parser interprets them; the domain operation may outlive the parsing step; and a storage adapter may need values long enough to send a query. Rust makes these lifetimes explicit enough that a service can avoid accidental use-after-free, but the compiler does not decide which layer ought to own business rules.

This chapter moves from a single value to a service boundary. It complements [chapter 04](#chapter-04): first we trace ownership through a request, then we consider how to encode an invariant and what an abstraction must promise its callers.

#### Moving a value is a transfer of responsibility

Consider a request parser that produces a `String` containing a seat identifier. A `String` owns its growable UTF-8 buffer. Assigning that value to another binding normally moves ownership: after the move, the original binding can no longer be used. A clone made before the move provides a separate owned value. The buffer does not need to be copied merely because ownership moved; the `String` value that owns it is transferred. A `clone()` of a `String`, by contrast, creates a separate owned string with a copy of its contents.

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

Within a single request handler, fields may be borrowed from a temporary JSON buffer to avoid unnecessary allocation. But a background operation that may continue after the handler returns cannot safely borrow a buffer that the handler will drop. The service can instead move an owned request into that operation, or put genuinely shared long-lived data behind an appropriate owner such as `Arc`. The choice should follow the required lifetime; cloning everything can conceal an unclear ownership model and add unnecessary allocations, while borrowing everywhere can make an API impossible to use beyond its caller's scope.

A lifetime annotation describes a relationship; it does not extend the lifetime of a value. For example, a function returning a slice from its input can say that its output is valid no longer than that input. Returning a reference to a local `String` is invalid because the local owner is dropped at return. In an asynchronous function the returned future can hold borrowed inputs across suspension. That is fine while the owner stays alive, but it may not meet the bounds of a separately spawned Tokio task. Chapter 09 explains why moving a reference into `async move` does not make the referred-to value owned.

The use of `Arc` does not in itself provide either a deep copy or mutable access. Cloning an `Arc<T>` adds a shared owner of the same allocation. The contained type must have the necessary thread-safety properties for its intended use. Mutating shared state requires an appropriate synchronization or interior-mutability strategy; the best strategy can instead be to avoid shared mutable state altogether.

#### Construct valid domain values

A raw string admits empty, excessively long and otherwise invalid seat labels. A domain type can put validation at construction:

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

One possible direction of dependency places the application and domain between transport and persistence adaptation. The HTTP layer converts request data into a domain command, the application operation coordinates its dependencies, and the adapter translates database details into the operation's interface. A port may be a Rust trait or a concrete API; a trait is useful when it represents a meaningful variation, not simply because a design diagram has boxes.

Suppose that a storage interface promises `reserve(event, seat)` returns either a reservation or `AlreadyReserved`. Its implementation must define which uniqueness violation maps to that domain error. A violation of a different constraint, or a connection failure, cannot safely be rewritten as “seat already reserved.” The interface also needs to document transaction, timeout and retry assumptions. An abstraction that hides these facts can make a call site look simpler while making correctness harder to reason about.

Separate input shape from trust. JSON deserialization can tell you that a field is a string, not that the caller can act for an account. Authentication establishes a principal through a chosen mechanism; authorization decides whether that principal can perform this operation on this resource. These checks need a clear owner and must be enforced on every relevant path, including non-HTTP callers.

The [reservation lab](../T76-rust-backend/examples/reservation-lab/README.md) provides a complete program with this ownership pattern and a local concurrency check. Its in-memory book is intentionally not durable.

#### Follow the public API through the lab

The file `src/lib.rs` in the reservation lab defines `SeatLabel`, `ReservationBook` and `ReserveError`. The label's inner string is private. A caller uses `SeatLabel::parse` to obtain a valid value, then passes ownership of that value to `reserve`. The book retains a clone in its map and returns an owned reservation. This keeps the returned result independent of the mutex guard, at the cost of copying the label's string.

The `worker` module owns a different boundary. Its command channel transfers a command to a worker thread, and a reply channel carries the result back. Moving the command into the channel allows the sender's local input to go out of scope. The response can outlive the lock guard used by the book. The module still depends on the library's public types, so changes to those types can affect the worker.

A caller that needs to inspect a label without retaining it can borrow `&str`. A caller that needs to queue an operation after the current stack frame ends needs an owner or another lifetime arrangement that keeps the data valid. Choosing a borrowed return value from inside a locked map would tie access to the guard's lifetime. Returning an owned snapshot avoids keeping the lock held by the caller, while the snapshot can become stale after the lock is released.

#### Reviewing unsafe assumptions and costs

Memory-safety guarantees in safe Rust do not establish the freshness of snapshots, the validity of authorization or the presence of a database constraint. `unsafe` code adds a narrower obligation: each unsafe block and API must uphold the invariants required by the operations and any unsafe trait implementations. A comment saying “safe because it works” is not enough; it should explain ownership, aliasing, lifetimes, initialization and thread access as relevant. Avoid creating a broad unsafe abstraction when a safe library already supplies the operation. Use the [Rustonomicon](https://doc.rust-lang.org/nomicon/) as background, not as a substitute for reviewing the particular invariants.

An allocation tradeoff is also a measurement question. Borrowing a request body can save a copy but retain a large buffer while one tiny field remains in use. Copying the field can let the buffer be freed earlier. An `Arc` avoids copying the allocation but adds shared ownership and can keep data alive longer than expected. Measure allocations and peak retained memory on representative inputs before treating “zero copy” as automatically cheaper.

The [Rust Book's ownership chapters](https://doc.rust-lang.org/book/ch04-00-understanding-ownership.html) and [lifetime chapter](https://doc.rust-lang.org/book/ch10-03-lifetime-syntax.html) give the language rules behind these examples. The verification record distinguishes compiled lab code from uncompiled chapter snippets; the example's simple validation is educational, not a security policy.

#### Analytical synthesis

Ownership determines which value remains available after a transfer, and borrowing determines the period over which a reference may be used. The validity of a seat label is a further property that the domain type must enforce. Keeping these propositions distinct permits the interface to express each obligation precisely.

---

**[← Previous](#chapter-12) · [Index](#reading-index) · [Next →](#chapter-14)**

**[Back to volume contents](#volume-contents)**

---

## Chapter 14

**[Rust backend architecture · Formal academic edition](#reading-index) / 14 · Typed errors across service boundaries / Entry 15 of 26**

**[← Previous](#chapter-13) · [Index](#reading-index) · [Next →](#chapter-15)**

---

### 14 · Typed errors across service boundaries

The value of a failure report to its caller depends upon the decision the caller can make in consequence of it. “Something went wrong” might require a retry, a corrected request, a conflict response or an alert. A raw database error may contain more detail than a client should see. Error design connects those two facts: retain enough information internally to diagnose the failure, and expose a stable contract appropriate to the layer receiving it.

#### Expected outcomes and exceptional failures

Rust distinguishes a successful value from an error by means of `Result<T, E>`. `Option<T>` says a value may be absent without explaining why. Which one to use follows the interface's meaning. Looking up a reservation that may not exist might return `Result<Option<Reservation>, StoreError>`: the database operation can fail, and a successful lookup can find no row. A booking operation might instead treat a missing event as a domain-level failure because that operation cannot proceed.

Not every negative outcome is an infrastructure fault. “Seat already reserved” can be an expected contention result. A malformed seat label is a validation failure. An unavailable database prevents determining the answer. Collapsing all three into one error forces clients and operators to guess; treating every one as a panic can unnecessarily terminate a task or process.

A panic indicates an unrecoverable failure in the current execution context; depending on the build and runtime it may unwind or abort. Libraries should generally use typed errors for expected failures. Invariant violations may justify a panic in some contexts, but avoid using `unwrap` on untrusted input or ordinary network failures. Recovery after a panic is not a substitute for a correct process-level failure strategy.

#### Define a vocabulary at the right boundary

A reservation operation may distinguish `InvalidInput`, `EventNotFound`, `SeatTaken` and `StorageUnavailable`. These are conceptual categories; actual Rust enums may carry identifiers or sources where appropriate. The adapter translates a database-specific uniqueness violation into `SeatTaken` **only when it identifies the relevant seat constraint**. A unique violation on an unrelated internal identifier, a serialization failure and a broken connection are different events.

The translation point is an information boundary. If every database problem becomes `StorageUnavailable` without retaining a cause, a log may not distinguish a misconfigured schema from a temporary disconnect. On the other hand, returning the driver's complete error text to an HTTP client can reveal table names, SQL and potentially sensitive input. Keep a source chain or structured internal context for authorized diagnostics; return a deliberately designed public message and stable error code.

A versioned public API should not promise that every internal failure maps to a distinct user-facing code. A finite set of documented responses is easier for clients to handle. Log detail and client detail can evolve at different rates, provided the mapping remains consistent with the contract and privacy requirements.

#### Propagation and conversion

The `?` operator yields the contained value upon success and propagates an error upon failure. When error types differ, Rust's propagation machinery can use an applicable conversion, commonly provided with `From`. It does not magically infer which domain meaning should be assigned to every database error. An overly broad conversion may erase a distinction that a higher layer needs.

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

In this instance, both functions use the same error type, and the borrow ends after creating the owned output. In a service, `map_err` can add context or translate one error to another. Be precise about where a source is retained. A custom enum variant can contain a source error; the error's display text, debug representation and structured log fields should be chosen intentionally. Do not put credentials or complete request bodies into those fields.

#### Decide whether a retry is safe

The classification of an error does not by itself determine whether the operation may safely be retried. A transient connection error on an idempotent read may be retryable within the remaining deadline. A client-side timeout after sending a write has an uncertain outcome: retry only under a protocol that makes repeating the same logical operation safe. A validation error generally needs corrected input, and a deterministic seat conflict will not be fixed by immediately repeating the same request.

Transaction errors are also specific. PostgreSQL serialization failures require retrying the *whole transaction* from its beginning, including the reads that led to the decision, if retrying is appropriate. Retrying only the final statement can reuse a decision made under an invalidated snapshot. Cap retries, respect the operation deadline and avoid repeating external side effects that are not part of the database transaction. Deadlocks and ambiguous commits have their own handling requirements; classify based on the driver's reliable error metadata and the application's protocol rather than matching arbitrary human-readable messages.

#### Map an outcome to a transport contract

One possible mapping of reservation outcomes to HTTP responses is malformed input to `400`, unauthenticated access to `401` with the appropriate challenge, forbidden access to `403`, an unavailable event to `404`, a seat conflict to `409`, temporary overload to `503` and unexpected failure to `500`. These are choices to document in context, not a universal table. For example, an API may deliberately avoid revealing whether a protected resource exists. A server generating a `401` response must include an appropriate `WWW-Authenticate` challenge; the selected authentication scheme determines its contents.

The error body might contain a stable application code, a human-readable message and a support correlation ID. The message should not expose driver details. Do not assert that every `500` response is safe to retry or that every `409` is permanent. Clients need documented operation-specific semantics. [RFC 9110](https://www.rfc-editor.org/rfc/rfc9110.html) defines HTTP status semantics; the application defines its own error model within them.

#### Evidence from an error path

An increase in reported conflicts may be examined by comparing the client's response with the service's internal classification. The spike might reflect normal competition for a popular seat, a deployment that incorrectly maps unrelated database errors to conflict, or repeated retries using fresh keys. Useful diagnostics include the stable error category, the specific constraint identifier internally, operation and trace IDs, and aggregate counts. Check that identifiers do not become unbounded metric labels; a unique request ID belongs in a log or trace, not on every metric time series.

Test each mapping at its own layer. A unit test can check that a known domain error becomes the documented response. An adapter integration test can provoke the seat uniqueness violation and a distinct unrelated violation. A request-level test can confirm that the response does not contain raw SQL. These checks support a particular contract; they do not prove that every driver failure has been modeled.

See [The Rust Book on error handling](https://doc.rust-lang.org/book/ch09-00-error-handling.html), [`Result`](https://doc.rust-lang.org/std/result/), and [PostgreSQL serialization failure handling](https://www.postgresql.org/docs/current/mvcc-serialization-failure-handling.html). The next chapters follow the API and transaction guarantees that these error categories describe.

#### Analytical synthesis

An error category is valuable insofar as it supports a justified decision by the receiving layer. A conflict, a validation failure and an uncertain write may require different actions even where all three arise from a failed request. Internal diagnostic context should preserve the distinction without disclosing implementation details to the client.

---

**[← Previous](#chapter-13) · [Index](#reading-index) · [Next →](#chapter-15)**

**[Back to volume contents](#volume-contents)**

---

## Chapter 15

**[Rust backend architecture · Formal academic edition](#reading-index) / 15 · HTTP contracts, validation and retry semantics / Entry 16 of 26**

**[← Previous](#chapter-14) · [Index](#reading-index) · [Next →](#chapter-16)**

---

### 15 · HTTP contracts, validation and retry semantics

An HTTP contract specifies the observable behaviour of an operation under invalid input, concurrent requests and loss of a response. An endpoint path and a JSON example are a beginning, not the whole contract. For a reservation service, a caller needs to know which identity is acting, what constitutes the same logical request, what response means a seat was reserved, and how to recover from an uncertain outcome.

#### Follow a request across boundaries

The request `POST /events/42/reservations` provides a seat label and an idempotency key. Before the domain operation runs, the server needs limits on request body size and parsing work. It authenticates the caller under its chosen scheme, validates the input, and authorizes the caller for this event and operation. The exact ordering can depend on the framework and threat model, but none of those checks alone establishes availability. The storage layer must still protect the shared invariant when concurrent requests arrive.

The response should make successful creation distinguishable from rejected input, lack of authorization, a seat conflict, overload and an unexpected failure. It should document a machine-readable error code and any retry guidance. Authentication and authorization errors require care: `401` requires an applicable `WWW-Authenticate` challenge; whether a protected resource's existence is revealed is an application policy. The service should not return database exception text simply because it needs to explain an error.

A documented maximum request size applies at the point bytes enter the service. A validation function that checks the parsed string after a 500 MB body was buffered is too late to bound that memory use. Similar boundaries apply to nesting depth, decompression, query pagination and timeouts. Limits need an explicit response and should be consistent across proxies and application servers.

#### Safe and idempotent are distinct

HTTP designates a method as safe when its defined semantics are essentially read-only from the client's perspective. Incidental effects such as access logging can still occur. An idempotent method has the same intended effect when repeated as when performed once; the server may still log every request, and repeated responses need not be identical. `GET`, `HEAD`, `OPTIONS` and `TRACE` are defined as safe; safe methods, `PUT` and `DELETE` are defined as idempotent. These are method semantics, not proof that a particular implementation follows them.

For example, repeating `DELETE /reservations/9` can have the same intended final effect—reservation 9 absent—even if the first response is `204` and the next is `404`, if the API defines that behavior. In contrast, sending a fresh `POST` that creates a reservation twice can produce two effects unless the application has an additional retry-safety design. A client must not assume that a non-idempotent request is safe to retry merely because it received no response. RFC 9110 discusses automatic retries and the distinction between method semantics and implementation.

#### Idempotency keys are a protocol, not a header alone

In this example the key is scoped to the authenticated account and operation, and the representation of the request's meaning is recorded with its result. The representation needs a documented canonicalization: JSON whitespace and object-key order should not accidentally make semantically equivalent requests different if the contract says they are equivalent. Conversely, omitting a meaningful field can make genuinely different requests appear identical. If a digest is used as a compact representation, the service still needs a specified canonical form and an appropriate established implementation; the digest is not an authorization mechanism.

Consider these events:

1. Client C sends key K to reserve seat A7. The service atomically commits the reservation and its completed idempotency result in one local transaction.
2. The response is lost. C retries the **same logical request** with K. The service finds the completed result and returns the documented equivalent outcome, without creating another reservation.
3. C sends K with seat A8. The service detects the mismatch and rejects reuse; returning A7's success as if A8 were reserved would be incorrect.
4. Another account uses the same textual key K. Whether it is independent depends on the documented scope. A global lookup that ignores the account scope can return another user's result and create a data exposure.

Concurrent duplicate submissions need their own coordination. A unique constraint on the scoped key can establish a single durable owner, but the code must handle the loser of a concurrent insert, an in-progress owner and transaction failure. Whether a second request waits, receives an in-progress response or retries later is a contract choice. Define key retention: after expiration, the service may no longer recognize a very late retry. Effects outside the same transaction require their own provider protocol and reconciliation; a local table does not guarantee exactly-once external execution.

The [PostgreSQL transaction lab](../T76-rust-backend/examples/postgres-transactions/README.md) implements a small local `reserve_once` function and tests concurrent same-key replay and rollback. It does not implement an authenticated HTTP endpoint, canonicalize input or enforce a retention policy.

#### Versions and conditional updates

Two clients may read the same reservation, alter it independently and subsequently submit conflicting changes. A version column and an HTTP entity tag can express an optimistic concurrency precondition. For example, the client reads a representation with a strong ETag, then submits an update with `If-Match` containing the value it observed. If the selected representation no longer matches, the server normally rejects the conditional request with `412 Precondition Failed` rather than silently applying it to the newer state. RFC 9110 defines precondition evaluation and exceptions; an API must choose tags and evaluation consistently with the actual selected representation.

The database must enforce the check and update together. An `UPDATE ... WHERE id = ? AND version = ?` that increments the version can implement a compare-and-update pattern. Checking the version in one query and later updating without the predicate reintroduces a race. Zero updated rows can mean a stale version, a missing object, or an authorization condition depending on the query; the application should not guess without designing how it distinguishes them. A version-based ETag is valid only if it changes whenever the representation relevant to that validator changes; a timestamp with insufficient resolution may not be a safe substitute.

#### Pagination and changing data

An endpoint that returns a large collection of reservations requires both a limit and an ordering. Offset pagination is simple, but inserts or deletions between pages can cause duplicates or omissions as positions shift. A cursor based on a stable, unique ordering key can avoid some shifts; for a nonunique sort key, include a tie-breaker such as an ID. A cursor alone does not create a snapshot. If the contract promises a consistent point-in-time traversal, the storage and retention design must provide that guarantee, and long-lived database snapshots have operational costs.

A response should say whether the cursor expires, whether new items can appear during traversal, and which filters and sort order the cursor applies to. Treat opaque cursors as untrusted input: validate size and structure. If a cursor conveys authorization-relevant state, the server must still validate the caller's current permissions.

#### Evolution without accidental breakage

The addition of an optional response field may be compatible with clients that ignore unknown fields, while clients that reject them may fail. Removing a field, changing its meaning or turning an optional field into a required input can break existing integrations. Write down the supported compatibility policy and test actual representative consumers. Versioning a URL does not automatically make a semantic change safe; old behavior must remain available for the promised support period.

An API deployment should also account for mixed versions of servers and database schemas. A new server that writes a field the old server cannot interpret may fail during a rolling deployment or rollback. Chapter 17 develops expand-and-contract migration. The [HTTP semantics specification](https://www.rfc-editor.org/rfc/rfc9110.html) is the primary source for method, status and conditional request semantics; the rest of this chapter describes an example application contract, not guarantees provided automatically by HTTP.

#### Analytical synthesis

An HTTP contract comprises the observable consequences of repetition, competition and failure as well as the representation of a successful response. A conditional update concerns the version observed by the client, whereas an idempotency key concerns the identity of an operation. The two mechanisms may be required by the same endpoint.

---

**[← Previous](#chapter-14) · [Index](#reading-index) · [Next →](#chapter-16)**

**[Back to volume contents](#volume-contents)**

---

## Chapter 16

**[Rust backend architecture · Formal academic edition](#reading-index) / 16 · Transactions, isolation and concurrent invariants / Entry 17 of 26**

**[← Previous](#chapter-15) · [Index](#reading-index) · [Next →](#chapter-17)**

---

### 16 · Transactions, isolation and concurrent invariants

A transaction groups database operations into a unit of commitment or rollback. Atomicity is essential for a reservation and its idempotency result, but it alone does not make every decision based on concurrent reads correct. Isolation determines what transactions can observe and which concurrent executions the database permits. The correct design begins with the invariant and the database's actual semantics, not with the assumption that the word “transaction” removes races.

#### One seat, two writers

The invariant permits at most one committed reservation for a given event and seat. A PostgreSQL table can express this with a unique constraint on `(event_id, seat_id)`, assuming both columns have appropriate `NOT NULL` constraints. This null qualification matters: PostgreSQL's default unique semantics permit multiple null values unless configured otherwise. Identifier types, foreign keys and deletion behavior are additional schema decisions.

Suppose that transactions A and B both execute `SELECT` and observe that seat A7 has no reservation. If they then insert without a uniqueness constraint or other effective coordination, both can commit. Even if each transaction is atomic, the separate read-then-write sequence does not protect the invariant. With a unique constraint, the database coordinates conflicting inserts. Depending on timing, one may wait for the other transaction; after resolution, at most one conflicting row can commit. The application must still identify and handle the actual conflict.

![Two transactions observe a free seat; the unique constraint allows at most one conflicting reservation to commit.](../T76-rust-backend/assets/16-transaction-race.svg)

The illustrated outcome assumes A commits first and B attempts the same non-null key; if A rolls back, B may be able to proceed.

A process-local `Mutex` protects only participants that share that mutex. Other server instances, administrative scripts and other database clients do not acquire it. A database constraint is valuable because the database enforces it for all writes subject to that schema, not because it eliminates every other consistency problem.

The [reservation lab](../T76-rust-backend/examples/reservation-lab/README.md) demonstrates a process-local lock. Compare that limited guarantee with the database constraint described here; the lab does not implement a database transaction.

#### Read committed is a sequence of statement snapshots

Under PostgreSQL's default `READ COMMITTED` isolation, each command obtains a new snapshot. A plain `SELECT` sees data committed before that statement began, plus the transaction's own earlier changes. If B commits a change between two reads in A, A's second read can see it. This differs from imagining that all reads in the transaction see one frozen picture.

Consider A reading an event's current remaining capacity twice while B commits a reservation between the reads. The values can differ without violating `READ COMMITTED`. An `UPDATE` interacting with a concurrently updated row has additional PostgreSQL-specific behavior, including waiting and re-evaluating conditions against the updated row in relevant cases. Consequently, a read followed by an update should be analyzed from the statements and constraints involved rather than from a generic label such as “MVCC.” Consult the database documentation for the actual isolation level and statement.

#### A multi-row invariant and write skew

Suppose that an event requires at least one of two staff members, Ada or Bo, to remain on duty. The database initially has both on duty. Transaction A checks that Bo is on duty and sets Ada off duty. At the same time B checks that Ada is on duty and sets Bo off duty. If both decisions are based on snapshots of the original state and the transactions update different rows, a snapshot-based isolation level can allow both to commit. The final state has nobody on duty, although each transaction observed the other person on duty.

A per-row constraint cannot express this cross-row rule by itself. Options include restructuring the data so the rule is protected by a single guarded row, locking a shared coordination row before deciding, or using PostgreSQL `SERIALIZABLE` with complete transaction retry on serialization failure. Each option has costs and assumptions. A lock works only if all relevant writers participate in the same locking protocol. A count query followed by an unprotected update is not a substitute for that coordination.

PostgreSQL `REPEATABLE READ` supplies a transaction-level snapshot and prevents some anomalies, but it can still admit serialization anomalies such as write skew. `SERIALIZABLE` monitors dependencies and rejects executions that cannot be made consistent with a serial order. It can abort a transaction with a serialization failure, so the application must be prepared to retry the whole logical transaction, including reads and decisions. Other database engines' isolation names and behavior can differ.

#### Retry from a clean boundary

Suppose that a serializable transaction reads both rows, decides to mark Ada off duty and encounters a serialization failure during an update or commit. The transaction is no longer a successful unit of work. A correct retry begins a new transaction and repeats the reads before deciding again. Retrying just the final `UPDATE` preserves the stale decision that triggered the anomaly.

A retry loop needs a deadline, an attempt limit and a classification based on the database driver's structured error information. It should not turn a malformed request or an unrelated constraint violation into an endless retry. Backoff can reduce contention but does not guarantee success. If the transaction performed an external action before the failure, retrying the database transaction may repeat that external action. Avoid coupling an unprotected external call to a retryable transaction; use a carefully designed durable handoff and an idempotent receiver when the system needs to coordinate those effects.

A connection failure during commit has a different shape from an explicit serialization failure: the client may not know whether the commit succeeded. Blindly starting a new operation with a new key can duplicate an effect. A durable idempotency key and a way to look up the prior outcome address the uncertainty within the system's stated retention and availability limits.

#### Locks and their limits

Row locks acquired by `SELECT ... FOR UPDATE` can serialize changes to existing rows when all writers observe the same locking protocol. A missing row is not automatically a locked seat merely because a query returned no rows. A design for reserving nonexistent rows may lock an existing seat or event row, rely on a unique constraint, or use another suitable mechanism. Long transactions and inconsistent lock order increase waiting and deadlock risk. When a deadlock victim is aborted, the application needs an explicit bounded retry or failure policy.

A uniqueness constraint, a lock and serializable isolation address different things. The constraint expresses a precise data invariant; a lock coordinates access through a protocol; serializable isolation constrains transaction histories and may require retries. They can be combined, but none substitutes for defining the application's meaning and external side effects.

The [PostgreSQL transaction lab](../T76-rust-backend/examples/postgres-transactions/README.md) runs a real constrained insert race and inspects the committed rows. Its test documents which interleaving it observes and its limits.

#### Observe what was actually committed

An integration test may examine the durable state after competing operations have resolved against the selected database, schema and driver. For the seat invariant, verify at most one row and the documented winner/loser behavior. For the on-duty rule, arrange overlapping decisions and verify that the chosen protection either preserves the rule or aborts a transaction. A passing run is evidence for tested schedules; it is not a mathematical proof of all possible interleavings.

[PostgreSQL transaction isolation](https://www.postgresql.org/docs/current/transaction-iso.html), [constraints](https://www.postgresql.org/docs/current/ddl-constraints.html), and [serialization failure handling](https://www.postgresql.org/docs/current/mvcc-serialization-failure-handling.html) are the relevant primary references. The examples in this chapter describe PostgreSQL; do not transfer an isolation guarantee to another database without checking its documentation.

#### Analytical synthesis

Atomicity determines which changes commit together. Isolation determines the views from which concurrent decisions may be made. The preservation of a multi-row invariant therefore requires an argument about the permitted interleavings, supported by the actual database semantics.

---

**[← Previous](#chapter-15) · [Index](#reading-index) · [Next →](#chapter-17)**

**[Back to volume contents](#volume-contents)**

---

## Chapter 17

**[Rust backend architecture · Formal academic edition](#reading-index) / 17 · Schema evolution and mixed-version deployments / Entry 18 of 26**

**[← Previous](#chapter-16) · [Index](#reading-index) · [Next →](#chapter-18)**

---

### 17 · Schema evolution and mixed-version deployments

A service ordinarily undergoes change through a period in which different versions may coexist. During a rolling release, old and new application instances may serve requests against the same database. A database migration can finish before every process is replaced, and a rollback can reintroduce old code after new code has already written data. A safe change therefore needs a compatibility plan across time, not merely a migration that succeeds on an empty database.

#### The shape of an incompatible change

Suppose that the reservation table contains `customer_name` and that the next version introduces `customer_id`, referring to a customer table. New code should eventually use the ID. A direct migration that drops `customer_name`, adds a non-null `customer_id` and deploys new code afterward can break old instances as soon as they try to read or write the dropped column. Deploying the new code first can fail because the new column does not yet exist. Even if both steps are fast in a test, a real deployment has a period where versions overlap.

The relevant compatibility matrix has at least three states: old code with the expanded schema, new code with the expanded schema, and, if rollback is offered, old code after new code has been running. A destructive final schema is only safe after the old version and all other dependent clients have stopped using the removed representation. Other clients include jobs, reporting tools and ad hoc integrations, not only the main web server.

#### Expand, migrate, contract

A staged approach might look like this:

1. **Expand:** add a nullable `customer_id` and the new supporting structures in a way compatible with old code. Check how long the database operation can lock a table and the impact on traffic; the word “additive” does not imply “free.”
2. **Introduce compatible writes and reads:** deploy code that can understand both representations. Decide precisely how it handles old rows with no ID and how it writes both representations while old readers exist.
3. **Backfill:** derive IDs for existing rows in bounded batches. Record progress, error cases and a restart point; avoid an unbounded transaction that overwhelms the database or holds locks for an unacceptable period.
4. **Verify and constrain:** check that every required row has a valid ID, resolve exceptions and add or validate the desired constraints using procedures suitable for the specific database version and workload.
5. **Switch and contract:** stop reading or writing the old field only after all consumers are ready; remove it in a later change when rollback and retention requirements permit.

This sequence is a pattern, not a universally safe migration recipe. The exact SQL and lock levels depend on the database, version and schema. A foreign key validation may scan data; an index build's locking and transactional behavior depend on how it is performed. Check the primary documentation and rehearse against realistic data volumes.

#### Work through a mixed-version release

The migration of customer identifiers may be examined with old code O and new code N operating concurrently. Suppose O writes only the name and N can read either field. The compatibility checks depend on how names map to customers and on the rules for ambiguous names.

| Phase | Writers and readers | Condition before advancing |
| --- | --- | --- |
| Expanded schema | O continues using the name. N can tolerate a missing ID. | Existing requests work against the expanded schema. |
| Compatible writes | N writes both fields. O may still write only names. | A defined mechanism captures or reconciles O's writes. Ambiguous names are recorded for review. |
| Backfill | A bounded job fills IDs for eligible rows and records conflicts. | Recheck changes made during backfill and verify all required IDs. |
| Switch | N reads IDs once all active writers maintain them. | Old readers and writers have retired, or a tested compatibility path remains. |
| Contract | Remove the old field in a later release. | No supported rollback or external consumer still needs the field. |

If O changes a name after a row has been backfilled, the existing ID can become inconsistent. A backfill that only selects null IDs will miss this case. A temporary synchronization mechanism must handle updates as well as inserts, or reconciliation must compare both representations against an authoritative mapping. If names are ambiguous, hold the affected rows for resolution before enforcing the new constraint.

#### The hard part: keeping two representations consistent

Dual-write logic introduces an invariant of its own. Whenever a reservation changes, `customer_id` and `customer_name` must describe the same intended customer according to the chosen historical semantics. If one is written and the other is not, readers of different versions can disagree. Writing both fields in the same database transaction can protect a local atomic update, but it does not solve concurrent changes to customer identity, the meaning of a renamed customer, or writes made by old code that never sets the new field.

A migration plan must account for old writers during the backfill. Options can include a temporary database-side mechanism, a compatibility service layer, repeated reconciliation or temporarily limiting old writes, depending on the environment. Each has failure modes. If old writers can create rows without an ID after a backfill passes, a one-time scan cannot establish completeness. Before making the column required, verify both that historical rows are covered and that remaining writers maintain the new invariant.

Avoid claiming that an ID is derivable from a name when names are not unique or can change. Ambiguous records need a defined exception path rather than an invented match. A backfill should be idempotent or otherwise safely resumable, use a stable cursor or explicit work queue, and state how it handles rows modified while it is running. Count successes and unresolved records; a completed process is not proof that every row was correctly migrated.

#### Rollback is a data compatibility problem

The feasibility of an application rollback depends upon the older binary's ability to interpret data written by the newer one. Consider a new enum value `transferred` written into a status column. If old code rejects unknown values, returning to the old binary can break reads even though the schema is unchanged. Feature-gating the new value until all rollback candidates can tolerate it is one possible approach. A down migration that drops a new column may destroy data and cannot automatically reconstruct the earlier meaning of a changed representation.

A useful rollback plan names the last safe point, the data transformations that are reversible, the conditions that require a forward fix, and the backup or recovery procedure. Before changing live systems, test that procedure on representative copies and measure its time. A backup is useful only if restoration is possible within the actual recovery requirements; retention and restore testing are separate from schema migration.

#### Test across versions and data states

The expanded schema should be examined with both application versions, including rows written by each version. Check an interrupted backfill and resume, rows concurrently modified during backfill, unknown enum values, failed constraint validation, and the rollback path. Large data sets and concurrent workload matter because a correct migration on ten rows can still cause unacceptable locks or replication lag on millions.

Instrumentation should show migration batch duration, affected and failed rows, lock waits and application errors. A deployment can pause when error budgets or resource limits are exceeded. Do not delete the old field simply because a backfill counter reached zero: confirm relevant readers and writers have moved and that the chosen consistency checks passed.

[PostgreSQL's `ALTER TABLE` reference](https://www.postgresql.org/docs/current/sql-altertable.html) and [index creation documentation](https://www.postgresql.org/docs/current/sql-createindex.html) describe operation-specific behavior. Consult the documentation for the deployed version; this chapter's staged example is a design model, not a ready-to-run production migration.

#### Analytical synthesis

A migration is a sequence of states through which both data and application versions must pass. Compatibility must be established for the intermediate states and for the data that may remain after rollback. Successful execution of a schema change on an empty database establishes only a limited part of that claim.

---

**[← Previous](#chapter-16) · [Index](#reading-index) · [Next →](#chapter-18)**

**[Back to volume contents](#volume-contents)**

---

## Chapter 18

**[Rust backend architecture · Formal academic edition](#reading-index) / 18 · Observability: signals, context and service objectives / Entry 19 of 26**

**[← Previous](#chapter-17) · [Index](#reading-index) · [Next →](#chapter-19)**

---

### 18 · Observability: signals, context and service objectives

From the user's perspective, a reservation has failed when the expected result is incorrect or fails to arrive. The service may have CPU graphs and thousands of log lines while still being unable to explain that failure. Observability begins by deciding what needs to be understood, then instrumenting boundaries so that evidence can distinguish plausible explanations.

#### Measurements begin with a question

The assertion that reservations are slow requires specification of the affected requests, the observation interval and the baseline of comparison. A service-level indicator (SLI) is a measurable aspect of service behavior, such as the proportion of eligible requests completed successfully within 500 ms. A service-level objective (SLO) is a target for that indicator over a specified window, such as 99% over 28 days. The exact eligibility rule matters: excluding timed-out requests or considering only successful requests can make the metric look healthy while users see failures.

An SLO is not a claim that every request is fast. If an objective is 99% over a window with 100,000 eligible requests, the illustrative error budget is 1,000 requests outside the success criterion. A traffic-based budget, a time-based availability budget and a contractual service-level agreement are different things. How to act when a budget is spent is an organizational policy; the number alone does not diagnose an incident.

#### Metrics, logs and traces

Metrics, logs and traces provide complementary forms of evidence concerning a service. A counter records accumulated events such as completed requests; rates can be derived over time. A gauge represents a value such as current active permits. A histogram summarizes a distribution such as request duration in buckets or another configured aggregation. These terms do not determine their exact backend implementation, reset semantics or retention.

A structured log records an event with a timestamp and fields. A trace represents a causal path through operations using spans; context propagation can connect spans across services when instrumentation and propagation are configured. One trace can show that a particular request spent time waiting for a database connection, while a metric can show how common that wait was. A trace selected by sampling is not automatically representative of every request. Logs provide detail, but a missing log is not proof that an event did not happen if emission, transport or retention can fail.

All three forms are complementary. A high error rate tells us where to look; a trace can locate a slow boundary; a structured error log can identify the database constraint or internal failure class. A hypothesis still needs comparison against other explanations. [OpenTelemetry's observability primer](https://opentelemetry.io/docs/concepts/observability-primer/) describes signals and context propagation.

#### Instrument the reservation path

The reservation path may be instrumented by specifying the beginning and end of each interval under observation. Record a completion or failure outcome even for timeouts and rejected requests. Distinguish requests that never obtained a permit from those that acquired one and then failed at the database. If only completed SQL queries are measured, the requests that timed out in the pool queue disappear from the query chart.

A trace could include a root server span and child spans for authorization, acquiring a connection and executing a transaction. A corresponding event can record a stable error class such as `seat_conflict` or `storage_unavailable`. That label describes a category; it should not contain a seat identifier, email address or free-form exception message. Put a trace ID in a log when useful for correlation, subject to retention and access controls. A trace ID may be high cardinality, which is appropriate for identifying traces but generally inappropriate as a metric label.

Labels multiply time series. If a metric has 20 endpoint labels, 5 status classes and 4 deployment regions, their combination can yield up to 400 series before adding other dimensions. Adding a unique user or request identifier can make the number grow with traffic. This increases cost and can strain the monitoring system. Use bounded labels for aggregate metrics; use access-controlled logs or traces for individual investigation. Also avoid putting credentials, session tokens or full request bodies into telemetry by default.

#### Percentiles and aggregation

Suppose that 99 requests complete in 50 milliseconds and one requires five seconds. The mean is roughly 99.5 ms, which hides the slow request. A percentile gives a distributional view, but its exact value depends on the definition and measurement method. Histograms approximate quantiles based on bucket boundaries and aggregation; a bucket layout that is too coarse around the SLO threshold can make the estimate unhelpful.

Averaging the p99 values of individual instances does not generally yield the fleet p99. Compatible histogram data may instead be aggregated, or a backend method suited to the underlying distribution may be used. The units, bucket compatibility, observation window and sample volume require examination. An instance with very little traffic can have an unstable p99, and a single aggregate can hide a broken minority region.

#### Build an investigation from competing explanations

An increase in 99th-percentile request latency, accompanied by a stable mean database execution time, admits several explanations. One possibility is connection-pool waiting; another is runtime starvation from synchronous CPU work; another is one slow endpoint hidden inside a broad aggregate. Compare end-to-end latency with pool-wait distributions, active connections, CPU saturation, scheduler symptoms and per-endpoint outcomes over the same period. Inspect traces from affected requests, noting whether sampling could bias the view.

If pool waits rise while the database is fully utilized, increasing the number of connections may make contention worse rather than solve it. If pool waits are low but a worker is blocked by synchronous rendering, a database change is unlikely to address the main cause. These are hypotheses to test through controlled changes or further measurements. Correlation with a deployment is a useful lead, not proof that the deployment caused the incident.

#### Alerts that support action

An alert should identify a condition requiring action and direct the responsible party to the relevant evidence. A high CPU graph may be informative, but a user-facing error-budget burn combined with diagnostic dashboards often better captures impact. Alert thresholds, windows and escalation policies should be tested against actual traffic and operational constraints. Avoid paging on every expected `seat_conflict` if conflicts are normal business outcomes; also avoid hiding an abnormal surge that indicates a bug.

Instrumentation can fail or be delayed. A telemetry pipeline with missing data needs an explicit no-data policy; treating absence as success can silence the very alert that should reveal an outage. Retain enough context to investigate while restricting access and retention according to the sensitivity of the data. The SLO and labels are part of the service contract with operators: document them and revise them when the product's definitions change.

#### Analytical synthesis

A metric is informative only in relation to the population and interval from which it was derived. Traces can explain a particular path, while distributions indicate how widely a delay is experienced. An investigation should retain failures and rejected requests within the relevant population.

---

**[← Previous](#chapter-17) · [Index](#reading-index) · [Next →](#chapter-19)**

**[Back to volume contents](#volume-contents)**

---

## Chapter 19

**[Rust backend architecture · Formal academic edition](#reading-index) / 19 · Performance investigation and capacity decisions / Entry 20 of 26**

**[← Previous](#chapter-18) · [Index](#reading-index) · [Next →](#chapter-20)**

---

### 19 · Performance investigation and capacity decisions

A claim concerning performance requires a specified workload, a measurement and a basis of comparison. “The async rewrite is faster” leaves open whether it improved throughput, reduced a latency percentile, changed the error rate, or simply measured a different configuration. This chapter develops an investigation from an observed regression to a defensible decision, using the reservation service as the running example.

#### Define the operation and its budget

Suppose that the objective is the successful completion of 99% of eligible reservation requests within 500 milliseconds. Break a request into an illustrative budget: 20 ms for validation and authorization, 40 ms for admission, 60 ms for pool acquisition, 250 ms for the database operation and the remainder for serialization, network and margin. These numbers are design targets, not measurements. Real stages overlap in some designs, and summing independently measured percentiles does not produce a mathematically valid end-to-end percentile.

Measure end-to-end latency directly, then use stage durations to investigate. Record error and timeout rates with latency: a candidate that responds quickly by rejecting half the traffic may have an excellent latency distribution for successes but worse service behavior. Also record offered load and completed throughput. If the load generator waits for each response before issuing the next request, rising latency can reduce offered load and hide the queueing pressure that a real independent arrival stream would produce. Select a load model appropriate to the question and document its limitations.

#### Establish a reproducible baseline

A reproducible baseline records the source revision, build profile, toolchain, resource limits, deployment size, database state, pool settings, client placement and request mix. Warm-up can matter for caches, connection pools and runtime initialization. Keep the warm-up policy consistent; do not discard slow samples merely because they make the candidate look worse.

Run repeated baseline measurements and quantify variability before attributing a small change to the code. A second noisy tenant on shared infrastructure can affect results. Keep raw samples or sufficiently detailed histograms and record the interval, throughput and failures. A comparison on a different data set or with a different concurrency limit is still useful for exploration, but it is not an isolated estimate of the code change's effect.

The load test itself needs scrutiny. A client can saturate its own CPU or sockets before the service reaches capacity. Network placement can add latency. A seed database that fits entirely in memory may behave differently from the intended data set. Check generator utilization and service resource use, and state what the tested environment does and does not represent.

The [recorded in-memory measurement](../T76-rust-backend/examples/reservation-lab/measurement-2026-12-26.md) applies these reporting principles to three observed CI runs. It is not an end-to-end service benchmark. The [loopback comparison](../T76-rust-backend/examples/reservation-lab/http-measurement-2026-12-26.md) extends the boundary to a local TCP client and a toy request handler, and compares two idle polling delays.

#### Diagnose a regression step by step

Suppose that, at an unchanged offered workload, a release raises p99 latency from 220 to 750 milliseconds while throughput and error rate initially remain stable. First confirm the measurement definitions, traffic mix and deployment window. Next, compare request-stage histograms. If pool acquisition time rises and query execution time remains similar, inspect active connections, queue depth, transaction duration and database saturation. A connection may be held during work outside the SQL query, so a stable query timer does not prove that connection occupancy is unchanged.

The next step is to compare traces from slow and fast requests. If the new code holds a connection while awaiting an unrelated network call, it increases occupancy and can create pool wait. A code review can corroborate that mechanism; a controlled change that releases the connection before the unrelated call can test the hypothesis, provided doing so does not break transaction correctness. Measure the candidate under the same workload. Also test concurrency and failure semantics: shortening a transaction must not split operations that need an atomic boundary.

Alternatively, a CPU profile might show repeated serialization on an executor worker. A profile is sampled evidence about where time was spent under a particular workload, not proof that every occurrence is a defect. Distinguish CPU time from waiting, and compare profiles over representative periods. If workers are blocked on synchronous I/O, a CPU flame graph alone can underrepresent the waiting time; runtime and system-level evidence may be needed.

#### Work through a release regression

The following figures describe an illustrative incident rather than measurements from the lab. Consider three comparable windows of 10,000 eligible requests each. A service objective requires 99% to succeed within 500 ms.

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

A shared cache guarded by a single mutex may perform well at low load while serializing numerous requests under contention. Sharding, a read-write lock, immutable snapshots or per-key coordination may help depending on access patterns, but each changes complexity and semantics. Measure time waiting for the lock and critical-section duration; do not infer contention from the existence of a lock alone. Replacing it with atomics is appropriate only when the invariant can actually be expressed with those atomic operations and memory-ordering requirements.

Allocations matter when their frequency, size, lifetime or copying costs are material. Borrowing a large buffer to avoid a small copy can retain the buffer longer and increase peak memory. Pooling can reduce allocation rate while increasing retained memory or introducing synchronization. Optimizing one function's microbenchmark may not improve end-to-end latency if it is not on the dominant path.

#### Capacity and safe rollout

Capacity may be examined by increasing offered load until successful throughput ceases to rise proportionally and latency or failures increase. That point is workload-specific and may change with instance count, dependency limits and data distribution. Plan headroom for bursts and failure of an instance or dependency. A connection limit must be considered across all instances: twenty connections on each of ten replicas can consume 200 database connections before other clients are counted.

A staged rollout can compare the candidate with the baseline on a limited portion of traffic while watching error rate, latency, resource consumption and business invariants. The comparison needs enough comparable traffic and a clear stop condition. Rollback may be unsafe after an incompatible data migration, so deployment and schema plans must agree. A canary reduces exposure; it cannot establish correctness for workloads it did not receive.

If an optimization changes a query or concurrency policy, check correctness and capacity together. A smaller connection pool can protect the database but increase queue wait; a cache can reduce reads while introducing staleness. The decision should state the measured benefit, cost, conditions and remaining uncertainty. The [OpenTelemetry signals documentation](https://opentelemetry.io/docs/concepts/signals/) and [PostgreSQL's performance tips](https://www.postgresql.org/docs/current/performance-tips.html) provide implementation context for the measurements and query analysis described here.

#### Analytical synthesis

A performance comparison is meaningful when the workload, environment and measured outcome are sufficiently comparable. An improvement in one stage may expose a limit in another, so a decision should consider successful throughput, latency and failure together. The illustrative figures in this chapter do not constitute measurements of a production service.

---

**[← Previous](#chapter-18) · [Index](#reading-index) · [Next →](#chapter-20)**

**[Back to volume contents](#volume-contents)**

---

## Chapter 20

**[Rust backend architecture · Formal academic edition](#reading-index) / 20 · Service identity, authorization and operational configuration / Entry 21 of 26**

**[← Previous](#chapter-19) · [Index](#reading-index) · [Next →](#chapter-21)**

---

### 20 · Service identity, authorization and operational configuration

The preservation of data invariants constitutes only part of a service's contract. It also needs to decide who may perform an operation, how it obtains configuration, and what happens when a deployment changes. Security here is an architectural responsibility shared by the transport, application and storage boundaries. It is not supplied automatically by using Rust, a web framework or HTTPS.

#### Identity and permission are separate decisions

Authentication establishes an identity under a specified protocol. Authorization decides whether that identity can perform a particular action on a particular resource. A valid credential for account C does not by itself authorize C to read another account's reservation. The application must bind the authenticated principal to the requested event and reservation and evaluate its policy at the appropriate boundary.

For example, `GET /reservations/123` receives a valid session for account C. A handler that loads row 123 by identifier and returns it without checking ownership permits access to any reservation whose identifier can be supplied. A safer design includes the account scope in the authorized lookup or performs an equivalent policy check before exposing the result. The exact policy may allow venue staff or administrators broader access, but those roles need explicit conditions and tests. Obscure or random-looking IDs are not an authorization rule.

An idempotency lookup is also an authorization boundary. Scope keys to the relevant principal and operation, and never return a stored response for a different account merely because the textual key matches. A background job that acts for a user needs an explicit model for whose authority it carries and whether permission is re-evaluated at execution time. Long delays, revoked roles and deleted accounts can make the answer different from the moment the job was submitted.

#### Establish a trust boundary

A reverse proxy may terminate a secure transport connection and forward the request to the application. Whether the connection between proxy and application also needs protection depends on the actual network and threat model. The application must know which proxy addresses it trusts before accepting forwarded client IP or scheme headers. If it accepts such headers directly from arbitrary clients, an attacker can supply misleading values; even a trusted proxy needs a clear policy for replacing or appending headers.

Never invent authentication or cryptographic protocols. Use maintained libraries and established protocols appropriate to the deployment. Validate credentials according to the protocol and library's documented requirements, including intended audience, issuer, expiry and signature verification where relevant; the exact requirements depend on the token format and issuer. A service should not accept a token for another service merely because it is syntactically well formed. Plan key or credential rotation using the issuer's documented process, and avoid logging raw credentials.

Transport security protects traffic in transit under its configured trust assumptions. It does not make a caller authorized or sanitize logs after decryption. If the service calls another service, define the identity and permissions of that outbound call separately from the end user's identity. A broad service credential can accidentally turn the service into a confused deputy if the application does not enforce the user's authorization before acting.

#### Input, output and data handling

Request bodies, headers, path parameters and stored user-generated data must be treated as untrusted wherever they influence parsing, queries or output. Use parameterized database queries for values rather than constructing SQL with user-supplied text. Identifiers and sort directions often cannot be supplied as ordinary value parameters; select them from an explicit allowlist rather than interpolating arbitrary input. Validate sizes and expected forms, and apply context-appropriate output encoding if data later appears in HTML.

A validation error should identify what the caller can fix without disclosing internal table structure or credentials. A support correlation ID can help operators find an authorized internal trace. Logs and traces should follow a data classification and retention policy: raw request bodies, access tokens and personal information should not be recorded indiscriminately. Redaction is a control to test, not a promise that every sensitive value has been recognized.

#### Configuration is an input to the service

The reservation service may require a database endpoint, pool limit, request timeout, listen address and credentials. Configuration should be parsed and validated at startup where feasible: reject a negative timeout or a pool setting outside the supported range with a clear, non-secret diagnostic. Make defaults intentional. A missing production credential should not silently select a development database or disable authentication.

Secrets differ from ordinary configuration because their exposure and rotation have direct consequences. Use the deployment's established secret delivery mechanism, restrict access, avoid printing values in startup logs and error messages, and support rotation according to the credential provider's rules. Environment variables can be convenient but are visible to processes and tooling under some circumstances; choosing them requires understanding the environment rather than assuming they are universally secret. A secret manager also has availability and access-control assumptions that must be included in the operational design.

When configuration changes without a code change, record enough non-secret metadata to reproduce a behavior: configuration version or digest, feature flags, deployment revision and relevant limits. A digest of configuration is only a correlation aid; it is not proof that secret material is safe to publish, and low-entropy secrets must not be exposed through guessable representations.

#### Deployment readiness and shutdown

A liveness check asks whether the platform should restart the process under its stated policy. A readiness check answers whether this instance should receive the relevant traffic. Making liveness depend on every downstream dependency can cause a fleet to restart repeatedly during an external outage; declaring readiness while the service cannot handle any work can send traffic into failure. Design checks around the real operational behavior and distinguish temporarily degraded features from total inability to serve.

During deployment, stop new admission, account for load-balancer propagation, drain tracked work for a bounded interval and handle the remainder as described in [chapter 11](#chapter-11). An instance can be killed without graceful notice, so durable writes and job processing still need crash recovery. Config changes, database migrations and binary versions must be compatible across the rollout and rollback window.

#### Evidence and limits

Tests may examine cross-account access, insufficient or revoked permissions, unauthenticated requests, oversized input, redaction and configuration validation. Integration tests should use the actual authorization integration where its semantics matter; a unit test with a permissive fake cannot establish that a production gateway passes trustworthy identity. Review dependencies and their configuration as well as application code, and avoid treating a dependency update alone as proof of a security property.

The [OWASP authorization guidance](https://cheatsheetseries.owasp.org/cheatsheets/Authorization_Cheat_Sheet.html), [OWASP SQL injection prevention guidance](https://cheatsheetseries.owasp.org/cheatsheets/SQL_Injection_Prevention_Cheat_Sheet.html), and [RFC 9110 authentication semantics](https://www.rfc-editor.org/rfc/rfc9110.html#section-11) provide further context. They do not replace a service-specific threat model, operational policy or review of the selected libraries.

#### Analytical synthesis

The authentication of a principal establishes one fact, while authorization determines whether that principal may perform the requested operation. Trust in forwarded information and configuration introduces further obligations at deployment boundaries. Each obligation should be assigned to a component whose behaviour can be inspected.

---

**[← Previous](#chapter-19) · [Index](#reading-index) · [Next →](#chapter-21)**

**[Back to volume contents](#volume-contents)**

---

## Chapter 21

**[Rust backend architecture · Formal academic edition](#reading-index) / 21 · Durable work, outboxes and duplicate delivery / Entry 22 of 26**

**[← Previous](#chapter-20) · [Index](#reading-index) · [Next →](#chapter-22)**

---

### 21 · Durable work, outboxes and duplicate delivery

A reservation may require the subsequent delivery of an email or notification to another service. The transaction that writes the reservation cannot normally atomically commit a change inside a separate email provider or message broker. If the application commits first and then crashes before sending, the notification is lost. If it sends first and then the transaction rolls back, the notification describes a reservation that never committed. A durable handoff addresses this gap, but it does not make all downstream effects exactly once.

#### A local atomic boundary

One design stores the reservation and an outgoing event within the same database transaction. The outgoing row—often called an outbox entry—contains an event ID, event type, relevant payload or reference, and delivery state. If the transaction commits, both the business change and event are durable; if it rolls back, neither is committed. This statement assumes the two writes really share the same database transaction and the database's durability configuration satisfies the service's needs.

A separate relay reads pending outbox entries and sends them to a broker or downstream endpoint. It records a successful send according to the chosen protocol. The relay must deal with crashes and multiple workers. For example, a worker can acquire a lease or use database locking to claim work; the exact query, lock scope, lease duration and recovery policy depend on the database and throughput requirements. A claim that expires too soon can allow concurrent processing; one that never expires can leave work stuck after a crash.

The [PostgreSQL transaction lab](../T76-rust-backend/examples/postgres-transactions/README.md) demonstrates that a reservation and an outbox row can commit or roll back together in one database. It does not send or consume messages.

#### Why a send can be duplicated

The following sequence illustrates the interval in which duplicate delivery may arise.

| Step | Relay | Downstream |
| --- | --- | --- |
| 1 | Reads event E and sends it | Receives E |
| 2 | Awaits acknowledgment | Durably accepts E and acknowledges |
| 3 | Crashes before recording success locally | E is already accepted |
| 4 | After recovery, sees E still pending and sends again | Receives E a second time |

The local database cannot distinguish “downstream accepted but acknowledgment was lost” from “downstream never accepted” solely from the absence of a recorded local acknowledgment. Retrying prevents a permanent loss in one case but creates a duplicate in the other. The event ID must be stable across retries, and the receiver must have a policy for duplicates. Acknowledgment should mean whatever the actual broker or endpoint specifies; receiving bytes is not necessarily the same as durable acceptance.

#### Consumer deduplication and its own transaction

An internal consumer that updates its own database may record `(consumer, event_id)` in a uniquely constrained inbox within the transaction that applies its local change. The consumer attempts the insert; if the event has already been processed, it avoids applying the local effect again. If the transaction rolls back, both the inbox record and effect roll back, so a later delivery can retry. The consumer acknowledges the message only after the transaction's outcome is known according to the broker's contract.

The order is essential. If the consumer marks the event processed in one transaction and crashes before applying the effect in another, a redelivery may be suppressed and the effect lost. If it applies the effect first and records the marker later, a crash can apply the effect twice. A unique key alone does not establish correctness unless the marker and local effect share the right atomic boundary. Retention of deduplication records must cover the period during which duplicates can legitimately arrive; deleting them too early reopens the duplicate window.

An email provider or payment provider is outside the consumer's database transaction. An inbox row does not make that external call exactly once. If the provider offers an idempotency mechanism, use the same stable operation key under its documented scope and retention. Otherwise track the uncertain state and define reconciliation or an acceptable duplicate/loss tradeoff. Even an acknowledged email request does not necessarily mean the email was delivered to a recipient's inbox.

#### Work through a consumer transaction

Consider a consumer charged with maintaining a local count of reservations per account. Assume each committed reservation produces one `reservation_created` event with a stable event ID, and the count row already exists. The consumer can use an inbox table with a primary key on `(consumer, event_id)`. For each delivery it begins a transaction and attempts the following insert.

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

At-least-once delivery may also occur out of order. An event saying “reservation canceled” may arrive before “reservation created” after retries or parallel processing. If order matters, define the ordering key—such as one reservation—and use a mechanism that provides the required ordering within that scope, or make handlers tolerate and reconcile out-of-order observations. A global order across every reservation is more restrictive and can limit throughput.

Event schemas evolve while producers and consumers run different versions. Document event type, version, required fields, semantics and compatibility policy. A consumer that ignores unknown optional fields may handle an additive change, but a producer cannot assume every consumer does so. Do not repurpose an existing field with a new meaning while retaining the same apparent schema. The event payload may contain personal data; include only what consumers need and apply access, retention and deletion policies to both outbox and broker copies.

#### Failure handling and operations

A retry policy should regulate the frequency of attempts, employ backoff and jitter where appropriate, and expose retry counts and the age of the oldest pending event. A poison message that always fails can block an ordered partition or consume endless capacity. A quarantine or dead-letter process can isolate it, but moving an event to another queue is not the same as fixing the business effect. Operators need enough context to inspect the failure, correct the cause and safely replay if the contract permits.

Measure pending outbox size, age of the oldest item, relay successes and errors, consumer lag, deduplication hits and quarantined messages. A small queue can still contain one very old stuck item; queue length alone misses that condition. Alerts should correspond to delivery objectives and name the owner. Protect sensitive payloads in logs and ensure access to replay tools is appropriately controlled.

#### Testing the boundaries

An integration test may commit a reservation and its outbox entry, interrupt the relay after downstream acceptance but before local acknowledgement, and then restart the relay. The receiver should observe the documented duplicate behavior; for the transactional inbox example, the durable business effect should occur once despite two deliveries. Another test rolls back the reservation transaction and verifies that no outbox row exists. A third tests recovery of an expired claim without assuming an active slow worker has stopped.

These tests validate the selected database, transport and receiver configuration under controlled failures. They do not prove that a third-party provider offers exactly-once behavior or that delivery occurs within a fixed time. The application contract must say what is durable, what can be duplicated and how an operator handles uncertainty.

[AWS's transactional outbox pattern](https://docs.aws.amazon.com/prescriptive-guidance/latest/cloud-design-patterns/transactional-outbox.html) describes the dual-write problem and duplicate delivery considerations. [PostgreSQL's INSERT reference](https://www.postgresql.org/docs/current/sql-insert.html) defines the conflict and returning behavior used in the example.

#### Analytical synthesis

The outbox records the intention to deliver an event within the transaction that changes local state. A failure between delivery and acknowledgement can nevertheless produce a repeated event. The consumer's durable deduplication and ordering rules determine which effects can safely be repeated.

---

**[← Previous](#chapter-20) · [Index](#reading-index) · [Next →](#chapter-22)**

**[Back to volume contents](#volume-contents)**

---

## Chapter 22

**[Rust backend architecture · Formal academic edition](#reading-index) / 22 · An integrated service design and review / Entry 23 of 26**

**[← Previous](#chapter-21) · [Index](#reading-index) · [Next →](#chapter-23)**

---

### 22 · An integrated service design and review

The preceding reservation example supplies the basis for an integrated review of the service's boundaries and guarantees. We can now use the complete set of boundaries to review a service design: ownership and authorization, admission, transactional invariants, durable handoff, telemetry and deployment. This is a worked design with stated assumptions, not a production-ready implementation or evidence that a particular deployment is correct.

#### Requirements before components

The service permits a client to reserve one seat for an event. A seat may have at most one committed active reservation. Only an authorized account may request or inspect its reservation. A client retrying the same operation after a lost response should recover the original result while its idempotency record is retained. When a reservation commits, the system should eventually attempt to notify the customer. The service should remain responsive under bounded load and reject or defer excess work according to a documented policy.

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

Suppose that client A submits key `K` for seat A7, that the transaction commits and that the response is lost. A retries K with the same logical input. The service authenticates and authorizes the retry, finds the durable result within K's scope, verifies the request matches and returns the recorded outcome. A retry with K and a different seat is rejected according to the API contract. This behavior assumes the key has not expired and the store is available.

Client B submits a different key for A7. B's request is a different operation, so idempotency deduplication must not merge it with A's. The seat constraint prevents two committed reservations. The application maps the specific seat conflict to its documented conflict outcome; it does not label every database failure as a seat conflict. Whether B's conflict result is stored under B's idempotency key is a product and protocol decision that should be explicit, including the consequences if the seat becomes available later.

#### Trace overload and shutdown

During a burst of requests, the available admission permits may be exhausted. New requests are rejected promptly or wait in a bounded queue under a deadline, depending on the chosen policy. Metrics report offered requests, admitted requests, rejections, queue age and completion outcomes. A retry response cannot create capacity, so clients must use a bounded retry policy appropriate to the operation.

A deployment begins while some transactions are active. The instance becomes unready under the deployment platform's semantics, stops new admission and waits for tracked work within a drain deadline. If a write's response disappears during shutdown, the client uses the same key to recover. If the process is killed, the database transaction either commits or rolls back according to its actual state; a client that lost the commit response may need to query the durable key result. The outbox relay resumes work after recovery, and consumers tolerate documented duplicate delivery.

#### Decide what evidence is sufficient

Unit tests may examine validated types, domain decisions and response mapping. Integration tests using the real selected database can run competing seat writes, duplicate keys, transaction rollback and outbox recovery. An authorization test must verify that another account cannot retrieve a stored idempotency result. Controlled failure injection can simulate a lost response after commit and a relay crash after downstream acceptance. A load test measures admission behavior, throughput, error rate and latency for the documented workload.

Those tests have boundaries. A local database test does not establish production failover behavior. A mock notification provider cannot establish that an actual provider honors its idempotency contract. One load test cannot establish capacity for every traffic mix. Review the schema, transaction and task ownership in addition to observed tests, and record which external assumptions require their own verification.

#### Evaluate alternative designs

An in-memory lock may simplify local cache coordination, while remaining insufficient to enforce the global seat invariant across replicas. A direct notification call after commit is simpler than an outbox but can lose a notification after a crash. An outbox improves durability at the cost of a relay, lag, monitoring and duplicate-handling requirements. A very high admission limit can improve utilization at low contention but worsen queueing and database overload. These alternatives should be judged against the specified correctness and service objectives, not against a universal preference for more layers.

The design review is complete only when its assumptions and open decisions are visible: data retention, authorization policy, migration and rollback compatibility, provider guarantees, retry budgets, operational ownership and tested failure boundaries. The [track criteria](../../docs/proficiency/T76-rust-backend-architecture.md) describe the intended working knowledge. Reading this case study supports understanding; it does not itself establish implementation skill or a proficiency grade.

#### Analytical synthesis

The review of an integrated design proceeds by assigning each claimed guarantee to the component capable of enforcing it. A database constraint, a request key and a durable handoff address distinct failure modes. The resulting account remains conditional upon the deployment and operational assumptions stated for each boundary.

---

**[← Previous](#chapter-21) · [Index](#reading-index) · [Next →](#chapter-23)**

**[Back to volume contents](#volume-contents)**

---

## Chapter 23

**[Rust backend architecture · Formal academic edition](#reading-index) / 23 · Channels, workers and ownership of shared work / Entry 24 of 26**

**[← Previous](#chapter-22) · [Index](#reading-index) · [Next →](#chapter-24)**

---

### 23 · Channels, workers and ownership of shared work

Tasks may coordinate their access to a resource through a mutex or through a worker that owns the resource and receives commands by channel. This approach makes some state transitions easier to follow: one task owns the resource and decides the order in which it handles messages. It also introduces a queue, a worker lifecycle and a protocol for reporting results. Message passing moves the coordination boundary; it does not eliminate it.

#### A worker around a resource

Consider a connection to a legacy reservation system that cannot safely process concurrent operations upon one session. A single task owns the connection, and other tasks submit commands such as “reserve seat A7” through a channel. The worker receives a command, writes the request, reads the response and returns the result through a one-use response channel.

The command should carry the owned data required by the operation, an operation identifier or idempotency key where the downstream system supports it, and a means of returning a typed result. Ownership of the data prevents the worker from depending upon a request buffer that may be dropped before execution finishes. A channel sender may be cloned and shared without creating another worker or connection.

The worker serializes commands through the resource. Such serialization may be required by the protocol, although it becomes a throughput limitation when the resource can safely handle independent operations. A pool increases parallelism only where the downstream system and business invariants permit it. Commands for the same key may require ordering, while those for independent keys may proceed concurrently.

#### Bounded channels and backpressure

An unbounded channel permits a producer to enqueue without waiting for a fixed capacity. Where producers consistently outpace the consumer, queued messages and their payloads may exhaust memory. A bounded channel provides a finite buffer, upon filling which a producer may wait, reject or defer the send. A bound on message count does not constitute a complete memory bound when individual payloads have unrestricted size.

Suppose that a worker processes 50 commands per second while 80 arrive. A buffer of 300 commands absorbs a temporary mismatch, although at sustained rates the backlog grows by approximately 30 per second and fills the buffer in about ten seconds from empty. This estimate assumes steady rates and ignores variability. Increasing the buffer postpones exhaustion and increases possible waiting time without changing sustainable throughput.

A sender awaiting space requires a deadline and a cancellation policy. If a client disconnects while its command is queued, the worker's choice to skip, execute or consult durable state depends upon what acceptance promised and whether the operation may safely be abandoned. Loss of the response channel does not necessarily cancel a command already received.

#### A response channel is not a transaction

A one-use response channel may convey the worker's result to the waiting task. A timeout may cause the receiver to be dropped, whereupon the worker's attempt to send a reply can fail despite the success of the external operation. The failed send establishes the absence of the local recipient. A stable operation key and a recovery protocol are required when the result must remain available after the caller disappears.

A process-local channel provides no durability. Messages held only in memory are lost upon process failure. Where accepted work must survive that failure, a durable database outbox or queue with documented acknowledgement and recovery rules is appropriate. Durability, duplicate delivery and ordering require distinct guarantees, as examined in [chapter 21](#chapter-21).

#### Shutdown and fairness

The worker requires an owner who tracks its task and determines its termination policy. During shutdown the service may stop admission, close the relevant sending handles and drain queued commands, or reject queued work according to its contract. A receiver may not observe closure while sender clones remain. A bounded drain deadline prevents indefinite waiting upon a stalled downstream system, but also requires a recovery policy for unfinished work.

FIFO queueing may suit a single resource, although fairness among tenants remains a separate question. A high-volume producer can fill the queue and delay other callers. Per-tenant limits, separate queues or weighted scheduling may improve isolation, provided that total resource consumption and starvation are controlled. Latency and rejection metrics should reflect the priority policy.

The [reservation lab worker](../T76-rust-backend/examples/reservation-lab/README.md) demonstrates a bounded synchronous channel, a reply channel and draining on close. It runs on an OS thread and deliberately uses blocking calls; it is not a Tokio worker or a production-ready deadline implementation.

#### Choosing between a lock and a worker

A short synchronous mutex around an in-memory counter may be simpler than a worker and request-response protocol. A worker is useful where operations naturally belong to one owner, the resource cannot be shared concurrently or asynchronous command processing requires an explicit queue. A mutex held across complex I/O can serialize callers for a long period. A worker makes the serialization explicit without removing it. Neither mechanism enforces a cross-process database invariant.

Queue depth, oldest-message age, handler time and rejected sends provide evidence of the worker's behaviour. If the worker panics or exits, callers need a defined means of learning of the failure, and a supervisor may need to restart it. Restart without durable state may lose queued commands, while repeating an external operation without a stable identity may duplicate effects. The [Tokio channels tutorial](https://tokio.rs/tokio/tutorial/channels) and [synchronization module](https://docs.rs/tokio/latest/tokio/sync/) describe the primitives upon which the application protocol is built.

#### Analytical synthesis

A channel establishes a means of communication between a producer and an owner of a resource. The lifetime of the response receiver may end before the owner's operation is complete. A durable outcome requires a recovery mechanism whose scope extends beyond the local channel.

---

**[← Previous](#chapter-22) · [Index](#reading-index) · [Next →](#chapter-24)**

**[Back to volume contents](#volume-contents)**

---

## Chapter 24

**[Rust backend architecture · Formal academic edition](#reading-index) / 24 · Query plans, indexes and data access patterns / Entry 25 of 26**

**[← Previous](#chapter-23) · [Index](#reading-index) · [Next →](#chapter-25)**

---

### 24 · Query plans, indexes and data access patterns

A transaction may satisfy its correctness conditions while proving too slow for the intended workload. Database performance depends on the query, schema, indexes, data distribution, concurrent load and the database's chosen plan. Adding an index to every column is not a general solution: indexes occupy space, cost work during writes and may not match the way a query filters or orders data.

#### Start with an access pattern

Suppose that the API lists the active reservations of one account in descending creation time, twenty at a time. The query filters by account and status, orders by creation timestamp and needs a stable tie-breaker when two rows have the same timestamp. A possible index design begins with the equality filters and then the ordering columns, but the useful order depends on the actual query, selectivity and database planner. A partial index for active rows may be appropriate if the query predicate and workload match; the planner must be able to establish that the query's condition implies the index predicate.

A composite index is not simply a bag of independent indexes. For a B-tree index, the ordering of columns influences which ranges and sort orders it can support efficiently. An index beginning with `account_id` can help restrict work for a particular account; if the query does not constrain that leading column, its effectiveness for another filter can be different. PostgreSQL can combine some indexes with bitmap operations, but that may not preserve an ordering without a sort. Test the actual plan rather than assuming a particular index will be selected.

A cursor for descending pagination can include both `created_at` and a unique ID. The next query requests items strictly after that composite position in the chosen ordering. The timestamp and ID must be compared consistently with the `ORDER BY`, including null behavior. Such a cursor can reduce offset-shift problems, but it does not create a stable snapshot across requests. If the product requires a complete point-in-time export, define a separate snapshot strategy and resource budget.

#### Work through a keyset page

Assume that `created_at` and `reservation_id` are non-null and that the latter is unique. For a fixed account and active status, the first page uses the following order.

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

In PostgreSQL, `EXPLAIN` presents the planned execution, whereas `EXPLAIN ANALYZE` executes the statement and reports actual execution information. For statements that modify data, execution has real effects unless an appropriate test setup and rollback strategy are used, and not all effects are necessarily transactional. Use a safe environment and understand the statement before running it. The plan can reveal scans, joins, sorts, row estimates and timing, but its interpretation requires context.

If a plan estimates ten rows and actually processes one million, an inaccurate estimate may cause a poor join or scan choice. Outdated statistics, skew, correlated columns and parameter-specific distributions are possible contributors. An apparently slow plan can also be correct for a different data distribution. Check actual versus estimated rows, buffers or I/O information where available, query parameters, lock waits and concurrent load. Do not infer that the database ignored a useful index merely because a sequential scan appears: for a small table or a query selecting most rows, a sequential scan can be cheaper.

Measure the complete application path as well as the query. A query may execute quickly after a long wait for a connection or a lock. Returning thousands of rows can shift cost into network transfer and deserialization. A query timer that begins after pool acquisition omits queue time; both measurements are useful when named clearly.

#### Indexes impose write costs

The insertion of a reservation entails maintenance of its indexes. Additional indexes can improve read paths and at the same time increase write work, storage use and maintenance overhead. A unique index can enforce a business invariant; an index used only for a rarely used report may have a different value. Evaluate the read benefit against actual write volume and operational budget.

Index creation on a busy table is a migration with database-specific locking and failure behavior. PostgreSQL's concurrent index build can reduce blocking of writes compared with a standard build, but it has restrictions and can leave an invalid index after certain failures. It cannot be treated as a generic zero-risk step. Consult the documentation for the deployed version and rehearse on representative data.

#### Investigate an N+1 access pattern

A handler may retrieve twenty reservations and subsequently perform a separate customer lookup for each. That is 21 database round trips for one page. A join or a batched lookup can reduce round trips, but the replacement must preserve authorization, handle missing records correctly and avoid unintentionally multiplying rows. A single enormous join can move too much data or create duplicate rows; a batch should have bounded size and a documented ordering strategy.

Measure query count per request, query and pool-wait duration, rows returned and end-to-end latency. If most of the latency comes from pool wait or serialization, reducing one query's execution time may have little effect. Compare before and after on the same data and concurrency, and check both error rate and business behavior. Query plans are evidence within that investigation, not the whole performance result.

#### Test semantics and plans separately

An integration test may verify pagination, authorization and the tie-breaker for identical timestamps against a fixed data set. A performance experiment can compare plans and latency on a representative larger data set. Rigidly asserting an exact query plan in a functional test is often brittle because a valid planner can choose a different plan as statistics, data or versions change. If a performance-sensitive invariant needs monitoring, define a measurable threshold and environment rather than assuming one plan string is universally correct.

See PostgreSQL's [using EXPLAIN](https://www.postgresql.org/docs/current/using-explain.html), [multicolumn indexes](https://www.postgresql.org/docs/current/indexes-multicolumn.html) and [CREATE INDEX](https://www.postgresql.org/docs/current/sql-createindex.html). SQL and planner behavior vary by database and version; these examples are a way to reason about a particular workload, not portable optimizer guarantees.

#### Analytical synthesis

An index is justified by the access pattern it supports and by the cost it imposes on writes and storage. The logical correctness of a paginated result is independent of the particular plan selected by the database. Both questions merit examination under representative conditions.

---

**[← Previous](#chapter-23) · [Index](#reading-index) · [Next →](#chapter-25)**

**[Back to volume contents](#volume-contents)**

---

## Chapter 25

**[Rust backend architecture · Formal academic edition](#reading-index) / 25 · Caches, consistency and stale observations / Entry 26 of 26**

**[← Previous](#chapter-24) · [Index](#reading-index) · Next →**

---

### 25 · Caches, consistency and stale observations

A cache exchanges some measure of freshness and operational simplicity for the advantage of faster or less expensive reads. Its correctness depends on which facts may be stale and for how long. A cached event description may be allowed to lag briefly; the claim that a seat is still available cannot be used as the sole authority for a reservation when competing clients can commit concurrently.

#### Choose what the cache means

Suppose that a service caches an event's title for five minutes. The documented behavior may allow a recently renamed event to display its old title until expiration. The database remains the source of the authoritative value, while the cache holds a copy with a freshness policy. A time-to-live bounds the age of a cache entry only relative to the cache's own expiration and refresh behavior; upstream replication lag, stale reloads and clock or implementation details can complicate an end-to-end freshness claim.

Seat availability presents a different requirement. The service may cache a view for display, but two users can act on the same view. The reservation transaction and its unique constraint must decide which write can commit. Showing “available” is a potentially stale observation; returning “reserved” after a successful transaction is a stronger claim. The API should present the distinction and handle a conflict gracefully when the view becomes stale.

#### The invalidate-after-write race

The cache-aside strategy first consults the cache, loads the value from the database upon a miss and thereafter stores the result. On update, the service commits to the database and invalidates the cache. But consider this interleaving:

1. Reader R misses and reads old value V1 from the database.
2. Writer W commits V2 and invalidates the cache.
3. R stores the previously read V1 in the cache after that invalidation.

The cache now holds V1 even though the invalidation happened after the database commit. A TTL may limit how long this stale value remains, but the invalidation alone did not guarantee freshness. A version-aware cache write, a coordinated protocol, or bypassing the cache for operations that require stronger consistency are possible approaches. Each needs an actual implementation and failure model; merely adding a version field without atomically checking it at the cache boundary does not prevent an older write from winning.

#### Work through a version-aware cache

Assume that the authoritative database assigns increasing revisions to each event. Reader R loads revision 7 after a miss. Writer W commits revision 8 and then invalidates the cache. If invalidation simply deletes the entry, R can still write revision 7 into the empty cache. Comparing only against the current cached value cannot detect the problem because the newer value has disappeared.

One possible protocol retains a revision marker when invalidating. W publishes a marker for revision 8, and R may install revision 7 only if an atomic cache operation permits it. A marker at revision 8 rejects that older fill. A later reader can load revision 8 and replace the marker under the same comparison rule.

The marker itself creates obligations. If it expires or is evicted before an older in-flight fill finishes, the old value can reappear. If W commits and crashes before publishing the marker, the cache can still be stale. A durable notification or reconciliation process can improve eventual convergence, while a read requiring the latest committed value needs a stronger protocol or a direct authoritative read. Specify the acceptable stale window, failure behavior and revision scope before choosing a mechanism. A version number by itself supplies none of these guarantees.

#### Stampedes and local coordination

Upon the expiry of a popular entry, numerous requests may miss simultaneously and initiate the same expensive load. A per-key single-flight mechanism allows one local task to load while others wait for its result. The loader must complete the shared state on success, failure or cancellation so waiters do not remain stuck forever. Failure caching, retry delay and a maximum wait need explicit policies. Local single-flight coordinates only one process; multiple replicas can still load the same key simultaneously.

Serving a stale value while refreshing can protect a dependency from a burst, but only if the data's freshness contract permits it. A bounded stale window, clear metrics and a fallback policy matter. For authorization decisions or rapidly changing access revocations, stale data can have security consequences; determine the acceptable policy with the actual identity system and product requirements. Do not use stale-if-error as an undocumented default for every data type.

#### Invalidation across replicas

Each instance may maintain an independent in-memory cache. An invalidation message sent to all replicas may be delayed, dropped or processed out of order depending on the transport. A restart can miss messages that were sent while the instance was offline. A shared cache reduces some coordination but becomes another dependency and still requires a consistency and failure policy. When its connection fails, decide whether to bypass it, serve bounded stale data, reject work or degrade a feature; bypassing can overload the database if every instance does it at once.

Versions can help consumers reject an older update after a newer one, provided version assignment and comparison have a well-defined ordering for that key. Do not compare wall-clock timestamps from unsynchronized hosts as though they automatically establish a total order. A database-assigned monotonic revision may be useful, but its scope, transaction boundary and overflow behavior must be specified.

#### Measure the tradeoff

The hit rate alone provides an incomplete account of the cache's behaviour. Record backend request rate, cache latency, entry age where measurable, load and refresh failures, evictions and the rate of stale responses when the system can observe them. A 99% hit rate can hide a correctness problem if the remaining 1% causes a synchronized surge or if popular entries are systematically stale. Test cold starts, simultaneous misses, invalidation races and cache outages against the documented contract.

The correct design follows the value's role. A cached display can be eventually consistent within an explicit tolerance; a transactional write must still enforce its durable invariant; a security decision needs a deliberate freshness and revocation policy. Caching improves performance only when the cost, failure modes and meaning of a stale answer are acceptable for that particular operation.

[Redis's cache-aside guide](https://redis.io/docs/latest/develop/use-cases/cache-aside/) describes the read and invalidation pattern. [Redis client-side caching documentation](https://redis.io/docs/latest/develop/clients/client-side-caching/) explains invalidation tracking and its connection behavior. The revision-marker protocol above is a design example whose atomic operations and recovery rules must be implemented separately.

#### Analytical synthesis

The acceptable age of a cached value depends upon the contract of the operation that consumes it. A stale title may be tolerable, while a claim of seat availability cannot establish a reservation invariant. Revision-aware coordination must account for invalidation races and the scope of the stored revision.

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
