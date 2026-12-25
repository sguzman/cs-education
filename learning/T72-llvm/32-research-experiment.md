# 32 · Designing a compiler experiment

**Stage** — Research

A compiler experiment should begin with a question narrow enough to answer. For example, a new transformation might reduce redundant arithmetic in a particular class of functions.

Define a baseline, an implementation and a set of workloads. Establish correctness checks before measuring performance. Record compiler revisions, target settings, inputs and the commands used to produce results.

Measure outcomes that match the question. Instruction counts can describe a transformation's effect on IR. Runtime measurements describe execution on a particular machine. Neither alone establishes the other.

Report negative results and limitations. A transformation may help one workload and hurt another. Explaining the conditions behind both outcomes is more informative than presenting a single average without context.

[Course index](README.md)
