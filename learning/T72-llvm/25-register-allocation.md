**[LLVM textbook](README.md) / 25 · Register allocation / Entry 26 of 35**

**[← Previous](24-machine-ir.md) · [Index](README.md) · [Next →](26-abi-and-objects.md)**

---

# 25 · Register allocation

**Stage** — A · Advanced study

Register allocation assigns machine-level values to a finite set of physical registers. When values compete for the same resources, the compiler may split live ranges, insert copies or move values through stack slots. The choices influence execution time and code size.

## Liveness

A value is live at a point if its current value may be used along a later path before being replaced. Liveness is a backward data-flow problem. For a basic block, live-out is the union of successor live-in sets. Live-in contains values used before definition in the block, plus live-out values not defined there.

```text
LiveOut(B) = union of LiveIn(S) for successors S
LiveIn(B)  = Use(B) union (LiveOut(B) minus Def(B))
```

Iterate until the sets stop changing. Within a block, walk instructions backward, removing definitions and adding uses. Machine-level details such as partial registers and implicit operands complicate this simplified account.

## A worked allocation

Consider a straight-line sequence with three values.

| Step | Instruction | Live immediately afterward |
| --- | --- | --- |
| 1 | a = load p | a |
| 2 | b = load q | a, b |
| 3 | c = a + b | c |
| 4 | return c | none |

Assume the address operands have already been accounted for and the target permits the result to overwrite a dead input. Two available registers can hold a and b. After the addition, the register holding a can hold c. The two inputs must coexist immediately before the addition, but c need not occupy a third register afterward.

Now introduce a later use of a.

| Step | Instruction | Live immediately afterward |
| --- | --- | --- |
| 1 | a = load p | a |
| 2 | b = load q | a, b |
| 3 | c = a + b | a, c |
| 4 | d = c + a | d |
| 5 | return d | none |

The first addition cannot destroy the only copy of a because step 4 still needs it. The allocator can use another register for c, or reuse b's register if b is dead and the instruction form permits that overlap. A target's tied operands can require a copy to make the preferred assignment possible.

## Interference and constraints

Two values interfere when their live ranges overlap in a way that prevents sharing a physical register. A simplified interference graph represents values as nodes and conflicts as edges. Assigning registers resembles coloring the graph, with the available colors restricted by register classes and reserved registers.

Real targets add constraints. Some instructions require particular registers. Subregisters can overlap. Calls clobber caller-saved registers. A value live across a call must survive that clobber, perhaps in a callee-saved register or a stack slot. Saving a callee-saved register also has a cost.

## Spilling and splitting

Suppose three values remain live across a region but only two suitable registers are available. The allocator can store one value to a spill slot and reload it near a later use. This creates memory traffic and may lengthen a critical dependency chain.

Splitting lets a value occupy different locations in different regions. A value used frequently in a loop can remain in a register inside the loop while being spilled on a less frequently executed path. The decision depends on estimated execution frequency, available registers and target costs.

A spill slot needs suitable size and alignment. A reload creates a value that must itself be allocated. The allocator may need further iterations or target-specific handling to satisfy all constraints.

## Coalescing

A copy from one virtual register to another can disappear if both receive the same physical register and their constraints permit it. Coalescing can reduce instruction count, but merging live ranges can create additional interference. An aggressive merge can therefore make allocation harder.

## Reading final code

Inspect a function before and after allocation using the MIR techniques in chapter 24. Follow each value's live range, the physical register choices and any inserted stack traffic. A stack store can also save a callee-saved register or initialize a local object. Determine its role from surrounding instructions and machine function information.

LLVM's allocators use heuristics and target information beyond the simplified graph described here. The central tradeoff remains the same. A good assignment satisfies the machine's constraints while avoiding expensive movement on important execution paths.

## Solving liveness across a loop

Consider a simplified machine-level graph with entry E, header H, body B and exit X. E defines a and jumps to H. H tests a condition using a and branches to B or X. B computes a new a from the old a and jumps to H. X returns a. Treat this as a non-SSA variable-level illustration, with other operands omitted.

The local sets record uses before a definition and definitions within each block.

| Block | Use | Def | Successors |
| --- | --- | --- | --- |
| E | empty | a | H |
| H | a | empty | B, X |
| B | a | a | H |
| X | a | empty | none |

Initialize all live-in and live-out sets to empty. For each block, live-out is the union of successor live-in sets. Live-in is local use plus live-out minus local definitions. Repeat until no set changes.

The return in X makes a live on entry to X. H must therefore have a live on exit along the edge to X. B also uses a before redefining it, so a is live on entry to B. The back edge makes a live on exit from B once H's live-in is known. E defines a before H needs it, so a need not be live on entry to E.

In the fixed point, H and B both have a live on entry and exit. X has a live on entry and nothing live on exit. E has nothing live on entry and a live on exit. A single traversal in an unfavorable order can miss the back-edge information.

LLVM's machine representations can use virtual registers and more detailed value-number information. The simplified sets explain the data-flow dependency. Real allocation must also respect register classes, instruction constraints and overlapping physical registers.

## A call changes the allocation

Imagine two values a and b remain live across a call. The target has two caller-saved registers and one callee-saved register available to this example. Keeping a in the callee-saved register requires preserving that register's incoming value. Keeping b in a caller-saved register requires moving or spilling b before the call and restoring it afterward.

An alternative spills both values. The cheaper choice depends on whether the callee-saved register is already saved, the call frequency and the cost of memory operations. A frequently executed loop can make a one-time save preferable to repeated spills. The allocator estimates these costs from the available target and execution-frequency information.

---

**[← Previous](24-machine-ir.md) · [Index](README.md) · [Next →](26-abi-and-objects.md)**
