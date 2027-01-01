**[LLVM · Formal academic edition](README.md) / 02 · Control flow and phi / Entry 3 of 35**

**[← Previous](01-from-source-to-ir.md) · [Index](README.md) · [Next →](03-checking-and-transforming-ir.md)**

---

# 02 · Control flow and phi

**Stage** — C, working knowledge  
**Competency** — LLVM IR and SSA  
**Previous chapter** — [From source to IR](01-from-source-to-ir.md)

The passage of control through a function is readily described as a sequence until a conditional or a loop introduces alternative paths. A loop, in particular, introduces a path that returns to an earlier part of the function. LLVM represents both using basic blocks and explicit transfers of control.

A basic block contains instructions that execute in order when control enters the block. Its final instruction determines what happens next. A return ends the function. A branch transfers control to another block. The blocks and their possible transfers form a control-flow graph.

## From an expression to a graph

A function returning the larger of two signed integers affords a simple illustration of the passage from an expression to a control-flow graph.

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

![Conditional control flow and the join block](../T72-llvm/assets/02-control-flow-and-phi-1.png)

The arrows represent possible transfers, not simultaneous execution. For one invocation, control takes one branch. The join is reachable from either predecessor.

## The meaning of phi

The phi instruction selects its value according to the edge by which control enters the block. The pair `[ %a, %left ]` associates the value `%a` with the incoming edge from `left`. The second pair associates `%b` with the edge from `right`.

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

The value supplied to a loop header upon first entry may differ from that supplied by the preceding iteration.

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

## How a frontend represents a changing variable

Consider a running total that starts at zero and changes on each loop iteration. A source-level variable can be assigned repeatedly. In SSA, the value entering an iteration and the value produced by that iteration have different definitions.

The loop from earlier contains two phi instructions. One tracks the index and the other tracks the accumulated sum. Both select initial values on the edge from `entry`. Both select values produced by `body` on the back edge.

![Loop header, body and exit control flow](../T72-llvm/assets/02-control-flow-and-phi-2.png)

The back edge explains why a phi can refer to a name whose definition appears later in the textual listing. The value must be available on that incoming edge. Textual order across blocks does not by itself determine execution order.

For a loop with several exits, the same principle applies. A value computed on one exit path may be unavailable on another. The compiler can introduce a join with a phi or keep separate return blocks. Both forms can represent the same source-level behavior.

## A conditional with side effects

A branch can protect an operation that is valid only under a condition. Imagine a function that divides by a supplied integer only when that integer is nonzero.

```llvm
define i32 @safe_divide(i32 %x, i32 %denom) {
entry:
  %ok = icmp ne i32 %denom, 0
  br i1 %ok, label %divide, label %fallback
divide:
  %quotient = sdiv i32 %x, %denom
  br label %join
fallback:
  br label %join
join:
  %result = phi i32 [ %quotient, %divide ], [ 0, %fallback ]
  ret i32 %result
}
```

This example also requires the signed division not to overflow, which occurs for the minimum signed value divided by -1. The zero check alone does not establish that condition. The example illustrates a control dependency, and the caller must satisfy the additional division precondition.

Moving the division above the branch would make it execute even when the denominator is zero. LLVM signed division by zero has undefined behavior. A transformation that introduces this behavior on a previously defined path is invalid.

A `select` can choose between values that are already available. It cannot make an earlier division conditional. This is why replacing a branch with a select requires more reasoning than observing that the final values look similar.

## Dominance and the shape of a graph

A block dominates another when every path from the entry to the latter passes through the former. The entry dominates every reachable block. A block on only one side of a diamond generally does not dominate the join.

This relationship lets a compiler determine whether an ordinary value is available at a use. Within one block, instruction order also matters. Across blocks, a definition must dominate the use. Phi operands are checked on their incoming edges.

Consider a function where the entry computes a common value before branching. Both branches can use that value because every path to either branch passes through the definition. If the computation moves into only one branch, the other branch can no longer use it directly. The graph has changed the availability of the value.

## From the graph back to the source

Source-level structure and IR structure do not have a one-to-one relationship. An early return can remove the need for a join. A loop may be represented using several blocks for testing, updating and exiting. An optimization may combine blocks or duplicate a small computation.

The stable way to read these forms is to trace control transfers and value dependencies. The source syntax can help explain intent, but the IR itself determines which instructions execute and which values reach a return.

## Further reference

The [LLVM Language Reference](https://llvm.org/docs/LangRef.html#phi-instruction) specifies phi semantics. The chapter contains the concepts needed to follow the examples independently.

## Analytical synthesis

A phi instruction records the value associated with each incoming edge of a block. The graph, rather than the order in which blocks happen to be printed, determines which of these values is selected upon entry.

---

**[← Previous](01-from-source-to-ir.md) · [Index](README.md) · [Next →](03-checking-and-transforming-ir.md)**
