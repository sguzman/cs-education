**[Rust backend architecture · Formal academic edition](README.md) / 07 · Repeatable tests and technical evaluation / Entry 8 of 26**

**[← Previous](06-reliability.md) · [Index](README.md) · [Next →](08-reservation-service.md)**

---

# 07 · Repeatable tests and technical evaluation

The evidential value of a test depends upon the reproducibility of its result and the intelligibility of its scope. A passing test establishes behavior for the inputs and conditions it exercised. It does not establish every property of a service.

## Test boundaries

A unit test may examine a domain rule without the intervention of an HTTP server or database. An integration test checks interactions across boundaries, such as a handler writing to PostgreSQL. An end-to-end test may include the deployed service and external dependencies. Each wider boundary covers more interactions while introducing more sources of variation.

For a reservation service, a unit test can check seat identifier validation. An integration test can start a database with the expected schema, issue concurrent reservations for the same seat and verify that only one commits. The latter checks the database constraint and the service's conflict handling together.

## Isolating state

A test that succeeds in isolation may fail within a suite when tests share a fixed port, database, file or mutable global state. Parallel execution exposes collisions. Give each test run isolated resources, allocate available ports where practical and initialize fixtures explicitly. Cleanup should run on failure as well as success.

A test can still be nondeterministic if it depends on arbitrary sleeps. Prefer a signal that indicates readiness or completion. Bound waits so a failed dependency produces a useful failure rather than hanging indefinitely.

## Reproducing a build

The file `Cargo.lock` records the resolved versions and sources of packages. For an application, committing the lockfile helps repeat dependency resolution. The `--locked` option tells Cargo to fail if it would need to change the lockfile.

```sh
cargo test --locked
```

This command checks tests using the locked dependency graph. It does not pin the compiler, operating system, database version or environment variables. Reproducible builds and tests require attention to those inputs as well. A container can capture many of them, but an unpinned base image or a dependency fetched from a changing source can still introduce variation.

A CI configuration should declare the toolchain and service versions, supply nonsecret test configuration and record enough logs to diagnose failures. Credentials belong in the CI secret mechanism where needed. They do not belong in fixtures committed to the repository.

## A reproducible test boundary

A reproducible test of concurrent reservations requires an isolated database or schema, the service migrations and a known event. Start two requests with the same event and seat. A synchronization point can help both requests reach the contested operation. Wait for both with a deadline, then inspect responses and committed rows.

The test should verify the invariant independently of which request wins. It can expect one successful reservation and one conflict if that is the documented contract. If both requests share an idempotency key, the expected behavior changes. The test's fixtures and assertions must make that distinction explicit.

A failure should capture enough context to reproduce it without exposing secrets. Record toolchain and dependency versions, relevant configuration, the test identifier and the observed responses. Clean up isolated resources even when an assertion fails.

## Evaluating a candidate solution

Suppose that a candidate implementation passes the supplied tests but duplicates ledger entries during concurrent retries. Compare the implementation with the stated invariant. Construct a controlled test that issues concurrent requests with the same key and checks the number and contents of committed entries. A failure in the test setup must be distinguished from a failure of the implementation.

A different implementation may be correct even when it differs from a reference solution. Review observable behavior, assumptions and resource limits. Record the evidence and any untested cases. A passing test suite supports the tested claims, while code review can reveal gaps in the suite.

[Cargo's build options](https://doc.rust-lang.org/cargo/commands/cargo-build.html) describe locked builds. [The Rust Book on test organization](https://doc.rust-lang.org/book/ch11-03-test-organization.html) explains unit and integration tests.

## Analytical synthesis

A reproducible result is a claim about a specified configuration and a defined observation. A test of a domain function and a test of a database race may both be correct while establishing different propositions. The handoff should preserve that distinction together with the inputs required to repeat the observation.

---

**[← Previous](06-reliability.md) · [Index](README.md) · [Next →](08-reservation-service.md)**
