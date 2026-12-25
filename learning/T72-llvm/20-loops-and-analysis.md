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

## Trip counts and exit conditions

Consider a loop that starts i at zero, tests i less than n, and increments i by one. For a small positive n, the body executes n times. For n equal to zero, it executes no times.

```llvm
define i32 @sum_indices(i32 %n) {
entry:
  br label %test
test:
  %i = phi i32 [ 0, %entry ], [ %next, %body ]
  %sum = phi i32 [ 0, %entry ], [ %updated, %body ]
  %more = icmp slt i32 %i, %n
  br i1 %more, label %body, label %exit
body:
  %updated = add i32 %sum, %i
  %next = add i32 %i, 1
  br label %test
exit:
  ret i32 %sum
}
```

For n equal to 4, the body adds 0, 1, 2 and 3, returning 6. The sum uses wrapping i32 arithmetic. The mathematical formula n(n-1)/2 needs care if used as a replacement, because intermediate multiplication can overflow at a different point from the original computation.

## Loop transformations

Unrolling duplicates part of the body to reduce branch overhead and expose independent operations. An unrolled loop must handle counts that are not multiples of the unroll factor. A remainder loop or guarded tail can process the final iterations.

A transformation must preserve exits and any effects performed by the body. Moving a load outside a loop can be invalid when the loop executes zero times and the pointer is not valid for a load. A guard can sometimes make the motion legal, at the cost of additional control flow.

Scalar Evolution can derive symbolic properties of induction variables. Its conclusions depend on predicates and overflow assumptions. A recurrence describing an index does not by itself prove that every access using that index is within bounds.

[Course index](README.md)
