# 02 · Control flow and phi

**Stage** — C, working knowledge  
**Competency** — LLVM IR and SSA  
**Previous chapter** — [From source to IR](01-from-source-to-ir.md)

A straight-line computation has a simple order. A conditional introduces a choice. A loop introduces a path that returns to an earlier part of the function. LLVM represents both using basic blocks and explicit transfers of control.

A basic block contains instructions that execute in order when control enters the block. Its final instruction determines what happens next. A return ends the function. A branch transfers control to another block. The blocks and their possible transfers form a control-flow graph.

## From an expression to a graph

Consider a function that returns the larger of two signed integers.

```c
int larger(int a, int b) {
    if (a > b)
        return a;
    return b;
}
```

One representation uses separate returns. Another joins the paths and returns a selected value.

```llvm
define i32 @larger(i32 %a, i32 %b) {
entry:
  %cond = icmp sgt i32 %a, %b
  br i1 %cond, label %left, label %right
left:
  br label %join
right:
  br label %join
join:
  %value = phi i32 [ %a, %left ], [ %b, %right ]
  ret i32 %value
}
```

The `icmp` instruction compares integers. The predicate `sgt` means signed greater than. The result is an `i1`, which can be used as the condition of a branch. The branch names two destinations, with the true destination first.

```mermaid
flowchart TD
  E["entry: a > b"] -->|true| L["left"]
  E -->|false| R["right"]
  L --> J["join: select incoming value"]
  R --> J
```

The arrows represent possible transfers, not simultaneous execution. For one invocation, control takes one branch. The join is reachable from either predecessor.

## The meaning of phi

The phi instruction selects a value according to the edge by which control entered its block. The pair `[ %a, %left ]` associates the value `%a` with the incoming edge from `left`. The second pair associates `%b` with the edge from `right`.

With inputs 9 and 3, the comparison is true. Control passes through `left` and reaches `join`. The phi selects 9. With inputs 2 and 6, control passes through `right` and the phi selects 6. With equal inputs the comparison is false, and selecting the second value produces the same numeric result.

A phi is not a second comparison. It records the relationship between a value and the path that supplied it. This distinction becomes essential when different branches perform different computations.

```llvm
define i32 @adjust(i1 %increase, i32 %x) {
entry:
  br i1 %increase, label %up, label %down
up:
  %plus = add i32 %x, 1
  br label %join
down:
  %minus = sub i32 %x, 1
  br label %join
join:
  %result = phi i32 [ %plus, %up ], [ %minus, %down ]
  ret i32 %result
}
```

For `x = 10` and a true condition, `%plus` is 11 and the function returns 11. The subtraction block is not executed. For a false condition, `%minus` is 9. The phi receives that value from `down`.

The values `%plus` and `%minus` exist in different parts of the graph. A normal instruction in the join cannot simply use either one on every path. Phi operands are associated with incoming edges, where the corresponding value must be available.

## Values across loop iterations

A loop can use a phi to distinguish the initial value from the value produced by a previous iteration.

```llvm
define i32 @sum_to_n(i32 %n) {
entry:
  br label %test
test:
  %i = phi i32 [ 0, %entry ], [ %next, %body ]
  %sum = phi i32 [ 0, %entry ], [ %updated, %body ]
  %more = icmp slt i32 %i, %n
  br i1 %more, label %body, label %exit
body:
  %updated = add i32 %sum, %i
  %next = add i32 %i, 1
  br label %test
exit:
  ret i32 %sum
}
```

This function sums integers from zero up to, but excluding, a positive `n`. For nonpositive `n`, the initial comparison is false and the function returns zero. Arithmetic uses the fixed-width integer semantics described in the previous chapter.

For `n = 3`, the first entry into `test` comes from `entry`, so both phi instructions select zero. The body computes an updated sum of 0 and a next index of 1. The next visit selects these incoming values from `body`.

| Visit to test | Incoming block | Index | Sum | Continue |
| --- | --- | ---: | ---: | --- |
| First | entry | 0 | 0 | yes |
| Second | body | 1 | 0 | yes |
| Third | body | 2 | 1 | yes |
| Fourth | body | 3 | 3 | no |

The function returns 3. Each named result still has one definition in the written IR. The instruction in the loop may execute repeatedly, producing a value for each dynamic iteration. SSA describes the structure of definitions in the program.

## Reading larger graphs

When a function becomes complicated, begin with the terminators. List the successors of each block and identify the predecessors of each join. Then inspect phi instructions and match their incoming values to those predecessors. Finally, follow ordinary value dependencies within each block.

LLVM places phi instructions at the beginning of a block, before non-phi instructions. Their incoming entries must match the predecessor edges. A value defined only on one branch cannot be used as though it were available on all branches.

A compiler may replace a branch and phi with a `select` instruction when the transformation is legal. A select chooses between already available values using a condition. It does not provide general control flow for computations with side effects. Understanding that distinction helps explain why apparently similar source expressions can produce different IR shapes.

## Further reference

The [LLVM Language Reference](https://llvm.org/docs/LangRef.html#phi-instruction) specifies phi semantics. The chapter contains the concepts needed to follow the examples independently.
