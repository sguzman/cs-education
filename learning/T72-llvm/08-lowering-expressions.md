# 08 · Lowering expressions and variables

**Stage** — C · Foundation

Lowering translates a source construct into simpler operations. For an expression tree, a natural implementation recursively lowers each child and then emits the operation that combines their values.

```llvm
define i32 @square_plus(i32 %x, i32 %y) {
entry:
  %square = mul i32 %x, %x
  %result = add i32 %square, %y
  ret i32 %result
}
```

The frontend first obtains the value for x. It emits a multiplication and then adds y. The result of each emitted instruction can be returned to the caller of the code-generation routine as an IR value.

## Environments

A symbol environment associates source names with their meanings. In a simple immutable language, a name may map directly to an SSA value. In a language with mutable locals, the frontend can initially map the name to a stack slot and emit loads and stores.

Nested scopes require a way to shadow names. An inner declaration can hide an outer declaration without changing the outer binding. A stack of environments is one implementation. Entering a scope pushes a frame and leaving it restores the previous frame.

## Control flow and expression results

An expression that contains a conditional needs more than a single instruction. The emitter creates blocks for the branches and arranges a join. If the expression returns a value, a phi can merge the results from the actual predecessor blocks. Nested conditionals can change which blocks reach the join, so the emitter must track the final block of each branch.

[Course index](README.md)
