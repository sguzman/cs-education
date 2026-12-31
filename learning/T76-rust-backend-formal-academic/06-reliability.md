**[Rust backend architecture · Formal academic edition](README.md) / 06 · Latency, saturation and diagnosis / Entry 7 of 26**

**[← Previous](05-data-correctness.md) · [Index](README.md) · [Next →](07-reproducibility.md)**

---

# 06 · Latency, saturation and diagnosis

A service may respond promptly to the greater part of its traffic while imposing considerable delay upon a smaller proportion of callers. Understanding the distribution of response times helps explain why users experience a release differently from what an average suggests.

## Measurements and boundaries

The measurement of latency requires the specification of two points between which elapsed time is observed. Throughput is the amount of work completed per unit of time. Error rate is the fraction of requests that fail under a defined classification. Each answers a different question.

A p99 latency is a value at or below which roughly 99 percent of observed requests fall, under the chosen quantile method and window. A small sample makes the estimate unstable. Report request counts and measurement windows alongside percentiles. Aggregating percentiles by averaging them across instances generally does not produce the fleet-wide percentile. Histograms or other suitable distributions support more meaningful aggregation.

## Locating a delay

Suppose that the median response time remains near 40 milliseconds while the 99th percentile rises from 120 to 900 milliseconds. These numbers are illustrative. The pattern suggests that some requests encounter an additional wait. It does not by itself identify the cause.

A trace can divide the request into spans for queueing, connection acquisition, query execution and response processing. If connection acquisition grows while query execution remains steady, pool saturation is a plausible explanation. If query spans grow, inspect the query plan, locks and database workload. Correlate the observations with the release and with changes in traffic.

## Reading a latency distribution

Consider ten requests of which nine complete in approximately 20 milliseconds and one in 400 milliseconds. The mean is around 58 milliseconds, which describes none of the typical requests particularly well. The median stays near 20 milliseconds. The slow observation still matters to the affected caller. With only ten samples, a high percentile is a poor estimate of a stable tail.

For a real service, compare equivalent time windows and traffic classes. A change in the proportion of expensive requests can shift aggregate percentiles without changing the performance of any one endpoint. Segment by relevant operation and record counts before attributing the shift to a code change.

## Resource limits

An unbounded queue may admit work at a rate exceeding its processing capacity until memory or another resource is exhausted. A bounded queue makes capacity explicit. When full, the service can reject, shed or defer work according to its contract. The response should guide clients toward an appropriate retry policy where applicable.

Increasing a connection pool is not always a remedy. The database may already be saturated, and more concurrent queries can increase contention. A useful mitigation is evaluated against the service's latency and error objectives and the dependency's resource budget.

## Operational evidence

Metrics summarize service behaviour over time. Traces connect operations along a request path. Logs record discrete events with context. Correlation identifiers can help join these signals, but logs should avoid secrets and unnecessary personal data.

A reliable investigation records the hypothesis, evidence and effect of a change. If increasing a limit reduces queueing but raises database latency, the bottleneck may have moved. Measure both the service and its dependency before declaring the change successful.

[OpenTelemetry's signal overview](https://opentelemetry.io/docs/concepts/signals/) describes metrics, traces and logs. [Google's handling overload chapter](https://sre.google/sre-book/handling-overload/) discusses overload controls.

## Analytical synthesis

The median and upper percentiles describe different portions of the same distribution. An increase in the latter may indicate contention or queueing, but the distribution by itself does not locate the delay. Measurements at successive boundaries are required to distinguish the competing explanations.

---

**[← Previous](05-data-correctness.md) · [Index](README.md) · [Next →](07-reproducibility.md)**
