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

---

**[← Previous](28-reduction-and-diagnosis.md) · [Index](README.md) · [Next →](30-performance-evaluation.md)**
