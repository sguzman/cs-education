# 05 · Addressing and memory

**Stage** — C · Foundation

SSA names represent values, while memory contains mutable state. LLVM separates address calculation from memory access. The distinction lets a compiler compute an address without immediately reading the object at that address.

## Indexed addresses

The `getelementptr` instruction, often called GEP, calculates an address using a base pointer and type information.

```llvm
define i32 @element(ptr %base, i64 %index) {
entry:
  %address = getelementptr i32, ptr %base, i64 %index
  %value = load i32, ptr %address
  ret i32 %value
}
```

The index is scaled by the allocation size of the element type according to the data layout. The load performs the read. GEP itself does not load the element.

If the base points to the first element of a valid array of 32-bit integers, index 2 identifies the third element. The caller must provide a pointer and index for which the load is valid. Adding `inbounds` to a GEP introduces additional semantic constraints and should follow from a justified property of the program.

## Aliasing

Two pointers may identify overlapping storage. A store through one can affect a later load through the other. An optimizer needs evidence about overlap before replacing a load with an earlier value.

Memory operations also have alignment and ordering properties. Atomic and volatile accesses have specific rules that ordinary loads and stores do not provide. These properties become especially important when code interacts with concurrent threads or externally observable memory.

## Worked address calculation

Suppose an array begins at address 1000 and each element occupies four bytes on the target. An index of 3 gives an address of 1012. GEP computes this address from the base and the element size. A subsequent load reads the bytes at that address.

For a struct, field offsets can include padding. GEP uses the structure's layout to select a field. The calculation depends on the type supplied to GEP even though the pointer itself is opaque.

If a later store changes those bytes, a second load may produce a different value. Reusing the first load is legal only when the compiler can establish the relevant memory conditions.

## Following a pointer through a store

The following function makes the distinction between an address and its contents visible.

```llvm
define i32 @update_second(ptr %base) {
entry:
  %second = getelementptr i32, ptr %base, i64 1
  %old = load i32, ptr %second, align 4
  %new = add i32 %old, 5
  store i32 %new, ptr %second, align 4
  ret i32 %old
}
```

Assume base points to an aligned array containing 4, 10 and 20. GEP identifies the second element. The load reads 10, the addition computes 15, and the store changes the array to 4, 15 and 20. The return still produces 10 because it refers to the earlier SSA value.

The alignment annotation is a promise about the address. If the address is not aligned as claimed, the access can have undefined behavior. A frontend must derive alignment from the source language and address computation rather than copying a convenient number into every load.

## Tracking a memory update

```llvm
define i32 @update(ptr %base) {
entry:
  %p = getelementptr i32, ptr %base, i64 2
  %old = load i32, ptr %p, align 4
  %new = add i32 %old, 5
  store i32 %new, ptr %p, align 4
  ret i32 %old
}
```

Assume base points to a valid, four-byte-aligned array containing 2, 4 and 9. GEP computes the address of the third element. The load reads 9, the addition produces 14 and the store changes the third element. The function returns 9. A later read of the array observes 14 at that position in this single-threaded example.

The pointer value p remains unchanged throughout. SSA constrains the definitions of values, while the memory reached through the pointer can change. Replacing the return with new would change the function's behavior.

## Why the optimizer needs alias information

Suppose a second pointer q is introduced and a store through q occurs between the load and return. If q points to the same element, a fresh load through p observes the store. If q points to a disjoint element, the original value remains available. Different pointer values can also describe partially overlapping accesses.

A load-elimination pass must establish the relevant memory relationship. Without a proof of disjointness or another sufficient fact, it must account for the possible write. This is why memory optimization is more involved than replacing an arithmetic expression with an equal one.

[Course index](README.md)
