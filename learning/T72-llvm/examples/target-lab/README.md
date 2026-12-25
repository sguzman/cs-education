# LLVM target lab

This directory contains the inputs and recorded outputs used in chapters 15, 24, 25 and 32. The assembly and MIR snapshots were emitted using the LLVM 19.1 shared library on Linux. They describe the generic CPU for the specified target. They are examples of one pipeline and version.

## Emit assembly and MIR

The Python emitter calls LLVM's C API through ctypes. It needs Python 3 and a shared LLVM 19 library built with the X86 and AArch64 targets. The default library name is `libLLVM.so.19.1`. Set `LLVM_LIBRARY` to its full path if your system uses another location.

Run from this directory. Redirecting output preserves each snapshot.

```sh
python3 emit.py x86_64-linux-gnu indexed.ll -x86-asm-syntax=intel > x86.s
python3 emit.py aarch64-unknown-linux-gnu indexed.ll > arm.s
python3 emit.py x86_64-linux-gnu indexed.ll -stop-after=finalize-isel -x86-asm-syntax=intel > indexed.mir
python3 emit.py x86_64-linux-gnu across_call.ll -stop-after=finalize-isel -x86-asm-syntax=intel > call-selected.mir
python3 emit.py x86_64-linux-gnu across_call.ll -stop-after=virtregrewriter -x86-asm-syntax=intel > call-allocated.mir
python3 emit.py x86_64-linux-gnu across_call.ll -x86-asm-syntax=intel > call.s
```

The stop-after options are LLVM command-line options processed by the library. They terminate code generation at the named pass boundary and emit MIR. These names and the output format can change across releases. The emitter sets the target triple and data layout from the target machine.

The indexed example uses a pointer to an array of i32 values. Its caller must supply a valid index into accessible storage. The call example declares an external function and preserves the original argument across the call. The emitted assembly is not a complete executable.

## Measure pass execution

```sh
python3 pass_bench.py > local-bench.json
```

The script compares a verifier-only pipeline with InstCombine followed by verification. It parses a fresh module before each timed call, warms up both configurations, and records seven shuffled pairs. The stored `bench.json` is one local observation. Its timings are environment dependent and do not measure executable performance. Record the library version, CPU, operating system and system load when comparing runs.

## Boundaries

The emitter uses the LLVM C API and does not require the `llc` executable. It is a small demonstration driver for the two targets above. A standard LLVM installation can also inspect these inputs with `llc`, using matching target and pass options. Exact output can differ with version, build configuration and target features.
