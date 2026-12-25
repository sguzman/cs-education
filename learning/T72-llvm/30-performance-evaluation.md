# 30 · Evaluating optimization performance

**Stage** — A · Advanced study

A transformation that reduces IR instruction count may increase runtime. Machine code can differ in instruction latency, memory traffic, register pressure and code size.

Start with a representative workload and a baseline compiled under the same conditions. Record the target processor, compiler version and optimization flags. Run repeated measurements and examine their variation.

Inspect generated machine code to understand how the transformation affects the backend. A simpler IR expression may already have been optimized by instruction selection, leaving no measurable benefit from an earlier pass.

Separate compilation time from execution time. A pass that improves runtime slightly may impose a substantial compilation cost. The appropriate tradeoff depends on how often the code is compiled and executed.

## Interpreting measurements

Suppose a pass reduces a function from ten IR instructions to eight. This is a structural observation. The backend may have lowered both versions to identical machine code already.

To study runtime, compile both versions with the same target and settings. Run the same workload repeatedly and retain the individual measurements. Examine variability, warm-up effects and the distribution rather than relying on one timing.

If the result differs, inspect machine code and relevant counters where available. Report compilation cost and code size as separate outcomes. A useful conclusion states which workloads improved, which regressed and what evidence supports the explanation.

## Separating a measurement from an explanation

Suppose two builds produce the same output but one appears faster in a single run. The observation is a starting point. Startup, background activity, temperature and frequency changes can all affect elapsed time.

A controlled comparison uses identical inputs and records repeated measurements for both builds. Interleaving runs can reduce the effect of gradual changes in machine state. Report the distribution and the number of runs alongside a central estimate. Preserve the raw data so another reader can inspect outliers.

Next compare generated machine code. If both versions produce identical instructions, a claimed runtime improvement needs another explanation. If the code differs, inspect memory accesses, branches and register spills. Hardware counters can help where available, although counters and sampling methods have their own limitations.

Compile time is a separate outcome. A more expensive optimization may be worthwhile for a long-running program and undesirable for an interactive JIT. The evaluation should state which cost matters for the intended deployment and how the measured workload represents it.

## A worked measurement design

Suppose a new pass reduces the runtime of a numerical kernel. One timing of 10 ms before and 9 ms after is insufficient to establish a stable improvement. The difference may reflect scheduling, cache state or changing processor frequency.

Use identical inputs and build settings for both versions. Record the compiler revision, target, CPU features and commands. Run enough repetitions to characterize variation, keeping individual observations. Interleave or randomize the order when practical so gradual machine-state changes do not systematically favor one version.

For each workload, report a central estimate and a measure of spread. Retain the number of observations. If the distributions overlap substantially, describe the uncertainty instead of presenting a precise speedup as settled.

## Separating causes

Inspect generated assembly. A smaller IR function may compile to identical machine code because the backend already performs the simplification. If machine code differs, examine instruction dependencies, memory accesses and spills. These observations support hypotheses about performance, which measurements can test.

Measure compilation time separately. An extra analysis may improve runtime while increasing compilation cost. Whether that tradeoff is worthwhile depends on how often the program is compiled and how long it runs.

A useful result describes the workload distribution. A pass that helps large loops and hurts small functions can have a misleading aggregate average. Report the cases separately and explain the limits of generalization.

## Interpreting a timing distribution

Consider an illustrative set of five elapsed times in milliseconds. A baseline produces 10.0, 10.3, 9.8, 10.1 and 10.2. A modified build produces 9.7, 10.4, 9.9, 10.0 and 10.2. The median changes from 10.1 to 10.0 ms. The difference is small relative to the observed spread. These few measurements do not justify a strong speedup claim.

The example is deliberately small. A real experiment should choose repetitions appropriate to the measurement noise and the effect of interest. Keep the raw observations, record the order of runs and distinguish warm-up from measured execution. If the workload is interactive, cold-start cost may be relevant in its own right.

## Controlling the comparison

Build the baseline and modified compiler from the same revision with the same configuration, except for the change under study. Compile identical inputs for the same target and CPU features. Preserve the generated binaries and record compiler flags.

Randomized or interleaved run order can reduce bias from gradual changes in temperature and background activity. It does not eliminate every source of variation. Inspect outliers and report exclusions with reasons.

For multiple workloads, show per-workload results before combining them. A geometric mean of positive ratios can summarize relative changes, but it can hide important regressions. State the ratio convention and the set of workloads included. Report compile time, runtime and code size separately when they answer different questions.

## Connecting numbers to mechanisms

A measured improvement does not establish its cause. Inspect assembly and relevant counters to see whether the proposed change reduced the expected work. Treat the explanation as a hypothesis when evidence remains incomplete. A pass that removes IR instructions may leave machine code unchanged.

## Separating measurements

Suppose a transformation reduces a function from twenty IR instructions to fifteen. That observation alone says little about runtime. The backend can already eliminate the removed operations, or the rewrite can lengthen a critical dependency chain.

Measure generated code size, compilation time and execution time separately. Use the same compiler build, target, flags and inputs for baseline and candidate. Record repeated runs and their spread. Alternate or randomize run order where feasible to reduce the effect of changing system conditions.

## Interpreting a result

A benchmark that completes in a few milliseconds may be dominated by process startup. A tight loop may be dominated by a dependency or cache behavior that is unusual in the real application. Choose inputs that represent the intended use and describe what the benchmark excludes.

If the observed difference is smaller than the variation between runs, report the result as inconclusive. Examine generated assembly and hardware counters where available to investigate a mechanism. A counter correlation alone does not establish causation.

[Course index](README.md)
