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

## A conditional expression

Consider a language expression that chooses between x plus one and x minus one. A frontend creates a condition block, two computation blocks and a merge block. The merge contains a phi whose incoming values correspond to the actual blocks that branch to it.

If a branch contains a nested conditional, its final block may differ from the block originally created for that branch. Recording the original block as the phi predecessor can produce invalid IR. The emitter must use the block that actually terminates with a branch to the merge.

For mutable locals, a stack slot offers a simple initial representation. Promotion can later replace eligible loads and stores with SSA values.

## Lowering a mutable binding

A frontend can maintain an environment mapping a source name to its storage location. A read emits a load. An assignment emits a store. This simple strategy leaves promotion to an optimization pass.

```llvm
define i32 @accumulate(i32 %x) {
entry:
  %slot = alloca i32
  store i32 %x, ptr %slot
  %old = load i32, ptr %slot
  %new = add i32 %old, 3
  store i32 %new, ptr %slot
  %result = load i32, ptr %slot
  ret i32 %result
}
```

For x equal to 5, the first store initializes the slot to 5. The load produces 5, the addition produces 8, and the second store updates the slot. The final load returns 8.

When the slot does not escape and its uses meet promotion requirements, a pass can replace this sequence with an addition and return. For branches, promotion may introduce phi nodes. The frontend's environment must still distinguish shadowed bindings, since two source variables with the same spelling can denote different slots.

## Lowering a conditional expression

Suppose a source language defines `if flag then a + 1 else a - 1` as an expression. Only the selected arm is evaluated. The frontend can create two blocks and a join.

```llvm
define i32 @adjust(i1 %flag, i32 %a) {
entry:
  br i1 %flag, label %up, label %down
up:
  %plus = add i32 %a, 1
  br label %join
down:
  %minus = sub i32 %a, 1
  br label %join
join:
  %value = phi i32 [ %plus, %up ], [ %minus, %down ]
  ret i32 %value
}
```

The emitter creates the branch, emits each arm and remembers its final block. The phi associates each result with the block that reaches the join. For a nested conditional, the final block can be a newly created inner join. Using the original arm's entry block as the predecessor would be incorrect.

## Binding mutable names

A straightforward frontend can allocate a stack slot for a mutable local, store its initial value and emit loads and stores on subsequent accesses. Eligible allocations can later be promoted to SSA. This approach simplifies initial lowering while preserving a clear source-level binding model.

The environment must also represent lexical scope. An inner declaration of a name shadows the outer binding. When leaving that scope, the emitter restores the outer environment. A valid IR function can still be wrong if it reads the wrong binding.

[Course index](README.md)
