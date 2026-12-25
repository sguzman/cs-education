# 17 · Dominance and SSA construction

**Stage** — A · Advanced study

SSA construction converts mutable variables into single-definition values. At a join, a phi can merge definitions from different paths. Dominance identifies which definitions are available at a use.

A dominance frontier marks places where a definition's dominance stops being exclusive. Classical SSA construction uses iterated dominance frontiers to determine where phi nodes may be needed, then renames definitions along the dominator tree.

For a diamond with assignments to x in both arms, the join needs a merged value if x is live there. If the value is never read after the join, a phi may be unnecessary. Liveness helps avoid such redundant merges.

LLVM frontends often emit eligible local allocations first and use promotion to construct SSA. This approach does not eliminate the need to understand address escape and the restrictions on promotion.

## Constructing a merge

Suppose entry branches to two blocks. The left block assigns 4 to a source variable and the right block assigns 8. Both reach a join that returns the variable.

```llvm
define i32 @choose(i1 %flag) {
entry:
  br i1 %flag, label %left, label %right
left:
  br label %join
right:
  br label %join
join:
  %x = phi i32 [ 4, %left ], [ 8, %right ]
  ret i32 %x
}
```

Neither arm dominates the join. The phi represents the two incoming definitions. If both arms assigned the same constant, a later simplification could replace the phi with that constant.

A dominator tree describes immediate dominance. SSA construction can use dominance frontiers to locate joins that need merges, then walk the tree to rename definitions and uses. Pruned SSA additionally considers whether a variable is live at the join. This prevents unnecessary phi nodes for values that are overwritten before use.

[Course index](README.md)
