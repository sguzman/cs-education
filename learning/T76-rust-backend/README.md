# Rust backend architecture · Reading unit

[Complete Markdown volume](COMPLETE.md)

English · 2020s general academic register

For the [formal academic edition](../T76-rust-backend-formal-academic/README.md), follow the same track in a turn-of-the-century scholarly register. For the [reader-centered edition](../T76-rust-backend-reader-centered/README.md), follow the same track in a conversational explanatory register. For the parallel literary edition, see the [Victorian reading edition](../T76-rust-backend-victorian/README.md).

This first reading unit develops working knowledge for [T76](../../docs/T76-rust-backend-architecture.md). It begins with the concurrency concepts that support the rest of the service. The reservation example connects the topics. Read the prologue for context and follow the sequence, or use the table to revisit a specific subject.

The unit develops foundations through selected advanced service design and review. Reading it does not establish a proficiency grade. The later chapters deepen concurrency, ownership, APIs, data, operations, reliability and delivery through a shared reservation service.

| Entry | Focus | Stage |
| --- | --- | --- |
| [00 · Prologue — What Rust backend architecture involves](00-prologue.md) | Scope and history | Context |
| [01 · Futures, polling and tasks](01-futures.md) | Polling and scheduling | Foundation |
| [02 · Shared state, locks and ownership](02-shared-state.md) | Shared state and lock scope | Foundation to application |
| [03 · Deadlines, cancellation and uncertain outcomes](03-cancellation.md) | Deadlines and retries | Application |
| [04 · Ownership and service boundaries](04-domain-boundaries.md) | Rust ownership and interfaces | Foundation to application |
| [05 · Transactions and concurrent writers](05-data-correctness.md) | Constraints and transactions | Application |
| [06 · Latency, saturation and diagnosis](06-reliability.md) | Signals and saturation | Application |
| [07 · Repeatable tests and technical evaluation](07-reproducibility.md) | Reproducible evaluation | Application |
| [08 · A reservation service from request to recovery](08-reservation-service.md) | End-to-end service reasoning | Integration |
| [09 · From futures to scheduled tasks](09-task-scheduling.md) | Polling, task lifetimes and executor starvation | Foundation to advanced |
| [10 · Bounded concurrency and overload](10-bounded-concurrency.md) | Queues, admission, resource budgets and load | Independent to advanced |
| [11 · Cancellation, task ownership and shutdown](11-cancellation-shutdown.md) | Task lifecycle, remote effects and graceful shutdown | Independent to advanced |
| [12 · Reproducible builds and trustworthy tests](12-repeatable-delivery.md) | Cargo inputs, isolated tests and CI evidence | Foundation to advanced |
| [13 · Ownership, lifetimes and domain models](13-ownership-domain-model.md) | Borrowing, invariants and allocation choices | Foundation to advanced |
| [14 · Typed errors across service boundaries](14-typed-errors.md) | Error categories, propagation and retry decisions | Foundation to advanced |
| [15 · HTTP contracts, validation and retry semantics](15-http-contracts.md) | Request semantics, keys, preconditions and compatibility | Foundation to advanced |
| [16 · Transactions, isolation and concurrent invariants](16-isolation-transactions.md) | Constraints, snapshots, write skew and retries | Foundation to advanced |
| [17 · Schema evolution and mixed-version deployments](17-schema-evolution.md) | Backfills, compatibility and rollback | Independent to advanced |
| [18 · Observability: signals, context and service objectives](18-observability.md) | SLIs, telemetry and incident hypotheses | Foundation to advanced |
| [19 · Performance investigation and capacity decisions](19-performance-investigation.md) | Baselines, bottlenecks and rollout evaluation | Independent to advanced |
| [20 · Service identity, authorization and operational configuration](20-service-security-operations.md) | Trust boundaries, configuration and deployment | Foundation to advanced |
| [21 · Durable work, outboxes and duplicate delivery](21-durable-work.md) | Local atomicity, delivery, deduplication and recovery | Independent to advanced |
| [22 · An integrated service design and review](22-integrated-architecture.md) | End-to-end requirements, failures and evidence | Integration |
| [23 · Channels, workers and ownership of shared work](23-channels-and-workers.md) | Queues, worker lifecycle and response ownership | Independent to advanced |
| [24 · Query plans, indexes and data access patterns](24-queries-and-indexes.md) | Query plans, indexes and pagination | Independent to advanced |
| [25 · Caches, consistency and stale observations](25-cache-consistency.md) | Freshness, invalidation and cache failures | Independent to advanced |

## Coverage and next work

The reading now addresses all five track competencies. The table is a map of where explanations begin, not a claim that every advanced case has been exhausted or that the learner has demonstrated proficiency.

| Competency | Main entries | Further work to deepen or verify |
| --- | --- | --- |
| R1 · Rust design and ownership | 04, 13–14 | Extend the CI-checked reservation lab into multi-module examples; review API and allocation tradeoffs in a concrete implementation. |
| R2 · Async and concurrency | 01–03, 09–11, 23 | Extend the checked loopback TCP drain case to realistic service dependencies and further contention and cancellation cases. |
| R3 · APIs and data | 05, 15–17, 21, 24–25 | Extend the checked local idempotency operation with authentication, canonicalization, retention and cross-service recovery. |
| R4 · Reliability and performance | 06, 18–19, 24–25 | Compare the measured in-memory and loopback boundaries with a representative service investigation; distinguish hypothetical examples from measurements. |
| R5 · Delivery and evaluation | 07, 12, 17, 20, 22 | Extend the reproducible labs with mixed-version migrations and failure injection where deployment-specific guarantees matter. |

The [reservation lab](examples/reservation-lab/README.md) provides a small dependency-free Rust example for ownership and process-local concurrency. The [PostgreSQL transaction lab](examples/postgres-transactions/README.md) gives a database counterpart. The [Tokio cancellation lab](examples/tokio-cancellation/README.md) demonstrates task ownership and cooperative shutdown. The chapters supply teaching and worked reasoning. Code labeled schematic is not an executable implementation, and reading alone is not assessment evidence. The [coverage review](coverage-review.md) maps remaining work to the track criteria, and [verification notes](verification.md) record checks and limitations.

The [proficiency criteria](../../docs/proficiency/T76-rust-backend-architecture.md) describe the broader targets. This unit contains explanations and worked examples. Assessment remains separate.

**[← Track outline](../T76-outline.md) · [Begin →](00-prologue.md)**

