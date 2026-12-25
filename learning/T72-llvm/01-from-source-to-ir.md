# 01 · From source to IR

**Stage** — C, working knowledge  
**Competency** — LLVM IR and SSA

A compiler often needs a representation that is easier to analyze than source text and less tied to a processor than machine instructions. LLVM's intermediate representation, or IR, provides one such representation. It makes operations, types and control flow explicit.

```mermaid
flowchart LR
  A["Source program"] --> B["Frontend"]
  B --> C["LLVM IR"]
  C --> D["Optimization"]
  D --> E["Target code"]
```

The frontend translates source-language rules into IR. Optimization can change the representation while preserving permitted observable behavior. A backend then generates code for a target such as x86-64. LLVM IR can also be interpreted or compiled at runtime.

## Read a function

Consider a C function that computes twice a number plus one.

```c
int twice_plus_one(int x) {
    return x * 2 + 1;
}
```

One possible LLVM IR representation for a 32-bit integer interface is

```llvm
define i32 @twice_plus_one(i32 %x) {
entry:
  %twice = mul i32 %x, 2
  %result = add i32 %twice, 1
  ret i32 %result
}
```

Read the function from top to bottom. `define` introduces a function, `@twice_plus_one` names it, and `i32` describes a 32-bit integer type. The parameter `%x` is a local value. The label `entry` names the first basic block. A basic block is a sequence of instructions ending in a control-flow instruction such as `ret`.

The multiplication produces `%twice`. The addition produces `%result`. Neither instruction updates an earlier value. This is an example of static single assignment, or SSA. Each SSA value has one definition, although it may be used many times.

## Work through an input

For `%x = 4`, multiplication produces 8 and addition produces 9. The return instruction returns 9. Ordinary integer `add` and `mul` operate modulo the bit width. Flags such as `nsw` change the semantics when signed overflow occurs, so they require care.

A common misconception is that `%twice` must occupy a physical register. It is an IR value. The backend may put it in a register, combine its computation with another instruction, or eliminate it.

## Try it

1. Trace the function for `%x = 7`.
2. Identify the type of `%result` and its two operands.
3. Explain why assigning a second instruction result to `%twice` would violate SSA.

Check your reasoning in the [answer notes](answers-foundations.md#lesson-01). Continue when you can read a similar function without translating every symbol by guesswork.

The [LLVM Language Reference](https://llvm.org/docs/LangRef.html) provides additional detail on integer instructions.
