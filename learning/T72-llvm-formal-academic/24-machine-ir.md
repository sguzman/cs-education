**[LLVM · Formal academic edition](README.md) / 24 · Machine-level representation / Entry 25 of 35**

**[← Previous](23-jit-and-linking.md) · [Index](README.md) · [Next →](25-register-allocation.md)**

---

# 24 · Machine-level representation

**Stage** — A · Advanced study

LLVM IR represents values and control flow, whilst machine IR makes the constraints of the target instruction set explicit. Machine IR describes target instructions, virtual and physical registers, operand constraints, memory references and machine blocks. Its serialized form is called MIR. A function can remain in machine representation through several passes while its register and instruction properties change.

## Read a real selected function

The following is the body of the LLVM 19.1 x86-64 snapshot of [indexed.ll](../T72-llvm/examples/target-lab/indexed.ll), captured after finalize-isel. The full [snapshot](../T72-llvm/examples/target-lab/indexed.mir) includes the module, target layout and machine-function metadata.

```yaml
bb.0.entry:
    liveins: $rdi, $rsi, $edx
  
    %2:gr32 = COPY $edx
    %1:gr64_nosp = COPY $rsi
    %0:gr64 = COPY $rdi
    %3:gr32 = ADD32rm %2, %0, 4, %1, 0, $noreg, implicit-def dead $eflags :: (load (s32) from %ir.addr)
    $eax = COPY %3
    RET 0, $eax
```

The live-ins are physical registers carrying arguments into the block. The COPY instructions introduce virtual registers with register classes. A gr32 value needs a suitable 32-bit general-purpose register. The gr64_nosp class excludes registers unsuitable for the index position of the x86 addressing form.

The ADD32rm instruction combines a 32-bit addition with a memory operand. Its operands include the register input, base, scale 4, index, displacement 0 and the absence of a segment register. The implicit definition of eflags records a hardware effect. The dead marker says the flags result is not used here. The memory annotation connects the load to the IR address and access size.

The result is copied to EAX, the ABI return register. A later allocation can remove copies when register assignments already satisfy the interface. This snapshot is a machine representation, not final assembly.

## Read the same value across a call

The [second input](../T72-llvm/examples/target-lab/across_call.ll) calls transform and adds the original argument to its result. The value of x must survive the call. The [selected snapshot](../T72-llvm/examples/target-lab/call-selected.mir) contains the following excerpt.

```yaml
bb.0.entry:
    liveins: $edi
  
    %0:gr32 = COPY $edi
    ADJCALLSTACKDOWN64 0, 0, 0, implicit-def dead $rsp, implicit-def dead $eflags, implicit-def dead $ssp, implicit $rsp, implicit $ssp
    $edi = COPY %0
    CALL64pcrel32 target-flags(x86-plt) @transform, csr_64, implicit $rsp, implicit $ssp, implicit $edi, implicit-def $rsp, implicit-def $ssp, implicit-def $eax
    ADJCALLSTACKUP64 0, 0, implicit-def dead $rsp, implicit-def dead $eflags, implicit-def dead $ssp, implicit $rsp, implicit $ssp
    %1:gr32 = COPY $eax
    %2:gr32 = ADD32rr %1, %0, implicit-def dead $eflags
    $eax = COPY %2
    RET 0, $eax
```

The call carries a register mask, printed as csr_64, describing registers preserved by the calling convention. The argument is copied into EDI. The call defines EAX as its return value. The original x remains live across the call because ADD32rr still needs it.

After virtual-register rewriting, the [second snapshot](../T72-llvm/examples/target-lab/call-allocated.mir) contains physical registers.

```yaml
bb.0.entry:
    liveins: $edi
  
    renamable $ebx = COPY $edi
    ADJCALLSTACKDOWN64 0, 0, 0, implicit-def dead $rsp, implicit-def dead $eflags, implicit-def dead $ssp, implicit $rsp, implicit $ssp
    $edi = COPY renamable $ebx
    CALL64pcrel32 target-flags(x86-plt) @transform, csr_64, implicit $rsp, implicit $ssp, implicit $edi, implicit-def $rsp, implicit-def $ssp, implicit-def $eax
    ADJCALLSTACKUP64 0, 0, implicit-def dead $rsp, implicit-def dead $eflags, implicit-def dead $ssp, implicit $rsp, implicit $ssp
    renamable $eax = ADD32rr killed renamable $eax, killed renamable $ebx, implicit-def dead $eflags
    RET 0, $eax
```

The original argument is held in EBX across the call. The allocator can rely on the callee-saved convention for that register. Later frame construction must preserve the incoming RBX value for the caller of combine. The emitted assembly includes the corresponding save and restore.

## Reading the surrounding metadata

A MIR file may contain several YAML documents, including embedded IR which supplies names for source values and memory references. The machine-function document records properties such as register classes, frame objects and live-ins. A frame object can represent a local allocation or spill slot. Its purpose follows from the instructions that access it.

Machine instructions can carry implicit uses, definitions, register masks and memory operands. These are part of the machine-level contract. A transformation that edits only explicit operands can accidentally discard a flag dependency or a call clobber.

## Reproducing and comparing snapshots

The [target lab](../T72-llvm/examples/target-lab/README.md) records how the snapshots were generated. With llc, use the same triple and CPU when comparing pass boundaries. Pass names and MIR syntax can change across LLVM releases. Chapter 25 explains how allocation changes the call example.

## Analytical synthesis

A machine representation records such matters as virtual registers, operand constraints and memory references. Comparison of snapshots is most informative when the compilation stage and target are fixed, since each stage may alter the representation.

---

**[← Previous](23-jit-and-linking.md) · [Index](README.md) · [Next →](25-register-allocation.md)**
