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

## A JIT call from a host

Imagine a host that compiles a function taking one integer and returning twice its value. The host constructs a module with a matching target triple and data layout, submits it to a JIT and looks up the function's symbol after compilation.

The returned address can be called only through a compatible function interface. A mismatch in argument width or calling convention can produce incorrect values even when the generated arithmetic is correct. The host must also retain the JIT resources while the function pointer is in use.

## Symbol resolution

Suppose the generated function calls an external function named scale. Its IR can declare the signature before any address is known. The JIT needs a symbol definition or a resolution mechanism that can find one. A missing symbol is a linking failure. A symbol resolving to an incompatible implementation is a different and potentially harder problem.

ORC organizes compilation and symbol resolution through layers and JIT libraries. Materialization can be deferred until a symbol is requested. This changes when compilation costs and errors become visible.

Resource trackers can group resources for removal. Removal must be coordinated with callers that may still execute generated code. A successful lookup provides an address at that moment. It does not establish an unlimited lifetime for the address.

[Course index](README.md)
