# 19 · Alias analysis and memory effects

**Stage** — A · Advanced study

An optimizer often wants to move a load or reuse a previous value. It needs to know whether intervening writes can affect the loaded location.

If p and q may overlap, a store through q can invalidate a value previously loaded through p. If analysis establishes that the accessed byte ranges are disjoint, the optimizer may have more freedom. Access sizes matter because distinct starting addresses can still describe overlapping ranges.

Alias analysis answers questions about possible relationships between memory locations. Other analyses describe whether calls may read or write memory. A conservative answer may prevent an optimization while preserving correctness.

MemorySSA provides a representation of memory definitions, uses and joins for reasoning about memory dependencies. It is an analysis structure, separate from the SSA names in the original IR. Its precision depends on the analyses and operations involved.

## An overlapping access

Consider a load of four bytes starting at p, followed by a store of four bytes starting at q. If q equals p plus two bytes, the accesses overlap even though the pointers differ.

```mermaid
flowchart TD
  A["Load bytes p through p+3"] --> B["Store bytes p+2 through p+5"]
  B --> C["Second load may differ"]
```

The diagram assumes both accesses are valid. The exact numeric result depends on byte order and the stored value. The important fact is that the second load reads some bytes modified by the store.

An alias query therefore concerns memory locations and sizes. Proving that two pointer values are unequal is insufficient. Calls introduce another dimension because they may access memory through arguments or other reachable state. A conservative analysis retains the load when it cannot establish the required facts.

[Course index](README.md)
