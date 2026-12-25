**[LLVM textbook](README.md) / 26 · ABI and object emission / Entry 27 of 35**

**[← Previous](25-register-allocation.md) · [Index](README.md) · [Next →](27-regression-testing.md)**

---

# 26 · ABI and object emission

**Stage** — A · Advanced study

Code generation must produce a function that other compiled code can call. The target ABI defines details such as argument placement, stack alignment and preserved registers.

An IR signature alone does not settle every machine-level detail. Aggregates may be passed in registers or memory depending on their layout and the ABI. A frontend must lower interfaces in a way consistent with the surrounding toolchain.

Object emission records machine instructions and associated metadata in a target object format. External references may remain unresolved until linking. Relocations carry the information needed to patch or otherwise resolve those references.

When an interface fails, compare the caller and callee's target, calling convention and parameter attributes. A function can compute the right value internally and still fail because its caller supplies arguments in an incompatible form.

## Matching a caller and callee

A caller and callee must agree on the target ABI. For example, System V AMD64 and Windows x64 assign integer arguments differently. The same source signature can therefore require different machine-level interfaces.

An object file may contain a call whose destination is not yet resolved. The relocation tells the linker which symbol the call references and how to encode the reference. Position-independent code introduces additional addressing choices.

For an interoperability failure, inspect the target triple, calling convention, parameter attributes and generated assembly on both sides. Aggregate arguments deserve special attention because the ABI may classify their fields or pass them indirectly.

## A concrete ABI comparison

For ordinary integer arguments, System V AMD64 commonly passes the first arguments in registers such as RDI and RSI. Windows x64 uses a different convention, beginning with RCX and RDX. Both target x86-64 processors, but a caller compiled for one convention cannot assume the other convention's register assignments.

Consider a generated function that adds two 64-bit integers. The IR can describe two i64 parameters and an i64 result. The backend must additionally know which ABI applies. A mismatch can cause the function to read unrelated register contents even though the arithmetic instruction itself is correct.

Object files provide another boundary. A call to an external function may initially contain a placeholder and a relocation. The linker resolves the referenced symbol and adjusts the encoded reference according to the relocation kind. Position-independent code may use indirection through tables or other target mechanisms.

When diagnosing a mismatch, compare the target triples and calling conventions first. Then inspect caller and callee assembly, stack alignment and preserved registers. Finally inspect the symbol and relocation records. This separates a wrong interface from a symbol that was never resolved.

## Tracing an object-file reference

Suppose a function calls an external function named transform. The compiler can generate the caller before the linker knows the final address of transform. The object file contains a symbol reference and a relocation describing how to resolve it.

A relocation is more specific than a missing address. Its kind describes how the target encodes the reference and what calculation the linker must perform. A PC-relative call, for example, may encode a displacement relative to an instruction position. The linker must account for the target's encoding and range constraints.

On an ELF-based system, tools such as readelf and objdump can expose the symbol table and relocations. The exact output depends on the object format and target.

```sh
clang -c caller.c -o caller.o
readelf -s caller.o
readelf -r caller.o
objdump -dr caller.o
```

The symbol table can show an undefined external symbol. The relocation table identifies references that require resolution. Disassembly with relocation information connects a machine instruction to the referenced symbol.

## Calling conventions

For ordinary integer arguments, System V AMD64 and Windows x64 use different register conventions. A function compiled for one convention cannot be called using the other merely because both run on x86-64 hardware.

Aggregate arguments make the interface more involved. A platform ABI can classify a structure's fields and choose registers or an indirect representation. LLVM parameter attributes can communicate parts of this lowering. A frontend must follow the ABI used by the surrounding code.

When investigating an interface failure, compare the target triple, function declaration, parameter attributes and generated caller and callee. Check stack alignment and preserved registers. A successful link establishes symbol resolution; it does not establish that the caller and callee agree on their contract.

## Reading an ELF relocation

A caller can be compiled before the definition of an external function is available. The object file records a symbol reference and a relocation. The relocation kind tells the linker how to compute and encode the final reference. A relative call may require a displacement from the instruction to the target.

```sh
clang -c caller.c -o caller.o
readelf -s caller.o
readelf -r caller.o
objdump -dr caller.o
```

The symbol table can mark the called function as undefined in this object. That is normal for an external reference. The relocation table identifies where resolution is needed. Disassembly with relocations helps connect the reference to a particular instruction.

## Matching interfaces

Suppose a generated function takes two 64-bit integers and returns their sum. On System V AMD64, ordinary integer arguments begin in RDI and RSI. Windows x64 begins in RCX and RDX. The arithmetic can be correct while the function reads the wrong registers because the caller and callee use different conventions.

Structures require additional classification. Depending on the ABI and structure layout, fields may be passed in registers or through an indirect pointer. The frontend must lower the signature consistently with the platform's rules.

The target triple, data layout and calling convention are related but distinct. The triple identifies a target environment. Data layout specifies representation properties. The calling convention describes the interface for a call. Inspect all three when integrating generated code with a host.

## Following a symbol through an object

Compile a caller and a callee separately. The caller's object can contain an undefined symbol and a relocation for the call site. The callee's object supplies a definition. A linker uses the symbol and relocation information to connect them.

```sh
clang -c caller.c -o caller.o
clang -c callee.c -o callee.o
llvm-nm caller.o
llvm-readobj --symbols --relocations caller.o
clang caller.o callee.o -o program
```

These commands assume the source files and a compatible toolchain. On platforms with different object formats, symbol spelling and relocation details can differ. An undefined symbol in a relocatable object is normal when another object or library will supply it.

## ABI compatibility

A linker resolving a name does not prove that caller and callee agree on argument layout. For example, declaring an external function with an incompatible return type can cause one side to expect a register result while the other writes through a hidden result pointer. The program can link and still fail.

Aggregate classification is platform-specific. Consult the target ABI for structure layout, argument classification, return conventions and stack alignment. A source-level signature alone does not settle the machine interface.

---

**[← Previous](25-register-allocation.md) · [Index](README.md) · [Next →](27-regression-testing.md)**
