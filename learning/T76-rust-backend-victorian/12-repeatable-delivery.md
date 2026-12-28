**[Victorian reading edition](README.md) / 12 · Entry 13 of 26**

**[← Previous](11-cancellation-shutdown.md) · [Index](README.md) · [Next →](13-ownership-domain-model.md)**

# 12 · Of reproducible builds and trustworthy trials

The expression of satisfaction with a successful build is more useful when accompanied by a precise account of the conditions of its success. To make that record useful to another engineer, the conditions must travel with it. The present chapter follows a reservation change from its package manifest to the conclusion of an integration test.

## The several inputs to a build

A Cargo manifest states package metadata and dependency requirements. The lockfile records Cargo's selected versions and sources. An application which commits its lockfile can repeat that resolution. A library's own lockfile does not compel a downstream application to adopt the same dependency graph.

The locked option makes Cargo fail if the lockfile would need to change. It does not forbid network access for missing packages. Offline restricts network use and depends on what is already cached. Frozen combines the locked and offline requirements.

A compiler version, target triple, feature selection, profile, linker, native libraries and environment variables can all affect the result. A build script may read an external file or invoke another tool. Even a fixed dependency graph does not alone establish byte-for-byte reproducibility. Two identical binaries, in turn, do not prove that either satisfies the service contract.

## The workspace and its limits

A workspace can contain a domain package, API binary and storage adapter. Members share a lockfile and ordinarily a target directory. Workspace-level profile settings belong at the root. The arrangement coordinates builds, while dependency direction determines whether the domain has become entangled with the transport framework.

A test of one package is narrower than a workspace test. Features also matter. Code behind a disabled feature has not been compiled by a successful build without it. Record the supported combinations and choose checks according to the risk of each. Development and release profiles differ in optimization and debugging settings, so a timing collected from one should be named accordingly.

## Different witnesses to the same rule

The rule of one reservation per event and seat admits several forms of evidence. A unit test checks label validation quickly. A database adapter test exercises actual SQL and constraints. An API integration test includes parsing, authorization and persistence. A controlled concurrency test demonstrates a selected interleaving. A load test reports behavior under a stated workload. None of these witnesses answers every question.

A mock is valuable where the behavior under examination is local and deterministic. It supplies weaker evidence for a database's isolation or a driver's actual error handling. Conversely, a full database for every small validation test makes failures slower and harder to locate.

## The two-request case

Initialize an isolated schema with an available seat. Give two clients distinct idempotency keys, and align them near the contested write. A barrier helps arrange the start, though it cannot dictate every internal database step. When both finish, inspect the responses and committed rows. One success and one documented conflict are expected under this contract. A timeout is a separate failure.

Repeat with the same key and matching input. The second result should recover the first and there should be one durable effect. Change the input under the same key and check rejection. Give each test its own resources and clean them up after failures as well as successes. Uncommitted setup in one connection may be invisible to another, so a test-wide transaction is not always a suitable isolation method.

## Failure at a known boundary

To test a lost reply, establish that the first transaction committed and then withhold its response. A second call alone cannot distinguish recovery from a first attempt which never succeeded. A separate test interrupts before commit. A third may lose the connection during commit and must treat the result as uncertain.

Prefer observable barriers to sleeps of guessed length. Bound every wait and retain diagnostic evidence without credentials. A test hook changes the execution, so state exactly where it acts. A simulated failure at one point does not model every network or database failure.

## The handoff

A CI record should identify the revision, toolchain, lockfile, features, database version, configuration, commands, prepared data and observed results. A failure in the infrastructure before the database starts affords no testimony to the behaviour of the application. A test which ran and found two committed rows supplies evidence of quite another kind. A green build with skipped integration tests leaves those cases unverified.

For performance work, retain the workload, warm-up, concurrency, duration, throughput, failures and latency distribution. A candidate which rejects more work may appear faster among successes. Repeated comparable runs help distinguish a change from shared-host noise. The measured lab reports illustrate this accounting within their limited boundaries.

## Reading the evidence as a chain

Begin with the source revision and the manifest, then inspect the lockfile and the command which selected the workspace members. Record the Rust toolchain, target, enabled features and profile. A dependency locked to a particular version may still call a native library whose version has not been recorded. A build script may consult the environment. Repeating a build on the same machine can conceal these inputs because they happen to remain unchanged.

A useful report distinguishes dependency resolution, compilation, execution and the external setup. If a database could not be started, say that the integration case did not execute. If a test timed out, retain that outcome and the context needed to investigate it. Do not promote either event to a successful verification merely because the build itself completed.

## A fault introduced with purpose

Consider an implementation which reads a seat's availability and later inserts the reservation without a uniqueness rule. A sequence of ordinary tests may pass. To expose the defect, arrange two transactions which both read the original state before either inserts. Inspect the committed rows after both have ended. If a barrier merely aligns the clients before the requests, it has not necessarily forced the database interleaving. Place the observation at the boundary which matters.

Now change the implementation to rely upon a unique key. Repeat the experiment with the first transaction committing and with it rolling back. The second transaction's outcome can differ in the two trials. Preserve both cases and the database version. A test which always awards the seat to the first client has mistaken an accident of the schedule for a rule of the service.

## The cost of an isolated witness

A mock can demonstrate how the application translates an error, but cannot testify to PostgreSQL's handling of a conflicting insert. An integration test can examine that behavior, at the cost of setup, cleanup and greater variability. Keep the small tests for rules which need no database. Reserve the wider tests for the boundaries that cannot be established by a substitute.

A handoff should name the commands which another reader can run, the services they require, the expected observations and the checks not performed. If the environment cannot run a case, leave its status open. An honest record of an unverified boundary is more useful than a broad assurance unsupported by an execution.

## Tables of the inquiry

| Check | What it can reveal | What it does not establish alone |
| --- | --- | --- |
| Unit test of domain validation | Whether a function rejects malformed identifiers or impossible local values | Whether concurrent database transactions preserve uniqueness |
| Adapter test using a real database | Whether the adapter and schema interact as expected in that database environment | Behavior under every deployment topology or database version |
| API integration test | Whether request parsing, authentication policy, application logic and persistence cooperate in a configured stack | Every failure mode of production networking or external providers |
| Controlled concurrency test | Whether a specified interleaving and invariant hold in the tested setup | Proof for all possible schedules |
| Load test | How the system behaved under the measured workload and environment | Future capacity under a different workload, or complete functional correctness |

## Authorities and related examples

- [Cargo command documentation](https://doc.rust-lang.org/cargo/commands/cargo-build.html)
- [Cargo workspace reference](https://doc.rust-lang.org/cargo/reference/workspaces.html)
- [profile reference](https://doc.rust-lang.org/cargo/reference/profiles.html)
- [Cargo lockfile guide](https://doc.rust-lang.org/cargo/guide/cargo-toml-vs-cargo-lock.html)
- [Cargo test documentation](https://doc.rust-lang.org/cargo/commands/cargo-test.html)
- [Contemporary edition of this chapter](../T76-rust-backend/12-repeatable-delivery.md)

---

**[← Previous](11-cancellation-shutdown.md) · [Index](README.md) · [Next →](13-ownership-domain-model.md)**
