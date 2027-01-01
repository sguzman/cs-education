**[LLVM · Formal academic edition](README.md) / 06 · Modules and function interfaces / Entry 7 of 35**

**[← Previous](05-addressing-and-memory.md) · [Index](README.md) · [Next →](07-frontend-pipeline.md)**

---

# 06 · Modules and function interfaces

**Stage** — C · Foundation

The organization of a program commonly extends beyond the body of any one function. Functions call one another, refer to global objects and cross boundaries between separately compiled files. LLVM modules organize these relationships and carry information needed to generate compatible code.

## Definitions and declarations

A module contains functions and global variables, for which the distinction between a definition and a declaration is fundamental. A definition supplies a body or initializer. A declaration describes something whose definition is supplied elsewhere.

```llvm
declare i32 @external_count(ptr)

define i32 @count_plus_one(ptr %p) {
entry:
  %count = call i32 @external_count(ptr %p)
  %result = add i32 %count, 1
  ret i32 %result
}
```

The declaration establishes the type used at the call site. The eventual linked program must resolve the symbol to a compatible implementation when it is needed. LLVM can verify the local structure of the module without proving that an external library actually implements the declared interface.

A global variable differs from a local SSA value because it denotes storage. Its initializer supplies initial contents. A global marked `constant` carries a promise that its contents will not be modified under the relevant semantics. An ordinary `global` can be writable.

## Linkage and visibility

Linkage determines the manner in which definitions participate in linking. An `internal` function is local to its module. An externally linked definition can be referenced from other modules. Some linkage kinds permit multiple definitions or allow a definition to be discarded under specific conditions. These distinctions influence whether the optimizer can assume it knows the implementation of a call.

Visibility is a related object-format concept that affects how symbols are exposed across dynamic linking boundaries. Its meaning depends on the target and platform. A function's presence in the IR does not automatically imply that it will be exported by a shared library.

Suppose one module defines an internal helper and a public entry point. The helper's body may be inlined or removed if no remaining use requires it. If a symbol can be replaced through the platform's linking rules, assumptions about its implementation need additional justification.

## Function signatures and calling conventions

The IR signature describes the types of the parameters and result, whilst the calling convention governs cooperation between caller and callee. The calling convention specifies how caller and callee cooperate at the machine boundary. On a real target, this includes register and stack use, preserved registers and rules for returning values.

```llvm
define i32 @combine(i32 %a, i32 %b) {
entry:
  %sum = add i32 %a, %b
  ret i32 %sum
}
```

The addition is simple, but its machine implementation depends on the target. A platform ABI may pass the arguments in particular registers and return the result in a designated register. A different ABI may choose different registers. The target triple alone is not a replacement for checking the calling convention and relevant parameter attributes.

An aggregate result can require special handling. Frontends may lower a source-level structure return into a pointer parameter with an `sret` attribute, following platform ABI rules. Interoperability therefore requires compatible lowering on both sides of a call, including attributes where applicable.

## Attributes as promises

Attributes communicate properties upon which an optimizer may rely. A function with a restrictive memory-effects attribute permits reasoning about which memory it can read or write. An attribute that promises a function returns constrains assumptions about control flow. Such promises must be justified by the implementation and the precise LLVM semantics.

For example, incorrectly marking a function as having no memory effects can allow an optimizer to remove a call whose result is unused even though the function writes to a file. Verifier success does not establish that the promise is true. The frontend or transformation that adds the attribute is responsible for its validity.

## From modules to a program

An LLVM module can be serialized as bitcode or emitted as a target object. Object files contain sections, symbols and relocation records. A linker combines compatible objects, resolves references and applies or preserves relocations as appropriate for the output.

A small C example makes the boundary concrete.

```c
/* helper.c */
int twice(int x) { return x * 2; }
```

```c
/* main.c */
extern int twice(int);
int main(void) { return twice(3) == 6 ? 0 : 1; }
```

With a compatible Clang toolchain, compile the files separately and then link them.

```sh
clang -c helper.c -o helper.o
clang -c main.c -o main.o
clang main.o helper.o -o demo
./demo
```

The declaration lets main.c compile before the body of twice is available. The linker supplies the connection. A missing helper object typically produces an unresolved-symbol error. A mismatched declaration can be more dangerous because symbol resolution alone does not establish ABI compatibility.

Link-time optimization can preserve IR until a later stage, giving the optimizer visibility across translation units. This changes when some optimization decisions occur. The external interface must still obey the program's linking and ABI contracts.

## Analytical synthesis

A declaration supplies the information required to refer to a definition, whilst linkage determines how definitions participate in the completed program. A compatible function signature is necessary at a call boundary, where the calling convention also governs the transfer of arguments and results.

---

**[← Previous](05-addressing-and-memory.md) · [Index](README.md) · [Next →](07-frontend-pipeline.md)**
