# 18 · Poison and undefined behavior

**Stage** — A · Advanced study

LLVM distinguishes ordinary values from special semantic cases such as poison. Poison can arise from violating an instruction's promised conditions, including signed overflow on an addition marked `nsw`.

An unflagged `add i8 127, 1` produces the bit pattern 128. An `add nsw` for the same inputs produces poison. This difference matters when a transformation introduces flags based on assumptions that have not been established.

Poison may propagate through computations. Certain uses, such as a branch condition, can trigger undefined behavior. The exact rules depend on the instruction. The `freeze` instruction can turn poison or undef into a fixed arbitrary value for that dynamic execution, but it does not establish a particular intended value.

Correct transformations must account for these cases in addition to ordinary arithmetic. A proof based only on mathematical integers can miss the finite-width and poison semantics of IR.

## A flag changes the contract

For `i8`, the signed range is -128 through 127. Adding one to 127 with an ordinary add yields the bit pattern for -128. Adding one with `nsw` produces poison.

```llvm
%a = add i8 127, 1
%b = add nsw i8 127, 1
```

The first result is a concrete bit pattern. The second is poison. Poison is not an immediate trap at the instruction. It can propagate, and certain uses can cause undefined behavior. For example, branching on poison is undefined.

A transformation that inserts `nsw` into an arbitrary addition may introduce poison on a previously defined input. A range proof that excludes signed overflow can justify the flag. The distinction also explains why replacing LLVM arithmetic with mathematical integer arithmetic in a proof requires explicit range assumptions.

## Refinement and deferred errors

The distinction between poison and immediate undefined behavior explains why some speculative transformations are legal. An instruction can produce poison without immediately making the entire execution undefined. Whether poison becomes consequential depends on its later uses.

```llvm
define i8 @example(i1 %take, i8 %x) {
entry:
  %sum = add nsw i8 %x, 1
  %result = select i1 %take, i8 %sum, i8 0
  ret i8 %result
}
```

For x equal to 127, the addition produces poison. When take is false, the select chooses zero and does not propagate poison from the unselected value. When take is true, the result is poison. A caller that uses the returned value in a context requiring a defined value can encounter undefined behavior. The precise effect depends on the use and any applicable attributes.

A branch on poison is undefined behavior. By contrast, an unselected value of a select does not contaminate its result. Treating every poison-producing instruction as an immediate trap would incorrectly rule out transformations that LLVM permits.

## Freeze and arbitrary values

Freeze produces a concrete value when its operand is poison or undef. The result is fixed for uses of that dynamic execution of the freeze instruction. It can be useful when a transformation needs a stable value, but it does not recover the intended mathematical result.

```llvm
%stable = freeze i8 %possibly_poison
```

Two uses of stable agree. Two separate freezes need not choose the same arbitrary value. A proof involving freeze must account for this choice rather than assuming it always becomes zero.

The practical consequence is to reason about the entire path from a potentially poison-producing operation to its uses. Adding flags, replacing selects with branches or moving computations can change which values are observed. Structural verification cannot establish that such a rewrite preserves refinement.

## Why refinement is directional

A transformation can sometimes make a program more defined. For example, replacing a computation that may yield poison with a concrete value can be permitted in a suitable context. The reverse direction can introduce a new failure into a previously defined execution. LLVM optimization correctness is therefore often expressed as refinement.

Consider an unflagged 8-bit addition followed by a signed comparison. At x equal to 127, adding one wraps to the bit pattern representing -128. The comparison can observe that value. If a transformation adds `nsw`, the addition instead produces poison at that input. A later branch using the comparison can become undefined.

A proof that x is at most 126 under signed interpretation excludes this particular overflow. The proof must hold on every path reaching the instruction. A condition established on only one branch cannot justify the flag after an unrestricted merge.

## Distinguishing immediate and deferred behavior

A potentially invalid memory access cannot generally be moved onto a path where it never executed. A poison-producing arithmetic instruction can sometimes be computed speculatively if its result is not observed on the other path. This difference is one reason that LLVM models poison separately from immediate undefined behavior.

The distinction is instruction-specific. Consult the semantics of each instruction when reasoning about speculation. For example, integer division by zero has undefined behavior, while signed overflow on an addition with `nsw` produces poison.

A `freeze` can stabilize an arbitrary value for a dynamic execution. It cannot establish that the arbitrary value equals a source-level result. Correctness arguments must explain why any permitted choice remains acceptable.

## Deferred invalidity

Poison can flow through computations without immediately causing undefined behavior. This matters because a compiler can sometimes move a computation onto a path where its result is never used. The exact instruction rules decide whether this is safe.

```llvm
define i32 @guarded(i1 %take, i32 %x) {
entry:
  %sum = add nsw i32 %x, 1
  %result = select i1 %take, i32 %sum, i32 0
  ret i32 %result
}
```

For a concrete false condition, select chooses zero even if the unselected sum is poison. For a true condition and the maximum signed input, the addition produces poison and the selected result is poison. A caller that branches on a comparison derived from that result can encounter undefined behavior. A poison return can also violate a return attribute such as noundef.

## Freeze and stability

Freeze converts a poison or undef operand into an arbitrary but fixed value of the type for that dynamic execution of the instruction. All uses of the same frozen result observe the same value. Separate freeze instructions need not choose the same value.

```llvm
%stable = freeze i32 %possibly_poison
%equal = icmp eq i32 %stable, %stable
```

The comparison is true for any concrete value selected by freeze. Freeze does not establish that the selected value equals an intended source value. It is useful when a transformation needs a stable choice and the original semantics permit that choice.

Undef has different semantics from a fixed unknown runtime input. Historically, separate uses of undef can take different values. Do not use it as an ordinary placeholder for a value that must remain consistent. The LLVM language reference defines the precise semantics for the version being used.

[Course index](README.md)
