# T76 reading-unit verification

This record describes the scope of the checks on the expanded Rust backend architecture unit. The unit is instructional material, not an implementation of a running reservation service. The [index](README.md) maps the chapters to the track competencies and identifies further work.

## Checks performed

- The source Markdown was checked for repository-local links and the site generator built the reading pages; the generated site's local links were checked.
- Entry positions and previous/index/next navigation were checked across the 26 numbered entries. The transaction-race diagram is repository-local SVG with a title, description and Markdown alternative text; its published chapter and rendered diagram were inspected in a browser.
- Claims about Rust ownership and futures, Cargo, Tokio scheduling, PostgreSQL constraints and isolation, HTTP semantics and OpenTelemetry were compared with the primary references linked in the relevant chapters. The examples state when they are hypothetical or specific to a particular database.
- The site's existing scoring tests were run to check that this content update did not disturb assessment scoring.

- On 2026-12-26, the dependency-free [reservation lab](examples/reservation-lab/README.md) was built and run in [GitHub Actions](https://github.com/sguzman/cs-education/actions/runs/52019895879) at commit `5c2b891f434c3ff12030fc5286a30731535ace31` using Rust 1.100.1. All three unit tests passed, including the two-thread conflict test, and the executable produced one success followed by a seat conflict. This checks the example in one environment and does not prove all thread schedules.

- On 2026-12-26, the [PostgreSQL transaction lab](examples/postgres-transactions/README.md) passed both tests on PostgreSQL 16.16 in [GitHub Actions](https://github.com/sguzman/cs-education/actions/runs/52023177475) at commit `ee5b9ccd95154756f456ebbcba0c62f9b1e9abfe`. It verified a rollback and commit across three related rows and an observed concurrent unique-conflict ordering. This is one isolated database and controlled schedule, not verification of complete idempotency, distributed delivery or every interleaving.

- On 2026-12-26, the [Tokio cancellation lab](examples/tokio-cancellation/README.md) passed four tests with its committed dependency lockfile in [GitHub Actions](https://github.com/sguzman/cs-education/actions/runs/52023790857) at commit `9b65483b17f1de8d0024cc72b2c474df03789ed0`. The tests cover drop, detached tasks, observed abort and an idle cooperative worker on Tokio 1.48.0 with Rust 1.100.1. They do not test remote cancellation, blocking tasks, in-flight drain or all schedules.

- On 2026-12-26, the expanded PostgreSQL lab passed six tests on PostgreSQL 16.16 in [GitHub Actions](https://github.com/sguzman/cs-education/actions/runs/52024619718), including concurrent same-key commit and rollback, changed-input rejection and account scoping. The expanded Tokio lab passed six tests in [GitHub Actions](https://github.com/sguzman/cs-education/actions/runs/52024619699), including draining a controlled in-flight job and two buffered jobs. Both runs tested commit `250c3fd274107936fa4b81ad04e1516f55264d71`. The database function is a local teaching implementation; authorization, canonicalization, retention and external delivery are not covered. The Tokio tests do not cover real I/O, drain timeouts or blocking tasks.

- On 2026-12-26, the locked Tokio TCP example passed eight tests in [GitHub Actions](https://github.com/sguzman/cs-education/actions/runs/52026336008) at commit `9345626da1adae14005534299ce6b7df0924c02a`, including finishing an accepted loopback connection during drain and aborting after a deadline. It does not establish remote database cancellation or production shutdown behavior.
- The reservation lab [recorded a measured in-memory workload](examples/reservation-lab/measurement-2026-12-26.md) from [GitHub Actions run 52026134292](https://github.com/sguzman/cs-education/actions/runs/52026134292). The report states the workload, environment and limitations; it is not a network-service benchmark or a comparison of two implementations.

## Limitations and next checks

- This workspace had no `rustc`; the reservation lab was verified in GitHub Actions as described above. Other chapter snippets have not been independently compiled. Examples marked schematic intentionally omit surrounding application definitions. Compile and run the other complete examples, and verify the rest against a chosen toolchain, before presenting them as implementation evidence.
- The bounded-worker extension was compiled and run at commit `3ff10464441390cc3e82ce45a5d32b63c9ea4ad6` in [GitHub Actions](https://github.com/sguzman/cs-education/actions/runs/52020372529) with Rust 1.100.1: five tests passed, including the two worker tests. This single-process synchronous example does not test deadlines, durability, external services or all possible schedules; the separate Tokio lab covers selected async behavior.
- No broker, real service, external provider, production deployment fixture, database failover or load test was exercised. Apart from the specified PostgreSQL lab, transaction and recovery scenarios are explanatory rather than measured results.
- Review and deepen the competency areas listed in the index with runnable examples and evidence. Review the remaining new pages and mobile presentation in a browser. A successful build and navigation check do not by themselves establish technical completeness or teaching quality.
