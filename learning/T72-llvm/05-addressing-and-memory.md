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

[Course index](README.md)
