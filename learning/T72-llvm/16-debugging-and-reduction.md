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

## A diagnostic investigation

Consider a report that a function returns different values at optimization levels O0 and O2. Preserve the original source and the exact command lines first. Record the compiler version and target. A reproducible difference is evidence of a problem worth investigating, but source-language undefined behavior can make the comparison invalid.

For example, signed overflow in C can invalidate the expected result. If the input causes overflow, the optimized program is not required to behave like a wrapping arithmetic model. Check the source contract before examining optimizer output.

## Comparing adjacent stages

Once the input is known to be defined, capture IR from the frontend and inspect the relevant function. If its behavior already disagrees with the source, the frontend or the interpretation of the source contract needs investigation.

If the initial IR is correct, examine successive transformation boundaries. A pass may introduce a change that becomes observable only after another pass runs. Compare the actual meaning of the functions, including flags and memory effects, rather than relying on textual differences alone.

A pipeline can be narrowed to isolate a transformation. Record the smallest pipeline that reproduces the discrepancy and retain the original pipeline for context. A reduced pipeline can change the shape of the input, so failure to reproduce after removing a pass does not automatically identify that pass as incorrect.

## Preserving the result

A useful report includes a reduced source or IR file, the expected and observed results, the exact invocation and the target. Explain why the input is defined. When possible, identify the first transformation whose output violates the intended semantics.

The verifier remains valuable throughout. It can identify malformed IR close to the point where it was introduced. A successful verifier run leaves semantic investigation open.

[Course index](README.md)
