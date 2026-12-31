# Reservation lab: ownership and local concurrency

> Reference record from the original track. Dates, measurements and verification claims below refer to that record.

This small, dependency-free Rust example accompanies [ownership and domain models](../13-ownership-domain-model.md), [shared state](../02-shared-state.md), [transactions](../16-isolation-transactions.md), and [channels and workers](../23-channels-and-workers.md). It demonstrates an owned validated label, a typed conflict, shared ownership via `Arc`, and a check-and-insert protected by one mutex.

The [library and tests](../../T76-rust-backend/examples/reservation-lab/src/lib.rs) show the shared state and typed errors; the [executable](../../T76-rust-backend/examples/reservation-lab/src/main.rs) runs a small two-request scenario, and the [bounded worker](../../T76-rust-backend/examples/reservation-lab/src/worker.rs) owns a book and processes channel commands.

```sh
cd learning/T76-rust-backend/examples/reservation-lab
cargo run --locked --offline --bin reservation-lab
cargo test --locked --offline
cargo run --release --locked --offline --bin measure
cargo run --release --locked --offline --bin service_measure
```

The `competing_callers_get_one_success_and_one_conflict` test synchronizes two threads before they call the same shared book, then checks both results and the stored winner. The barrier aligns their start, not their precise interleaving; this is a meaningful observed check, not a proof of all schedules.

The worker uses a bounded synchronous channel and a one-use response channel. Its tests check a conflict, clean shutdown, and a dropped response receiver: the first operation still takes effect even if the caller is no longer waiting. The example deliberately has no send, receive or shutdown deadline; these blocking operations are unsuitable as-is for an async runtime worker.

The data is **in memory and process-local**. There is no database, persistence, authentication, async runtime, networking, retry safety or idempotency protocol. Different processes do not share the mutex. It illustrates ownership and local atomicity; the database and distributed guarantees in the chapters require separate implementation and verification. Lock poisoning is represented as `StateUnavailable` for this demonstration, not a general production recovery policy.

## Measurement exercise

The [measurement program](../../T76-rust-backend/examples/reservation-lab/src/bin/measure.rs) prepares unique labels, starts four threads together, and records each process-local reservation call's elapsed time. After a 2,000-operation warm-up it runs three fresh books with 20,000 attempts each. It reports successful throughput over the wall interval and nearest-rank p50, p95 and p99 for all attempts, alongside failures. Label creation is outside the timed region; each reservation still acquires the same mutex and inserts into a growing in-memory map. The interval includes thread release and result collection.

A [recorded run and interpretation](reservation-measurement.md) shows the actual observations and their limits.

This is a closed-loop in-process measurement on a particular host. It has no HTTP, database, remote I/O, controlled arrival process, production-size dataset or injected failures. Timer overhead, scheduling, allocator behavior, CPU limits and host contention can dominate results. Use it to learn to report a workload and variability—not to estimate production capacity or claim one implementation is faster.


## Loopback comparison

The [service measurement fixture](../../T76-rust-backend/examples/reservation-lab/src/bin/service_measure.rs) sends HTTP-shaped requests over loopback TCP to a single-threaded, in-memory reservation handler. It compares two configured idle polling delays using the same request mix. The [measurement protocol and results](loopback-measurement.md) explain the workload and what the comparison can establish. The parser is deliberately limited and is unsuitable for serving untrusted HTTP traffic.
