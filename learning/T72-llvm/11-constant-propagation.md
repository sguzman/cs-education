# 11 · Constants and dead code

**Stage** — B · Independent application

A compiler can simplify a computation when it knows enough about the values involved. Constant folding evaluates an operation whose operands are known constants. Propagation makes the resulting fact available to other instructions.

```llvm
define i32 @constant_example() {
entry:
  %a = add i32 4, 5
  %b = mul i32 %a, 3
  ret i32 %b
}
```

The addition yields 9, and the multiplication yields 27. The return can therefore use the constant 27 directly. Once the intermediate instructions have no uses and no observable effects, they can be removed.

## Reachability

A constant branch condition can make a block unreachable. Removing that block may require updating phi inputs in its successors. This is a graph transformation as well as a simplification of arithmetic.

## Effects and dead values

An unused result does not establish that the instruction is removable. A call may write memory or perform another observable action. A volatile load has observable requirements. Dead-code elimination must account for effects and the semantics of the instruction.

The distinction is easiest to see by comparing an unused addition with an unused call. The addition has no ordinary side effects. The call may modify state even when its return value is ignored.

## Folding across a branch

Suppose a comparison tests whether the constant 4 is greater than 2. Its result is true. Replacing the conditional branch with an unconditional branch makes the other successor unreachable from that point.

If the removed block previously reached a join, the join's phi entries must be updated. A value with one remaining incoming edge may then be replaced with that incoming value where legal.

Constant folding thus creates opportunities for graph simplification. The final result may be a direct return even though the original function contained several blocks.

## A complete constant example

```llvm
define i32 @folded() {
entry:
  %x = add i32 4, 5
  %condition = icmp sgt i32 %x, 6
  br i1 %condition, label %yes, label %no
yes:
  ret i32 %x
no:
  ret i32 0
}
```

The addition yields 9. Substituting 9 into the comparison gives true. The branch therefore always enters yes, and no becomes unreachable. The function can return 9 directly.

The reasoning proceeds through three distinct facts. The operands are constants. The comparison has a fixed result. The other block cannot be reached from entry. Each fact enables a different kind of simplification.

If the addition were replaced by a call with unknown effects, the same reasoning would not justify removing the call. Even a known return value does not imply that evaluating the call has no observable effect.

## Propagating a constant through control flow

```llvm
define i32 @fold() {
entry:
  %a = add i32 4, 5
  %test = icmp sgt i32 %a, 6
  br i1 %test, label %yes, label %no
yes:
  ret i32 %a
no:
  ret i32 0
}
```

The addition folds to 9. Substituting 9 into the comparison gives true. The conditional branch can become an unconditional branch to yes. Once no is unreachable, its return can be removed. The remaining function can return 9 directly.

In a larger function, a removed edge may supply an operand to a phi. The transformation must remove the corresponding incoming entry and simplify the phi where appropriate. The control-flow graph and value graph must stay consistent.

An unused instruction can be removed only when its effects permit removal. An unused call can still write memory or otherwise affect observable behavior. A volatile access has additional constraints. Dead-code reasoning therefore considers effects as well as use counts.

[Course index](README.md)
