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

## Diagnosing a scope error

Consider a language in which an inner block can shadow a name.

```text
let x = 4
{
    let x = 9
    use(x)
}
return x
```

The inner use refers to 9, and the return refers to 4. A frontend can implement this with a stack of environments. Entering the block pushes a new frame. Lookup searches from the innermost frame outward. Exiting the block removes that frame.

If the compiler overwrites the outer binding instead, the generated function may return 9. LLVM's verifier cannot detect the mistake because the IR may be perfectly well formed. The error is in the relationship between the source and IR.

A diagnostic for an unknown name should identify the source location and the unresolved name. Keep these errors separate from internal compiler failures such as a missing IR value. This distinction helps readers understand whether they need to edit their program or investigate the compiler.

## Locating a frontend defect

Imagine a source language in which function arguments are evaluated from left to right. A function call uses two expressions that each update a counter. The order affects both the returned values and the final counter.

A reference interpreter can define the expected behavior for a small example. The frontend emits one call for the first expression, then the second call, and finally the outer call. Reversing the first two calls may still produce well-formed IR. The verifier checks structural rules and cannot infer the source language's evaluation order.

## Separating diagnostic layers

A source type error should be reported using the source location and the expected and actual types. An internal IR type mismatch usually indicates a defect in the frontend after semantic checking. Preserve source spans through parsing and semantic analysis so errors remain useful.

When investigating a mismatch, compare source interpretation with the emitted IR before optimization. If the initial IR already implements the wrong behavior, later passes may be entirely correct on that input. This boundary narrows the investigation to lowering, name resolution or type conversion.

[Course index](README.md)
