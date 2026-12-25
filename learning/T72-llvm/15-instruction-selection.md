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

[Course index](README.md)
