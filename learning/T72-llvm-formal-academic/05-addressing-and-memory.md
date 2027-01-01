**[LLVM · Formal academic edition](README.md) / 05 · Addressing and memory / Entry 6 of 35**

**[← Previous](04-types-and-layout.md) · [Index](README.md) · [Next →](06-modules-and-functions.md)**

---

# 05 · Addressing and memory

**Stage** — C · Foundation

An SSA value retains its identity, whilst the contents of a memory location may undergo repeated alteration. LLVM makes this distinction visible through separate instructions for calculating an address, reading it and writing it. Understanding that separation is essential when reading optimized code or implementing a frontend.

## Address calculation

The getelementptr instruction, commonly abbreviated GEP, calculates a pointer from a base and a sequence of indices. It does not read memory. Its source element type tells LLVM how to interpret the indices.

```llvm
define i32 @element(ptr %base, i64 %index) {
entry:
  %address = getelementptr i32, ptr %base, i64 %index
  %value = load i32, ptr %address, align 4
  ret i32 %value
}
```

Assume the base points to the first element of an array, the index is valid and the address is four-byte aligned. On a target with a four-byte allocation size for i32, index 2 advances eight bytes. The load reads the four bytes at that address. The alignment is justified by the assumptions, not by GEP itself.

For structures, the first index steps through objects of the source type and the next index selects a field. Structure field indices must be constant integers. Array indices can be computed at run time.

```llvm
%Record = type { i8, i32 }

define i32 @field(ptr %records, i64 %index) {
entry:
  %p = getelementptr %Record, ptr %records, i64 %index, i32 1
  %v = load i32, ptr %p, align 4
  ret i32 %v
}
```

Under the layout from chapter 04, each record occupies eight bytes and the second field begins at offset four. The calculated address is the base plus index × 8 + 4. If the first index were zero, the expression would select a field of the first record. The initial index is needed because the base is a pointer to a record.

## Bounds and promises

An ordinary GEP may calculate an address outside the object, without thereby making an eventual load valid. That does not make an eventual load valid. An `inbounds` GEP imposes additional constraints on the pointer calculation and can produce poison when those constraints are violated. A pointer one past an array may be useful as an iteration sentinel, but it cannot be dereferenced as an element.

A frontend translating a checked array access can branch on the index before loading. If indices are signed, checking only that the index is less than the length admits negative values. An unsigned comparison can implement both bounds checks when the length and index representations satisfy the intended range assumptions.

## Reading and writing

A store changes memory and produces no SSA result. Consider two loads separated by a store.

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

If p and q refer to the same valid i32 object, the second load reads 9. If their accessed byte ranges are disjoint, the second load reads the same value as the first, assuming no other relevant changes. The distinction is called aliasing. Distinct pointer names do not establish disjointness. A compiler needs evidence about the underlying objects and access sizes before eliminating the second load.

The example uses ordinary memory accesses. Concurrent access has additional language and LLVM rules. Atomic instructions carry an ordering that constrains interactions with other atomic operations. Volatile accesses preserve certain observable accesses and are useful for cases such as some device interfaces. Volatile does not by itself provide interthread synchronization.

## Local variables and promotion

A frontend may represent a mutable local by means of an allocation in the entry block.

```llvm
define i32 @increment(i32 %x) {
entry:
  %slot = alloca i32, align 4
  store i32 %x, ptr %slot, align 4
  %old = load i32, ptr %slot, align 4
  %next = add i32 %old, 1
  store i32 %next, ptr %slot, align 4
  %result = load i32, ptr %slot, align 4
  ret i32 %result
}
```

The slot has storage for an i32 during the function invocation. When its address does not escape and its uses satisfy the promotion pass's requirements, LLVM can replace the loads and stores with SSA values. Here the result can be represented by a single addition. If the address is passed to a function that may retain or modify it, promotion becomes a different problem.

The distinction matters for language implementation. A mutable source variable does not require a mutable machine location throughout execution. Its storage may disappear after optimization. A source-level address that can be observed, on the other hand, introduces constraints that a compiler must preserve.

## Inspecting a transformation

Save the preceding function in `increment.ll` and use a compatible LLVM installation.

```sh
opt -passes='mem2reg' -S increment.ll -o promoted.ll
```

Inspect `promoted.ll` for the disappearance of the slot and its accesses. Promotion constructs SSA values where control flow requires them. Chapter 17 explains how dominance and merge points determine those values.

## Analytical synthesis

An address calculation establishes where an access would occur, without performing the access itself. The validity of a load or store depends upon the object and the applicable promises, matters which an address calculation alone cannot determine.

---

**[← Previous](04-types-and-layout.md) · [Index](README.md) · [Next →](06-modules-and-functions.md)**
