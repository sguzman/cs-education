# 16 · Debugging a miscompilation

**Stage** — B · Independent application

A miscompilation occurs when compiled code fails to preserve the behavior required by the source or IR semantics. Investigating one begins with a reproducible example and a precise description of the expected behavior.

## Preserve the evidence

Keep the original source, compiler version, target, flags and observed output. Capture IR before and after the suspected transformation when possible. A change in optimization level can help localize the problem, although it does not identify the faulty pass by itself.

## Reduce carefully

A reducer removes parts of a program while preserving a property such as a crash or an incorrect output. The reduced case is valuable only if the property still indicates a real bug. For example, introducing undefined behavior into a C program can invalidate a comparison between outputs.

LLVM provides `llvm-reduce` for reducing IR and related inputs using an interestingness test. The test should distinguish the intended failure from unrelated parse errors or tool failures.

## Interpret the result

A verifier failure suggests broken IR structure. A behavioral mismatch requires examining the relevant semantics. Comparing the smallest original and transformed functions often makes the missing precondition visible.

## Distinguishing a bad test from a compiler bug

A source program that overflows a signed C integer can have undefined behavior. If two optimization levels produce different results for that execution, the difference alone does not establish a compiler defect.

A reduced example should retain defined behavior on the input that demonstrates the mismatch. Record the exact compiler revision and command line. Compare the relevant source semantics with the IR before and after the suspected pass.

When the discrepancy survives those checks, the reduced case can become a focused regression test. The test should capture the original failure rather than merely checking that the compiler exits successfully.

[Course index](README.md)
