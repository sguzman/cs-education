# 23 · Linking and JIT compilation

**Stage** — A · Advanced study

A compiler can emit an object file for later linking or generate machine code while a process is running. Both paths must resolve symbols and respect the target ABI.

An object file contains code, data, symbol information and relocations. A relocation identifies a location that needs adjustment when the final address of a referenced symbol becomes known.

LLVM's ORC infrastructure supports composing JIT compilation and symbol resolution. A host can add modules and look up compiled symbols through its configured layers. The host must use compatible target information and function interfaces.

Code lifetime matters. A function pointer becomes invalid when the code it points into is removed. Ownership of JIT resources and the lifetime of callers should therefore be part of the embedding design.

## Resolving an external symbol

Suppose generated code calls a function named `scale`. The IR can declare its signature, but the address may not be known when code generation begins. A relocation records a reference that the linker or JIT must resolve.

In a JIT, a host might register a symbol implementation and then add a module that refers to it. The host looks up the compiled entry point after materialization. A failed lookup can indicate a missing symbol or an incompatible configuration.

The host must keep the code alive while any caller holds its address. Removing a resource tracker while another thread executes the generated function creates a lifetime problem. Symbol resolution and resource ownership are distinct parts of the embedding design.

[Course index](README.md)
