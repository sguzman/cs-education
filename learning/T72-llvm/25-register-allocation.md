**[LLVM textbook](README.md) / 25 · Register allocation / Entry 26 of 35**

**[← Previous](24-machine-ir.md) · [Index](README.md) · [Next →](26-abi-and-objects.md)**

---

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

## A worked allocation timeline

Suppose a function computes a, b and c, then uses a and b to form d, and finally combines d with c. Immediately after c is computed, all three initial values are live. With two suitable registers, the allocator must choose a spill, a recomputation or another legal representation.

Consider keeping a and b in registers and spilling c. The sequence stores c to a stack slot, computes d from a and b, then reloads c. After computing d, a and b may be dead. Their registers can be reused. This example shows why liveness is a property of program points rather than a count of source variables.

## Coalescing and constraints

A copy between two virtual registers may disappear when their live ranges do not interfere and their register classes are compatible. Assigning both to the same physical register makes the copy unnecessary. If their ranges overlap with different values, the assignment would destroy information.

Calls complicate the assignment. A value needed after a call cannot simply remain in a register the callee may overwrite. The allocator can use a preserved register, save and restore the value, or recompute it if legal. Saving a callee-saved register can itself require function prologue and epilogue work.

## Reading the final result

Compare the machine representation before allocation with the assembly afterward. A stack access introduced between these points may be a spill. A stack access already present may correspond to a source-level local or an ABI requirement.

A hot loop changes the cost model. A reload executed on every iteration can be much more expensive than a save performed once at entry. Allocation heuristics estimate execution frequency and instruction costs. The final decision should be evaluated on the target with representative workloads.

## A live-range example

Suppose a block computes a and b, then c = a + b, then returns c. Both a and b are live immediately before the addition. Once the addition consumes them, their ranges can end if they have no later uses. If the target permits a result to overwrite one input, the same physical register can hold c afterward.

Add a call between the definitions and the addition. Both values now live across the call. A caller-saved register may be clobbered, so the allocator needs a preserved register or a spill and reload. The source expression has not changed, yet the allocation problem has.

## Interference and splitting

Two simultaneously live values that require the same register class generally cannot occupy the same physical register. An interference graph can represent values as nodes and overlapping live ranges as edges. Assigning physical registers resembles graph coloring, subject to target constraints and reserved registers.

When registers are scarce, an allocator can split a live range and place part of it in memory. Spill choices influence runtime because loads and stores in a hot loop can be much more expensive than similar operations on a cold path. LLVM's production allocators use heuristics and additional representations beyond this simplified graph.

A spill slot also needs an appropriate size and alignment. Stack traffic in assembly can come from spills, saved registers or local objects, so inspect surrounding instructions before assigning a cause.

---

**[← Previous](24-machine-ir.md) · [Index](README.md) · [Next →](26-abi-and-objects.md)**
