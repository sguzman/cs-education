# 18 · Poison and undefined behavior

**Stage** — A · Advanced study

LLVM distinguishes ordinary values from special semantic cases such as poison. Poison can arise from violating an instruction's promised conditions, including signed overflow on an addition marked `nsw`.

An unflagged `add i8 127, 1` produces the bit pattern 128. An `add nsw` for the same inputs produces poison. This difference matters when a transformation introduces flags based on assumptions that have not been established.

Poison may propagate through computations. Certain uses, such as a branch condition, can trigger undefined behavior. The exact rules depend on the instruction. The `freeze` instruction can turn poison or undef into a fixed arbitrary value for that dynamic execution, but it does not establish a particular intended value.

Correct transformations must account for these cases in addition to ordinary arithmetic. A proof based only on mathematical integers can miss the finite-width and poison semantics of IR.

[Course index](README.md)
