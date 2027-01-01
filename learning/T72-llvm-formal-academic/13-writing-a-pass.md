**[LLVM · Formal academic edition](README.md) / 13 · Writing an LLVM pass / Entry 14 of 35**

**[← Previous](12-optimization-legality.md) · [Index](README.md) · [Next →](14-targets-and-assembly.md)**

---

# 13 · Writing an LLVM pass

**Stage** — B · Independent application  
**Prerequisites** — [Pass pipelines](10-pass-pipelines.md), [Optimization legality](12-optimization-legality.md)

A transformation pass operates upon an LLVM representation and may make use of facts supplied by analysis passes. An analysis pass computes information, while a transformation pass changes IR. A transformation can use analysis results to decide which changes are legal. The smallest useful example replaces integer addition by zero with the original operand.

LLVM already performs this simplification. Implementing it ourselves makes the mechanics visible without introducing a difficult legality argument.

## The transformation

Consider the following function.

```llvm
define i32 @example(i32 %x) {
entry:
  %sum = add i32 %x, 0
  %result = mul i32 %sum, 4
  ret i32 %result
}
```

The result of the addition is used by the multiplication. Replacing that use with the original parameter preserves the ordinary integer result. The addition then has no users and can be erased.

```llvm
define i32 @example(i32 %x) {
entry:
  %result = mul i32 %x, 4
  ret i32 %result
}
```

The transformation changes the dependency graph. It does not change the multiplication or the function's control flow. Replacing all uses is important because a value can have several consumers.

## Implementing the function pass

The [example project](../T72-llvm/examples/remove-add-zero/RemoveAddZero.cpp) contains the following C++ source, which defines a pass and registers it as a plugin for LLVM's new pass manager. LLVM's C++ interfaces can change between releases. Build the plugin against the same LLVM installation that supplies the `opt` executable.

```cpp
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
```

The pass walks each basic block. The iterator advances before the instruction is erased, leaving it positioned at the next instruction. The cast checks whether the instruction is a binary operator. The opcode check restricts the transformation to integer addition. The constant check restricts it further to a scalar integer zero on the right.

The replacement updates the instruction's users. Only after that update does the pass erase the instruction. The flag records whether any change occurred.

## Why preservation is reported

The pass manager may retain analysis results, whose validity must be considered after a transformation. A transformation returns a preservation claim describing which results remain valid. This example invalidates all analyses after a change. That choice can cause extra computation, but it avoids claiming that an analysis remains valid without examining its contract.

When no instruction changes, the pass returns all analyses preserved. A production implementation could preserve additional analyses after establishing that their required properties remain unchanged.

## Building and running

For an LLVM installation that provides its CMake package, a small project can use LLVM's CMake helpers. Save the source as `RemoveAddZero.cpp` and use a `CMakeLists.txt` such as

```cmake
cmake_minimum_required(VERSION 3.20)
project(RemoveAddZero LANGUAGES C CXX)
find_package(LLVM REQUIRED CONFIG)
list(APPEND CMAKE_MODULE_PATH "${LLVM_CMAKE_DIR}")
include(AddLLVM)
include_directories(SYSTEM ${LLVM_INCLUDE_DIRS})
add_definitions(${LLVM_DEFINITIONS})
add_llvm_pass_plugin(RemoveAddZero RemoveAddZero.cpp)
target_compile_features(RemoveAddZero PRIVATE cxx_std_17)
```

The project also contains [CMakeLists.txt](../T72-llvm/examples/remove-add-zero/CMakeLists.txt) and [example.ll](../T72-llvm/examples/remove-add-zero/example.ll). From that directory, configure against the intended LLVM installation, supplying `LLVM_DIR` if CMake cannot find its package configuration. Build the plugin with `cmake --build build`. The shared-library filename and location depend on the platform and generator.

On Linux, with the plugin path adjusted to the actual build output, invoke

```sh
opt -load-pass-plugin ./build/RemoveAddZero.so \
  -passes='function(remove-add-zero)' -S example.ll -o result.ll
```

The registration callback recognizes the name inside the function pipeline. The output should no longer contain the redundant addition. The exact textual names in the output may differ.

## Interpreting the result

The verifier checks the resulting IR's structure. Inspecting the output establishes that the intended rewrite occurred for this example. The semantic argument rests on the identity x + 0 = x under fixed-width integer arithmetic and the applicable LLVM value semantics.

A more ambitious pass needs a broader legality analysis. Replacing a load, for example, requires reasoning about intervening writes. Moving an instruction across a branch can introduce execution on a path where the original instruction never ran. These concerns motivate the memory and control-flow analyses developed later in the course.

## Extension boundaries

This example does not handle vector zero constants, left-hand zero operands or every form of integer simplification. It deliberately keeps the transformation narrow so the reader can inspect the matching and replacement logic. A production implementation also needs careful handling of debug information, pipeline integration and compile-time cost.

The [new pass manager documentation](https://llvm.org/docs/NewPassManager.html) provides optional reference detail. The implementation above should be read with the LLVM version used for the build.

## Reading the mutation loop

The pass visits the instructions of each block and advances the iterator before deleting an instruction. The iterator is advanced before deletion because erasing an instruction invalidates an iterator pointing to that instruction. The saved next position remains usable for this local deletion. The replacement operand has the same type as the addition result, as required by the binary instruction.

For a value used twice, replaceAllUsesWith updates both uses. Erasing first would leave dangling references. Conversely, replacing uses without erasing leaves a dead instruction behind. These are separate operations with separate purposes.

The matcher handles scalar integer constants on the right. It does not match a vector zero or an addition with zero on the left. The narrow matching rule affects coverage, while the identity establishes the rewrite for matching ordinary integer values. LLVM's poison and undef semantics also matter when extending the matcher to other instructions or flags.

## Build and verification sequence

From the example project directory, with LLVM's CMake package discoverable, run

```sh
cmake -S . -B build -DLLVM_DIR="$(llvm-config --cmakedir)"
cmake --build build
opt -load-pass-plugin ./build/RemoveAddZero.so \
  -passes='function(remove-add-zero),verify' -S example.ll -o result.ll
```

The last command assumes a Linux shared-library filename and a single-configuration build. Adjust the path for the actual platform. Use the same LLVM installation for llvm-config, the build and opt. A plugin compiled against an incompatible LLVM build may fail to load.

The verifier checks IR structure. Inspect result.ll for the multiplication using the original argument. The [CI run](https://github.com/sguzman/cs-education/actions/runs/51856405908) built the plugin and exercised the pipeline with LLVM 18.1.3 on Ubuntu 24.04. LLVM's C++ API and packaging can vary.

## Analysis invalidation

The example returns no preserved analyses after a change. The pass does not change control-flow edges, but this conservative answer avoids depending on the validity of cached results. A refined implementation could preserve specific control-flow analyses after establishing their contracts. Returning all preserved after arbitrary mutation would allow stale results to be reused.


## Keeping a regression fixture with the pass

The [example fixture](../T72-llvm/examples/remove-add-zero/test.ll) checks a matching addition, a result with two uses and an addition that must remain unchanged. Chapter 27 explains the FileCheck directives. After building the plugin, the fixture can be run with opt and FileCheck using the plugin's actual path.

The two-use case is important because the pass replaces an SSA definition. Updating only one consumer would leave another use of the old instruction. Erasing the instruction afterward would violate the IR's use relationships. The nonzero case constrains the matcher's scope.

The fixture checks textual output and the pipeline includes the verifier. Neither establishes semantic correctness for every input. The arithmetic identity and the instruction's poison behavior remain part of the justification. The [CI workflow](../../.github/workflows/llvm-textbook.yml) built the plugin and passed the FileCheck fixture with LLVM 18.1.3 on Ubuntu 24.04.

## Analytical synthesis

The removal of an addition by zero illustrates the relation between a local rewrite and the preservation of analysis results. Even where control flow is unchanged, a conservative preservation claim is appropriate unless the pass establishes which cached facts remain valid.

---

**[← Previous](12-optimization-legality.md) · [Index](README.md) · [Next →](14-targets-and-assembly.md)**
