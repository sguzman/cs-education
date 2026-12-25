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

## Following a value through the backend

Consider an IR function that adds two integer arguments and returns the result. On a target where arguments arrive in registers, instruction selection can map the addition to a target instruction. Initially the backend may represent the result with a virtual register. The return sequence then requires the result in the ABI's designated return register.

A virtual register is a compiler bookkeeping name, not a promise of an available hardware register. A target may impose additional restrictions. Some instructions require a particular register class. Others require the destination to share a register with an input. A copy can satisfy that constraint, and a later allocation pass may remove the copy if the original value is no longer needed.

Machine basic blocks carry control-flow information as well. The backend must update their successors and predecessors when it changes branches. At this stage, the representation can also include implicit register uses and definitions, such as condition flags. These dependencies matter even when they are absent from the source expression.

The practical reading order is to identify the target instruction, inspect its explicit and implicit operands, and then follow the virtual register definitions. Compare output at the same backend pass boundary before attributing a difference to instruction selection.

[Course index](README.md)
