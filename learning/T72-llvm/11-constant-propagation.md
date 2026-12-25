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

[Course index](README.md)
