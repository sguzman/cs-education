# 06 · Modules and function interfaces

**Stage** — C · Foundation

An LLVM module groups functions, global variables and declarations. A declaration describes an entity defined elsewhere. A definition supplies its implementation or initializer.

```llvm
declare i32 @external_count(ptr)

define i32 @count_plus_one(ptr %p) {
entry:
  %count = call i32 @external_count(ptr %p)
  %result = add i32 %count, 1
  ret i32 %result
}
```

The declaration tells LLVM the function's parameter and return types. The call transfers control according to the function's calling convention. Linking must eventually resolve the external symbol when the program requires it.

## Linkage and visibility

A global symbol can be available outside its module or restricted to the module. Linkage affects how definitions are combined and whether other code may refer to them. An optimizer can make stronger assumptions about a function whose implementation cannot be replaced by another definition.

Function attributes communicate properties such as memory effects or whether a call can return. They are semantic promises. An incorrect attribute can make a transformation appear legal when it changes the program's behavior.

## Interfaces and targets

The IR function signature captures types, but the target ABI also defines how arguments and results are passed. Calling conventions and parameter attributes can affect that interface. When integrating generated code with a host program, match the target triple, data layout and calling convention to the host.

## A module boundary

Imagine one module defines `@count_plus_one` and another defines `@external_count`. The first module can declare the latter's signature before its body is available. The linker connects references to definitions when producing the final program.

A signature mismatch is particularly dangerous at a native boundary. A caller expecting an integer and a callee returning a value through a different ABI mechanism may disagree about where the result resides. Matching the source-level type names alone does not establish a compatible machine interface.

## Resolving a declaration

Suppose one module contains a declaration of `@scale` and another contains its definition. The first module can call scale without knowing its implementation. The linker later resolves the symbol, subject to linkage and visibility rules.

```llvm
declare i32 @scale(i32)

define i32 @twice_scaled(i32 %x) {
entry:
  %first = call i32 @scale(i32 %x)
  %second = call i32 @scale(i32 %first)
  ret i32 %second
}
```

The second call consumes the first call's result. If scale has observable effects, a compiler cannot generally merge the calls or change their order. Attributes can communicate additional facts, but those facts must hold for the actual implementation.

A declaration's type and calling convention describe the call interface. Native interoperability also depends on the target ABI and parameter attributes. A successful link resolves a symbol name. It does not by itself prove that both sides agree on the interface.

[Course index](README.md)
