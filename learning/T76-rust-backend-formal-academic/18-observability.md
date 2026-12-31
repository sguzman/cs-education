**[Rust backend architecture · Formal academic edition](README.md) / 18 · Observability: signals, context and service objectives / Entry 19 of 26**

**[← Previous](17-schema-evolution.md) · [Index](README.md) · [Next →](19-performance-investigation.md)**

---

# 18 · Observability: signals, context and service objectives

From the user's perspective, a reservation has failed when the expected result is incorrect or fails to arrive. The service may have CPU graphs and thousands of log lines while still being unable to explain that failure. Observability begins by deciding what needs to be understood, then instrumenting boundaries so that evidence can distinguish plausible explanations.

## Measurements begin with a question

The assertion that reservations are slow requires specification of the affected requests, the observation interval and the baseline of comparison. A service-level indicator (SLI) is a measurable aspect of service behavior, such as the proportion of eligible requests completed successfully within 500 ms. A service-level objective (SLO) is a target for that indicator over a specified window, such as 99% over 28 days. The exact eligibility rule matters: excluding timed-out requests or considering only successful requests can make the metric look healthy while users see failures.

An SLO is not a claim that every request is fast. If an objective is 99% over a window with 100,000 eligible requests, the illustrative error budget is 1,000 requests outside the success criterion. A traffic-based budget, a time-based availability budget and a contractual service-level agreement are different things. How to act when a budget is spent is an organizational policy; the number alone does not diagnose an incident.

## Metrics, logs and traces

Metrics, logs and traces provide complementary forms of evidence concerning a service. A counter records accumulated events such as completed requests; rates can be derived over time. A gauge represents a value such as current active permits. A histogram summarizes a distribution such as request duration in buckets or another configured aggregation. These terms do not determine their exact backend implementation, reset semantics or retention.

A structured log records an event with a timestamp and fields. A trace represents a causal path through operations using spans; context propagation can connect spans across services when instrumentation and propagation are configured. One trace can show that a particular request spent time waiting for a database connection, while a metric can show how common that wait was. A trace selected by sampling is not automatically representative of every request. Logs provide detail, but a missing log is not proof that an event did not happen if emission, transport or retention can fail.

All three forms are complementary. A high error rate tells us where to look; a trace can locate a slow boundary; a structured error log can identify the database constraint or internal failure class. A hypothesis still needs comparison against other explanations. [OpenTelemetry's observability primer](https://opentelemetry.io/docs/concepts/observability-primer/) describes signals and context propagation.

## Instrument the reservation path

The reservation path may be instrumented by specifying the beginning and end of each interval under observation. Record a completion or failure outcome even for timeouts and rejected requests. Distinguish requests that never obtained a permit from those that acquired one and then failed at the database. If only completed SQL queries are measured, the requests that timed out in the pool queue disappear from the query chart.

A trace could include a root server span and child spans for authorization, acquiring a connection and executing a transaction. A corresponding event can record a stable error class such as `seat_conflict` or `storage_unavailable`. That label describes a category; it should not contain a seat identifier, email address or free-form exception message. Put a trace ID in a log when useful for correlation, subject to retention and access controls. A trace ID may be high cardinality, which is appropriate for identifying traces but generally inappropriate as a metric label.

Labels multiply time series. If a metric has 20 endpoint labels, 5 status classes and 4 deployment regions, their combination can yield up to 400 series before adding other dimensions. Adding a unique user or request identifier can make the number grow with traffic. This increases cost and can strain the monitoring system. Use bounded labels for aggregate metrics; use access-controlled logs or traces for individual investigation. Also avoid putting credentials, session tokens or full request bodies into telemetry by default.

## Percentiles and aggregation

Suppose that 99 requests complete in 50 milliseconds and one requires five seconds. The mean is roughly 99.5 ms, which hides the slow request. A percentile gives a distributional view, but its exact value depends on the definition and measurement method. Histograms approximate quantiles based on bucket boundaries and aggregation; a bucket layout that is too coarse around the SLO threshold can make the estimate unhelpful.

Averaging the p99 values of individual instances does not generally yield the fleet p99. Compatible histogram data may instead be aggregated, or a backend method suited to the underlying distribution may be used. The units, bucket compatibility, observation window and sample volume require examination. An instance with very little traffic can have an unstable p99, and a single aggregate can hide a broken minority region.

## Build an investigation from competing explanations

An increase in 99th-percentile request latency, accompanied by a stable mean database execution time, admits several explanations. One possibility is connection-pool waiting; another is runtime starvation from synchronous CPU work; another is one slow endpoint hidden inside a broad aggregate. Compare end-to-end latency with pool-wait distributions, active connections, CPU saturation, scheduler symptoms and per-endpoint outcomes over the same period. Inspect traces from affected requests, noting whether sampling could bias the view.

If pool waits rise while the database is fully utilized, increasing the number of connections may make contention worse rather than solve it. If pool waits are low but a worker is blocked by synchronous rendering, a database change is unlikely to address the main cause. These are hypotheses to test through controlled changes or further measurements. Correlation with a deployment is a useful lead, not proof that the deployment caused the incident.

## Alerts that support action

An alert should identify a condition requiring action and direct the responsible party to the relevant evidence. A high CPU graph may be informative, but a user-facing error-budget burn combined with diagnostic dashboards often better captures impact. Alert thresholds, windows and escalation policies should be tested against actual traffic and operational constraints. Avoid paging on every expected `seat_conflict` if conflicts are normal business outcomes; also avoid hiding an abnormal surge that indicates a bug.

Instrumentation can fail or be delayed. A telemetry pipeline with missing data needs an explicit no-data policy; treating absence as success can silence the very alert that should reveal an outage. Retain enough context to investigate while restricting access and retention according to the sensitivity of the data. The SLO and labels are part of the service contract with operators: document them and revise them when the product's definitions change.

## Analytical synthesis

A metric is informative only in relation to the population and interval from which it was derived. Traces can explain a particular path, while distributions indicate how widely a delay is experienced. An investigation should retain failures and rejected requests within the relevant population.

---

**[← Previous](17-schema-evolution.md) · [Index](README.md) · [Next →](19-performance-investigation.md)**
