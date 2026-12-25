**[LLVM textbook](README.md) / LLVM course verification / Entry 35 of 35**

**[← Previous](33-case-study.md) · [Index](README.md) · Next →**

---

# LLVM course verification

## IR examples

The complete LLVM IR function listings in chapters 01–33 were parsed and verified using the LLVM 19.1 shared library's IR parser and module verifier. Fifty listings were checked. Forty-nine passed. The first listing in chapter 03 failed dominance verification as intended and is explicitly presented as invalid IR.

This check covers structural validity of the isolated listings. It does not establish semantic equivalence, validate illustrative assembly, or exercise shell commands. Instruction-only fragments were excluded.

## Expression frontend

The Python expression compiler was run with `x + 3 * y`, `x + )` and `unknown * 2`. The first generated the expected two arithmetic instructions. The latter two reported a syntax error and an unknown-name error respectively.

## Remaining verification

The environment used for this pass did not provide clang, opt, llvm-as, llc, CMake or LLVM development headers. The C++ pass plugin and the toolchain command sequences have therefore not been built or run end to end. Their results remain unverified.

The course still needs a full editorial depth review against its proficiency criteria, particularly for backend internals, JIT integration and research-level material. Structural validation of examples does not establish textbook completeness.

---

**[← Previous](33-case-study.md) · [Index](README.md) · Next →**
