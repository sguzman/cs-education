**[LLVM textbook](README.md) / 32 · Designing a compiler experiment / Entry 33 of 35**

**[← Previous](31-research-reading.md) · [Index](README.md) · [Next →](33-case-study.md)**

---

# 32 · Designing a compiler experiment

**Stage** — Research

A compiler experiment begins with a question whose answer can be measured. The design must connect a change in the compiler to an observable outcome, while making it possible to distinguish that effect from other changes in the build or execution environment.

## A bounded example

Consider the add-zero pass in chapter 13. The pass removes scalar integer additions whose right operand is zero. A plausible question is whether inserting the pass before a downstream pipeline reduces total compilation time or changes generated code.

There is reason to expect little runtime improvement. LLVM's existing simplification passes can already remove such additions. The experiment should therefore measure whether the new pass duplicates existing work, changes the work done later or produces a different final result.

Define two configurations using the same LLVM revision and target. The baseline runs the chosen optimization pipeline. The candidate inserts the custom pass at a recorded position. Keep all other flags and input files fixed.

## Follow the intervention

Start with a small function containing the matching addition. Save IR before the custom pass, immediately after it and after the remaining pipeline. Inspect final assembly as well.

| Observation | Interpretation |
| --- | --- |
| Addition disappears immediately | The custom pass matched the example |
| Baseline later removes the same addition | The final difference may disappear |
| Final assembly is identical | No runtime advantage is established by this example |
| Final assembly differs | Investigate the change before attributing a timing difference |

These are possible outcomes, not measured results. For an actual experiment, retain the files and commands that produced each observation.

## Choose workloads

A synthetic collection can vary the frequency of additions by zero and the number of uses of their results. It makes the matcher's behavior easy to inspect. It may overrepresent exactly the pattern the pass was designed to remove.

A separate application workload should represent the intended deployment. Record its revision, build options and why it was selected. Keep a held-out set when tuning the pass so that the final evaluation does not merely measure the examples used during development.

Check correctness before timing. Structural verification catches malformed IR. Semantic reasoning or translation validation addresses whether the rewrite preserves required behavior. A fast incorrect compiler does not satisfy the experiment's objective.

## Measure and summarize

Measure compilation time and generated code size independently. If runtime is part of the hypothesis, run the generated program with fixed inputs and record the machine and operating conditions. Repeat measurements and preserve the raw observations.

For illustration only, suppose paired compilation times in milliseconds are

| Pair | Baseline | Candidate |
| --- | ---: | ---: |
| 1 | 100 | 103 |
| 2 | 102 | 104 |
| 3 | 99 | 102 |
| 4 | 101 | 103 |
| 5 | 100 | 103 |

The baseline median is 100 ms and the candidate median is 103 ms. The candidate median is 3 percent higher. These invented values illustrate the arithmetic, not a measured LLVM result. Five pairs provide limited evidence about variability, and systematic changes in machine load could affect the comparison.

Alternate or randomize run order where practical. Inspect per-workload results and report variation. If the difference is small relative to noise, describe the result as inconclusive. Avoid discarding slow runs without a documented reason.

## Reproduce and interpret

Record compiler and plugin revisions, target features, pipeline strings, commands and input identities. Preserve failed runs and their diagnostics. If a configuration changes during the study, keep the earlier measurements labeled with their original configuration.

A result can support different conclusions. Identical final code with higher compilation cost suggests the pass is redundant under the tested pipeline. A benefit limited to a particular workload suggests a narrower hypothesis for further study. An observed speedup warrants checking the generated code and the measurement conditions.

The conclusion should name the tested targets and workloads. Extending it to other architectures, applications or compiler versions requires new evidence.
---

**[← Previous](31-research-reading.md) · [Index](README.md) · [Next →](33-case-study.md)**
