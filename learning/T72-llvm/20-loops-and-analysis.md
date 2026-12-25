# 20 · Loop analysis

**Stage** — A · Advanced study

Loops introduce repeated control flow. LLVM's loop analyses identify natural loops with headers and back edges. A loop header dominates the blocks belonging to the natural loop.

A loop may contain an induction variable that changes by a fixed amount on each iteration. Scalar Evolution can describe some such values symbolically. A simple sequence starting at zero and increasing by one can be represented as a recurrence.

Loop-invariant code motion can move computations out of a loop when the operands and semantics permit it. An invariant expression is not automatically safe to execute before the loop. A loop with zero iterations would previously have skipped the expression entirely.

Loop transformations also affect exits, phi nodes and cached analyses. Tracking these relationships is as important as changing the instruction that motivated the transformation.

[Course index](README.md)
