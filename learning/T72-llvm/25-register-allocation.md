# 25 · Register allocation

**Stage** — A · Advanced study

Register allocation maps virtual registers to a limited set of physical registers. A value is live over the region in which its current value may still be used. Overlapping live ranges may compete for the same register class.

Consider two independent values that are both needed by a later addition. They must remain available until the addition executes. If the target has insufficient registers, the allocator may spill a value to a stack slot and reload it later.

Spilling adds memory traffic. Splitting live ranges can reduce pressure by allowing a value to occupy different locations at different points. Calls introduce further constraints because some registers may be overwritten by the callee.

The best allocation depends on the target and execution frequency. A spill inside a frequently executed loop can matter more than one on a rarely taken path.

## A small interference example

Suppose a function computes a, then b, then c, and finally uses all three. At the final operation, all three values are live. If only two suitable registers are available, the allocator needs another strategy, such as spilling one value.

```mermaid
flowchart LR
  A["a live"] --- B["b live"]
  B --- C["c live"]
  A --- C
```

The edges represent overlapping live ranges in this simplified example. Actual allocators also consider register classes, instruction constraints and spill costs.

A spill may store a value to a stack slot and reload it near a use. The cost depends on execution frequency. Spilling inside a hot loop can be expensive even when the function contains only one static spill instruction.

## An allocation example

Suppose a block computes a, b and c, then uses all three in a later operation. Immediately before that operation, all three values are live. If the available register class has only two registers, at least one value must be represented differently or recomputed.

A spill stores a value to a stack slot and reloads it when needed. If c is inexpensive to recompute, rematerialization may avoid the store and reload. If c depends on an expensive operation, retaining it may be preferable.

Live ranges can overlap only in part of a function. Splitting a range lets the allocator choose different locations in different regions. For example, a value needed across a call might move to a preserved register before the call and return to another register afterward.

The cost is not simply the number of spilled values. A reload inside a loop that runs a million times can dominate a reload on a rare error path. Allocation heuristics estimate such frequencies. Inspecting the final assembly reveals where stack traffic remains, while measurements establish whether that traffic matters on the target.

## Working through register pressure

Consider three values a, b and c that must remain available until a later operation. At a point where all three are live, a machine with only two suitable registers cannot keep all of them in registers at once.

One allocation stores c in a stack slot. It keeps a and b in registers, then reloads c when a register becomes available. If the final instruction requires three register operands simultaneously, the target may need a different instruction sequence. Some targets permit a memory operand, and others require a separate load.

The allocator's decision depends on where uses occur. Suppose c is used once after a long region, while a and b are used repeatedly in a loop. Spilling c outside the loop can be cheaper than repeatedly loading a or b within it.

## Live ranges and interference

A live range covers the program points where a value may still be needed. Two ranges interfere when they require distinct values at the same time and cannot share a register. Register classes and instruction constraints further restrict possible assignments.

A simplified interference graph has one node per range and an edge between interfering ranges. Assigning registers resembles graph coloring. Real allocators also split ranges, coalesce copies and account for target-specific constraints.

A call can clobber caller-saved registers. A value live across the call must be preserved through a suitable register, a spill or another legal strategy. The calling convention determines which registers are preserved.

## Interpreting a spill

A stack access in assembly may be a spill, a source-level local or part of call setup. Compare the machine representation before and after allocation to identify its origin. A single static spill in a hot loop can execute many times. Measure the relevant workload before concluding that removing it improves performance.

[Course index](README.md)
