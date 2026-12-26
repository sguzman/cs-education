# T76 · Coverage and verification review

This is an editorial and verification map for the Rust backend architecture reading unit, not a grade for the learner. It compares the current material with the [five competency criteria](../../docs/proficiency/T76-rust-backend-architecture.md). A chapter's presence means the topic is addressed; it does not establish completeness or evidence of the learner's performance.

| Competency | Reading and worked evidence | Gaps for a deeper treatment |
| --- | --- | --- |
| R1 · Rust design and ownership | Chapters 04, 13 and 14 explain ownership boundaries, validated types and errors. The reservation lab tests owned values and process-local shared state. | Independently compile complete chapter snippets; explain multi-module public API design and allocation/lifetime tradeoffs through a tested implementation. |
| R2 · Async and concurrency | Chapters 01–03, 09–11 and 23 cover polling, locks, limits, task lifecycle and workers. Tokio tests illustrate drop, detach, abort and draining controlled in-flight and queued work. | Extend the loopback TCP and timeout example to representative service dependencies, worker failure and remote side-effect boundaries. Do not generalize controlled in-memory signals to remote cancellation. |
| R3 · APIs and data | Chapters 05, 15–17, 21, 24 and 25 discuss HTTP contracts, isolation, schema evolution, outboxes, query access and cache consistency. PostgreSQL tests exercise a scoped local idempotency function and observed races. | Extend beyond the local function to authentication, canonicalization and expiration in an actual application boundary; demonstrate retry behavior under serialization failures and external side effects without claiming exactly-once delivery. |
| R4 · Reliability and performance | Chapters 06, 18 and 19 explain telemetry, latency distributions, capacity and an investigation; chapters 24–25 cover queries and caches. | Extend the recorded in-memory measurement into an end-to-end case comparing baseline and candidate. The CI data are observed; the chapter's other numeric scenarios remain illustrative. |
| R5 · Delivery and evaluation | Chapters 07, 12, 17, 20 and 22 describe isolated tests, CI, rollout, configuration and evidence. Separate workflows run the Rust, Tokio and PostgreSQL labs. | Tie the examples into a documented reproducible build and integration environment; evaluate migration and failure-injection limits without treating a green build as production validation. |

## Acceptance for this literature work

The unit should teach all five competencies from prerequisites through the track's independent and advanced decision criteria, with self-contained explanations and representative worked cases. Claims of observed behavior need named environments and reproducible checks. Examples must say what they omit; links, chapter counts and tests alone do not establish a complete treatment. Assessments remain separate.

A remaining review should read the entire sequence for factual accuracy, duplicated or missing explanations, broken transitions, code examples and visual accessibility. It should resolve material gaps against the criteria and record any checks that cannot be performed. This is a finite review of the existing track, not a request to add unrelated campaigns or a claim that reading establishes a proficiency grade.
