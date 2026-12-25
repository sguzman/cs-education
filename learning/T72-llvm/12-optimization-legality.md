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

[Course index](README.md)
