# A measured in-memory reservation workload

> Reference record from the original track. Dates, measurements and verification claims below refer to that record.

This is a worked example of reporting measurements and their limits. It is not a benchmark of a networked Rust service, a database or production capacity. The source and commands are in the [reservation lab](reservation-lab.md).

## Question and setup

How variable were repeated measurements of this one process-local workload on one CI runner? On 2026-12-26, [GitHub Actions run 52026134292](https://github.com/sguzman/cs-education/actions/runs/52026134292) executed commit `0cde485e3fca018d87448b31603e50e4a7c8e0bd` on the `ubuntu-24.04` runner. The log reports Linux x86_64, `nproc` = 4, Rust 1.100.1 and Cargo 1.100.1. It ran:

```sh
cargo run --release --locked --offline --bin measure
```

The program prepared unique labels outside the timed interval. Four threads shared one mutex-protected in-memory book. After a 2,000-attempt warm-up, it used a fresh book for each of three runs of 20,000 attempts. Each worker issued the next call after its previous call completed: this is a closed-loop workload. Every timed call included `reserve` and its lock acquisition; the overall wall interval included releasing the barrier and collecting thread results. Percentiles use the nearest-rank method on all attempts, in microseconds.

## Observations

| Run | Attempts | Successes | Failures | Wall time | Successful operations/s | p50 | p95 | p99 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 1 | 20,000 | 20,000 | 0 | 13.064 ms | 1,530,878.5 | 0.450 µs | 9.237 µs | 22.402 µs |
| 2 | 20,000 | 20,000 | 0 | 13.060 ms | 1,531,434.5 | 0.481 µs | 10.850 µs | 21.350 µs |
| 3 | 20,000 | 20,000 | 0 | 10.899 ms | 1,835,107.0 | 0.460 µs | 8.336 µs | 20.748 µs |

These values are transcribed from the linked run, not estimates for another machine. All labels were unique, so conflicts were not part of this workload. The run asserted zero operation errors; a passing result does not establish behavior under a conflict-heavy or failure workload.

## Interpretation

The three wall times and p95 values differed even though the program and configured workload were the same. The observations show variability in this run; they do not establish its cause. Thread scheduling, CPU allocation, compiler/runtime behavior, allocation, timer overhead and shared-host activity are plausible influences. The test did not isolate any one of them. Three short trials are insufficient for a strong statistical claim or a baseline-versus-candidate conclusion.

Throughput here counts successful in-process calls divided by the full measured wall interval. The per-call p99 is measured around a single call and includes time that a worker may be descheduled. Neither value includes HTTP parsing, network latency, TLS, database connection waits, queries, persistence, authorization or remote services. The test uses a growing in-memory map, not durable storage. The closed-loop clients also reduce their own request rate when calls slow down; an independent-arrival workload can expose queueing differently.

If the question were whether an implementation change improved service performance, the next experiment would fix a representative workload and environment, define correctness and error criteria, compare baseline and candidate across repeated runs, and record both per-stage and end-to-end distributions. The candidate and baseline would need the same semantics and data conditions. This recorded case is the foundation for learning that discipline, not a claim that any change improved performance.
