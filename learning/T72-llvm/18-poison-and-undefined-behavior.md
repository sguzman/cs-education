**[LLVM textbook](README.md) / 18 · Poison and undefined behavior / Entry 19 of 35**

**[← Previous](17-dominance-and-ssa.md) · [Index](README.md) · [Next →](19-alias-analysis.md)**

---

# 18 · Poison and undefined behavior

**Stage** — A · Advanced study

LLVM distinguishes a concrete bit pattern, an undefined value and poison. It also distinguishes producing a problematic value from triggering undefined behavior. These distinctions let optimizers reason about computations that may be moved or simplified while preserving the behavior required by the original program.

## Concrete arithmetic and promises

An unflagged integer addition wraps modulo the integer width. For i8, 127 + 1 produces hexadecimal 80. Interpreted as a signed two's-complement number, that bit pattern is −128.

An addition marked nsw promises that signed overflow does not occur. If it does, the result is poison. The nuw flag makes the corresponding unsigned promise. For example, 255 + 1 overflows unsigned i8, while 127 + 1 overflows signed i8.

```llvm
define i8 @wrap(i8 %x) {
entry:
  %v = add i8 %x, 1
  ret i8 %v
}

define i8 @promised(i8 %x) {
entry:
  %v = add nsw i8 %x, 1
  ret i8 %v
}
```

For a concrete input of 127, wrap returns the bit pattern 80. The second function computes poison. The flag is therefore a semantic promise, and inserting it requires a justification such as a proven input range.

## Propagation and observation

Most instructions propagate poison from their operands. A comparison using a poison operand can itself produce poison. Branching on a poison condition triggers undefined behavior. Other uses, including using a poison pointer for a memory access, can also trigger undefined behavior.

```llvm
define i32 @guarded(i1 %take, i32 %x) {
entry:
  %sum = add nsw i32 %x, 1
  %result = select i1 %take, i32 %sum, i32 0
  ret i32 %result
}
```

With a concrete false take, select chooses zero even if sum is poison. With a true take and the maximum signed x, the result is poison. Select does not propagate poison from its unselected value operand. A poison condition is a different case and makes the result poison.

Returning poison is not automatically immediate undefined behavior in every function. The caller's use and attributes matter. A noundef return contract, for example, excludes poison and undef from the returned value.

## Immediate undefined behavior

Some operations have conditions whose violation triggers immediate undefined behavior. Integer division by zero is one example. Signed division also has an overflow case for the minimum signed value divided by minus one.

A compiler cannot generally move such a division before a guard that excludes the invalid inputs. On an input that previously took the fallback path, the moved operation could already trigger undefined behavior. Selecting the fallback afterward would not undo that execution.

This distinction explains why speculative execution of an unselected poison-producing addition can be legal while speculative execution of an unguarded division can be illegal. The instruction's precise semantics determine the answer.

## Undef and freeze

Undef represents an unspecified value whose uses need not agree. A regular function parameter, by contrast, denotes the supplied value consistently within the execution, absent special values. Freeze takes an undef or poison operand and chooses a concrete value that remains stable across uses of that freeze result.

```llvm
define i1 @stable(i32 %x) {
entry:
  %v = freeze i32 %x
  %same = icmp eq i32 %v, %v
  ret i1 %same
}
```

For a concrete x, freeze preserves x. If x is poison or undef, the chosen value is arbitrary but both operands of the comparison refer to that same frozen result. The comparison is true. Two separate freeze instructions need not make the same choice.

Freeze cannot recover an intended value that was lost through an invalid computation. It is useful when the permitted semantics allow an arbitrary stable choice.

## Refinement

An optimization can remove nondeterministic choices allowed by the original program. It must not introduce behavior forbidden for an execution where the original was defined. This directional relationship is called refinement.

Removing nsw from an addition can make the result more defined. Adding nsw can introduce poison on an input where the original wrapped. An argument about equality of ordinary mathematical results is insufficient to justify the second change.

When reviewing a transformation, identify the operations that can produce poison or immediate undefined behavior, then follow their uses. Pay particular attention to newly executed operations, branch conditions, memory addresses and attributes. The [LLVM language reference](https://llvm.org/docs/LangRef.html#poison-values) supplies the version-specific instruction rules.

---

**[← Previous](17-dominance-and-ssa.md) · [Index](README.md) · [Next →](19-alias-analysis.md)**
