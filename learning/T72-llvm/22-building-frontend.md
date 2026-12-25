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

[Course index](README.md)
