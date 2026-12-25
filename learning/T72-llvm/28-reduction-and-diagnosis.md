# 28 · Reducing a failing case

**Stage** — A · Advanced study

A reducer searches for a smaller input that retains a chosen property. The property may be a particular crash or a behavioral difference. A useful reduction removes distractions while keeping the evidence relevant.

An interestingness test should check the specific failure. Treating every nonzero exit code as success can lead the reducer to a simple syntax error. The resulting file would be small but would no longer demonstrate the original problem.

For a miscompilation, compare behavior under controlled conditions and preserve the assumptions that make the original program defined. Capture the compiler version, target and pipeline alongside the reduced input.

After reduction, inspect the smallest differing transformation. A minimal example can expose a missing precondition much more clearly than a large application trace.

[Course index](README.md)
