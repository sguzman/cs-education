**[Victorian reading edition](README.md) / 00 · Entry 1 of 26**

**[← Index](README.md) · [Index](README.md) · [Next →](01-futures.md)**

# 00 · Prologue — The offices of a Rust backend

Of the many offices in which a modern service is employed, none affords a plainer view of its difficulties than the humble office of keeping a reservation.

## The office behind the request

Imagine the office of a theatre, at the hour when its doors are about to open. A patron asks for a particular seat. The clerk must discover whether the seat exists, whether the patron may claim it, and whether another clerk has already entered a name against it. A second clerk, working at the next desk, may receive the same request. The difficulty lies in the interval between looking at the register and making the entry.

A network service encounters this difficulty in a less visible form. An HTTP request arrives at one of several processes. The process parses the request, establishes the caller's authority, applies the rules of the domain and asks a database to record the result. It may then send a response which never reaches the caller. The register may stand in perfect order, whilst the patron, to whom no answer has been delivered, remains in doubt of the result.

Rust supplies means of describing the ownership of values and the conditions under which they may be shared. Its type system can distinguish an unexamined string from a validated seat label. Its synchronization primitives can protect a register held in one process. Neither the compiler nor a local lock can compel another process to consult that register. For a rule that must hold across the whole service, the place of enforcement must be chosen with care.

## How the problem acquired its present form

The study of concurrent computation long preceded the present fashion for network services. In 1978 C. A. R. Hoare described a model in which sequential processes communicate explicitly through input and output. The model made the exchange of information part of the structure of a program. A modern Rust channel shares that concern, although its buffering and scheduling rules need not resemble those of Hoare's model.

Herlihy and Wing subsequently developed linearizability as a way of reasoning about concurrent objects. In a linearizable history, each operation can be understood as taking effect at some point between its invocation and its response, with the resulting order respecting real time. In a process-local reservation book, the insertion or the decision that a seat is taken can furnish such a point, provided every relevant access uses the same lock. The argument ends at the boundary of that object.

Rust 1.39 stabilized async and await in 2019. A computation may now suspend while waiting for a socket, allowing an executor to poll other ready work. The economy in worker threads is considerable in suitable workloads. It brings questions of ownership, cancellation and admission which an ordinary sequence of function calls can more readily conceal.

## The route through the volume

Some acquaintance with functions, structs and ordinary control flow will make the first chapters more agreeable. Chapters 01 through 08 introduce futures, shared state, cancellation, domain boundaries, transactions, measurement and testing. The reservation service gathers these ideas into a single account. Chapters 09 through 12 return to scheduling, overload, shutdown and reproducible delivery with a closer examination of their mechanisms.

Chapters 13 through 22 follow ownership into public interfaces, errors, HTTP contracts, isolation, migrations, observability, performance, security and durable work. An integrated review considers the service as a whole. The final three chapters examine workers, query plans and caches. The companion labs supply runnable examples, with their limitations recorded in the original edition's verification notes.

This edition teaches the same modern subject in a deliberately nineteenth-century literary register. Its theatre is an illustration, not a claim that the machinery belonged to the Victorian period. The technical terms retain their current meanings. Reading the volume does not establish a proficiency grade, and the separate assessments remain available in the study catalog.

## The reader's working papers

The volume supposes a reader who can follow a function and distinguish a value from a reference. One need not have administered a database. When a term first becomes necessary, we shall give it a meaning in the course of the inquiry. Keep the original code papers beside the account. They are deliberately small, and some are sketches whose missing surroundings are indicated. The runnable laboratories supply those surroundings where available.

In reading an example, ask three questions. What is the fact upon which the next decision depends? Who may change that fact before the decision takes effect? What evidence would distinguish a completed operation from one whose answer has merely been lost? The answers alter as we pass from a value in memory to a transaction, and thence to another service. The modest compass of the first example must not deceive us as to the reach of the last.

This companion preserves the sequence and technical examples of the contemporary edition. Its historical manner is an experiment in exposition. Where a current library or database is concerned, consult the documentation cited for the version in use. The reading pages and the assessment records remain independently accessible, so that a reader may return to an earlier attempt while studying a later chapter.

## Authorities and related examples

- [Herlihy and Wing's work on linearizability](https://www.cs.columbia.edu/~wing/publications/CMU-CS-90-151.pdf)
- [Rust's async/await RFC](https://rust-lang.github.io/rfcs/2394-async_await.html)
- [Rust 1.39 release discussion](https://blog.rust-lang.org/2019/11/07/Async-await-stable)
- [Hoare's 1978 paper on communicating sequential processes](https://www.cs.cmu.edu/afs/cs/user/crary/www/819-f09/Hoare78.pdf)
- [The Rust Book on concurrency](https://doc.rust-lang.org/book/ch16-00-concurrency.html)
- [Tokio's tutorial](https://tokio.rs/tokio/tutorial)
- [PostgreSQL transaction documentation](https://www.postgresql.org/docs/current/tutorial-transactions.html)
- [Contemporary edition of this chapter](../T76-rust-backend/00-prologue.md)

---

**[← Index](README.md) · [Index](README.md) · [Next →](01-futures.md)**
