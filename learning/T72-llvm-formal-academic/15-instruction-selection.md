**[LLVM · Formal academic edition](README.md) / 15 · Instruction selection and scheduling / Entry 16 of 35**

**[← Previous](14-targets-and-assembly.md) · [Index](README.md) · [Next →](16-debugging-and-reduction.md)**

---

# 15 · Instruction selection and scheduling

**Stage** — B · Independent application

Instruction selection relates the operations of IR to the forms supported by a particular target machine. A load, an address calculation and an addition may become one memory-operand instruction plus a copy. On a different target, the load and addition remain separate. The meaning comes from the IR and target contract; the number of instructions follows from the available encodings and selection decisions.

## Follow one function

```llvm
define i32 @indexed_add(ptr %base, i64 %index, i32 %extra) {
entry:
  %addr = getelementptr i32, ptr %base, i64 %index
  %value = load i32, ptr %addr, align 4
  %sum = add i32 %value, %extra
  ret i32 %sum
}
```

The address is base + index × the allocation size of i32. For the targets below that size is four bytes. The load reads the addressed i32, and the addition combines it with extra. The caller must provide a valid four-byte-aligned address for the load. Integer addition wraps modulo 2^32.

The LLVM 19.1 library generated this x86-64 System V function with a generic CPU and Intel assembly syntax. Directives are omitted here.

```asm
indexed_add:
    mov eax, edx
    add eax, dword ptr [rdi + 4*rsi]
    ret
```

RDI holds base, RSI holds index and EDX holds extra. The move places extra in the return register. The add reads memory using a scaled-index addressing mode and adds it to EAX. The address calculation and load are part of the memory operand. The instruction also updates flags, which this function does not use.

The AArch64 Linux target generated

```asm
indexed_add:
    ldr w8, [x0, x1, lsl #2]
    add w0, w8, w2
    ret
```

X0 and X1 hold the address and index. The shift by two scales the index by four in the load's addressing mode. W2 holds the low 32 bits of extra. The add writes the result to W0. AArch64 uses a load followed by an arithmetic instruction for this case.

These are observed outputs from the [target lab](../T72-llvm/examples/target-lab/README.md), not promises about every LLVM version or optimization pipeline. Chapter 24 follows the selected machine instruction before register allocation.

## How SelectionDAG reaches a target instruction

SelectionDAG represents operations and their dependencies as a graph. A data edge connects a result to the operation consuming it. Memory operations also carry ordering dependencies through chain values. A chain is a compiler representation of ordering, not a hardware register.

For the example, the address calculation feeds the load, and the load feeds the add. A target-specific pattern can recognize an address with a legal scale and fold it into the memory operand. The x86 add can itself take that memory operand. Selection must still preserve the load's ordering and the value used by the addition.

Legalization makes operations suitable for the target. A type or operation without a direct instruction can be expanded, promoted or lowered to a helper where appropriate. For example, splitting a wide addition into two W-bit halves requires adding the carry from the low half to the high half. The low result alone does not determine the full sum.

GlobalISel uses generic machine instructions and typically proceeds through IR translation, legalization, register-bank selection and instruction selection. Target support and pipeline choices differ. Both frameworks ultimately produce machine instructions with target operand constraints.

## Scheduling and constraints

The scheduler must respect dependencies as well as estimates of the resources available on the target. Consider two independent loads of latency four and an add of latency one on an illustrative machine that can issue a load each cycle.

| Issue cycle | Operation | Result available |
| ---: | --- | ---: |
| 0 | Load a | 4 |
| 1 | Load b | 5 |
| 5 | Add a and b | 6 |

The add waits for b. Issuing both loads early overlaps latency. These numbers describe a model, not a measurement of a specific processor. A possibly aliasing store can prevent reordering a load, and moving a load earlier can increase the time its result occupies a register.

## Reproducing the observation

The [target lab](../T72-llvm/examples/target-lab/README.md) includes the input and the LLVM 19 C API emitter used for these listings. With a conventional LLVM installation, llc can emit assembly from the same input. Compare the actual instruction operands, not just the line counts. Different target features and later passes can change the selected sequence.

## Analytical synthesis

A dependency graph permits the selector to recognize combinations of operations which may correspond to one target instruction. Scheduling must subsequently respect both dependencies and resource constraints, so an apparently economical instruction sequence need not have the shortest execution time.

---

**[← Previous](14-targets-and-assembly.md) · [Index](README.md) · [Next →](16-debugging-and-reduction.md)**
