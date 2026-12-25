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
---

**[← Previous](24-machine-ir.md) · [Index](README.md) · [Next →](26-abi-and-objects.md)**
