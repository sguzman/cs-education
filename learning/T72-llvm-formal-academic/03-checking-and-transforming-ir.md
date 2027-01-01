**[LLVM · Formal academic edition](README.md) / 03 · Checking and transforming IR / Entry 4 of 35**

**[← Previous](02-control-flow-and-phi.md) · [Index](README.md) · [Next →](04-types-and-layout.md)**

---

# 03 · Checking and transforming IR

**Stage** — C, working knowledge  
**Competencies** — Testing and debugging, optimization passes  
**Previous chapters** — [Source to IR](01-from-source-to-ir.md) and [Control flow](02-control-flow-and-phi.md)

A transformation of a program alters its representation, and may thereby expose questions which no inspection of its surface form can settle. Sometimes it removes an operation, sometimes it rearranges control flow, and sometimes it introduces a new computation to make later work easier. Each change creates two questions. Is the resulting IR well formed? Does it preserve the behavior required by the original program?

LLVM's verifier helps answer the first question. Establishing the second requires reasoning about instruction semantics and the program's intended behavior. The distinction is central to understanding optimizer bugs.

## Well-formed programs

The rules of LLVM IR concern types, the structure of control flow and the availability of values at their uses. Every basic block must end with a terminator. An instruction that adds two integers must use compatible types. A value defined in one block must be available wherever an ordinary instruction uses it.

Consider this invalid function.

```llvm
define i32 @broken(i1 %flag) {
entry:
  br i1 %flag, label %yes, label %no
yes:
  %x = add i32 2, 3
  br label %done
no:
  br label %done
done:
  ret i32 %x
}
```

The value `%x` is defined in `yes`. The block `done` can also be reached through `no`. Along that path, control never passes through the definition of `%x`.

![Invalid definition on one path to a join](../T72-llvm/assets/03-checking-and-transforming-ir-1.png)

A definition dominates a use when every path from the function entry to the use passes through the definition. The definition in `yes` does not dominate the return in `done`. LLVM therefore rejects the function.

This rule is about the structure of the control-flow graph. Even if a programmer believes that a particular input will always take the yes branch, the function still contains a path on which the value is unavailable.

## Repairing the merge

Suppose the intended function returns 5 when the flag is true and 0 otherwise. A phi instruction can express this behavior.

```llvm
define i32 @repaired(i1 %flag) {
entry:
  br i1 %flag, label %yes, label %no
yes:
  %x = add i32 2, 3
  br label %done
no:
  br label %done
done:
  %result = phi i32 [ %x, %yes ], [ 0, %no ]
  ret i32 %result
}
```

The incoming value `%x` is available on the edge from `yes` to `done`. The constant zero is available on the edge from `no`. The return uses `%result`, which is defined in the block containing the return.

Phi operands are treated as uses on their corresponding incoming edges. This is why a value from one predecessor can be an incoming operand even though it does not dominate the entire join block.

The repair is structurally valid, but the choice of zero comes from the specification we supplied. If the intended result on the no path were 7, this function would still pass structural verification while computing the wrong result.

## Checking with LLVM

Save the repaired function in `example.ll`. With a compatible LLVM installation, assemble and verify it using

```sh
llvm-as example.ll -o example.bc
opt -passes=verify -disable-output example.bc
```

The assembler may detect invalid IR before the second command runs. A successful command normally produces no diagnostic. Tool names and options can vary with the installed LLVM version.

A type error is another way to see the verifier's role. In an instruction such as `add i32 %x, 1`, the operands must have the declared type. Passing an `i64` value where an `i32` is expected requires an explicit conversion with the appropriate semantics. The compiler cannot infer whether truncation, sign extension or zero extension was intended.

## A small optimization

Consider this function.

```llvm
define i32 @identity_chain(i32 %x) {
entry:
  %a = add i32 %x, 0
  %b = mul i32 %a, 1
  ret i32 %b
}
```

Adding zero and multiplying by one preserve an ordinary integer value. The optimizer can replace the uses of `%b` with `%x` and remove the two instructions.

```llvm
define i32 @identity_chain(i32 %x) {
entry:
  ret i32 %x
}
```

The transformation reduces the number of instructions and leaves the result unchanged for ordinary values. LLVM's full semantics also include poison and other special cases. A general optimization must respect the applicable rules for those values and any instruction flags.

![Transformation and verification stages](../T72-llvm/assets/03-checking-and-transforming-ir-2.png)

To inspect a standard optimization pipeline, save the original function and run

```sh
opt -S -passes=instcombine example.ll -o optimized.ll
```

Instruction combining can simplify this kind of expression. Inspect the output and compare the returned value with the original data dependencies. Exact output can vary across LLVM versions.

## Why correctness needs more than a verifier

The structural validity of a replacement leaves open the question whether it preserves the behaviour of the original computation. For nonnegative signed integers the results agree. For a negative odd integer they can differ. Signed division rounds toward zero, while an arithmetic right shift preserves the sign bit and effectively rounds downward.

For example, signed division of -3 by 2 gives -1. Arithmetic right shift of the two's-complement representation of -3 by one gives -2. Both instructions can appear in well-formed IR. The proposed replacement needs an additional condition or a correction for negative inputs.

This small example illustrates why a transformation's preconditions matter. Structural checks can catch malformed output. Behavioral tests can reveal counterexamples. A correctness argument explains why the transformation is valid throughout the permitted input space.

## Reading diagnostics

When a verifier reports a dominance error, locate the definition and each use of the named value. Draw the incoming paths to the use. When it reports a phi problem, compare the incoming entries with the block's predecessors. For type errors, trace the declared types of the operands and any conversions.

These steps establish a practical method for investigating broken IR. Start with the smallest function that exhibits the issue, preserve the relevant control flow and inspect the result after each transformation. Once the structure is valid, compare behavior against the intended specification.

## The difference between a proof and a test

A test compares behaviour on selected executions with an expected result, and its evidential scope is consequently limited. Tests are especially useful when a transformation has a small counterexample. They can demonstrate that a transformation is wrong. A passing set of tests generally cannot establish that it is correct for every possible input.

For a 32-bit input, even one integer parameter admits more than four billion bit patterns. A test suite that examines a few hundred values covers a tiny portion of that space. The situation becomes more complex when memory and control flow are involved.

A correctness argument focuses on the semantic relationship between the original and transformed programs. For the identity chain above, the argument follows from the arithmetic rules for unflagged integer operations. For a more complicated transformation, the argument may require facts about a branch condition, a range of values or whether two pointers can refer to the same memory.

The practical workflow combines these methods. The verifier checks structural invariants. Tests look for concrete behavioral differences. Analysis establishes the conditions under which a transformation is legal.

## Memory and ordering

Consider two stores through pointers.

```llvm
define i32 @observe(ptr %p, ptr %q) {
entry:
  store i32 1, ptr %p
  store i32 2, ptr %q
  %value = load i32, ptr %p
  ret i32 %value
}
```

Assume both pointers are valid and consider two cases. If they refer to distinct, nonoverlapping locations, the function returns 1. If they refer to the same location, the second store changes the value that the load reads, and the function returns 2.

An optimization that replaces the load with the constant 1 would be wrong for the second case. The IR would remain well formed. Its types and control flow would be valid. The error would come from an unjustified assumption about aliasing.

An analysis can sometimes establish that the locations do not overlap. A frontend can also provide appropriate information when source-language rules justify it. Such information must accurately describe the program. Incorrect assumptions can make otherwise sound optimizations produce unexpected results.

This example illustrates why memory transformations require reasoning beyond the value dependencies visible in SSA. The order of memory operations can matter even when the operations have no ordinary SSA dependency on one another.

## Reading a transformation as a change in dependencies

A transformation often becomes easier to understand when the original and replacement are considered together.

```llvm
; Before
%a = add i32 %x, 0
%b = mul i32 %a, 1

; After
; Uses of %b can refer to %x.
```

The original computation creates a chain from `%x` to `%a` to `%b`. Removing the chain requires updating every use of the removed values. Leaving a use behind would create an invalid reference.

The operation is straightforward because both instructions are pure arithmetic in this example. An instruction that writes memory cannot be removed merely because its result is unused. Its effect may be observable elsewhere.

A pass also needs to maintain the structural information that other passes rely on. When a transformation changes control flow, previously computed information about dominance or loops may become invalid. LLVM's pass infrastructure provides ways to report which analyses remain valid.

## Understanding the scope of a diagnostic

A diagnostic describes a particular failure in the input the tool examined. A parser may reject a malformed instruction before the verifier can inspect the function. A verifier may accept an instruction's syntax and later reject its relationship to other instructions.

For example, the invalid function at the beginning of this chapter uses a value on a path where its definition is unavailable. The syntax of the return is recognizable. The problem becomes apparent when the function's control-flow graph and value definitions are considered together.

When investigating an optimization failure, preserve the original input and the transformed output. Compare the smallest relevant functions and record the tool version and pass pipeline. A change in the pipeline can expose or conceal a bug by changing the representation supplied to a later pass.

This record makes a failure easier to reproduce and helps distinguish a malformed transformation from an incorrect assumption about source behavior. It also provides the context needed to explain the issue to another compiler developer.

## Further reference

The [LLVM Language Reference](https://llvm.org/docs/LangRef.html) and [New Pass Manager documentation](https://llvm.org/docs/NewPassManager.html) provide formal details and implementation guidance.

## Analytical synthesis

Structural verification and semantic justification answer different questions. A well-formed replacement may still alter the behaviour of a defined execution, so that the proposed transformation requires an argument in addition to a successful verifier run.

---

**[← Previous](02-control-flow-and-phi.md) · [Index](README.md) · [Next →](04-types-and-layout.md)**
