**[LLVM · Formal academic edition](README.md) / 30 · Evaluating optimization performance / Entry 31 of 35**

**[← Previous](29-semantic-validation.md) · [Index](README.md) · [Next →](31-research-reading.md)**

---

# 30 · Performance evaluation

**Stage** — R · Research literacy

An assertion concerning the performance of an optimization requires a specified workload, comparison and measure. A pass can reduce instruction count while increasing compilation time or leaving execution time unchanged. Before collecting numbers, identify the workload, target, baseline pipeline and outcome. A useful claim says which of these changed and which remained fixed.

## Choose the quantity

Compiler throughput measures completed work per unit time, whilst compilation latency measures the elapsed time for one compilation.  Generated-program runtime measures execution of the output. Memory use can mean peak resident set size or allocation volume, which answer different questions. Record each quantity separately and state where its measurement begins and ends.

For a fixed workload, speedup is baseline time divided by candidate time. If a program takes 120 ms before a change and 100 ms afterward, the speedup is 1.2× and elapsed time falls by 16.7%. A 20% increase in throughput and a 16.7% decrease in time describe the same idealized comparison. Across workloads, report individual results as well as a summary. The geometric mean of positive speedup ratios gives each workload equal weight on a logarithmic scale. It does not predict total time for a workload mix unless the weighting matches that mix.

## Design a comparison

Hold the compiler revision, target, optimization flags, input and machine configuration fixed except for the intended change. Record whether caches are warm, whether linking is included and whether the process runs concurrently with other work. Randomize or alternate baseline and candidate order to reduce drift. Repeat across independent process launches when startup or machine state matters.

A paired experiment records a baseline and candidate observation close together. The ratio within each pair can help reveal drift, although pairing cannot remove all noise. Inspect the distribution, including outliers. Many iterations inside one process do not establish variation between machines or builds. Report the number of independent runs and avoid treating a small median difference as proof of a general improvement.

## Separate mechanism from outcome

Suppose that InstCombine removes an addition by zero. An IR comparison establishes that the transformation occurred. It cannot establish that a whole application runs faster. The backend may already eliminate the addition, and another bottleneck may dominate. To measure runtime, compile both variants to the same target, verify equivalent behavior, run representative inputs and measure the resulting executables under comparable conditions.

A compiler-time experiment has a different boundary. The [research experiment](32-research-experiment.md) times an LLVM pass pipeline on synthetic IR. Its result describes pass execution on that input and machine. The experiment records IR changes separately and makes no claim about application runtime.

## Interpret limitations

A microbenchmark is useful when it isolates a mechanism. A representative suite reveals whether that mechanism matters across programs. Keep unsuccessful cases in the report. Record target CPU settings, LLVM version, input construction and raw observations so another reader can repeat the comparison. When a result changes across machines or workloads, describe that dependence as part of the finding.

LLVM's [benchmarking guidance](https://llvm.org/docs/Benchmarking.html) discusses sources of noise and measurement discipline.

## Analytical synthesis

A change in IR may establish that a transformation occurred without establishing a gain in execution time. Compilation cost, workload variation and measurement conditions must be considered before a broader performance claim can be sustained.

---

**[← Previous](29-semantic-validation.md) · [Index](README.md) · [Next →](31-research-reading.md)**
