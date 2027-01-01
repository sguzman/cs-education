**[LLVM · Formal academic edition](README.md) / 20 · Loop analysis / Entry 21 of 35**

**[← Previous](19-alias-analysis.md) · [Index](README.md) · [Next →](21-pass-manager.md)**

---

# 20 · Loop analysis

**Stage** — A · Advanced study

A loop introduces a path by which control may return to a previously visited block. LLVM's loop analyses identify natural loops with headers and back edges. A loop header dominates the blocks belonging to the natural loop.

A loop may contain an induction variable that changes by a fixed amount on each iteration. Scalar Evolution can describe some such values symbolically. A simple sequence starting at zero and increasing by one can be represented as a recurrence.

Loop-invariant code motion can move computations out of a loop when the operands and semantics permit it. An invariant expression is not automatically safe to execute before the loop. A loop with zero iterations would previously have skipped the expression entirely.

Loop transformations also affect exits, phi nodes and cached analyses. Tracking these relationships is as important as changing the instruction that motivated the transformation.

## A simple recurrence

An index beginning at zero and increasing by one yields the sequence 0, 1, 2, 3 and so forth. Scalar Evolution can represent some induction variables as recurrences, subject to the IR's arithmetic semantics.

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

Unrolling duplicates part of the loop body to reduce branch overhead and expose independent operations. An unrolled loop must handle counts that are not multiples of the unroll factor. A remainder loop or guarded tail can process the final iterations.

A transformation must preserve exits and any effects performed by the body. Moving a load outside a loop can be invalid when the loop executes zero times and the pointer is not valid for a load. A guard can sometimes make the motion legal, at the cost of additional control flow.

Scalar Evolution can derive symbolic properties of induction variables. Its conclusions depend on predicates and overflow assumptions. A recurrence describing an index does not by itself prove that every access using that index is within bounds.

## Deriving a loop's behavior

For the sum-indices function, the loop header carries two values. At entry, the index and sum are both zero. After one body execution, the index is one and the sum remains zero. After the next execution, the index is two and the sum is one. The next execution produces index three and sum three.

| Header visit | Index | Sum | Continue when n = 3 |
| --- | ---: | ---: | --- |
| 1 | 0 | 0 | yes |
| 2 | 1 | 0 | yes |
| 3 | 2 | 1 | yes |
| 4 | 3 | 3 | no |

An invariant is a statement that holds at each relevant point. Here, for the small nonoverflowing example, the sum at the header is the sum of the integers strictly below the current index. Initialization establishes the invariant. One body execution adds the current index and increments it, preserving the statement. The exit condition then connects the invariant to the result.

## Fixed-width arithmetic

The sum in the actual IR has a fixed width, whilst a mathematical account may express its value by a congruence. A mathematical proof can instead state that the accumulated value is congruent to the mathematical sum modulo 2 to the power 32. This formulation accommodates wrapping arithmetic.

Replacing the loop with a closed formula requires care. Multiplication followed by division in a fixed-width type may lose information before division. A wider intermediate or another justified formulation may be required.

Loop transformations use these facts to reason about iteration counts and dependencies. A correct transformation must account for zero iterations, exits and arithmetic constraints as well as the common positive case.

## Identifying a natural loop

Suppose entry branches to header, header branches to body or exit, and body branches back to header. Header dominates body. The edge from body to header is a back edge, and the natural loop includes the header and blocks that can reach the back-edge source without passing through the header again.

A loop may have several back edges or exits. A control-flow graph can also be irreducible, with a cyclic region entered at multiple points. Such a region does not necessarily have a single dominating header and cannot simply be treated as one natural loop.

## Induction and trip counts

```llvm
define i32 @sum(ptr %a, i64 %n) {
entry:
  br label %header
header:
  %i = phi i64 [ 0, %entry ], [ %next, %body ]
  %acc = phi i32 [ 0, %entry ], [ %sum, %body ]
  %more = icmp ult i64 %i, %n
  br i1 %more, label %body, label %exit
body:
  %p = getelementptr i32, ptr %a, i64 %i
  %v = load i32, ptr %p, align 4
  %sum = add i32 %acc, %v
  %next = add i64 %i, 1
  br label %header
exit:
  ret i32 %acc
}
```

Assume n is a valid array length and the pointer supports each access. The induction variable starts at zero and increases by one on each body execution. With n equal to three, the body visits indices 0, 1 and 2, then the header exits at 3. With n equal to zero, the body never executes and the result is zero.

Scalar evolution can describe certain values as recurrences, including an initial value and a step. Its ability to derive a trip count depends on the exit condition and facts about overflow. A syntactically simple increment is insufficient when wraparound could change termination.

Loop transformations must also respect memory dependencies. Unrolling replicates body operations and reduces branch overhead, but increases code size. Vectorization can combine iterations when the dependence and numerical rules allow it. The fact that two iterations use different indices does not establish independence if their pointers can overlap.


## Deriving a trip count

Take a loop with an integer induction variable initialized to 2, incremented by 3 and tested against 12 before each iteration. Assume mathematical integer arithmetic, or a fixed-width representation for which the relevant operations do not overflow.

The body sees 2, 5, 8 and 11. The next value is 14, which fails the test. There are four body executions. For an initial value a, positive step d and strict upper bound b, the count under these assumptions is zero when a is at least b. Otherwise it is the ceiling of (b − a) / d.

The assumptions are part of the derivation. A signed comparison and an unsigned comparison can disagree on the same bits. A wrapping increment can invalidate the monotonicity argument. An early exit from the body can shorten the actual execution. Scalar evolution represents supported recurrences and derives facts only where its reasoning applies.

## Dependences between iterations

Consider a loop assigning `a[i] = a[i - 1] + 1` for increasing i, starting at 1. Iteration i reads the value written by iteration i − 1. With initial a[0] equal to 10, the next values become 11, 12 and 13. Computing all iterations independently from the original array could give different results.

A loop that writes `out[i] = in[i] + 1` can be easier to vectorize when the relevant input and output ranges are disjoint. If out overlaps in, the relationship between iterations may change. A compiler can sometimes use a runtime overlap check and select a safe scalar path when the vectorized path's assumptions do not hold.

## Unrolling and its remainder

For a loop of ten elements and an unroll factor of four, two full groups cover indices 0–3 and 4–7. A remainder handles 8 and 9. The transformed loop must avoid loading indices 10 and 11. For fewer than four elements, the full-group loop may execute zero times.

Unrolling can reduce branch overhead and expose independent operations. It can also increase code size and register pressure. A legality argument establishes that the same required effects occur in the correct order. A cost model then estimates whether the larger body is worthwhile.

## Analytical synthesis

A recurrence describes how an induction value changes between iterations, whilst a trip count depends upon the exit condition and arithmetic assumptions. Unrolling must preserve the work of any remaining iterations and the order of dependent memory effects.

---

**[← Previous](19-alias-analysis.md) · [Index](README.md) · [Next →](21-pass-manager.md)**
