# Rust backend architecture · Victorian reading edition · Complete volume

This complete volume collects the reading index, every chapter and all Markdown appendices and lab notes. Links between included documents lead to sections of this volume. Linked source files and external references remain available at their original locations.

## Volume contents

- [Reading index](#reading-index)
- [Chapter 00 · Prologue — The offices of a Rust backend](#chapter-00)
- [Chapter 01 · Of futures, polling and tasks](#chapter-01)
- [Chapter 02 · Of the common register and its locks](#chapter-02)
- [Chapter 03 · Of deadlines, cancellation and the unanswered letter](#chapter-03)
- [Chapter 04 · Of ownership and the bounds of the domain](#chapter-04)
- [Chapter 05 · Of transactions and the contention of writers](#chapter-05)
- [Chapter 06 · Of delay, saturation and the evidence of measures](#chapter-06)
- [Chapter 07 · Of repeatable trials and the judgment of evidence](#chapter-07)
- [Chapter 08 · The reservation service from reception to recovery](#chapter-08)
- [Chapter 09 · From futures to the scheduling of tasks](#chapter-09)
- [Chapter 10 · Of bounded concurrency and the press of work](#chapter-10)
- [Chapter 11 · Of cancellation, the ownership of tasks and shutdown](#chapter-11)
- [Chapter 12 · Of reproducible builds and trustworthy trials](#chapter-12)
- [Chapter 13 · Of ownership, lifetimes and the modelling of the domain](#chapter-13)
- [Chapter 14 · Of the several kinds of error at a service boundary](#chapter-14)
- [Chapter 15 · Of HTTP contracts, validation and the meaning of repetition](#chapter-15)
- [Chapter 16 · Of transactions, isolation and the preservation of a rule](#chapter-16)
- [Chapter 17 · Of changing schemas and the coexistence of versions](#chapter-17)
- [Chapter 18 · Of observability and the measures of service](#chapter-18)
- [Chapter 19 · Of the investigation of performance](#chapter-19)
- [Chapter 20 · Of identity, authority and the ordering of operations](#chapter-20)
- [Chapter 21 · Of durable work and the repetition of delivery](#chapter-21)
- [Chapter 22 · An account of the service as a whole](#chapter-22)
- [Chapter 23 · Of channels, workers and the ownership of work](#chapter-23)
- [Chapter 24 · Of query plans, indexes and the order of pages](#chapter-24)
- [Chapter 25 · Of caches and the uncertainty of a copied observation](#chapter-25)

---

## Reading index

### Rust backend architecture · Victorian reading edition

[Complete Markdown volume](#rust-backend-architecture--victorian-reading-edition--complete-volume)

English · Nineteenth-century Victorian literary register

The reader is invited to follow the fortunes of a reservation through the offices of a modern service. What appears at the public door as a simple inquiry proves, in the keeping of the several registers, a matter of ownership, time, authority and evidence.

This companion to the [contemporary reading edition](../T76-rust-backend/README.md) covers the same 26 entries of [T76](../../docs/T76-rust-backend-architecture.md). Its prose adopts a Victorian literary manner. The technical vocabulary, code, SQL and documented limits retain their modern meanings. The imagined theatre is an illustration of present-day engineering.

Begin with the prologue for orientation, or return to a particular subject through the table. The [proficiency criteria](../../docs/proficiency/T76-rust-backend-architecture.md) and the separate assessments remain in their usual places. Reading either edition does not establish a proficiency grade. Existing assessment results and their history are unchanged.

#### Order of the volume

| Victorian chapter | Contemporary subject |
| --- | --- |
| [00 · Prologue — The offices of a Rust backend](#chapter-00) | Prologue — What Rust backend architecture involves |
| [01 · Of futures, polling and tasks](#chapter-01) | Futures, polling and tasks |
| [02 · Of the common register and its locks](#chapter-02) | Shared state, locks and ownership |
| [03 · Of deadlines, cancellation and the unanswered letter](#chapter-03) | Deadlines, cancellation and uncertain outcomes |
| [04 · Of ownership and the bounds of the domain](#chapter-04) | Ownership and service boundaries |
| [05 · Of transactions and the contention of writers](#chapter-05) | Transactions and concurrent writers |
| [06 · Of delay, saturation and the evidence of measures](#chapter-06) | Latency, saturation and diagnosis |
| [07 · Of repeatable trials and the judgment of evidence](#chapter-07) | Repeatable tests and technical evaluation |
| [08 · The reservation service from reception to recovery](#chapter-08) | A reservation service from request to recovery |
| [09 · From futures to the scheduling of tasks](#chapter-09) | From futures to scheduled tasks |
| [10 · Of bounded concurrency and the press of work](#chapter-10) | Bounded concurrency and overload |
| [11 · Of cancellation, the ownership of tasks and shutdown](#chapter-11) | Cancellation, task ownership and shutdown |
| [12 · Of reproducible builds and trustworthy trials](#chapter-12) | Reproducible builds and trustworthy tests |
| [13 · Of ownership, lifetimes and the modelling of the domain](#chapter-13) | Ownership, lifetimes and domain models |
| [14 · Of the several kinds of error at a service boundary](#chapter-14) | Typed errors across service boundaries |
| [15 · Of HTTP contracts, validation and the meaning of repetition](#chapter-15) | HTTP contracts, validation and retry semantics |
| [16 · Of transactions, isolation and the preservation of a rule](#chapter-16) | Transactions, isolation and concurrent invariants |
| [17 · Of changing schemas and the coexistence of versions](#chapter-17) | Schema evolution and mixed-version deployments |
| [18 · Of observability and the measures of service](#chapter-18) | Observability: signals, context and service objectives |
| [19 · Of the investigation of performance](#chapter-19) | Performance investigation and capacity decisions |
| [20 · Of identity, authority and the ordering of operations](#chapter-20) | Service identity, authorization and operational configuration |
| [21 · Of durable work and the repetition of delivery](#chapter-21) | Durable work, outboxes and duplicate delivery |
| [22 · An account of the service as a whole](#chapter-22) | An integrated service design and review |
| [23 · Of channels, workers and the ownership of work](#chapter-23) | Channels, workers and ownership of shared work |
| [24 · Of query plans, indexes and the order of pages](#chapter-24) | Query plans, indexes and data access patterns |
| [25 · Of caches and the uncertainty of a copied observation](#chapter-25) | Caches, consistency and stale observations |

#### Working examples and verification

The [reservation lab](../T76-rust-backend/examples/reservation-lab/README.md), [Tokio cancellation lab](../T76-rust-backend/examples/tokio-cancellation/README.md) and [PostgreSQL transaction lab](../T76-rust-backend/examples/postgres-transactions/README.md) remain the runnable companions. Schematic passages are marked in their code fences. The [coverage review](../T76-rust-backend/coverage-review.md) and [verification notes](../T76-rust-backend/verification.md) describe the original labs and their limits.

The [contemporary index](../T76-rust-backend/README.md) maps the chapters to the track competencies. The two editions share examples and references, and each may be read in its own order.

**[Back to volume contents](#volume-contents)**

---

## Chapter 00

**[Victorian reading edition](#reading-index) / 00 · Entry 1 of 26**

**[← Index](#reading-index) · [Index](#reading-index) · [Next →](#chapter-01)**

### 00 · Prologue — The offices of a Rust backend

Of the many offices in which a modern service is employed, none affords a plainer view of its difficulties than the humble office of keeping a reservation.

#### The office behind the request

Imagine the office of a theatre, at the hour when its doors are about to open. A patron asks for a particular seat. The clerk must discover whether the seat exists, whether the patron may claim it, and whether another clerk has already entered a name against it. A second clerk, working at the next desk, may receive the same request. The difficulty lies in the interval between looking at the register and making the entry.

A network service encounters this difficulty in a less visible form. An HTTP request arrives at one of several processes. The process parses the request, establishes the caller's authority, applies the rules of the domain and asks a database to record the result. It may then send a response which never reaches the caller. The register may stand in perfect order, whilst the patron, to whom no answer has been delivered, remains in doubt of the result.

Rust supplies means of describing the ownership of values and the conditions under which they may be shared. Its type system can distinguish an unexamined string from a validated seat label. Its synchronization primitives can protect a register held in one process. Neither the compiler nor a local lock can compel another process to consult that register. For a rule that must hold across the whole service, the place of enforcement must be chosen with care.

#### How the problem acquired its present form

The study of concurrent computation long preceded the present fashion for network services. In 1978 C. A. R. Hoare described a model in which sequential processes communicate explicitly through input and output. The model made the exchange of information part of the structure of a program. A modern Rust channel shares that concern, although its buffering and scheduling rules need not resemble those of Hoare's model.

Herlihy and Wing subsequently developed linearizability as a way of reasoning about concurrent objects. In a linearizable history, each operation can be understood as taking effect at some point between its invocation and its response, with the resulting order respecting real time. In a process-local reservation book, the insertion or the decision that a seat is taken can furnish such a point, provided every relevant access uses the same lock. The argument ends at the boundary of that object.

Rust 1.39 stabilized async and await in 2019. A computation may now suspend while waiting for a socket, allowing an executor to poll other ready work. The economy in worker threads is considerable in suitable workloads. It brings questions of ownership, cancellation and admission which an ordinary sequence of function calls can more readily conceal.

#### The route through the volume

Some acquaintance with functions, structs and ordinary control flow will make the first chapters more agreeable. Chapters 01 through 08 introduce futures, shared state, cancellation, domain boundaries, transactions, measurement and testing. The reservation service gathers these ideas into a single account. Chapters 09 through 12 return to scheduling, overload, shutdown and reproducible delivery with a closer examination of their mechanisms.

Chapters 13 through 22 follow ownership into public interfaces, errors, HTTP contracts, isolation, migrations, observability, performance, security and durable work. An integrated review considers the service as a whole. The final three chapters examine workers, query plans and caches. The companion labs supply runnable examples, with their limitations recorded in the original edition's verification notes.

This edition teaches the same modern subject in a deliberately nineteenth-century literary register. Its theatre is an illustration, not a claim that the machinery belonged to the Victorian period. The technical terms retain their current meanings. Reading the volume does not establish a proficiency grade, and the separate assessments remain available in the study catalog.

#### The reader's working papers

The volume supposes a reader who can follow a function and distinguish a value from a reference. One need not have administered a database. When a term first becomes necessary, we shall give it a meaning in the course of the inquiry. Keep the original code papers beside the account. They are deliberately small, and some are sketches whose missing surroundings are indicated. The runnable laboratories supply those surroundings where available.

In reading an example, ask three questions. What is the fact upon which the next decision depends? Who may change that fact before the decision takes effect? What evidence would distinguish a completed operation from one whose answer has merely been lost? The answers alter as we pass from a value in memory to a transaction, and thence to another service. The modest compass of the first example must not deceive us as to the reach of the last.

This companion preserves the sequence and technical examples of the contemporary edition. Its historical manner is an experiment in exposition. Where a current library or database is concerned, consult the documentation cited for the version in use. The reading pages and the assessment records remain independently accessible, so that a reader may return to an earlier attempt while studying a later chapter.

#### Authorities and related examples

- [Herlihy and Wing's work on linearizability](https://www.cs.columbia.edu/~wing/publications/CMU-CS-90-151.pdf)
- [Rust's async/await RFC](https://rust-lang.github.io/rfcs/2394-async_await.html)
- [Rust 1.39 release discussion](https://blog.rust-lang.org/2019/11/07/Async-await-stable)
- [Hoare's 1978 paper on communicating sequential processes](https://www.cs.cmu.edu/afs/cs/user/crary/www/819-f09/Hoare78.pdf)
- [The Rust Book on concurrency](https://doc.rust-lang.org/book/ch16-00-concurrency.html)
- [Tokio's tutorial](https://tokio.rs/tokio/tutorial)
- [PostgreSQL transaction documentation](https://www.postgresql.org/docs/current/tutorial-transactions.html)
- [Contemporary edition of this chapter](../T76-rust-backend/00-prologue.md)

---

**[← Index](#reading-index) · [Index](#reading-index) · [Next →](#chapter-01)**

**[Back to volume contents](#volume-contents)**

---

## Chapter 01

**[Victorian reading edition](#reading-index) / 01 · Entry 2 of 26**

**[← Previous](#chapter-00) · [Index](#reading-index) · [Next →](#chapter-02)**

### 01 · Of futures, polling and tasks

An inquiry may be prepared in every particular before the labour of answering it has commenced. In Rust, a call to an async function similarly produces a future. The body of that function makes progress when the future is polled. The distinction is useful because a caller may arrange work before deciding when to drive it.

#### The act of polling

In the first working paper below, calling double with seven constructs a future. The await in total drives it as part of the enclosing future. Once polled, double can return fourteen immediately, and total can return fifteen. There need be no suspension between these steps. For arbitrary inputs the multiplication also raises an overflow question, whose answer depends on the operation and build settings.

The poll operation returns either Ready with a value or Pending. In the latter case the future must arrange for the current task to be woken when progress may become possible. A wakeup invites another poll. Whether the operation can then be completed is a question which the future must examine afresh.

Suppose a socket has no bytes available. The I/O machinery registers interest in readiness and the task returns control to the executor. When readiness is reported, the task may be polled again. Another attempt can still find no progress possible. A custom future must take particular care that a change between checking readiness and registering the waker is not lost.

#### The order of inquiries

In the second paper, load_pair awaits the left inquiry before calling the right. If the first takes 120 milliseconds and the second 80, their waits add to approximately 200 milliseconds, apart from other work. The names of the two loading functions stand for application operations. Their definitions are omitted from the schematic example.

When the inquiries are independent, Tokio's join macro can poll both within the same task. Their waits may overlap, bringing the elapsed time nearer the longer wait. A shared connection pool or a long synchronous calculation can defeat that expectation. Awaiting one future after another is still the right choice when the second needs the first result.

#### Tasks and the workers that serve them

An await does not itself create a task. A spawned Tokio task is independently scheduled and may move between worker threads when its type permits. The multithreaded spawn interface requires a Send future with a sufficiently long lifetime. Moving a reference into an async block does not lengthen the life of the value to which it refers.

A task which computes for a long interval without yielding can delay its neighbors. A blocking file or network call can occupy the worker throughout the wait. Tokio provides spawn_blocking for such operations, but its blocking pool has limits and a running closure cannot generally be stopped by aborting its handle. Sustained CPU work also needs an explicit concurrency budget.

Finally, a join handle gives its owner a means of observing the spawned task. Dropping that handle detaches the task in Tokio. The work may continue after the request which initiated it has gone away. An orderly service therefore records who is to observe its completion and who is responsible for its shutdown.

#### An experiment with the first paper

Read the small arithmetic example twice. In the first reading, follow the construction of the outer future and notice which expressions are inside its body. In the second, follow the poll which reaches the inner future. The value fourteen is obtained from the argument seven, and the outer addition produces fifteen. Merely constructing the outer future does not perform that arithmetic. Arguments supplied to the call may, of course, have been evaluated already.

For a more searching trial, imagine that the inner operation must wait for a reply. The outer future retains enough state to continue from the suspension point. It does not begin the whole function afresh on every poll. A hand-written implementation must obey the polling contract, including the handling of wakeups. Ordinary application code can usually rely upon futures supplied by the runtime and its libraries.

#### Distinguish suspension from scheduling

A future may be polled and finish without yielding. An await upon a ready value can pass immediately to the next statement. Conversely, a task may yield for reasons other than an external I/O wait. Here we must keep two accounts, one of the computation represented by the future, the other of the runtime’s decision to poll the enclosing task.

To compare the sequential and joined papers, first ask whether either operation requires the other's result. Then consider resource contention. Two independent calls which each need the sole available database connection cannot both occupy it at once. The ideal arithmetic of overlapping waits is a prediction under assumptions, and a measurement should state whether those assumptions held.

#### Working papers

The first paper is self-contained arithmetic. The second is schematic and presumes the loading functions and Tokio environment described above.

```rust
async fn double(value: u32) -> u32 {
    value * 2
}

async fn total() -> u32 {
    let future = double(7);
    future.await + 1
}
```

```rust,ignore
// Schematic: load_left and load_right stand for application functions.
async fn load_pair() -> (u32, u32) {
    let left = load_left().await;
    let right = load_right().await;
    (left, right)
}
```

#### Authorities and related examples

- [The Rust async book](https://rust-lang.github.io/async-book/)
- [Tokio's spawning chapter](https://tokio.rs/tokio/tutorial/spawning)
- [Contemporary edition of this chapter](../T76-rust-backend/01-futures.md)

---

**[← Previous](#chapter-00) · [Index](#reading-index) · [Next →](#chapter-02)**

**[Back to volume contents](#volume-contents)**

---

## Chapter 02

**[Victorian reading edition](#reading-index) / 02 · Entry 3 of 26**

**[← Previous](#chapter-01) · [Index](#reading-index) · [Next →](#chapter-03)**

### 02 · Of the common register and its locks

There is a small but consequential interval between consulting a common register and making an entry therein. The question concerns the compass of the clerk’s exclusive charge, and the length of time for which that charge must endure.

#### Ownership and the guard

An Arc gives several owners access to the same allocation. To clone the Arc is to add an owner, without copying the underlying value. The thread-safety of that value still matters. An Arc by itself does not grant permission to mutate it freely.

A mutex gives its guard exclusive access until the guard is dropped. In the counter example below, the increment takes place while the guard is held. The guard leaves scope when the function returns. The example treats a poisoned lock as a failure and assumes the counter will not overflow. A service must decide what it will do when either assumption is false.

A read-write lock admits several readers or one writer. Its benefit depends on the duration and frequency of those accesses. An atomic counter can serve an independent statistic, provided the increment is an atomic read-modify-write operation. Two separate atomic operations, one to read and one to write, may still lose an increment. Relaxed ordering can be sufficient for an independent statistic, while publication of unrelated state requires a suitable ordering argument.

#### The interval that must be protected

Suppose two clerks each read that A7 is free, release the register, and then enter their respective names. Every individual access may have been protected, yet the rule of one reservation per seat has been broken. The check and the insertion must therefore lie within the same protected interval, lest the very fact upon which the second act depends be altered in the meantime. Conversely, there is little reason to hold the lock while formatting a response after the decision is complete.

The compiler prevents data races in safe Rust, but a stale decision remains a logical possibility. The process-local reservation lab places the check and insertion under one mutex. Other processes do not share that mutex and must rely on an appropriate database constraint.

#### Leaving the room before the letter is sent

The second example copies a name while holding the guard, then releases the guard before awaiting publication. If publication were a network operation, other callers could meanwhile use the register. The copy is a snapshot. It may no longer be current when the publication finishes.

Where freshness matters, a version can accompany the value. A task reads both, computes outside the lock, and then checks the version and writes under the same lock. Every relevant update must advance the version, and reuse or wraparound requires care. A failed comparison demands a fresh decision.

An async mutex permits a task to await acquisition without blocking a worker thread. Holding it through a slow operation may still serialize every caller. For a cache miss, a per-key in-flight record can let one task load the value while others await it. Failure and cancellation must complete or remove the record, lest the waiting callers be left indefinitely. This coordination remains local to the process.

#### The scope of the guard

In the counter paper, follow the declaration of the guard and the expression which changes the count. The lock remains held until the guard is dropped. A small block can make that interval visible. If an early return occurs, ordinary scope-based destruction releases the guard. A poisoned standard mutex reports that a panic occurred while the lock was held. Recovering the contained value requires a judgment about the invariant which may have been interrupted.

Consider a ledger with a count and a set of occupied seats. Making the count atomic and protecting the set with a mutex does not make a joint update atomic. An observer might see the new count and the old set. If the pair must agree at every observation, protect their relationship within one appropriate synchronization boundary or design a protocol which explicitly permits intermediate states.

#### When the work outlives the guard

Suppose a task copies a record and sends a notice after releasing the lock. The copy allows other tasks to proceed, but the record may change while the notice is in transit. If the notice describes the earlier event, include its revision and time. If it claims to describe the present state, decide how that claim is to be checked. A fresh check can itself become stale immediately afterward.

Try the versioned update with two tasks that read the same revision. The first commits an update and advances the revision. The second must reject its stale comparison and reconsider the operation. A version that changes only on some relevant writes cannot provide this protection. The same caution applies if identifiers or revisions are reused.

#### Working papers

The first paper protects an increment. The second illustrates taking a snapshot before an asynchronous publication.

```rust
use std::sync::{Arc, Mutex};

fn increment(counter: &Arc<Mutex<u64>>) {
    let mut value = counter.lock().expect("counter lock poisoned");
    *value += 1;
}
```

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

#### Authorities and related examples

- [Tokio's shared-state discussion](https://tokio.rs/tokio/tutorial/shared-state)
- [The Rust Book](https://doc.rust-lang.org/book/ch16-03-shared-state.html)
- [reservation lab](../T76-rust-backend/examples/reservation-lab/README.md)
- [Contemporary edition of this chapter](../T76-rust-backend/02-shared-state.md)

---

**[← Previous](#chapter-01) · [Index](#reading-index) · [Next →](#chapter-03)**

**[Back to volume contents](#volume-contents)**

---

## Chapter 03

**[Victorian reading edition](#reading-index) / 03 · Entry 4 of 26**

**[← Previous](#chapter-02) · [Index](#reading-index) · [Next →](#chapter-04)**

### 03 · Of deadlines, cancellation and the unanswered letter

Of the uncertainties attending an exchange of messages, perhaps the most troublesome is the silence which follows a completed act. The absence of an answer tells the sender something about the wait, and very little about what the recipient has done. The distinction is the beginning of sound cancellation design.

#### What the timeout observes

A service sends a ledger write to another system. The remote system commits it, but the reply is delayed. The caller's deadline expires. If it now sends the same operation with a new identifier, a second entry may be created. The timeout has set a term to the caller’s patience. The first write, meanwhile, may remain in full force.

Dropping an ordinary Rust future releases the local values it owns according to their implementations. A partially transmitted request may already have crossed the process boundary. A spawned task may also outlive the future that waited for it. Tokio's join handle can be dropped without stopping the task, while abort requests cancellation of an async task. A blocking closure already running generally cannot be stopped in this fashion.

Some operations are safe to cancel and recreate within a select loop. Others may have consumed bytes or written part of a message before their local state was dropped. The documentation of the particular operation determines what progress survives. The protocol must retain any state that is needed for a safe continuation.

#### One deadline for the whole journey

Suppose a request has 500 milliseconds to reach a result. Validation and queueing have consumed 80. At most 420 remain, and some of that time must be reserved for the response. Giving each of three successive calls a fresh 500 milliseconds can exceed the original budget considerably.

A deadline is an absolute point in the chosen clock's time scale. A timeout often describes the duration of one wait. Carrying the remaining budget through the service makes the total easier to account for. A retry draws upon that same allowance, however fresh the inquiry may appear to the caller.

#### A record of the operation

For a ledger write, the caller can retain one key for the logical operation. The service records the key, the meaning of the request and its outcome in the same transaction as the ledger entry. A matching retry returns the stored outcome. Reusing the key with different input is rejected. Once the record expires, the service may no longer recognize an old retry.

An external payment provider lies outside this local transaction. Its own documented idempotency protocol, if available, and a durable record of uncertain attempts are needed for reconciliation. A local success marker alone cannot establish what happened at the provider.

#### The cost of repeated inquiries

An immediate retry adds traffic at the very moment a dependency may be struggling. Bounded exponential backoff increases the interval between attempts, while jitter prevents many callers from returning together. Neither creates capacity. The service must also bound admission and define which outcomes may safely be retried. A maximum attempt count or shared deadline prevents an unsuccessful inquiry from continuing without end.

#### The cancellation point

Imagine a reader consuming the first half of a framed message when another branch of a selection becomes ready. If the unfinished read is dropped and recreated without preserving the consumed bytes, the next attempt may interpret the second half as the beginning of a new frame. Whether this can happen depends upon the exact API. Check the cancellation-safety documentation for the operation and runtime version in use.

A spawned task presents a different question. Its handle is an observation and control mechanism. Dropping the handle in Tokio detaches the task. An abort request to an async task takes effect when the runtime can cancel it, and a running blocking closure generally continues. Arrange for the task owner to observe completion when the outcome matters.

#### A deadline in the caller's account

A retry should consume the same remaining time as the original attempt. At each boundary, compare the current monotonic time with the deadline and allow for the work still required to return an answer. Across machines, a local monotonic instant cannot simply be transmitted as a universally meaningful timestamp. Use a protocol that defines how remaining time or wall-clock deadlines are conveyed and how clock uncertainty is handled.

In a test, withhold the response only after recording the commit. Then repeat the original key. A test which merely delays the start of the first write examines a different case. Record the recovered outcome and the number of durable effects, for a timeout by itself establishes neither.

#### Authorities and related examples

- [Tokio's join handle documentation](https://docs.rs/tokio/latest/tokio/task/struct.JoinHandle.html)
- [Tokio's select tutorial](https://tokio.rs/tokio/tutorial/select)
- [HTTP semantics](https://www.rfc-editor.org/rfc/rfc9110.html#section-9.2)
- [Tokio cancellation lab](../T76-rust-backend/examples/tokio-cancellation/README.md)
- [Contemporary edition of this chapter](../T76-rust-backend/03-cancellation.md)

---

**[← Previous](#chapter-02) · [Index](#reading-index) · [Next →](#chapter-04)**

**[Back to volume contents](#volume-contents)**

---

## Chapter 04

**[Victorian reading edition](#reading-index) / 04 · Entry 5 of 26**

**[← Previous](#chapter-03) · [Index](#reading-index) · [Next →](#chapter-05)**

### 04 · Of ownership and the bounds of the domain

A distinction familiar to the keeper of papers acquires, in the language of Rust, a singular precision. The clerk who must keep the name after the slip has been destroyed needs an enduring record. Rust gives this ordinary distinction a precise form.

#### Borrowed and owned values

A string slice, written &str, is a view into text owned elsewhere. A String owns its buffer. In the reservation example below, make_reservation borrows the input and copies it into an owned field. The caller may subsequently release the original buffer. If the caller already owns a String and has no further use for it, an interface accepting that String can transfer ownership without copying the text.

A lifetime describes the relation between a reference and the data to which it may have access. No annotation can furnish a temporary value with an additional hour of existence. A background task which may continue after a request ends must own the data it needs, or share an owner whose lifetime is sufficient. Moving a short-lived reference into the task leaves its referent short-lived.

#### The boundary of the domain

An HTTP handler knows about headers, status codes and request bodies. A reservation rule concerns the meaning of a seat and the circumstances in which it may be reserved. If that rule depends directly on a web framework's request type, a command-line caller or background worker must either adopt the framework or duplicate the rule.

A domain operation can instead accept a validated value and return a domain result. Every entry point then passes through the same rule. The transport translates a conflict into the documented response, while a storage failure receives a different treatment. Validation of a label's syntax does not establish that the seat exists or that the caller may reserve it.

#### Errors as part of the promise

The error enum below distinguishes an invalid seat, an existing reservation and unavailable storage. A Result carries either a successful value or an error. These cases lead to different decisions. Correcting a malformed label may help, whereas repeating an unchanged request during a storage outage may only add load.

A public library may mark an enum non-exhaustive to permit future variants. A downstream match must then include a fallback. This gives the library room to evolve, while requiring callers to decide how an unfamiliar error will be handled.

#### Crates and responsibilities

A workspace might contain a domain crate, a service crate and a storage adapter. The service wires the interfaces together, the domain owns the rules, and the adapter translates database operations. Each additional crate also adds a boundary to maintain. A split is useful when it controls dependencies or supports independent reuse. Where the parts change together, a module boundary may serve more simply.

#### A value at the entrance

Consider a seat label which must contain a row letter followed by a number within the theatre's supported range. A parser can construct a seat value only after the syntax and range have been checked. Its fields may remain private so that callers cannot manufacture an invalid value through an ordinary public constructor. A deserializer must use the same validation path. Otherwise the apparent guarantee is lost at the very entrance where it was meant to be established.

There is a difference between an invalid label and a valid label which names no seat in a particular event. The first can be decided from the label's rules. The second requires event data. Keeping these decisions separate makes it possible to test the parser without a database and the reservation policy with a controlled event.

#### An interface which permits change

A function accepting a borrowed string may copy it into its result. A function accepting an owned string can take the allocation from the caller. Choose according to the use of the value and the costs which matter, and document whether the returned object retains a borrow. A lifetime parameter describes a relationship which the compiler checks. It supplies no additional storage.

A storage adapter may translate a driver error into a service error while retaining diagnostic context for operators. Public responses should expose only the information promised by the interface. A library's non-exhaustive error type allows new cases, so a downstream caller needs a deliberate fallback. Test that fallback without making an unknown failure appear to be a successful reservation.

#### Working papers

The first paper illustrates a borrowed input and an owned field. The second separates domain errors at the service boundary.

```rust
struct Reservation {
    seat: String,
}

fn make_reservation(seat: &str) -> Reservation {
    Reservation { seat: seat.to_owned() }
}
```

```rust
enum ReservationError {
    InvalidSeat,
    AlreadyReserved,
    StorageUnavailable,
}
```

#### Authorities and related examples

- [The Rust Book on ownership](https://doc.rust-lang.org/book/ch04-00-understanding-ownership.html)
- [recoverable errors](https://doc.rust-lang.org/book/ch09-02-recoverable-errors-with-result.html)
- [Contemporary edition of this chapter](../T76-rust-backend/04-domain-boundaries.md)

---

**[← Previous](#chapter-03) · [Index](#reading-index) · [Next →](#chapter-05)**

**[Back to volume contents](#volume-contents)**

---

## Chapter 05

**[Victorian reading edition](#reading-index) / 05 · Entry 6 of 26**

**[← Previous](#chapter-04) · [Index](#reading-index) · [Next →](#chapter-06)**

### 05 · Of transactions and the contention of writers

It is possible for two clerks, each having made a perfectly truthful observation, to enter upon the register a palpable contradiction. At the instant of looking, each has reported the truth. Should both then enter a reservation, the register itself will bear witness to a contradiction. The remedy must reach the place where all writers meet.

#### A constraint upon the record

The first SQL paper defines a unique, non-null seat column. PostgreSQL coordinates conflicting inserts so that two rows with the same key cannot both commit. If one transaction has not yet finished, another may wait. A commit by the first can produce a conflict for the second, while a rollback may allow the second to proceed.

A real theatre has more than one performance. The key must then include the event as well as the seat, and the schema must express the intended meaning of canceled reservations. A process-local mutex protects only the callers sharing it. Administrative scripts and other service instances are outside that protection.

#### Transactions and guarded changes

A transaction groups changes that commit or roll back together. If a reservation and its inventory count must agree, both belong in the same transaction. Isolation determines what concurrent statements can observe and which histories may succeed.

Under PostgreSQL Read Committed, a plain query sees data committed before that statement began, together with its own transaction's changes. A later query may see a newer state. Two transactions which separately read a quota and then insert usage can therefore both act on an obsolete decision.

The second SQL paper puts the condition used < capacity into the update itself. If the row is returned, the transaction may insert the associated usage record. If no row is returned, the account may be absent or its quota exhausted. The application must distinguish those cases if its contract requires it. All writers must preserve the assumptions about the quota row.

Serializable isolation offers another approach. PostgreSQL may abort a transaction whose concurrent history cannot be reconciled with a serial execution. The application retries the whole transaction, including its reads, within a bounded policy. An external side effect performed before the abort may already have happened.

#### A name for the logical request

A unique idempotency key can identify a request across retries. Its scope should include the relevant caller and operation. The service records the request's meaning and outcome with the business change in one transaction. A matching retry can then recover the result, while a different payload under the same key must be rejected.

The key itself can be contested by concurrent requests. A read followed by an unprotected insert repeats the clerks' original mistake. A uniqueness constraint and a defined conflict path are needed for the key as well. Retention sets the period during which the service can recognize a retry. No local transaction can by itself make an independent provider's action atomic.

#### The constraint as a witness

The first SQL paper uses a unique, non-null seat. The non-null requirement matters because the ordinary uniqueness behavior of PostgreSQL allows multiple null values. For a theatre with several events, the intended key would ordinarily include the event. If canceled reservations remain in the table, decide whether uniqueness applies to all rows or only to active ones. A partial unique index may express the latter rule, subject to the precise schema and database behavior.

Let transaction A insert the contested key and remain open. Transaction B's insertion may wait for A's outcome. If A commits, B encounters the uniqueness conflict. If A rolls back, B may proceed. A test should exercise both outcomes and impose a deadline so that an abandoned transaction cannot hang the suite.

#### The guarded counter

The second paper places the quota condition in the update. Suppose capacity is two and used is one. Two callers attempt the update. A successful update returns the new value, and the associated usage entry belongs in the same transaction. The competing update must satisfy the condition against the row version it is permitted to update. A returned row is the witness of success. If no row is returned, its absence must be interpreted according to the contract of the application.

The argument assumes the counter is initialized correctly and every relevant writer follows the rule. An administrative update which bypasses it can break the invariant. Where the invariant spans a set of rows or a predicate, a single guarded row may be insufficient. Choose constraints, explicit locking or serializable transactions according to the rule, and test the competing histories.

#### Working papers

The first paper places uniqueness in the schema. The second puts the quota test in the update itself.

```sql
CREATE TABLE reservations (
    reservation_id bigint GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    seat text NOT NULL UNIQUE
);
```

```sql
UPDATE quotas
SET used = used + 1
WHERE account_id = $1 AND used < capacity
RETURNING used;
```

#### Authorities and related examples

- [PostgreSQL's transaction tutorial](https://www.postgresql.org/docs/current/tutorial-transactions.html)
- [constraints](https://www.postgresql.org/docs/current/ddl-constraints.html)
- [isolation documentation](https://www.postgresql.org/docs/current/transaction-iso.html)
- [Contemporary edition of this chapter](../T76-rust-backend/05-data-correctness.md)

---

**[← Previous](#chapter-04) · [Index](#reading-index) · [Next →](#chapter-06)**

**[Back to volume contents](#volume-contents)**

---

## Chapter 06

**[Victorian reading edition](#reading-index) / 06 · Entry 7 of 26**

**[← Previous](#chapter-05) · [Index](#reading-index) · [Next →](#chapter-07)**

### 06 · Of delay, saturation and the evidence of measures

The average, that convenient historian of a multitude of requests, is apt to pass over in silence the longest and most instructive of their delays. The average may leave the longest and most troublesome waits almost invisible. A service's measurements must preserve enough of the distribution to reveal them.

#### The measures and their boundaries

Latency is the time between two specified points. Throughput is completed work per unit of time, and error rate is the proportion classified as failures. Much depends upon the points at which the reckoning begins and ends, and upon the classification of the several outcomes. A query timer beginning after a connection is obtained excludes the wait for that connection.

Suppose nine requests take about 20 milliseconds each and one takes 400. The mean is about 58 milliseconds, while the median remains near 20. Neither figure does justice, by itself, to the experience of the person who waited 400 milliseconds. A p99 summarizes a high point in the observed distribution, but ten observations give little confidence about a stable tail. Record sample counts and windows with the percentile.

Averages of instance p99 values do not generally yield the fleet p99. Compatible histograms or another representation of the combined distribution are needed. Even a good aggregate can conceal a troubled endpoint or region.

#### Following the delay

Suppose the median remains near 40 milliseconds while p99 grows from 120 to 900. These are illustrative figures. They suggest that some requests encounter an additional delay. A trace may divide a request into admission, connection acquisition, query execution and response handling. If acquisition grows while query execution remains steady, pool saturation becomes a plausible explanation.

The explanation must be tested against other evidence. Inspect active connections, queue age, database workload and the mix of requests. A change in the proportion of expensive operations can alter the overall percentile without changing any individual operation's speed.

#### Limits and evidence

An unbounded queue can accept work faster than it completes it until memory or another resource is exhausted. A bounded queue makes overload visible and permits an explicit choice to reject or defer work. Increasing the connection pool may merely move the bottleneck into the database.

Metrics summarize a population, traces connect operations for a request, and logs record events with context. Correlation identifiers can connect these views. Credentials and unnecessary personal information should not be placed in logs. Record the hypothesis, the observation and the result of a change. A lower queue wait accompanied by higher database latency may reveal that the difficulty has moved.

#### A worked reading of the tail

Take ten observations, nine at 20 milliseconds and one at 400. The sum is 580 milliseconds and the mean is 58. The median is 20. Under a nearest-rank convention the 99th percentile is the slowest observation, 400. With so few observations the estimate is unstable. A report should name the convention, window and count, and should avoid making a claim about a long-run tail from this small sample.

Now divide the requests between two instances. If one instance serves most of the traffic, giving both instance percentiles equal weight loses the population sizes and the shape within each distribution. Combine compatible histogram buckets before estimating a fleet percentile. The bucket boundaries determine the resolution, so a precise-looking number may still have considerable estimation error.

#### A change that moves the queue

An increase in pool size may shorten the wait to acquire a connection while placing more simultaneous queries on the database. Compare acquisition time, query time, total request time and the database's own resource use before and after the change. If total latency worsens, the apparent improvement in one stage has merely displaced the contention.

Keep the offered load and request mix comparable. Record warmup, duration and failures alongside successful completions. A test which silently stops issuing requests as the service slows may make overload appear less severe than it would under independent arrivals.

#### Authorities and related examples

- [OpenTelemetry's signal overview](https://opentelemetry.io/docs/concepts/signals/)
- [Google's handling overload chapter](https://sre.google/sre-book/handling-overload/)
- [Contemporary edition of this chapter](../T76-rust-backend/06-reliability.md)

---

**[← Previous](#chapter-05) · [Index](#reading-index) · [Next →](#chapter-07)**

**[Back to volume contents](#volume-contents)**

---

## Chapter 07

**[Victorian reading edition](#reading-index) / 07 · Entry 8 of 26**

**[← Previous](#chapter-06) · [Index](#reading-index) · [Next →](#chapter-08)**

### 07 · Of repeatable trials and the judgment of evidence

An experiment has been well reported when a second investigator can distinguish what was observed from the circumstances in which the observation was made. A green mark beside a test is a welcome sight, and its value depends upon our knowledge of the ground which the test has traversed.

#### The reach of a test

A unit test can establish that a particular validation function rejects an empty label. An integration test can bring the handler and database together. A wider test may include a deployed service and its dependencies. Each additional boundary exercises more of the system and introduces more possible sources of variation.

For two callers contesting one seat, initialize an isolated database with a known event. Start both operations with distinct request keys, align them near the contested step, and wait with a deadline. Inspect the two responses and the committed rows. One success and one documented conflict may be expected, regardless of which caller wins. A timeout must be reported as such, not silently counted as the expected conflict.

A separate case repeats the same key and input. It should recover the stored result with only one durable effect. Reusing that key with different input should be rejected. To test a lost response, establish that the first operation committed before withholding the response. Merely calling the operation twice cannot establish that boundary.

#### Keeping the experiment independent

Fixed ports, shared schemas and mutable globals can cause otherwise sound tests to interfere. Allocate an available port, isolate database state and arrange cleanup even when an assertion fails. Prefer a readiness signal to a sleep of guessed duration. A bounded wait makes a broken setup fail with a useful explanation.

#### The inputs to the build

Cargo.lock records the selected package resolution. The command below asks Cargo to fail if that resolution would need to change. It does not pin the compiler, operating system, native libraries or environment. A container with a changing base image may still produce different results.

A reproducible report records the source revision, toolchain, dependency and database versions, relevant configuration, test command and observed outcome. Secrets belong in the CI secret mechanism, never in the report. A failed container startup means the database test may not have run at all.

#### Evaluating another implementation

Suppose a candidate passes the supplied tests but may duplicate ledger entries during concurrent retries. Compare it with the stated invariant and issue two requests with the same key against isolated storage. Inspect the number and contents of committed entries. Review the test's own assumptions before attributing a failure to the implementation. An alternative design can be correct even when its internal structure differs from the reference.

#### A report that another reader can repeat

Record the exact source revision, compiler and target, dependency lockfile, database version and configuration, and the command used. State the operating environment and any relevant resource limits. Distinguish a test which passed from one which was skipped because its database was unavailable. A report of an infrastructure failure is useful evidence, though it cannot establish the behavior of the application behind that infrastructure.

Where a test needs a database, create an isolated namespace or database and clean it up even on failure. Allocate ports without assuming a fixed one is free. Wait for a real readiness condition with a deadline. A delay sufficient for yesterday’s machine affords no assurance that today’s preparation is complete.

#### The contested execution

A barrier can bring two operations close to a critical point. It cannot by itself prove that a particular interleaving occurred. Instrument the boundary where necessary, and inspect committed rows after both operations have finished. Repeat the experiment under controlled variations. A single passing run is evidence of one observed execution, not an exhaustive proof of all schedules.

A model or a proof can cover histories that a test may miss, provided its assumptions correspond to the implementation. Keep those assumptions beside the test and report when a library, isolation level or deployment change calls them into question.

#### Working papers

The locked build command below constrains dependency resolution. The other build inputs remain part of the report.

```sh
cargo test --locked
```

#### Authorities and related examples

- [Cargo's build options](https://doc.rust-lang.org/cargo/commands/cargo-build.html)
- [The Rust Book on test organization](https://doc.rust-lang.org/book/ch11-03-test-organization.html)
- [Contemporary edition of this chapter](../T76-rust-backend/07-reproducibility.md)

---

**[← Previous](#chapter-06) · [Index](#reading-index) · [Next →](#chapter-08)**

**[Back to volume contents](#volume-contents)**

---

## Chapter 08

**[Victorian reading edition](#reading-index) / 08 · Entry 9 of 26**

**[← Previous](#chapter-07) · [Index](#reading-index) · [Next →](#chapter-09)**

### 08 · The reservation service from reception to recovery

We may now bring the several offices of the theatre into one connected account, and follow a patron's request from its reception to its recovery. A patron requests A7 for event 42. The service runs on several instances, and the patron may repeat the request when a reply is lost. The intended result is one committed reservation for the seat, together with an answer which a matching retry may recover.

#### The first reception

The handler parses the event, seat and request key, enforces input limits and establishes the caller's authority. The domain operation validates the values it receives. A well-formed label is still no proof of availability. In its answers the service must distinguish an invalid input, an occupied seat and a failure of storage. Each leaves the patron in a different situation.

An admission limit protects the expensive database work. Waiting for a connection consumes part of the request's deadline. If the remaining time is insufficient, rejection can be more useful than beginning work which is unlikely to finish. An async driver lets the handler suspend during I/O, while blocking work must be separately limited.

#### The durable entry

The database enforces uniqueness on the event and seat. A separate unique key identifies the logical request within the caller's scope. In one transaction the service obtains or creates the key record, compares the request's meaning, attempts the reservation and records the result. The exact conflict handling depends on the schema and isolation level.

If another transaction owns the key, the caller may wait within its deadline or receive a documented in-progress response. An unfinished record must never be returned as a completed success. A design which commits an in-progress record separately must also explain how a crashed owner is recovered.

#### The missing reply

The transaction commits, but the network loses the response. The patron repeats the same key and payload. The service finds the committed result, checks that the request means the same thing, and returns the recorded outcome without another reservation. A different payload under the same scoped key is rejected. Another account's identical textual key must not reveal the first account's result.

If the original transaction rolled back, the retry may attempt the operation again. If an external provider was involved, the local rollback says nothing conclusive about that provider. Reconciliation is required at the boundary where the external effect occurred.

#### The evidence of recovery

Record admission wait, connection wait, transaction duration, response outcome and a trace identifier. Avoid logging credentials or raw sensitive bodies. Integration tests can contest the seat, replay a committed key after a lost response, and interrupt a transaction before commit. Each test needs isolated state and bounded waits.

Retention, failover and migrations can alter the guarantees. The design should say how long keys are retained and how an uncertain result is recovered when storage is unavailable. The service's correctness rests upon those conditions as well as upon its ordinary successful path.

#### An account of the contested seat

Let accounts P and Q request the same seat with different keys. Both requests may pass parsing and authorization. Neither has thereby acquired the seat. The database's uniqueness rule settles the contest. When P commits, Q must receive the defined conflict or another accurately documented outcome. The test should accept either account as the winner and should inspect the durable state.

Now let P send two copies of the same logical request. The scoped key brings the copies together even if they reach different instances. The service compares a canonical account of the request before returning the stored result. If one copy names another seat, the reused key is a conflict. If the first transaction is still in progress, the second must follow the documented waiting or in-progress policy.

#### What the office can attest

A committed result, the associated reservation and the outbox entry can be examined together in the local database. Their agreement does not establish that a notice reached an independent recipient. The relay and consumer have their own records and failure intervals. Follow the event identifier through those records when investigating a missing notice.

In a recovery test, arrange the lost response after commit and before the client receives it. On retry, compare the returned reservation identifier with the stored one and count the reservations and outbox events. A matching response alone could conceal a duplicated effect. The laboratory's limits and required services belong in the report of the experiment.

#### Authorities and related examples

- [Contemporary edition of this chapter](../T76-rust-backend/08-reservation-service.md)

---

**[← Previous](#chapter-07) · [Index](#reading-index) · [Next →](#chapter-09)**

**[Back to volume contents](#volume-contents)**

---

## Chapter 09

**[Victorian reading edition](#reading-index) / 09 · Entry 10 of 26**

**[← Previous](#chapter-08) · [Index](#reading-index) · [Next →](#chapter-10)**

### 09 · From futures to the scheduling of tasks

It is among the singular economies of an asynchronous service that a great multitude of inquiries may be in progress while comparatively few workers are employed. To understand how this is possible, follow the work at the moment when one inquiry can proceed no further without an answer from elsewhere.

#### The future, the task and the executor

A future is a value representing a computation which can be polled. Its output describes what will be produced if it completes. The future may retain the progress already made, such as the portion of a request which has been encoded. A task is the unit which the runtime schedules. It may contain a handler future, a database future and a socket future nested one within another. The nesting does not create three independently scheduled tasks.

An executor polls runnable tasks. One worker can interleave the progress of many tasks while they wait for I/O. Several workers can also execute distinct tasks at the same instant. The first arrangement is concurrency through overlapping waits. The second permits parallel execution of ordinary instructions. The number of pending sockets does not tell us the number of threads in use.

#### A request in five moments

At first the handler reaches a database query and polls the driver future. The driver has no result ready. It arranges for a wakeup and returns Pending, which permits the enclosing task to yield its worker.

Next the database sends a response. The I/O machinery observes readiness and wakes the task. The task has become eligible for another poll. The executor may not run it immediately, particularly when other work is ready.

At the next poll the driver attempts to read and decode the response. Readiness is a reason to try, and the attempt can still find no progress possible. Once the driver returns Ready, the handler continues after the await. It may finish within that poll or suspend again at another pending operation.

A custom future must arrange notification using the current waker. The interval between checking readiness and registering interest is delicate. If the event occurs in that interval and the notification is lost, a task may remain asleep despite the resource being ready. Existing runtime primitives ordinarily carry this burden more safely than application code.

#### Three ways of arranging work

The first schematic example below awaits the event before calling the user lookup. The second uses Tokio's join macro to poll both branches within the current task. With independent waits of 120 and 80 milliseconds, the first arrangement takes about 200 milliseconds in an idealized account. The second may approach 120 milliseconds when both begin promptly and do not contend for a resource. These are illustrative durations, and neither arrangement promises them.

The question mark in the joined example is applied after both branches complete. A try-join arrangement can return early on an error and drop an unfinished branch. Whether that is desirable depends upon the branch's effects and cancellation behavior.

The third paper spawns the event lookup. The resulting join handle represents separately scheduled work. The two question marks at its end deal with different failures, the join itself and the operation's own result. Their error types must be converted appropriately. If the user lookup fails first and the handle is dropped, the event task can continue. A spawn therefore introduces an obligation to decide who owns the task's lifetime.

#### When a worker cannot serve another task

The final example calls a synchronous rendering function inside an async function. Until that call returns, the worker cannot poll a neighbor on that thread. An await whose future is already ready need not yield either. A long loop can monopolize a poll without any blocking system call.

Spawn-blocking moves blocking work to a different pool. It does not make CPU time unlimited or make a running closure safely preemptible. Bound admission to sustained computation and consider a dedicated compute pool. Measure scheduler delay as well as external I/O wait. A short database query can be surrounded by a long wait for a connection or a worker.

In a multithreaded Tokio spawn, the future and its output must satisfy the API's Send and lifetime bounds. A static bound excludes short-lived borrowed data from the independently owned task. It does not require the task to live forever. A local executor can accommodate some non-Send futures on one thread, where blocking remains a concern.

#### The wakeup and the worker

There is a useful economy in distinguishing a signal from an undertaking. A wakeup signifies that the executor ought to give the task another opportunity. Of the result itself it carries no account. Several wakeups may be combined, and a task may be polled for reasons other than the readiness of the particular resource one has in mind. A future must therefore examine its state again when polled.

In a custom future, consider the sequence in which a resource becomes ready just after the task checks it but just before the task registers interest. Unless the registration and readiness protocol closes that interval, no later event may arrive to wake the task. This is a lost wakeup. A library primitive may supply an atomic registration protocol or require a second check. Follow that primitive's documented contract rather than inventing a notification scheme from the apparent order of two statements.

#### An experiment in overlap

For a controlled comparison, replace the two inquiries by independent timed operations and record the elapsed time with a monotonic clock. Begin both from an equivalent state, repeat the trials and report their variation. Then give both inquiries access to a single permit. The second must wait for the first to release it, even when both futures are polled together. The difference reveals the effect of the scarce resource.

A further trial may arrange an early failure in one branch. A joined pair waits for both results before the question marks are applied. A try-join can finish at the first error and drop the unfinished branch. A separately spawned task requires an explicit decision about its handle and any effects already sent beyond the process. A fair comparison extends to the disposition of the unfinished work after failure, as well as to the time saved when all proceeds well.

#### Reading the runtime's evidence

A task that spends a long interval between polls may be waiting for a resource, waiting for the executor, or both. A trace around the query alone cannot separate these causes. Record the pool wait and the query interval separately, and inspect runtime scheduling measurements when available. A CPU profile may reveal synchronous work hidden within an apparently asynchronous handler. Measure on the actual runtime configuration, since a current-thread executor and a multithreaded one offer different opportunities for other work to proceed.

#### Working papers

The first three papers compare sequential, joined and spawned work. The last displays a synchronous call inside an async function. These passages are schematic and omit their surrounding application.

```rust,ignore
// Each line starts after the preceding await completes.
let event = load_event(event_id).await?;
let user = load_user(user_id).await?;
```

```rust,ignore
let (event_result, user_result) = tokio::join!(
    load_event(event_id),
    load_user(user_id),
);
let event = event_result?;
let user = user_result?;
```

```rust,ignore
let event_task = tokio::spawn(load_event_owned(event_id));
let user = load_user(user_id).await?;
let event = event_task.await??;
```

```rust,ignore
async fn render_preview(input: PreviewInput) -> Preview {
    let image = expensive_synchronous_render(input);
    store_preview(image).await
}
```

#### Tables of the inquiry

| Moment | Handler and driver | Runtime and external system |
| --- | --- | --- |
| 1 | The executor polls the handler. The handler polls the database future. | A worker is executing this poll. |
| 2 | The driver cannot yet finish the query. It arranges for a wakeup when the relevant resource may progress and returns `Pending`. | The handler also returns `Pending`; its worker can poll another runnable task. |
| 3 | The database sends a response. | The I/O machinery observes readiness and wakes the task. |
| 4 | The executor later polls the task again. The driver attempts to read and decode the response. | A wake makes the task eligible to run; it does not promise immediate scheduling or completion. |
| 5 | Once the child returns `Ready`, the handler continues after the await and formats its response. | The poll finishes when it either completes or reaches another pending operation. |

#### Authorities and related examples

- [standard library's `Future` documentation](https://doc.rust-lang.org/std/future/trait.Future.html)
- [Tokio's blocking-task documentation](https://docs.rs/tokio/latest/tokio/task/fn.spawn_blocking.html)
- [Tokio spawning tutorial](https://tokio.rs/tokio/tutorial/spawning)
- [`join!` documentation](https://docs.rs/tokio/latest/tokio/macro.join.html)
- [Tokio cancellation lab](../T76-rust-backend/examples/tokio-cancellation/README.md)
- [Contemporary edition of this chapter](../T76-rust-backend/09-task-scheduling.md)

---

**[← Previous](#chapter-08) · [Index](#reading-index) · [Next →](#chapter-10)**

**[Back to volume contents](#volume-contents)**

---

## Chapter 10

**[Victorian reading edition](#reading-index) / 10 · Entry 11 of 26**

**[← Previous](#chapter-09) · [Index](#reading-index) · [Next →](#chapter-11)**

### 10 · Of bounded concurrency and the press of work

The dimensions of a waiting room become apparent on an evening when the house is full and the attendants are already engaged. A service likewise must reckon with the number of operations it can usefully undertake. An unbounded waiting room merely postpones the moment at which its dimensions become apparent.

#### Three measures of demand

Concurrency is the number of operations in progress. Throughput is the number completed per unit of time. Latency is the time an individual operation spends in the chosen interval, including any wait within it. Greater concurrency can improve throughput while resources are idle. Once the scarce resource is saturated, further concurrency can increase waiting and contention.

Suppose ten database connections are available and each transaction occupies a connection for an average of 100 milliseconds. If the connections work independently and continuously, the simple capacity estimate is ten completions per second per connection, or about 100 in total. Database CPU, locks, network delay and other users can lower the actual rate. Two thousand tasks waiting for those connections cannot enlarge the pool.

If 120 requests arrive each second and only 100 can sustainably finish, the backlog grows by about 20 per second until a limit or failure intervenes. A short burst may be absorbed by the waiting room. Where the excess persists, each enlargement of the room merely puts off the hour at which it is full.

Little's Law relates averages for a stable population with consistently measured boundaries. At 80 completions per second and 0.2 seconds in the system, the average number in the system is about 16. The relation does not prescribe a semaphore size or predict a tail percentile. During an expanding backlog its steady-state assumptions may fail.

#### The queue that has no name

An HTTP server may create a task for each request, only for every task to wait for a database connection. The pool limits active database work. It does not limit the number of waiting tasks, each of which can retain a body, a timer and tracing context. An admission gate placed after a large body has been buffered cannot undo that allocation.

Follow a request through reading, admission, connection acquisition, transaction and response. Each boundary may need a separate size or time limit. A body limit protects input memory. A permit protects a defined region of expensive work. A connection pool protects the number of connections used by its clients. None alone bounds all the others.

#### The permit in the working paper

The schematic Rust passage acquires a permit without waiting. When none is available, the operation returns an overload outcome. A closed semaphore may require a different response from temporary exhaustion. The guard remains owned through the protected operation and is released on leaving scope, including an early return.

An alternative waits for a permit. A brief wait can absorb a burst, but the waiting population itself needs a bound. Suppose twenty permits serve forty additional queued requests and a request has 500 milliseconds in all. After 480 milliseconds in the queue, only twenty remain. Unless the remaining operation can plausibly finish in that time, admitting it may waste scarce capacity.

There remains the question of fairness. FIFO order may favour the earlier arrivals, while a single tenant’s burst may occupy the entire queue. Per-tenant limits or separate pools can protect other callers, at the cost of tuning and possible unused capacity. Priority policies must account for starvation.

#### The life of the permit

A caller may cease waiting while the protected work continues. If a spawned task owns the permit, it can retain it until its work ends. If the caller releases it on timeout while the task continues, more than the intended number of operations can be active. A local permit cannot prove that an external system has stopped after a request was sent.

Retries can swell the traffic. Of 100 initial requests per second, suppose a quarter time out and each retries once. The service receives 125 attempts for 100 logical operations. Further retries can amplify the burden. Use a shared deadline, bounded attempts, backoff and jitter, and a retry-safe contract for writes.

#### Choosing a limit from observation

Identify the scarce resource and measure arrival rate, successful completions, queue age, active permits, rejection and timeout counts. Increase offered load gradually with representative payloads, dependency delays and contention. Observe where throughput ceases to rise and where the tail grows. Leave headroom for bursts and failure.

A limit is usually local to an instance. Ten permits on each of eight instances allow up to eighty protected operations before other clients are counted. Scaling the front end can therefore increase pressure on a shared database. A global limiter may help in some designs, but it introduces a dependency whose own failure policy must be understood.

#### Follow one permit through the service

In the working paper the attempt to acquire a permit occurs before the protected operation. The guard remains in the local scope through the await. On an ordinary return or cancellation of the owning future, destruction releases it. That observation concerns the local guard. If the operation has started an independent task or sent a command to a remote system, its work may continue after the guard has disappeared.

Suppose the stated limit is twenty and a request starts a detached job before its own deadline expires. If the request alone owns the permit, the timeout can return it to the pool while the job continues. A succession of such requests defeats the intended limit. Transfer ownership to the task that actually performs the protected work, or measure and limit that work at its true boundary. Where the remote operation cannot be canceled, state explicitly what the local limit can guarantee.

#### A trial under a sudden press of work

Begin with a stable arrival rate and record accepted requests, completed requests, rejections, queue age and the time spent waiting for a connection. Increase the offered rate for a defined interval. Observe whether the queue drains after the burst. A queue that continues to grow at a steady offered rate indicates that the accepted work exceeds the available capacity, or that the assumed stability of the workload is false.

Measure logical operations separately from attempts. A client that retries every timeout may raise the offered rate precisely as the service becomes slow. In a test, retain the same idempotency key for a repeated write and compare the number of attempts with the number of committed operations. A service that rejects promptly can preserve useful throughput while a service that accepts every request exhausts its memory.

#### Choosing where to reject

An early gate saves parsing and allocation but has less information about the work. A later gate can distinguish expensive operations, provided the earlier stages have their own bounds. A per-account policy requires an authenticated account and a bounded way to track it. State the order of the gates, the response at each and the effect of a closed limiter during shutdown. A limit chosen for one instance must be reconsidered when the number of instances changes.

#### Working papers

This schematic passage shows the lifetime of an admission permit. Its application-specific types and operations are omitted.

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

#### Authorities and related examples

- [`Semaphore` documentation](https://docs.rs/tokio/latest/tokio/sync/struct.Semaphore.html)
- [Tokio channels tutorial](https://tokio.rs/tokio/tutorial/channels)
- [Contemporary edition of this chapter](../T76-rust-backend/10-bounded-concurrency.md)

---

**[← Previous](#chapter-09) · [Index](#reading-index) · [Next →](#chapter-11)**

**[Back to volume contents](#volume-contents)**

---

## Chapter 11

**[Victorian reading edition](#reading-index) / 11 · Entry 12 of 26**

**[← Previous](#chapter-10) · [Index](#reading-index) · [Next →](#chapter-12)**

### 11 · Of cancellation, the ownership of tasks and shutdown

A request, once dismissed from the attention of its author, may yet be actively engaging the servants of the service. A server may receive its notice of departure while several transactions are still in hand. In both cases an orderly account distinguishes the observer, the work and the durable effect.

#### Who continues to drive the future

An ordinary future makes progress when polled. Dropping it drops the values it owns. A guard may release a lock or permit, and a connection may close or return to a pool according to its implementation. Nothing in this local act generally reverses bytes already delivered to another process.

A Tokio task has a runtime-managed lifetime. Dropping its join handle detaches it. Calling abort requests cancellation of an async task, and awaiting the handle allows the caller to observe termination. A running blocking closure generally cannot be stopped by aborting its handle. The distinction matters when a shutdown report must say what actually ended.

#### The uncertain write

A client requests A7 with key K and its deadline expires. If the service has not sent the write, that operation has made no database change. If the database received the work, the caller may not know whether it will commit. If the reservation and result committed together, a matching retry can recover the stored outcome. If the transaction rolled back, a later retry may attempt the operation again.

The middle case requires care. A broken connection does not disclose the fate of a commit. The service needs a scoped key, a uniqueness constraint, a comparison of request meaning and an outcome stored atomically with the local effect. After retention ends, a late retry may cease to be recognizable. An external provider requires its own protocol and reconciliation.

#### Selection and unfinished work

The schematic select loop below waits for either a message or a shutdown signal. The losing branch future is dropped. If the message wins, the loop awaits its handler before selecting again. A signal arriving during that handler will not be observed by this loop until the handler finishes. This may be exactly the desired treatment of accepted work, provided the drain has a bound.

Repeatedly recreating a read or write may lose local progress when the operation stores its partial state in the dropped future. A caller-owned buffer or an operation documented as cancellation-safe may allow a different arrangement. Inspect the particular API. The same care applies to try-join. An early error can drop an unfinished child, while dropping a separately spawned child's handle can leave that task running.

The Tokio lab tests selected cases of drop, detach, abort and cooperative draining. Its loopback case does not establish what a remote database will do after a cancellation request.

#### An orderly departure

First mark the instance unready and stop admitting new work, accounting for the load balancer's propagation delay. Readiness is a routing signal. Traffic may still arrive while the signal travels.

Next notify the owned background tasks and close the relevant sending channels. A receiver may not observe closure while another sender remains alive. Await tracked requests and workers within a shared drain deadline. Decide which accepted operations must reach a safe boundary and which may be abandoned.

When the deadline arrives, request cancellation of remaining abortable tasks and observe their termination where practical. Report separately a cancellation request, a task's error and a confirmed termination. A blocking job or remote action may still be in progress. Close pools and listeners and flush necessary telemetry within a bounded interval.

The deployment system may terminate the process without the least notice of its intention. Transactions, durable queues and idempotency records must therefore support recovery independently of the graceful path. A notification to stop is useful, but it is no substitute for a record of accepted work.

#### Assigning responsibility

An HTTP request belongs to the server's request scope, while a cache refresh loop may belong to an application task group. A CPU job belongs to its bounded blocking worker until it ends or cooperatively stops. A durable job belongs to the queue's acknowledgment and recovery protocol. For each, identify the owner, normal completion and shutdown policy.

A separately committed in-progress record can survive a crash. It then needs a lease, owner or recovery rule and a way to determine any external outcome. Where the record and reservation share one transaction, an abort rolls both back. The transaction boundary, rather than the indentation of an async function, supplies the local atomicity.

Measure the number of tasks admitted, drained and left unconfirmed. A controlled test can hold work at a known point, signal shutdown and release it before or after the deadline. Such a test describes that interleaving. It cannot certify every driver, deployment platform or remote failure.

#### Three endings which resemble one another

A completed task, an aborted task and a task whose observer has departed are readily confused in a report. A join handle can yield a successful result, a task failure or a cancellation result. The loss of the handle proves none of these. A report ought to distinguish with some care the act requested from the event actually observed. In particular, an aborted local future does not establish that a remote transaction rolled back.

In the select paper, the shutdown branch and the receive branch compete while the loop is selecting. Once a message has been chosen, its handler is awaited before the loop selects again. A shutdown notification arriving during that handler will not, by itself, interrupt the handler. If a bounded drain is required, give the handler a deadline or a cooperative cancellation protocol suited to its effects.

#### A shutdown exercise

Arrange a worker at a known point before its durable write. Signal shutdown, and allow it to proceed within the drain interval. In a second trial hold it beyond the deadline. Examine the worker's observed termination, the database state and any pending outbox record. The two trials may rightly have different outcomes. The test should distinguish a request to abort from the completion of the abort.

Repeat the experiment with a sender clone deliberately retained. A receiver which waits for channel closure may never finish its drain while that clone exists. Give a task group or shutdown owner responsibility for closing the channel and joining the worker. A deadline on the group prevents a forgotten handle from turning a graceful shutdown into an indefinite one.

#### The abrupt end

A process can be killed before its shutdown procedure begins. Recovery must therefore be justified by durable records and transaction boundaries. In a reservation service, a request committed before termination can be recovered by its original key. A recorded outbox item can be delivered after restart. A purely in-memory command has no such protection. State the difference in the service's operational account and verify it with a restart at a known boundary.

#### Working papers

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

#### Tables of the inquiry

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

#### Authorities and related examples

- [`select!` documentation](https://docs.rs/tokio/latest/tokio/macro.select.html)
- [Tokio graceful shutdown guide](https://tokio.rs/tokio/topics/shutdown)
- [`JoinHandle` reference](https://docs.rs/tokio/latest/tokio/task/struct.JoinHandle.html)
- [`CancellationToken` reference](https://docs.rs/tokio-util/latest/tokio_util/sync/struct.CancellationToken.html)
- [Tokio cancellation lab](../T76-rust-backend/examples/tokio-cancellation/README.md)
- [Contemporary edition of this chapter](../T76-rust-backend/11-cancellation-shutdown.md)

---

**[← Previous](#chapter-10) · [Index](#reading-index) · [Next →](#chapter-12)**

**[Back to volume contents](#volume-contents)**

---

## Chapter 12

**[Victorian reading edition](#reading-index) / 12 · Entry 13 of 26**

**[← Previous](#chapter-11) · [Index](#reading-index) · [Next →](#chapter-13)**

### 12 · Of reproducible builds and trustworthy trials

The expression of satisfaction with a successful build is more useful when accompanied by a precise account of the conditions of its success. To make that record useful to another engineer, the conditions must travel with it. The present chapter follows a reservation change from its package manifest to the conclusion of an integration test.

#### The several inputs to a build

A Cargo manifest states package metadata and dependency requirements. The lockfile records Cargo's selected versions and sources. An application which commits its lockfile can repeat that resolution. A library's own lockfile does not compel a downstream application to adopt the same dependency graph.

The locked option makes Cargo fail if the lockfile would need to change. It does not forbid network access for missing packages. Offline restricts network use and depends on what is already cached. Frozen combines the locked and offline requirements.

A compiler version, target triple, feature selection, profile, linker, native libraries and environment variables can all affect the result. A build script may read an external file or invoke another tool. Even a fixed dependency graph does not alone establish byte-for-byte reproducibility. Two identical binaries, in turn, do not prove that either satisfies the service contract.

#### The workspace and its limits

A workspace can contain a domain package, API binary and storage adapter. Members share a lockfile and ordinarily a target directory. Workspace-level profile settings belong at the root. The arrangement coordinates builds, while dependency direction determines whether the domain has become entangled with the transport framework.

A test of one package is narrower than a workspace test. Features also matter. Code behind a disabled feature has not been compiled by a successful build without it. Record the supported combinations and choose checks according to the risk of each. Development and release profiles differ in optimization and debugging settings, so a timing collected from one should be named accordingly.

#### Different witnesses to the same rule

The rule of one reservation per event and seat admits several forms of evidence. A unit test checks label validation quickly. A database adapter test exercises actual SQL and constraints. An API integration test includes parsing, authorization and persistence. A controlled concurrency test demonstrates a selected interleaving. A load test reports behavior under a stated workload. None of these witnesses answers every question.

A mock is valuable where the behavior under examination is local and deterministic. It supplies weaker evidence for a database's isolation or a driver's actual error handling. Conversely, a full database for every small validation test makes failures slower and harder to locate.

#### The two-request case

Initialize an isolated schema with an available seat. Give two clients distinct idempotency keys, and align them near the contested write. A barrier helps arrange the start, though it cannot dictate every internal database step. When both finish, inspect the responses and committed rows. One success and one documented conflict are expected under this contract. A timeout is a separate failure.

Repeat with the same key and matching input. The second result should recover the first and there should be one durable effect. Change the input under the same key and check rejection. Give each test its own resources and clean them up after failures as well as successes. Uncommitted setup in one connection may be invisible to another, so a test-wide transaction is not always a suitable isolation method.

#### Failure at a known boundary

To test a lost reply, establish that the first transaction committed and then withhold its response. A second call alone cannot distinguish recovery from a first attempt which never succeeded. A separate test interrupts before commit. A third may lose the connection during commit and must treat the result as uncertain.

Prefer observable barriers to sleeps of guessed length. Bound every wait and retain diagnostic evidence without credentials. A test hook changes the execution, so state exactly where it acts. A simulated failure at one point does not model every network or database failure.

#### The handoff

A CI record should identify the revision, toolchain, lockfile, features, database version, configuration, commands, prepared data and observed results. A failure in the infrastructure before the database starts affords no testimony to the behaviour of the application. A test which ran and found two committed rows supplies evidence of quite another kind. A green build with skipped integration tests leaves those cases unverified.

For performance work, retain the workload, warm-up, concurrency, duration, throughput, failures and latency distribution. A candidate which rejects more work may appear faster among successes. Repeated comparable runs help distinguish a change from shared-host noise. The measured lab reports illustrate this accounting within their limited boundaries.

#### Reading the evidence as a chain

Begin with the source revision and the manifest, then inspect the lockfile and the command which selected the workspace members. Record the Rust toolchain, target, enabled features and profile. A dependency locked to a particular version may still call a native library whose version has not been recorded. A build script may consult the environment. Repeating a build on the same machine can conceal these inputs because they happen to remain unchanged.

A useful report distinguishes dependency resolution, compilation, execution and the external setup. If a database could not be started, say that the integration case did not execute. If a test timed out, retain that outcome and the context needed to investigate it. Do not promote either event to a successful verification merely because the build itself completed.

#### A fault introduced with purpose

Consider an implementation which reads a seat's availability and later inserts the reservation without a uniqueness rule. A sequence of ordinary tests may pass. To expose the defect, arrange two transactions which both read the original state before either inserts. Inspect the committed rows after both have ended. If a barrier merely aligns the clients before the requests, it has not necessarily forced the database interleaving. Place the observation at the boundary which matters.

Now change the implementation to rely upon a unique key. Repeat the experiment with the first transaction committing and with it rolling back. The second transaction's outcome can differ in the two trials. Preserve both cases and the database version. A test which always awards the seat to the first client has mistaken an accident of the schedule for a rule of the service.

#### The cost of an isolated witness

A mock can demonstrate how the application translates an error, but cannot testify to PostgreSQL's handling of a conflicting insert. An integration test can examine that behavior, at the cost of setup, cleanup and greater variability. Keep the small tests for rules which need no database. Reserve the wider tests for the boundaries that cannot be established by a substitute.

A handoff should name the commands which another reader can run, the services they require, the expected observations and the checks not performed. If the environment cannot run a case, leave its status open. An honest record of an unverified boundary is more useful than a broad assurance unsupported by an execution.

#### Tables of the inquiry

| Check | What it can reveal | What it does not establish alone |
| --- | --- | --- |
| Unit test of domain validation | Whether a function rejects malformed identifiers or impossible local values | Whether concurrent database transactions preserve uniqueness |
| Adapter test using a real database | Whether the adapter and schema interact as expected in that database environment | Behavior under every deployment topology or database version |
| API integration test | Whether request parsing, authentication policy, application logic and persistence cooperate in a configured stack | Every failure mode of production networking or external providers |
| Controlled concurrency test | Whether a specified interleaving and invariant hold in the tested setup | Proof for all possible schedules |
| Load test | How the system behaved under the measured workload and environment | Future capacity under a different workload, or complete functional correctness |

#### Authorities and related examples

- [Cargo command documentation](https://doc.rust-lang.org/cargo/commands/cargo-build.html)
- [Cargo workspace reference](https://doc.rust-lang.org/cargo/reference/workspaces.html)
- [profile reference](https://doc.rust-lang.org/cargo/reference/profiles.html)
- [Cargo lockfile guide](https://doc.rust-lang.org/cargo/guide/cargo-toml-vs-cargo-lock.html)
- [Cargo test documentation](https://doc.rust-lang.org/cargo/commands/cargo-test.html)
- [Contemporary edition of this chapter](../T76-rust-backend/12-repeatable-delivery.md)

---

**[← Previous](#chapter-11) · [Index](#reading-index) · [Next →](#chapter-13)**

**[Back to volume contents](#volume-contents)**

---

## Chapter 13

**[Victorian reading edition](#reading-index) / 13 · Entry 14 of 26**

**[← Previous](#chapter-12) · [Index](#reading-index) · [Next →](#chapter-14)**

### 13 · Of ownership, lifetimes and the modelling of the domain

Whoever entrusts a function with a piece of text must first determine whether the function is to retain it or merely inspect it. The parser borrows or copies a portion of them, the domain examines a value, and the storage adapter may retain it while a query is sent. At each passage the question of ownership accompanies the question of meaning.

#### The transfer of a value

A String owns its growable UTF-8 buffer. Moving it to another binding transfers responsibility without necessarily copying the text. The former binding can no longer be used. Cloning the String creates a separate copy of its contents.

A shared string slice borrows text from its owner. A mutable reference grants exclusive access for the duration of the borrow under Rust's aliasing rules. Non-lexical lifetimes can end a borrow at its last use. The compiler still requires the referenced data to remain valid whenever the reference is used.

In the first working paper, the validation function examines a borrowed label. The caller retains the String and may print it afterwards. The length is measured in bytes. The ASCII check makes accepted characters one byte each, though the example's rule is less restrictive than the alphanumeric constructor in the next paper.

#### The duration of the claim

A lifetime annotation describes a relationship between references and owners. It cannot prolong the life of a local String which is destroyed on return. An async future may borrow an input across suspension so long as the owner remains alive. An independently spawned task has stronger lifetime requirements, and moving a reference does not make its referent owned.

Borrowing can spare an allocation while retaining a large request buffer for the sake of one small field. Copying that field may allow the buffer to be released earlier. An Arc can share a long-lived allocation, while adding shared ownership and the possibility that data remains alive longer than expected. Measure retained memory as well as copying costs.

#### A value made valid at its entrance

The second paper wraps a String in a SeatLabel. The constructor first rejects emptiness, then excessive length or non-alphanumeric bytes. Only after validation does it allocate the owned value. The private field prevents callers outside the module from constructing an arbitrary label. A constructor accepting an already owned String could avoid a copy while enforcing the same rule.

The type establishes syntax. It cannot establish that the seat exists, that the caller is authorized or that the seat remains available. Those facts depend on external state and may change. A type named AvailableSeat would promise too much if it were built from an unprotected check.

#### The public boundary

The reservation lab's library owns the label, book and typed errors. The book retains a clone in its map and returns an owned reservation. The result can outlive the mutex guard, at the cost of copying the label. A reference into the locked map would instead have to remain tied to the guard.

The worker module moves commands through a channel and returns results through a reply channel. Moving a command permits the sender's local input to go out of scope. A dropped reply receiver does not undo the operation. The interface must say what the caller can infer from a missing response.

A transport can translate input into a domain command. An application operation coordinates the work, and a storage adapter translates its interface into database operations. A trait may express a meaningful variation, though a concrete API can suffice. Separate crates are useful when they enforce a dependency direction or enable reuse. Their maintenance has a cost.

#### Errors and unsafe assumptions

Only the relevant seat constraint should become AlreadyReserved. Another uniqueness violation or a broken connection has a different meaning. The adapter's contract must also describe timeouts, transactions and retries.

Safe Rust prevents many memory errors while leaving authorization, stale snapshots and database invariants to the design. Unsafe code requires a specific account of ownership, aliasing, initialization, lifetimes and thread access as relevant. A claim that a block has worked in tests does not establish those obligations. Prefer an existing safe abstraction when it supplies the required operation.

#### Follow the value through a call

In the first paper, the caller retains its String after the validation function returns. The ampersand supplies a view into the existing allocation. The function's return value is a Boolean and contains no reference to that allocation. The caller may consequently use the original label at once. Were the function to return a slice, the compiler would require the owner to remain alive for the slice's use.

The second paper makes a small private wrapper around owned text. Its parser rejects an empty string and then checks the length and permitted ASCII bytes. The length is in bytes. Since only ASCII is accepted, each accepted character occupies one byte. This particular grammar admits more labels than the theatre may actually possess. Existence remains a separate question for the event data.

The constructor copies the accepted input into a String. A caller which already owns a suitable allocation might prefer a constructor taking a String. Such an interface transfers ownership on the successful path, and must say what happens to the input on failure. A borrowed interface may be easier to call when the text comes from a larger request buffer.

#### A boundary that survives refactoring

Suppose the HTTP framework changes its request type. If the domain accepts a SeatLabel and an account scope rather than the framework's request, the parsing adapter can change without altering the rule for a reservation. A command-line tool can construct the same value. The database adapter must still translate the result of a contested write accurately.

There is a temptation to create a trait for every operation. A trait earns its place when a real variation or dependency direction calls for it. A concrete function with a small input and result may be sufficient. In either case, examine which module owns the invariant and which modules may construct or modify the value. A private field is of little assistance if another public path permits unchecked construction.

#### The limits of the type

A validated label proves a proposition about its representation. It proves nothing of a caller's permission or of the current availability of a seat. Those facts can change after parsing. A type which declares a seat reserved must be constructed only after the relevant durable operation succeeds. Its name should leave room for the subsequent cancellation of the reservation.

#### Working papers

The first paper borrows a string. The second constructs a validated, owned label. Both are independent examples.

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

#### Authorities and related examples

- [Rustonomicon](https://doc.rust-lang.org/nomicon/)
- [Rust Book's ownership chapters](https://doc.rust-lang.org/book/ch04-00-understanding-ownership.html)
- [lifetime chapter](https://doc.rust-lang.org/book/ch10-03-lifetime-syntax.html)
- [reservation lab](../T76-rust-backend/examples/reservation-lab/README.md)
- [Contemporary edition of this chapter](../T76-rust-backend/13-ownership-domain-model.md)

---

**[← Previous](#chapter-12) · [Index](#reading-index) · [Next →](#chapter-14)**

**[Back to volume contents](#volume-contents)**

---

## Chapter 14

**[Victorian reading edition](#reading-index) / 14 · Entry 15 of 26**

**[← Previous](#chapter-13) · [Index](#reading-index) · [Next →](#chapter-15)**

### 14 · Of the several kinds of error at a service boundary

An error earns its place in an interface by informing its recipient what course of action remains open. The caller of a reservation operation may correct a label, choose another seat, wait for a dependency or recover the outcome of an uncertain write. Where every failure bears the same name, the recipient must make these several decisions by conjecture.

#### The vocabulary of the boundary

Rust's Result contains a successful value or an error. Option describes the presence or absence of a value without assigning a reason. A successful lookup can find no reservation, so Result<Option<Reservation>, StoreError> can distinguish absence from a failed query. An operation which requires an existing reservation may instead treat absence as a domain error.

A seat conflict can be an expected outcome under ordinary competition. A malformed label is a validation failure. A database outage prevents the service from establishing the answer. A panic has different consequences, which depend on the runtime and build configuration. Routine negative outcomes deserve explicit handling.

#### Follow the conversion

The working paper defines an empty-label error. require_label returns a borrowed slice on success. The question mark in first_label propagates the error if validation fails, and the successful path copies the slice into an owned String. The caller receives an independent value. Error conversion through the question mark requires compatible error types or an appropriate conversion.

At a storage boundary, retain the structured cause for authorized diagnostics. Map a particular constraint violation to a seat conflict only after identifying the constraint. A failure of the idempotency key or a different foreign key cannot safely be given the same meaning. A storage timeout may also leave the outcome uncertain.

#### From domain outcome to HTTP

The transport maps stable domain categories to documented responses. A malformed input may receive a client error, a seat conflict a conflict response, and an unexpected storage failure a service error. The chosen contract determines the precise mapping. A 401 response requires an applicable authentication challenge.

An error body can carry a stable code, a useful message and a support identifier. Raw SQL, credentials and internal exception details should remain outside the response. Neither a 500 nor a 409 by itself determines whether a retry is safe. The operation's idempotency and the state of its effects matter.

#### Evidence for the mapping

Suppose conflicts suddenly increase. Competition for a popular seat is one explanation. A release which maps every database error to conflict is another. Repeated submissions with fresh keys provide a third. Compare categorized counts, traces and the structured constraint information retained internally.

A unit test can check the response for a known domain error. An adapter test can provoke the seat constraint and a different violation. A request-level test can confirm that internal SQL is not exposed. A unique request identifier belongs in an appropriately controlled log or trace, where it can aid investigation, rather than in an unbounded metric label.

Serialization failures require a new transaction and a fresh decision. A connection lost during commit requires recovery of an uncertain result. These two errors may both interrupt a request, but their evidence and safe next steps differ.

#### Distinguishing absence from failure

Consider a lookup with two outer outcomes, success and storage failure. Within success there may be a reservation or no reservation. A nested Result and Option can express the three cases. If the handler treats the storage failure as absence, it may tell the caller that a reservation has disappeared when the service has merely lost contact with storage.

The small parser paper returns a borrowed slice from require_label. The caller's first_label uses the question mark to leave early on an error and copies the successful slice into a String. The lifetime of the slice is tied to the input. The returned String owns its contents, so the caller need not retain the original text. The compiler checks the error conversion when the two functions use different error types.

#### A translation at the database door

Suppose a driver reports a unique violation. Examine the structured constraint name or other documented identifying information before translating it. The seat constraint denotes a contest for the seat. A violation of the idempotency key denotes a contest for the request record, and may require reading its existing outcome. An unexpected constraint failure may indicate a defect. Treating all three as a seat conflict would obscure the evidence.

Retain the underlying cause where operators can examine it, with appropriate redaction. Give the caller a stable category and a correlation identifier. Decide separately whether a retry is safe. A transient error before a write and a lost connection during commit can look alike at the transport layer while leaving quite different obligations for recovery.

#### A table of decisions in words

For an invalid label, the caller can change the input. For an occupied seat, the caller can choose another seat or accept the recorded conflict. For a known serialization abort, the service may retry the entire transaction within its deadline. For an unknown commit outcome, the caller should recover through the original scoped key. For an unfamiliar error, preserve the uncertainty and provide a support path. Test each translation and its fallback at the boundary where the original information is available.

#### Working papers

The paper traces an error through a borrowed result and into an owned string.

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

#### Authorities and related examples

- [RFC 9110](https://www.rfc-editor.org/rfc/rfc9110.html)
- [The Rust Book on error handling](https://doc.rust-lang.org/book/ch09-00-error-handling.html)
- [`Result`](https://doc.rust-lang.org/std/result/)
- [PostgreSQL serialization failure handling](https://www.postgresql.org/docs/current/mvcc-serialization-failure-handling.html)
- [Contemporary edition of this chapter](../T76-rust-backend/14-typed-errors.md)

---

**[← Previous](#chapter-13) · [Index](#reading-index) · [Next →](#chapter-15)**

**[Back to volume contents](#volume-contents)**

---

## Chapter 15

**[Victorian reading edition](#reading-index) / 15 · Entry 16 of 26**

**[← Previous](#chapter-14) · [Index](#reading-index) · [Next →](#chapter-16)**

### 15 · Of HTTP contracts, validation and the meaning of repetition

An interface, however modest its appearance, establishes a compact between the service and those who depend upon it. Its paths and field names are only the beginning. The promise must extend to malformed requests, competing changes, lost responses and the gradual alteration of the service itself.

#### Reception and authority

Consider a POST to an event's reservation endpoint. The edge limits the amount of input and parsing work. The service establishes the caller's identity, validates the seat label and determines whether that caller may act for the account and event. The order can depend on the deployment and threat model. None of these steps establishes that the seat will remain free until a write commits.

A body limit applied after a 500 MB request has been buffered cannot protect the memory already consumed. Decompression, nesting and pagination have their own boundaries. The proxy and application should agree on the limits and the responses they produce.

#### Safe and idempotent methods

HTTP calls a method safe when its defined semantics are essentially read-only from the client's perspective. Incidental logging can still occur. An idempotent method has the same intended effect when repeated as when performed once. The answers returned on successive occasions may differ, even where the intended effect remains the same.

GET, HEAD, OPTIONS and TRACE are defined as safe. Safe methods, PUT and DELETE are defined as idempotent. A repeated deletion may first return 204 and later 404 while leaving the resource absent in both cases. A fresh POST can create a second effect, so a missing response is insufficient reason to repeat it without an application contract.

#### The key and its meaning

Scope an idempotency key by authenticated account and operation. Store a representation of the request's meaning with the outcome. If JSON whitespace and field order are immaterial under the contract, canonicalization must account for them. Omitting a meaningful field can make different requests appear equal. A digest requires a specified canonical representation and an established implementation. It grants no authority.

Suppose account C reserves A7 under key K and the transaction commits. A matching retry after a lost reply returns the recorded outcome. C's later use of K for A8 is rejected as a mismatch. Another account may use the same text independently when the scope includes the account. A global lookup could disclose C's result.

Concurrent submissions contend for the scoped key. A unique constraint can establish one durable owner, but the losing request needs a defined wait, in-progress response or retry policy. Retention determines when the service may forget a key. The PostgreSQL lab demonstrates a local function and selected concurrent cases. It does not supply authentication, canonicalization or expiration.

#### Conditional changes

Two clients may read one reservation and attempt different edits. A strong entity tag and If-Match can express the version the caller observed. A failed precondition normally yields 412, subject to the rules of HTTP. The database must compare the version and update in one operation. A separate read and unconditional write reintroduce the race.

An update affecting no rows can mean a stale version, a missing object or a failed authorization predicate. The application must design how to distinguish the cases. A version-based tag is suitable only if it changes whenever the relevant representation changes.

#### Pages and changes

Offset pagination can repeat or omit rows when inserts and deletions shift their positions. A cursor using a stable ordering key can reduce the problem. Include a unique tie-breaker when timestamps are equal. A cursor alone creates no snapshot. A point-in-time traversal requires a storage strategy with its own resource cost.

Bind the cursor to its filters and order, specify expiration and validate its size and structure. Recheck the caller's current authority on every page. A cursor supplied by the client remains untrusted input.

#### The obligations of an evolving interface

An optional response field can be harmless to a client which ignores unknown fields and disruptive to one which rejects them. Removing a field or changing its meaning can break either. Test representative consumers and state the support period. During a rolling deployment, old and new servers may share a database. Their compatibility must be considered alongside the API's version.

#### The request as a public document

A published contract should name the operation, required fields, account scope, validation rules and response categories. Include the meaning and retention period of an idempotency key. Define which fields contribute to the identity of a request and what happens when two submissions with the same key arrive together. The client should be able to distinguish the operation which is still in hand from that whose result has been entered.

Consider a response lost after a successful commit. A second submission with the original key and the same meaning may recover the stored result. A second submission with a new key asks for a new operation and may encounter a seat conflict. A reused key with a different seat is a mismatch. Exercise all three cases against the actual contract. An HTTP status alone cannot convey the entire history.

#### A conditional edit

Suppose two readers receive representation version 7. The first submits an edit with a matching entity tag, and the service advances the version. The second submits its edit with the old tag. An atomic comparison and update prevents the second from silently overwriting the first. A strong validator must reflect changes to the selected representation. Authorization must still be checked when the edit is made.

#### A page as a moving view

Imagine a list in descending creation order. A new reservation inserted between page requests may shift an offset and cause an old row to be repeated. A cursor containing the last ordering pair avoids that particular shift, provided the pair is stable and uniquely ordered. Deletions and changes can still alter the view. Bind the cursor to the filters and ordering, limit its size and check the account's current authority for each page.

For an evolving interface, exercise clients which ignore unknown fields and clients which reject them. A change that looks additive to the server can be incompatible with the latter. Publish a support period and test the versions which remain within it. Mixed server versions and shared storage must be included in the release rehearsal.

#### Authorities and related examples

- [HTTP semantics specification](https://www.rfc-editor.org/rfc/rfc9110.html)
- [PostgreSQL transaction lab](../T76-rust-backend/examples/postgres-transactions/README.md)
- [Contemporary edition of this chapter](../T76-rust-backend/15-http-contracts.md)

---

**[← Previous](#chapter-14) · [Index](#reading-index) · [Next →](#chapter-16)**

**[Back to volume contents](#volume-contents)**

---

## Chapter 16

**[Victorian reading edition](#reading-index) / 16 · Entry 17 of 26**

**[← Previous](#chapter-15) · [Index](#reading-index) · [Next →](#chapter-17)**

### 16 · Of transactions, isolation and the preservation of a rule

Several changes may be bound together in a transaction, while the judgment which prompted them remains exposed to the interference of another writer. It does not follow that every decision made within the transaction was protected from another writer. The distinction is particularly clear when a decision rests upon several rows.

#### Two writers and one seat

The rule permits at most one committed reservation for a given event and seat. A PostgreSQL unique constraint on the pair can enforce it when both columns are non-null. Default uniqueness permits multiple nulls unless configured otherwise. Foreign keys, deletion rules and the meaning of an active reservation remain separate schema decisions.

Two transactions may both observe A7 as free. Without a constraint or another effective protocol, both can insert. With the constraint, a conflicting insert may wait for the first transaction. If the first commits, the second cannot commit the same key. If the first rolls back, the second may proceed. The figure below shows the first of these outcomes.

A local mutex protects only the callers who share it. The database constraint applies to other service instances and administrative writers subject to the schema. The reservation lab's in-memory book illustrates the narrower case.

![Two transactions contend for the same seat. A uniqueness constraint prevents both conflicting inserts from committing.](../T76-rust-backend/assets/16-transaction-race.svg)

The figure shows one possible order of events. If the first transaction rolls back, the second may proceed.

#### The successive views of Read Committed

PostgreSQL's default Read Committed isolation takes a new snapshot for each command. A plain select sees changes committed before that statement began, together with the transaction's own prior changes. If another transaction commits between two reads, the second read may differ from the first.

An update meeting a concurrently changed row may wait and re-evaluate its condition against the updated row in the relevant cases. A guarded quota update can make use of this behavior. The guarantee follows from the statement and the schema, not from the mere presence of a transaction.

#### A rule spanning two rows

Suppose Ada and Bo are both on duty and at least one must remain. Transaction A reads that Bo is on duty and sets Ada off duty. Transaction B reads that Ada is on duty and sets Bo off duty. With snapshots of the original state and updates to different rows, both may commit under snapshot-based isolation. The final state violates the rule although each decision was reasonable on its own view.

A shared coordination row can serialize the decisions if every writer follows the protocol. A guarded representation can bring the invariant into one row. PostgreSQL Repeatable Read supplies a transaction-level snapshot but can admit write skew. Serializable isolation monitors dependencies and may abort an execution that cannot be reconciled with a serial order.

#### Beginning again after a failure

A serialization failure requires a new transaction, including the reads and the decision. Repeating only the final update would preserve the stale judgment. Classify the driver's structured error, bound attempts and use a shared deadline. Backoff may ease contention without guaranteeing success.

A lost connection during commit is different from an explicit serialization failure. The caller may not know whether the commit occurred. Recover the result using the same durable key rather than starting an unrelated operation. External calls made before an aborted transaction may already have taken effect and may be duplicated by a retry.

#### The reach of a lock

A row lock can coordinate writers of an existing row. A query returning no rows does not automatically lock a nonexistent seat. Lock an existing seat or coordination row, use an appropriate constraint, or adopt another documented protocol. Long transactions and inconsistent lock ordering increase waiting and deadlock risk.

A constraint states an invariant of the data, a lock coordinates the writers who participate in its use, and serializable isolation limits the histories which may be admitted. The mechanisms can be combined. Their guarantees vary by database, so the name of an isolation level alone is insufficient evidence.

#### What the test can establish

Run competing operations against the actual schema and database version, then inspect responses and committed state. For the duty example, arrange overlapping decisions and observe whether the chosen protection preserves the rule or aborts a transaction. The PostgreSQL lab records selected controlled schedules. Passing those schedules supplies evidence without proving every possible interleaving.

#### Read the crossing of the two transactions

The figure accompanying this chapter depicts the moment at which two writers seek the same seat. Both may first see it free. The first insert remains uncommitted while the second encounters the conflicting key. The second may wait. If the first commits, the uniqueness rule prevents both from committing that key. If the first rolls back, the second may proceed. The drawing describes one possible schedule and its alternative must be tested separately.

Under Read Committed, repeat a plain select after another transaction commits. The later statement can see the newly committed state. A transaction does not, merely by existing, give every statement the same snapshot. Conversely, a transaction-level snapshot can preserve a view while permitting two transactions to change different rows in a way that violates a shared rule.

#### Write skew in the duty register

Ada and Bo are both on duty. A reads that Bo is on duty and removes Ada. B reads that Ada is on duty and removes Bo. Each updates a different row. If both commit from the original view, neither remains. A lock on an existing common coordination row can serialize the decisions when every writer follows the protocol. Serializable isolation may instead reject a transaction whose dependencies cannot be placed in a serial order.

The retry must include the original reads. Repeating the final update alone would carry forward the very judgment that has been rejected. Inspect the driver's structured failure information, bound the number of retries and retain the original request's deadline. An external notice sent before the abort may already have reached its recipient.

#### Choosing the place of enforcement

A query which finds no reservation does not automatically lock the absent row. Lock an existing seat row, use a suitable uniqueness constraint or employ another protocol whose treatment of absence is explicit. When several locks are needed, a consistent acquisition order can reduce deadlocks. Long transactions keep other work waiting and should not ordinarily contain independent network calls.

The laboratory can arrange selected overlaps and inspect the resulting rows. Record whether the test established the overlap or merely started two clients together. A passing schedule supplies evidence for that schedule. The invariant's general argument still depends upon the database's documented behavior and upon every writer respecting the chosen boundary.

#### Authorities and related examples

- [PostgreSQL transaction isolation](https://www.postgresql.org/docs/current/transaction-iso.html)
- [constraints](https://www.postgresql.org/docs/current/ddl-constraints.html)
- [serialization failure handling](https://www.postgresql.org/docs/current/mvcc-serialization-failure-handling.html)
- [Two transactions observe a free seat; the unique constraint allows at most one conflicting reservation to commit.](../T76-rust-backend/assets/16-transaction-race.svg)
- [reservation lab](../T76-rust-backend/examples/reservation-lab/README.md)
- [PostgreSQL transaction lab](../T76-rust-backend/examples/postgres-transactions/README.md)
- [Contemporary edition of this chapter](../T76-rust-backend/16-isolation-transactions.md)

---

**[← Previous](#chapter-15) · [Index](#reading-index) · [Next →](#chapter-17)**

**[Back to volume contents](#volume-contents)**

---

## Chapter 17

**[Victorian reading edition](#reading-index) / 17 · Entry 18 of 26**

**[← Previous](#chapter-16) · [Index](#reading-index) · [Next →](#chapter-18)**

### 17 · Of changing schemas and the coexistence of versions

A migration presents a singular difficulty to the engineer who is obliged to keep the service in operation while altering the form of its records. The living service affords a less tranquil spectacle. One instance has been replaced, another has not, and a third, which we had hoped to retire, may be restored in the event of an alarm. All three may write into the same table. It is this interval of divided allegiance which the author of the migration must govern.

#### Two accounts of one customer

Let a reservation have hitherto recorded a customer name. We now desire to keep a customer identifier, with a foreign key to the customer table. The identifier is stable within its defined scope, whereas a name may be shared by several persons or altered in the course of a life. We must first ascertain what the old field meant. Was it the name given at the time of booking, or was it meant always to reflect the present name? The two meanings require different treatment. A historical name may properly remain unchanged after a customer changes it.

Add the identifier in a form that permits old rows and old writers to remain valid. Introduce readers which understand either representation and writers which maintain the required relationship. In the interval when the old writers remain, arrange for their changes to be captured or reconciled. A database mechanism may serve, provided its mapping is unambiguous and its behavior has been tested. An alternative is to restrict old writes for a controlled interval. Merely teaching the new program to write both fields leaves the old program free to create discrepancies.

#### The work of the backfill

Consider a row with a name and no identifier. If the authoritative mapping yields one customer, the job may fill the identifier. If it yields none or several, the job records the case for resolution. It must never select the first candidate merely because the database happens to return that candidate first.

Move through a stable key in bounded batches, recording the last completed position and the failures. A restart must be safe even if a batch committed just before its progress record was written. Conditional updates or an idempotent work queue can help. The job must also account for a row changed after it was read. A revision check can prevent an outdated mapping from overwriting a newer change. Revisit conflicts and reconcile changes made behind the cursor. Selecting only null identifiers will miss a non-null identifier rendered stale by an old writer.

#### Advancing and retreating

Before requiring the field, verify that all required rows have valid references and that every active writer maintains them. Examine table locks, validation scans, replication lag and the duration of the operation on a representative database. Even an additive change may wait behind a long transaction and in turn obstruct other work. Arrange a way to pause a migration whose effects exceed the agreed limits.

The old field may be removed in a later release, when the several jobs, reporting tools and binaries retained for rollback have ceased to depend upon it. The same principle applies to values within a column. An old binary may reject a newly introduced status although the table itself has not changed. Delay writing that value until the supported readers can understand it, or provide a tested compatibility path.

#### A rehearsal across versions

Run old and new binaries against the expanded schema, each reading and writing rows produced by the other. Interrupt the backfill after a commit, resume it, and change a row while the job is examining it. Include duplicate names, a missing customer and a rejected constraint. Rehearse the proposed rollback after the new binary has written data. Record the last point at which retreat remains safe and the cases that require a forward repair. A backup and a tested restoration procedure have their own place in this account. Neither supplies a missing interpretation for an ambiguous historical name.

#### A troublesome afternoon in the register

Suppose the old service writes a reservation under the name Morgan. The backfill finds two customers of that name. Its proper entry in the migration report is an unresolved case, with sufficient controlled context for an authorized resolution. From the spelling alone it can discover nothing of the person whom the clerk intended. Once the case is resolved, a conditional update can check that the reservation's revision has not changed since the examination.

Suppose next that an old service changes a name after the job has assigned an identifier. The row is no longer among the nulls, yet its two representations may disagree. Reconciliation must examine such changes or the old writer must be brought within a compatible write protocol. A report of zero remaining nulls would otherwise offer a most reassuring and quite misleading conclusion.

A release review can record, for each phase, the binaries allowed to run, the values they may write and the checks that must pass before advancement. Keep the destructive step separate. If a new status has already been stored which the old binary cannot read, a simple reversal of the deployment may be impossible even though the database migration itself was additive.

#### Tables of the inquiry

| Phase | Writers and readers | Condition before advancing |
| --- | --- | --- |
| Expanded schema | O continues using the name. N can tolerate a missing ID. | Existing requests work against the expanded schema. |
| Compatible writes | N writes both fields. O may still write only names. | A defined mechanism captures or reconciles O's writes. Ambiguous names are recorded for review. |
| Backfill | A bounded job fills IDs for eligible rows and records conflicts. | Recheck changes made during backfill and verify all required IDs. |
| Switch | N reads IDs once all active writers maintain them. | Old readers and writers have retired, or a tested compatibility path remains. |
| Contract | Remove the old field in a later release. | No supported rollback or external consumer still needs the field. |

#### Authorities and related examples

- [PostgreSQL's `ALTER TABLE` reference](https://www.postgresql.org/docs/current/sql-altertable.html)
- [index creation documentation](https://www.postgresql.org/docs/current/sql-createindex.html)
- [Contemporary edition of this chapter](../T76-rust-backend/17-schema-evolution.md)

---

**[← Previous](#chapter-16) · [Index](#reading-index) · [Next →](#chapter-18)**

**[Back to volume contents](#volume-contents)**

---

## Chapter 18

**[Victorian reading edition](#reading-index) / 18 · Entry 19 of 26**

**[← Previous](#chapter-17) · [Index](#reading-index) · [Next →](#chapter-19)**

### 18 · Of observability and the measures of service

One might furnish a chamber with a great number of clocks and yet remain ignorant of the hour at which a particular traveller arrived. A room full of clocks will not tell him which train was late unless he knows where each clock stands and what interval it measures. So it is with telemetry. Begin with the question that an operator must answer, and give each observation a defined meaning.

#### Define the service objective

For the reservation endpoint, let an eligible request be one admitted to the specified public operation under the stated measurement rules. Define success and the interval from the chosen entry point to the completion of the response. If the objective is that 99 percent of eligible requests succeed within 500 milliseconds over 28 days, a fast error does not count as a success. Decide explicitly how rejected requests, cancellations and timeouts enter the calculation. Excluding a whole class of failures can make a troubled service appear well.

With 100,000 eligible requests, the allowance is 1,000 unsuccessful or late requests under this definition. If 700 have already consumed the allowance, 300 remain for the window. A rolling window changes as old observations leave it. A short period with no requests supplies no evidence of good service and must be represented as no data.

#### Three instruments

A counter records accumulated events, such as completed requests by outcome. A gauge describes a value at a moment, such as the number of occupied pool connections. A histogram records a distribution of observations, from which one may estimate percentiles and calculate proportions below a threshold. Account for process restarts when deriving rates from counters. Choose histogram boundaries useful near the objective and check the precision of any estimated percentile.

A log records a particular event with context. A trace connects spans belonging to a request, making it possible to distinguish admission wait, pool acquisition, query execution and response construction. Sampling may omit the very request one wishes to inspect. The absence of a trace is therefore insufficient testimony that no request occurred. Correlate records through a suitably scoped identifier and avoid recording credentials or unnecessary personal data.

#### The cost of detail

A label creates a separate time series for every combination of its values. Twenty routes, five outcomes and four regions can yield 400 combinations before any other labels are added. A reservation identifier or raw URL can multiply this number without a useful bound. Put high-cardinality investigation details in appropriately controlled logs or traces, and use normalized route names in metrics. Establish retention and access rules for each signal.

#### Read the distribution

Suppose 99 requests take 50 milliseconds each and one takes 5 seconds. The mean is 99.5 milliseconds. That average gives little sense of the experience of the unlucky caller. Examine the proportion meeting the objective and the distribution of the slower requests. State the percentile convention and the number of observations. A percentile calculated for each server cannot generally be averaged to obtain the fleet percentile. Aggregate compatible histogram counts first, or use another method that preserves the distribution.

#### An inquiry into a slow afternoon

If latency rises while mean query time remains steady, consider pool exhaustion, admission delay, a change in request mix or a remote call made while holding a connection. Compare stage durations for representative slow traces with those from a healthy period. Examine pool occupancy and waiting time, then check whether a release or traffic change coincides with the shift. A coincidence may suggest the explanation. A controlled comparison, or a rollback under suitable conditions, can furnish stronger evidence.

An alert ought to name the objective at risk, the responsible service and the first useful investigation. Consider both short and sustained burn rates where traffic warrants them. Handle missing telemetry separately, for a silent exporter and an idle service can otherwise look alike. Review alerts after incidents and remove those for which no practical action can be named.

#### A specimen inquiry

An operator observes a rise in the fraction of late reservations. First establish that the measurement still covers the same entry and exit points. A change in instrumentation can resemble a change in the service. Next separate the observations by bounded outcome and route, and compare the distribution of pool wait with that of query execution. A rise in pool wait suggests investigating connection ownership and the workload occupying the pool.

Examine a small set of traces from the affected interval and compare them with a healthy one. Seek evidence against the leading explanation as well as for it. If the pool is not occupied when the waits occur, inspect the measurement and scheduling boundaries. Record the time window, population and uncertainty in the incident account. Where traffic is absent, distinguish an idle service from a failed exporter by a separate health signal.

#### Authorities and related examples

- [OpenTelemetry's observability primer](https://opentelemetry.io/docs/concepts/observability-primer/)
- [Contemporary edition of this chapter](../T76-rust-backend/18-observability.md)

---

**[← Previous](#chapter-17) · [Index](#reading-index) · [Next →](#chapter-19)**

**[Back to volume contents](#volume-contents)**

---

## Chapter 19

**[Victorian reading edition](#reading-index) / 19 · Entry 20 of 26**

**[← Previous](#chapter-18) · [Index](#reading-index) · [Next →](#chapter-20)**

### 19 · Of the investigation of performance

The promise of a speedy answer is of little substance until we have specified the inquiry, the conditions of its reception and the interval to be measured. A service may answer a solitary inquiry with admirable dispatch and yet keep a hundred callers waiting in the passage. The investigator must distinguish the time spent doing work from the time spent waiting for the privilege of doing it.

#### A budget for the request

Suppose the reservation operation has a design target of 500 milliseconds. One provisional allocation might allow 20 for admission, 40 for acquiring a connection, 60 for the database work and 250 for an external operation, leaving 130 for transport and other work. These numbers are allowances made in planning. They have not been obtained by measurement, and the sum of the stage percentiles does not in general yield the corresponding percentile of the whole request. An end-to-end measurement must settle whether the service meets its objective.

Describe the workload before making comparisons. Record the data size, distribution of hot keys, concurrency, arrival pattern, connection limits, hardware and version of the software. Separate a warm run from a cold start. An in-memory test can isolate application overhead, while a loopback database test exposes some driver and connection costs. Neither alone reproduces a deployed network or production contention.

#### Follow a regression

Consider the illustrative windows in the working papers. In the baseline, 9,960 of 10,000 requests meet the objective, the request p99 is 90 milliseconds, and peak pool use is 8 of 20. In the release window, 9,720 meet it and p99 rises to 580 milliseconds, although mean query time moves only from 28 to 30 milliseconds. The pool reaches 20 of 20. These figures are an exercise in diagnosis, and have not been measured on a running service.

A representative baseline trace spends 5 milliseconds in admission, 17 acquiring a connection, 28 in query and commit, and 8 in the response. Its total is 58. The release trace spends 6, 285, 30, 160 and 9 milliseconds respectively in admission, acquisition, query and commit, notification wait, and response. Its total is 490. The trace alone cannot show that all callers followed the same course. It directs attention to a possible connection held during the notification wait.

Inspect the lifetime of the connection in the code. If it remains checked out after commit while the application waits for a remote notification, release it before the independent wait. If the notification must survive a crash, record the intention in an outbox within the transaction and let a relay deliver it. Moving the wait changes delivery semantics, so verify the durable work path as well as the latency.

#### Test the explanation

The candidate window in the exercise has 9,950 requests within the objective, p99 of 98 milliseconds and peak pool use of 9 of 20. A comparable repeated run would support the proposed correction, though differences in traffic could still account for part of the change. Compare equal workloads, report variation across runs and examine traces from the tail. Preserve the failing case as a regression test where possible.

A closed-loop load generator waits for a response before issuing the next request. As the service slows, the generator may reduce its offered load and conceal the queue that would form under independent arrivals. Use an arrival model suited to the question, and account for requests that could not be issued or completed. Profile CPU and allocation separately from waiting. Reducing allocations may help a CPU-bound path while leaving a saturated pool unchanged.

#### Capacity and release

Increase load in controlled steps and observe throughput, queue time, errors and resource use together. A plateau in throughput accompanied by rising wait is evidence of a bottleneck. Extra workers can worsen contention. Set a bounded admission policy and test overload behavior. In a canary release, compare the same defined signals with the baseline and name the conditions for stopping or reverting. A favorable mean is insufficient when the tail or correctness has deteriorated.

#### What the figures cannot say

The baseline and release windows contain the same number of requests in the exercise, yet a fair comparison also requires a comparable arrival rate and mix. If the release received a greater share of contested seats, lock waits could account for some of the difference. Examine the distribution of contention and the number of retries. A pool at capacity is a symptom which several causes may produce.

In the proposed correction, commit the local transaction and release the connection before any independent notification wait. If delivery must survive a crash, persist the event with the reservation and let a relay handle it. Check that the relay's own backlog remains bounded or is subject to an explicit policy. A shorter response purchased by silently losing notifications would fail the original requirement.

The candidate figures illustrate a result near the baseline, with a small reduction in the proportion meeting the objective. Repeated measurements and a stated tolerance would be needed to judge whether that difference matters. Preserve the workload description and traces with the report so another investigator can repeat the inquiry.

#### Tables of the inquiry

The windows below are illustrative, not measurements from a running service.

| Window | Within objective | Request p99 | Mean query time | Peak pool use |
| --- | --- | --- | --- | --- |
| Baseline | 9,960 of 10,000 | 90 ms | 28 ms | 8 of 20 |
| Release | 9,720 of 10,000 | 580 ms | 30 ms | 20 of 20 |
| Candidate | 9,950 of 10,000 | 98 ms | 29 ms | 9 of 20 |

The traces are individual examples and do not establish the distribution of all requests.

| Stage | Baseline trace | Release trace |
| --- | --- | --- |
| Admission | 5 ms | 6 ms |
| Pool acquisition | 17 ms | 285 ms |
| Query and commit | 28 ms | 30 ms |
| Notification wait | 0 ms | 160 ms |
| Response | 8 ms | 9 ms |
| Total | 58 ms | 490 ms |

#### Authorities and related examples

- [OpenTelemetry signals documentation](https://opentelemetry.io/docs/concepts/signals/)
- [PostgreSQL's performance tips](https://www.postgresql.org/docs/current/performance-tips.html)
- [recorded in-memory measurement](../T76-rust-backend/examples/reservation-lab/measurement-2026-12-26.md)
- [loopback comparison](../T76-rust-backend/examples/reservation-lab/http-measurement-2026-12-26.md)
- [Contemporary edition of this chapter](../T76-rust-backend/19-performance-investigation.md)

---

**[← Previous](#chapter-18) · [Index](#reading-index) · [Next →](#chapter-20)**

**[Back to volume contents](#volume-contents)**

---

## Chapter 20

**[Victorian reading edition](#reading-index) / 20 · Entry 21 of 26**

**[← Previous](#chapter-19) · [Index](#reading-index) · [Next →](#chapter-21)**

### 20 · Of identity, authority and the ordering of operations

At the public entrance of the service, a request may present itself in the most irreproachable form and yet come from a person without authority to make it. A request may be perfectly formed and yet concern a reservation which belongs to another account. The design must distinguish the identity of the caller from the permission to perform the particular action.

#### The authority of a request

Authentication establishes a principal by a defined and verified means. Authorization asks whether that principal may perform this operation upon this resource. A valid identity token confers no universal permission. The particular action and the particular resource remain to be examined. Validate the token according to the configured issuer, audience, signature and time requirements. Do not accept an account identifier in a request body as proof of ownership. Derive or check account scope against the principal and enforce the rule on reads as well as writes.

An endpoint which retrieves a reservation by its identifier alone may disclose another account's record. Scope the lookup to the authorized account or enforce an equivalent policy at the data boundary. Test a caller who possesses a real identifier from a different account. Include list, update and cancellation paths, where an overlooked route can undo the care bestowed upon creation.

#### The limits of trust

A reverse proxy may supply information about the original connection. Such information is trustworthy only when the deployment ensures that requests arrive through a configured trusted proxy and that the relevant headers are controlled there. Direct access to the application can otherwise permit a caller to invent the same headers. Protect transport with TLS at the appropriate boundaries and document where it terminates.

Treat input as data throughout its passage. Bound request sizes, validate types and allowed values, and use parameterized queries for values. A dynamic sort column cannot ordinarily be supplied as a value parameter. Select it from an explicit allowlist of known SQL expressions. Encode output for the context in which it is placed. Avoid placing secrets, bearer tokens or unnecessary personal records in logs.

#### Configuration and change

A missing secret or an invalid deadline should be discovered at startup when possible. Validate configuration as a whole, including relationships such as a pool limit and the maximum number of admitted operations. Supply secrets through the deployment's protected mechanism and arrange rotation with an overlap or other tested transition. A rotation that succeeds in the secret store can still strand a process holding an old credential.

Readiness answers the question whether an instance should receive traffic. Liveness concerns the health of the process which is already running. A transient dependency outage may warrant removing readiness without repeatedly restarting the process. During shutdown, stop admitting new work, allow a bounded interval for in-flight operations, and preserve durable work for recovery. Explain what happens to requests whose response is lost after commit.

#### Evidence for the boundary

Exercise invalid, expired and wrongly scoped credentials, cross-account identifiers, overlarge bodies, unexpected sort values and missing configuration. Test trusted and untrusted proxy paths according to the actual deployment. Verify that logs remain useful without disclosing credentials. A passing test of a policy function cannot establish that every route invokes it. Inspect route integration and test the deployed trust boundaries as well.

Security depends upon assumptions about the surrounding system. Record which components are trusted, which are exposed and who can change configuration. Revisit the assumptions when a new client, proxy or administrative interface is introduced.

#### A request across the threshold

Let a valid principal for account A request a reservation belonging to account B. A successful signature check establishes the identity asserted by the trusted issuer. It supplies no permission for B's record. The lookup or policy layer must reject the access without revealing information which the public contract reserves to B.

Consider also a client who supplies a sort expression containing SQL syntax. A value parameter is appropriate for a seat label, while the choice of sort expression must come from the service's own allowlist. Reject an unknown choice. Test the actual route with both values, and ensure that the same rule applies to administrative paths exposed to callers.

During a credential rotation, observe the behavior of an instance which has not yet received the new secret. A tested overlap or coordinated restart can avoid a sudden loss of database access. During a rolling shutdown, readiness may take time to propagate. The application must therefore enforce its own admission state while the routing system catches up. Record what became unready, what drained and what remains uncertain.

#### Authorities and related examples

- [OWASP authorization guidance](https://cheatsheetseries.owasp.org/cheatsheets/Authorization_Cheat_Sheet.html)
- [OWASP SQL injection prevention guidance](https://cheatsheetseries.owasp.org/cheatsheets/SQL_Injection_Prevention_Cheat_Sheet.html)
- [RFC 9110 authentication semantics](https://www.rfc-editor.org/rfc/rfc9110.html#section-11)
- [Contemporary edition of this chapter](../T76-rust-backend/20-service-security-operations.md)

---

**[← Previous](#chapter-19) · [Index](#reading-index) · [Next →](#chapter-21)**

**[Back to volume contents](#volume-contents)**

---

## Chapter 21

**[Victorian reading edition](#reading-index) / 21 · Entry 22 of 26**

**[← Previous](#chapter-20) · [Index](#reading-index) · [Next →](#chapter-22)**

### 21 · Of durable work and the repetition of delivery

The entry in a ledger and the delivery of a notice concerning it are two events, between which an interval of considerable consequence may intervene. If the messenger is lost, the entry remains. The question is how to preserve the obligation of delivery without pretending that a local transaction can govern an independent recipient.

#### An obligation entered with the fact

Within one database transaction, write the reservation, its idempotency result and an outbox record describing the event. If the transaction rolls back, none of the three becomes visible. If it commits, the event remains available to a relay after a process failure. Give the event a stable identifier and a defined payload. The outbox records an intention to deliver. Of the recipient’s progress its presence alone affords no knowledge.

A relay selects pending work, sends the event and records acknowledgment. If the recipient durably accepts the event and the relay crashes before recording success, the relay may send it again after recovery. An acknowledgment can also be lost in transit. A delivery scheme which retries such uncertain sends must admit duplicates.

#### The receiving ledger

A consumer can record an event identifier in an inbox table with a uniqueness constraint. In the same local transaction, insert the identifier if absent and apply the intended change only when the insertion succeeds. The first SQL paper illustrates an insertion which returns a row only for a new identifier. The second concerns the state change. If the expected number of rows is not affected, roll back both changes and investigate the discrepancy.

Suppose a new event is inserted and the process fails before the transaction commits. Neither the inbox entry nor the change survives, so a retry can perform both. If the transaction commits and the acknowledgment is lost, the next delivery finds the identifier already present and does not apply the change again. Acknowledge only after the transaction has committed. If the outcome of commit is unknown, retry through the same deduplication path.

This protection covers the effects within the consumer's transaction. An independent email or external payment cannot be made atomic merely by recording an inbox row. Such an effect needs its own durable workflow or an idempotency facility at the recipient. Establish how long identifiers are retained and what happens when a very old event is replayed.

#### Order and identity

A repeated identifier must denote the same event. Conflicting payloads under one identifier indicate a defect or a breach of the contract and should be surfaced. For changes to one reservation, an aggregate revision can help detect gaps or out-of-order delivery. A consumer may defer a later revision, reject a stale one or rebuild from an authoritative state. Choose according to the meaning of the event. A complete state replacement and a balance adjustment have different ordering requirements.

#### Keeping the passage open

Bound retry frequency and use a delay that prevents a failing recipient from being overwhelmed. Track the age of the oldest pending event, delivery attempts, duplicate rates and permanently failing records. A poison event needs an explicit quarantine and repair procedure. Multiple relays require a tested claim or lease mechanism, with recovery for abandoned claims. A lease may expire while a slow sender is still active, so deduplication remains necessary.

Test the crash points on both sides of commit and acknowledgment. Include duplicate delivery, a consumer failure after inserting the inbox row, a missing target record, an out-of-order revision and a relay restart. The working timeline records the distinct moments at which the parties may disagree about what has happened.

#### The contested receipt

Two workers belonging to the same consumer may receive the same event concurrently. The inbox's unique key includes the consumer identity and event identifier. The insertion returns a row only to the transaction which obtains the new entry. The other transaction must follow the database's conflict behavior and must not apply the change merely because its insertion statement completed without an error.

The state update in the second paper must affect the intended account row. If it affects none, roll back the inbox insertion with the update. Otherwise the next delivery might be discarded as already processed although the effect never occurred. A failed update and a duplicate receipt are distinct outcomes. Check the affected-row count and acknowledge only after the transaction's outcome is established.

An event revision can reveal that revision 4 arrived before revision 3. A full replacement may permit skipping the older value under a defined rule. An increment usually cannot be skipped without losing part of the total. Store sufficient information to detect the difference and specify a repair path. Monitor the age of unresolved gaps as well as ordinary delivery lag.

#### Working papers

The first statement claims an event identifier. Only a successful new claim permits the second statement, in the same transaction. The application must check its affected-row count.

```sql
INSERT INTO processed_events (consumer, event_id)
VALUES ($1, $2)
ON CONFLICT (consumer, event_id) DO NOTHING
RETURNING event_id;
```

```sql
UPDATE account_totals
SET reserved_count = reserved_count + 1
WHERE account_id = $3;
```

#### Tables of the inquiry

The timeline distinguishes durable acceptance from the relay’s later record of success.

| Step | Relay | Downstream |
| --- | --- | --- |
| 1 | Reads event E and sends it | Receives E |
| 2 | Awaits acknowledgment | Durably accepts E and acknowledges |
| 3 | Crashes before recording success locally | E is already accepted |
| 4 | After recovery, sees E still pending and sends again | Receives E a second time |

#### Authorities and related examples

- [AWS's transactional outbox pattern](https://docs.aws.amazon.com/prescriptive-guidance/latest/cloud-design-patterns/transactional-outbox.html)
- [PostgreSQL's INSERT reference](https://www.postgresql.org/docs/current/sql-insert.html)
- [PostgreSQL transaction lab](../T76-rust-backend/examples/postgres-transactions/README.md)
- [Contemporary edition of this chapter](../T76-rust-backend/21-durable-work.md)

---

**[← Previous](#chapter-20) · [Index](#reading-index) · [Next →](#chapter-22)**

**[Back to volume contents](#volume-contents)**

---

## Chapter 22

**[Victorian reading edition](#reading-index) / 22 · Entry 23 of 26**

**[← Previous](#chapter-21) · [Index](#reading-index) · [Next →](#chapter-23)**

### 22 · An account of the service as a whole

We are now in a position to trace the fortunes of a reservation through the several offices whose separate duties have occupied us. The value of the exercise lies in the passage between the instruments. A guarantee made at one boundary may cease at the next, and the engineer must be able to point to the place where its authority ends.

#### Begin with the promises

The caller may request a seat for an account and repeat the request when the answer is lost. Two callers may contend for the same seat. The service must prevent conflicting confirmed reservations, recognize a repetition of the same request and preserve the obligation to announce a committed change. It must also bound the work admitted under load. State the scope of each promise before selecting a component to fulfill it.

The working table follows the successful operation through transport, identity, admission, domain logic, storage and delivery. Notice that a well-formed request has yet to earn permission, and permission does not establish availability. A permit bounds only the region it encloses. A database commit establishes the local facts, while the relay may still have work before it.

#### Two callers and one seat

Give the first caller a scoped idempotency key and a canonical representation of the request. The transaction attempts the reservation under the database's chosen uniqueness or locking rule. It records the result and outbox event together. If the response disappears after commit, the caller can repeat the key and receive the recorded outcome. Reuse of the key for a different request is a conflict which must be reported.

The second caller may use a different key for the same seat. Idempotency alone cannot prevent that conflict. The database must enforce the seat invariant across both transactions. One operation may succeed while the other receives a defined conflict. The application must distinguish the conflict from a transient database failure and avoid claiming a success it has not established.

#### Pressure and departure

When the admission limit is reached, wait only within the request's remaining deadline or reject according to the public contract. Bound the body and queued work as well as the active operations. If shutdown begins, stop admitting new work and give in-flight operations a finite opportunity to finish. A caller who disconnects may leave behind a committed reservation. The stored result is the means of resolving that uncertainty.

The relay operates independently of the response. If its acknowledgment is lost, duplicate delivery is possible and the consumer's own transaction must handle it. Telemetry should identify the stages and outcomes without using unbounded identifiers as metric labels. Missing sampled traces leave uncertainty which other evidence must address.

#### What would convince us

Use domain tests for validation and key comparison, database integration tests for competing transactions, and HTTP tests for status and response contracts. Exercise the interval after commit and before response, and the interval after delivery and before acknowledgment. Load tests should measure admission wait, pool use, tail latency and the behavior of rejected requests. A deployment rehearsal should cover mixed versions and shutdown.

A modular service can keep the local transaction simple and the deployment modest. Splitting responsibilities among services may permit independent scaling or ownership, while introducing additional network failures and consistency boundaries. Compare designs against the same promises and operating costs. The architecture is most persuasive when its limitations can be stated as clearly as its successes.

#### The account of a failed passage

Suppose the first caller's response disappears after commit. The second attempt reaches another instance. It must find the same scoped result in durable storage and compare the meaning of the request. If the record is still being created, the service follows its declared wait or in-progress policy. A local cache of completed replies may assist, but cannot be the sole witness to a result written on another instance.

Now suppose a second caller uses a different key for the same seat. The key constraint cannot settle the contest. The seat constraint or other chosen transaction protocol must do so. Record the resulting conflict according to the contract, and make a repeated request with that key behave consistently within the retention period.

Finally, suppose the relay stops after the recipient has accepted the event. Recovery may deliver it again. The consumer must protect its own effect with its own transaction. An end-to-end claim of exactly one effect requires stating which effects are covered, for how long, and which independent systems participate. The local commit alone supplies no such universal assurance.

#### Tables of the inquiry

The table follows one successful operation and states the limits of each boundary.

| Boundary | Action | Responsibility and limitation |
| --- | --- | --- |
| Edge and transport | Enforce configured connection/body limits; parse a request | A parsed request is not yet authorized or a valid reservation. |
| Identity and policy | Establish principal and authorize this account for the event | Trust only validated identity from a configured source; apply policy on every path. |
| Admission | Acquire a bounded permit within the remaining deadline | The permit limits its defined region; it does not necessarily bound buffered bodies or external work. |
| Application/domain | Validate labels, form a scoped key and canonical request representation | Syntax validation does not establish seat availability. |
| Database | Atomically record the reservation, idempotency result and outbox event | Uniqueness and transaction scope protect local invariants; external delivery remains separate. |
| Response and relay | Return the stored outcome; a relay later sends the event | The response can be lost after commit; relay delivery can duplicate. |
| Telemetry | Record bounded outcomes and timings across the operation | Sampling and telemetry failures limit what can be inferred from missing data. |

#### Authorities and related examples

- [Contemporary edition of this chapter](../T76-rust-backend/22-integrated-architecture.md)

---

**[← Previous](#chapter-21) · [Index](#reading-index) · [Next →](#chapter-23)**

**[Back to volume contents](#volume-contents)**

---

## Chapter 23

**[Victorian reading edition](#reading-index) / 23 · Entry 24 of 26**

**[← Previous](#chapter-22) · [Index](#reading-index) · [Next →](#chapter-24)**

### 23 · Of channels, workers and the ownership of work

A keeper entrusted with a single instrument can often spare a company of callers the confusion of attempting to handle it together. In an asynchronous program a worker can own a resource and receive commands through a channel. The arrangement gives a definite place to examine the order of work, although the keeper's capacity remains finite.

#### The command and its answer

A command carries the data needed for an operation. A response channel can return the result to the caller. The worker receives a command, performs the operation and attempts to send the answer. Ownership of the resource stays with the worker. Define which errors belong to the operation and which indicate that the worker has stopped or the reply was lost.

A bounded channel limits the number of queued messages. It does not by itself bound the bytes in each message or the memory retained by callers waiting to send. Limit payload size and admission where those resources matter. A successful send attests that the command entered the channel under its contract. Of the completion of the operation it gives no assurance.

#### The queue under unequal rates

Suppose a worker completes 50 commands each second while callers offer 80. In a simplified steady account the queue grows by 30 commands per second. A queue of 300 fills in about ten seconds from empty. Thereafter senders must wait or fail according to policy. A larger queue postpones saturation and can lengthen the time spent waiting. Real arrival variation and service times change this estimate.

Measure queue occupancy, send wait, service time and rejection. A deadline may expire while the command is still queued. If the caller drops its reply receiver, the worker may discover that no one awaits the answer. That fact does not undo an operation already performed. Define whether queued work can be canceled before it starts and how a caller can recover the result of an uncertain write.

#### Closure and fairness

In common channel designs the receiver observes closure only after all sending handles have been dropped and buffered messages have been drained. A forgotten sender clone can keep a worker alive indefinitely. Arrange explicit shutdown ownership, decide whether to drain or reject remaining commands, and bound the time allowed for either course. Test a shutdown with a sender still held by a background task.

A single queue may allow one busy account to dominate the service. Where fairness is required, consider per-account admission limits or an explicit scheduling policy. The choice must preserve the ordering guarantees the resource needs. An unbounded collection of per-account queues can itself become a resource problem.

#### When a worker is useful

A lock may be simpler for a short, synchronous update with a well-defined critical section. A worker can suit a resource whose operations must be serialized or whose protocol has a natural owner. A slow command then delays those behind it. Consider whether independent operations can safely proceed elsewhere. A channel within one process supplies no durable record of its commands. If commands must survive a crash, record them in a durable system and define recovery.

#### The command whose answer is lost

A caller sends a command to change a record and then drops its reply receiver. The worker may have completed the change before it notices the missing receiver. A failed reply send tells us only that the answer could not be delivered through that channel. To recover an uncertain durable write, use the operation's stable key and its recorded result.

If commands may be canceled while queued, define a point at which the worker checks their deadline or cancellation state. Once an operation has begun, its own protocol determines whether it can stop safely. A deadline checked before a database command cannot guarantee that a remote commit will be prevented afterward.

For a worker with several kinds of command, a long operation may delay short ones. Measure service times by bounded command category. Separate independent resources when the ordering contract permits it, or impose a fair scheduling rule. A queue which remains full can conceal starvation even while the aggregate completion rate looks respectable.

#### Authorities and related examples

- [Tokio channels tutorial](https://tokio.rs/tokio/tutorial/channels)
- [synchronization module](https://docs.rs/tokio/latest/tokio/sync/)
- [reservation lab worker](../T76-rust-backend/examples/reservation-lab/README.md)
- [Contemporary edition of this chapter](../T76-rust-backend/23-channels-and-workers.md)

---

**[← Previous](#chapter-22) · [Index](#reading-index) · [Next →](#chapter-24)**

**[Back to volume contents](#volume-contents)**

---

## Chapter 24

**[Victorian reading edition](#reading-index) / 24 · Entry 25 of 26**

**[← Previous](#chapter-23) · [Index](#reading-index) · [Next →](#chapter-25)**

### 24 · Of query plans, indexes and the order of pages

The correctness of an answer does not of itself commend the labour by which the database has obtained it. The investigator must attend both to the rows requested and to the path the database takes in finding them. An index is an additional structure, maintained at some cost, whose value depends upon the work actually demanded of it.

#### The order of a page

Consider a list of active reservations for one account, ordered by creation time and then by reservation identifier, both descending. The identifier breaks ties between rows with the same timestamp. The first page returns the first twenty rows in that order. For the next page, use the final pair from the preceding page as the cursor and select pairs strictly less than it. The first SQL paper shows the predicate.

The ordering fields must have defined null handling. For the simple tuple comparison shown, use non-null fields and a unique tie-breaker within the relevant scope. Bind cursor values as parameters and verify the caller's account scope independently. A cursor does not grant permission. If rows are inserted or changed between pages, a live listing can differ from a snapshot. Decide whether this is acceptable or whether the operation needs a snapshot or other stable view.

#### The access path

A suitable index can begin with the account key and continue with the ordering pair. A partial index restricted to active rows may help when the query predicate permits its use. The working SQL illustrates the relationship. Check the database's actual plan with representative data. The planner may reasonably choose a sequential scan for a small table or a query returning much of it.

An estimated plan describes the planner's expectations. An analyzed plan executes the statement and reports actual observations. Use it with care, particularly for statements that modify data. Compare estimated and actual row counts, loops, buffer activity and time. A large estimation error may suggest stale statistics or correlated values. One execution with the data already warm affords little account of the behaviour of the query under a concurrent load.

#### The price of the index

Each insertion and relevant update must maintain the index. Storage, write amplification and maintenance matter, especially when several similar indexes cover the same work. A concurrent index build has its own operational restrictions and can leave an invalid index after failure. Consult the deployed database version's documentation and rehearse the operation against a representative workload.

#### The multiplication of small queries

A page of twenty reservations followed by one customer lookup per row can issue twenty-one queries. A join or a bounded batch lookup may reduce the round trips. Check the semantics carefully. A join can duplicate reservations when the relationship is one-to-many, and a batch must restore the desired association and ordering. Preserve account scoping in either design.

Test pages with equal timestamps, empty results, a final partial page and changes between requests. Test permissions and cursor handling separately from query plans. A correct answer does not prove an efficient access path, and a favorable plan does not prove that the query returns the right account's rows.

#### A page under examination

Let two reservations share a creation time and have identifiers 31 and 30. In descending order, 31 precedes 30. A cursor ending at the pair containing 31 permits the next query to include 30. A predicate using the timestamp alone would skip it. Bind the pair as values and keep the account predicate in every query.

The first SQL paper obtains the initial page. The second applies the strict tuple comparison for the next page. The third proposes an index matching the account and ordering for active reservations. The planner may still prefer another path for a small table. Compare estimated and actual rows under representative distributions, including accounts with unusually many reservations.

An analyzed plan executes the statement. Use a safe environment and take particular care with writes or functions having side effects. A transaction rolled back afterward does not necessarily undo every external effect. Record the database version, statistics and data shape along with the plan. A plan from an empty development table has little bearing on a crowded production account.

#### Working papers

The statements show the first page, the subsequent page and a possible supporting index. The index is a design candidate whose use must be checked against the actual workload.

```sql
SELECT reservation_id, created_at
FROM reservations
WHERE account_id = $1 AND status = 'active'
ORDER BY created_at DESC, reservation_id DESC
LIMIT 20;
```

```sql
SELECT reservation_id, created_at
FROM reservations
WHERE account_id = $1 AND status = 'active'
  AND (created_at, reservation_id) < ($2, $3)
ORDER BY created_at DESC, reservation_id DESC
LIMIT 20;
```

```sql
CREATE INDEX reservations_active_page_idx
ON reservations (account_id, created_at DESC, reservation_id DESC)
WHERE status = 'active';
```

#### Authorities and related examples

- [using EXPLAIN](https://www.postgresql.org/docs/current/using-explain.html)
- [multicolumn indexes](https://www.postgresql.org/docs/current/indexes-multicolumn.html)
- [CREATE INDEX](https://www.postgresql.org/docs/current/sql-createindex.html)
- [Contemporary edition of this chapter](../T76-rust-backend/24-queries-and-indexes.md)

---

**[← Previous](#chapter-23) · [Index](#reading-index) · [Next →](#chapter-25)**

**[Back to volume contents](#volume-contents)**

---

## Chapter 25

**[Victorian reading edition](#reading-index) / 25 · Entry 26 of 26**

**[← Previous](#chapter-24) · [Index](#reading-index) · [Return to index](#reading-index)**

### 25 · Of caches and the uncertainty of a copied observation

To the reader of a cache, the convenience of a ready copy is considerable, though the authority for its contents resides elsewhere. The convenience is purchased with a question of time. How old may the copy be, and what must happen when the original changes? Until the answer is given, an invalidation message is only a gesture towards consistency.

#### A copy overtaken

Let a reader miss in the cache and fetch revision 1 from the database. Before the reader fills the cache, a writer commits revision 2 and invalidates the old entry. The reader then inserts revision 1. The invalidation has occurred, yet the cache again contains an obsolete value. A time-to-live limits the residence of the entry under ordinary conditions, while leaving the contest between the reader and writer quite possible.

A version-aware design may retain a revision marker when invalidating. If revision 2 is already known, an atomic conditional fill can reject revision 1. The comparison and insertion must occur together at the cache boundary. A separate check followed by a write leaves another interval for the same race. Define the scope and monotonicity of revisions, including what happens when a record is deleted and recreated.

#### The limits of a marker

A marker may be evicted, lost during a restart or never published because the writer crashes after committing. In these cases the cache can forget that a newer revision exists. A durable change stream or outbox can improve the delivery of invalidations, though it introduces delay and duplicate messages. A replica used for fills may itself lag behind the primary. State which stale reads are acceptable and for how long, and choose a read path appropriate to that promise.

For an authorization revocation or another decision requiring current authority, a stale cached permission may be unacceptable. Consult the authoritative source or use a protocol with the required consistency properties. A short expiry alone does not establish immediate revocation.

#### Many readers at the same door

When a popular entry expires, many callers may fetch it at once. Local single-flight coordination can share one in-progress fetch among callers in a process. Define who owns that work if one caller cancels. A local mechanism does not coordinate other processes. Expiry jitter, bounded refresh and capacity limits may reduce synchronized load. A distributed lease needs expiry and ownership rules, and a late holder must not overwrite a newer result.

A cache outage may send the whole workload to the database. Bound fallback concurrency and test the degraded mode. Where stale data is permitted, a controlled stale response may preserve availability. Where it is forbidden, return a defined failure rather than silently weakening the contract.

#### Measure the bargain

Observe hit and miss rates, source load, fill latency, rejected stale fills, invalidation delay and the age of served entries where measurable. Even a very high proportion of successful cache lookups may be accompanied by incorrect answers. Test the interleaving of a miss, a write, an invalidation and a delayed fill. Also test marker loss, replica lag, duplicate invalidations and process restart. Compare the operational cost of the chosen mechanism with the value of the saved work and the consequences of a stale result.

#### A careful account of the race

At the first moment the reader misses and obtains revision 1 from the source. At the second the writer commits revision 2. At the third the cache receives the invalidation, and at the fourth the delayed reader fills the old value. The order of these events is sufficient to defeat a simple delete-on-write policy. A test can hold the reader between its fetch and fill, perform the write and invalidation, then release the reader.

With a retained revision marker, the invalidation can advance the known revision to 2. The fill must compare revision 1 against that marker atomically and decline to replace it. If the marker disappears before the fill, this particular defense is lost. A complete design must say how marker loss is detected or bounded, and how the database commit is connected to publication of the invalidation.

For a frequently read display, a bounded period of staleness may be acceptable. For a permission that has just been revoked, the same delay may violate the contract. Classify the data before selecting the mechanism. Test both a cache outage and the recovery of a cold cache, when many concurrent misses may otherwise fall upon the source at once.

#### Authorities and related examples

- [Redis's cache-aside guide](https://redis.io/docs/latest/develop/use-cases/cache-aside/)
- [Redis client-side caching documentation](https://redis.io/docs/latest/develop/clients/client-side-caching/)
- [Contemporary edition of this chapter](../T76-rust-backend/25-cache-consistency.md)

---

**[← Previous](#chapter-24) · [Index](#reading-index) · [Return to index](#reading-index)**

**[Back to volume contents](#volume-contents)**
