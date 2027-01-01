**[LLVM · Formal academic edition](README.md) / 27 · Regression testing in LLVM / Entry 28 of 35**

**[← Previous](26-abi-and-objects.md) · [Index](README.md) · [Next →](28-reduction-and-diagnosis.md)**

---

# 27 · Regression testing in LLVM

**Stage** — A · Advanced study

LLVM's regression infrastructure permits a small input to be run through a tool and its output examined for a particular property. The goal is to capture a specific property of a transformation or diagnostic.

A test can run an optimization on a small IR file and use FileCheck directives to describe the relevant output. Checks should focus on the behavior under test. Matching incidental temporary names or unrelated instructions can make a test fragile.

Positive checks establish that expected output appears. Negative checks can establish that an unwanted instruction is absent within a defined region. Their scope matters because a negative check between two matches does not automatically cover the entire file.

A regression test for an optimization should preserve the conditions that made the original case important. When legality depends on an overflow flag or an aliasing relationship, include that condition explicitly.

## How the test runner works

A RUN directive describes the command that the LLVM test runner executes. It substitutes the input filename for %s. The optimizer writes IR to standard output and FileCheck matches the specified patterns in order. CHECK-LABEL identifies a function region. CHECK-NOT excludes a pattern between surrounding positive matches, so the boundaries determine what it protects.

A positive check alone may pass even if an unwanted instruction remains. A negative check before the return can catch that case. Captures such as [[SUM:%.*]] can connect a definition to a later use while tolerating changes to temporary names.

## Choosing the right layer

An IR regression test is appropriate for an IR transformation, whilst a target-specific issue may require a code-generation test. A target-specific code-generation issue may require running `llc` with an explicit target triple and checking machine output. A frontend diagnostic may require a source file and a compiler diagnostic verification facility.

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

A positive test shows that the intended rewrite occurs, whilst a negative case establishes a limit upon the match. A negative case with addition by a nonzero value checks that the matcher leaves an unrelated instruction alone. A second function can exercise multiple uses of the replaced result.

Keep checks focused on the property under test. Matching every line of an entire module makes harmless formatting and metadata changes unnecessarily disruptive. Structural checks complement semantic reasoning and do not prove the transformation correct.


## The pass fixture in the example project

The [regression fixture](../T72-llvm/examples/remove-add-zero/test.ll) contains three functions. The first checks the basic rewrite, the second checks replacement of multiple uses and the third checks that an unrelated addition remains intact.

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

Run this from the example project directory after setting PLUGIN to the built library's path. The [CI run](https://github.com/sguzman/cs-education/actions/runs/51856405908) ran the equivalent invocation against the built plugin with LLVM 18.1.3.

CHECK-LABEL separates the function regions. CHECK-NOT applies between the surrounding positive matches, so its scope is deliberately limited. The two-use case checks that both operands now refer to the original parameter. The final case protects against an overbroad matcher that would incorrectly remove addition by one.

The CI test passed for these fixtures, establishing the checked output properties. It would not prove correctness for every integer width, flag combination or input. The pass's semantic argument and the verifier address additional obligations.

## Analytical synthesis

A focused test should distinguish the intended transformation from changes which merely happen to produce similar text. Positive and negative cases together describe the boundary of the rewrite, whilst structural verification checks the well-formedness of its result.

---

**[← Previous](26-abi-and-objects.md) · [Index](README.md) · [Next →](28-reduction-and-diagnosis.md)**
