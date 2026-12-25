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

## A legality argument with a counterexample

Consider replacing signed division by two with an arithmetic right shift by one. For positive 6, both produce 3. For negative -3, division rounds toward zero and produces -1. Arithmetic right shift preserves the sign bit and produces -2.

The counterexample identifies the missing condition. If analysis proves the input nonnegative at the instruction, the ordinary integer results agree. Without that fact, the proposed rewrite is invalid. A proof must cover every permitted input, including the cases excluded by earlier control flow.

## Flags and speculative execution

Adding `nsw` to an integer addition can create poison on signed overflow. A pass may add the flag only when the relevant no-overflow condition is justified for the operation. A fact about values on one incoming path does not automatically hold after a join.

Moving an operation out of a conditional can also change its execution domain. A division originally guarded against a zero denominator may become undefined if moved before the guard. An arithmetic instruction that merely produces unobserved poison has different speculation rules. The legality argument must identify the instruction's actual semantics.

Profitability is a separate question. Even a legal rewrite may increase code size or register pressure. Compare target output and representative measurements before attributing a performance improvement to the transformation.

## A legality argument over bit patterns

For unflagged i32 addition, adding zero preserves every 32-bit pattern. This establishes the arithmetic identity for ordinary values. A transformation must also consider the instruction's semantics for poison and undef and any flags attached to the operation.

A rewrite can be valid in one direction without being valid in the reverse direction. Removing a restrictive flag may make an operation more defined. Adding the flag can introduce poison where the original operation had a concrete result. LLVM's refinement rules formalize this directionality.

## A guarded division

Suppose a function checks whether a divisor is zero and performs signed division only on the nonzero path. Moving the division before the check can introduce undefined behavior on the zero path. Signed division also has an overflow case for the minimum signed integer divided by -1.

A legality analysis must establish the operation's preconditions at its new location. A fact available after a branch may be unavailable before it. Dominance and value-range reasoning can establish where such facts hold.

This is why a transformation's matching pattern is only part of its implementation. The legality predicate must account for the complete semantic conditions. The profitability decision can then consider target costs separately.

[Course index](README.md)
