**[Victorian reading edition](README.md) / 19 · Entry 20 of 26**

**[← Previous](18-observability.md) · [Index](README.md) · [Next →](20-service-security-operations.md)**

# 19 · Of the investigation of performance

The promise of a speedy answer is of little substance until we have specified the inquiry, the conditions of its reception and the interval to be measured. A service may answer a solitary inquiry with admirable dispatch and yet keep a hundred callers waiting in the passage. The investigator must distinguish the time spent doing work from the time spent waiting for the privilege of doing it.

## A budget for the request

Suppose the reservation operation has a design target of 500 milliseconds. One provisional allocation might allow 20 for admission, 40 for acquiring a connection, 60 for the database work and 250 for an external operation, leaving 130 for transport and other work. These numbers are allowances made in planning. They have not been obtained by measurement, and the sum of the stage percentiles does not in general yield the corresponding percentile of the whole request. An end-to-end measurement must settle whether the service meets its objective.

Describe the workload before making comparisons. Record the data size, distribution of hot keys, concurrency, arrival pattern, connection limits, hardware and version of the software. Separate a warm run from a cold start. An in-memory test can isolate application overhead, while a loopback database test exposes some driver and connection costs. Neither alone reproduces a deployed network or production contention.

## Follow a regression

Consider the illustrative windows in the working papers. In the baseline, 9,960 of 10,000 requests meet the objective, the request p99 is 90 milliseconds, and peak pool use is 8 of 20. In the release window, 9,720 meet it and p99 rises to 580 milliseconds, although mean query time moves only from 28 to 30 milliseconds. The pool reaches 20 of 20. These figures are an exercise in diagnosis, and have not been measured on a running service.

A representative baseline trace spends 5 milliseconds in admission, 17 acquiring a connection, 28 in query and commit, and 8 in the response. Its total is 58. The release trace spends 6, 285, 30, 160 and 9 milliseconds respectively in admission, acquisition, query and commit, notification wait, and response. Its total is 490. The trace alone cannot show that all callers followed the same course. It directs attention to a possible connection held during the notification wait.

Inspect the lifetime of the connection in the code. If it remains checked out after commit while the application waits for a remote notification, release it before the independent wait. If the notification must survive a crash, record the intention in an outbox within the transaction and let a relay deliver it. Moving the wait changes delivery semantics, so verify the durable work path as well as the latency.

## Test the explanation

The candidate window in the exercise has 9,950 requests within the objective, p99 of 98 milliseconds and peak pool use of 9 of 20. A comparable repeated run would support the proposed correction, though differences in traffic could still account for part of the change. Compare equal workloads, report variation across runs and examine traces from the tail. Preserve the failing case as a regression test where possible.

A closed-loop load generator waits for a response before issuing the next request. As the service slows, the generator may reduce its offered load and conceal the queue that would form under independent arrivals. Use an arrival model suited to the question, and account for requests that could not be issued or completed. Profile CPU and allocation separately from waiting. Reducing allocations may help a CPU-bound path while leaving a saturated pool unchanged.

## Capacity and release

Increase load in controlled steps and observe throughput, queue time, errors and resource use together. A plateau in throughput accompanied by rising wait is evidence of a bottleneck. Extra workers can worsen contention. Set a bounded admission policy and test overload behavior. In a canary release, compare the same defined signals with the baseline and name the conditions for stopping or reverting. A favorable mean is insufficient when the tail or correctness has deteriorated.

## What the figures cannot say

The baseline and release windows contain the same number of requests in the exercise, yet a fair comparison also requires a comparable arrival rate and mix. If the release received a greater share of contested seats, lock waits could account for some of the difference. Examine the distribution of contention and the number of retries. A pool at capacity is a symptom which several causes may produce.

In the proposed correction, commit the local transaction and release the connection before any independent notification wait. If delivery must survive a crash, persist the event with the reservation and let a relay handle it. Check that the relay's own backlog remains bounded or is subject to an explicit policy. A shorter response purchased by silently losing notifications would fail the original requirement.

The candidate figures illustrate a result near the baseline, with a small reduction in the proportion meeting the objective. Repeated measurements and a stated tolerance would be needed to judge whether that difference matters. Preserve the workload description and traces with the report so another investigator can repeat the inquiry.

## Tables of the inquiry

The windows below are illustrative, not measurements from a running service.

| Window | Within objective | Request p99 | Mean query time | Peak pool use |
| --- | --- | --- | --- | --- |
| Baseline | 9,960 of 10,000 | 90 ms | 28 ms | 8 of 20 |
| Release | 9,720 of 10,000 | 580 ms | 30 ms | 20 of 20 |
| Candidate | 9,950 of 10,000 | 98 ms | 29 ms | 9 of 20 |

The traces are individual examples and do not establish the distribution of all requests.

| Stage | Baseline trace | Release trace |
| --- | --- | --- |
| Admission | 5 ms | 6 ms |
| Pool acquisition | 17 ms | 285 ms |
| Query and commit | 28 ms | 30 ms |
| Notification wait | 0 ms | 160 ms |
| Response | 8 ms | 9 ms |
| Total | 58 ms | 490 ms |

## Authorities and related examples

- [OpenTelemetry signals documentation](https://opentelemetry.io/docs/concepts/signals/)
- [PostgreSQL's performance tips](https://www.postgresql.org/docs/current/performance-tips.html)
- [recorded in-memory measurement](../T76-rust-backend/examples/reservation-lab/measurement-2026-12-26.md)
- [loopback comparison](../T76-rust-backend/examples/reservation-lab/http-measurement-2026-12-26.md)
- [Contemporary edition of this chapter](../T76-rust-backend/19-performance-investigation.md)

---

**[← Previous](18-observability.md) · [Index](README.md) · [Next →](20-service-security-operations.md)**
