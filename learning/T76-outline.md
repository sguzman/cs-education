# T76 · Reading plan

This outline describes the broader sequence. The [first reading unit](T76-rust-backend/README.md) develops the baseline's core topics in context. Each future lesson should be self-contained, introduce the subject and its history, explain terms in context and use worked examples. Follow the [writing guide](../docs/textbook-writing-guide.md). Do not add practice questions to the reading unless requested.

| Stage | R1 · Rust | R2 · Concurrency | R3 · APIs and data | R4 · Reliability | R5 · Delivery |
| --- | --- | --- | --- | --- | --- |
| Foundation | Ownership, types and errors | Futures and task scheduling | HTTP and relational data | Latency, errors and logs | Cargo, tests and configuration |
| Independent | Crate boundaries and error design | Bounded tasks and cancellation | Transactions and idempotency | Metrics, traces and diagnosis | Integration tests and CI |
| Advanced | Interface evolution and invariants | Shutdown, contention and overload | Isolation and safe migrations | Capacity and incident analysis | Reproducibility and solution evaluation |

Begin with the earliest gaps revealed by the baseline. The reading unit now continues with [task scheduling](T76-rust-backend/09-task-scheduling.md), [bounded concurrency](T76-rust-backend/10-bounded-concurrency.md), [cancellation and shutdown](T76-rust-backend/11-cancellation-shutdown.md), and [repeatable delivery](T76-rust-backend/12-repeatable-delivery.md). The remaining topics in the table are a coverage map, not a claim that each already has a complete lesson. Connect concepts across columns through a small service example. The sequence is adjustable and does not require completing every stage.



The [reading-unit coverage map](T76-rust-backend/README.md#coverage-and-next-work) links the expanded chapters to all five competencies and identifies remaining implementation and verification work.
