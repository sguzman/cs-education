# 28 · Reducing a failing case

**Stage** — A · Advanced study

A reducer searches for a smaller input that retains a chosen property. The property may be a particular crash or a behavioral difference. A useful reduction removes distractions while keeping the evidence relevant.

An interestingness test should check the specific failure. Treating every nonzero exit code as success can lead the reducer to a simple syntax error. The resulting file would be small but would no longer demonstrate the original problem.

For a miscompilation, compare behavior under controlled conditions and preserve the assumptions that make the original program defined. Capture the compiler version, target and pipeline alongside the reduced input.

After reduction, inspect the smallest differing transformation. A minimal example can expose a missing precondition much more clearly than a large application trace.

## Preserving the failure

Imagine an input that crashes an optimization pass. An interestingness script should run that pass and recognize the specific crash signature. A parse error should count as uninteresting.

The reducer repeatedly proposes smaller inputs and asks the script whether the property remains. It can remove functions, blocks or instructions while maintaining the chosen condition.

For a wrong-code report, the condition is harder. The script must compare results under conditions where the original program has defined behavior. A reduced input that introduces undefined behavior may preserve a difference while losing the evidence of a compiler bug.

## Designing the failure predicate

A reducer needs a precise definition of interesting. For a crash, a useful predicate can require that a particular command fails with the same diagnostic signature. A general nonzero exit code is too broad. It accepts a missing executable, a syntax error and the original crash equally.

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

[Course index](README.md)
