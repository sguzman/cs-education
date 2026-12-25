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

## Deriving SSA from a mutable variable

Consider a source variable x initialized to 0. A branch assigns 10 on one path and leaves x unchanged on the other. After the branch, the program returns x. The value at the join depends on which path ran.

```llvm
define i32 @conditional(i1 %flag) {
entry:
  br i1 %flag, label %change, label %join
change:
  br label %join
join:
  %x = phi i32 [ 0, %entry ], [ 10, %change ]
  ret i32 %x
}
```

The direct edge from entry supplies the initial value. The change block supplies the new value. The phi is necessary because neither incoming definition alone describes both paths. Constants can appear directly as incoming values.

## Dominance frontiers

A block D dominates a block U when every path from entry to U passes through D. A dominance frontier of D contains blocks at which D's dominance meets another incoming path. In a diamond, the join lies on the frontier of either arm.

SSA construction can begin with the blocks that assign a source variable. Place candidate phi instructions at their dominance frontiers. A newly placed phi is itself a definition, so its frontier can require another phi. Continue until no new placements are needed. Then traverse the dominator tree, maintaining the current definition of each variable and filling incoming operands along outgoing edges.

For a loop, the header can lie on its own dominance frontier. An initial definition reaches it from outside the loop, and a later definition reaches it along the back edge. This is why a loop header often contains phi instructions even when the source uses a single mutable counter.

Pruned SSA uses liveness information to avoid merges whose results are never needed. A variable overwritten immediately after a join does not need its previous value there. LLVM's promotion of eligible stack slots uses this general idea to recover value-oriented IR from memory-oriented frontend output.

## Boundaries of the construction

Dominance is a property of the graph, not a prediction of which path will be taken at runtime. A branch that appears unlikely still contributes an edge until it is legally removed. Unreachable blocks and exceptional control flow require special care in real implementations. After changing edges, update or invalidate the relevant analyses and verify phi operands against the new predecessors.

[Course index](README.md)
