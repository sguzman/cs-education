# Rust backend architecture · Reader-centered edition

[Complete Markdown volume](COMPLETE.md)

English · Conversational explanatory register

Follow a reservation from the first request to the durable result. We'll use the same technical examples as the [contemporary edition](../T76-rust-backend/README.md), with a conversational explanation of the decisions and their consequences. The async chapters connect futures, scheduling, limits, cancellation and worker ownership to the rest of the service.

This is a provisional reading edition. Technical terms, code, qualifications and reference links retain their modern meanings. Reflections appear separately where they add something to the explanation. Reading does not establish a proficiency grade, and assessments remain separate.

## Reading order

| Entry | Subject |
| --- | --- |
| [00 · Prologue — What Rust backend architecture involves](00-prologue.md) | Chapter 00 |
| [01 · Futures, polling and tasks](01-futures.md) | Chapter 01 |
| [02 · Shared state, locks and ownership](02-shared-state.md) | Chapter 02 |
| [03 · Deadlines, cancellation and uncertain outcomes](03-cancellation.md) | Chapter 03 |
| [04 · Ownership and service boundaries](04-domain-boundaries.md) | Chapter 04 |
| [05 · Transactions and concurrent writers](05-data-correctness.md) | Chapter 05 |
| [06 · Latency, saturation and diagnosis](06-reliability.md) | Chapter 06 |
| [07 · Repeatable tests and technical evaluation](07-reproducibility.md) | Chapter 07 |
| [08 · A reservation service from request to recovery](08-reservation-service.md) | Chapter 08 |
| [09 · From futures to scheduled tasks](09-task-scheduling.md) | Chapter 09 |
| [10 · Bounded concurrency and overload](10-bounded-concurrency.md) | Chapter 10 |
| [11 · Cancellation, task ownership and shutdown](11-cancellation-shutdown.md) | Chapter 11 |
| [12 · Reproducible builds and trustworthy tests](12-repeatable-delivery.md) | Chapter 12 |
| [13 · Ownership, lifetimes and domain models](13-ownership-domain-model.md) | Chapter 13 |
| [14 · Typed errors across service boundaries](14-typed-errors.md) | Chapter 14 |
| [15 · HTTP contracts, validation and retry semantics](15-http-contracts.md) | Chapter 15 |
| [16 · Transactions, isolation and concurrent invariants](16-isolation-transactions.md) | Chapter 16 |
| [17 · Schema evolution and mixed-version deployments](17-schema-evolution.md) | Chapter 17 |
| [18 · Observability: signals, context and service objectives](18-observability.md) | Chapter 18 |
| [19 · Performance investigation and capacity decisions](19-performance-investigation.md) | Chapter 19 |
| [20 · Service identity, authorization and operational configuration](20-service-security-operations.md) | Chapter 20 |
| [21 · Durable work, outboxes and duplicate delivery](21-durable-work.md) | Chapter 21 |
| [22 · An integrated service design and review](22-integrated-architecture.md) | Chapter 22 |
| [23 · Channels, workers and ownership of shared work](23-channels-and-workers.md) | Chapter 23 |
| [24 · Query plans, indexes and data access patterns](24-queries-and-indexes.md) | Chapter 24 |
| [25 · Caches, consistency and stale observations](25-cache-consistency.md) | Chapter 25 |

## Examples and evidence

The [reservation lab](../T76-rust-backend/examples/reservation-lab/README.md), [Tokio cancellation lab](../T76-rust-backend/examples/tokio-cancellation/README.md) and [PostgreSQL transaction lab](../T76-rust-backend/examples/postgres-transactions/README.md) remain the runnable companions. The chapters identify schematic code where applicable. The [coverage review](../T76-rust-backend/coverage-review.md) and [verification notes](../T76-rust-backend/verification.md) describe the original labs and their limits.

The [track criteria](../../docs/proficiency/T76-rust-backend-architecture.md) describe the wider goals. This edition shares the original track's examples and criteria.

## Reference appendices

The volume also includes the original lab guides, coverage review and dated measurement and verification records. These records retain their original scope and evidence. Runnable source files remain in the [original track](../T76-rust-backend/README.md).

- [Tokio cancellation lab](appendices/tokio-cancellation.md)
- [Reservation lab](appendices/reservation-lab.md)
- [PostgreSQL transaction lab](appendices/postgres-transactions.md)
- [Coverage review](appendices/coverage-review.md)
- [Verification notes](appendices/verification.md)
- [In-memory measurement](appendices/reservation-measurement.md)
- [Loopback measurement](appendices/loopback-measurement.md)
