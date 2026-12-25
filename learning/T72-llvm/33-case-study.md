**[LLVM textbook](README.md) / 33 · Case study — Following a function through LLVM / Entry 34 of 35**

**[← Previous](32-research-experiment.md) · [Index](README.md) · [Next →](verification.md)**

---

# 33 · Case study — Following a function through LLVM

This case study connects the representations used throughout the course. A small function provides enough structure to examine frontend lowering, SSA, optimization and target code. The commands assume a compatible installation of Clang and LLVM tools. Output varies with version and target.

## The source contract

Consider a C function that sums the positive elements of an array. The caller supplies a valid array of at least n elements when n is positive. For this example, assume the sum remains within the range of a signed C integer.

```c
int sum_positive(const int *values, int n) {
    int total = 0;
    for (int i = 0; i < n; ++i) {
        int value = values[i];
        if (value > 0)
            total += value;
    }
    return total;
}
```

The loop has two changing values. The index identifies the next element, while the total records the positive values already visited. If n is nonpositive, the loop body never executes and the function returns zero.

For an array containing 3, -2 and 5, the successive totals are 3, 3 and 8. The negative element changes the index but leaves the total unchanged.

## A value-oriented representation

The following hand-written IR emphasizes the control-flow structure. A frontend may initially use stack slots for local variables and promote them later.

```llvm
define i32 @sum_positive(ptr %values, i32 %n) {
entry:
  br label %test
test:
  %i = phi i32 [ 0, %entry ], [ %next, %latch ]
  %total = phi i32 [ 0, %entry ], [ %updated, %latch ]
  %continue = icmp slt i32 %i, %n
  br i1 %continue, label %body, label %exit
body:
  %index = sext i32 %i to i64
  %address = getelementptr i32, ptr %values, i64 %index
  %value = load i32, ptr %address, align 4
  %positive = icmp sgt i32 %value, 0
  br i1 %positive, label %include, label %latch
include:
  %added = add i32 %total, %value
  br label %latch
latch:
  %updated = phi i32 [ %total, %body ], [ %added, %include ]
  %next = add i32 %i, 1
  br label %test
exit:
  ret i32 %total
}
```

This example assumes a target with 64-bit address indices and four-byte alignment for the array elements. The source contract supplies valid accesses. The IR uses unflagged addition, which wraps at the bit width. On the defined source inputs described above, that agrees with the intended integer sum.

The header phi for the index selects zero on the first visit. On later visits it selects the incremented value from the latch. The total has a similar header phi. A second phi in the latch merges the case where the element was skipped with the case where it was added.

```mermaid
flowchart TD
  E["Entry"] --> T["Test index"]
  T -->|continue| B["Load element"]
  T -->|stop| X["Return total"]
  B -->|positive| A["Add value"]
  B -->|otherwise| L["Latch"]
  A --> L
  L --> T
```

The graph shows possible control transfers. The value dependencies are a separate layer. In particular, the latch chooses a total according to its predecessor. The next iteration receives that selected value through the header phi.

## Inspecting the frontend

Save the C source as `sum.c`. Clang can emit textual IR.

```sh
clang -S -emit-llvm -O0 sum.c -o sum-O0.ll
clang -S -emit-llvm -O2 sum.c -o sum-O2.ll
```

The unoptimized file often contains allocations, loads and stores for local variables. Identify the storage associated with the index and total. Follow the branch into the loop body and locate the increment. The optimized file can have a substantially different structure, including unrolled or vectorized code.

An optimization-level comparison is a view of entire pipelines. It cannot by itself identify the pass responsible for each change. Also, Clang's usual O0 output may contain an optnone attribute that prevents many optimization passes. When studying an explicit pass pipeline, generate suitable input without that attribute or use the hand-written IR above.

## Inspecting a transformation

Save the hand-written function as `sum.ll`. The following commands separate structural verification from a small simplification pipeline.

```sh
llvm-as sum.ll -o sum.bc
opt -passes=verify -disable-output sum.bc
opt -S -passes='function(instcombine,simplifycfg)' sum.ll -o simplified.ll
```

The first command parses and assembles IR. The second checks its structural invariants. The third runs instruction combining and control-flow simplification. Inspect the result for changed branches, phi nodes and value dependencies. Exact output is version-dependent.

A transformation can replace a branch and phi with a select when the relevant computations and semantics permit it. In this example, the load remains inside the loop's executing path. Moving it before the loop would be invalid for a zero-trip invocation whose pointer is never dereferenced.

## From IR to machine code

A backend selects instructions for the target. On one architecture, the array address may fit directly into a memory operand with a scaled index. On another, the address may require a separate instruction. The ABI determines how the array pointer and length arrive and where the result is returned.

```sh
llc -filetype=asm sum.ll -o sum.s
```

The default target depends on the module and tool configuration. Record the target triple and CPU features when comparing output. Start by identifying the argument locations, the loop branch and the return register. Then trace the memory access and accumulation.

A loop can use fewer machine instructions while taking longer to execute. Dependencies, branch prediction, memory access patterns and target execution resources all affect runtime. A performance claim therefore needs a representative workload and repeated measurements.

## Investigating a surprising result

Suppose a modified compiler includes negative elements in the total. First establish a defined input, such as the three-element array above. Compare the source result with the original IR and the transformed IR. If the original IR is already wrong, investigate frontend lowering. If the difference first appears after a pass, inspect the transformation's assumptions.

Preserve the input, compiler revision, target and commands. Reduce the case while retaining the behavioral difference. A structurally valid module can still compute the wrong result, so verification is one part of the investigation.

## What the example connects

The frontend expresses the source contract. SSA makes changing values explicit. Optimization uses control-flow and value facts to justify rewrites. The backend maps the result to machine constraints. Debugging follows the evidence across these boundaries to locate the first incorrect representation.

## Connecting the boundaries

The source-level function has a contract before it has an implementation in LLVM. Trace its parameters, arithmetic and control flow into the initial IR. Check the integer widths and any overflow flags against the source language rules.

At the optimization boundary, identify which definitions disappeared and why. A removed stack slot can follow from promotion. A simplified branch can follow from a known condition. A remaining load may be necessary because a call could modify the same memory.

At the machine boundary, identify argument locations and the return register for the selected ABI. Follow the selected instructions and account for any stack traffic. A single addressing mode can implement an IR address calculation and a load together.

The final assembly is specific to the target and toolchain. Preserve the exact commands and inspect the actual output rather than treating an illustrative sequence as guaranteed. Structural verification and matching sample results provide useful evidence, with semantic reasoning covering the cases those checks do not establish.

---

**[← Previous](32-research-experiment.md) · [Index](README.md) · [Next →](verification.md)**
