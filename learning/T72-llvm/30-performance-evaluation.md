# 30 · Evaluating optimization performance

**Stage** — A · Advanced study

A transformation that reduces IR instruction count may increase runtime. Machine code can differ in instruction latency, memory traffic, register pressure and code size.

Start with a representative workload and a baseline compiled under the same conditions. Record the target processor, compiler version and optimization flags. Run repeated measurements and examine their variation.

Inspect generated machine code to understand how the transformation affects the backend. A simpler IR expression may already have been optimized by instruction selection, leaving no measurable benefit from an earlier pass.

Separate compilation time from execution time. A pass that improves runtime slightly may impose a substantial compilation cost. The appropriate tradeoff depends on how often the code is compiled and executed.

[Course index](README.md)
