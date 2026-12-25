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

[Course index](README.md)
