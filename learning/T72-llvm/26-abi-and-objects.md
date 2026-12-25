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

[Course index](README.md)
