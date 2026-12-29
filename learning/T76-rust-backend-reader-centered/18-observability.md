**[Rust backend architecture · Reader-centered edition](README.md) / 18 · Observability: signals, context and service objectives / Entry 19 of 26**

**[← Previous](17-schema-evolution.md) · [Index](README.md) · [Next →](19-performance-investigation.md)**

---

# 18 · Observability: signals, context and service objectives

When someone says reservations are slow, we need to know whose requests, over what interval and where the time went. We'll build a way to connect the caller's experience to evidence inside the service.

## Measurements begin with a question

Start with the question behind “reservations are slow.” Which requests are affected, and how does the interval compare with the baseline? A service-level indicator (SLI) is a measurable aspect of service behavior, such as the proportion of eligible requests completed successfully within 500 ms. A service-level objective (SLO) is a target for that indicator over a specified window, such as 99% over 28 days. The exact eligibility rule matters: excluding timed-out requests or considering only successful requests can make the metric look healthy while users see failures.

An SLO is not a claim that every request is fast. If an objective is 99% over a window with 100,000 eligible requests, the illustrative error budget is 1,000 requests outside the success criterion. A traffic-based budget, a time-based availability budget and a contractual service-level agreement are different things. How to act when a budget is spent is an organizational policy; the number alone does not diagnose an incident.

## Metrics, logs and traces

Metrics, logs and traces give us different views of the same service. A counter accumulates events, a gauge reports a current value and a histogram summarizes a distribution. A gauge represents a value such as current active permits. A histogram summarizes a distribution such as request duration in buckets or another configured aggregation. These terms do not determine their exact backend implementation, reset semantics or retention.

A structured log records an event with a timestamp and fields. A trace represents a causal path through operations using spans; context propagation can connect spans across services when instrumentation and propagation are configured. One trace can show that a particular request spent time waiting for a database connection, while a metric can show how common that wait was. A trace selected by sampling is not automatically representative of every request. Logs provide detail, but a missing log is not proof that an event did not happen if emission, transport or retention can fail.

All three forms are complementary. A high error rate tells us where to look; a trace can locate a slow boundary; a structured error log can identify the database constraint or internal failure class. A hypothesis still needs comparison against other explanations. [OpenTelemetry's observability primer](https://opentelemetry.io/docs/concepts/observability-primer/) describes signals and context propagation.

## Instrument the reservation path

Follow one request through admission, connection acquisition, the transaction and the response. Give each interval a clear start and end. Record a completion or failure outcome even for timeouts and rejected requests. Distinguish requests that never obtained a permit from those that acquired one and then failed at the database. If only completed SQL queries are measured, the requests that timed out in the pool queue disappear from the query chart.

A trace could include a root server span and child spans for authorization, acquiring a connection and executing a transaction. A corresponding event can record a stable error class such as `seat_conflict` or `storage_unavailable`. That label describes a category; it should not contain a seat identifier, email address or free-form exception message. Put a trace ID in a log when useful for correlation, subject to retention and access controls. A trace ID may be high cardinality, which is appropriate for identifying traces but generally inappropriate as a metric label.

Labels multiply time series. If a metric has 20 endpoint labels, 5 status classes and 4 deployment regions, their combination can yield up to 400 series before adding other dimensions. Adding a unique user or request identifier can make the number grow with traffic. This increases cost and can strain the monitoring system. Use bounded labels for aggregate metrics; use access-controlled logs or traces for individual investigation. Also avoid putting credentials, session tokens or full request bodies into telemetry by default.

## Percentiles and aggregation

Imagine 99 requests taking 50 milliseconds and one taking five seconds. The mean is about 99.5 milliseconds, while that last caller waited far longer. The mean is roughly 99.5 ms, which hides the slow request. A percentile gives a distributional view, but its exact value depends on the definition and measurement method. Histograms approximate quantiles based on bucket boundaries and aggregation; a bucket layout that is too coarse around the SLO threshold can make the estimate unhelpful.

Do not average p99 values from individual instances and call the result the fleet p99. Percentiles are not generally composable that way. Aggregate compatible histogram data or use a backend method designed for the underlying distribution. Check units, bucket compatibility, window and sample volume. An instance with very little traffic can have an unstable p99, and a single aggregate can hide a broken minority region.

## Build an investigation from competing explanations

If p99 rises while mean database execution stays steady, several explanations remain open. Pool waiting and runtime starvation are two worth measuring. One possibility is connection-pool waiting; another is runtime starvation from synchronous CPU work; another is one slow endpoint hidden inside a broad aggregate. Compare end-to-end latency with pool-wait distributions, active connections, CPU saturation, scheduler symptoms and per-endpoint outcomes over the same period. Inspect traces from affected requests, noting whether sampling could bias the view.

If pool waits rise while the database is fully utilized, increasing the number of connections may make contention worse rather than solve it. If pool waits are low but a worker is blocked by synchronous rendering, a database change is unlikely to address the main cause. These are hypotheses to test through controlled changes or further measurements. Correlation with a deployment is a useful lead, not proof that the deployment caused the incident.

## Alerts that support action

An alert earns its place when someone can act on it. Connect a user-impact signal to the evidence and the person responsible. A high CPU graph may be informative, but a user-facing error-budget burn combined with diagnostic dashboards often better captures impact. Alert thresholds, windows and escalation policies should be tested against actual traffic and operational constraints. Avoid paging on every expected `seat_conflict` if conflicts are normal business outcomes; also avoid hiding an abnormal surge that indicates a bug.

Instrumentation can fail or be delayed. A telemetry pipeline with missing data needs an explicit no-data policy; treating absence as success can silence the very alert that should reveal an outage. Retain enough context to investigate while restricting access and retention according to the sensitivity of the data. The SLO and labels are part of the service contract with operators: document them and revise them when the product's definitions change.

## How the pieces fit

A trace can locate a slow request, while distributions show how widespread the delay is. Collect failures and timeouts too, so the slowest requests do not disappear from the picture.

## Reflection

A graph can leave us with a sense that something is wrong and very little to hold onto. A measurement tied to a specific question gives the investigation a place to begin.

---

**[← Previous](17-schema-evolution.md) · [Index](README.md) · [Next →](19-performance-investigation.md)**
