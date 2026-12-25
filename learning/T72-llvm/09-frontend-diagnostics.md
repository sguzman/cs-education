# 09 · Frontend diagnostics and correctness

**Stage** — C · Foundation

A frontend can produce valid LLVM IR while miscompiling the source language. Structural validity is necessary, but the translation must also implement the language's rules.

## Evaluation order

Suppose a source language evaluates function arguments from left to right. An expression such as `combine(next(), next())` can produce different results depending on the order of the calls. The frontend must emit calls in the order required by the language.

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

The calls may have observable effects. Their order is therefore part of the translation's meaning. A source language with different evaluation rules may require a different lowering strategy.

## Diagnostics at the right layer

An undefined source name should be reported with its location in the source. A verifier error about an instruction generated for that name usually indicates a compiler implementation defect. Preserve source spans and distinguish user errors from internal errors.

A useful validation strategy compares the behavior of a small reference interpreter with the compiled program over representative inputs. Differences can reveal mistakes in scope resolution, evaluation order and numeric conversions.

## Separating two failures

Suppose a language permits shadowing. An inner binding named x hides an outer binding until the inner scope ends. If the emitter fails to restore the outer binding, it may produce valid IR that uses the wrong value.

A structural verifier cannot detect the language-level mistake. A reference interpreter can evaluate the same source program using a separate implementation of scope rules. Comparing results makes the discrepancy visible.

When the source name is genuinely undefined, the frontend should report the name and its source span. Emitting an arbitrary placeholder value risks hiding the original error.

[Course index](README.md)
