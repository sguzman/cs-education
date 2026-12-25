# 27 · Regression testing in LLVM

**Stage** — A · Advanced study

LLVM's test infrastructure supports small regression tests that run tools and inspect their output. The goal is to capture a specific property of a transformation or diagnostic.

A test can run an optimization on a small IR file and use FileCheck directives to describe the relevant output. Checks should focus on the behavior under test. Matching incidental temporary names or unrelated instructions can make a test fragile.

Positive checks establish that expected output appears. Negative checks can establish that an unwanted instruction is absent within a defined region. Their scope matters because a negative check between two matches does not automatically cover the entire file.

A regression test for an optimization should preserve the conditions that made the original case important. When legality depends on an overflow flag or an aliasing relationship, include that condition explicitly.

[Course index](README.md)
