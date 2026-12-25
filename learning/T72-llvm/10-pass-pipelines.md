# 10 · Passes and pipelines

**Stage** — B · Independent application

LLVM organizes many transformations as passes. A pass examines an IR unit, such as a function or module, and may modify it. Analysis passes compute information that transformations can use.

## Why a pipeline matters

A pass can expose opportunities for a later pass. Promoting a local stack slot to SSA values may reveal a constant expression. Folding that expression may make a branch unreachable. Removing the unreachable block may simplify a phi.

```mermaid
flowchart LR
  A["Promote local storage"] --> B["Fold constants"]
  B --> C["Simplify branches"]
  C --> D["Remove dead code"]
```

This is a conceptual sequence. Real LLVM pipelines vary with optimization level, target and version. Some passes combine several of these operations.

## Inspecting a pipeline

The `opt` tool accepts a pass pipeline. Given a module in `input.ll`, a command can request instruction combining.

```sh
opt -S -passes=instcombine input.ll -o output.ll
```

The output is textual IR. Compare definitions and uses in the two files. A change in names alone carries little meaning. A change in control flow or memory effects deserves closer inspection.

## Analysis preservation

An analysis result is valid for a particular IR state. If a pass changes the control-flow graph, a cached dominator tree may no longer describe the function. A transformation must update the analysis or report that it is invalidated.

## A pipeline in practice

Consider a function that allocates a local integer, stores 4, loads it and adds 2. Promotion can eliminate eligible memory traffic. Constant propagation can then expose the result 6. A later simplification can remove unused computations.

Each stage operates on the output of earlier stages. Inspecting only the final result hides which pass enabled a particular change. Capture intermediate IR when investigating a surprising optimization.

A pass that leaves control flow unchanged may preserve some analyses, but that fact alone does not preserve every analysis. Memory changes can invalidate memory-related results.

## Reading a pipeline step by step

Consider a function that stores 4 in a local slot, loads it and branches on whether the loaded value is positive. One branch adds 2 and the other returns 0.

Promotion can replace the load with the known value 4. Constant folding can then replace the comparison with true. Control-flow simplification can remove the unreachable branch. Dead-code elimination can remove instructions whose results are no longer used.

The passes cooperate because each changes the representation available to the next. In a real pipeline, a pass may perform several of these steps. To identify the source of a surprising change, inspect intermediate output at a known pass boundary.

The pipeline also has analysis dependencies. A pass that changes the graph must update or invalidate dominance information. A later pass must not use an old dominator tree as if it described the new graph.

## Examining intermediate states

Take a function that stores 4 into a local slot, loads it and branches on whether it exceeds 2. The true branch returns the loaded value plus 2. The false branch returns zero.

Promotion can replace the load with 4 when the slot is eligible. Constant folding can replace the comparison with true. Control-flow simplification can remove the unreachable branch. Dead-code elimination can then remove computations no longer used.

```mermaid
flowchart LR
  A["Memory-based function"] --> B["Promoted values"]
  B --> C["Constant condition"]
  C --> D["Single return of 6"]
```

This diagram separates conceptual steps. LLVM passes may combine them. When diagnosing a change, capture IR at specific pass boundaries and compare the relevant function. A final diff alone cannot tell which pass introduced a particular change.

Analyses have their own dependencies. A graph-changing pass may invalidate dominance information. A memory transformation can invalidate memory analyses even if the graph is unchanged. A correct pipeline communicates these invalidations before later passes reuse cached results.

[Course index](README.md)
