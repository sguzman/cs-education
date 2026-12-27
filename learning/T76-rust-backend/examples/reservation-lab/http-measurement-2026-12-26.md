# Loopback service measurement

## Question and boundary

Does reducing the server's idle polling delay from 200 to 50 microseconds change client-observed latency or successful throughput for this specific local workload? The [fixture](src/bin/service_measure.rs) uses a nonblocking listener that sleeps after an empty accept. The operating system controls actual sleep duration. A shorter requested sleep may increase idle wakeups and CPU use, which this experiment does not measure.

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

The comparison is awaiting a verified CI result. Its output should be recorded with the source revision, run link, configuration, counts, elapsed time, throughput and latency percentiles before drawing conclusions.

This is a closed-loop workload. Each client waits for a response before sending another request, so slower responses can reduce offered load. Both sides share a host and the same scheduler. The result cannot establish production capacity, database behavior, the cost of extra idle wakeups or a statistically reliable improvement on other machines. An independent arrival stream, resource measurements and representative dependencies would be needed for those questions.
