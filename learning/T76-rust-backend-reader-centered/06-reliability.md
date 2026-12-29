**[Rust backend architecture · Reader-centered edition](README.md) / 06 · Latency, saturation and diagnosis / Entry 7 of 26**

**[← Previous](05-data-correctness.md) · [Index](README.md) · [Next →](07-reproducibility.md)**

---

# 06 · Latency, saturation and diagnosis

Most callers may receive a quick answer while a smaller group waits long enough to notice. We'll look at response times as a distribution, then connect that distribution to resource limits and the evidence available during an incident.

## Measurements and boundaries

Choose two points before talking about latency. The time from arrival to response answers a different question from the time spent executing a database query. Throughput is the amount of work completed per unit of time. Error rate is the fraction of requests that fail under a defined classification.

A p99 latency is a value at or below which roughly 99 percent of observed requests fall, under the chosen quantile method and window. A small sample makes the estimate unstable. Report request counts and measurement windows alongside percentiles. Aggregating percentiles by averaging them across instances generally does not produce the fleet-wide percentile. Histograms or other suitable distributions support more meaningful aggregation.

## Locating a delay

Imagine the median staying near 40 milliseconds while p99 rises from 120 to 900. Those illustrative values suggest a worsening tail, and leave the cause open. It does not by itself identify the cause.

A trace can divide the request into spans for queueing, connection acquisition, query execution and response processing. If connection acquisition grows while query execution remains steady, pool saturation is a plausible explanation. If query spans grow, inspect the query plan, locks and database workload. Correlate the observations with the release and with changes in traffic.

## Reading a latency distribution

Take ten requests, nine near 20 milliseconds and one at 400. The mean is about 58 milliseconds, which gives you a poor picture of the nine fast requests and the one slow one. The median stays near 20 milliseconds. The slow observation still matters to the affected caller. With only ten samples, a high percentile is a poor estimate of a stable tail.

For a real service, compare equivalent time windows and traffic classes. A change in the proportion of expensive requests can shift aggregate percentiles without changing the performance of any one endpoint. Segment by relevant operation and record counts before attributing the shift to a code change.

## Resource limits

Think about a queue that accepts work indefinitely while its consumer falls behind. Eventually the waiting work can exhaust memory. A bounded queue makes capacity explicit. When full, the service can reject, shed or defer work according to its contract. The response should guide clients toward an appropriate retry policy where applicable.

Increasing a connection pool is not always a remedy. The database may already be saturated, and more concurrent queries can increase contention. A useful mitigation is evaluated against the service's latency and error objectives and the dependency's resource budget.

## Operational evidence

When an incident unfolds, metrics show the broad pattern, traces connect operations for a request and logs record individual events. Each contributes a different piece of evidence. Correlation identifiers can help join these signals, but logs should avoid secrets and unnecessary personal data.

A reliable investigation records the hypothesis, evidence and effect of a change. If increasing a limit reduces queueing but raises database latency, the bottleneck may have moved. Measure both the service and its dependency before declaring the change successful.

[OpenTelemetry's signal overview](https://opentelemetry.io/docs/concepts/signals/) describes metrics, traces and logs. [Google's handling overload chapter](https://sre.google/sre-book/handling-overload/) discusses overload controls.

## How the pieces fit

The tail of the latency distribution points to callers whose experience the median can hide. Measure the intervening waits before deciding which resource is responsible.

---

**[← Previous](05-data-correctness.md) · [Index](README.md) · [Next →](07-reproducibility.md)**
