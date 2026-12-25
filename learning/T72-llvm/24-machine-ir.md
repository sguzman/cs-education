**[LLVM textbook](README.md) / 24 · Machine-level representation / Entry 25 of 35**

**[← Previous](23-jit-and-linking.md) · [Index](README.md) · [Next →](25-register-allocation.md)**

---

# 24 · Machine-level representation

**Stage** — A · Advanced study

LLVM IR describes typed values and control flow. Machine IR, commonly called MIR in its serialized form, describes a function after or during target-specific code generation. It makes register classes, machine instructions and target constraints available to backend passes.

## What changes at the boundary

An LLVM IR value such as an i32 addition has an abstract type. A selected machine instruction has a target opcode and operands constrained by that opcode. A virtual register represents a compiler-managed value that still needs an allocation. A physical register names an actual hardware register.

A machine instruction may have explicit definitions and uses, implicit flag operands, immediate operands and references to stack objects. Some target instructions require a destination to overlap an input. These requirements can introduce copies even when the original IR has no corresponding copy.

## Following a simple function

Consider the IR below.

```llvm
define i32 @sum(i32 %a, i32 %b) {
entry:
  %r = add i32 %a, %b
  ret i32 %r
}
```

The backend must obtain the arguments from their ABI locations, compute the sum and place the result where the caller expects it. Before register allocation, a machine representation can use virtual registers for intermediate values. The selected opcode may impose a two-address constraint, requiring one input and the result to share a register.

An illustrative machine-level sequence is shown schematically below. It is not a literal MIR file.

| Operation | Meaning |
| --- | --- |
| Copy argument register to v0 | Introduce a virtual value |
| Copy second argument to v1 | Introduce another virtual value |
| Add v1 to v0 | Define the result in the tied destination |
| Copy result to return register | Satisfy the ABI |
| Return | Transfer control to the caller |

A later pass may eliminate copies by assigning virtual values to the physical registers already holding the arguments. The final assembly can therefore be shorter than the selected sequence.

## Inspecting MIR

Save the function in sum.ll. On a compatible x86 LLVM build, the following command requests a snapshot after instruction selection.

```sh
llc -mtriple=x86_64-linux-gnu -stop-after=finalize-isel sum.ll -o sum.mir
```

Pass names and availability depend on the version and target. MIR files use a YAML-based serialization that can contain both the original IR and machine function information. Look for the machine function name, register declarations, basic blocks and target opcodes.

A virtual register identifier is local to the machine function. Its class constrains the set of physical registers available for allocation. A copy from a physical register may reflect an incoming ABI argument. Implicit operands can describe effects such as condition-code definitions that are not visible as ordinary arithmetic results.

## Reading changes across passes

A later snapshot may show different register assignments, inserted copies or stack references. Compare the same function at two pass boundaries and follow definitions and uses. A stack reference can represent a spill, a local object or saved machine state. Its presence alone does not establish why it was introduced.

MIR can also be used to isolate machine passes in regression tests. A test must retain enough target and function information for the pass's assumptions. The [MIR language reference](https://llvm.org/docs/MIRLangRef.html) describes the serialization and version-specific options.

## Relationship to LLVM IR

LLVM IR verification establishes properties of the earlier representation. Machine-level passes operate under additional invariants, including register classes and instruction operand constraints. The machine verifier can check relevant structural properties of a machine function. Neither verifier alone establishes that the whole lowering correctly implements the source program.
---

**[← Previous](23-jit-and-linking.md) · [Index](README.md) · [Next →](25-register-allocation.md)**
