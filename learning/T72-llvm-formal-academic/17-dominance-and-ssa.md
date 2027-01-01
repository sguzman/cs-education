**[LLVM · Formal academic edition](README.md) / 17 · Dominance and SSA construction / Entry 18 of 35**

**[← Previous](16-debugging-and-reduction.md) · [Index](README.md) · [Next →](18-poison-and-undefined-behavior.md)**

---

# 17 · Dominance and SSA construction

**Stage** — A · Advanced study

Static single assignment gives each value one definition in the text of a function, although that definition may execute repeatedly. A loop can still compute a new value on every iteration because an instruction can execute repeatedly. The static definition is unique in the program text, while its dynamic result can differ between executions.

Dominance determines where a definition is available along every path from entry. The relation underlies the placement of merge values, the checking of IR and the justification of certain movements of computations.

## Dominance as a graph property

A block D dominates a reachable block U if every path from the function entry to U passes through D. Every block dominates itself. The entry dominates every reachable block. Dominance depends on the graph, including edges that may be unlikely in practice.

Consider this control-flow graph.

![Control flow graph for dominance example](../T72-llvm/assets/17-dominance-and-ssa-1.png)

Left dominates itself, but it cannot dominate Join. The path through Right reaches Join without visiting Left. Join dominates Exit because every path to Exit passes through Join.

A definition in a block which dominates a use is available along every path to that use, provided that instruction order within a block is respected. Phi operands are checked upon their incoming edges. Thus a definition in Left may supply the Left-to-Join operand even though Left does not dominate Join.

## Computing dominator sets

A simple algorithm associates a set Dom(B) with each reachable block B. Set Dom(Entry) to {Entry}. Initialize every other set to all reachable blocks. Repeatedly apply this rule until no set changes.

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

Intersection is essential to the calculation. A union would admit the false conclusion that Left dominates Join merely because one path passes through Left. Beginning with the larger sets, the algorithm removes unsupported candidates until convergence. Cycles may require several rounds, whilst unreachable blocks require separate treatment because dominance is defined in relation to entry.

The immediate dominator is the closest strict dominator of a block. For Join it is Entry, and for Exit it is Join. Connecting each block to its immediate dominator produces the dominator tree, which is distinct from the graph of possible control transfers.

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

The phi selects the value associated with the predecessor which transferred control. No comparison is executed at the join to make this selection. LLVM requires the phi instructions to precede the ordinary instructions of their block.

The dominance frontier of D comprises blocks for which D dominates a predecessor but does not strictly dominate the block itself. Join lies in the frontier of Left. At such a point, a definition arriving from Left may meet a definition arriving along another path.

A classical placement procedure begins with the blocks which define x and examines their dominance frontiers for candidate phi instructions. Since a newly inserted phi is itself a definition, its frontier may require further examination. The procedure continues until no additional placement is needed. Pruned SSA employs liveness to avoid a phi where x cannot be used before it is overwritten.

## Renaming definitions

After the merge values have been placed, the dominator tree may be traversed with a stack of current definitions for each source variable. On entry to a block, push its phi definitions. Process ordinary instructions in order, replacing reads with the current stack top and pushing each new definition. For each outgoing edge, fill the corresponding incoming operand in successor phis. Visit dominator-tree children, then pop definitions introduced in this block.

The stack restores the definition visible in the parent when traversal proceeds to a sibling. Without this restoration, a definition from Left might incorrectly appear in Right. The resulting IR could fail dominance verification or, if another valid value were substituted, silently compute an incorrect result.

## The loop header

A loop header may require a merge between the initial value and one supplied by a later iteration.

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

For n equal to 2, the first entry supplies 0. The body computes 1 and returns to the header, which selects 1 before the body computes 2. On the final visit the header selects 2 and exits. The one static phi instruction has thus been executed three times.

The header lies in its own dominance frontier because it dominates the back-edge predecessor but does not strictly dominate itself. This explains why frontier-based placement naturally finds loop-carried values.

## Promotion from memory

A frontend can initially represent a mutable local with an entry-block allocation and loads and stores. LLVM's mem2reg pass promotes eligible allocations, using control-flow information to construct SSA values. Direct promotion requires suitable uses of the allocation; passing its address to an arbitrary function can prevent it.

The distinction between a source variable and a storage location is important. A source variable can change while its optimized representation consists entirely of SSA values. Conversely, an address observable by other code can require storage to remain.

To inspect the result, save an eligible allocation example from chapter 05 as increment.ll and run

```sh
opt -S -passes='mem2reg,verify' increment.ll -o promoted.ll
```

Inspect the removed loads and stores and the values that replace them. Promotion must preserve the behavior of the original memory-based function. The verifier checks structural invariants of the result, including dominance and phi predecessor relationships.

## Analytical synthesis

Dominance provides the graph property needed to establish whether a definition is available at a use. Phi inputs are associated with incoming edges, and construction of SSA must account for the definitions reaching those edges.

---

**[← Previous](16-debugging-and-reduction.md) · [Index](README.md) · [Next →](18-poison-and-undefined-behavior.md)**
