# 19 · Alias analysis and memory effects

**Stage** — A · Advanced study

An optimizer often wants to move a load or reuse a previous value. It needs to know whether intervening writes can affect the loaded location.

If p and q may overlap, a store through q can invalidate a value previously loaded through p. If analysis establishes that the accessed byte ranges are disjoint, the optimizer may have more freedom. Access sizes matter because distinct starting addresses can still describe overlapping ranges.

Alias analysis answers questions about possible relationships between memory locations. Other analyses describe whether calls may read or write memory. A conservative answer may prevent an optimization while preserving correctness.

MemorySSA provides a representation of memory definitions, uses and joins for reasoning about memory dependencies. It is an analysis structure, separate from the SSA names in the original IR. Its precision depends on the analyses and operations involved.

[Course index](README.md)
