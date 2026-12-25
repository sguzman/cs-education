# 12 · Optimization legality

**Stage** — B · Independent application

An optimization is useful only when it preserves the behavior required by LLVM's semantics. A transformation may remove choices permitted by an original program, but it cannot introduce behavior forbidden for a defined execution.

## Integer arithmetic

Unflagged integer addition wraps at the bit width. Flags such as `nsw` and `nuw` state that a particular kind of overflow does not occur. Violating such a flag can produce poison. A pass must establish the flag's precondition before introducing it.

```llvm
%wrapped = add i8 %x, 1
%checked = add nsw i8 %x, 1
```

For a signed input of 127, the first instruction produces the bit pattern for -128. The second produces poison because signed overflow occurs. The instructions cannot be substituted freely.

## Speculation

Moving an instruction before a branch may cause it to execute on paths where it previously did not. Arithmetic with no problematic inputs can often be speculated. A division whose denominator might be zero requires additional reasoning.

## Profitability

A legal transformation may still be slower. Duplicating a computation can reduce a dependency chain while increasing code size and register pressure. Profitability depends on the target and workload. Measure representative programs and keep correctness arguments separate from performance estimates.

## A counterexample to a tempting rewrite

Replacing signed division by two with arithmetic right shift by one seems natural. For 6 both give 3. For -3, signed division gives -1 because it rounds toward zero. Arithmetic shift gives -2 because the sign-extended bit pattern corresponds to rounding downward.

A range analysis proving the input nonnegative can justify the simpler rewrite. Without that proof, the transformation needs a correction or a different implementation.

The counterexample is small enough to reason about by hand. It exposes the precise missing precondition, which is more useful than a general claim that the optimization sometimes fails.

## Legality depends on the input domain

Consider replacing `sdiv i32 %x, 2` with `ashr i32 %x, 1`. The division rounds toward zero. The arithmetic shift rounds negative odd values downward. For x equal to -3, division returns -1 while the shift returns -2.

If analysis proves x is nonnegative, the replacement agrees on every permitted ordinary integer input. Without that fact, the rewrite is invalid. A different implementation can account for the sign before shifting, but its own intermediate operations must also obey LLVM's semantics.

This example separates three questions. Does the rewrite produce valid IR? Does it preserve the permitted behavior? Does the target execute it efficiently? A positive answer to one does not establish the others. The backend may already lower division by a constant efficiently, so a manual rewrite can add complexity without improving runtime.

[Course index](README.md)
