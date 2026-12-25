**[LLVM textbook](README.md) / 15 · Instruction selection and scheduling / Entry 16 of 35**

**[← Previous](14-targets-and-assembly.md) · [Index](README.md) · [Next →](16-debugging-and-reduction.md)**

---

# 15 · Instruction selection and scheduling

**Stage** — B · Independent application

LLVM IR describes operations and dependencies. A processor executes instructions with specific operand forms, register classes and encodings. Instruction selection connects these representations. Scheduling arranges the resulting operations while respecting dependencies and target constraints.

## Lowering an address and a load

```llvm
define i32 @indexed_add(ptr %base, i64 %index, i32 %extra) {
entry:
  %addr = getelementptr i32, ptr %base, i64 %index
  %value = load i32, ptr %addr, align 4
  %sum = add i32 %value, %extra
  ret i32 %sum
}
```

Assume a target where i32 has a four-byte allocation size and the caller supplies a valid aligned address. The GEP computes base plus index times four. The load reads the value at that address. The addition combines it with extra.

A possible System V x86-64 sequence in Intel syntax is

```asm
indexed_add:
    mov eax, DWORD PTR [rdi + rsi*4]
    add eax, edx
    ret
```

The addressing mode incorporates the scale and addition. No separate instruction corresponds to the GEP. The argument registers follow the ABI, and EAX holds the result. This is an illustrative sequence. A particular compiler version can select a different legal sequence.

A target with a restricted addressing mode may need an explicit shift or addition. The selector must match patterns that the target actually supports. An IR instruction count therefore does not predict a machine instruction count.

## Legalization

An intermediate operation can have a type or operation unsupported directly by the target. Legalization rewrites it into supported pieces. A wide integer addition on a machine without a matching wide add may require narrower additions with carry propagation.

For a two-part unsigned value, write a = a_hi × 2^W + a_lo and similarly for b. Add the low halves modulo 2^W. The carry out contributes to the high-half addition. Dropping that carry would produce the wrong wide result.

Legalization can introduce more operations than the original IR. Other operations can be lowered to a runtime helper when the target and ABI permit it. The target's capabilities and LLVM's implementation determine the actual choice.

## SelectionDAG and GlobalISel

LLVM has more than one instruction-selection framework. SelectionDAG represents operations and dependencies in a directed acyclic graph during instruction selection. Its nodes can represent arithmetic and memory operations. Chain dependencies help represent ordering of effects, while ordinary data edges connect producers to consumers. Target-specific lowering, legalization, combining and selection progressively make the graph suitable for machine instructions.

GlobalISel works with machine-level IR. Its typical stages include IR translation, legalization, register-bank selection and instruction selection. Generic machine instructions become target instructions as constraints are established. Availability and default use depend on the target and LLVM version.

Both approaches must preserve the original program's behavior. The internal representations and opportunities for combining operations differ.

## Scheduling dependencies

Suppose two independent loads produce a and b, and an addition consumes both. The addition cannot execute before its operands are available. The loads may be issued in either order if memory and ordering rules permit. Issuing them early can overlap latency, but it also keeps their results live for longer.

Now place a potentially aliasing store between the loads. The scheduler cannot freely move a load across that store. It needs a justification that the relevant memory behavior remains unchanged. Calls, volatile accesses and atomic ordering can add further restrictions.

A scheduling model estimates operation latency, throughput and resource use. Latency is the delay before a dependent operation can use a result. Throughput concerns the rate at which operations can be started or completed. An instruction with high latency can still have good throughput when independent instances overlap.

## Inspecting the result

Save the IR above in indexed.ll and request assembly for a fixed target.

```sh
llc -mtriple=x86_64-linux-gnu indexed.ll -o indexed.s
```

Inspect the function's argument registers, memory operand and return. The target must be supported by the installed LLVM build. Machine IR in chapter 24 exposes the representation used to study later backend decisions. For performance conclusions, inspect the actual output and measure on the intended processor.

## A scheduling model in numbers

Assume an illustrative processor where a load has four cycles of latency and an addition has one. Two independent loads produce a and b, then an addition consumes both. Assume the machine can issue both loads in adjacent cycles and that neither misses in cache.

| Cycle | Operation issued | Result available |
| --- | --- | --- |
| 0 | Load a | 4 |
| 1 | Load b | 5 |
| 5 | Add a and b | 6 |

The addition must wait until both inputs are available. Issuing the second load early overlaps its latency with the first. The numbers describe a simplified model, not a measured processor.

Now suppose a store may overlap the second load. The scheduler needs a memory-dependence reason before moving that load across the store. Even when moving it is legal, the earlier definition can lengthen a live range and increase pressure on registers.

The compiler's scheduling model is an approximation. Cache misses, execution-port contention and the surrounding instruction stream can change the observed behavior. A performance investigation should connect the chosen schedule to measured target behavior.

---

**[← Previous](14-targets-and-assembly.md) · [Index](README.md) · [Next →](16-debugging-and-reduction.md)**
