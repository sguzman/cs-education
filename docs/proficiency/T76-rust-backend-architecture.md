# T76 · Rust backend architecture proficiency

Use the [grading model](../grading-model.md) with evidence from the [track](../T76-rust-backend-architecture.md). Each competency has its own grade. The criteria describe targets for working knowledge, including evidence beyond the multiple-choice baseline. Missing evidence remains unassessed.

## R1 · Rust design and ownership

| Grade | Working-knowledge criterion |
| --- | --- |
| A · 90–100 | Designs and reviews ownership and error boundaries across crates, explains lifetime and allocation tradeoffs, and identifies unsound assumptions in unfamiliar code. |
| B · 80–89 | Independently models service types, chooses borrowing or ownership, and propagates typed errors through a multi-module application. |
| C · 70–79 | Explains moves and borrows, uses enums and Result for routine service operations, and follows a crate's module boundaries. |
| D · 60–69 | Recognizes common ownership errors and can repair a simple borrow with guidance, but struggles to design ownership independently. |
| F · 0–59 | Attempted work shows difficulty tracing moves, borrows or error values even in a small guided example. |

## R2 · Async and concurrency

| Grade | Working-knowledge criterion |
| --- | --- |
| A · 90–100 | Designs bounded concurrent services and reasons about cancellation, shutdown, contention and overload under unfamiliar workloads. |
| B · 80–89 | Independently coordinates tasks, chooses suitable synchronization and timeouts, and identifies blocking or unbounded queues. |
| C · 70–79 | Explains futures, tasks and shared state, and follows routine async request handling with basic timeouts. |
| D · 60–69 | With guidance traces a task and a shared value, but misses common blocking or cancellation hazards. |
| F · 0–59 | Attempted work shows difficulty distinguishing sequential execution, concurrent tasks and shared mutable state. |

## R3 · APIs and data

| Grade | Working-knowledge criterion |
| --- | --- |
| A · 90–100 | Designs and critiques API and data contracts under concurrent failures, with justified consistency, isolation and migration choices. |
| B · 80–89 | Independently designs endpoints, transactions and retry-safe operations, identifying relevant constraints and failure modes. |
| C · 70–79 | Explains common HTTP responses, relational constraints and transaction atomicity, and traces routine request-to-database flows. |
| D · 60–69 | With guidance maps a request to a query and recognizes basic constraints, but handles retries or partial failures inconsistently. |
| F · 0–59 | Attempted work shows difficulty tracing a request or explaining what a transaction protects. |

## R4 · Reliability and performance

| Grade | Working-knowledge criterion |
| --- | --- |
| A · 90–100 | Diagnoses ambiguous incidents using metrics, traces and profiles, and evaluates mitigations against service objectives and resource budgets. |
| B · 80–89 | Independently investigates latency or error regressions, designs useful instrumentation and checks the effects of a mitigation. |
| C · 70–79 | Distinguishes latency, throughput and error rate, interprets simple telemetry, and explains timeouts and bounded resources. |
| D · 60–69 | With guidance reads a simple metric or log, but often confuses symptoms with causes or overlooks measurement limits. |
| F · 0–59 | Attempted work shows difficulty interpreting basic service measurements or identifying a failure signal. |

## R5 · Delivery and evaluation

| Grade | Working-knowledge criterion |
| --- | --- |
| A · 90–100 | Designs reproducible evaluation procedures, distinguishes incorrect solutions from flawed tests, and explains evidence and limitations. |
| B · 80–89 | Independently builds repeatable integration tests with isolated dependencies, checks configuration and evaluates candidate changes against requirements. |
| C · 70–79 | Explains unit versus integration tests, uses a lockfile and basic CI checks, and identifies external dependencies in a test. |
| D · 60–69 | With guidance runs a test and reads a build result, but cannot consistently isolate state or reproduce failures. |
| F · 0–59 | Attempted work shows difficulty identifying test inputs, expected results or the steps needed to reproduce a build. |
