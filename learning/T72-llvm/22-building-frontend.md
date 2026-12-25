# 22 · Building a small frontend

**Stage** — A · Advanced study

A small compiler can separate its syntax tree from LLVM's representation. The syntax tree describes source constructs. A code generator visits those constructs and emits IR while maintaining an environment of bindings.

For a binary expression, emit the left and right operands in the order required by the source language. Check their types before selecting an operation. The resulting LLVM value can be returned to the visitor for use by the enclosing expression.

A conditional expression requires additional blocks and a merge. The emitter must record the actual predecessor of each incoming value. Nested conditionals can change that predecessor during recursive emission.

Keep semantic diagnostics attached to source locations. A malformed source program should produce a useful language-level diagnostic. Invalid IR after successful semantic checking normally indicates a compiler defect.

## Lowering a conditional

A frontend for an expression language can represent an if-expression using three new blocks after the condition. It emits a conditional branch, generates each arm and connects the resulting blocks to a merge.

```llvm
define i32 @absolute(i32 %x) {
entry:
  %negative = icmp slt i32 %x, 0
  br i1 %negative, label %neg, label %keep
neg:
  %n = sub i32 0, %x
  br label %merge
keep:
  br label %merge
merge:
  %r = phi i32 [ %n, %neg ], [ %x, %keep ]
  ret i32 %r
}
```

This function uses wrapping subtraction. For the minimum signed value, the result cannot represent the mathematical absolute value in the same signed width. A source language that traps or uses larger integers needs different lowering. The frontend's semantic rules determine the correct implementation.

## An expression language from source to IR

Consider a small language with integer literals, variables, addition and conditional expressions. Its semantics specify 32-bit wrapping arithmetic and evaluation of only the selected conditional arm. These choices determine the IR an emitter may produce.

The expression `if x < 0 then 0 - x else x` can lower to a branch and phi.

```llvm
define i32 @magnitude(i32 %x) {
entry:
  %negative = icmp slt i32 %x, 0
  br i1 %negative, label %neg, label %keep
neg:
  %n = sub i32 0, %x
  br label %merge
keep:
  br label %merge
merge:
  %result = phi i32 [ %n, %neg ], [ %x, %keep ]
  ret i32 %result
}
```

For x equal to -4, the negative arm computes 4. For x equal to 4, the keep arm supplies 4. The minimum signed value remains the same bit pattern after wrapping subtraction. A language that promises an unbounded mathematical absolute value would need a different representation.

## Emitter state

An emitter typically tracks a current function, a current insertion block and an environment of source bindings. Recursive generation can change the insertion block. In particular, a nested conditional may create its own merge block. The outer conditional must record the actual block from which the inner expression exits.

Keep type checking separate enough that the emitter receives resolved names and compatible types. If a source expression is invalid, report the source location before constructing malformed IR. Verify each generated function during development to catch structural defects close to their origin.

A reference interpreter for the same small language can serve as a behavioral comparison. Its arithmetic and evaluation order must match the language specification. A discrepancy is meaningful only when both implementations are given a defined input.

[Course index](README.md)
