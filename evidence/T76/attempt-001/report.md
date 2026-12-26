# T76 baseline · Attempt 001

Version rust-backend-architecture-v1.0 · Form A

## Screening result

**30/40 correct · 75%**. Ten answers were incorrect, including four explicit “I don’t know” responses. All 40 items have responses. The score describes this screen only. The [grading model](../../../docs/grading-model.md) requires additional evidence for a reportable proficiency grade.

| Competency | Correct | Incorrect incl. IDK | IDK subset | Raw score | Raw band |
| --- | ---: | ---: | ---: | ---: | --- |
| Rust design and ownership | 7/8 | 1 | 1 | 87.5 | B |
| Async and concurrency | 3/8 | 5 | 1 | 37.5 | F |
| APIs and data | 7/8 | 1 | 0 | 87.5 | B |
| Reliability and performance | 7/8 | 1 | 1 | 87.5 | B |
| Delivery and evaluation | 6/8 | 2 | 1 | 75.0 | C |

Raw bands apply the catalog's numeric thresholds to screening percentages. They do not establish mastery or measure implementation fluency. Each competency has only eight questions.

## Batch results

| Batch | Correct | Incorrect incl. IDK | IDK subset |
| --- | ---: | ---: | ---: |
| 1 | 9/10 | 1 | 0 |
| 2 | 8/10 | 2 | 0 |
| 3 | 6/10 | 4 | 3 |
| 4 | 7/10 | 3 | 1 |

## Review of incorrect items

| Item | Outcome | Explanation |
| --- | --- | --- |
| T76-V1-A04 | incorrect | A mutex provides mutual exclusion while its guard is held. |
| T76-V1-A13 | incorrect | Calling an async function produces a future. It must be polled to perform its async body. |
| T76-V1-A14 | incorrect | Arc manages shared ownership without providing mutation. An atomic or mutex can synchronize updates. |
| T76-V1-A24 | unknown | Holding a lock during an await can serialize other work or cause deadlock. Shorten the critical section when invariants allow. |
| T76-V1-A26 | incorrect | The check and insert can race. A database constraint enforces uniqueness across concurrent writers. |
| T76-V1-A27 | unknown | Tail-specific traces and metrics can reveal contention, slow dependencies or queueing hidden by the median. |
| T76-V1-A30 | unknown | A missing or ignored lockfile can change dependency resolution. Verify the build inputs and enforce the locked graph. |
| T76-V1-A32 | unknown | Separating domain rules from transport reduces coupling. Validate domain invariants for all entry points. |
| T76-V1-A34 | incorrect | Per-key coordination can coalesce duplicate misses without blocking unrelated keys. Handle failed or canceled loaders carefully. |
| T76-V1-A39 | incorrect | Unique isolated resources remove the collision. Cleanup and schema setup should be reliable even after failures. |

[Detailed results](results.json) · [Reading priorities](reading-priorities.md) · [Reading unit](../../../learning/T76-rust-backend/README.md)
