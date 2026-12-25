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

[Course index](README.md)
