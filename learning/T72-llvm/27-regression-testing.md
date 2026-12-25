# 27 · Regression testing in LLVM

**Stage** — A · Advanced study

LLVM's test infrastructure supports small regression tests that run tools and inspect their output. The goal is to capture a specific property of a transformation or diagnostic.

A test can run an optimization on a small IR file and use FileCheck directives to describe the relevant output. Checks should focus on the behavior under test. Matching incidental temporary names or unrelated instructions can make a test fragile.

Positive checks establish that expected output appears. Negative checks can establish that an unwanted instruction is absent within a defined region. Their scope matters because a negative check between two matches does not automatically cover the entire file.

A regression test for an optimization should preserve the conditions that made the original case important. When legality depends on an overflow flag or an aliasing relationship, include that condition explicitly.

## A focused FileCheck test

A small transformation can be tested by running a pass on an IR file and checking the resulting text.

```llvm
; RUN: opt -S -passes=instcombine %s | FileCheck %s
; CHECK-LABEL: define i32 @identity(
; CHECK: ret i32 %x
define i32 @identity(i32 %x) {
entry:
  %a = add i32 %x, 0
  ret i32 %a
}
```

The label limits the relevant region to the named function. The return check captures the intended simplification. Such a test guards an output property. It does not prove every transformation performed by the pass is correct.

A separate case can preserve a condition under which a rewrite must not occur. Tests of that kind are particularly useful for overflow flags and memory effects.

[Course index](README.md)
