# 18 · Poison and undefined behavior

**Stage** — A · Advanced study

LLVM distinguishes ordinary values from special semantic cases such as poison. Poison can arise from violating an instruction's promised conditions, including signed overflow on an addition marked `nsw`.

An unflagged `add i8 127, 1` produces the bit pattern 128. An `add nsw` for the same inputs produces poison. This difference matters when a transformation introduces flags based on assumptions that have not been established.

Poison may propagate through computations. Certain uses, such as a branch condition, can trigger undefined behavior. The exact rules depend on the instruction. The `freeze` instruction can turn poison or undef into a fixed arbitrary value for that dynamic execution, but it does not establish a particular intended value.

Correct transformations must account for these cases in addition to ordinary arithmetic. A proof based only on mathematical integers can miss the finite-width and poison semantics of IR.

## A flag changes the contract

For `i8`, the signed range is -128 through 127. Adding one to 127 with an ordinary add yields the bit pattern for -128. Adding one with `nsw` produces poison.

```llvm
%a = add i8 127, 1
%b = add nsw i8 127, 1
```

The first result is a concrete bit pattern. The second is poison. Poison is not an immediate trap at the instruction. It can propagate, and certain uses can cause undefined behavior. For example, branching on poison is undefined.

A transformation that inserts `nsw` into an arbitrary addition may introduce poison on a previously defined input. A range proof that excludes signed overflow can justify the flag. The distinction also explains why replacing LLVM arithmetic with mathematical integer arithmetic in a proof requires explicit range assumptions.

[Course index](README.md)
