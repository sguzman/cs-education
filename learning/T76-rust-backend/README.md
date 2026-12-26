# Rust backend architecture · Reading unit

English · 2020s general academic register

This first reading unit develops working knowledge for [T76](../../docs/T76-rust-backend-architecture.md). It begins with the concurrency concepts that support the rest of the service. The reservation example connects the topics. Read the prologue for context and follow the sequence, or use the table to revisit a specific subject.

The unit covers foundations and selected independent and advanced decisions. Reading it does not establish a proficiency grade. The later chapters deepen async scheduling, admission control and cancellation. Further coverage of authentication, deployment, schema evolution and performance engineering remains planned.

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

## Coverage and next work

These entries emphasize async and concurrency because it was the largest gap in the initial screen. They also connect to the other four competencies through the reservation service. The next literature work is to deepen ownership and typed errors; HTTP and data contracts, transaction isolation and schema evolution; observability and performance investigations; and reproducible delivery, test isolation and evaluation. Each area still needs sustained treatment against its [proficiency criteria](../../docs/proficiency/T76-rust-backend-architecture.md); this index does not claim that the existing reading unit covers the entire track.

The [proficiency criteria](../../docs/proficiency/T76-rust-backend-architecture.md) describe the broader targets. This unit contains explanations and worked examples. Assessment remains separate.

**[← Track outline](../T76-outline.md) · [Begin →](00-prologue.md)**

