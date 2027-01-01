**[LLVM · Formal academic edition](README.md) / 21 · The new pass manager / Entry 22 of 35**

**[← Previous](20-loops-and-analysis.md) · [Index](README.md) · [Next →](22-building-frontend.md)**

---

# 21 · The new pass manager

**Stage** — A · Advanced study

The new pass manager coordinates transformations with the analyses whose results they require. Analyses compute facts about an IR unit. Transformations may change that unit and must communicate which analysis results remain valid.

A function pass runs on a function. A module pass can inspect or modify the containing module. Adaptors connect passes operating at different levels, allowing a module pipeline to run a function pipeline over individual functions.

A pass that changes no IR can preserve analyses. A pass that modifies the control-flow graph should invalidate any analysis it cannot update correctly. Incorrect preservation may cause a later pass to act on stale facts.

When debugging a pipeline, record the ordered pass names and LLVM version. The same transformation can behave differently when an earlier pass changes the shape of the input.

## Reading a nested pipeline

A pipeline can contain a module-level pass and a function-level pass. An adaptor applies the function pipeline to functions in the module.

```sh
opt -S -passes='function(instcombine,simplifycfg)' input.ll -o output.ll
```

Here the function pipeline first combines instructions and then simplifies control flow. The command assumes a compatible LLVM installation. Inspect the resulting function to see which computations and blocks remain.

Analysis managers cache results so passes can reuse expensive work. A pass returning `PreservedAnalyses::none()` tells the manager not to assume cached analyses remain valid. This conservative choice is useful during development. More precise preservation requires establishing that the analysis remains correct after the change.

## Pipeline scope and analysis lifetime

The scope of a transformation determines the IR unit which it may inspect and modify. A function pass works on one function. A module pass can reason about global variables and relationships between functions. Adaptors connect these scopes.

```sh
opt -S -passes='function(instcombine,simplifycfg)' input.ll -o output.ll
```

The function pipeline combines instructions and then simplifies control flow. A constant comparison exposed by the first pass may allow the second to remove a branch. The output is the result of the whole pipeline, so inspecting it alone may hide which pass made a particular change.

## Preserving analyses

A dominator tree describes the current control-flow graph, and an edge redirection may render the former tree incorrect. If a pass redirects an edge, the old tree may become incorrect. The pass can update the tree using appropriate utilities or invalidate it so that the analysis manager recomputes it.

A conservative pass can return `PreservedAnalyses::none()` after a change. A pass that makes no changes can return `PreservedAnalyses::all()`. More selective preservation can reduce recomputation, but it requires an argument for each preserved analysis.

Analysis lifetime matters during development. A stale result can make a later pass appear to be the source of a bug. The earlier pass may have changed the graph without invalidating the cached result. Compare pipelines with and without the earlier transformation and inspect the preservation claims.

The cost of recomputation is a performance concern. Correctness comes first. Once the transformation is stable, measure analysis cost before introducing more complex preservation logic.

## How analysis invalidation works

Imagine a function with blocks entry, left, right and join. A dominator analysis computes that entry dominates join. Neither left nor right dominates join because each can be bypassed. A transformation then proves that the right edge is unreachable and removes it. The remaining path to join now passes through left.

The old dominator tree is conservative for some questions but no longer describes the current graph. Another transformation that assumes the tree is exact can make an incorrect decision. The first pass must either update the tree or invalidate it.

The new pass manager associates analysis results with IR units. A pass requests an analysis through the appropriate analysis manager. The manager can reuse a cached result or compute a new one. After a transformation, the preservation result informs the manager which cached analyses can remain.

Preservation concerns the analysis's contract. Changing an arithmetic instruction may leave the control-flow graph unchanged, but a value-based analysis can still become invalid. Conversely, a pass that updates a dominator tree correctly may preserve that analysis despite changing edges.

## Connecting pass scopes

A module contains functions, and a function contains basic blocks. A module pass may need information across functions. A function pass operates on one function. Adaptors bridge these scopes. The pipeline expression `function(instcombine,simplifycfg)` runs the function pipeline over functions in a module.

The order matters. An instruction simplification can expose a constant branch that control-flow simplification removes. Reversing the order may leave work for a later pass. The final result can be equivalent while the intermediate states differ.

For a custom pass, begin with conservative invalidation. Once correctness is established, measure whether recomputing analyses matters. Selective preservation is an optimization of the compiler itself and requires its own correctness argument.

## Following the analysis cache

A function analysis manager caches results keyed by function and analysis type. When a pass requests a dominator tree, the manager can compute it on demand or return a valid cached result. The next transformation receives the same manager and can request that analysis again.

Suppose a pass splits an edge in the control-flow graph. A cached dominator tree may no longer describe the function. The pass must update the tree or allow invalidation. Returning a preservation claim is part of the transformation's correctness contract.

A pass that changes only an arithmetic operand may leave dominance unchanged. It can potentially preserve the dominator tree while invalidating analyses that depend on value facts. The correct preservation set follows from each analysis's contract.

## Adaptors and nesting

A module pipeline can run a function pipeline through a function adaptor. A function pipeline can run loop passes through a loop adaptor. The nesting determines the IR unit and analysis manager supplied to each pass.

```sh
opt -passes='function(mem2reg,instcombine,simplifycfg)' \
  -debug-pass-manager -disable-output pipeline.ll
```

The diagnostic output shows the pass and analysis execution order for the installed version. It is useful for understanding why an analysis runs again after a transformation. The command expects the module from chapter 10 in pipeline.ll.

Cross-level analysis access has restrictions. A function pass cannot freely mutate arbitrary other functions or assume that a module analysis is available for recomputation. Adaptors and proxies coordinate these boundaries. These restrictions help maintain valid caches and support predictable execution.


## An analysis result is a cached claim

Suppose a function analysis computes a dominator tree. A transformation requests it, uses the tree to identify a legal replacement and changes an operand without changing the control-flow graph. The tree can remain valid because dominance depends on paths between blocks. A value-range analysis may need invalidation because the operand changed.

Now suppose a second transformation adds an edge from entry directly to a join. A definition that previously dominated the join may no longer do so. Reusing the old tree can make an illegal replacement appear valid. The pass must update the tree or allow the analysis manager to recompute it.

PreservedAnalyses is the return value that communicates the transformation's preservation claim. Returning none is conservative. Returning all after a mutation is justified only if every relevant cached analysis remains valid. A pass can preserve a particular analysis when its contract permits it.

## Follow a nested pipeline

Consider a module containing two functions. A module pass manager can invoke a function pass manager through an adaptor. The function manager then runs its passes on one function at a time.

```sh
opt -passes='function(mem2reg,instcombine,simplifycfg)' \
  -debug-pass-manager -disable-output input.ll
```

For each eligible function, promotion may replace suitable local memory with SSA values. Instruction combining then simplifies operations, and control-flow simplification can remove unnecessary branches. The diagnostic trace records pass and analysis activity in the installed LLVM version.

A loop pass has a narrower scope and receives analyses appropriate to the loop and its containing function. Loop transformations can change the loop structure itself. The pass must keep the loop manager's view consistent with those changes. This is why loop pass APIs carry additional update machinery.

## Analysis dependencies

An analysis may depend upon another analysis, so that invalidation of the latter can affect the former. If a transformation invalidates a prerequisite, a dependent result may also require invalidation. LLVM's analysis infrastructure gives results a way to participate in this process.

The practical rule is to identify the facts a result actually stores. A tree of control-flow relationships has different dependencies from an analysis of memory effects. A pass that only changes arithmetic can leave one valid while invalidating the other.

A transformation can also maintain an analysis incrementally. For example, a dominator-tree updater can record changes to control-flow edges. Incremental maintenance can save recomputation, but it becomes another correctness obligation. Start with conservative invalidation and measure before introducing a more complicated update strategy.

## Reading pass behavior

Use `opt -print-passes` to inspect available names. A pipeline name may be accepted at one IR level and require an adaptor at another. When a pass appears to do nothing, inspect the input for its prerequisites and for attributes such as optnone that can affect execution.

The debug trace describes execution order. To study the actual rewrite, inspect IR at the relevant boundary. A pass can run and make no change, or make a change that later passes erase. Keep these observations separate when diagnosing pipeline behavior.

## Analytical synthesis

The scope of an analysis is tied to the IR unit it describes. When a transformation alters that unit, its preservation claim determines which cached results may still be used and which must be recomputed.

---

**[← Previous](20-loops-and-analysis.md) · [Index](README.md) · [Next →](22-building-frontend.md)**
