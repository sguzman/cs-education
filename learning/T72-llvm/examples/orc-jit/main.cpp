#include "llvm/AsmParser/Parser.h"
#include "llvm/ExecutionEngine/Orc/LLJIT.h"
#include "llvm/ExecutionEngine/Orc/ThreadSafeModule.h"
#include "llvm/IR/LLVMContext.h"
#include "llvm/IR/Module.h"
#include "llvm/Support/Error.h"
#include "llvm/Support/SourceMgr.h"
#include "llvm/Support/TargetSelect.h"
#include "llvm/Support/raw_ostream.h"
#include <memory>

int main() {
    if (llvm::InitializeNativeTarget() ||
        llvm::InitializeNativeTargetAsmPrinter()) {
        llvm::errs() << "Native target initialization failed\n";
        return 1;
    }

    llvm::ExitOnError exitOnError;
    auto jit = exitOnError(llvm::orc::LLJITBuilder().create());
    auto context = std::make_unique<llvm::LLVMContext>();
    llvm::SMDiagnostic diagnostic;
    auto module = llvm::parseAssemblyString(R"(
        define i32 @twice(i32 %x) {
        entry:
          %r = add i32 %x, %x
          ret i32 %r
        }
    )", diagnostic, *context);
    if (!module) {
        diagnostic.print("jit-demo", llvm::errs());
        return 1;
    }
    module->setDataLayout(jit->getDataLayout());
    module->setTargetTriple(jit->getTargetTriple().str());
    exitOnError(jit->addIRModule(
        llvm::orc::ThreadSafeModule(std::move(module), std::move(context))));
    auto address = exitOnError(jit->lookup("twice"));
    auto twice = address.toPtr<int (*)(int)>();
    llvm::outs() << twice(21) << "\n";
}
