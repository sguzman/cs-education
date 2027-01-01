**[LLVM · Formal academic edition](README.md) / 09 · Frontend diagnostics and correctness / Entry 10 of 35**

**[← Previous](08-lowering-expressions.md) · [Index](README.md) · [Next →](10-pass-pipelines.md)**

---

# 09 · Frontend diagnostics and correctness

**Stage** — C · Foundation

The compiler must provide an executable representation for the machine and an intelligible account of errors for the person who wrote the source. For the latter audience, an explanation is required when the program is invalid. A frontend must preserve enough information to connect a decision in the compiler back to the source text that caused it.

## Locating an error

The [expression compiler](../T72-llvm/examples/expression.py) stores a zero-based position on each token. It reports a one-based column when it encounters an unexpected character, a missing operand or an unknown name. For `x + )`, the parser expects an expression after the plus sign and reports column 5. For `unknown * 2`, name resolution reports column 1.

These errors arise at different stages. The lexer cannot classify an unexpected character. The parser can classify a closing parenthesis but cannot use it as the beginning of an operand. Name resolution understands the syntax but cannot find the declaration. Keeping these distinctions makes the diagnostic more precise.

A larger frontend typically stores a file identifier and start and end offsets. It can map offsets to line and column numbers when rendering a message. Keeping offsets in the syntax tree also permits diagnostics that point to a use and its earlier declaration.

## Preserve the language contract

The verifier establishes properties of the emitted IR, whilst the language contract determines whether the translation is correct. It cannot prove that a translation implements the source language. Consider a language with left-to-right argument evaluation.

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

A small interpreter for the source tree provides one means of comparing the intended result with that of compiled execution. The interpreter should implement the source rules directly. For wrapping arithmetic, it can mask results to 64 bits after each operation. Comparing the two implementations across boundary values can expose mistakes in precedence, operand order and conversions.

The comparison needs a clear representation contract. For instance, the bit pattern with all 64 bits set can be displayed as either an unsigned value or a signed value. Comparing raw bit patterns avoids confusing a display convention with a computation error.

Agreement on sampled inputs provides evidence, not a proof for all programs. If both implementations share a faulty parser, their results can agree on the wrong tree. Independent parser tests and source-level examples help cover that blind spot.

## Distinguishing errors from defects

An unknown name constitutes a source error, whereas a reference to a nonexistent basic block ordinarily indicates a compiler defect. An instruction referring to a nonexistent basic block is usually a compiler defect. Report the former with a source location and a concise description. For the latter, preserve the generated IR and the tool's diagnostic so the compiler can be debugged.

A practical pipeline checks semantic validity before producing output, then verifies the completed LLVM module. If verification fails, avoid presenting the partially generated module as a successful compilation. When reporting an internal defect, include the source input, compiler version and relevant intermediate representation where available.

## Inspecting the example

The example exits with a nonzero status on a handled error and writes its diagnostic to standard error. Successful IR goes to standard output. This separation allows a shell to redirect the IR to a file without mixing diagnostic text into it.

```sh
python3 examples/expression.py 'x + 3 * y' > expression.ll
llvm-as expression.ll -o expression.bc
```

The second command requires a compatible LLVM installation. Successful assembly checks the IR's structural validity. Establishing that the compiled function implements the intended source expression requires an additional semantic argument or comparison.

## Implementation · The command-line boundary

The final part of the expression compiler separates generated output from diagnostics.

```python
if __name__ == "__main__":
    try:
        if len(sys.argv) != 2:
            raise ValueError("usage: expression.py 'x + 3 * y'")
        print(compile_expression(sys.argv[1]), end="")
    except ValueError as error:
        print(error, file=sys.stderr)
        sys.exit(1)
```

The argument count is checked before reading the expression. A ValueError from tokenization, parsing or name resolution is caught at the boundary. The program prints the message to standard error and exits with status 1. Successful compilation prints only IR to standard output.

For example, the command below writes a module to a file when compilation succeeds.

```sh
python3 examples/expression.py '(x + y) * (x - y)' > expression.ll
```

A shell may create or truncate the output file before Python starts. A failed invocation therefore does not guarantee that the destination is unchanged. A build system that needs atomic replacement can write to a temporary file and rename it only after the compiler and verifier succeed.

The implementation reports the first error encountered. A production frontend may recover at statement boundaries and report several errors, but recovery requires a rule for where parsing resumes. Without one, a single missing delimiter can produce many misleading follow-on messages.

## Analytical synthesis

A source position, preserved through tokenization and parsing, makes it possible to locate a semantic error in the original text. A verifier failure in emitted IR instead calls for examination of the compiler, whose output must satisfy the structural rules independently of the source diagnostic.

---

**[← Previous](08-lowering-expressions.md) · [Index](README.md) · [Next →](10-pass-pipelines.md)**
