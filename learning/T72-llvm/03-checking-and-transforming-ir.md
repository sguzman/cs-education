# 03 · Checking and transforming IR

**Stage** — C, working knowledge  
**Competencies** — Testing and debugging, optimization passes  
**Prerequisites** — [Lesson 01](01-from-source-to-ir.md) and [Lesson 02](02-control-flow-and-phi.md)

LLVM provides a verifier that checks structural rules for IR. It can detect problems such as a type mismatch or a value used where its definition does not dominate the use. Dominance means that every path from the function entry to the use passes through the definition, with special handling for phi incoming edges.

## A value on only one path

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

When the branch takes `no`, execution reaches `done` without executing the definition of `%x`. The return therefore uses a value that does not dominate the use. A phi can supply a value for each incoming path.

```llvm
done:
  %result = phi i32 [ %x, %yes ], [ 0, %no ]
  ret i32 %result
```

This repair makes the intended behavior explicit. It returns 5 on the yes path and 0 on the no path.

## Run a structural check

Save the repaired function as `example.ll` and use an installed LLVM toolchain.

```sh
llvm-as example.ll -o example.bc
opt -passes=verify -disable-output example.bc
```

Tool availability and versions vary. The assembler may reject invalid IR during assembly before the explicit verifier command runs. A successful verification establishes structural validity. It does not establish that the function computes the intended result.

## Understand a small optimization

```llvm
%a = add i32 %x, 0
%r = mul i32 %a, 1
```

For these unflagged integer operations, adding zero and multiplying by one preserve the value. An optimizer can replace uses of `%r` with `%x` and remove the redundant instructions. Testing must still consider the surrounding function and the precise semantics of any flags or operations.

```mermaid
flowchart LR
  A["Valid IR"] --> B["Analyze and transform"]
  B --> C["Verify structure"]
  C --> D["Test behavior"]
```

## Try it

1. Explain the verifier problem in `@broken`.
2. Change the phi's no-path value to 7. Predict the result for each branch.
3. Explain why verifier success alone cannot establish that 7 is the correct result.

See the [answer notes](answers-foundations.md#lesson-03). For further detail, consult the [LLVM language reference](https://llvm.org/docs/LangRef.html).
