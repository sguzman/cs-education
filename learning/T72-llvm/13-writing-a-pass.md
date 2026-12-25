# 13 · Writing an LLVM pass

**Stage** — B · Independent application

A pass can be implemented as a component that visits functions or other IR units. LLVM's new pass manager uses pass objects whose run methods receive the relevant IR and an analysis manager.

## A focused transformation

A small pass might recognize an integer addition with a zero operand and replace its uses with the other operand. The pass needs to identify the instruction, establish that the operation has the expected semantics, replace uses and erase the unused instruction.

```llvm
%sum = add i32 %x, 0
%next = mul i32 %sum, 4
```

After replacement, the multiplication can use `%x` directly. The transformation must avoid invalidating an iterator while removing instructions. LLVM utilities and established iteration patterns help manage that detail.

## Reporting changes

A pass reports which analyses it preserves. Returning a claim that all analyses remain valid after arbitrary changes can cause later passes to use stale information. A conservative implementation invalidates analyses it cannot establish as preserved.

## Integration

A pass plugin can register a pipeline name with LLVM. The exact build and registration interfaces depend on the LLVM version. Keeping the LLVM version and build configuration explicit makes the plugin easier to reproduce.

[Course index](README.md)
