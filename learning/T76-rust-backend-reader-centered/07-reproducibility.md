**[Rust backend architecture · Reader-centered edition](README.md) / 07 · Repeatable tests and technical evaluation / Entry 8 of 26**

**[← Previous](06-reliability.md) · [Index](README.md) · [Next →](08-reservation-service.md)**

---

# 07 · Repeatable tests and technical evaluation

A passing test is an observation under particular conditions. To make it useful to someone else, we'll follow the inputs, tools and environment that produced it, then see what a concurrent reservation test can actually establish.

## Test boundaries

Start with the boundary you want to examine. A unit test can inspect a rule alone, while an integration test can include the handler and PostgreSQL. An end-to-end test may include the deployed service and external dependencies. Each wider boundary covers more interactions while introducing more sources of variation.

For a reservation service, a unit test can check seat identifier validation. An integration test can start a database with the expected schema, issue concurrent reservations for the same seat and verify that only one commits. The latter checks the database constraint and the service's conflict handling together.

## Isolating state

A test that passes alone can fail beside another test using the same port or database. Give each run isolated resources and arrange cleanup on failure too. Give each test run isolated resources, allocate available ports where practical and initialize fixtures explicitly. Cleanup should run on failure as well as success.

A test can still be nondeterministic if it depends on arbitrary sleeps. Prefer a signal that indicates readiness or completion. Bound waits so a failed dependency produces a useful failure rather than hanging indefinitely.

## Reproducing a build

For an application, `Cargo.lock` records the resolved dependencies. Committing it and using `--locked` makes an unexpected resolution change visible. The `--locked` option tells Cargo to fail if it would need to change the lockfile.

```sh
cargo test --locked
```

This command checks tests using the locked dependency graph. It does not pin the compiler, operating system, database version or environment variables. Reproducible builds and tests require attention to those inputs as well. A container can capture many of them, but an unpinned base image or a dependency fetched from a changing source can still introduce variation.

A CI configuration should declare the toolchain and service versions, supply nonsecret test configuration and record enough logs to diagnose failures. Credentials belong in the CI secret mechanism where needed. They do not belong in fixtures committed to the repository.

## A reproducible test boundary

For the race test, prepare a fresh database, apply the real migrations and let two requests contend for the same seat. Inspect both responses and the committed rows. A synchronization point can help both requests reach the contested operation.

The test should verify the invariant independently of which request wins. It can expect one successful reservation and one conflict if that is the documented contract. If both requests share an idempotency key, the expected behavior changes. The test's fixtures and assertions must make that distinction explicit.

A failure should capture enough context to reproduce it without exposing secrets. Record toolchain and dependency versions, relevant configuration, the test identifier and the observed responses. Clean up isolated resources even when an assertion fails.

## Evaluating a candidate solution

Suppose a candidate implementation passes the supplied tests but duplicates a ledger entry during concurrent retries. The missing evidence concerns the invariant under that interleaving. Compare the implementation with the stated invariant. Construct a controlled test that issues concurrent requests with the same key and checks the number and contents of committed entries. A failure in the test setup must be distinguished from a failure of the implementation.

A different implementation may be correct even when it differs from a reference solution. Review observable behavior, assumptions and resource limits. Record the evidence and any untested cases. A passing test suite supports the tested claims, while code review can reveal gaps in the suite.

[Cargo's build options](https://doc.rust-lang.org/cargo/commands/cargo-build.html) describe locked builds. [The Rust Book on test organization](https://doc.rust-lang.org/book/ch11-03-test-organization.html) explains unit and integration tests.

## How the pieces fit

A useful test records the conditions under which its claim held. A concurrent database test adds evidence about a race that a domain-only test cannot exercise.

---

**[← Previous](06-reliability.md) · [Index](README.md) · [Next →](08-reservation-service.md)**
