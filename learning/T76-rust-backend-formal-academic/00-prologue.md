**[Rust backend architecture · Formal academic edition](README.md) / 00 · Prologue — What Rust backend architecture involves / Entry 1 of 26**

**[← Previous](README.md) · [Index](README.md) · [Next →](01-futures.md)**

---

# 00 · Prologue — What Rust backend architecture involves

A backend service receives a request, determines the applicable rules, accesses durable state and returns an outcome. A service may have a small public interface while coordinating many moving parts behind it. A request to reserve a seat, for example, may pass through an HTTP handler, domain rules, a database transaction and an audit log. Each step has different failure modes. Architecture is the work of choosing boundaries and responsibilities so that those steps continue to make sense together as the service changes.

Rust brings a particular set of tools to this work. Its ownership and borrowing rules constrain how values can be accessed and how long references remain valid. Its type system can express distinctions between valid and invalid states. Its concurrency primitives make shared access explicit. These tools help prevent important classes of memory errors, but they do not establish that a reservation is unique or that a remote write happened exactly once. Those properties depend on the service's design and its environment.

## How the ideas developed

The coordination of independently proceeding computations has long presented a central problem in systems programming. Threads allow multiple flows of control within a process. Shared memory makes communication convenient, while introducing the need to coordinate access. Research on communicating processes explored a different way to reason about concurrency through explicit communication. Both approaches appear in modern services. Tasks can exchange messages through channels or share data under a lock.

Network services add a second problem. A request can cross a process or machine boundary, and a missing response leaves the caller uncertain about what happened remotely. Database transactions and HTTP's method semantics address different parts of this uncertainty. Neither makes arbitrary operations across independent systems automatically atomic. This distinction becomes important when a client retries a write.

Hoare's 1978 paper on communicating sequential processes described parallel composition with explicit input and output between processes. Its model made communication visible in the program's structure. A Rust channel is a practical communication primitive, although its buffering, ownership and scheduling rules differ from the paper's model.

Another question is how to specify an object when operations overlap. Herlihy and Wing's work on linearizability formalized the idea that completed concurrent operations can be understood as taking effect at points between invocation and response, in an order consistent with real time. For a process-local reservation book protected by one mutex, the insertion or conflict decision inside the critical section can serve as the point for reasoning about a call. This argument assumes every relevant access uses that mutex. It does not establish the same property for independent processes or an external service.

Rust's async and await syntax became stable in Rust 1.39 in 2019. It expresses computations that can suspend while waiting for work such as network I/O. An executor polls futures and can run other ready tasks while one is waiting. The model lets many operations share a smaller set of worker threads. It also makes blocking calls, lock lifetimes and cancellation important design concerns.

## A service viewed from the outside

The operation of a reservation API affords a convenient illustration. A client submits a seat identifier and a request identifier. The service validates the request, attempts to reserve the seat, and records a result. A second submission with the same request identifier should have a defined meaning. If the first response disappeared, the client needs a safe way to learn the original outcome.

A handler can parse HTTP input without deciding every business rule. A domain component can enforce the meaning of a reservation. A database can enforce uniqueness across all service instances. Instrumentation can show how long requests waited for a connection and how long the database spent executing a query. The architecture connects these responsibilities and states which guarantees each one provides.

## Why architecture is a separate skill

The correctness of an individual function provides insufficient assurance of the correctness of the service in which it participates. A function might check that a seat is free and return true. Another request can reserve the seat before the first caller writes its result. The function's answer was accurate when it ran, while the overall operation violated the reservation rule. Architecture requires us to identify the interval over which a claim must remain true and to decide which component can enforce it.

A similar distinction appears in performance. Making a handler asynchronous can free a worker during I/O waits. It does not increase the number of connections a database can serve. If more requests reach the database than it can process, the service still needs limits and a policy for overload.

For a technical evaluation, these distinctions determine what evidence is useful. A unit test can establish that a validation function rejects an empty identifier. A concurrent integration test can establish that two requests cannot both reserve the same seat under the tested conditions. Reviewing the schema and transaction logic helps explain why the observed result should generalize.

## Reading this unit

The first two chapters establish the concepts of futures, scheduling and shared state. Familiarity with functions, structs and basic control flow is useful. The ownership and error chapters explain the Rust-specific concepts used in later examples. They address the largest gap in the baseline. The next chapters cover cancellation, ownership and service boundaries, data correctness, reliability, and repeatable evaluation. Chapter 08 joins the ideas in a worked reservation flow. Chapters 09–11 return to the async and concurrency foundations in greater depth, from executor scheduling to admission control and shutdown; chapter 12 develops reproducible delivery and integration testing. Chapters 13–22 then develop domain design, error handling, HTTP contracts, transactional isolation, schema changes, observability, performance, operational security, durable messaging and an integrated architectural review. Chapters 23–25 examine channel-driven workers, query planning, and cache consistency.

The unit targets working knowledge and selected advanced situations. A multiple-choice result cannot establish implementation skill or production experience. The examples explain mechanisms and assumptions directly, with no exercises required. A fuller role textbook can extend the treatment to additional design alternatives, operational practice and implementation details.

## Sources for context

- [Herlihy and Wing's work on linearizability](https://www.cs.columbia.edu/~wing/publications/CMU-CS-90-151.pdf) develops a correctness condition for concurrent objects.
- [Rust's async/await RFC](https://rust-lang.github.io/rfcs/2394-async_await.html) explains the language design.
- [Rust 1.39 release discussion](https://blog.rust-lang.org/2019/11/07/Async-await-stable) describes the stabilization of async and await.
- [Hoare's 1978 paper on communicating sequential processes](https://www.cs.cmu.edu/afs/cs/user/crary/www/819-f09/Hoare78.pdf) describes communication as a structuring principle for concurrent programs.
- [The Rust Book on concurrency](https://doc.rust-lang.org/book/ch16-00-concurrency.html) introduces threads and shared state.
- [Tokio's tutorial](https://tokio.rs/tokio/tutorial) explains an executor and its tasks.
- [PostgreSQL transaction documentation](https://www.postgresql.org/docs/current/tutorial-transactions.html) describes transaction boundaries.

## Analytical synthesis

The distinction between a local guarantee and a service-wide invariant is fundamental to the ensuing account. A mutex may establish an ordering among threads sharing one allocation, while a database constraint governs independent processes writing to the same database. The scope of the guarantee must therefore be stated whenever a mechanism is proposed as a solution.

---

**[← Previous](README.md) · [Index](README.md) · [Next →](01-futures.md)**
