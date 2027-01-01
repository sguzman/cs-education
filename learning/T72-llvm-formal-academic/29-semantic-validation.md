**[LLVM · Formal academic edition](README.md) / 29 · Semantic validation / Entry 30 of 35**

**[← Previous](28-reduction-and-diagnosis.md) · [Index](README.md) · [Next →](30-performance-evaluation.md)**

---

# 29 · Semantic validation

**Stage** — A · Advanced study

Translation validation compares a particular output with its input under a model of their permitted behaviours. It aims to establish that the output refines the behavior permitted by the input under the relevant semantics.

A direct argument may suffice for simple arithmetic. For more complex IR, a tool can encode a bounded problem for a solver, provided that the model includes the relevant features, among them finite-width integers, poison and memory.

A successful bounded check has a scope. It may cover only supported instructions or a limited number of loop iterations. Record those limits when interpreting the result.

Validation complements regression testing. Regression tests guard against the recurrence of known defects, whilst semantic analysis may disclose a family of counterexamples beyond the examples selected for testing.

## Refinement and bounded checks

A source IR function may permit several behaviours under the semantic model. A correct optimization must produce behaviour permitted by the source according to the relevant refinement relation. Agreement upon a few sampled outputs cannot establish this condition.

A solver-based validator can encode a pair of functions and search for a counterexample. If it finds one, inspect the input and the semantic assumptions. If it finds none within a bound, the result applies to the modeled domain and bound.

The scope of a check may be limited by loops, external calls and memory. Unsupported features and timeouts should be recorded explicitly, since an inconclusive result supplies no evidence of correctness.

## A bounded validation result

Consider a loop that repeatedly adds one to an 8-bit value. A proposed transformation replaces several iterations with a multiplication or addition by the iteration count. For ordinary wrapping arithmetic, a proof can use modular arithmetic. If the original operations carry overflow flags, the proof must also track when poison may arise.

A bounded validator may unroll a loop for a chosen number of iterations and encode the resulting paths as constraints. It then searches for an input upon which the transformed program violates the behaviour permitted by the source. A satisfying assignment supplies a candidate counterexample for examination.

An unsatisfiable result establishes the encoded property for the modeled domain. If the encoding covers only four iterations, it does not by itself establish correctness for a million iterations. An independent invariant or induction argument can extend the result.

## Interpreting tool outcomes

A timeout establishes only that the tool did not resolve the query within its allotted resources. Unsupported instructions can also prevent a conclusion. Keep these outcomes separate from a successful check.

Where a counterexample involves memory, the modeled allocation, alignment and aliasing assumptions require examination. Where it involves poison, the value must be followed to the use at which the difference becomes observable. The counterexample bears upon the transformation only insofar as its assumptions correspond to the actual context.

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

The LLVM verifier checks structure, whilst focused regression tests preserve the intended rewrite and its boundary cases. Semantic reasoning or translation validation investigates preservation of behaviour. Each form of evidence addresses a different mode of failure.

For a transformation which adds flags, the analysis establishing the required range must be identified and its validity examined on every path on which the instruction executes. A fact known only after a branch cannot justify moving the instruction ahead of that branch. The relation between control flow and semantic promises is therefore central to the validation of a pass.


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

The input supplies a counterexample to the addition of `nsw` without a range proof. The source returns a concrete wrapped value, whilst the target produces poison. The program represents poison by `None` solely to distinguish it from an ordinary bit pattern.

The model excludes undef, memory, control flow and the several ways in which poison may be observed. Its enumeration is exhaustive only over the stated domain of concrete inputs. A general transformation requires an argument concerning the additional cases and the context in which the result is used.

## Relating a counterexample to a pass

Suppose that an analysis establishes that x lies between 0 and 100 on one branch. The addition of one there cannot overflow signed i8, and the fact may justify `nsw` at that location. Movement ahead of the branch requires a new argument, since x could then be 127.

A validation record should include the original and transformed IR, target assumptions, relevant attributes and the exact tool version. A counterexample may then be traced to the first changed assumption. Where the validator times out or cannot model an instruction, the result remains inconclusive.

## Analytical synthesis

Refinement is directional, since the target may resolve choices left open by the source whilst remaining within its permitted behaviours. A bounded check supplies evidence only within the model and resources employed, so that an inconclusive result cannot establish correctness.

---

**[← Previous](28-reduction-and-diagnosis.md) · [Index](README.md) · [Next →](30-performance-evaluation.md)**
