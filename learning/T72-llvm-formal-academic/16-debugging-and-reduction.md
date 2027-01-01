**[LLVM · Formal academic edition](README.md) / 16 · Debugging a miscompilation / Entry 17 of 35**

**[← Previous](15-instruction-selection.md) · [Index](README.md) · [Next →](17-dominance-and-ssa.md)**

---

# 16 · Debugging a miscompilation

**Stage** — B · Independent application

A report of miscompilation concerns a failure to preserve the behaviour required by the source or IR semantics. Investigating one begins with a reproducible example and a precise description of the expected behavior.

## Preserve the evidence

An investigation requires the original source, compiler version, target, flags and observed output. Capture IR before and after the suspected transformation when possible. A change in optimization level can help localize the problem, although it does not identify the faulty pass by itself.

## Reduce carefully

A reducer removes parts of an input whilst preserving a specified property, such as a particular crash or wrong result. The reduced case is valuable only if the property still indicates a real bug. For example, introducing undefined behavior into a C program can invalidate a comparison between outputs.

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

## Establishing a trustworthy comparison

Suppose two optimization levels produce different results for a C program. First establish that the source execution has defined behavior. Signed overflow, uninitialized reads and invalid pointer accesses can invalidate the comparison. A sanitizer can reveal some violations, but a clean run does not establish the absence of all undefined behavior.

Record the exact command, compiler version, target and input. Preserve the original program before reducing it. If the failure depends on a particular CPU feature or linker option, include that information in the reproduction.

## Capturing compiler stages

Clang can emit LLVM IR without running the usual optimization pipeline.

```sh
clang --version
clang -O0 -S -emit-llvm input.c -o initial.ll
clang -O2 -S -emit-llvm input.c -o optimized.ll
```

The O0 output can contain optnone attributes that prevent many optimization passes from running. For experiments with opt, Clang's version-specific options can disable O0's optnone insertion. Alternatively, capture IR from the original failing pipeline. The O0 and O2 outputs can differ in frontend decisions too, so a textual diff alone cannot identify a faulty pass.

For a reproducible opt failure, inspect the installed tool's pass-printing options. Printing IR before and after a suspected pass can locate the first relevant change. Keep a copy of the full pipeline because changing the pipeline may change the failure.

## Reduction with a precise predicate

A reducer repeatedly proposes smaller inputs and runs an interestingness test. The test exits successfully only when the property of interest still holds. For a specific compiler crash, a script can check both failure status and a distinctive diagnostic.

```sh
#!/bin/sh
log=$(mktemp)
trap 'rm -f "$log"' EXIT
opt -passes='default<O2>' -disable-output "$1" >"$log" 2>&1
status=$?
[ "$status" -ne 0 ] || exit 1
grep -Fq 'specific assertion text' "$log"
```

Replace the pipeline and diagnostic with those from the actual failure. Make the script executable, then run `llvm-reduce --test=./interesting.sh input.ll`. An unrelated parse error should fail the predicate. The example is a template and does not demonstrate an existing crash.

For a wrong-code bug, a crash predicate is insufficient. The test must compile and run the candidate under controlled conditions, compare the relevant behavior and reject invalid candidates. Reduction can introduce undefined behavior, so inspect the final result against the language rules.

## Reporting the finding

A useful report contains the reduced input, expected and actual behavior, target, tool versions and exact commands. Explain why the expected behavior follows from the source or IR semantics. If a particular pass appears responsible, include adjacent IR snapshots. A short reproduction with a clear semantic argument gives maintainers evidence they can act on.

## Analytical synthesis

A discrepancy between optimization levels is a starting point for investigation, since an undefined source execution may admit the observed difference. The original input, tools and invocation should be preserved whilst the first stage at which the behaviour diverges is identified.

---

**[← Previous](15-instruction-selection.md) · [Index](README.md) · [Next →](17-dominance-and-ssa.md)**
