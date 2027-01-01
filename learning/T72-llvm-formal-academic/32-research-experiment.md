**[LLVM · Formal academic edition](README.md) / 32 · Designing a compiler experiment / Entry 33 of 35**

**[← Previous](31-research-reading.md) · [Index](README.md) · [Next →](33-case-study.md)**

---

# 32 · Designing a compiler experiment

**Stage** — R · Research literacy

An experiment is most readily interpreted when its intervention and the limits of its measurement have been stated in advance. Does an additional optimization pass remove a particular IR pattern, and what does it cost to run? This question concerns compiler work. It does not establish whether the resulting program runs faster.

## The intervention

The [target lab](../T72-llvm/examples/target-lab/README.md) contains a Python script that calls LLVM's C API. It constructs 500 functions with the following shape, changing the multiplication constant across functions.

```llvm
define i32 @f0(i32 %x) {
entry:
  %a = add i32 %x, 0
  %r = mul i32 %a, 3
  ret i32 %r
}
```

The baseline runs `verify`. The candidate runs `function(instcombine),verify`. InstCombine can replace the addition by zero with its operand. The verifier checks structural IR invariants. It does not prove semantic equivalence between the input and output.

After the transformation, the example can have this form.

```llvm
define i32 @f0(i32 %x) {
entry:
  %r = mul i32 %x, 3
  ret i32 %r
}
```

The multiplication remains useful for distinguishing functions from a trivial return. The experiment counts occurrences of the original addition pattern in printed IR. That count is a narrow mechanism check and cannot detect every possible transformation.

## Measurement boundary

For each run, the script creates a fresh LLVM context and parses the same source. It starts a monotonic timer immediately before `LLVMRunPasses` and stops immediately after the call. Parsing, module printing and disposal fall outside the timed interval. Pipeline parsing and pass-manager setup inside the call are included. No machine target is supplied, and no executable is generated.

The essential timing boundary is shown here.

```python
start = time.perf_counter_ns()
failure = run_passes(mod, pipeline.encode(), None, opts)
elapsed = time.perf_counter_ns() - start
```

The full [script](../T72-llvm/examples/target-lab/pass_bench.py) handles LLVM errors and releases the context, module and options. Each configuration receives a warm-up outside the recorded runs. Seven pairs follow, with a seeded shuffle determining order within each pair. This reduces a fixed ordering bias while leaving the experiment susceptible to other system activity.

## Read the recorded result

The [recorded JSON](../T72-llvm/examples/target-lab/bench.json) contains every observation from one local run with LLVM 19.1. Median baseline time was 0.357 ms and median candidate time was 4.913 ms. The pattern count was 500 after the baseline and zero after the candidate in every pair. The candidate therefore did more work at this boundary and removed the target pattern.

These times depend on the machine and process state. The run used one process, and its first candidate observation was noticeably slower than later observations. Seven pairs within that process provide limited evidence about independent launches. The ratio of medians is not a measure of application speedup.

To reproduce the experiment on a compatible system, run `python3 pass_bench.py` from the lab directory. Record the LLVM library version, operating system, CPU and relevant load conditions alongside the output. The script's library selection and platform assumptions are documented in the lab README.

## Extend the claim carefully

A full compilation experiment would include parsing, optimization, code generation and perhaps linking. Compare identical inputs with the pass inserted at a specified pipeline position. Check output correctness and measure elapsed time and memory across representative programs. The new pass may remove work downstream, or the downstream pipeline may already perform the same simplification.

A runtime experiment additionally requires comparable executables and representative inputs. Inspect generated code to see whether the difference survives instruction selection. If both configurations produce identical machine code, a runtime difference needs another explanation. Preserve raw data and report cases where the proposed change has no benefit.

## Analytical synthesis

The recorded experiment measures work in a particular LLVM context and configuration. A change in IR or in pass duration alone does not establish the performance of a complete compilation or of the resulting program.

---

**[← Previous](31-research-reading.md) · [Index](README.md) · [Next →](33-case-study.md)**
