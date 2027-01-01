**[LLVM · Formal academic edition](README.md) / 26 · ABI and object emission / Entry 27 of 35**

**[← Previous](25-register-allocation.md) · [Index](README.md) · [Next →](27-regression-testing.md)**

---

# 26 · Application binary interfaces and object files

**Stage** — A · Advanced study

The distinction between the instruction set and the application binary interface is essential to cooperation between independently compiled components. An application binary interface (ABI) defines agreements that let independently compiled code cooperate. These include argument passing, return values, stack alignment, preserved registers, and the representation of externally visible objects. An object file carries code and data together with symbols and relocation records that a linker can use to connect separately compiled units.

## Follow an aggregate across a boundary

Consider this C interface on two 64-bit platforms.

```c
#include <stdint.h>

struct Pair {
    uint64_t first;
    uint64_t second;
};

struct Pair make_pair(uint64_t a, uint64_t b) {
    return (struct Pair){a, b};
}
```

Under the System V AMD64 ABI, this ordinary two-eightbyte integer aggregate is classified into two INTEGER components. The arguments arrive in RDI and RSI, and the result is returned in RAX and RDX. Under the Microsoft x64 ABI, this 16-byte aggregate is returned through caller-provided storage. The caller passes its address as a hidden first argument in RCX. The visible arguments move to RDX and R8, and the callee returns the storage address in RAX.

The source signature alone therefore does not tell you the machine signature. A frontend must apply the platform ABI before emitting LLVM IR. On the indirect-return path, LLVM IR commonly represents the return storage with a pointer parameter marked `sret`. The exact attributes and types depend on the frontend and target. The backend then implements the lowered calling convention.

| Interface | System V AMD64 | Microsoft x64 |
| --- | --- | --- |
| First visible argument | RDI | RDX |
| Second visible argument | RSI | R8 |
| Result | RAX and RDX | Memory addressed by RCX, address returned in RAX |

Classification depends on the aggregate's fields and layout. For example, a simple struct containing a double followed by a uint64_t can use SSE and INTEGER classes under System V AMD64. Its result can occupy XMM0 and RAX. Unaligned fields and C++ object semantics can change the decision. Consult the ABI for the actual target and source-language rules.

## What the object file leaves unresolved

Suppose that a call instruction begins at address 0x1000 and occupies five bytes. If its destination is 0x1100, the signed displacement relative to the next instruction is 0x1100 − 0x1005 = 0xFB. At compilation time the destination may be unknown. An object writer records a relocation so the linker can fill in the field once placement is known.

For ELF, relocation formulas depend on the relocation type. A PC-relative relocation may use S + A − P, where S is the symbol address, A the addend and P the relocation field address. The addend can account for the difference between P and the next instruction address. A PLT-relative relocation can instead refer to the procedure linkage table entry. The linker may also reject an out-of-range displacement or use a target-specific mechanism when available.

## Read the boundary

With a Clang toolchain, compile the example separately for the two targets and inspect both emitted IR and assembly. Cross-target compilation may require a target sysroot for system headers. A freestanding variant can use unsigned long long on these particular targets after checking its width.

```sh
clang -target x86_64-unknown-linux-gnu -O1 -S -emit-llvm pair.c -o sysv.ll
clang -target x86_64-pc-windows-msvc -O1 -S -emit-llvm pair.c -o win64.ll
clang -target x86_64-unknown-linux-gnu -O1 -c pair.c -o pair.o
llvm-readobj --symbols --relocations pair.o
```

A function returning only its two inputs may need no external relocation. Add a separate externally declared function and call it to observe a reference that the linker must resolve. Compare the symbol table with the relocation entries to distinguish a definition from a reference.

## Further reading

The [System V AMD64 ABI](https://gitlab.com/x86-psABIs/x86-64-ABI) specifies classification and relocations. Microsoft documents the [x64 calling convention](https://learn.microsoft.com/en-us/cpp/build/x64-calling-convention) and [software conventions](https://learn.microsoft.com/en-us/cpp/build/x64-software-conventions). LLVM's [language reference](https://llvm.org/docs/LangRef.html) defines the IR attributes.

## Analytical synthesis

The representation of an aggregate and the placement of its arguments depend upon the applicable ABI. Relocations defer the resolution of certain addresses until linking, when the final placement of the relevant symbols is known.

---

**[← Previous](25-register-allocation.md) · [Index](README.md) · [Next →](27-regression-testing.md)**
