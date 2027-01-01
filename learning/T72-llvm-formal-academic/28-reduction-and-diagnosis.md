**[LLVM · Formal academic edition](README.md) / 28 · Reducing a failing case / Entry 29 of 35**

**[← Previous](27-regression-testing.md) · [Index](README.md) · [Next →](29-semantic-validation.md)**

---

# 28 · Reducing a failing case

**Stage** — A · Advanced study

A reducer seeks a smaller input which retains a specified failure or other property. The property may be a particular crash or a behavioral difference. A useful reduction removes distractions while keeping the evidence relevant.

An interestingness test should check the specific failure. Treating every nonzero exit code as success can lead the reducer to a simple syntax error. The resulting file would be small but would no longer demonstrate the original problem.

For a miscompilation, compare behavior under controlled conditions and preserve the assumptions that make the original program defined. Capture the compiler version, target and pipeline alongside the reduced input.

After reduction, inspect the smallest differing transformation. A minimal example can expose a missing precondition much more clearly than a large application trace.

## Preserving the failure

Imagine an input that crashes an optimization pass. An interestingness script should run that pass and recognize the specific crash signature. A parse error should count as uninteresting.

The reducer repeatedly proposes smaller inputs and asks the script whether the property remains. It can remove functions, blocks or instructions while maintaining the chosen condition.

For a wrong-code report, the condition is harder. The script must compare results under conditions where the original program has defined behavior. A reduced input that introduces undefined behavior may preserve a difference while losing the evidence of a compiler bug.

## Designing the failure predicate

A reducer requires a precise definition of the property which makes an input interesting. For a crash, a useful predicate can require that a particular command fails with the same diagnostic signature. A general nonzero exit code is too broad. It accepts a missing executable, a syntax error and the original crash equally.

Suppose an optimization pipeline crashes while processing one function in a large module. The reducer can delete other functions, remove instructions and simplify constants. After each change it runs the predicate. A candidate is retained only if the relevant failure persists.

For a crash that occurs after successful parsing, the predicate can first verify the candidate IR and then run the failing pipeline. The verification step excludes malformed inputs that would fail before reaching the pass. The crash check should distinguish the intended failure from unrelated errors.

```sh
llvm-reduce --test=./interesting.sh input.ll -o reduced.ll
```

The test script receives the candidate filename from the reducer. A zero exit status means the candidate is interesting. The script should use the exact tool version and pass pipeline that produced the original failure. A timeout should be treated deliberately so an unrelated hang does not become the new target.

## Reducing wrong code

A wrong-code predicate is more demanding. Imagine that two versions of a function return different results for a fixed input. Removing an instruction might preserve the difference while introducing undefined behavior. The reduced example would then cease to establish a compiler defect.

For example, deleting a guard may expose division by zero. A comparison of outputs after that deletion is no longer evidence that the optimizer changed defined behavior. Keep the source contract and validity checks part of the predicate where possible.

A useful reduction record includes the original command, tool revision, target, input, expected result and observed result. After reduction, inspect the remaining program manually. Confirm that the failure still has the same cause and that the reduced input remains within the language's defined domain.

## From reduction to diagnosis

The smallest file is not always the most explanatory file. A slightly larger example may retain a branch or attribute that makes the violated assumption clear. Preserve a readable account of why the transformation is wrong, then place the minimal regression case at the appropriate layer of the test suite.

## A concrete reduction workflow

Suppose `opt` crashes on a particular valid IR file under a known pass pipeline. Preserve the original input before reducing it. Record the LLVM revision, target and exact command. The following shell script illustrates a predicate for a crash with a distinctive diagnostic. Replace the pipeline and signature with the actual observed failure before using it.

```sh
#!/bin/sh
candidate=$1
opt -passes=verify -disable-output "$candidate" >/dev/null 2>&1 || exit 1
log=$(mktemp) || exit 1
trap 'rm -f "$log"' EXIT
opt -passes='function(instcombine)' -disable-output "$candidate" >"$log" 2>&1
status=$?
[ "$status" -ne 0 ] || exit 1
grep -Fq 'REPLACE_WITH_OBSERVED_SIGNATURE' "$log"
```

The script rejects invalid input first. It then records the failing command's output and checks for a specific signature. The placeholder deliberately prevents an unrelated failure from being accepted. A real crash predicate may also check the signal or stack frame. Use a timeout appropriate to the original failure and reject timeouts when reducing a crash.

```sh
chmod +x interesting.sh
llvm-reduce --test=./interesting.sh original.ll -o reduced.ll
```

A zero script exit status means interesting. The reducer can remove functions, blocks and instructions while retaining candidates accepted by the predicate. Afterward, rerun the original command on the reduced file and inspect the diagnostic.

## Wrong-code reduction

A wrong-code report needs a behavioral predicate. One approach compares a reference result with the transformed result for a fixed, defined input. The predicate must reject parse errors, execution failures and timeouts. It must also preserve the assumptions that make the comparison meaningful.

For example, removing a zero-denominator guard can create undefined behavior. If the reduced program now differs between builds, the difference may be permitted by the language. A reducer cannot infer the intended source contract from arbitrary output differences.

The final report should explain the smallest relevant semantic discrepancy. Include the target, revision, commands, inputs and expected behavior. A readable explanation of the violated precondition helps maintainers decide where to place a regression test.

## Designing the interestingness test

A reducer trusts the exit status of its test. If the test accepts any failure, the reducer can replace the original bug with an unrelated syntax error. Start by running the test on the original input and on a known noninteresting input.

For a crash, require the specific diagnostic and a failing tool status. For wrong code, require successful compilation and execution under both configurations, then compare the relevant results. Apply time limits where a candidate could hang. A timeout should normally reject the candidate unless hanging is the property being reduced.

## Interpreting a reduced result

A reducer may preserve a symptom whilst changing its cause. Review the final candidate for source-level undefined behavior, invalid assumptions and changes to the test's environment. Retain the original reproducer and rerun both cases.

Reduction is not necessarily a proof of minimality. The result depends on the available transformations and search order. A small readable case is useful even when another reduction might make it smaller.

## Analytical synthesis

The interestingness test defines what the reducer is permitted to preserve. If it accepts an arbitrary failure, the reduced input may cease to exhibit the defect under investigation, and the final candidate must therefore be examined anew.

---

**[← Previous](27-regression-testing.md) · [Index](README.md) · [Next →](29-semantic-validation.md)**
