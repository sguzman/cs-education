**[Victorian reading edition](README.md) / 18 · Entry 19 of 26**

**[← Previous](17-schema-evolution.md) · [Index](README.md) · [Next →](19-performance-investigation.md)**

# 18 · Of observability and the measures of service

One might furnish a chamber with a great number of clocks and yet remain ignorant of the hour at which a particular traveller arrived. A room full of clocks will not tell him which train was late unless he knows where each clock stands and what interval it measures. So it is with telemetry. Begin with the question that an operator must answer, and give each observation a defined meaning.

## Define the service objective

For the reservation endpoint, let an eligible request be one admitted to the specified public operation under the stated measurement rules. Define success and the interval from the chosen entry point to the completion of the response. If the objective is that 99 percent of eligible requests succeed within 500 milliseconds over 28 days, a fast error does not count as a success. Decide explicitly how rejected requests, cancellations and timeouts enter the calculation. Excluding a whole class of failures can make a troubled service appear well.

With 100,000 eligible requests, the allowance is 1,000 unsuccessful or late requests under this definition. If 700 have already consumed the allowance, 300 remain for the window. A rolling window changes as old observations leave it. A short period with no requests supplies no evidence of good service and must be represented as no data.

## Three instruments

A counter records accumulated events, such as completed requests by outcome. A gauge describes a value at a moment, such as the number of occupied pool connections. A histogram records a distribution of observations, from which one may estimate percentiles and calculate proportions below a threshold. Account for process restarts when deriving rates from counters. Choose histogram boundaries useful near the objective and check the precision of any estimated percentile.

A log records a particular event with context. A trace connects spans belonging to a request, making it possible to distinguish admission wait, pool acquisition, query execution and response construction. Sampling may omit the very request one wishes to inspect. The absence of a trace is therefore insufficient testimony that no request occurred. Correlate records through a suitably scoped identifier and avoid recording credentials or unnecessary personal data.

## The cost of detail

A label creates a separate time series for every combination of its values. Twenty routes, five outcomes and four regions can yield 400 combinations before any other labels are added. A reservation identifier or raw URL can multiply this number without a useful bound. Put high-cardinality investigation details in appropriately controlled logs or traces, and use normalized route names in metrics. Establish retention and access rules for each signal.

## Read the distribution

Suppose 99 requests take 50 milliseconds each and one takes 5 seconds. The mean is 99.5 milliseconds. That average gives little sense of the experience of the unlucky caller. Examine the proportion meeting the objective and the distribution of the slower requests. State the percentile convention and the number of observations. A percentile calculated for each server cannot generally be averaged to obtain the fleet percentile. Aggregate compatible histogram counts first, or use another method that preserves the distribution.

## An inquiry into a slow afternoon

If latency rises while mean query time remains steady, consider pool exhaustion, admission delay, a change in request mix or a remote call made while holding a connection. Compare stage durations for representative slow traces with those from a healthy period. Examine pool occupancy and waiting time, then check whether a release or traffic change coincides with the shift. A coincidence may suggest the explanation. A controlled comparison, or a rollback under suitable conditions, can furnish stronger evidence.

An alert ought to name the objective at risk, the responsible service and the first useful investigation. Consider both short and sustained burn rates where traffic warrants them. Handle missing telemetry separately, for a silent exporter and an idle service can otherwise look alike. Review alerts after incidents and remove those for which no practical action can be named.

## A specimen inquiry

An operator observes a rise in the fraction of late reservations. First establish that the measurement still covers the same entry and exit points. A change in instrumentation can resemble a change in the service. Next separate the observations by bounded outcome and route, and compare the distribution of pool wait with that of query execution. A rise in pool wait suggests investigating connection ownership and the workload occupying the pool.

Examine a small set of traces from the affected interval and compare them with a healthy one. Seek evidence against the leading explanation as well as for it. If the pool is not occupied when the waits occur, inspect the measurement and scheduling boundaries. Record the time window, population and uncertainty in the incident account. Where traffic is absent, distinguish an idle service from a failed exporter by a separate health signal.

## Authorities and related examples

- [OpenTelemetry's observability primer](https://opentelemetry.io/docs/concepts/observability-primer/)
- [Contemporary edition of this chapter](../T76-rust-backend/18-observability.md)

---

**[← Previous](17-schema-evolution.md) · [Index](README.md) · [Next →](19-performance-investigation.md)**
