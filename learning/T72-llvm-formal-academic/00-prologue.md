**[LLVM · Formal academic edition](README.md) / 00 · Prologue — What LLVM is and where it came from / Entry 1 of 35**

**[← Previous](README.md) · [Index](README.md) · [Next →](01-from-source-to-ir.md)**

---

# 00 · Prologue — What LLVM is and where it came from

A compiler translates a program into another representation whilst preserving the behaviour required by the source language. That description sounds straightforward until we ask what the compiler should know, when it should know it, and which decisions it should postpone. LLVM grew out of an attempt to answer those questions across the lifetime of a program.

Today LLVM names a family of compiler technologies. It includes a low-level intermediate representation, libraries for analyzing and transforming that representation, code generators for many architectures, and tools for building and inspecting compilation pipelines. Other projects in the wider LLVM ecosystem address source-language parsing, linking, debugging and higher-level representations.

The distinction between the original research vision and the infrastructure used today is useful. The vision explains the design. The infrastructure gives us concrete mechanisms to study.

## What LLVM is

At its center is LLVM IR, a typed language for expressing computations. An IR function contains basic blocks. Each block contains instructions and ends with a control-flow instruction such as a branch or return. Instructions can compute values, access memory, call functions or transfer control.

LLVM IR is low level enough to describe arithmetic, addresses and memory operations directly. It retains information that would be harder to recover from raw machine instructions, including explicit types and the relationships between definitions and uses. It also has semantic rules governing undefined behavior, poison, memory and control flow. Those rules are part of the language, and optimizers rely on them.

Consider a small C function.

```c
int larger(int a, int b) {
    return a > b ? a : b;
}
```

A possible LLVM representation on a target where C int is 32 bits is

```llvm
define i32 @larger(i32 %a, i32 %b) {
entry:
  %greater = icmp sgt i32 %a, %b
  %result = select i1 %greater, i32 %a, i32 %b
  ret i32 %result
}
```

The comparison produces one bit. The select chooses a value according to that bit. The return supplies the chosen value to the caller. This representation makes the operation explicit without specifying which hardware register holds each value.

LLVM can represent the same source computation with branches and a phi instruction. A backend may eventually use a conditional move or a branch, depending on the target and optimization decisions. The source, IR and machine code are different views of the same required behavior.

LLVM IR has a human-readable textual form and a binary bitcode form. Both describe LLVM modules. Bitcode can be stored or transmitted for later compilation, while text is convenient for inspection and small experiments. LLVM IR itself is not the instruction set that a typical processor executes.

## A toolchain and a set of libraries

The word LLVM is used in several related ways. In a narrow technical discussion it often means the core libraries and IR. In a broader discussion it can mean the entire project and its associated tools.

| Component | Role |
| --- | --- |
| LLVM core | Represents IR and provides analyses, transformations and code generation |
| Clang | Parses and checks C-family source languages and can generate LLVM IR |
| llc | Generates target code from LLVM IR |
| opt | Runs selected IR analysis and transformation passes |
| lld | Links object files for supported platforms |
| LLDB | Provides debugging facilities |
| MLIR | Supports extensible intermediate representations at multiple abstraction levels |

These components can be used together, but their boundaries matter. Clang understands C and C++ language rules. LLVM's optimizer works with the IR it receives. A source-language diagnostic about an undeclared variable belongs primarily to the frontend. An optimization that incorrectly changes a valid IR function belongs to a different part of the investigation.

A language designer can build a frontend that emits LLVM IR, then reuse optimization and code generation facilities. That still leaves substantial language-specific work. The frontend must implement its type rules, evaluation order, runtime representation and any required memory-management or exception behavior. LLVM cannot infer those decisions from a language's syntax alone.

![LLVM compilation pipeline from source to machine code](../T72-llvm/assets/00-prologue-1.png)

This diagram describes a common path. Real systems can also optimize across module boundaries at link time or compile code during execution. Some frontends use additional intermediate representations before lowering to LLVM IR.

## The problem that motivated LLVM

A traditional ahead-of-time compilation workflow translates source files into object files, links them and runs the resulting program. Separate compilation makes development manageable. Changing one source file need not require recompiling every other file.

That boundary also limits what a compiler can see. When compiling a call to a function defined elsewhere, the compiler may know the function's signature but lack its body. It cannot simply inline the body or analyze all of its effects. Whole-program analysis can expose more information, but repeatedly analyzing a large program can be expensive.

Chris Lattner's 2002 master's thesis, *LLVM: An Infrastructure for Multi-Stage Optimization*, developed a design in which a common representation could support optimization at several stages. Lattner and Vikram Adve's 2004 CGO paper described a framework for analysis and transformation across compilation, linking and execution. The project originated at the University of Illinois.

The central idea was to retain useful program information in a representation that was low level enough to support efficient compilation. Later stages could then use that information when more context became available. The research described opportunities beyond the first source-to-object compilation, including runtime and offline analysis.

This was a research ambition with practical constraints. An optimizer that discovers a slightly faster program after an impractically long compilation may be unsuitable for everyday use. The thesis explicitly considers the tension between extensive interprocedural or profile-guided optimization and compilation cost.

The original design should not be read as a promise that every contemporary LLVM build automatically performs lifelong optimization. Modern applications use particular combinations of ahead-of-time compilation, link-time optimization, JIT compilation and profiling. Each requires a toolchain or runtime that connects the relevant stages.

## A short history

| Period | Development and significance |
| --- | --- |
| Early 2000s | LLVM began as a University of Illinois research project investigating multi-stage optimization. |
| 2002 | Lattner's master's thesis described the design and implementation of the infrastructure. |
| 2003 | LLVM 1.0 was publicly released, making the implementation available beyond the original research setting. |
| 2004 | Lattner and Adve published the CGO paper describing the compilation framework and its evaluation. |
| 2012 | LLVM received the ACM Software System Award, recognizing its impact as a software system. |
| Subsequent development | The project grew into a collection of compiler, linker, debugger and IR technologies used in research and production. |

The name LLVM originally referred to Low Level Virtual Machine. The project now treats LLVM as its name. Despite the historical wording, LLVM is not a traditional virtual machine with a single required runtime environment. It can participate in a JIT system, and it can also produce native object code for a conventional executable.

Early descriptions differ from current LLVM in important implementation details. For example, modern IR generally uses opaque pointers written as `ptr`, while older materials show pointer types with pointee types. Pass APIs and command-line tools have also evolved. Historical papers explain the motivation and original design. The language reference for the installed release governs the IR we actually write.

## LLVM in programming-language and compiler research

Compiler research studies how to represent programs, establish facts about their behavior and transform them safely. LLVM is important in this setting because it provides a substantial implementation on which researchers can build experiments. A researcher can implement an analysis or transformation and compare it against an existing pipeline using real programs.

Many of the ideas encountered in LLVM predate the project. Static single assignment, or SSA, was developed in earlier compiler research. The 1991 work by Ron Cytron, Jeanne Ferrante, Barry Rosen, Mark Wegman and F. Kenneth Zadeck presented influential methods for constructing SSA and control-dependence structures.

In SSA, each named value has one static definition. A conditional can require a phi instruction to describe which incoming value reaches a join. Because uses refer to explicit definitions, analyses can follow data dependencies without first disentangling repeated assignments to the same source variable.

```llvm
define i32 @adjust(i1 %condition, i32 %x) {
entry:
  br i1 %condition, label %up, label %down
up:
  %a = add i32 %x, 1
  br label %join
down:
  %b = sub i32 %x, 1
  br label %join
join:
  %r = phi i32 [ %a, %up ], [ %b, %down ]
  ret i32 %r
}
```

The phi selects the value associated with the predecessor that entered the join. If the condition is true, the result comes from the addition. Otherwise it comes from the subtraction. The instruction exposes a relationship that a compiler would otherwise need to reconstruct from assignments and control flow.

LLVM combines SSA with a low-level instruction set, a type system, memory operations and target-independent analyses. This combination makes it possible to study questions such as whether a computation is redundant, whether a load can move across a store, or whether a loop can be vectorized.

For example, a research proposal might improve alias analysis. The proposed analysis could prove that two memory accesses never overlap in a larger class of programs. That fact might allow a later pass to reuse a load or move a computation outside a loop. The research claim has several parts, including the soundness of the analysis, its cost and the effect on generated programs. Chapters 19, 20 and 30 develop these distinctions.

LLVM also supports research into language implementation. A new language may use LLVM to generate native code while retaining its own frontend and runtime. The infrastructure gives the researcher a practical backend, but it does not establish the correctness of the language's translation. A frontend that implements the wrong evaluation order can produce perfectly valid LLVM IR.

## Why one representation is not enough for every problem

A high-level language can express concepts such as array shapes, tensor operations, ownership or pattern matching. By the time a computation is represented as low-level loads, stores and arithmetic, some of that structure may be difficult to recover.

Consider a matrix multiplication. At a high level, a compiler can see matrices, dimensions and a multiplication operation. It may choose tiling or a specialized implementation using that structure. After lowering to nested loops and address arithmetic, recovering the original operation requires more analysis and may be impossible in the general case.

MLIR addresses this broader representation problem by supporting multiple extensible levels of IR. A dialect can represent operations appropriate to a particular domain or stage. Transformations can progressively lower those operations toward representations suitable for machine code generation.

LLVM IR remains useful near the lower end of such a pipeline. A compiler can preserve high-level structure while it is valuable, then lower toward LLVM IR when the remaining work benefits from its mature code generation infrastructure. Different compiler designs choose different boundaries.

## Static compilation, linking and JIT compilation

In ahead-of-time compilation, a toolchain can generate machine code before the program runs. Object files contain machine code and associated information such as symbols and relocations. A linker resolves references and combines compatible inputs into a program or library.

Link-time optimization can retain IR until linking, when the toolchain has more information about definitions and uses across compilation units. This may enable inlining or removal of unused definitions across former boundaries. The exact opportunities depend on symbol visibility, linkage rules and the chosen LTO mode.

A just-in-time compiler generates code while a process is running. It can use runtime information, but it must also manage compilation latency, symbol resolution and the lifetime of generated code. LLVM's ORC facilities support building such systems. A JIT embedding must still ensure that generated functions use a compatible calling convention and that code remains alive while callers use it.

These modes illustrate the original motivation for multiple compilation stages. They also show why LLVM is infrastructure rather than a complete policy for every language runtime.

## What makes a transformation correct

Optimization is a change of representation. The compiler needs to know that the changed program respects the semantics of the original. For ordinary fixed-width integers, adding zero preserves the bit pattern. Moving a load across a store is more complicated because the store might change the bytes being read.

Some source languages define integer overflow to wrap. Others impose different rules depending on the type and operation. LLVM represents additional promises through flags such as `nsw`. A frontend must only attach a promise when the source contract or a proof justifies it. Incorrect promises can make later transformations unsound.

This is why the course repeatedly distinguishes structural verification from semantic reasoning. The LLVM verifier can detect a value used where its definition is unavailable. It cannot generally prove that a frontend implemented the intended source language or that a custom optimization preserves all defined behaviors.

## The compiler ideas behind LLVM

The history of compiler research extends well beyond LLVM. Early high-level language systems faced the problem of translating mathematical and procedural descriptions into efficient machine programs. The IBM FORTRAN project of the 1950s made this tension especially visible. Its designers wanted programmers to spend less effort preparing machine instructions while still obtaining code competitive with hand-written programs. The [1957 FORTRAN paper](https://www.bitsavers.org/pdf/ibm/704/FORTRAN_paper_1957.pdf) describes that practical motivation.

A compiler can divide the work into a frontend, a middle end and a backend. The frontend interprets the source language. The middle end analyzes and transforms an intermediate representation. The backend maps operations to a target machine. This organization is a useful model even though real compilers may combine stages or introduce several intermediate representations.

Consider a language with checked integer arithmetic. Its frontend must arrange for overflow to produce the behavior specified by the language. A language with wrapping arithmetic has a different contract. Both can use LLVM, but the frontend must express the distinction in the generated IR. Reusing a backend does not erase the semantic differences between languages.

### Why intermediate representations matter

An intermediate representation gives compiler components a shared vocabulary. Without one, a transformation written for one source language or processor may be difficult to reuse elsewhere. With a shared representation, several frontends can feed common analyses and several backends can consume the results.

The choice of representation also determines which facts remain visible. A source-level matrix multiplication carries shape and indexing information. Lower it to individual loads and additions and a later pass may have to reconstruct the matrix structure. A compiler can therefore use a sequence of representations, preserving high-level information until the transformations that need it have run.

### SSA and the analysis of programs

Static single assignment gives each named value one definition in the program text. The influential [1991 paper by Cytron and colleagues](https://cs.gmu.edu/~white/CS640/p451-cytron.pdf) developed methods for constructing SSA and control-dependence structures. LLVM adopted SSA as a central part of its representation.

SSA makes data dependencies explicit. Suppose a source variable receives different values on two branches and is then read after the branches join. A phi instruction records the value associated with each incoming control-flow edge. An analysis can inspect those definitions directly. Loops introduce a related issue because a value can be carried from one iteration to the next.

LLVM's SSA form applies to its value definitions. Memory is still mutable. Two loads through different pointers can observe the same storage, and an intervening store can change the result. This is why dominance and data-flow analysis work alongside alias analysis and memory-effect reasoning.

## Reading the original LLVM research

The 2004 paper considered a compiler representation useful at several points in a program's lifetime. Its authors evaluated retained information, representation size and analysis costs, among other properties. One historical result reported an average of about 68 percent of static memory accesses with reliably inferred type information across the C benchmarks studied. The results varied substantially by program.

That result concerned the authors' analysis and the benchmarks of the time. It is not a speedup measurement or a guarantee about present-day LLVM. Modern LLVM uses opaque pointers, and a load's type does not establish the source type of the underlying object. Chapter 31 follows the paper's evidence more closely.

The research connects several enduring questions. How much information should an intermediate representation retain? When is it worth analyzing a whole program? How can a transformation remain correct when source languages have different rules? How much compilation time is acceptable in exchange for better generated code? These questions explain why compiler design involves both language semantics and systems engineering.

### Beyond the original representation

A language runtime may compile frequently executed code while a program is running. Such a system can use observed information, but must also manage compilation latency and the lifetime of generated code. LLVM's ORC facilities provide components for building JIT systems. The embedding runtime still decides when to compile and how to manage callers.

Other workloads benefit from higher-level operations that LLVM IR does not directly represent. MLIR provides extensible representations and transformations at multiple levels. A compiler can represent tensor or loop structure in a suitable dialect and lower it toward LLVM IR when machine-oriented code generation becomes appropriate. The [MLIR rationale](https://mlir.llvm.org/docs/Rationale/Rationale/) explains the motivation.

LLVM is therefore a meeting place for several areas of study. Language semantics explains what must be preserved. Graph algorithms and data-flow analysis explain how facts are derived. Architecture and operating-system conventions explain the final code and its execution environment. The chapters separate these areas long enough to study their mechanisms, then reconnect them in the integrated case study.

## Why study LLVM

LLVM offers a concrete way to connect programming-language concepts with executable systems. SSA connects graph theory and data-flow analysis to actual compiler representations. Optimization legality connects language semantics to transformations. Instruction selection and register allocation connect abstract operations to processor constraints.

The material is useful when building a language, reading compiler research, investigating performance or debugging generated code. It also provides a practical setting for studying the cost of an analysis and the evidence needed to evaluate a proposed improvement.

The course does not assume that every reader intends to contribute to LLVM itself. A systems programmer may focus on generated code and ABI boundaries. A language researcher may focus on lowering and semantic preservation. A compiler engineer may follow the full sequence through passes, machine instructions and testing.

## How the course develops

| Stage | Main focus |
| --- | --- |
| Foundation | Read IR, follow control flow, understand memory and translate simple expressions |
| Independent application | Inspect pipelines, reason about legality, implement a pass and read target output |
| Advanced study | Analyze dominance, poison, aliasing, loops, linking and machine-level behavior |
| Research | Evaluate research claims and design reproducible compiler experiments |

The chapters use small examples so that individual decisions remain visible. Chapter 07 introduces a runnable expression frontend. Chapter 13 develops a pass plugin. Chapter 33 follows a function through several compilation boundaries.

The stage labels describe the intended scope of study. Reading a chapter does not establish a proficiency grade. The separate [track pathway](../../docs/T72-llvm.md) and [proficiency criteria](../../docs/proficiency/T66-T75.md#t72-llvm) describe the expected knowledge.

## Historical and technical reading

The following sources provide additional context. The explanations above are intended to stand on their own.

- [Chris Lattner, LLVM: An Infrastructure for Multi-Stage Optimization, 2002](https://llvm.org/pubs/2002-12-LattnerMSThesis.html) — the original thesis and its research motivation.
- [Chris Lattner and Vikram Adve, LLVM: A Compilation Framework for Lifelong Program Analysis & Transformation, 2004](https://llvm.org/pubs/2004-01-30-CGO-LLVM.html) — the framework's design and original evaluation.
- [LLVM project overview](https://llvm.org/?m=aboutus) — the project's scope and associated components.
- [LLVM Language Reference](https://llvm.org/docs/LangRef.html) — the precise semantics of current IR.
- [MLIR rationale](https://mlir.llvm.org/docs/Rationale/Rationale/) — the motivation for representing computations at multiple abstraction levels.

Begin with [From source to LLVM IR](01-from-source-to-ir.md) or browse the [textbook index](README.md).

## Analytical synthesis

The history of LLVM is best understood in relation to the problem of retaining useful program information across compilation stages. The common representation permits several forms of analysis, although the benefit of any particular transformation remains subject to semantic and practical constraints.

---

**[← Previous](README.md) · [Index](README.md) · [Next →](01-from-source-to-ir.md)**
