**[LLVM · Formal academic edition](README.md) / 19 · Alias analysis and memory effects / Entry 20 of 35**

**[← Previous](18-poison-and-undefined-behavior.md) · [Index](README.md) · [Next →](20-loops-and-analysis.md)**

---

# 19 · Alias analysis and memory effects

**Stage** — A · Advanced study

The analysis of memory is complicated by the possibility that several pointers designate overlapping storage. An optimizer needs evidence about those accesses before moving a load, eliminating a store or reusing an earlier value.

## A load across a store

```llvm
define i32 @difference(ptr %p, ptr %q) {
entry:
  %before = load i32, ptr %p, align 4
  store i32 9, ptr %q, align 4
  %after = load i32, ptr %p, align 4
  %delta = sub i32 %after, %before
  ret i32 %delta
}
```

Assume valid aligned accesses to ordinary memory. If p and q refer to the same i32 object, the store changes the value read by the second load. If their accessed byte ranges are disjoint, the second load reads the same value as the first and the difference is zero. Distinct SSA pointer names alone establish neither case.

For a concrete same-object execution, let the initial value be 4. The first load reads 4, the store writes 9, the second load reads 9 and the result is 5. Replacing the second load with the first would incorrectly return zero.

## Querying locations

LLVM alias analysis considers memory locations in relation to access size and the available information about pointers. NoAlias establishes disjointness for the query. MustAlias indicates the same starting location. PartialAlias describes known overlap without identical starting locations. MayAlias is conservative when the available information cannot establish a stronger answer.

Access size matters. A four-byte load starting at offset zero overlaps a four-byte store starting at offset two. Different addresses can therefore overlap. A one-byte store at offset eight would be disjoint from that load when the offsets refer to the same valid object.

The query result is only part of a legality argument. Volatile operations have observable access requirements, and atomics have ordering rules. A pass must account for those semantics before deleting or moving operations.

## Calls and effects

A call may modify memory even when its result is unused. It may write through a pointer argument, access global state or interact with other observable resources. LLVM attributes can summarize relevant effects, but an incorrect summary can make an otherwise reasonable optimization unsound.

Consider a load from p, a call to update(q), and another load from p. If the call may write through q and p may alias q, the second load cannot generally be replaced by the first. If analysis establishes that the call cannot modify p's location, reuse may become legal, subject to the other access rules.

## MemorySSA

MemorySSA organizes potential memory dependencies into a graph. A MemoryDef represents an operation that may modify memory or impose relevant ordering. A MemoryUse represents a read-like access. A MemoryPhi merges incoming memory states at control-flow joins.

Imagine a store to p followed by a store to q and then a load from p. The memory graph can connect the load to the later store as a potential clobber. A walker can consult alias information to skip the store to q if it cannot affect p, then reach the earlier store. The memory graph organizes the search, while alias analysis supplies location-specific evidence.

MemorySSA is not a separate SSA value for every byte. A memory definition can affect many locations, and a potential clobber is not proof of an actual overlap. Transformations must update the representation or invalidate it when their changes require that.

## Limits of inference

The meaning of a noalias contract depends upon where and how it is attached. It is not a blanket assertion that every pointer in a function is distinct. Frontends must establish the contract before emitting it.

When an optimization fails to occur, inspect the actual accesses and call effects. A conservative result can be correct even if a particular execution happens to use disjoint objects. Improving precision requires evidence valid for all executions covered by the transformation.


## Following a potential clobber

Consider two stores followed by a load. All accesses in this example are valid, aligned, ordinary i32 accesses.

```llvm
define i32 @last(ptr %p, ptr %q) {
entry:
  store i32 4, ptr %p, align 4
  store i32 9, ptr %q, align 4
  %v = load i32, ptr %p, align 4
  ret i32 %v
}
```

If p and q designate the same i32, the result is 9. If the accessed ranges are disjoint, the result is 4. When overlap is possible, forwarding 4 unconditionally is unsound. If the ranges partially overlap, the resulting bytes depend on the target's byte order and the overlapping region.

A MemorySSA view can represent the first store as a memory definition, the second as another definition and the load as a use. A clobber query for the load asks which preceding definition may affect its location. If alias analysis proves the second store disjoint, a walker can skip it and reach the first store. Otherwise the second store remains a possible clobber.

The graph alone does not prove that a load can be replaced by a stored value. A forwarding transformation also needs compatible access sizes and types, the right reaching definition on every path and the relevant ordering rules. A store on only one arm of a branch cannot supply the value on the other arm.

## Conservatism in practice

An analysis can return MayAlias even when a particular run uses different allocations. The transformation must be correct for all inputs allowed by the function's contract. A conservative answer can prevent an optimization while remaining correct.

Suppose the function has a branch that stores through q only on one path. At the join, the memory state can merge the path with the store and the path without it. A query must account for both incoming states. If q cannot alias p, both paths can lead back to the same relevant store. If q may alias p, the paths can produce different values and a single unconditional replacement needs more evidence.

Pointer inequality is insufficient for arbitrary byte ranges. A four-byte access beginning at offset 0 overlaps a four-byte access beginning at offset 2. A proof must describe the locations and sizes actually accessed.

## Analytical synthesis

The safety of reusing a load depends upon the intervening operations and the locations they may affect. An inconclusive alias result leaves the possible dependence in place, even if the particular execution under observation happens to use distinct allocations.

---

**[← Previous](18-poison-and-undefined-behavior.md) · [Index](README.md) · [Next →](20-loops-and-analysis.md)**
