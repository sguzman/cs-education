# 15 · Instruction selection and scheduling

**Stage** — B · Independent application

Instruction selection maps operations to patterns supported by the target. The same IR expression can admit several machine instruction sequences.

## Combining operations

An address expression that multiplies an index by a small scale and adds a base may fit a target's addressing mode. Selecting that mode can avoid a separate arithmetic instruction. Whether the combination is available depends on the architecture and the exact operands.

## Dependencies

A scheduler considers dependencies between machine instructions. If an instruction consumes the result of another, it cannot execute before the value is available. Independent instructions may be reordered when doing so preserves observable behavior.

A processor can have different latencies and execution resources for different operations. Scheduling models estimate these costs. Estimates guide the compiler, but actual performance depends on the processor and surrounding code.

## Reading assembly

Start with the function interface and identify argument locations. Follow the instructions that compute the return value. Then account for stack adjustments, saved registers and calls. This order makes the machine-level bookkeeping easier to distinguish from the computation.

## Addressing modes

An expression that reads element i from a four-byte array computes a base address plus four times the index. On x86-64, a suitable addressing mode can represent a base, scaled index and displacement in a memory operand.

Another target may require separate address arithmetic. The source computation remains the same, but the selected instruction sequence differs.

Instruction selection considers available patterns and target constraints. Scheduling then considers dependencies and resource costs. Counting instructions alone cannot determine which sequence is faster on a particular processor.

## Selection and scheduling in a dependency graph

Suppose IR loads two independent values and adds them. The addition depends on both loads. The loads may be scheduled in either order when memory semantics permit it. The addition must wait for both results.

```mermaid
flowchart TD
  A["Load a"] --> C["Add"]
  B["Load b"] --> C
  C --> D["Return"]
```

Instruction selection chooses target operations for these nodes. A target may support an instruction that combines a memory operand with arithmetic. Whether this is profitable depends on the target's constraints and scheduling model.

Scheduling seeks a legal order that uses available execution resources well. Moving a load earlier may hide latency, but it can also keep its result live for longer and increase register pressure. The allocator may then need to spill another value. This interaction explains why locally attractive scheduling choices can have costs later.

## Following instruction selection

Suppose the IR computes the address of an element, loads it and adds a second integer.

```llvm
%p = getelementptr i32, ptr %base, i64 %index
%v = load i32, ptr %p, align 4
%r = add i32 %v, %extra
```

For a target with four-byte i32 elements, the address calculation scales the index by four. On x86-64, a load can often encode a base and scaled index in its memory operand. An arithmetic instruction may also accept a memory operand. AArch64 has different addressing and instruction constraints. The selector chooses among legal target patterns.

The IR's three instructions do not imply three machine instructions. A pattern may cover several IR operations. Conversely, one IR operation may need several machine instructions when the target lacks a direct operation of the required width.

## Scheduling and pressure

Imagine two independent loads feeding an addition. Issuing both loads early can allow their latency to overlap. Their results must then remain live until the addition. If many such values are live at once, register pressure increases.

A scheduler must respect data dependencies and relevant memory ordering. Two loads can often be reordered, but a load and a possibly overlapping store require more reasoning. Calls, volatile operations and atomic ordering can constrain the schedule further.

A target scheduling model estimates latency and resource use. It cannot know every runtime condition, such as whether a particular load misses in cache. Compare alternative schedules using the same processor, workload and measurement method. Instruction count alone is a weak proxy for execution time.

[Course index](README.md)
