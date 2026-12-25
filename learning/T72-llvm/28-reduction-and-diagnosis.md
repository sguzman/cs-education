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

[Course index](README.md)
