# 31 · Reading LLVM research

**Stage** — Research

Research on compilers often begins with a specific limitation of existing analysis or transformation methods. A useful reading identifies the problem, the proposed method and the evidence supporting its claims.

Separate the formal claim from the implementation. A paper may prove a property under a simplified model while evaluating an implementation on a larger language. Understanding the gap helps identify assumptions worth investigating.

When reading an evaluation, inspect the workloads, baselines and measurement procedure. A speedup on one benchmark family does not establish a universal improvement. Compilation cost and failures are also relevant outcomes.

Keep a research note that records the claim, assumptions, evidence and unresolved questions. This supports later comparison across papers without treating every reported result as equally general.

## Reading an optimization paper

Suppose a paper proposes an analysis that identifies more redundant loads. The central claim concerns precision. Identify the abstraction used by the analysis, the assumptions about memory and the baseline against which precision is measured.

The evaluation may report eliminated loads and runtime. These measure different outcomes. A greater number of eliminated loads can have little effect if the loads were outside hot paths.

Follow one example from the paper through the analysis. Record which facts are established at each point and why the transformation is legal. Then examine whether the evaluation covers programs resembling the ones you intend to study.

[Course index](README.md)
