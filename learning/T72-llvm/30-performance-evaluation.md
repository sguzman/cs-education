# 30 · Evaluating optimization performance

**Stage** — A · Advanced study

A transformation that reduces IR instruction count may increase runtime. Machine code can differ in instruction latency, memory traffic, register pressure and code size.

Start with a representative workload and a baseline compiled under the same conditions. Record the target processor, compiler version and optimization flags. Run repeated measurements and examine their variation.

Inspect generated machine code to understand how the transformation affects the backend. A simpler IR expression may already have been optimized by instruction selection, leaving no measurable benefit from an earlier pass.

Separate compilation time from execution time. A pass that improves runtime slightly may impose a substantial compilation cost. The appropriate tradeoff depends on how often the code is compiled and executed.

## Interpreting measurements

Suppose a pass reduces a function from ten IR instructions to eight. This is a structural observation. The backend may have lowered both versions to identical machine code already.

To study runtime, compile both versions with the same target and settings. Run the same workload repeatedly and retain the individual measurements. Examine variability, warm-up effects and the distribution rather than relying on one timing.

If the result differs, inspect machine code and relevant counters where available. Report compilation cost and code size as separate outcomes. A useful conclusion states which workloads improved, which regressed and what evidence supports the explanation.

[Course index](README.md)
