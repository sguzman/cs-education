# T76 · Coverage and verification review

> Reference record from the original track. Dates, measurements and verification claims below refer to that record.

This is an editorial and verification map for the Rust backend architecture reading unit, not a grade for the learner. It compares the current material with the [five competency criteria](../../../docs/proficiency/T76-rust-backend-architecture.md). A chapter's presence means the topic is addressed; it does not establish completeness or evidence of the learner's performance.

| Competency | Reading and worked evidence | Gaps for a deeper treatment |
| --- | --- | --- |
| R1 · Rust design and ownership | Chapters 04, 13 and 14 explain ownership boundaries, validated types and errors. The reservation lab tests owned values and process-local shared state. | Eight self-contained snippets compile in CI. The lab and chapter explain module APIs and ownership tradeoffs. A multi-crate deployment may require additional interface and allocation checks. |
| R2 · Async and concurrency | Chapters 01–03, 09–11 and 23 cover polling, locks, limits, task lifecycle and workers. Tokio tests illustrate drop, detach, abort and draining controlled in-flight and queued work. | Extend the loopback TCP and timeout example to representative service dependencies, worker failure and remote side-effect boundaries. Do not generalize controlled in-memory signals to remote cancellation. |
| R3 · APIs and data | Chapters 05, 15–17, 21, 24 and 25 discuss HTTP contracts, isolation, schema evolution, outboxes, query access and cache consistency. PostgreSQL tests exercise a scoped local idempotency function and observed races. | Extend beyond the local function to authentication, canonicalization and expiration in an actual application boundary; demonstrate retry behavior under serialization failures and external side effects without claiming exactly-once delivery. |
| R4 · Reliability and performance | Chapters 06, 18 and 19 explain telemetry, latency distributions, capacity and an investigation; chapters 24–25 cover queries and caches. | Extend the recorded in-memory measurement into an end-to-end case comparing baseline and candidate. The CI data are observed; the chapter's other numeric scenarios remain illustrative. |
| R5 · Delivery and evaluation | Chapters 07, 12, 17, 20 and 22 describe isolated tests, CI, rollout, configuration and evidence. Separate workflows run the Rust, Tokio and PostgreSQL labs. | Tie the examples into a documented reproducible build and integration environment; evaluate migration and failure-injection limits without treating a green build as production validation. |

## Acceptance for this literature work

The unit should teach all five competencies from prerequisites through the track's independent and advanced decision criteria, with self-contained explanations and representative worked cases. Claims of observed behavior need named environments and reproducible checks. Examples must say what they omit; links, chapter counts and tests alone do not establish a complete treatment. Assessments remain separate.

The 2026-12-26 editorial review covered the sequence, with additions to the historical prologue, ownership boundaries, transactional inbox, keyset pagination and version-aware cache fills. The [verification record](verification.md) separates executed labs from schematic examples. Local link, navigation and site checks passed. The transaction diagram has alternative text. Eight self-contained Rust snippets compile in CI. Schematic examples and SQL protocols have limited verification. Browser smoke checks cover mobile navigation and result display.

The remaining items in the table describe limits of the examples and possible extensions for a particular deployment. They do not imply a learner grade or require a production system to read the unit. The unit covers the five criteria through explanations and worked reasoning, including advanced failure cases. Implementation evidence remains limited to the named labs.
