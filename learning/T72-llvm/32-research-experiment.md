**[LLVM textbook](README.md) / 32 · Designing a compiler experiment / Entry 33 of 35**

**[← Previous](31-research-reading.md) · [Index](README.md) · [Next →](33-case-study.md)**

---

# 32 · Designing a compiler experiment

**Stage** — Research

A compiler experiment connects a specific hypothesis to evidence. The hypothesis should identify the transformation, the programs where it is expected to help and the mechanism responsible for the improvement.

## Define the intervention

Consider the add-zero pass in chapter 13. A bounded question is whether running it before a particular downstream pass changes that pass's workload or the final generated code. LLVM already simplifies additions by zero in common pipelines, so a speedup is not guaranteed. The experiment can reveal redundancy in the pipeline as well as a benefit.

Use the same compiler revision and target for both configurations. The baseline runs the original pipeline. The candidate inserts the new pass at a documented position. Record the precise pipeline strings and plugin revision.

## Choose observations

Inspect the input and output IR at the insertion point. Count matching additions removed, then inspect the final machine code. If the final code is identical, the experiment has found an intermediate representation change without evidence of a runtime change.

Measure compilation time separately from execution time. The extra pass itself consumes time. A later pass might become cheaper, or the total compilation cost might increase. Record code size and the number of transformed functions to interpret results.

## Construct the comparison

Use a small set of hand-written examples to confirm that the pass matches the intended pattern. Include functions with no matching addition and functions with multiple uses of the result. These examples establish coverage of the implementation's intended cases.

Use a separate workload for performance evaluation. Select it before examining results where possible. Record why the workload represents the intended use and which cases it excludes. Keep the source revisions and build flags fixed.

A practical record for each run includes the workload identifier, compiler revision, target, pipeline, elapsed compilation time, output size and correctness result. Execution measurements require an additional record of inputs and machine conditions.

## Interpret outcomes

If the candidate removes additions but the final machine code is unchanged, the experiment does not support a runtime improvement claim. It may still show an effect on compilation time. If runtime improves while compilation becomes slower, report both effects.

If a result differs across workloads, inspect the individual cases. The optimization may depend on pattern frequency or interact with a later pass. A follow-up experiment can isolate that mechanism by changing one relevant factor while preserving the original measurements.

## Preserve reproducibility

Retain the commands, raw measurements, input identifiers and generated artifacts needed to reconstruct the comparison. Record failures and inconclusive runs rather than silently removing them. Document any changes made after observing the initial results.

The conclusion should stay within the tested conditions. A result on one target and workload provides evidence for that setting. Broader claims require broader evidence.

---

**[← Previous](31-research-reading.md) · [Index](README.md) · [Next →](33-case-study.md)**
