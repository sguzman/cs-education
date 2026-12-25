**[LLVM textbook](README.md) / 26 · ABI and object emission / Entry 27 of 35**

**[← Previous](25-register-allocation.md) · [Index](README.md) · [Next →](27-regression-testing.md)**

---

# 26 · ABI and object emission

**Stage** — A · Advanced study

An application binary interface, or ABI, specifies how separately compiled components exchange values and control. It covers argument and return placement, register preservation, stack alignment and aspects of data representation. Object formats describe how code, data, symbols and relocation records are stored for linking.

## A call across two files

Consider a caller and a separately compiled helper.

```c
/* caller.c */
extern int transform(int);
int combine(int x) {
    return transform(x) + x;
}
```

```c
/* callee.c */
int transform(int x) {
    return x * 2;
}
```

On System V AMD64, the first ordinary integer argument is passed in the RDI register family and an int result is returned in EAX. The call to transform can overwrite caller-saved registers. Since combine needs x after the call, it must preserve x in a suitable location.

A compiler can use a callee-saved register and restore its original value before returning. It can also use a stack slot. The choice depends on the target and allocation decisions. The stack must satisfy the ABI's alignment rules at the call boundary.

Windows x64 begins ordinary integer arguments in RCX and RDX, while System V AMD64 begins in RDI and RSI. Both conventions run on x86-64 hardware. Agreement on the processor alone is insufficient for interoperability.

## Inspecting the object

On an ELF system with Clang and the indicated tools, compile the files independently.

```sh
clang -O2 -c caller.c -o caller.o
clang -O2 -c callee.c -o callee.o
readelf -s caller.o
readelf -r caller.o
objdump -dr caller.o
```

The symbol table may list transform as undefined in caller.o. That means the object refers to a definition supplied elsewhere. The relocation record identifies a location requiring resolution and the target-specific operation used to resolve it. Disassembly with relocations connects that record to an instruction.

A relocatable object can be useful before the final address is known. The linker assigns or resolves addresses according to its output format and linking rules. Shared libraries and position-independent code may introduce indirection through platform-specific structures.

## A displacement calculation

An x86 near relative call can encode a signed 32-bit displacement relative to the instruction following the call. Suppose that next instruction is at address 0x1005 and the chosen call target is at 0x1100. The displacement is 0x1100 − 0x1005 = 0xFB.

A relocation carries the information needed to compute the encoded reference. In ELF, the exact expression depends on the relocation kind and its addend. A reference through a procedure linkage table can use a different target from a direct symbol reference. The linker must also respect the displacement's representable range.

## Aggregate interfaces

A structure can be classified into register-sized pieces or passed indirectly, depending on the ABI and layout. A function returning a large structure may receive a hidden pointer to caller-provided storage. LLVM parameter attributes such as sret can express parts of this lowered interface.

Consider a caller compiled with a declaration returning an integer and a callee compiled to return a structure through a hidden pointer. A linker that resolves the symbol name may still leave the call incorrect. The two sides disagree about which registers contain which arguments.

## Diagnosing a mismatch

Compare target triples, data layouts, calling conventions and relevant parameter attributes. Inspect both sides of the call. Then inspect symbol and relocation records to determine whether the reference resolves to the intended definition.

The target triple identifies a target environment. Data layout governs representation properties such as sizes and alignments. Calling conventions govern the call interface. These properties interact, but none alone establishes the full ABI contract.

For a source-language interface, a frontend must also follow the platform's rules for aggregate classification and type conversion. The [LLVM language reference](https://llvm.org/docs/LangRef.html) describes IR attributes, while the target ABI specification determines the platform's calling rules.
---

**[← Previous](25-register-allocation.md) · [Index](README.md) · [Next →](27-regression-testing.md)**
