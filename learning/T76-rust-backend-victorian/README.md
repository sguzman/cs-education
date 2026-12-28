# Rust backend architecture · Victorian reading edition

[Complete Markdown volume](COMPLETE.md)

English · Nineteenth-century Victorian literary register

The reader is invited to follow the fortunes of a reservation through the offices of a modern service. What appears at the public door as a simple inquiry proves, in the keeping of the several registers, a matter of ownership, time, authority and evidence.

This companion to the [contemporary reading edition](../T76-rust-backend/README.md) covers the same 26 entries of [T76](../../docs/T76-rust-backend-architecture.md). Its prose adopts a Victorian literary manner. The technical vocabulary, code, SQL and documented limits retain their modern meanings. The imagined theatre is an illustration of present-day engineering.

Begin with the prologue for orientation, or return to a particular subject through the table. The [proficiency criteria](../../docs/proficiency/T76-rust-backend-architecture.md) and the separate assessments remain in their usual places. Reading either edition does not establish a proficiency grade. Existing assessment results and their history are unchanged.

## Order of the volume

| Victorian chapter | Contemporary subject |
| --- | --- |
| [00 · Prologue — The offices of a Rust backend](00-prologue.md) | Prologue — What Rust backend architecture involves |
| [01 · Of futures, polling and tasks](01-futures.md) | Futures, polling and tasks |
| [02 · Of the common register and its locks](02-shared-state.md) | Shared state, locks and ownership |
| [03 · Of deadlines, cancellation and the unanswered letter](03-cancellation.md) | Deadlines, cancellation and uncertain outcomes |
| [04 · Of ownership and the bounds of the domain](04-domain-boundaries.md) | Ownership and service boundaries |
| [05 · Of transactions and the contention of writers](05-data-correctness.md) | Transactions and concurrent writers |
| [06 · Of delay, saturation and the evidence of measures](06-reliability.md) | Latency, saturation and diagnosis |
| [07 · Of repeatable trials and the judgment of evidence](07-reproducibility.md) | Repeatable tests and technical evaluation |
| [08 · The reservation service from reception to recovery](08-reservation-service.md) | A reservation service from request to recovery |
| [09 · From futures to the scheduling of tasks](09-task-scheduling.md) | From futures to scheduled tasks |
| [10 · Of bounded concurrency and the press of work](10-bounded-concurrency.md) | Bounded concurrency and overload |
| [11 · Of cancellation, the ownership of tasks and shutdown](11-cancellation-shutdown.md) | Cancellation, task ownership and shutdown |
| [12 · Of reproducible builds and trustworthy trials](12-repeatable-delivery.md) | Reproducible builds and trustworthy tests |
| [13 · Of ownership, lifetimes and the modelling of the domain](13-ownership-domain-model.md) | Ownership, lifetimes and domain models |
| [14 · Of the several kinds of error at a service boundary](14-typed-errors.md) | Typed errors across service boundaries |
| [15 · Of HTTP contracts, validation and the meaning of repetition](15-http-contracts.md) | HTTP contracts, validation and retry semantics |
| [16 · Of transactions, isolation and the preservation of a rule](16-isolation-transactions.md) | Transactions, isolation and concurrent invariants |
| [17 · Of changing schemas and the coexistence of versions](17-schema-evolution.md) | Schema evolution and mixed-version deployments |
| [18 · Of observability and the measures of service](18-observability.md) | Observability: signals, context and service objectives |
| [19 · Of the investigation of performance](19-performance-investigation.md) | Performance investigation and capacity decisions |
| [20 · Of identity, authority and the ordering of operations](20-service-security-operations.md) | Service identity, authorization and operational configuration |
| [21 · Of durable work and the repetition of delivery](21-durable-work.md) | Durable work, outboxes and duplicate delivery |
| [22 · An account of the service as a whole](22-integrated-architecture.md) | An integrated service design and review |
| [23 · Of channels, workers and the ownership of work](23-channels-and-workers.md) | Channels, workers and ownership of shared work |
| [24 · Of query plans, indexes and the order of pages](24-queries-and-indexes.md) | Query plans, indexes and data access patterns |
| [25 · Of caches and the uncertainty of a copied observation](25-cache-consistency.md) | Caches, consistency and stale observations |

## Working examples and verification

The [reservation lab](../T76-rust-backend/examples/reservation-lab/README.md), [Tokio cancellation lab](../T76-rust-backend/examples/tokio-cancellation/README.md) and [PostgreSQL transaction lab](../T76-rust-backend/examples/postgres-transactions/README.md) remain the runnable companions. Schematic passages are marked in their code fences. The [coverage review](../T76-rust-backend/coverage-review.md) and [verification notes](../T76-rust-backend/verification.md) describe the original labs and their limits.

The [contemporary index](../T76-rust-backend/README.md) maps the chapters to the track competencies. The two editions share examples and references, and each may be read in its own order.
