# 17 · Dominance and SSA construction

**Stage** — A · Advanced study

SSA construction converts mutable variables into single-definition values. At a join, a phi can merge definitions from different paths. Dominance identifies which definitions are available at a use.

A dominance frontier marks places where a definition's dominance stops being exclusive. Classical SSA construction uses iterated dominance frontiers to determine where phi nodes may be needed, then renames definitions along the dominator tree.

For a diamond with assignments to x in both arms, the join needs a merged value if x is live there. If the value is never read after the join, a phi may be unnecessary. Liveness helps avoid such redundant merges.

LLVM frontends often emit eligible local allocations first and use promotion to construct SSA. This approach does not eliminate the need to understand address escape and the restrictions on promotion.

[Course index](README.md)
