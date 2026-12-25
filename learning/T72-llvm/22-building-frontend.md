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

## Building an emitter around an explicit tree

A small frontend can represent expressions as a tagged tree. Each node has a kind and the information needed for that kind. A literal contains a value. A name contains a binding identifier. An addition contains two child expressions.

A recursive emitter returns an LLVM value for each expression. For a literal, it constructs a constant. For a name, it consults the current environment. For addition, it emits the two children and creates an add instruction in the current block. The source language determines the order in which the children are evaluated.

```text
emit(Add(left, right), environment, builder):
    a = emit(left, environment, builder)
    b = emit(right, environment, builder)
    return builder.add(a, b)
```

This pseudocode assumes type checking has established compatible operand types and that the language evaluates left before right. The builder carries the current insertion point. The returned value represents the result of this expression, not a mutable source variable.

## Conditional expressions

A conditional changes the emitter's control-flow state. Emit the condition in the current block, then branch to separate blocks for the two arms. Emit each arm and record the block where it finishes. If an arm falls through, branch from that final block to the merge.

The merge receives a phi with one value for each incoming edge. An arm that returns from the function does not contribute an edge to the merge. Nested expressions may create additional blocks, so the original arm's entry block is not necessarily its final predecessor.

## Separating errors

Resolve names and validate types before emitting IR where practical. A source-level error should identify the source span and explain the violated rule. A verifier failure after semantic checking points toward a compiler implementation defect. Keep a small interpreter for the language's defined semantics when comparing behavior, including integer overflow and evaluation order.

[Course index](README.md)
