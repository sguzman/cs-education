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

## Computing dominance on a small graph

Let entry E branch to L and R. Both reach J, which branches to exit X. The dominators of E are just E. The dominators of L are E and L, and those of R are E and R. To reach J, execution can go through either arm. Neither arm is unavoidable. The dominators of J are therefore E and J. The dominators of X are E, J and X.

A standard iterative calculation starts with the entry's set containing itself and every other reachable block's set containing all reachable blocks. For each nonentry block, intersect the dominator sets of its predecessors, then add the block itself. Repeat until the sets stop changing.

For J, the intersection of the sets for L and R is E. Adding J gives the result above. On graphs with cycles, information can take several rounds to propagate. Efficient implementations use more specialized algorithms, but the intersection rule explains the property being computed.

## From sets to a dominator tree

The immediate dominator of a nonentry block is its closest strict dominator. In the example, E immediately dominates L, R and J. J immediately dominates X. Connecting these relationships produces a tree.

Now suppose a source variable is assigned in L and R, and used in X. The definitions meet at J. Because neither L nor R dominates J, a phi at J selects the incoming value. That phi's result dominates X and can be used there.

Renaming can be understood as a traversal of the dominator tree. Maintain a stack of current definitions for each source variable. Push a new definition when visiting an assignment. At a use, read the current top. At an outgoing edge, supply the current definition to any successor phi. When leaving a subtree, pop the definitions introduced within it.

This procedure explains why a source variable may have several SSA names even though it has one spelling. It also explains why phi operands are filled on edges rather than by choosing a single definition at the join.

## Computing dominance by hand

Consider a diamond with entry branching to left and right, both of which branch to join. Join then branches to exit. Entry dominates every reachable block. Left does not dominate join because the path through right bypasses it. Join dominates exit if every path to exit passes through join.

One iterative algorithm assigns each block a set of dominators. Initialize entry to itself and each other reachable block to the set of all reachable blocks. Repeatedly replace a nonentry block's set by the intersection of its predecessors' sets, plus the block itself. Stop when no set changes.

For join, the left predecessor has dominators {entry, left} and the right predecessor has {entry, right}. Their intersection is {entry}. Adding join gives {entry, join}. The immediate dominator of join is entry. The algorithm needs iteration on cyclic graphs because facts can travel around a back edge.

## From dominance to phi placement

A dominance frontier identifies points where a definition dominates a predecessor of a block but does not strictly dominate the block itself. In the diamond, join lies in the frontier of left. A definition of a source variable in left may therefore need a phi at join if the variable is live there.

Suppose entry initializes x to 0, left assigns 5 and right leaves x unchanged. At join, the incoming values are 5 from left and 0 from right. A phi represents that choice. Renaming walks the dominator tree with a stack of current definitions for each variable. On entering a block, it pushes new definitions, rewrites uses to the current stack top and supplies successor phi inputs. On leaving the block it pops the definitions introduced there.

Phi placement can itself introduce definitions that require additional frontier processing. Pruned SSA additionally uses liveness to avoid inserting phis for variables whose values cannot reach a use. LLVM's promotion implementation has its own efficient details, but the frontier construction explains why joins and loop headers require special treatment.

[Course index](README.md)
