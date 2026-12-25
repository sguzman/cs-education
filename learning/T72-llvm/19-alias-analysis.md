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

## Working through a load elimination

Consider this fragment within a function.

```llvm
%before = load i32, ptr %p, align 1
store i32 7, ptr %q, align 1
%after = load i32, ptr %p, align 1
```

Replacing after with before requires establishing that the store cannot change the bytes read through p. If p and q identify the same location, after is 7. If they partially overlap, the result can combine old and newly stored bytes. Only a suitable disjointness or value argument permits the replacement.

## Locations and sizes

Alias analysis reasons about locations that include an address and an access size. Imagine p points to byte 0 of an array and q to byte 4. Two four-byte accesses do not overlap. If q points to byte 2, the accesses overlap despite having different addresses.

A conservative analysis can return a possibility of aliasing when it cannot prove disjointness. The optimizer must then retain the load or use another justified strategy. Precision is useful because it enables more transformations, but soundness is essential because a false disjointness claim can produce wrong code.

## Calls and memory state

A call between the loads might modify the location even when no explicit store appears nearby. Function attributes and analysis results can describe memory effects. The optimizer must respect the exact scope of those descriptions.

MemorySSA represents memory definitions and uses in an analysis graph. A memory definition can represent an operation that may modify memory. A memory phi merges possible memory states at a control-flow join. Walking this graph with alias information can identify the relevant clobber for a load.

The graph is an aid to reasoning about memory, not a replacement for the original program's memory semantics. Volatile and atomic operations impose additional constraints that a simple ordinary-load example does not capture.

## Deriving the byte-level result

Assume little-endian storage and an aligned or explicitly byte-aligned access to a valid buffer. A four-byte load at offset zero reads bytes 0 through 3. A four-byte store at offset two changes bytes 2 through 5. The next load at offset zero reads two original bytes and two modified bytes.

For instance, if the initial bytes are 01 02 03 04 05 06 and the store writes the 32-bit value 0xAABBCCDD, the stored bytes are DD CC BB AA. The buffer becomes 01 02 DD CC BB AA. The four-byte load at offset zero now yields 0xCCDD0201.

This concrete result shows why comparing pointer values is insufficient. The starting addresses differ, but the accessed intervals overlap. An alias query must account for the size of each access.

## Interpreting conservative results

An analysis can establish that locations do not alias, must refer to the same location, or may overlap under the information available. A partial overlap can also be relevant. The precise result depends on the query and LLVM's analysis interfaces.

A transformation that needs disjointness should proceed only when it has established the required fact. A may-alias result represents uncertainty. It does not establish that the locations actually overlap in every execution.

Consider a call between two loads. Even if the call has no direct SSA dependency on the loaded value, it may modify the memory. Memory effect information can help rule out a clobber. If that information is unavailable, the optimizer must account for the possibility.

MemorySSA provides a graph for navigating potential memory dependencies. Alias analysis can refine the search for a relevant clobber. Neither mechanism removes the need to respect volatile and atomic semantics.

## Access sizes are part of the question

Two different starting addresses can still refer to overlapping bytes. A four-byte load at p overlaps a four-byte store at p + 2. A query about the pointer values alone cannot establish that these memory accesses are independent. LLVM alias queries use locations that include size information when available.

The usual answers distinguish no alias, may alias, partial alias and must alias. Must alias describes locations that begin at the same address under the query's conditions. May alias is a conservative answer and does not establish that overlap occurs at runtime.

## Walking a memory dependence

Consider a load from p, a store through q and a second load from p. If analysis proves the store cannot affect the first location, the second load may be replaceable by the first value. If the answer is may alias, the optimizer needs more information or must retain the load.

MemorySSA represents memory effects using a graph of memory definitions, uses and phis. A store can introduce a MemoryDef. A load can be represented as a MemoryUse. At a control-flow merge, a MemoryPhi combines reaching memory states. This representation organizes potential dependencies. Alias analysis can help a walker skip a definition that cannot clobber the queried location.

A call requires a summary of its effects. A function can read or write memory reachable through arguments, access other memory, or have effects described by its attributes. Incorrectly declaring a function's memory behavior can invalidate subsequent optimizations. The relevant question is whether the call can affect the specific location and ordering being analyzed.

[Course index](README.md)
