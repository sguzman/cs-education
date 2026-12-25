**[LLVM textbook](README.md) / 27 · Regression testing in LLVM / Entry 28 of 35**

**[← Previous](26-abi-and-objects.md) · [Index](README.md) · [Next →](28-reduction-and-diagnosis.md)**

---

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

## Reading a regression test from start to finish

A regression test captures a behavior that should remain stable after a change. In LLVM, many tests are small IR files containing directives interpreted by the test runner. The directives describe a command and the properties to check in its output.

```llvm
; RUN: opt -S -passes=instcombine %s | FileCheck %s
; CHECK-LABEL: define i32 @add_zero(
; CHECK: ret i32 %x
define i32 @add_zero(i32 %x) {
entry:
  %sum = add i32 %x, 0
  ret i32 %sum
}
```

The test runner substitutes the input filename for `%s` in the RUN directive. The optimizer writes textual IR to standard output. FileCheck reads that output and searches for the patterns in the test file.

The label identifies the function of interest. The following check looks for the return of the original argument. This test captures the simplification without relying on the name of the removed instruction.

A positive check alone can be too weak. If the output still contains an unused addition, the return check may pass. A carefully scoped negative check can establish that the unwanted addition is absent before the return.

```llvm
; CHECK-LABEL: define i32 @add_zero(
; CHECK-NOT: add i32
; CHECK: ret i32 %x
```

The negative check applies between the surrounding positive matches. Its scope matters. A check that is intended to cover an entire function should account for the function's boundaries and any intervening matches.

## Protecting a legality condition

A transformation test should also capture cases where a rewrite is unavailable. For example, an addition by one cannot be replaced with its input. A test with a nonzero constant can ensure that a custom add-zero pass leaves the computation intact.

```llvm
; CHECK-LABEL: define i32 @add_one(
; CHECK: [[SUM:%.*]] = add i32 %x, 1
; CHECK: ret i32 [[SUM]]
define i32 @add_one(i32 %x) {
entry:
  %sum = add i32 %x, 1
  ret i32 %sum
}
```

Here the variable capture associates a matched SSA name with the return. The check tolerates renaming while requiring the same value to flow into the return. This example is intended for a pass that only removes additions by zero, so its expected output is narrower than the output of an arbitrary optimization pipeline.

## Choosing the right layer

An IR regression test is appropriate for an IR transformation. A target-specific code-generation issue may require running `llc` with an explicit target triple and checking machine output. A frontend diagnostic may require a source file and a compiler diagnostic verification facility.

Keep the smallest input that demonstrates the relevant behavior. Include the target data layout, attributes or flags only when they affect the property being tested. Omitting a necessary condition can make a test meaningless. Retaining unrelated details can make it brittle.

Textual checks protect particular output properties. They can catch a regression in the expected transformation, but they do not establish semantic correctness for all inputs. Combine them with a legality argument and, where appropriate, additional validation.

## A focused FileCheck test

A transformation test can embed checks in an LLVM IR file. For the add-zero pass in chapter 13, a test can require the returned value to be the original argument.

```llvm
; RUN: opt -load-pass-plugin %plugin -passes='function(remove-add-zero)' -S %s | FileCheck %s
; CHECK-LABEL: define i32 @identity(
; CHECK-SAME: i32 %x)
; CHECK-NEXT: entry:
; CHECK-NEXT: ret i32 %x
define i32 @identity(i32 %x) {
entry:
  %v = add i32 %x, 0
  ret i32 %v
}
```

The RUN line illustrates a lit test using a project-defined %plugin substitution. That substitution must be configured in the test suite. For a standalone invocation, replace it with the built plugin path. FileCheck matches patterns in order. CHECK-NEXT requires the next matching line to be immediately adjacent, which makes this example sensitive to formatting.

## Testing the boundary

A positive test shows that the intended rewrite occurs. A negative case with addition by a nonzero value checks that the matcher leaves an unrelated instruction alone. A second function can exercise multiple uses of the replaced result.

Keep checks focused on the property under test. Matching every line of an entire module makes harmless formatting and metadata changes unnecessarily disruptive. Structural checks complement semantic reasoning and do not prove the transformation correct.


## The pass fixture in the example project

The [regression fixture](examples/remove-add-zero/test.ll) contains three functions. The first checks the basic rewrite, the second checks replacement of multiple uses and the third checks that an unrelated addition remains intact.

```llvm
; RUN: opt -load-pass-plugin %plugin -passes='function(remove-add-zero),verify' -S %s | FileCheck %s

; CHECK-LABEL: define i32 @identity(
; CHECK-NOT: add i32
; CHECK: ret i32 %x
define i32 @identity(i32 %x) {
entry:
  %sum = add i32 %x, 0
  ret i32 %sum
}

; CHECK-LABEL: define i32 @two_uses(
; CHECK-NOT: add i32
; CHECK: %product = mul i32 %x, %x
; CHECK: ret i32 %product
define i32 @two_uses(i32 %x) {
entry:
  %sum = add i32 %x, 0
  %product = mul i32 %sum, %sum
  ret i32 %product
}

; CHECK-LABEL: define i32 @add_one(
; CHECK: %sum = add i32 %x, 1
; CHECK: ret i32 %sum
define i32 @add_one(i32 %x) {
entry:
  %sum = add i32 %x, 1
  ret i32 %sum
}
```

The RUN directive uses a project-defined %plugin substitution. For a standalone build, supply the actual plugin path. With Bash and the LLVM tools available, the equivalent invocation is

```sh
set -o pipefail
opt -load-pass-plugin "$PLUGIN" \
  -passes='function(remove-add-zero),verify' -S test.ll |
  FileCheck test.ll
```

Run this from the example project directory after setting PLUGIN to the built library's path. The command has not been executed with the plugin in this environment.

CHECK-LABEL separates the function regions. CHECK-NOT applies between the surrounding positive matches, so its scope is deliberately limited. The two-use case checks that both operands now refer to the original parameter. The final case protects against an overbroad matcher that would incorrectly remove addition by one.

A passing textual test would establish these output properties for these fixtures. It would not prove correctness for every integer width, flag combination or input. The pass's semantic argument and the verifier address additional obligations.

---

**[← Previous](26-abi-and-objects.md) · [Index](README.md) · [Next →](28-reduction-and-diagnosis.md)**
