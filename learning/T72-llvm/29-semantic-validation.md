**[LLVM textbook](README.md) / 29 · Semantic validation / Entry 30 of 35**

**[← Previous](28-reduction-and-diagnosis.md) · [Index](README.md) · [Next →](30-performance-evaluation.md)**

---

# 29 · Semantic validation

**Stage** — A · Advanced study

Translation validation examines a particular transformation result against its input. It aims to establish that the output refines the behavior permitted by the input under the relevant semantics.

For simple arithmetic, a direct argument may suffice. For more complex IR, tools can encode a bounded problem for a solver. Such tools must model relevant features including finite-width integers, poison and memory.

A successful bounded check has a scope. It may cover only supported instructions or a limited number of loop iterations. Record those limits when interpreting the result.

Validation complements regression testing. Tests protect known cases against regressions. Semantic analysis can expose a family of counterexamples that a small collection of examples misses.

## Refinement and bounded checks

A source IR function may permit more than one behavior in a semantic model. A correct optimization must produce behavior permitted by the source under the relevant refinement relation. Equality of a few sampled outputs is insufficient.

A solver-based validator can encode a pair of functions and search for a counterexample. If it finds one, inspect the input and the semantic assumptions. If it finds none within a bound, the result applies to the modeled domain and bound.

Loops, external calls and memory can limit the scope of such a check. Record unsupported features and timeouts explicitly. An inconclusive result is not evidence of correctness.

## A refinement example

Consider replacing an unflagged integer addition of zero with its input. For ordinary bit patterns, adding zero produces the same bit pattern at the same width. The transformed function can return the input directly.

A more dangerous rewrite adds a signed-no-overflow flag to an arbitrary addition. For an 8-bit input of 127, adding one without the flag yields the bit pattern 128. With the flag, signed overflow produces poison. The new operation can therefore introduce a behavior that the original did not permit.

A validator can search for such a counterexample using bit-vector constraints. It must model the relevant LLVM semantics, including poison and the conditions under which it matters. A mathematical integer model alone misses fixed-width overflow.

For a loop transformation, a bounded validator may explore only a limited number of iterations. Finding a counterexample can refute the rewrite within the modeled conditions. Finding none establishes only the stated bounded result unless an additional argument covers arbitrary iterations. Report the bound, supported instructions and any timeouts with the result.

## A bounded validation result

Consider a loop that repeatedly adds one to an 8-bit value. A proposed transformation replaces several iterations with a multiplication or addition by the iteration count. For ordinary wrapping arithmetic, a proof can use modular arithmetic. If the original operations carry overflow flags, the proof must also track when poison may arise.

A bounded validator can unroll the loop for a chosen number of iterations and encode the resulting paths as constraints. It then searches for an input on which the transformed program violates the source's permitted behavior. A satisfying assignment is a candidate counterexample that can be inspected.

An unsatisfiable result establishes the encoded property for the modeled domain. If the encoding covers only four iterations, it does not by itself establish correctness for a million iterations. An independent invariant or induction argument can extend the result.

## Interpreting tool outcomes

A timeout means the tool did not resolve the query within its resources. Unsupported instructions can also prevent a conclusion. Keep these outcomes separate from a successful check.

When a counterexample involves memory, inspect the modeled allocation, alignment and aliasing assumptions. When it involves poison, follow the value to the use that makes the difference observable. A counterexample is useful when its assumptions correspond to the transformation's actual context.

## Direction matters

Consider replacing an unflagged i8 addition with an addition marked nsw. At input 127 plus 1, the unflagged operation returns the wrapped bit pattern 80 hexadecimal. The flagged operation produces poison. The replacement can introduce invalidity where the original provided a concrete result.

The reverse change removes a constraint and can be a valid refinement in the relevant context. Validation must consider the direction of the transformation and the surrounding uses. Comparing only ordinary mathematical values misses the distinction.

## What a validator establishes

Translation validators model supported LLVM instructions and seek a counterexample to refinement. A counterexample is useful when its assumptions and modeled semantics match the actual transformation. A timeout or unsupported instruction leaves the result inconclusive. Bounded reasoning about loops can also limit the executions covered.

Combine validation with structural verification and regression tests. Each answers a different question. A verifier can reject malformed IR, a test can preserve a known example, and a semantic argument addresses the transformation's allowed behaviors.


## A directional counterexample

Consider two functions that differ only in an overflow promise.

```llvm
define i8 @src(i8 %x) {
entry:
  %r = add i8 %x, 1
  ret i8 %r
}

define i8 @tgt(i8 %x) {
entry:
  %r = add nsw i8 %x, 1
  ret i8 %r
}
```

For x equal to 126, both return the bit pattern 127. For x equal to 127, the source wraps to hexadecimal 80. The target produces poison because signed overflow violates nsw. The target has introduced invalidity for an input where the source returned a concrete value. The rewrite is therefore not a valid general refinement.

If the transformation runs in the opposite direction, removing nsw makes the overflowing case more defined. The direction of comparison is essential. Testing only nonoverflowing inputs would miss the distinction.

## A guarded operation

Suppose a source function branches around division when the divisor is zero. Moving the division before the branch can introduce immediate undefined behavior on the zero-divisor path. A later select cannot undo that execution. For signed division, the minimum signed value divided by minus one is another invalid case.

Contrast this with an unselected poison-producing addition. A select with a concrete condition does not propagate poison from its unselected value operand. A transformation still needs to account for the condition and the other uses of the value.

## Translation validation

A translation validator compares a particular source and target representation under a model of their semantics. Alive2 is one research tool for LLVM IR refinement checks. Its supported operations, bounds and LLVM compatibility matter to the result.

For an installation with a compatible alive-tv, save the preceding source and target functions in a file and run

```sh
alive-tv example.ll
```

The names src and tgt identify the pair in this form of the tool's input. The example is intentionally invalid as a general transformation. A useful result identifies a counterexample or explains why the check could not be completed. The command has not been run as part of this course revision.

A counterexample must be interpreted under the tool's model and assumptions. A timeout is inconclusive. A bounded loop check can establish a result only within its modeled bounds. Unsupported instructions or mismatched tool versions can prevent a meaningful conclusion.

## Combining evidence

Run the LLVM verifier to check structure. Use focused regression tests to preserve the intended rewrite and its boundary cases. Use semantic reasoning or translation validation to investigate preservation of behavior. Each form of evidence addresses a different failure mode.

For a transformation that adds flags, identify the analysis establishing the required range. Then examine whether that fact holds on every path where the instruction executes. A fact known only after a branch cannot justify an instruction moved before that branch. This connection between control flow and semantic promises is central to validating real optimization passes.


## Enumerating a small semantic model

The following Python program models one specific rewrite over all 256 concrete i8 bit patterns. It compares wrapping addition with addition carrying a signed no-overflow promise.

```python
def signed8(bits):
    return bits if bits < 128 else bits - 256

def wrap_add_one(bits):
    return (bits + 1) & 255

def nsw_add_one(bits):
    value = signed8(bits) + 1
    if not -128 <= value <= 127:
        return None  # model poison for this example
    return value & 255

for bits in range(256):
    source = wrap_add_one(bits)
    target = nsw_add_one(bits)
    if target is None:
        print(f"x={signed8(bits)}: source=0x{source:02x}, target=poison")
```

The program reports

```text
x=127: source=0x80, target=poison
```

The input is a counterexample to adding nsw without a range proof. The source returns a concrete wrapped value, while the target produces poison. The program represents poison with None solely to distinguish it from an ordinary bit pattern.

This model does not implement LLVM's full semantics. It excludes undef, memory, control flow and the ways poison can be observed. Enumeration is exhaustive only over the stated concrete input domain. A general transformation needs reasoning about the additional cases and the context in which the result is used.

## Relating a counterexample to a pass

Suppose an analysis establishes x is between 0 and 100 on one branch. Adding one there cannot overflow signed i8. That fact may justify nsw at that location. Moving the operation to a block before the branch requires a new argument because x could then be 127.

A useful validation record includes the original IR, transformed IR, target assumptions, relevant attributes and the exact tool version. A counterexample should be traced to the first changed assumption. If a validator times out or cannot model an instruction, the result remains inconclusive.

---

**[← Previous](28-reduction-and-diagnosis.md) · [Index](README.md) · [Next →](30-performance-evaluation.md)**
