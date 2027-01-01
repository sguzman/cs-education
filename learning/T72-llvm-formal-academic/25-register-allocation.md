**[LLVM · Formal academic edition](README.md) / 25 · Register allocation / Entry 26 of 35**

**[← Previous](24-machine-ir.md) · [Index](README.md) · [Next →](26-abi-and-objects.md)**

---

# 25 · Register allocation

**Stage** — A · Advanced study

Register allocation assigns the values required by a computation to a finite supply of physical registers. A value is live where some future path may use its current contents. Two values whose live ranges interfere cannot occupy the same overlapping physical register at that point. The allocator must also satisfy register classes, tied operands and calling-convention constraints.

## Trace a value through a call

The [combine example](../T72-llvm/examples/target-lab/across_call.ll) computes transform(x) + x. The call can overwrite caller-saved registers. Since x is needed afterward, its value must survive.

| Point | Values needed afterward | Constraint |
| --- | --- | --- |
| Entry | x | Incoming argument in EDI |
| Before call | x and the call argument | Argument must be in EDI |
| After call | x and returned y | y arrives in EAX; x must have survived |
| After addition | sum | Result must reach EAX |

The LLVM 19.1 snapshot after virtual-register rewriting places x in EBX and uses EAX for the returned value. The final assembly generated for the same input is

```asm
combine:
	push	rbx
	mov	ebx, edi
	call	transform@PLT
	add	eax, ebx
	pop	rbx
	ret
```

The push preserves the caller's RBX. The move saves x in EBX before the call. Transform returns y in EAX, and the add combines y with x. The pop restores the original RBX before returning. The frame and unwind directives omitted from the listing describe additional aspects of the call frame.

## Derive liveness

For a block B, Use(B) contains values read before a definition in B, whilst Def(B) contains values defined in B. A simplified backward analysis uses

```text
LiveOut(B) = union of LiveIn(S) for successors S
LiveIn(B)  = Use(B) union (LiveOut(B) minus Def(B))
```

Consider E → H, H → B or X, and B → H. E defines a, H tests a, B reads and redefines a, and X returns a. Initially all sets are empty. X's use makes a live at its entry. This propagates to H's exit and then entry. B's use makes a live at entry, while H's entry makes it live at B's exit. E defines a before it is needed.

| Block | Live in at fixed point | Live out at fixed point |
| --- | --- | --- |
| E | empty | a |
| H | a | a |
| B | a | a |
| X | a | empty |

This simplified example treats a as a mutable variable. Machine SSA and LLVM's live-interval representation distinguish definitions more precisely. The fixed-point calculation explains why a back edge matters even when a block has already been visited.

## Interference and tied operands

Suppose a and b feed c = a + b, and a is needed again afterward. Immediately before the addition, a and b are live. Immediately afterward, a and c are live. If the instruction can overwrite b, its register can hold c. Overwriting a would destroy a value needed later.

An instruction that ties its destination to its first input may require a copy if that input remains live. Coalescing can eliminate copies when the source and destination can share a register. Merging their live ranges can create new interference, so the decision requires more than observing a copy instruction.

## Spills and splitting

When no suitable register is available, the allocator may store a value in a spill slot and reload it near a later use. Splitting can keep a frequently used segment in a register while placing another segment in memory. The reload itself needs a register and can create new pressure.

A callee-saved register has a cost too. Saving it once around a function can be cheaper than repeated spills in a hot loop, but that depends on execution frequency and the surrounding allocation. A stack access in final assembly may also be a local object or a register save. Inspect the machine frame information before classifying it as a spill.

## Compare the two snapshots

Chapter 24 shows the selected and allocated forms of combine. The [selected snapshot](../T72-llvm/examples/target-lab/call-selected.mir) exposes virtual registers and the call mask. The [allocated snapshot](../T72-llvm/examples/target-lab/call-allocated.mir) shows physical assignments. The later assembly adds frame handling. These boundaries explain why allocation output and final assembly need not be identical.

## Analytical synthesis

Liveness describes the paths along which a value may still be required, and interference constrains which values may share a register. Calls and operand constraints may require copies or spills even where the number of simultaneously live values appears modest.

---

**[← Previous](24-machine-ir.md) · [Index](README.md) · [Next →](26-abi-and-objects.md)**
