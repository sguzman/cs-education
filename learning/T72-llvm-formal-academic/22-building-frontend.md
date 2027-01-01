**[LLVM · Formal academic edition](README.md) / 22 · Building a small frontend / Entry 23 of 35**

**[← Previous](21-pass-manager.md) · [Index](README.md) · [Next →](23-jit-and-linking.md)**

---

# 22 · Building a small frontend

**Stage** — A · Advanced study

A small frontend may represent the constructs of its source language in a tree distinct from the LLVM representation. The syntax tree describes source constructs. A code generator visits those constructs and emits IR while maintaining an environment of bindings.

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

An emitter ordinarily maintains a current function, an insertion block and an environment of source bindings. Recursive generation can change the insertion block. In particular, a nested conditional may create its own merge block. The outer conditional must record the actual block from which the inner expression exits.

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

A conditional changes the control-flow state of the emitter, since the condition and alternatives occupy distinct blocks. Emit the condition in the current block, then branch to separate blocks for the two arms. Emit each arm and record the block where it finishes. If an arm falls through, branch from that final block to the merge.

The merge receives a phi with one value for each incoming edge. An arm that returns from the function does not contribute an edge to the merge. Nested expressions may create additional blocks, so the original arm's entry block is not necessarily its final predecessor.

## Separating errors

Resolve names and validate types before emitting IR where practical. A source-level error should identify the source span and explain the violated rule. A verifier failure after semantic checking points toward a compiler implementation defect. Keep a small interpreter for the language's defined semantics when comparing behavior, including integer overflow and evaluation order.

## Extending the expression compiler

Chapter 07's executable frontend handles straight-line arithmetic. Adding a conditional requires a representation for the condition and both arms, a type rule for the condition, and a control-flow-aware emitter. A parser alone cannot implement conditional evaluation.

Consider a source expression that calls one of two functions depending on a condition. The emitter should branch before emitting the calls into their respective blocks. If it emits both calls and selects between their results, both calls occur. That changes behavior whenever the unselected call has an observable effect.

## Builder state

An IR builder has an insertion point. When recursively emitting a nested conditional, the insertion point can move from the original branch block to an inner join. The outer conditional must use the block that actually reaches its join as the phi predecessor.

A useful emitter contract returns the generated value and records whether control flow still continues. A branch ending in a return has no outgoing edge to the join. It therefore contributes no incoming phi value. If neither branch continues, the enclosing expression cannot produce a value in a reachable join.

## Mutable locals and promotion

An implementation can allocate local slots in the entry block, initialize them with stores and emit loads for reads. This approach delegates much of SSA construction to promotion. It still needs a scope environment that maps each declaration to the correct slot.

A local whose address escapes to a call may remain in memory because the call can observe or modify it. Promotion is an optimization opportunity, not a language correctness requirement. The initial IR must already implement the source semantics when run without promotion.


## Lowering nested control flow

A frontend must track where it is currently emitting instructions. Consider a source expression with an outer conditional whose true arm contains another conditional. Each arm may create blocks of its own.

The outer true arm begins in outer.true. The inner conditional branches to inner.yes or inner.no, then joins at inner.join. The outer arm reaches outer.join from inner.join. The phi at outer.join therefore names inner.join as the predecessor for the true-arm result.

```llvm
define i32 @nested(i1 %a, i1 %b, i32 %x) {
entry:
  br i1 %a, label %outer.true, label %outer.false
outer.true:
  br i1 %b, label %inner.yes, label %inner.no
inner.yes:
  %up = add i32 %x, 1
  br label %inner.join
inner.no:
  %down = sub i32 %x, 1
  br label %inner.join
inner.join:
  %inner = phi i32 [ %up, %inner.yes ], [ %down, %inner.no ]
  br label %outer.join
outer.false:
  br label %outer.join
outer.join:
  %result = phi i32 [ %inner, %inner.join ], [ 0, %outer.false ]
  ret i32 %result
}
```

The incoming block for %inner is inner.join. Naming outer.true would be incorrect because that block does not branch to outer.join. A recursive emitter should record the builder's actual insertion block after emitting each arm.

## Terminating expressions

Some source constructs terminate the enclosing function rather than producing a value for a subsequent merge. An emitter must distinguish an arm that produces a value and continues from one that has already terminated. Adding another branch after a return would create malformed IR.

If one arm terminates, only the continuing arm contributes an edge to the join. If both terminate, there may be no reachable join at all. Represent this outcome explicitly in the emitter's return type or control state. A bare value pointer is insufficient to describe all these cases.

## Scope and type information

Keep a stack of lexical environments. A binding records the source type and its current representation, such as an SSA value or a slot. On entering a scope, push a frame. On leaving, pop it. Lookup proceeds from the innermost frame outward.

A type-checking pass can resolve names and validate branch result types before IR emission. For a conditional expression, the language must specify how the arm types are reconciled. A compiler might require identical types or insert an allowed conversion. LLVM's phi requires compatible incoming types, but the verifier cannot choose the source language's conversion policy.

## Testing the translation boundary

Compare the source interpreter and compiled function on inputs that exercise each branch, including nested branches and shadowed bindings. For effectful expressions, compare the order and number of effects as well as the result. A test that only checks the final integer can miss an extra call whose return value was discarded.

The runnable expression frontend in chapters 07 and 08 covers straight-line arithmetic. The nested example here shows the additional control-flow state needed to extend that design.


## Short-circuit evaluation

Consider a language in which logical and evaluates its right operand only when the left operand is true. If both operands call functions, the order and number of calls are part of the language's behavior.

```llvm
declare i1 @left()
declare i1 @right()

define i1 @both() {
entry:
  %a = call i1 @left()
  br i1 %a, label %evaluate, label %join
evaluate:
  %b = call i1 @right()
  br label %join
join:
  %result = phi i1 [ false, %entry ], [ %b, %evaluate ]
  ret i1 %result
}
```

When left returns false, control moves directly to join. The phi supplies false without calling right. When left returns true, the evaluate block calls right and its result reaches join.

A frontend that emits both calls in entry and then computes an LLVM and instruction would call right on both paths. The resulting IR could verify successfully while violating the source language's short-circuit rule.

The same lowering strategy extends to an expression on the right that creates its own blocks. After recursively emitting that expression, record the final continuing block and use it as the phi predecessor. If the expression terminates control flow, it contributes no edge to the join.

This example also illustrates a semantic boundary in testing. Comparing only the returned boolean can miss the extra call when right has an observable effect. A source interpreter and compiled execution can instead record the call sequence as well as the result.

## Analytical synthesis

The emitter must maintain both the current insertion point and the environment in which source names are interpreted. Nested conditionals make the distinction especially important, since recursive emission may change the block from which a value reaches a merge.

---

**[← Previous](21-pass-manager.md) · [Index](README.md) · [Next →](23-jit-and-linking.md)**
