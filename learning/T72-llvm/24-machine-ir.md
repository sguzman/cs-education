**[LLVM textbook](README.md) / 24 · Machine-level representation / Entry 25 of 35**

**[← Previous](23-jit-and-linking.md) · [Index](README.md) · [Next →](25-register-allocation.md)**

---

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

## Reading a machine-level function

Machine IR sits between LLVM IR and final assembly. It represents target instructions, machine blocks, register operands and additional backend information. Its exact form depends on the target and the pass boundary.

A virtual register can stand for a value that has not yet been assigned a physical register. A register class constrains which physical registers can hold it. A target instruction may also have implicit operands, such as a condition-code register. These operands participate in dependencies even when they do not appear in source code.

Suppose the backend selects a two-address instruction whose destination must also hold the first input. If that input remains live after the operation, the backend may need a copy before the instruction. If the input dies at the operation, allocation can often reuse its register.

## Comparing representations

Start with the same source function at three boundaries. In LLVM IR, identify the arithmetic and control flow. In machine IR before allocation, identify virtual registers and target opcodes. In final assembly, identify physical registers and stack accesses.

A copy present before allocation may disappear afterward. A stack load absent from the earlier representation may appear because of a spill. These changes are consequences of target constraints and register pressure, not necessarily new source-level computations.

LLVM can emit machine representations at selected pass boundaries using backend options. The available pass names depend on the target and LLVM release. Record the exact pass boundary with the output so that comparisons remain meaningful.

A machine verifier can detect certain structural violations, such as inconsistent register constraints. It cannot establish that every selected instruction implements the intended source operation. That requires examining the lowering rules and the target instruction semantics.

## Reading a machine instruction

Machine IR records target opcodes and operands. A virtual register such as `%0` represents a compiler-created register value. A physical register such as `$rax` names a hardware register. Machine operands can also represent immediates, block references and memory-related information.

A target instruction may define a register and use others. Some instructions require a destination to share a register with an input. Others implicitly read or write flags. Those constraints matter even when they are absent from the original IR expression.

## Inspecting MIR

LLVM's llc can stop at selected code-generation passes and serialize machine IR. The pass names and supported options vary with the release and target. For a compatible x86 installation, a common starting point is

```sh
llc -mtriple=x86_64-linux-gnu -stop-after=finalize-isel input.ll -o selected.mir
```

The result includes a machine function and may include the original LLVM IR. Inspect the machine basic blocks, virtual register classes and target opcodes. A later stage can contain physical registers and stack slots instead. Comparing the two stages shows where allocation introduced moves or spills.

MIR is closely tied to a target and LLVM version. Keep the version and target settings with a reproducer.

---

**[← Previous](23-jit-and-linking.md) · [Index](README.md) · [Next →](25-register-allocation.md)**
