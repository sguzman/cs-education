**[Victorian reading edition](README.md) / 06 · Entry 7 of 26**

**[← Previous](05-data-correctness.md) · [Index](README.md) · [Next →](07-reproducibility.md)**

# 06 · Of delay, saturation and the evidence of measures

The average, that convenient historian of a multitude of requests, is apt to pass over in silence the longest and most instructive of their delays. The average may leave the longest and most troublesome waits almost invisible. A service's measurements must preserve enough of the distribution to reveal them.

## The measures and their boundaries

Latency is the time between two specified points. Throughput is completed work per unit of time, and error rate is the proportion classified as failures. Much depends upon the points at which the reckoning begins and ends, and upon the classification of the several outcomes. A query timer beginning after a connection is obtained excludes the wait for that connection.

Suppose nine requests take about 20 milliseconds each and one takes 400. The mean is about 58 milliseconds, while the median remains near 20. Neither figure does justice, by itself, to the experience of the person who waited 400 milliseconds. A p99 summarizes a high point in the observed distribution, but ten observations give little confidence about a stable tail. Record sample counts and windows with the percentile.

Averages of instance p99 values do not generally yield the fleet p99. Compatible histograms or another representation of the combined distribution are needed. Even a good aggregate can conceal a troubled endpoint or region.

## Following the delay

Suppose the median remains near 40 milliseconds while p99 grows from 120 to 900. These are illustrative figures. They suggest that some requests encounter an additional delay. A trace may divide a request into admission, connection acquisition, query execution and response handling. If acquisition grows while query execution remains steady, pool saturation becomes a plausible explanation.

The explanation must be tested against other evidence. Inspect active connections, queue age, database workload and the mix of requests. A change in the proportion of expensive operations can alter the overall percentile without changing any individual operation's speed.

## Limits and evidence

An unbounded queue can accept work faster than it completes it until memory or another resource is exhausted. A bounded queue makes overload visible and permits an explicit choice to reject or defer work. Increasing the connection pool may merely move the bottleneck into the database.

Metrics summarize a population, traces connect operations for a request, and logs record events with context. Correlation identifiers can connect these views. Credentials and unnecessary personal information should not be placed in logs. Record the hypothesis, the observation and the result of a change. A lower queue wait accompanied by higher database latency may reveal that the difficulty has moved.

## A worked reading of the tail

Take ten observations, nine at 20 milliseconds and one at 400. The sum is 580 milliseconds and the mean is 58. The median is 20. Under a nearest-rank convention the 99th percentile is the slowest observation, 400. With so few observations the estimate is unstable. A report should name the convention, window and count, and should avoid making a claim about a long-run tail from this small sample.

Now divide the requests between two instances. If one instance serves most of the traffic, giving both instance percentiles equal weight loses the population sizes and the shape within each distribution. Combine compatible histogram buckets before estimating a fleet percentile. The bucket boundaries determine the resolution, so a precise-looking number may still have considerable estimation error.

## A change that moves the queue

An increase in pool size may shorten the wait to acquire a connection while placing more simultaneous queries on the database. Compare acquisition time, query time, total request time and the database's own resource use before and after the change. If total latency worsens, the apparent improvement in one stage has merely displaced the contention.

Keep the offered load and request mix comparable. Record warmup, duration and failures alongside successful completions. A test which silently stops issuing requests as the service slows may make overload appear less severe than it would under independent arrivals.

## Authorities and related examples

- [OpenTelemetry's signal overview](https://opentelemetry.io/docs/concepts/signals/)
- [Google's handling overload chapter](https://sre.google/sre-book/handling-overload/)
- [Contemporary edition of this chapter](../T76-rust-backend/06-reliability.md)

---

**[← Previous](05-data-correctness.md) · [Index](README.md) · [Next →](07-reproducibility.md)**
