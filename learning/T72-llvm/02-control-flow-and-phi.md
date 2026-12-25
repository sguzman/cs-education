# 02 · Control flow and phi

**Stage** — C, working knowledge  
**Competency** — LLVM IR and SSA  
**Prerequisite** — [Lesson 01](01-from-source-to-ir.md)

A straight-line function has one obvious order of execution. A conditional introduces multiple paths. LLVM represents these paths with basic blocks and branch instructions.

## Follow the paths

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

```mermaid
flowchart TD
  E["entry · compare a and b"] -->|true| L["left"]
  E -->|false| R["right"]
  L --> J["join · select incoming value"]
  R --> J
```

The comparison `icmp sgt` tests whether `%a` is greater than `%b` using signed interpretation. Its result has type `i1`, a one-bit integer. The conditional branch transfers control to one of two blocks.

The join block has two predecessors. The `phi` instruction selects the value associated with the predecessor from which control arrived. It does not evaluate both branches or perform a new comparison.

## Trace two executions

For `a = 9` and `b = 3`, the comparison is true. Execution goes through `left` to `join`. The phi selects `%a`, so the function returns 9.

For `a = 2` and `b = 6`, control arrives from `right`. The phi selects `%b` and returns 6.

A phi must account for the predecessor edges of its block. Phi instructions appear at the beginning of a block. A value used on an incoming edge must be available on that edge.

## Try it

1. Trace `a = -2` and `b = -5`.
2. Explain why replacing the phi with `ret i32 %a` changes the behavior.
3. What happens if the two inputs are equal?

See the [answer notes](answers-foundations.md#lesson-02). The [language reference](https://llvm.org/docs/LangRef.html#phi-instruction) describes phi precisely.
