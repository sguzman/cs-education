**[LLVM · Formal academic edition](README.md) / 01 · From source to LLVM IR / Entry 2 of 35**

**[← Previous](00-prologue.md) · [Index](README.md) · [Next →](02-control-flow-and-phi.md)**

---

# 01 · From source to LLVM IR

**Stage** — C, working knowledge  
**Competency** — LLVM IR and SSA

Between source code and machine instructions, a compiler proceeds through representations in which different properties of the program become apparent. Each representation makes certain facts easier to see. Source code makes intent and structure accessible to the programmer. Machine code commits to registers, instruction encodings and a particular processor. LLVM IR occupies a useful position between them.

The central idea is that a compiler can reason about a program more easily when the program's operations, types and control flow are explicit. An expression that looks like one line in C may become several instructions in IR. Those instructions can then be analyzed and transformed before the backend chooses machine instructions.

![Source program through frontend and optimization to target code](../T72-llvm/assets/01-from-source-to-ir-1.png)

The frontend interprets the source language. It resolves names, checks types and translates language constructs into IR. Optimization operates on the resulting representation. The backend maps it to the target machine. Real compiler pipelines may contain many passes, and some decisions depend on the target early in compilation.

## Reading a function

The relation between source operations and IR values may be seen in the following C function.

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

A source variable may receive successive assignments, whereas each ordinary LLVM instruction result has a single static definition. LLVM's ordinary instruction results follow static single assignment, or SSA. Each named instruction result has one definition. Later instructions can use it, but they cannot redefine it.

Suppose a source expression changes a running total twice. An SSA representation gives each intermediate result a different name.

```llvm
%first = add i32 %initial, 3
%second = add i32 %first, 5
```

The two names make the dependency visible.

![Two additions and their intermediate values](../T72-llvm/assets/01-from-source-to-ir-2.png)

An optimizer can inspect where `%first` is used without first determining which assignment most recently changed a source variable. This is particularly useful when a function contains branches or loops. At a join, LLVM uses a special instruction called phi to represent a value selected according to the incoming control-flow edge. The next chapter develops that mechanism.

SSA applies to values, not to all memory. A program can store to the same memory location many times. LLVM represents such effects using instructions such as `load` and `store`. This distinction matters when an optimization considers moving or removing a memory operation.

## Types and arithmetic

The type i32 specifies a width of 32 bits, whilst the operation determines whether an interpretation as signed or unsigned is required. The same `i32` type can be interpreted using signed or unsigned operations where the instruction distinguishes them. For example, signed and unsigned comparisons use different predicates.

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

## The boundary between a value and a location

An SSA value and the memory location from which it may have been read must be distinguished. An SSA value is an input or result in the program's representation. A memory location is part of the program's state. An instruction can read a location and produce a new SSA value, or write a value to a location.

Consider a function that updates an integer through a pointer.

```c
int increment(int *p) {
    int old = *p;
    *p = old + 1;
    return old;
}
```

A simplified representation is

```llvm
define i32 @increment(ptr %p) {
entry:
  %old = load i32, ptr %p
  %new = add i32 %old, 1
  store i32 %new, ptr %p
  ret i32 %old
}
```

The parameter `%p` identifies a pointer value. The load reads an integer from the location it points to. The addition creates a new value. The store changes memory and does not create an ordinary result value. The return still uses `%old`, which represents the value read before the store.

If the memory initially contains 12, the function returns 12 and leaves 13 in memory. This distinction explains why an optimizer cannot simply replace the return with `%new`. The two values differ even though the memory location has changed.

The example assumes that the pointer is valid for the access and that the source operation has defined behavior. Real programs introduce further constraints, including alignment, aliasing and concurrent access. A compiler must respect the applicable rules when it moves or removes memory operations.

## Why a local variable may appear in memory

A frontend can represent a mutable source variable using a stack allocation.

```llvm
define i32 @local_total(i32 %x) {
entry:
  %slot = alloca i32
  store i32 %x, ptr %slot
  %current = load i32, ptr %slot
  %next = add i32 %current, 3
  store i32 %next, ptr %slot
  %final = load i32, ptr %slot
  ret i32 %final
}
```

The pointer `%slot` has one definition even though the memory it identifies receives two stores. Each load has its own result. SSA therefore remains intact while the memory state changes.

For this simple function the storage is unnecessary. A promotion pass can replace the memory operations with SSA values when the allocation and its uses satisfy the pass's requirements. The result can be written as

```llvm
define i32 @local_total(i32 %x) {
entry:
  %next = add i32 %x, 3
  ret i32 %next
}
```

This example connects source-level mutability to the value-oriented representation. It also explains why unoptimized frontend output may look more complicated than a hand-written IR function.

## Reading a larger instruction

An instruction generally combines an operation, operands and type information. In

```llvm
%wide = sext i32 %small to i64
```

`sext` extends a signed integer to a wider type by copying its sign bit. If `%small` represents -1, the wider result also represents -1. The related `zext` instruction fills the new high bits with zeros. For the same 32-bit pattern, zero extension to 64 bits produces 4294967295.

The difference is visible even though both instructions produce an `i64`. Types alone do not tell the reader which conversion occurred. The operation carries part of the meaning.

## Reading a compilation pipeline

The textual `.ll` form and binary bitcode represent LLVM IR. A frontend may emit either form. Tools can parse textual IR, serialize bitcode and inspect it again. These representations support analysis and optimization without requiring the original source syntax.

A target can still matter before final code generation. Data layout and target information affect details such as pointer sizes and alignment. When comparing output from two builds, record the compiler version, target and optimization flags. Otherwise a difference in IR may reflect a changed environment rather than a changed source program.

The most useful first reading of a function follows its data dependencies. Start at the return, find the definition of each value it uses, and continue backward. Then inspect memory effects and branches. This approach separates the computation's essential dependencies from incidental names chosen by the frontend.

## Further reference

The [LLVM Language Reference](https://llvm.org/docs/LangRef.html) defines instruction semantics and types. The explanation above provides the foundation needed for this chapter without requiring a visit to that reference.

## Analytical synthesis

The distinction between an SSA value and the location in which a program may store it accounts for much of the apparent economy of IR. Following the definitions and uses of a value reveals its computational dependencies, whilst memory effects require a separate examination.

---

**[← Previous](00-prologue.md) · [Index](README.md) · [Next →](02-control-flow-and-phi.md)**
