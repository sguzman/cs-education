# 09 · Frontend diagnostics and correctness

**Stage** — C · Foundation

A compiler serves two audiences. The machine needs a valid executable representation. The person writing a program needs an explanation when the program is invalid. A frontend must preserve enough information to connect a decision in the compiler back to the source text that caused it.

## Locating an error

The [expression compiler](examples/expression.py) stores a zero-based position on each token. It reports a one-based column when it encounters an unexpected character, a missing operand or an unknown name. For `x + )`, the parser expects an expression after the plus sign and reports column 5. For `unknown * 2`, name resolution reports column 1.

These errors arise at different stages. The lexer cannot classify an unexpected character. The parser can classify a closing parenthesis but cannot use it as the beginning of an operand. Name resolution understands the syntax but cannot find the declaration. Keeping these distinctions makes the diagnostic more precise.

A larger frontend typically stores a file identifier and start and end offsets. It can map offsets to line and column numbers when rendering a message. Keeping offsets in the syntax tree also permits diagnostics that point to a use and its earlier declaration.

## Preserve the language contract

A verifier establishes properties of LLVM IR. It cannot prove that a translation implements the source language. Consider a language with left-to-right argument evaluation.

```llvm
declare i32 @next()
declare i32 @combine(i32, i32)

define i32 @run() {
entry:
  %first = call i32 @next()
  %second = call i32 @next()
  %result = call i32 @combine(i32 %first, i32 %second)
  ret i32 %result
}
```

If next increments a counter, reversing the calls or exchanging their results can change the answer. Both versions can be structurally valid IR. The frontend must implement the source language's sequencing rule explicitly.

Numeric rules are equally important. The example compiler specifies wrapping 64-bit arithmetic and emits ordinary integer operations without overflow flags. A language that traps on overflow needs a different lowering, such as an overflow intrinsic followed by a branch to a trap handler. Adding `nsw` alone does not implement a trap.

## Comparing implementations

One way to find frontend defects is to write a small interpreter for the source tree and compare it with compiled execution. The interpreter should implement the source rules directly. For wrapping arithmetic, it can mask results to 64 bits after each operation. Comparing the two implementations across boundary values can expose mistakes in precedence, operand order and conversions.

The comparison needs a clear representation contract. For instance, the bit pattern with all 64 bits set can be displayed as either an unsigned value or a signed value. Comparing raw bit patterns avoids confusing a display convention with a computation error.

Agreement on sampled inputs provides evidence, not a proof for all programs. If both implementations share a faulty parser, their results can agree on the wrong tree. Independent parser tests and source-level examples help cover that blind spot.

## Distinguishing errors from defects

An unknown name is a source error. An instruction referring to a nonexistent basic block is usually a compiler defect. Report the former with a source location and a concise description. For the latter, preserve the generated IR and the tool's diagnostic so the compiler can be debugged.

A practical pipeline checks semantic validity before producing output, then verifies the completed LLVM module. If verification fails, avoid presenting the partially generated module as a successful compilation. When reporting an internal defect, include the source input, compiler version and relevant intermediate representation where available.

## Inspecting the example

The example exits with a nonzero status on a handled error and writes its diagnostic to standard error. Successful IR goes to standard output. This separation allows a shell to redirect the IR to a file without mixing diagnostic text into it.

```sh
python3 examples/expression.py 'x + 3 * y' > expression.ll
llvm-as expression.ll -o expression.bc
```

The second command requires a compatible LLVM installation. Successful assembly checks the IR's structural validity. Establishing that the compiled function implements the intended source expression requires an additional semantic argument or comparison.

[Course index](README.md)
