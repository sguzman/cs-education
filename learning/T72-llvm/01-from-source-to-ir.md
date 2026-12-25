# 01 · From source to LLVM IR

**Stage** — C, working knowledge  
**Competency** — LLVM IR and SSA

A compiler begins with a program written for people and ends with instructions that a machine can execute. Between those points lies a series of representations. Each makes certain facts easier to see. Source code makes intent and structure accessible to the programmer. Machine code commits to registers, instruction encodings and a particular processor. LLVM IR occupies a useful position between them.

The central idea is that a compiler can reason about a program more easily when the program's operations, types and control flow are explicit. An expression that looks like one line in C may become several instructions in IR. Those instructions can then be analyzed and transformed before the backend chooses machine instructions.

```mermaid
flowchart LR
  A["Source program"] --> B["Frontend"]
  B --> C["LLVM IR"]
  C --> D["Optimization"]
  D --> E["Target code"]
```

The frontend interprets the source language. It resolves names, checks types and translates language constructs into IR. Optimization operates on the resulting representation. The backend maps it to the target machine. Real compiler pipelines may contain many passes, and some decisions depend on the target early in compilation.

## Reading a function

Consider this C function.

```c
int twice_plus_one(int x) {
    return x * 2 + 1;
}
```

For a target with 32-bit C integers, one possible representation is

```llvm
define i32 @twice_plus_one(i32 %x) {
entry:
  %twice = mul i32 %x, 2
  %result = add i32 %twice, 1
  ret i32 %result
}
```

The first line describes the function's interface. The return type is `i32`, a 32-bit integer type. The symbol beginning with `@` names the function. The parameter `%x` is a local value with type `i32`. The label `entry` identifies the first basic block. A basic block is a sequence of instructions entered at its beginning and ending with a terminator such as `ret` or `br`.

The multiplication instruction names its result `%twice`. It reads `%x` and the constant 2. The addition reads that result and the constant 1. Finally, `ret` returns the value named `%result`.

For an input of 4, the sequence is

| Instruction | Values read | Result |
| --- | --- | --- |
| `mul` | 4 and 2 | 8 |
| `add` | 8 and 1 | 9 |
| `ret` | 9 | Function returns 9 |

The names beginning with `%` are not necessarily physical registers. They identify values in the intermediate representation. A backend may combine operations, place a value in a register or remove a value entirely.

## Why values are assigned once

In source code, a variable can be assigned repeatedly. LLVM's ordinary instruction results follow static single assignment, or SSA. Each named instruction result has one definition. Later instructions can use it, but they cannot redefine it.

Suppose a source expression changes a running total twice. An SSA representation gives each intermediate result a different name.

```llvm
%first = add i32 %initial, 3
%second = add i32 %first, 5
```

The two names make the dependency visible.

```mermaid
flowchart LR
  A["initial"] --> B["add 3"]
  B --> C["first"]
  C --> D["add 5"]
  D --> E["second"]
```

An optimizer can inspect where `%first` is used without first determining which assignment most recently changed a source variable. This is particularly useful when a function contains branches or loops. At a join, LLVM uses a special instruction called phi to represent a value selected according to the incoming control-flow edge. The next chapter develops that mechanism.

SSA applies to values, not to all memory. A program can store to the same memory location many times. LLVM represents such effects using instructions such as `load` and `store`. This distinction matters when an optimization considers moving or removing a memory operation.

## Types and arithmetic

LLVM integer types specify a bit width. The same `i32` type can be interpreted using signed or unsigned operations where the instruction distinguishes them. For example, signed and unsigned comparisons use different predicates.

Unflagged integer addition and multiplication wrap modulo the bit width. This behavior differs from the rules for some source languages. In C, signed integer overflow is undefined behavior. A frontend may communicate appropriate assumptions using flags such as `nsw`. When the signed overflow condition is violated, an instruction with that flag can produce poison. Optimizers may rely on these distinctions, so adding flags without justification can change the meaning of a program.

The example above illustrates the shape of the translation. Actual compiler output may include attributes, target information and different instructions. It may also exploit source-language guarantees. Reading IR requires attention to the surrounding function and its attributes.

## Inspecting real compiler output

With Clang installed, save the C function as `example.c`. The following command asks Clang to emit textual LLVM IR.

```sh
clang -S -emit-llvm -O0 example.c -o example.ll
```

The `-O0` output often contains stack allocations and loads that reflect source variables. Compare it with

```sh
clang -S -emit-llvm -O2 example.c -o example-optimized.ll
```

The optimized output may express the calculation differently. For example, the compiler may use a shift or another equivalent operation. Exact output depends on the compiler version and target. Read the function body and follow its value dependencies before comparing instruction counts.

The useful habit is to ask what each value means, where it is defined and which operations consume it. Once those relationships are clear, the text becomes a compact account of the computation.

## Further reference

The [LLVM Language Reference](https://llvm.org/docs/LangRef.html) defines instruction semantics and types. The explanation above provides the foundation needed for this chapter without requiring a visit to that reference.
