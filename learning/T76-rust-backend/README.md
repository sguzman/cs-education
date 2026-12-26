# Rust backend architecture · Reading unit

English · 2020s general academic register

This first reading unit develops working knowledge for [T76](../../docs/T76-rust-backend-architecture.md). It begins with the concurrency concepts that support the rest of the service. The reservation example connects the topics. Read the prologue for context and follow the sequence, or use the table to revisit a specific subject.

The unit covers foundations and selected independent and advanced decisions. Reading it does not establish a proficiency grade. Further breadth can include authentication, deployment, schema evolution and deeper performance engineering.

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

The [proficiency criteria](../../docs/proficiency/T76-rust-backend-architecture.md) describe the broader targets. This unit contains explanations and worked examples. Assessment remains separate.

**[← Track outline](../T76-outline.md) · [Begin →](00-prologue.md)**
