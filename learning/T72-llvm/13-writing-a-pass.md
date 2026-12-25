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

## Following a replacement

Suppose an addition produces a value used by two later instructions. Replacing it with its left operand requires updating both uses. Erasing the instruction before updating those uses leaves dangling references in the IR implementation.

LLVM provides operations for replacing uses and erasing instructions. A pass must also avoid invalidating its own iteration state. One common approach advances the iterator before erasing the current instruction.

After transformation, verify the function and inspect the output. A successful verifier check establishes structural validity. The algebraic argument and instruction semantics establish whether the replacement is legal.

## Implementing a small pass

A new-pass-manager plugin can visit instructions in a function and replace an unflagged integer addition by zero with its nonconstant operand. The example below illustrates the transformation body. Plugin registration and build settings must match the installed LLVM version.

```cpp
#include "llvm/IR/Constants.h"
#include "llvm/IR/Instructions.h"
#include "llvm/IR/PassManager.h"

struct RemoveAddZero : llvm::PassInfoMixin<RemoveAddZero> {
  llvm::PreservedAnalyses run(llvm::Function &F,
                             llvm::FunctionAnalysisManager &) {
    bool changed = false;
    for (auto &block : F) {
      for (auto it = block.begin(); it != block.end();) {
        llvm::Instruction &inst = *it++;
        auto *add = llvm::dyn_cast<llvm::BinaryOperator>(&inst);
        if (!add || add->getOpcode() != llvm::Instruction::Add)
          continue;
        auto *zero = llvm::dyn_cast<llvm::ConstantInt>(add->getOperand(1));
        if (!zero || !zero->isZero())
          continue;
        add->replaceAllUsesWith(add->getOperand(0));
        add->eraseFromParent();
        changed = true;
      }
    }
    return changed ? llvm::PreservedAnalyses::none()
                   : llvm::PreservedAnalyses::all();
  }
};
```

The iterator advances before the instruction is erased. Replacing uses first ensures that users refer to an existing value. The pass conservatively invalidates analyses after a change. This small example handles scalar integer constants on the right side and leaves other cases untouched.

The transformation's scope matters. A production pass should consider vector constants, existing flags, interactions with debug information and the cost of traversing large functions. LLVM already performs this simplification in standard passes. The example isolates the mechanics of implementing a transformation.

[Course index](README.md)
