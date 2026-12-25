# 21 · The new pass manager

**Stage** — A · Advanced study

The new pass manager coordinates transformations and cached analyses. Analyses compute facts about an IR unit. Transformations may change that unit and must communicate which analysis results remain valid.

A function pass runs on a function. A module pass can inspect or modify the containing module. Adaptors connect passes operating at different levels, allowing a module pipeline to run a function pipeline over individual functions.

A pass that changes no IR can preserve analyses. A pass that modifies the control-flow graph should invalidate any analysis it cannot update correctly. Incorrect preservation may cause a later pass to act on stale facts.

When debugging a pipeline, record the ordered pass names and LLVM version. The same transformation can behave differently when an earlier pass changes the shape of the input.

[Course index](README.md)
