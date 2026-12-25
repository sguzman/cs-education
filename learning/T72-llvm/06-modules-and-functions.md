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

[Course index](README.md)
