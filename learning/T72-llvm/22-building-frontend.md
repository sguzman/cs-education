# 22 · Building a small frontend

**Stage** — A · Advanced study

A small compiler can separate its syntax tree from LLVM's representation. The syntax tree describes source constructs. A code generator visits those constructs and emits IR while maintaining an environment of bindings.

For a binary expression, emit the left and right operands in the order required by the source language. Check their types before selecting an operation. The resulting LLVM value can be returned to the visitor for use by the enclosing expression.

A conditional expression requires additional blocks and a merge. The emitter must record the actual predecessor of each incoming value. Nested conditionals can change that predecessor during recursive emission.

Keep semantic diagnostics attached to source locations. A malformed source program should produce a useful language-level diagnostic. Invalid IR after successful semantic checking normally indicates a compiler defect.

[Course index](README.md)
