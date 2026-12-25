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

[Course index](README.md)
