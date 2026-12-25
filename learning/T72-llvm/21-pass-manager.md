# 21 · The new pass manager

**Stage** — A · Advanced study

The new pass manager coordinates transformations and cached analyses. Analyses compute facts about an IR unit. Transformations may change that unit and must communicate which analysis results remain valid.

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

[Course index](README.md)
