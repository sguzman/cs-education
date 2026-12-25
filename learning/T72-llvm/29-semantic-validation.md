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

[Course index](README.md)
