# 24 · Machine-level representation

**Stage** — A · Advanced study

After instruction selection, LLVM works with machine-oriented representations. These describe target instructions, registers and machine basic blocks. Some registers are virtual before allocation.

A machine instruction may have constraints absent from a high-level IR operation. An instruction can require an operand in a particular register or overwrite one of its inputs. The backend must account for these constraints while preserving the computation.

Machine IR is useful for studying backend behavior. It exposes details after lowering that are difficult to see in ordinary LLVM IR. Its syntax and contents depend on the target and compilation stage.

When comparing machine representations, identify the pass boundary first. A representation before register allocation contains different information from one after allocation.

[Course index](README.md)
