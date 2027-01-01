**[LLVM · Formal academic edition](README.md) / 10 · Passes and pipelines / Entry 11 of 35**

**[← Previous](09-frontend-diagnostics.md) · [Index](README.md) · [Next →](11-constant-propagation.md)**

---

# 10 · Passes and pipelines

**Stage** — B · Independent application

The arrangement of passes determines which facts and opportunities for transformation become available at each stage of compilation. A pass examines an IR unit, such as a function or module, and may modify it. Analysis passes compute information that transformations can use.

## Why a pipeline matters

One pass may disclose an opportunity for a subsequent transformation. Promoting a local stack slot to SSA values may reveal a constant expression. Folding that expression may make a branch unreachable. Removing the unreachable block may simplify a phi.

![Conceptual optimization pass sequence](../T72-llvm/assets/10-pass-pipelines-1.png)

This is a conceptual sequence. Real LLVM pipelines vary with optimization level, target and version. Some passes combine several of these operations.

## Inspecting a pipeline

The `opt` tool accepts a pass pipeline. Given a module in `input.ll`, a command can request instruction combining.

```sh
opt -S -passes=instcombine input.ll -o output.ll
```

The output is textual IR. Compare definitions and uses in the two files. A change in names alone carries little meaning. A change in control flow or memory effects deserves closer inspection.

## Analysis preservation

An analysis result pertains to a particular state of the IR, and may cease to be valid when the control-flow graph changes. If a pass changes the control-flow graph, a cached dominator tree may no longer describe the function. A transformation must update the analysis or report that it is invalidated.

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

![Simplifying a memory-based function to a constant return](../T72-llvm/assets/10-pass-pipelines-2.png)

This diagram separates conceptual steps. LLVM passes may combine them. When diagnosing a change, capture IR at specific pass boundaries and compare the relevant function. A final diff alone cannot tell which pass introduced a particular change.

Analyses have their own dependencies. A graph-changing pass may invalidate dominance information. A memory transformation can invalidate memory analyses even if the graph is unchanged. A correct pipeline communicates these invalidations before later passes reuse cached results.

## A pipeline you can trace

Consider the following complete module. Save it as `pipeline.ll`. It contains a stack slot whose value is known immediately after a store.

```llvm
define i32 @pipeline() {
entry:
  %slot = alloca i32
  store i32 4, ptr %slot
  %v = load i32, ptr %slot
  %cond = icmp sgt i32 %v, 2
  br i1 %cond, label %yes, label %no
yes:
  %r = add i32 %v, 2
  ret i32 %r
no:
  ret i32 0
}
```

Use a matching LLVM installation to inspect three successive stages.

```sh
opt -S -passes='mem2reg' pipeline.ll -o promoted.ll
opt -S -passes='instcombine' promoted.ll -o folded.ll
opt -S -passes='simplifycfg' folded.ll -o simplified.ll
```

Promotion can replace the load with 4 because the slot has a single reaching store and its address does not escape. Instruction combining can evaluate the comparison and addition. Control-flow simplification can remove the branch whose condition is now constant. The resulting function can return 6 directly. Exact intermediate text depends on the LLVM release, and a pass may perform more simplification than this conceptual account suggests.

The order matters. Running a simplifier before promotion might leave the load in place because the simplifier is not necessarily performing the required memory analysis. A later pass may revisit the expression after promotion has exposed the constant.

## Pipeline structure

The new pass manager distinguishes module, call graph, function and loop units. An adaptor lets a pass at one level invoke a manager at another. For example, `function(instcombine,simplifycfg)` requests these function passes through a module-level pipeline. A module pass may examine multiple functions and global definitions. A function pass should respect the restrictions of its scope when interacting with other functions.

Use `opt -print-passes` to inspect names supported by the installed version. With `-debug-pass-manager`, opt reports pass execution and analysis activity. This output is useful when a transformation runs more often than expected.

## Analysis lifetime

A dominator tree records relations in the current graph, which may be altered by the addition of an edge. If a pass adds an edge bypassing a formerly dominating block, the old tree may become incorrect. A subsequent transformation using that stale tree could move a value to a place where its definition does not dominate its use.

Preservation is a contract between a transformation and the analysis manager. A pass can preserve everything when it changes nothing. After a change it can invalidate analyses conservatively, or preserve specific results that remain valid or have been updated. Preserving the control-flow graph does not automatically preserve memory analyses after replacing a load or store.

## Analytical synthesis

Promotion may expose a constant to a later simplification, and simplification may in turn make a branch unreachable. The validity of cached analyses must be considered at each transformation, since a changed graph may render a former conclusion obsolete.

---

**[← Previous](09-frontend-diagnostics.md) · [Index](README.md) · [Next →](11-constant-propagation.md)**
