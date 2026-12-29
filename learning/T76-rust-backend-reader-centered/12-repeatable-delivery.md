**[Rust backend architecture · Reader-centered edition](README.md) / 12 · Reproducible builds and trustworthy tests / Entry 13 of 26**

**[← Previous](11-cancellation-shutdown.md) · [Index](README.md) · [Next →](13-ownership-domain-model.md)**

---

# 12 · Reproducible builds and trustworthy tests

A green test run tells you what happened with a particular set of tools, inputs and conditions. To make that evidence useful to a teammate, we'll follow the build and the test environment all the way to the observed result.

This chapter develops the delivery material introduced in [chapter 07](07-reproducibility.md). We will follow a change to the reservation service from dependency selection through a concurrent integration test and a CI report. The goal is not to prescribe a single platform. It is to expose the boundaries at which apparently identical runs can diverge.

## What a lockfile does—and does not do

Start with two Cargo files. The manifest states requirements, while the lockfile records the dependency resolution Cargo selected. A lockfile records Cargo's selected dependency resolution for a workspace, including concrete versions and relevant source information. Committing `Cargo.lock` for an application lets later builds use that resolution rather than freely selecting a different compatible set on every run. For a library, the policy may differ because downstream users resolve the library within their own dependency graph; the lockfile used for a library's own CI does not force downstream applications to use it.

In CI, `cargo build --locked` asks Cargo to fail if it would need to update the lockfile. Similarly, `cargo test --locked` checks tests against the existing resolution. This makes an uncommitted dependency change visible. It does not prevent Cargo from accessing the network when required packages are absent from its cache. `--offline` restricts network access but depends on the available local cache; `--frozen` combines the locked and offline constraints. See the [Cargo command documentation](https://doc.rust-lang.org/cargo/commands/cargo-build.html) for the exact flags.

The lockfile is only one part of the build input. Rust toolchain version, target triple, enabled features, build profile, environment variables, native libraries, linker, system headers and build-script inputs can all matter. A dependency may run a build script that reads an external tool or file. A pinned dependency graph therefore improves repeatability but does not alone prove bit-for-bit reproducibility. Even if two binaries are byte-identical, that fact says nothing by itself about whether the program implements the intended requirements.

A practical record for the reservation service might include the source commit, lockfile revision, `rustc` and Cargo versions, target, features, test command and database version. If a build uses a container image, identify it by an immutable digest when the deployment process supports that. Record relevant configuration without printing credentials. When a result changes, this record gives investigators a starting point for distinguishing changed source from changed environment.

## Workspaces, boundaries and feature selection

A workspace can put the API, domain logic and database adapter in separate packages while sharing a lockfile and, by default, a target directory. Cargo workspaces share a lockfile and, by default, a target directory. The workspace root is also where Cargo recognizes workspace-level profile settings. This organization helps coordinate builds, but a workspace is not itself an architectural boundary: the dependency directions between packages still determine whether transport types leak into the domain or whether a storage adapter can be replaced.

Commands should state what they cover. `cargo test -p domain` exercises one package; `cargo test --workspace` selects the workspace members, subject to Cargo's target and feature behavior. A team may also need targeted commands for integration tests that require external services or nondefault features. Feature combinations matter: a successful build with a feature disabled does not demonstrate that code behind the feature compiles. Testing every combination may be impractical, so record the supported combinations and choose checks according to their risk.

Build profiles are another input. Development and release profiles can differ in optimization, debug information and other settings. Timing a debug build and calling it a release performance result is misleading. Conversely, running only optimized binaries can make some debugging harder. The [Cargo workspace reference](https://doc.rust-lang.org/cargo/reference/workspaces.html) and [profile reference](https://doc.rust-lang.org/cargo/reference/profiles.html) describe Cargo's rules; the service's own documentation should describe its chosen matrix.

## Different tests answer different questions

Take the rule that an event and seat can have at most one reservation. Different test boundaries can establish different parts of that rule. Consider the rule “at most one reservation exists for a given event and seat.” Several layers can contribute evidence:

| Check | What it can reveal | What it does not establish alone |
| --- | --- | --- |
| Unit test of domain validation | Whether a function rejects malformed identifiers or impossible local values | Whether concurrent database transactions preserve uniqueness |
| Adapter test using a real database | Whether the adapter and schema interact as expected in that database environment | Behavior under every deployment topology or database version |
| API integration test | Whether request parsing, authentication policy, application logic and persistence cooperate in a configured stack | Every failure mode of production networking or external providers |
| Controlled concurrency test | Whether a specified interleaving and invariant hold in the tested setup | Proof for all possible schedules |
| Load test | How the system behaved under the measured workload and environment | Future capacity under a different workload, or complete functional correctness |

A mock can be valuable when it makes a domain rule fast and deterministic. It is weaker evidence for SQL syntax, transaction isolation, unique constraints and real driver behavior. Conversely, putting every check through a database makes feedback slower and can make simple logic failures difficult to localize. The useful question is what boundary the test exercises and what behavior it substitutes.

## Work through the two-request race

Give two authenticated clients distinct keys for the same event and seat. The unique database constraint makes their writes contend. They use distinct idempotency keys because these are distinct logical requests. A meaningful integration test creates an isolated database state with the event and seat available, then launches both requests with separate connections or clients. A synchronization barrier can align them near a chosen point, but it does not guarantee every possible internal database interleaving.

After both requests complete, inspect both externally visible outcomes and durable state. Under a contract that returns success to the winner and a documented conflict to the loser, one successful result and one conflict are expected; the database must contain exactly one reservation for that seat. If an unexpected timeout or internal error occurs, the test should report it rather than silently counting it as the expected conflict. A separate retry test uses the *same* idempotency key and matching input, checks that the recorded result is returned, and verifies that only one effect exists. A third case reuses that key with different input and verifies the specified rejection.

These tests need careful setup. Shared fixed IDs can collide when tests run in parallel. Give each test an isolated database, schema or namespace as appropriate, and ensure the connection and migration strategy supports that isolation. Use bounded waits so a broken test eventually fails with useful diagnostics instead of hanging indefinitely. Cleanup should not erase evidence before a failure report captures it. A transaction wrapped around the test may be convenient, but a second connection cannot necessarily observe uncommitted setup inside that transaction; choose the isolation method with the test's visibility requirements in mind.

## Failure injection at a known boundary

A lost-response scenario requires more than “run the request twice.” To test the important case, arrange for the operation to commit and then prevent the original response from reaching the client, using a controlled hook, proxy, or other mechanism appropriate to the test environment. Retry with the same key, observe the returned outcome and inspect the persisted records. The test must know that the first commit occurred; otherwise a passing retry could merely be the first successful attempt.

A different test interrupts the operation *before* commit and checks that a retry can produce the intended result. A third can simulate the application losing access to the database after sending a commit request; the outcome may be uncertain, so the test should exercise recovery rather than assume rollback. Failure hooks themselves change execution, so document where they act and avoid generalizing a simulated boundary to every network or database failure.

Timing-based tests are fragile when they rely only on sleeps. A slow CI machine may miss an assumed window, and a fast machine may complete before the failure is injected. Prefer an observable event, barrier or controllable fake at the boundary being tested, with a timeout to detect a stuck run. When testing actual driver or database semantics, preserve the real component at that boundary instead of replacing it with a mock that already encodes the desired answer.

## CI results as evidence

A clear CI job records its source revision and runs a defined sequence: prepare the specified toolchain and dependencies, check the lockfile policy, build supported targets, start isolated dependencies, apply migrations, run tests, then collect failure diagnostics and release resources. A database-backed test's result depends on the database version and configuration used by the job; record those alongside the result. Tests that require secrets or external accounts should make those dependencies explicit without exposing the values.

Separate a test failure from an infrastructure failure. If a container fails to start, the test may not have run at all. If the test runs and observes two committed reservations, that is evidence of an invariant violation in the tested configuration. If a timeout occurs, inspect whether it happened while waiting for infrastructure, at a test barrier, or in the service. A green build also needs interpretation: skipped integration tests and unsupported configurations remain unverified.

For performance changes, compare a baseline and candidate using the same documented workload and environment where possible. Report sample size, warm-up, concurrency, duration, throughput, error rate and latency distribution. A faster result achieved by rejecting more requests is not directly comparable unless the error tradeoff is part of the decision. Repeat measurements enough to understand variability; a single run may reflect noise, caching or competing load.

## A useful reproducibility handoff

A teammate should be able to answer: which revision, which toolchain and dependency versions, which commands, which external services and configuration, what data was prepared, and what result was observed? They should also see what was *not* tested. Those details turn “it works on my machine” into a claim someone else can investigate.

No checklist removes the need for judgment. A real database integration test can validate the configured database behavior while leaving failover untested; a recorded toolchain can enable a repeatable run without proving reproducible binary bytes. The [Cargo lockfile guide](https://doc.rust-lang.org/cargo/guide/cargo-toml-vs-cargo-lock.html) explains the manifest/lockfile distinction, and the [Cargo test documentation](https://doc.rust-lang.org/cargo/commands/cargo-test.html) describes what its command selects.

## How the pieces fit

A lockfile fixes one part of the build's inputs. Reproducing a result also requires the toolchain, configuration, dependencies, fixtures and the exact test boundary.

---

**[← Previous](11-cancellation-shutdown.md) · [Index](README.md) · [Next →](13-ownership-domain-model.md)**
