# 24 · Machine-level representation

**Stage** — A · Advanced study

After instruction selection, LLVM works with machine-oriented representations. These describe target instructions, registers and machine basic blocks. Some registers are virtual before allocation.

A machine instruction may have constraints absent from a high-level IR operation. An instruction can require an operand in a particular register or overwrite one of its inputs. The backend must account for these constraints while preserving the computation.

Machine IR is useful for studying backend behavior. It exposes details after lowering that are difficult to see in ordinary LLVM IR. Its syntax and contents depend on the target and compilation stage.

When comparing machine representations, identify the pass boundary first. A representation before register allocation contains different information from one after allocation.

## Virtual registers and constraints

A machine-level instruction may define a virtual register and use other virtual registers. These names resemble SSA values, but machine representations evolve through backend passes and can contain target-specific constraints.

Consider an instruction whose destination must share a physical register with one input. Instruction selection or a later pass must arrange a copy when the values cannot already share a register. This copy can disappear if allocation determines that the original input is dead afterward.

Machine IR inspection helps distinguish an extra operation introduced during lowering from one introduced during allocation. Compare representations at named pass boundaries and keep the target triple fixed.

[Course index](README.md)
