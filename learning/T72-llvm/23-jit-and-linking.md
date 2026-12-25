**[LLVM textbook](README.md) / 23 · Linking and JIT compilation / Entry 24 of 35**

**[← Previous](22-building-frontend.md) · [Index](README.md) · [Next →](24-machine-ir.md)**

---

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

## The lifetime of a JIT symbol

A JIT compiles code during execution of a host program. The host creates an execution environment, submits a module and requests a symbol. The symbol's address becomes useful only after the required materialization and linking steps have completed successfully.

Consider a module that defines a function `scale` and calls an external function `record`. The generated code may contain a reference to record whose final address is unknown during IR construction. The JIT's symbol resolver must find a compatible definition. If it cannot, materialization can fail even though the IR passed verification.

The host should check each operation's error result. A failed lookup must not be treated as a null function pointer that can safely be called. Once a lookup succeeds, the host must use a function type and calling convention compatible with the generated function.

## Ownership across calls

A JIT resource tracker can group resources associated with a set of compiled definitions. Imagine a service replacing a compiled expression while another thread is executing the old version. Removing the old resources immediately can invalidate code that is still running.

One design keeps the old compilation alive until all active callers have finished. The host publishes the replacement through a synchronization mechanism and retires the old resources after the relevant callers release their references. The precise mechanism depends on the host's concurrency model.

This lifetime problem is separate from IR correctness. A function can have valid IR, correct machine code and a valid symbol address at lookup time while still being unsafe to call after its resources have been removed.

## Linking ahead of time

An ordinary object file records symbols and relocations for a later linker. A relocation identifies a location and a target-specific adjustment. The linker can resolve an external reference directly or use an indirection required by the platform's linking model.

When a symbol fails to resolve, inspect the emitted symbol name, visibility and link inputs. When it resolves but behaves incorrectly, compare the declared interface with the actual definition. A matching name alone cannot establish ABI compatibility.

## Following a symbol through ORC

Imagine a host creates a JIT instance, adds a module and requests a function named `evaluate`. The module may contain references to other functions. Symbol lookup can trigger materialization, which includes compilation and resolution of the definitions needed by the requested symbol.

A successful lookup returns an address in the relevant execution environment. For an in-process JIT, the host can use a compatible callable interface. A remote executor requires the corresponding execution mechanism; an address in another process is not a local function pointer.

Failure can occur while adding a module, looking up a symbol or materializing dependencies. Preserve the error information at the stage where it occurs. A missing external symbol and an invalid module require different fixes.

## Resource ownership

A resource tracker groups JIT resources so they can be removed together. The host must ensure that no active call or retained pointer can reach removed code. One approach is to hold a shared ownership token for each compiled version. Publishing a new version does not immediately destroy the old one. The old resources are retired after its users release their tokens.

This design requires synchronization around publication and retirement. Merely checking that no calls are active at one instant is insufficient if another thread can obtain the old address immediately afterward. The host's ownership protocol must close that race.

## A relocation in context

An object file can contain a call whose final target address is unknown when the file is emitted. The assembler records a relocation identifying the symbol and the place to adjust. A linker assigns locations and resolves the reference according to the relocation kind and target rules.

For a PC-relative call, the encoded displacement depends on the difference between the target and the instruction's reference point. The exact formula and range depend on the architecture and relocation format. If the target is outside the encodable range, a linker may need a stub or another supported mechanism.

## JIT symbol lifetime

A JIT performs related work during process execution. LLVM's ORC infrastructure supports materializing definitions on demand and resolving symbols through configured lookup rules. The generated function must use the host's compatible target and calling convention before a process can call it through a function pointer.

A function pointer into JIT-owned code remains usable only while the underlying allocation and its dependencies remain valid. Removing a resource tracker or destroying the JIT can invalidate that pointer. Concurrent execution and removal require an explicit lifetime strategy.

External symbols also need a resolution path. A declaration in IR does not automatically make a host function available to the JIT. The embedding program must configure suitable symbol lookup or define the required symbols. Failure to resolve a symbol is a linking problem even when the IR verifies successfully.

---

**[← Previous](22-building-frontend.md) · [Index](README.md) · [Next →](24-machine-ir.md)**
