**[LLVM textbook](README.md) / 30 · Evaluating optimization performance / Entry 31 of 35**

**[← Previous](29-semantic-validation.md) · [Index](README.md) · [Next →](31-research-reading.md)**

---

# 30 · Evaluating optimization performance

**Stage** — A · Advanced study

A compiler optimization has several possible costs and benefits. It may change execution time, code size, memory use and compilation time. A result in one dimension does not establish an improvement in the others.

## Establish the comparison

Suppose a pass rewrites a repeated arithmetic expression. Build two compilers from the same revision, with the candidate differing only in the enabled pass. Record the target triple, CPU features, optimization pipeline and command lines. Check correctness before comparing speed.

Inspect the emitted machine code. The baseline may already perform the same simplification in a later pass. In that case, a reduction in intermediate IR does not establish a change in executed instructions.

## Measuring execution

Choose inputs that represent the intended workload. A small hot loop can reveal a local dependency effect, while a full application can expose instruction-cache and allocation effects. Record the input sizes and distribution. Keep setup outside the timed region when measuring the computation itself, and ensure the result is used so the compiler cannot eliminate the work.

Repeat runs under comparable conditions. Record raw samples and the order of runs. Alternating baseline and candidate can reduce the influence of gradual temperature or background-load changes. On shared systems, variation can remain substantial.

For illustration, suppose five baseline runs take 100, 102, 99, 101 and 100 milliseconds. Candidate runs take 97, 99, 98, 100 and 98 milliseconds. The medians are 100 and 98 milliseconds. The ratio of baseline to candidate median is about 1.020, corresponding to a 2 percent reduction in median elapsed time. These numbers are hypothetical and do not establish statistical significance.

The ranges overlap. A small sample gives limited evidence about variation, and systematic differences in run conditions can dominate a small effect. Collect more appropriately paired measurements before making a strong claim.

## Aggregating workloads

A ratio is useful when benchmarks have different absolute durations. For each benchmark, divide baseline time by candidate time. Ratios above one indicate faster candidate execution. The geometric mean of positive ratios is a common summary because it treats reciprocal changes symmetrically.

For example, ratios of 2 and 0.5 have a geometric mean of 1. The arithmetic mean is 1.25 and can misleadingly suggest a net gain. Even the geometric mean hides the individual regression, so retain per-workload results.

## Investigating a mechanism

A rewrite that shortens a dependency chain can improve throughput when that chain limits execution. A rewrite that increases live values can instead cause spills. Inspect the target instructions and, where available, relevant hardware counters. Interpret counters in the context of the workload and processor.

Measure compilation time and output size separately. A costly analysis may improve runtime for a long-running application while being unsuitable for an interactive compiler. Report the tradeoff and the measurement conditions.


## Designing a measurement record

A useful run record identifies the compiler revision, target triple, CPU features, optimization pipeline, input revision and measurement unit. Record each repetition separately. Keep failures and timeouts in the record so that a missing result cannot silently become a favorable average.

For paired runs, compare baseline and candidate under similar conditions. If a background process slows both runs in one pair, the pair can still contain useful information. Alternating which configuration runs first reduces a systematic order effect. Pairing does not eliminate thermal or cache effects, so record the run order as well.

Suppose two workloads have baseline times of 100 ms and 1,000 ms, and candidate times of 90 ms and 1,050 ms. These are illustrative values. The first workload improves by 10 percent in elapsed time. The second becomes 5 percent slower. Summing times gives 1,100 ms against 1,140 ms, a slowdown for that particular combined workload.

The geometric mean of the speed ratios answers a different question. The ratios are 100/90 and 1000/1050. Their geometric mean is approximately 1.029. This equally weighted summary favors the candidate even though the total time increased. The difference comes from the weighting and the question being asked.

Report the individual results alongside any aggregate. Choose a weighting scheme that reflects the intended use and explain it. A compiler used in an interactive editor may care strongly about latency on small files, while an overnight build may be dominated by a few large compilation units.

---

**[← Previous](29-semantic-validation.md) · [Index](README.md) · [Next →](31-research-reading.md)**
