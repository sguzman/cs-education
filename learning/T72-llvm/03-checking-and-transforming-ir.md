# 03 · Checking and transforming IR

**Stage** — C, working knowledge  
**Competencies** — Testing and debugging, optimization passes  
**Previous chapters** — [Source to IR](01-from-source-to-ir.md) and [Control flow](02-control-flow-and-phi.md)

A compiler transformation changes a program's representation. Sometimes it removes an operation, sometimes it rearranges control flow, and sometimes it introduces a new computation to make later work easier. Each change creates two questions. Is the resulting IR well formed? Does it preserve the behavior required by the original program?

LLVM's verifier helps answer the first question. Establishing the second requires reasoning about instruction semantics and the program's intended behavior. The distinction is central to understanding optimizer bugs.

## Well-formed programs

LLVM IR has rules about types, control flow and the availability of values. Every basic block must end with a terminator. An instruction that adds two integers must use compatible types. A value defined in one block must be available wherever an ordinary instruction uses it.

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

```mermaid
flowchart TD
  E["entry"] --> Y["yes: define x"]
  E --> N["no"]
  Y --> D["done: return x"]
  N --> D
```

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

```mermaid
flowchart LR
  A["Original IR"] --> B["Analyze legality"]
  B --> C["Transform"]
  C --> D["Verify structure"]
  D --> E["Check behavior"]
```

To inspect a standard optimization pipeline, save the original function and run

```sh
opt -S -passes=instcombine example.ll -o optimized.ll
```

Instruction combining can simplify this kind of expression. Inspect the output and compare the returned value with the original data dependencies. Exact output can vary across LLVM versions.

## Why correctness needs more than a verifier

Suppose an optimizer replaces integer division by two with an arithmetic right shift by one. For nonnegative signed integers the results agree. For a negative odd integer they can differ. Signed division rounds toward zero, while an arithmetic right shift preserves the sign bit and effectively rounds downward.

For example, signed division of -3 by 2 gives -1. Arithmetic right shift of the two's-complement representation of -3 by one gives -2. Both instructions can appear in well-formed IR. The proposed replacement needs an additional condition or a correction for negative inputs.

This small example illustrates why a transformation's preconditions matter. Structural checks can catch malformed output. Behavioral tests can reveal counterexamples. A correctness argument explains why the transformation is valid throughout the permitted input space.

## Reading diagnostics

When a verifier reports a dominance error, locate the definition and each use of the named value. Draw the incoming paths to the use. When it reports a phi problem, compare the incoming entries with the block's predecessors. For type errors, trace the declared types of the operands and any conversions.

These steps establish a practical method for investigating broken IR. Start with the smallest function that exhibits the issue, preserve the relevant control flow and inspect the result after each transformation. Once the structure is valid, compare behavior against the intended specification.

## Further reference

The [LLVM Language Reference](https://llvm.org/docs/LangRef.html) and [New Pass Manager documentation](https://llvm.org/docs/NewPassManager.html) provide formal details and implementation guidance.
