**[LLVM textbook](README.md) / 17 · Dominance and SSA construction / Entry 18 of 35**

**[← Previous](16-debugging-and-reduction.md) · [Index](README.md) · [Next →](18-poison-and-undefined-behavior.md)**

---

# 17 · Dominance and SSA construction

**Stage** — A · Advanced study

Static single assignment (SSA) gives each value one definition. A loop can still compute a new value on every iteration because an instruction can execute repeatedly. The static definition is unique in the program text, while its dynamic result can differ between executions.

Dominance tells us where a definition is available. It is the foundation for placing merge values, checking IR and moving computations safely.

## Dominance as a graph property

A block D dominates a reachable block U when every path from the function entry to U passes through D. Every block dominates itself. The entry dominates every reachable block. Dominance depends on the graph, including edges that may be unlikely in practice.

Consider this control-flow graph.

```mermaid
flowchart TD
  E["Entry"] --> L["Left"]
  E --> R["Right"]
  L --> J["Join"]
  R --> J
  J --> X["Exit"]
```

Left dominates itself, but it cannot dominate Join. The path through Right reaches Join without visiting Left. Join dominates Exit because every path to Exit passes through Join.

A definition in a block that dominates a use is available along every path to that use, provided instruction ordering within the same block is respected. Phi operands are checked on their incoming edges. A definition in Left can supply the Left-to-Join operand even though Left does not dominate Join.

## Computing dominator sets

A simple algorithm maintains a set Dom(B) for each reachable block B. Set Dom(Entry) to {Entry}. Initialize every other set to all reachable blocks. Repeatedly apply this rule until no set changes.

```text
Dom(B) = {B} union intersection(Dom(P) for each predecessor P of B)
```

For the graph above, the fixed point is

| Block | Dominators |
| --- | --- |
| Entry | Entry |
| Left | Entry, Left |
| Right | Entry, Right |
| Join | Entry, Join |
| Exit | Entry, Join, Exit |

The intersection is essential. A union would incorrectly claim that Left dominates Join merely because one path goes through Left. Starting with large sets and removing unsupported candidates yields the result after convergence. Cycles may require several rounds. Unreachable blocks need separate treatment because the definition refers to paths from entry.

The immediate dominator is the closest strict dominator of a block. For Join it is Entry. For Exit it is Join. Connecting each block to its immediate dominator gives the dominator tree, a structure distinct from the control-flow graph.

## Placing merge values

Suppose a source variable x starts at zero. Left assigns 10; Right leaves it unchanged. Exit returns x. At Join, neither the definition in Left nor a single replacement constant can describe both paths.

```llvm
define i32 @conditional(i1 %flag) {
entry:
  br i1 %flag, label %left, label %right
left:
  br label %join
right:
  br label %join
join:
  %x = phi i32 [ 10, %left ], [ 0, %right ]
  ret i32 %x
}
```

The phi selects an incoming value according to the predecessor that transferred control. It does not execute a comparison at the join. LLVM requires phi instructions at the beginning of a block, before ordinary instructions.

The dominance frontier of D contains blocks where D dominates a predecessor but does not strictly dominate the block itself. Left has Join in its frontier. This is a place where a definition from Left can meet a definition from another path.

A classical placement algorithm starts with the blocks defining x. It visits their dominance frontiers and inserts candidate phis. A newly inserted phi is itself a definition, so its frontier may require further processing. Continue until no new placement is needed. Pruned SSA uses liveness to avoid placing a phi where x cannot be used before being overwritten.

## Renaming definitions

After placement, walk the dominator tree with a stack of current definitions for each source variable. On entry to a block, push its phi definitions. Process ordinary instructions in order, replacing reads with the current stack top and pushing each new definition. For each outgoing edge, fill the corresponding incoming operand in successor phis. Visit dominator-tree children, then pop definitions introduced in this block.

This stack discipline restores the definition visible in the parent when the traversal moves into a sibling. Without restoration, a definition from Left could incorrectly appear in Right. The resulting IR might fail dominance verification or, if a different valid value were substituted, silently compute the wrong result.

## The loop header

A loop introduces a merge between the initial value and a value from a later iteration.

```llvm
define i32 @count(i32 %n) {
entry:
  br label %header
header:
  %i = phi i32 [ 0, %entry ], [ %next, %body ]
  %more = icmp slt i32 %i, %n
  br i1 %more, label %body, label %exit
body:
  %next = add i32 %i, 1
  br label %header
exit:
  ret i32 %i
}
```

For n equal to 2, the first entry supplies 0. The body computes 1 and returns to the header. The next visit selects 1, then the body computes 2. The last header visit selects 2 and exits. The same phi instruction has three dynamic executions.

The header lies in its own dominance frontier because it dominates the back-edge predecessor but does not strictly dominate itself. This explains why frontier-based placement naturally finds loop-carried values.

## Promotion from memory

A frontend can initially represent a mutable local with an entry-block allocation and loads and stores. LLVM's mem2reg pass promotes eligible allocations, using control-flow information to construct SSA values. Direct promotion requires suitable uses of the allocation; passing its address to an arbitrary function can prevent it.

The distinction between a source variable and a storage location is important. A source variable can change while its optimized representation consists entirely of SSA values. Conversely, an address observable by other code can require storage to remain.

To inspect the result, save an eligible allocation example from chapter 05 as increment.ll and run

```sh
opt -S -passes='mem2reg,verify' increment.ll -o promoted.ll
```

Inspect the removed loads and stores and the values that replace them. Promotion must preserve the behavior of the original memory-based function. The verifier checks structural invariants of the result, including dominance and phi predecessor relationships.

---

**[← Previous](16-debugging-and-reduction.md) · [Index](README.md) · [Next →](18-poison-and-undefined-behavior.md)**
