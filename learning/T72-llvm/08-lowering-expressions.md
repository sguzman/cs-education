# 08 · Lowering expressions and variables

**Stage** — C · Foundation

Lowering converts a representation convenient for understanding source programs into one convenient for analysis and execution. In the [expression compiler](examples/expression.py), the parser produces a tree and the emitter produces LLVM instructions. The emitter's central operation returns the name or literal representing the value of each subtree.

## Recursive emission

Consider `x + 3 * y`. The tree's root is addition. To emit it, first obtain the left operand, then emit the right subtree. A name such as x already has an IR representation, `%x`. The multiplication needs a new instruction. Its result becomes the right operand of the addition.

```llvm
define i64 @expression(i64 %x, i64 %y) {
entry:
  %v0 = mul i64 3, %y
  %v1 = add i64 %x, %v0
  ret i64 %v1
}
```

The implementation maintains a counter to generate distinct local names. Emitting an instruction appends it to the current block and returns its name. A literal needs no instruction. A variable reference needs no instruction when the variable already denotes an SSA value.

For `(x + y) * (x - y)`, the emitter generates two independent results before multiplying them. Their order follows the traversal. For this language, the arithmetic operations have no side effects and wrap on overflow. A language with trapping arithmetic or effectful calls would require additional reasoning about evaluation order.

## The environment

A compiler maintains an environment mapping source names to bindings. A binding can contain a type, a declaration location and a representation. For an immutable local, the representation may be an SSA value. For a mutable local, an initial implementation can use a stack allocation.

Suppose a source program declares x, changes x, and then reads it. The frontend can emit a store for the initial value, a load to obtain the old value, an addition, a store for the new value and a final load. The local's source-level name remains stable while its contents change.

```llvm
define i32 @increment(i32 %initial) {
entry:
  %slot = alloca i32, align 4
  store i32 %initial, ptr %slot, align 4
  %old = load i32, ptr %slot, align 4
  %next = add i32 %old, 1
  store i32 %next, ptr %slot, align 4
  %result = load i32, ptr %slot, align 4
  ret i32 %result
}
```

For a promotable local, the memory-to-register pass can replace this sequence with the addition and return. Entry-block allocations used only in suitable loads and stores are a common frontend strategy. Escaping addresses and other uses can prevent direct promotion.

## Scope and shadowing

A nested scope introduces a new binding that can hide an outer one. An implementation can keep a stack of maps. Name lookup starts at the innermost map and proceeds outward. On leaving the scope, the compiler removes its map.

For example, an outer x might refer to `%a` while an inner x refers to `%b`. After the inner scope ends, a reference to x must again resolve to `%a`. Mutating the outer map when introducing the inner binding would lose that information. The emitted IR could still verify while computing the wrong result.

## Conditional values

A conditional expression can require control flow. Imagine a language expression that returns x + 1 when a condition is true and x − 1 otherwise.

```llvm
define i32 @adjust(i1 %condition, i32 %x) {
entry:
  br i1 %condition, label %yes, label %no
yes:
  %up = add i32 %x, 1
  br label %join
no:
  %down = sub i32 %x, 1
  br label %join
join:
  %result = phi i32 [ %up, %yes ], [ %down, %no ]
  ret i32 %result
}
```

The phi chooses the value associated with the edge that entered the join block. If a branch itself contains a conditional, its final predecessor may be a newly created block. The emitter must record the actual block that branches to the join. It must also avoid adding a branch after a terminator when a branch already returned.

A select can represent some conditional values without branching, but the instructions producing its operands may execute before the select. If one side performs an observable action, evaluating both sides can violate source semantics.

## Verification and limits

The LLVM verifier checks structural properties such as type consistency and phi predecessors. It cannot determine whether a source name resolved to the intended binding. A useful implementation keeps source-level semantic checks separate from IR construction and preserves source locations for diagnostics.

The runnable example writes textual IR to standard output. Real frontends often use LLVM's APIs and an IR builder to manage types, insertion points and instruction construction. The same invariants still apply. Every block needs a terminator, and each SSA use must be dominated by its definition.

[Course index](README.md)
