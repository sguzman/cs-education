# Loopback service measurement

> Reference record from the original track. Dates, measurements and verification claims below refer to that record.

## Question and boundary

Does reducing the server's idle polling delay from 200 to 50 microseconds change client-observed latency or successful throughput for this specific local workload? The [fixture](../../T76-rust-backend/examples/reservation-lab/src/bin/service_measure.rs) uses a nonblocking listener that sleeps after an empty accept. The operating system controls actual sleep duration. A shorter requested sleep may increase idle wakeups and CPU use, which this experiment does not measure.

Each client opens a new loopback TCP connection, sends a small HTTP-shaped POST and reads the response to closure. One server thread accepts and handles connections sequentially against a fresh process-local reservation book. Every measured request uses a distinct valid seat and expects status 201. The fixture has no production HTTP parser, TLS, authentication, database or remote dependencies. It is not suitable for deployment.

## Reproduce the protocol

From the lab directory run

```sh
cargo test --locked --offline
cargo run --release --locked --offline --bin service_measure
```

Each configuration receives a 200-request warm-up followed by three fresh runs of 2,000 requests. Four client threads issue requests sequentially within each thread. The order alternates between pairs to reduce a fixed ordering effect. Each request includes connection establishment, handler execution and response reading. Label construction and server setup are outside the timed client interval. The wall interval includes releasing the clients and joining their results and the server.

The report counts non-201 responses and I/O errors as failures. Server I/O errors are counted separately. It reports successful responses per elapsed second and nearest-rank p50, p95 and p99 of all client attempts. For sorted samples, nearest rank selects position ceiling(percent × sample count / 100), counting from one. Values are printed in microseconds. The fixture has five-second per-operation socket timeouts and a 30-second server accept deadline. A failed connection can prevent the server from reaching its expected accept count and fail the run.

## Evidence and interpretation

[GitHub Actions run 52038570311](https://github.com/sguzman/cs-education/actions/runs/52038570311) tested [commit bd323a980505ac3ef232f854241b8c47b71c2d1f](https://github.com/sguzman/cs-education/commit/bd323a980505ac3ef232f854241b8c47b71c2d1f). The runner reported Ubuntu 24.04, Linux x86_64, four available processors and Rust 1.100.1. The six measured runs each completed 2,000 of 2,000 attempts with zero client failures and zero server errors. The two 200-request warm-ups also completed without reported failures.

| Run | Idle delay (µs) | Wall time (ms) | Success/s | p50 (µs) | p95 (µs) | p99 (µs) |
| --- | --- | --- | --- | --- | --- | --- |
| Baseline 1 | 200 | 115.004 | 17,390.7 | 211.601 | 309.879 | 468.775 |
| Candidate 1 | 50 | 107.711 | 18,568.2 | 206.943 | 247.125 | 322.344 |
| Candidate 2 | 50 | 114.070 | 17,533.0 | 221.721 | 257.570 | 289.118 |
| Baseline 2 | 200 | 117.361 | 17,041.4 | 222.618 | 264.511 | 326.194 |
| Baseline 3 | 200 | 113.535 | 17,615.8 | 224.104 | 255.427 | 274.205 |
| Candidate 3 | 50 | 112.436 | 17,787.9 | 220.339 | 255.210 | 289.214 |

In these paired runs the candidate had higher successful throughput each time. Its p99 was lower in the first two pairs and higher in the third. The changing tail values caution against treating the first pair as a stable improvement. The runs are short and share a host, so they do not establish a general speedup. The idle CPU cost was not recorded.

This is a closed-loop workload. Each client waits for a response before sending another request, so slower responses can reduce offered load. Both sides share a host and the same scheduler. The result cannot establish production capacity, database behavior, the cost of extra idle wakeups or a statistically reliable improvement on other machines. An independent arrival stream, resource measurements and representative dependencies would be needed for those questions.
