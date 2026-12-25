#include "llvm/Config/llvm-config.h"
#include "llvm/IR/Constants.h"
#include "llvm/IR/Function.h"
#include "llvm/IR/Instructions.h"
#include "llvm/IR/PassManager.h"
#include "llvm/Passes/PassBuilder.h"
#include "llvm/Passes/PassPlugin.h"

using namespace llvm;

struct RemoveAddZero : PassInfoMixin<RemoveAddZero> {
  PreservedAnalyses run(Function &F, FunctionAnalysisManager &) {
    bool changed = false;
    for (BasicBlock &block : F) {
      for (auto it = block.begin(); it != block.end();) {
        Instruction &inst = *it++;
        auto *add = dyn_cast<BinaryOperator>(&inst);
        if (!add || add->getOpcode() != Instruction::Add)
          continue;
        auto *zero = dyn_cast<ConstantInt>(add->getOperand(1));
        if (!zero || !zero->isZero())
          continue;
        add->replaceAllUsesWith(add->getOperand(0));
        add->eraseFromParent();
        changed = true;
      }
    }
    return changed ? PreservedAnalyses::none()
                   : PreservedAnalyses::all();
  }
};

extern "C" LLVM_ATTRIBUTE_WEAK PassPluginLibraryInfo
llvmGetPassPluginInfo() {
  return {LLVM_PLUGIN_API_VERSION, "RemoveAddZero", LLVM_VERSION_STRING,
    [](PassBuilder &PB) {
      PB.registerPipelineParsingCallback(
        [](StringRef name, FunctionPassManager &FPM,
           ArrayRef<PassBuilder::PipelineElement>) {
          if (name != "remove-add-zero")
            return false;
          FPM.addPass(RemoveAddZero());
          return true;
        });
    }};
}
