# 20 · Loop analysis

**Stage** — A · Advanced study

Loops introduce repeated control flow. LLVM's loop analyses identify natural loops with headers and back edges. A loop header dominates the blocks belonging to the natural loop.

A loop may contain an induction variable that changes by a fixed amount on each iteration. Scalar Evolution can describe some such values symbolically. A simple sequence starting at zero and increasing by one can be represented as a recurrence.

Loop-invariant code motion can move computations out of a loop when the operands and semantics permit it. An invariant expression is not automatically safe to execute before the loop. A loop with zero iterations would previously have skipped the expression entirely.

Loop transformations also affect exits, phi nodes and cached analyses. Tracking these relationships is as important as changing the instruction that motivated the transformation.

## A simple recurrence

A loop index starting at zero and incremented by one has the sequence 0, 1, 2, 3 and so on. Scalar Evolution can represent some induction variables as recurrences, subject to the IR's arithmetic semantics.

```llvm
%i = phi i32 [ 0, %entry ], [ %next, %body ]
%next = add i32 %i, 1
```

These instructions belong in different blocks of a complete loop. The phi selects the initial value on entry and the updated value on the back edge. The recurrence alone does not determine the trip count. The exit condition and possible wraparound also matter.

A loop-invariant load may appear safe to move outside the loop because its address does not change. A store inside the loop may alter the loaded bytes. Even without such a store, moving the load before a zero-trip loop can introduce an invalid access. Both memory dependence and execution conditions matter.

[Course index](README.md)
