# Rust backend architecture · Formal academic edition

[Complete Markdown volume](COMPLETE.md)

English · Turn-of-the-century formal academic register

This edition develops the Rust backend architecture track through the relations among computation, ownership, persistence and service guarantees. The reservation service supplies a continuous example. The treatment employs the measured syntax and explicit distinctions associated with scholarly English around 1900, while retaining the terminology and semantics of contemporary Rust and networked systems.

The twenty-six chapters preserve the technical examples, qualifications and references of the [contemporary edition](../T76-rust-backend/README.md). The [reader-centered edition](../T76-rust-backend-reader-centered/README.md) and [Victorian edition](../T76-rust-backend-victorian/README.md) remain available. The register is a modern approximation, with no passages presented as historical quotations.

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

## Reference appendices

The complete volume includes the original lab guides, coverage review, and dated measurement and verification records. Their claims retain the scope of the original evidence. Runnable source remains in the [original track](../T76-rust-backend/README.md).

- [Tokio cancellation lab](appendices/tokio-cancellation.md)
- [Reservation lab](appendices/reservation-lab.md)
- [PostgreSQL transaction lab](appendices/postgres-transactions.md)
- [Coverage review](appendices/coverage-review.md)
- [Verification notes](appendices/verification.md)
- [In-memory measurement](appendices/reservation-measurement.md)
- [Loopback measurement](appendices/loopback-measurement.md)

The [track criteria](../../docs/proficiency/T76-rust-backend-architecture.md) describe the broader goals. Reading does not establish a proficiency grade. Assessments remain separate.
