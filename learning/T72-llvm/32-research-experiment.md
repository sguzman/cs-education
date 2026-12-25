# 32 · Designing a compiler experiment

**Stage** — Research

A compiler experiment should begin with a question narrow enough to answer. For example, a new transformation might reduce redundant arithmetic in a particular class of functions.

Define a baseline, an implementation and a set of workloads. Establish correctness checks before measuring performance. Record compiler revisions, target settings, inputs and the commands used to produce results.

Measure outcomes that match the question. Instruction counts can describe a transformation's effect on IR. Runtime measurements describe execution on a particular machine. Neither alone establishes the other.

Report negative results and limitations. A transformation may help one workload and hurt another. Explaining the conditions behind both outcomes is more informative than presenting a single average without context.

## An experiment with a falsifiable claim

Consider the hypothesis that a new local simplification reduces compilation time for generated expression trees. Establish a baseline compiler and a modified compiler using the same revision and build settings.

Generate trees with recorded sizes and seeds. Separate parsing time, IR construction time and optimization time. A reduction in one phase can be hidden by noise in another. Compare repeated runs and preserve raw measurements.

Check that both compilers produce equivalent results on the defined inputs used in the experiment. Record cases where the change increases runtime or memory use. A reproducible report includes the workload generator, commands, versions and limitations of the conclusion.

## Designing a reproducible comparison

Suppose the hypothesis is that a new local simplification reduces compilation time on generated expression trees. Define the baseline as a specific compiler revision and build the modified compiler from the same revision with only the proposed change.

Generate trees with recorded seeds and sizes. Keep the generator and resulting inputs. Measure parsing, IR construction and optimization separately. A change in total compilation time may otherwise be attributed to the wrong phase.

Run each configuration repeatedly on the same machine. Record the commands, target, compiler flags and relevant environment. Check that the generated programs preserve the intended results on the defined inputs used for the experiment. A faster compiler that changes program behavior does not satisfy the hypothesis.

Report results by input size and include regressions. If the change helps large trees and harms small ones, an aggregate average can conceal the tradeoff. Explain the range of workloads covered and preserve enough information for another reader to reproduce the comparison.

## A concrete experimental contract

Consider a proposed change that eliminates repeated arithmetic in expression trees. The hypothesis is that the change reduces optimization time for generated functions with repeated subexpressions. It does not imply that every program will compile faster.

Construct inputs with a recorded generator seed, tree depth and repetition rate. Include a control group with little repetition. Use the same compiler revision and target for baseline and modified builds, and record the precise change. Measure parsing, IR construction and optimization separately so a shift in one phase is not attributed to another.

Before interpreting timings, compare results on defined inputs. A transformation that improves timing while changing the required result fails the experiment's correctness condition. Record failures and unsupported cases rather than silently excluding them.

Repeat measurements and preserve raw data. Compare results by input size and repetition rate. If the change helps highly repetitive trees but increases time on ordinary inputs, report both outcomes. Include memory use and code size when they are relevant to the hypothesis.

A reproducible report contains the generator, seeds, tool versions, build instructions, commands and analysis procedure. Its conclusion should state the tested conditions and identify questions that remain open. A result on synthetic expression trees does not establish an improvement for all compiler workloads.

## Designing the comparison in detail

Suppose a proposed pass detects repeated arithmetic expressions in a function. The claim is that it reduces runtime on functions with many repeated expressions without excessive compilation cost. Define what counts as repetition, which operations are eligible and which semantic assumptions the pass uses.

The baseline uses the existing optimization pipeline. The modified configuration uses the same pipeline plus the new pass at a recorded position. Both builds use the same compiler revision and target settings. A change in pass order can alter the opportunity available to the new pass, so preserve the full pipeline description.

## Workload construction

A synthetic generator can vary expression depth, number of repeated subexpressions and function size. Record its seed and parameters. Include cases with little repetition to measure overhead when the pass finds no opportunities. Add representative real programs when available, because synthetic trees do not capture every control-flow or memory pattern.

Validate the intended behavior before measuring speed. Compare outputs on defined inputs and inspect the legality of the transformation. A bounded test can reveal a counterexample but cannot prove correctness for arbitrary programs.

## Reporting outcomes

Measure compilation time and execution time separately. Retain per-workload measurements and describe variability. If a pass helps one family and hurts another, report the tradeoff. Preserve commands, versions, generated inputs and analysis scripts so the result can be reproduced.

A conclusion should name the conditions under which the evidence supports the claim. A result on generated arithmetic functions does not establish a general improvement for all LLVM programs.

## Formulating a bounded experiment

A useful question is whether a specific transformation improves a defined workload under a fixed target configuration. State the baseline, candidate, measurement and expected mechanism before collecting results.

For example, a redundant arithmetic rewrite may reduce code size in a selected family of functions. Compare the unmodified compiler with the same revision plus the pass. Keep the optimization pipeline and target features fixed. Inspect the generated machine code to establish whether the rewrite survives later optimization.

## Recording the outcome

Record tool revisions, commands, input identities and raw measurements. Separate correctness failures from performance measurements. If the candidate produces incorrect output, its speed is not evidence of a successful optimization.

Summarize both improvements and regressions. Repeated measurements help characterize variability, while a held-out set of inputs can reveal overfitting to the development examples. A negative result can identify a limitation in the cost model or show that an existing pass already handles the pattern.

[Course index](README.md)
