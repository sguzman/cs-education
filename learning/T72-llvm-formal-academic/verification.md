**[LLVM textbook](README.md) / LLVM course verification / Entry 35 of 35**

**[← Previous](33-case-study.md) · [Index](README.md) · Next →**

---

# LLVM · Formal academic edition verification

The following record is reproduced from the [contemporary course verification](../T72-llvm/verification.md). Its recorded toolchain results and editorial review concern the original examples and course, which this edition references without changing. The formal academic edition preserves the source listings and tables. Repository link, volume and site checks are recorded separately by the publishing workflow. No new toolchain execution or learner assessment is implied by this editorial adaptation.


## Editorial depth review

The review used the five [T72 competency criteria](../../docs/proficiency/T66-T75.md#t72-llvm). The chapter references below identify where the relevant mechanisms are taught. The review does not assign a learner a grade.

| Competency | Foundation and guided reading | Independent and advanced treatment |
| --- | --- | --- |
| LLVM IR and SSA | Chapters 01–02 trace values, branches and phi inputs | Chapters 04–05, 17–19 explain layout, dominance, poison and memory constraints. Chapter 29 models a directional counterexample. |
| Frontend construction | Chapters 07–09 trace tokens, parsing, name resolution and emission | Chapter 22 explains nested control flow and short-circuit effects. The expression compiler is included in the examples directory and its implementation is explained in the text. |
| Optimization passes | Chapters 10–12 explain pipelines, propagation and legality | Chapter 13 develops a pass. Chapters 19–21 and 29 connect memory facts, analysis invalidation and refinement to transformation decisions. |
| Code generation and targets | Chapters 04 and 14–15 explain layout, ABI choices, selection and scheduling | Chapters 24–26 develop machine IR, liveness, allocation, object references and ABI boundaries. |
| Testing and debugging | Chapter 03 distinguishes malformed IR from wrong behavior | Chapters 16, 27–29 cover reduction, focused regression checks and semantic validation. Chapters 30–33 connect measurement, research evidence and an integrated trace. |

The worked examples provide a basis for guided study and independent implementation. A learner's ability to work independently on unfamiliar cases still requires separate evidence under the rubric. No assessment has been administered.

## IR verification

The complete LLVM IR function listings were parsed and verified using the LLVM 19.1 shared library. In the latest check, 56 complete function listings passed. The first listing in chapter 03 failed dominance verification as intended and is explicitly presented as invalid IR. The separate pass fixture also passed structural verification.

This check covers isolated IR structure. It does not establish semantic equivalence, validate illustrative assembly or exercise shell commands. Instruction-only fragments were excluded.

## Expression frontend

The Python expression compiler was previously run with `x + 3 * y`, `x + )` and `unknown * 2`. The first generated the expected two arithmetic instructions. The latter two reported a syntax error and an unknown-name error respectively. The chapter 29 enumeration of concrete i8 inputs was also run and identified the expected overflowing input.

## Repository checks

The repository's `python3 scripts/check.py` passed on a local snapshot of the Markdown files and file paths. It checked local Markdown links and 69 catalog IDs.

## Target lab and pass measurement

LLVM 19.1's shared library emitted the assembly and MIR snapshots in [the target lab](../T72-llvm/examples/target-lab/README.md). The indexed function was emitted for x86-64 and AArch64. The call example was captured after instruction selection and after virtual-register rewriting. These outputs were generated locally, then inspected against the chapter explanations.

The lab's pass benchmark ran on 500 generated functions. Seven paired observations followed warm-ups. The verifier-only pipeline retained 500 add-zero patterns and InstCombine followed by verification retained zero. The recorded median pass times were 0.357 ms and 4.913 ms respectively. The [raw observations](../T72-llvm/examples/target-lab/bench.json) preserve the individual times. This measures one process and does not establish runtime or whole-compilation performance.

## Independent LLVM 19.1 C API smoke checks

The [ORC smoke script](../T72-llvm/examples/target-lab/orc_smoke.py) compiled and executed the same twice function through LLVM's C API and returned 42 for 21. The [pass smoke script](../T72-llvm/examples/target-lab/pass_smoke.py) performed an equivalent add-zero rewrite through the C API on the plugin's fixture. It verified the module before and after, observed two rewrites and retained the addition by one.

Run the scripts with Python 3 and an LLVM 19.1 shared library. Set `LLVM_LIBRARY` to the library path when necessary.

```sh
python3 learning/T72-llvm/examples/target-lab/orc_smoke.py
python3 learning/T72-llvm/examples/target-lab/pass_smoke.py
```

These checks exercise LLVM's underlying functionality independently of the C++ examples verified below.

## GitHub Actions toolchain verification

The [successful CI run](https://github.com/sguzman/cs-education/actions/runs/51856405908) built and tested the examples at commit `92443ac66aca5bdfbfda4a5d11f6482b241dd251` on Ubuntu 24.04 with LLVM and Clang 18.1.3.

| Check | Result |
| --- | --- |
| C++ pass plugin | Built and linked successfully |
| `opt` and FileCheck | Regression fixture passed, including the two-use and add-one cases |
| C++ ORC JIT host | Built and linked, returned 42 |
| Repository checks | Local Markdown links and 69 catalog IDs passed |

The [workflow](../../.github/workflows/llvm-textbook.yml) runs on relevant pushes and can be dispatched manually. The successful run verifies the tested Linux configuration. Other LLVM releases and platforms may require adjustments. The subsequent smoke scripts and prose edits do not change the C++ sources tested in that run.

---

**[← Previous](33-case-study.md) · [Index](README.md) · Next →**
