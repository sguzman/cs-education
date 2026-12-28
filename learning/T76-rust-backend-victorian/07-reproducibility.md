**[Victorian reading edition](README.md) / 07 · Entry 8 of 26**

**[← Previous](06-reliability.md) · [Index](README.md) · [Next →](08-reservation-service.md)**

# 07 · Of repeatable trials and the judgment of evidence

An experiment has been well reported when a second investigator can distinguish what was observed from the circumstances in which the observation was made. A green mark beside a test is a welcome sight, and its value depends upon our knowledge of the ground which the test has traversed.

## The reach of a test

A unit test can establish that a particular validation function rejects an empty label. An integration test can bring the handler and database together. A wider test may include a deployed service and its dependencies. Each additional boundary exercises more of the system and introduces more possible sources of variation.

For two callers contesting one seat, initialize an isolated database with a known event. Start both operations with distinct request keys, align them near the contested step, and wait with a deadline. Inspect the two responses and the committed rows. One success and one documented conflict may be expected, regardless of which caller wins. A timeout must be reported as such, not silently counted as the expected conflict.

A separate case repeats the same key and input. It should recover the stored result with only one durable effect. Reusing that key with different input should be rejected. To test a lost response, establish that the first operation committed before withholding the response. Merely calling the operation twice cannot establish that boundary.

## Keeping the experiment independent

Fixed ports, shared schemas and mutable globals can cause otherwise sound tests to interfere. Allocate an available port, isolate database state and arrange cleanup even when an assertion fails. Prefer a readiness signal to a sleep of guessed duration. A bounded wait makes a broken setup fail with a useful explanation.

## The inputs to the build

Cargo.lock records the selected package resolution. The command below asks Cargo to fail if that resolution would need to change. It does not pin the compiler, operating system, native libraries or environment. A container with a changing base image may still produce different results.

A reproducible report records the source revision, toolchain, dependency and database versions, relevant configuration, test command and observed outcome. Secrets belong in the CI secret mechanism, never in the report. A failed container startup means the database test may not have run at all.

## Evaluating another implementation

Suppose a candidate passes the supplied tests but may duplicate ledger entries during concurrent retries. Compare it with the stated invariant and issue two requests with the same key against isolated storage. Inspect the number and contents of committed entries. Review the test's own assumptions before attributing a failure to the implementation. An alternative design can be correct even when its internal structure differs from the reference.

## A report that another reader can repeat

Record the exact source revision, compiler and target, dependency lockfile, database version and configuration, and the command used. State the operating environment and any relevant resource limits. Distinguish a test which passed from one which was skipped because its database was unavailable. A report of an infrastructure failure is useful evidence, though it cannot establish the behavior of the application behind that infrastructure.

Where a test needs a database, create an isolated namespace or database and clean it up even on failure. Allocate ports without assuming a fixed one is free. Wait for a real readiness condition with a deadline. A delay sufficient for yesterday’s machine affords no assurance that today’s preparation is complete.

## The contested execution

A barrier can bring two operations close to a critical point. It cannot by itself prove that a particular interleaving occurred. Instrument the boundary where necessary, and inspect committed rows after both operations have finished. Repeat the experiment under controlled variations. A single passing run is evidence of one observed execution, not an exhaustive proof of all schedules.

A model or a proof can cover histories that a test may miss, provided its assumptions correspond to the implementation. Keep those assumptions beside the test and report when a library, isolation level or deployment change calls them into question.

## Working papers

The locked build command below constrains dependency resolution. The other build inputs remain part of the report.

```sh
cargo test --locked
```

## Authorities and related examples

- [Cargo's build options](https://doc.rust-lang.org/cargo/commands/cargo-build.html)
- [The Rust Book on test organization](https://doc.rust-lang.org/book/ch11-03-test-organization.html)
- [Contemporary edition of this chapter](../T76-rust-backend/07-reproducibility.md)

---

**[← Previous](06-reliability.md) · [Index](README.md) · [Next →](08-reservation-service.md)**
