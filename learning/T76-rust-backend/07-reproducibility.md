**[Rust backend architecture](README.md) / 07 · Repeatable tests and technical evaluation / Entry 8 of 13**

**[← Previous](06-reliability.md) · [Index](README.md) · [Next →](08-reservation-service.md)**

---

# 07 · Repeatable tests and technical evaluation

A test is most useful when its result can be reproduced and its scope is understood. A passing test establishes behavior for the inputs and conditions it exercised. It does not establish every property of a service.

## Test boundaries

A unit test can check a domain rule without starting an HTTP server or database. An integration test checks interactions across boundaries, such as a handler writing to PostgreSQL. An end-to-end test may include the deployed service and external dependencies. Each wider boundary covers more interactions while introducing more sources of variation.

For a reservation service, a unit test can check seat identifier validation. An integration test can start a database with the expected schema, issue concurrent reservations for the same seat and verify that only one commits. The latter checks the database constraint and the service's conflict handling together.

## Isolating state

A test that passes alone can fail in a suite when tests share a fixed port, database name, file or mutable global. Parallel execution exposes collisions. Give each test run isolated resources, allocate available ports where practical and initialize fixtures explicitly. Cleanup should run on failure as well as success.

A test can still be nondeterministic if it depends on arbitrary sleeps. Prefer a signal that indicates readiness or completion. Bound waits so a failed dependency produces a useful failure rather than hanging indefinitely.

## Reproducing a build

Cargo.lock records the resolved package versions and sources. For an application, committing the lockfile helps repeat dependency resolution. The `--locked` option tells Cargo to fail if it would need to change the lockfile.

```sh
cargo test --locked
```

This command checks tests using the locked dependency graph. It does not pin the compiler, operating system, database version or environment variables. Reproducible builds and tests require attention to those inputs as well. A container can capture many of them, but an unpinned base image or a dependency fetched from a changing source can still introduce variation.

A CI configuration should declare the toolchain and service versions, supply nonsecret test configuration and record enough logs to diagnose failures. Credentials belong in the CI secret mechanism where needed. They do not belong in fixtures committed to the repository.

## A reproducible test boundary

For a concurrent reservation test, create a fresh database or schema, apply the same migrations as the service and insert a known event. Start two requests with the same event and seat. A synchronization point can help both requests reach the contested operation. Wait for both with a deadline, then inspect responses and committed rows.

The test should verify the invariant independently of which request wins. It can expect one successful reservation and one conflict if that is the documented contract. If both requests share an idempotency key, the expected behavior changes. The test's fixtures and assertions must make that distinction explicit.

A failure should capture enough context to reproduce it without exposing secrets. Record toolchain and dependency versions, relevant configuration, the test identifier and the observed responses. Clean up isolated resources even when an assertion fails.

## Evaluating a candidate solution

Suppose a candidate implementation passes the supplied tests but may create duplicate ledger entries during concurrent retries. Compare the implementation with the stated invariant. Construct a controlled test that issues concurrent requests with the same key and checks the number and contents of committed entries. A failure in the test setup must be distinguished from a failure of the implementation.

A different implementation may be correct even when it differs from a reference solution. Review observable behavior, assumptions and resource limits. Record the evidence and any untested cases. A passing test suite supports the tested claims, while code review can reveal gaps in the suite.

[Cargo's build options](https://doc.rust-lang.org/cargo/commands/cargo-build.html) describe locked builds. [The Rust Book on test organization](https://doc.rust-lang.org/book/ch11-03-test-organization.html) explains unit and integration tests.

---

**[← Previous](06-reliability.md) · [Index](README.md) · [Next →](08-reservation-service.md)**

