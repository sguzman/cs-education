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

[Course index](README.md)
