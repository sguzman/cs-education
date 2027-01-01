**[LLVM · Formal academic edition](README.md) / 23 · Linking and JIT compilation / Entry 24 of 35**

**[← Previous](22-building-frontend.md) · [Index](README.md) · [Next →](24-machine-ir.md)**

---

# 23 · Linking and JIT compilation

**Stage** — A · Advanced study

Compilation may yield a relocatable object or generate executable code within an existing process. In either case, a function that refers to another definition needs a way to find that definition. Linking establishes those connections under the platform's symbol and relocation rules.

## From an external reference to an address

Suppose one module defines a function that calls a helper defined in another module. The compiler may know the helper's signature without knowing its final address. An object file can contain a symbol reference and a relocation describing how a linker should adjust the corresponding instruction or data field.

A relocation includes a location and a target-specific kind. For a PC-relative call, the linker computes a displacement using the target address and the instruction's reference point. The precise arithmetic and range depend on the architecture and object format. A linker may need a stub when the direct displacement cannot represent the target.

```c
/* helper.c */
int scale(int x) { return x * 2; }
```

```c
/* main.c */
extern int scale(int);
int main(void) { return scale(21) == 42 ? 0 : 1; }
```

```sh
clang -c main.c -o main.o
clang -c helper.c -o helper.o
llvm-nm main.o
llvm-readobj --relocations main.o
clang main.o helper.o -o program
./program
```

In a typical relocatable object, main.o refers to scale without defining it. The helper object supplies the definition. Symbol spelling and relocation details vary by target. A successful link establishes that the required references can be resolved under the linker's rules. It does not prove that both files agree on the function's calling convention or parameter types.

## Link-time optimization

Separate compilation ordinarily limits the information available about other files. Link-time optimization can retain IR until the linker has additional information about definitions, references and visibility. An optimizer may then inline a helper across a former translation-unit boundary or remove an unneeded definition when the linking rules allow it.

The linker and optimizer cooperate because symbol visibility and possible replacement affect which transformations are legal. Full LTO and ThinLTO organize the work differently. ThinLTO uses summaries and selective importing to support scalable cross-module optimization. The choice affects build cost and available optimization context.

## A JIT with ORC

LLVM's ORC infrastructure provides components for compiling, materializing and linking definitions within an execution session. LLJIT supplies a convenient in-process interface. The host creates a JIT, adds a module, requests a symbol and obtains an address after the required materialization succeeds.

The following complete example illustrates the LLVM ORC interface. It assumes a native in-process target and a compatible LLVM development installation. Build it against the same LLVM installation used by llvm-config.

```cpp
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
```

```sh
c++ jit-demo.cpp $(llvm-config --cxxflags) -std=c++17 \
  $(llvm-config --ldflags --libs core orcjit native asmparser --system-libs) \
  -o jit-demo
./jit-demo
```

On a compatible host with a 32-bit C++ int, the expected output is 42. The [standalone project](../T72-llvm/examples/orc-jit/CMakeLists.txt) and [source](../T72-llvm/examples/orc-jit/main.cpp) were built and run in the [LLVM 18.1.3 CI run](https://github.com/sguzman/cs-education/actions/runs/51856405908), which returned 42. LLVM C++ APIs and library packaging can vary by release.

The context owns LLVM's uniqued IR objects. The module refers to objects in that context, so the thread-safe wrapper takes ownership of both. The JIT receives the module and can defer compilation until the lookup requires the definition. ExitOnError handles failures from the operations returning LLVM errors by reporting the error and terminating the example.

The returned address is converted to a function pointer with the host's compatible signature. That conversion is appropriate for this in-process example. A remote executor requires a different invocation mechanism. The JIT remains alive until after the call, keeping the generated code available.

## Resolving external symbols

If the generated function calls a host helper, its IR declaration supplies a signature. The JIT also needs a definition or a configured symbol resolver. A missing definition can cause materialization to fail during lookup. The embedding application must ensure that a resolved address has the expected ABI.

An external symbol can be exposed through a definition in a JIT library or through a process symbol generator when the platform makes that symbol available. Dynamic symbol visibility and name mangling matter. C linkage can simplify the naming boundary for C++ helpers, but it does not remove the need to match signatures.

## Resource lifetime

An address into generated code remains valid only whilst the corresponding resources remain allocated and executable. ORC resource trackers can group definitions for removal. An application replacing compiled functions must coordinate removal with callers that may still be executing the old code.

For example, a service can publish a new function while retaining ownership of the old compilation until its active callers finish. A synchronization and ownership scheme must make that guarantee explicit. A successful lookup establishes that the symbol was available at lookup time.

## Connecting the two paths

An object linker and a JIT both resolve references and arrange code and data according to target rules. The JIT additionally manages compilation and executable memory inside an ongoing process. This introduces runtime concerns such as latency, concurrent calls and resource lifetime.

The [ORC design documentation](https://llvm.org/docs/ORCv2.html) describes the underlying layers. The example above demonstrates the narrower in-process path, including the ownership and error boundaries that a larger embedding must handle.

## Analytical synthesis

Static linking and JIT compilation both require the resolution of references, although the time and manner of resolution differ. In the JIT case, the lifetime of an address remains subject to the lifetime of the resources which contain the generated code.

---

**[← Previous](22-building-frontend.md) · [Index](README.md) · [Next →](24-machine-ir.md)**
