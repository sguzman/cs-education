# 14 · Targets and assembly

**Stage** — B · Independent application

LLVM IR describes operations without committing every value to a machine register. Code generation selects instructions for a particular architecture and arranges them according to its calling convention and machine constraints.

## One computation, several forms

An IR addition can map to different machine instructions on x86-64 and AArch64. One architecture may combine an address calculation with a load. Another may need a separate instruction. The target's instruction set shapes the available choices.

```sh
clang -S -O2 -target x86_64-linux-gnu example.c -o example.s
```

The command requests assembly for the stated target. Cross-target compilation may require additional target support or a suitable sysroot, especially when source files include system headers.

## Registers and calling conventions

An ABI specifies where arguments and return values are placed and which registers a function must preserve. A function that calls another function must account for registers that the callee may overwrite.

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

[Course index](README.md)
