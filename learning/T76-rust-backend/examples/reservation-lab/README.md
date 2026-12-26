# Reservation lab: ownership and local concurrency

This small, dependency-free Rust example accompanies [ownership and domain models](../../13-ownership-domain-model.md), [shared state](../../02-shared-state.md), [transactions](../../16-isolation-transactions.md), and [channels and workers](../../23-channels-and-workers.md). It demonstrates an owned validated label, a typed conflict, shared ownership via `Arc`, and a check-and-insert protected by one mutex.

The [library and tests](src/lib.rs) show the shared state and typed errors; the [executable](src/main.rs) runs a small two-request scenario, and the [bounded worker](src/worker.rs) owns a book and processes channel commands.

```sh
cd learning/T76-rust-backend/examples/reservation-lab
cargo run --locked --offline
cargo test --locked --offline
```

The `competing_callers_get_one_success_and_one_conflict` test synchronizes two threads before they call the same shared book, then checks both results and the stored winner. The barrier aligns their start, not their precise interleaving; this is a meaningful observed check, not a proof of all schedules.

The worker uses a bounded synchronous channel and a one-use response channel. Its tests check a conflict, clean shutdown, and a dropped response receiver: the first operation still takes effect even if the caller is no longer waiting. The example deliberately has no send, receive or shutdown deadline; these blocking operations are unsuitable as-is for an async runtime worker.

The data is **in memory and process-local**. There is no database, persistence, authentication, async runtime, networking, retry safety or idempotency protocol. Different processes do not share the mutex. It illustrates ownership and local atomicity; the database and distributed guarantees in the chapters require separate implementation and verification. Lock poisoning is represented as `StateUnavailable` for this demonstration, not a general production recovery policy.
