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

## Localizing a wrong-code report

Suppose a program returns different results at two optimization levels. First establish the source's defined behavior for the input. Record the compiler revision, target and complete command line. A difference caused by undefined source behavior does not establish a compiler bug.

Next capture IR and identify where the relevant behavior changes. A pass can be correct on its own input even when an earlier pass produced incorrect IR. Comparing adjacent pipeline states is therefore more informative than comparing only the initial and final files.

A reducer can remove unrelated functions and instructions while preserving a specific failure predicate. For a wrong-code case, that predicate should compare observable behavior on defined inputs. It should reject parse failures and unrelated crashes.

The final report should include the reduced input, expected and actual behavior, commands, versions and target. A small case makes the violated precondition easier to identify.

[Course index](README.md)
