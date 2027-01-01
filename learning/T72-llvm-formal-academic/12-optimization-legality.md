**[LLVM · Formal academic edition](README.md) / 12 · Optimization legality / Entry 13 of 35**

**[← Previous](11-constant-propagation.md) · [Index](README.md) · [Next →](13-writing-a-pass.md)**

---

# 12 · Optimization legality

**Stage** — B · Independent application

An optimization is justified only insofar as the replacement respects the behaviours permitted by the original IR. A transformation may remove choices permitted by an original program, but it cannot introduce behavior forbidden for a defined execution.

## Integer arithmetic

Unflagged integer addition wraps at the specified bit width. Flags such as `nsw` and `nuw` state that a particular kind of overflow does not occur. Violating such a flag can produce poison. A pass must establish the flag's precondition before introducing it.

```llvm
%wrapped = add i8 %x, 1
%checked = add nsw i8 %x, 1
```

For the signed input 127, the first instruction yields the bit pattern interpreted as −128. The second yields poison, since its promise of no signed overflow has been violated. Substitution of one instruction for the other therefore requires a semantic justification.

## Speculation

An instruction moved ahead of a branch may execute upon a path on which it was formerly absent. Arithmetic whose inputs present no difficulty can often be speculated, whilst division by a possibly zero denominator requires a further argument.

## Profitability

A legal transformation may nevertheless prove unprofitable for the target and workload in question. Duplication can shorten a chain of dependencies at the expense of code size and register pressure. The judgement of profitability should accordingly rest upon representative measurements, with the argument for correctness established separately.

## A counterexample to a tempting rewrite

Replacing signed division by two with arithmetic right shift by one seems natural. For 6 both give 3. For -3, signed division gives -1 because it rounds toward zero. Arithmetic shift gives -2 because the sign-extended bit pattern corresponds to rounding downward.

A range analysis proving the input nonnegative can justify the simpler rewrite. Without that proof, the transformation needs a correction or a different implementation.

The counterexample is small enough to reason about by hand. It exposes the precise missing precondition, which is more useful than a general claim that the optimization sometimes fails.

## Legality depends on the input domain

The proposed replacement of signed division by an arithmetic shift must be considered over the entire domain of permitted inputs. Division rounds toward zero, whilst the shift rounds negative odd values downward. Thus, for −3, division by two yields −1 and the shift yields −2.

If analysis establishes that `x` is nonnegative at the instruction, the two operations agree for every ordinary integer input in that range. In the absence of such a fact the rewrite is invalid. An alternative implementation may account for the sign before shifting, provided that its intermediate operations also respect LLVM's semantics.

Three questions arise from the example. Does the rewrite produce well-formed IR, preserve the permitted behaviour, and execute efficiently upon the target? An affirmative answer to any one of these questions leaves the others open. The backend may already lower division by a constant efficiently, in which case an explicit rewrite can add complexity without improving execution time.

## A legality argument with a counterexample

Consider replacing signed division by two with an arithmetic right shift by one. For positive 6, both produce 3. For negative -3, division rounds toward zero and produces -1. Arithmetic right shift preserves the sign bit and produces -2.

The counterexample identifies the missing condition. If analysis proves the input nonnegative at the instruction, the ordinary integer results agree. Without that fact, the proposed rewrite is invalid. A proof must cover every permitted input, including the cases excluded by earlier control flow.

## Flags and speculative execution

The addition of `nsw` to an integer addition may introduce poison upon signed overflow. The pass must establish the absence of that overflow wherever the operation executes. A fact established upon one incoming path does not, without further reasoning, hold after the paths have joined.

The movement of an operation out of a conditional may enlarge its domain of execution. Division guarded against a zero denominator can become undefined if moved before the guard. An arithmetic instruction which merely produces unobserved poison presents a different case, and the legality argument must distinguish the precise semantics of the instructions involved.

Profitability is a separate question. Even a legal rewrite may increase code size or register pressure. Compare target output and representative measurements before attributing a performance improvement to the transformation.

## A legality argument over bit patterns

For unflagged `i32` addition, the addition of zero preserves every 32-bit pattern. This establishes the arithmetic identity for ordinary values. The transformation must also account for the semantics of poison and undef and for any flags attached to the operation.

A rewrite may be valid in one direction whilst failing in the reverse direction. The removal of a restrictive flag can make an operation more defined, whereas its addition can introduce poison where the original operation supplied a concrete result. LLVM's refinement rules express this directionality.

## A guarded division

Suppose that a function tests the divisor for zero and performs signed division only upon the nonzero path. Movement of the division ahead of the test can introduce undefined behaviour upon the zero path. There is a further exceptional case when the minimum signed integer is divided by −1.

The legality analysis must establish the preconditions of an operation at its proposed location. A fact available after a branch may be absent before it. Dominance and reasoning about value ranges can establish the points at which such facts hold.

This is why a transformation's matching pattern is only part of its implementation. The legality predicate must account for the complete semantic conditions. The profitability decision can then consider target costs separately.

## A transformation with a missing precondition

Consider a division guarded against a zero divisor. The following IR also guards against signed overflow.

```llvm
define i32 @safe_div(i32 %a, i32 %b) {
entry:
  %zero = icmp eq i32 %b, 0
  br i1 %zero, label %fallback, label %check
check:
  %min = icmp eq i32 %a, -2147483648
  %neg = icmp eq i32 %b, -1
  %overflow = and i1 %min, %neg
  br i1 %overflow, label %fallback, label %divide
divide:
  %q = sdiv i32 %a, %b
  ret i32 %q
fallback:
  ret i32 0
}
```

Were the division moved to entry, it would execute for inputs which formerly returned zero. LLVM signed division is undefined both for a zero divisor and for the minimum signed value divided by −1. A subsequent branch cannot repair an operation already executed with invalid operands. A hoist therefore requires proof that both cases are impossible at the destination, or a transformation which preserves the guards.

## Memory and execution paths

Suppose that a load occurs only when a pointer is nonnull. Its movement ahead of the check may result in a null dereference. Even nonnullness does not establish that the required number of bytes can be accessed with the necessary alignment. The argument must concern the particular access as well as the pointer.

A store cannot in general be moved across a load which may access the same bytes. In the sequence `store 1, p` followed by `load q`, the load may obtain 1 when the pointers alias. Reversal could expose the previous value. Disjoint byte ranges can justify the change for ordinary accesses, subject to the other ordering constraints.

## Refinement and flags

For 127 plus 1, an unflagged `i8` addition yields the hexadecimal bit pattern 80. With `nsw`, the same inputs yield poison. The appearance of signed arithmetic in the source is insufficient grounds for introducing the flag. A source contract or a proven range must exclude signed overflow.

Poison may propagate through instructions and trigger undefined behaviour at particular uses, including a branch condition. Removing a restrictive flag can render a program more defined. The two directions of a rewrite consequently require separate arguments, as the account of poison in chapter 18 further illustrates.

## Legality and cost

A transformation which preserves behaviour may still be unprofitable. Hoisting an inexpensive operation can lengthen the live range of its result and increase register pressure. Duplication may reduce dependency latency whilst enlarging the instruction footprint. A target cost model estimates these effects, but its estimate cannot override a failed legality check.

## Analytical synthesis

The distinction between signed division and arithmetic shift illustrates the importance of the input domain. Agreement on positive examples leaves negative cases unresolved, and an added overflow promise requires an independent justification.

---

**[← Previous](11-constant-propagation.md) · [Index](README.md) · [Next →](13-writing-a-pass.md)**
