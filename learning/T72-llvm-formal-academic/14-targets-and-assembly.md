**[LLVM · Formal academic edition](README.md) / 14 · Targets and assembly / Entry 15 of 35**

**[← Previous](13-writing-a-pass.md) · [Index](README.md) · [Next →](15-instruction-selection.md)**

---

# 14 · Targets and assembly

**Stage** — B · Independent application

LLVM IR describes operations without assigning every value to a particular machine register. Code generation selects instructions for a particular architecture and arranges them according to its calling convention and machine constraints.

## One computation, several forms

An IR addition can map to different machine instructions on x86-64 and AArch64. One architecture may combine an address calculation with a load. Another may need a separate instruction. The target's instruction set shapes the available choices.

```sh
clang -S -O2 -target x86_64-linux-gnu example.c -o example.s
```

The command requests assembly for the stated target. Cross-target compilation may require additional target support or a suitable sysroot, especially when source files include system headers.

## Registers and calling conventions

An ABI specifies the placement of arguments and results, together with the registers which a function must preserve. A function that calls another function must account for registers that the callee may overwrite.

## Register allocation

The IR can name many values, while a processor has a limited number of registers. Register allocation assigns machine locations to values that are live at the same time. When registers are insufficient, some values may be spilled to memory. The resulting loads and stores can affect performance.

## A call across a boundary

Imagine a function computes a value, calls another function, and uses the value afterward. The backend must ensure that the value survives the call. It may place the value in a callee-saved register or spill it to the stack.

The ABI determines which registers are preserved. A function using a callee-saved register must restore the caller's original value before returning. Stack alignment rules also apply at call boundaries.

These requirements explain instructions that appear unrelated to the source expression. They are part of the contract that allows independently compiled functions to cooperate.

## Comparing target output

Consider a function returning its argument plus one. Its IR can use a single addition. On x86-64, a backend may use an instruction that computes an address-like expression without changing flags. On AArch64, an add-immediate instruction can express the same computation.

The choice depends on the ABI as well as the instruction set. Arguments arrive in designated locations and the result must leave in the designated return location. A short function may therefore include a move or use an instruction that combines the move with arithmetic.

For a function that calls another function, live values must survive the call. The backend may save a register or use a register preserved by the callee. Inspecting only the arithmetic instruction misses that surrounding obligation.

When comparing targets, record the triple and CPU features. Cross-compilation output describes the selected target. It does not establish performance on the machine doing the compilation.

## A concrete target comparison

Consider the C function `int next(int x) { return x + 1; }`. For defined signed inputs, the frontend can emit an integer addition with a signed-no-overflow promise. A typical x86-64 System V implementation can use an instruction such as `lea eax, [rdi + 1]` in Intel syntax. An AArch64 implementation can use `add w0, w0, #1` followed by a return. These are illustrative sequences. Exact output depends on the toolchain and target.

On System V AMD64 the first integer argument is normally passed in the RDI register family and an integer result is returned in EAX. The LEA instruction computes an address-shaped expression without loading memory. Here it can compute the arithmetic result. AArch64 uses the low 32-bit view of its first argument register for an int and returns the result in the same register family.

## Inspecting the target choice

With Clang available, the following commands request assembly for two target triples. The source has no system headers, so it often needs no target sysroot for this limited compilation step.

```sh
clang -O2 -S -target x86_64-linux-gnu next.c -o x86.s
clang -O2 -S -target aarch64-linux-gnu next.c -o arm.s
```

Read the function label, argument location, computation and return. Assembly directives describe metadata and object layout. They are not all executable instructions. Cross-compilation here does not imply that the host can execute the output.

A function calling another function has additional obligations. The caller must preserve values that remain live across the call. The callee must restore registers designated as callee-saved when it modifies them. Stack alignment and argument placement follow the selected ABI. These rules explain why a small source change can introduce a prologue or stack traffic.

## Reading an ABI boundary

Consider the C function below on a System V AMD64 target.

```c
int sum3(int a, int b, int c) {
    return a + b + c;
}
```

The first three integer arguments are passed in the low 32-bit portions of RDI, RSI and RDX. The integer result is returned in EAX. One possible instruction sequence in Intel syntax is

```asm
sum3:
    lea eax, [rdi + rsi]
    add eax, edx
    ret
```

The first instruction calculates the low 32 bits of the address-shaped expression. LEA does not read memory. The addition then includes the third argument. The return instruction transfers control to the caller. This is illustrative assembly, and a compiler may choose another sequence.

On AArch64, the corresponding integer arguments normally arrive in w0, w1 and w2. The result is returned in w0. Two add instructions can combine the arguments. The register names and instructions differ, while the source-level interface remains the same.

## Calls and saved state

A caller cannot assume that caller-saved registers retain their contents across a call. If a value is still needed afterward, the compiler can move it into a callee-saved register or spill it to a stack slot. A function that modifies a callee-saved register must restore the caller's original value before returning.

For example, in `int f(int x) { return g(x) + x; }`, x remains live across the call to g. The return value of g usually arrives in the same register family that initially held x. The compiler must preserve x somewhere before the call. This explains a possible register save in a function whose source contains no local arrays.

## Target triples and features

A target triple identifies architectural and platform conventions. The processor features selected for that target further constrain the available instructions. Two x86-64 compilations can use different vector instructions if their target feature sets differ. Enabling an instruction set can produce code that fails on processors lacking that feature.

When comparing generated assembly, record the target, optimization level and CPU features. Assembly produced for a specific CPU is not necessarily suitable for every machine in the same architecture family.


## A target changes the data model

A target triple identifies a platform family, including architecture and operating-system conventions. The data model is a separate part of the contract. On common 64-bit Unix systems using LP64, C long and pointers are both 64 bits. On 64-bit Windows using LLP64, pointers are 64 bits while long is 32 bits.

Consider a function returning sizeof(long). The frontend can determine this value from the selected C target model before instruction selection. The same source can therefore produce different constants in IR. Changing only the backend target of already lowered IR cannot reconstruct the original C type decision.

The data layout describes the representation used by LLVM for target-dependent memory calculations. The ABI additionally governs how functions exchange values. An aggregate may be passed in registers on one platform and indirectly on another. Correct cross-language calls require agreement on both representation and calling convention.

## A call with a live value

Consider the source below.

```c
extern int transform(int);
int combine(int x) {
    return transform(x) + x;
}
```

On System V AMD64 the first integer argument normally arrives in the EDI register family, and an int result is returned in EAX. The call may overwrite caller-saved registers, including EDI. Since x is needed after the call, the compiler must preserve it in some way.

One possible sequence saves x in a callee-saved register, calls transform, then adds the saved value to EAX. If the function changes a callee-saved register, it must restore that register's incoming value before returning. The save and restore are obligations to the caller of combine.

A different allocation might spill x to the stack. The ABI also imposes stack alignment rules at calls. These requirements explain why the prologue and epilogue can contain instructions that have no direct source expression counterpart.

## Compare compilation targets

Save the function in combine.c and compile without linking.

```sh
clang -O2 -S -target x86_64-linux-gnu combine.c -o sysv.s
clang -O2 -S -target aarch64-linux-gnu combine.c -o arm.s
```

The source has no system headers, which avoids a common cross-compilation dependency. The compiler still needs the relevant backend. The assembly can be generated on a host that cannot execute the target instructions.

Trace the incoming argument, the call, the preserved value and the return register. On AArch64, a common ABI passes the first integer argument in w0 and returns an int in w0. A call can overwrite that register. The preserved value may move into a callee-saved register or memory.

Exact instructions vary with compiler version, target and optimization settings. The useful comparison is the sequence of obligations fulfilled by each target. The arithmetic result must agree with the source for defined inputs.

## Analytical synthesis

The target determines the available instructions and the conventions by which functions exchange values. A comparison of assembly listings is meaningful only when the target, features and compilation settings are sufficiently specified.

---

**[← Previous](13-writing-a-pass.md) · [Index](README.md) · [Next →](15-instruction-selection.md)**
