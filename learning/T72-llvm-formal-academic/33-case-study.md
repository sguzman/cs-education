**[LLVM · Formal academic edition](README.md) / 33 · Case study — Following a function through LLVM / Entry 34 of 35**

**[← Previous](32-research-experiment.md) · [Index](README.md) · [Next →](verification.md)**

---

# 33 · Case study — Following a function through LLVM

The case of a function which sums positive array elements affords a connected view of the representations developed throughout the course. A small function provides enough structure to examine frontend lowering, SSA, optimization and target code. The commands assume a compatible installation of Clang and LLVM tools. Output varies with version and target.

## The source contract

Consider a C function which sums the positive elements of an array. The caller supplies a valid array of at least n elements when n is positive. For this example, assume the sum remains within the range of a signed C integer.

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

Two values change in the loop. The index identifies the next element, whilst the total records the positive values already visited. If n is nonpositive, the body is never executed and the function returns zero.

For the array containing 3, −2 and 5, the successive totals are 3, 3 and 8. The negative element advances the index without altering the total.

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

Upon first entry, the header phi for the index selects zero. On subsequent visits it selects the incremented value supplied by the latch. The total has a corresponding header phi, whilst a second phi in the latch merges the path on which the element was skipped with that on which it was added.

![Control flow of the positive-sum loop](../T72-llvm/assets/33-case-study-1.png)

The graph displays the possible transfers of control, whilst the value dependencies require separate examination. In particular, the latch selects a total according to its predecessor. The header phi receives that selected value on the next iteration.

## Inspecting the frontend

Save the C source as `sum.c`. Clang can emit textual IR.

```sh
clang -S -emit-llvm -O0 sum.c -o sum-O0.ll
clang -S -emit-llvm -O2 sum.c -o sum-O2.ll
```

The unoptimized file often contains allocations, loads and stores for local variables. The storage associated with the index and total can be followed into the loop body, where the increment occurs. The optimized file may have a substantially different structure, including unrolled or vectorized code.

A comparison of optimization levels reveals the effects of entire pipelines and cannot of itself identify the pass responsible for each change. Clang's usual O0 output may carry an `optnone` attribute which prevents many optimization passes. An explicit pipeline therefore requires suitable input without that attribute, or the hand-written IR above.

## Inspecting a transformation

Save the hand-written function as `sum.ll`. The following commands separate structural verification from a small simplification pipeline.

```sh
llvm-as sum.ll -o sum.bc
opt -passes=verify -disable-output sum.bc
opt -S -passes='function(instcombine,simplifycfg)' sum.ll -o simplified.ll
```

The first command parses and assembles the IR, the second checks its structural invariants, and the third runs instruction combining and control-flow simplification. The resulting branches, phi nodes and value dependencies are the points of comparison. The exact output depends upon the LLVM version.

A transformation can replace a branch and phi with a select when the relevant computations and semantics permit it. In this example, the load remains inside the loop's executing path. Moving it before the loop would be invalid for a zero-trip invocation whose pointer is never dereferenced.

## From IR to machine code

The backend selects instructions for the target. On one architecture the array address may fit directly into a memory operand with a scaled index, whilst on another it may require a separate instruction. The ABI determines how the pointer and length are received and where the result is returned.

```sh
llc -filetype=asm sum.ll -o sum.s
```

The default target depends upon the module and tool configuration. A comparison should therefore record the target triple and CPU features. The argument locations, loop branch and return register provide a starting point for tracing the memory access and accumulation.

A loop may execute fewer machine instructions and yet take longer to complete. Dependencies, branch prediction, memory access patterns and the execution resources of the target all influence runtime. A performance claim consequently requires a representative workload and repeated measurements.

## Investigating a surprising result

Suppose that a modified compiler includes negative elements in the total. A defined input, such as the three-element array above, permits comparison of the source result with the original and transformed IR. If the original IR is already incorrect, the frontend lowering requires investigation. If the difference first appears after a pass, the assumptions of that transformation should be examined.

The input, compiler revision, target and commands should be preserved whilst the case is reduced to one retaining the behavioural difference. A structurally valid module may still compute an incorrect result, so verification supplies only one part of the investigation.

## What the example connects

The frontend expresses the source contract, and SSA makes the changing values explicit. Optimization draws upon control-flow and value facts to justify rewrites, whilst the backend maps the result to machine constraints. Debugging follows the evidence across these boundaries to locate the first incorrect representation.

## Connecting the boundaries

The source-level function has a contract before it acquires an LLVM implementation. Its parameters, arithmetic and control flow can be traced into the initial IR, where the integer widths and overflow flags must be checked against the source-language rules.

At the optimization boundary, the disappearance of a definition calls for an explanation. Promotion may remove a stack slot and a known condition may simplify a branch. A remaining load may be necessary because a call could modify the same memory.

At the machine boundary, the selected ABI determines the argument locations and return register. The instructions can then be followed with attention to any stack traffic. A single addressing mode may implement both an IR address calculation and a load.

The final assembly is specific to the target and toolchain. The exact commands and actual output should be retained, since an illustrative sequence need not be emitted by every compiler. Structural verification and matching sample results provide useful evidence, whilst semantic reasoning covers the cases left open by those checks.

## A complete execution trace

For the array [3, −2, 5] with n equal to 3, the test block receives the index and total from its entering predecessor. At entry both values are zero. Each execution of the body loads the element at the current index.

| Header visit | Index | Total on entry | Loaded value | Total on the latch |
| --- | ---: | ---: | ---: | ---: |
| First | 0 | 0 | 3 | 3 |
| Second | 1 | 3 | −2 | 3 |
| Third | 2 | 3 | 5 | 8 |
| Fourth | 3 | 8 | No load | No latch |

On the second visit the positive comparison is false. Control passes directly from body to latch, and the latch phi selects the old total. On the first and third visits, the include block computes a new total which the latch phi selects. In either case the latch computes the next index.

At the fourth header visit the comparison is false, and the exit block returns the header's total, 8. No access to element 3 occurs. For n equal to zero, the first visit proceeds directly to exit and the pointer is never dereferenced.

## Establishing the loop invariant

At the header the index denotes the number of elements already processed, whilst the total is the sum of the positive elements among them. Initially the processed prefix is empty and both values are zero.

Assume that the invariant holds at a header visit with index less than n. The body reads the next element, adding it in the include block if it is positive and leaving the total unchanged otherwise. The latch increments the index in either case. The values entering the next header therefore describe the prefix extended by one element.

When the test fails for nonnegative n, the processed prefix contains n elements and the return value is the required sum. For nonpositive n the initial test fails and the result is zero. The argument assumes valid accesses for the processed elements and that the source's signed sum does not overflow.

## A possible control-flow simplification

The branch on positivity can sometimes be represented with a select. The loop body below illustrates the local value change within the surrounding loop.

```llvm
define i32 @positive_contribution(i32 %total, i32 %value) {
entry:
  %positive = icmp sgt i32 %value, 0
  %added = add i32 %total, %value
  %updated = select i1 %positive, i32 %added, i32 %total
  ret i32 %updated
}
```

The addition is unflagged and wraps at 32 bits. When the value is negative, the select chooses the previous total. The unselected addition introduces neither an invalid memory access nor a call. The loop can accordingly retain the load on its executing path and use the selection to update the total.

The illustration concerns a local transformation, and a particular LLVM pipeline may still emit a branch. A backend may choose a branch even where the IR contains a select. Were the conditional arm to contain an observable call, execution of both arms before the select could change the behaviour.

## Separating correctness and performance

The invariant explains the source algorithm, whilst the IR trace shows how its values pass through the graph. A transformed function can be compared on the same valid inputs, with attention to the changed operations and their preconditions. The verifier can establish that phi operands match predecessors and that definitions dominate their uses.

A performance comparison requires the target and the actual machine code to be recorded. Branch and select versions may differ in dependency length, prediction behaviour and instruction count. Since the distribution of positive values affects branch prediction, measurements upon one distribution cannot establish a result for every workload.

## Analytical synthesis

The loop invariant states the source-level property, whilst the IR trace explains how the index and accumulated value pass through the graph. A claim about a proposed transformation requires both a semantic account of the changed paths and separate evidence for any claimed performance benefit.

---

**[← Previous](32-research-experiment.md) · [Index](README.md) · [Next →](verification.md)**
