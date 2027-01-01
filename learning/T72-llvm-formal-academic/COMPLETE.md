# LLVM · Formal academic edition · Complete volume

This complete volume collects the reading index, every chapter and all Markdown appendices and lab notes. Links between included documents lead to sections of this volume. Linked source files and external references remain available at their original locations.

## Volume contents

- [Reading index](#reading-index)
- [Chapter 00 · Prologue — What LLVM is and where it came from](#chapter-00)
- [Chapter 01 · From source to LLVM IR](#chapter-01)
- [Chapter 02 · Control flow and phi](#chapter-02)
- [Chapter 03 · Checking and transforming IR](#chapter-03)
- [Chapter 04 · Types and data layout](#chapter-04)
- [Chapter 05 · Addressing and memory](#chapter-05)
- [Chapter 06 · Modules and function interfaces](#chapter-06)
- [Chapter 07 · From tokens to a frontend](#chapter-07)
- [Chapter 08 · Lowering expressions and variables](#chapter-08)
- [Chapter 09 · Frontend diagnostics and correctness](#chapter-09)
- [Chapter 10 · Passes and pipelines](#chapter-10)
- [Chapter 11 · Constants and dead code](#chapter-11)
- [Chapter 12 · Optimization legality](#chapter-12)
- [Chapter 13 · Writing an LLVM pass](#chapter-13)
- [Chapter 14 · Targets and assembly](#chapter-14)
- [Chapter 15 · Instruction selection and scheduling](#chapter-15)
- [Chapter 16 · Debugging a miscompilation](#chapter-16)
- [Chapter 17 · Dominance and SSA construction](#chapter-17)
- [Chapter 18 · Poison and undefined behavior](#chapter-18)
- [Chapter 19 · Alias analysis and memory effects](#chapter-19)
- [Chapter 20 · Loop analysis](#chapter-20)
- [Chapter 21 · The new pass manager](#chapter-21)
- [Chapter 22 · Building a small frontend](#chapter-22)
- [Chapter 23 · Linking and JIT compilation](#chapter-23)
- [Chapter 24 · Machine-level representation](#chapter-24)
- [Chapter 25 · Register allocation](#chapter-25)
- [Chapter 26 · Application binary interfaces and object files](#chapter-26)
- [Chapter 27 · Regression testing in LLVM](#chapter-27)
- [Chapter 28 · Reducing a failing case](#chapter-28)
- [Chapter 29 · Semantic validation](#chapter-29)
- [Chapter 30 · Performance evaluation](#chapter-30)
- [Chapter 31 · Reading LLVM research](#chapter-31)
- [Chapter 32 · Designing a compiler experiment](#chapter-32)
- [Chapter 33 · Case study — Following a function through LLVM](#chapter-33)
- [Appendix 01 · LLVM · Formal academic edition verification](#appendix-01)

---

## Reading index

**[LLVM · Formal academic edition](#reading-index) / Index**

**← Previous · [Index](#reading-index) · [Next →](#chapter-00)**

---

### LLVM · Formal academic edition

[Complete Markdown volume](#llvm--formal-academic-edition--complete-volume)

English · Turn-of-the-century formal academic register

This edition follows the 34 chapters of the [contemporary course](#reading-index). Its exposition adopts a measured scholarly register inspired by English prose around 1900, while preserving modern LLVM terminology and the technical examples. The style is a present-day approximation.

Begin with the [prologue](#chapter-00) for the purpose and reading sequence. The chapters introduce the mechanisms behind the track's five competencies. The stage labels guide study and do not award grades.

#### Foundation · C

- [01 · From source to IR](#chapter-01)
- [02 · Control flow and phi](#chapter-02)
- [03 · Checking and transforming IR](#chapter-03)
- [04 · Types and data layout](#chapter-04)
- [05 · Addressing and memory](#chapter-05)
- [06 · Modules and function interfaces](#chapter-06)
- [07 · From tokens to a frontend](#chapter-07)
- [08 · Lowering expressions and variables](#chapter-08)
- [09 · Frontend diagnostics and correctness](#chapter-09)

#### Independent application · B

- [10 · Passes and pipelines](#chapter-10)
- [11 · Constants and dead code](#chapter-11)
- [12 · Optimization legality](#chapter-12)
- [13 · Writing an LLVM pass](#chapter-13)
- [14 · Targets and assembly](#chapter-14)
- [15 · Instruction selection and scheduling](#chapter-15)
- [16 · Debugging a miscompilation](#chapter-16)

#### Advanced study · A

- [17 · Dominance and SSA construction](#chapter-17)
- [18 · Poison and undefined behavior](#chapter-18)
- [19 · Alias analysis and memory effects](#chapter-19)
- [20 · Loop analysis](#chapter-20)
- [21 · The new pass manager](#chapter-21)
- [22 · Building a small frontend](#chapter-22)
- [23 · Linking and JIT compilation](#chapter-23)
- [24 · Machine-level representation](#chapter-24)
- [25 · Register allocation](#chapter-25)
- [26 · ABI and object emission](#chapter-26)
- [27 · Regression testing in LLVM](#chapter-27)
- [28 · Reducing a failing case](#chapter-28)
- [29 · Semantic validation](#chapter-29)
- [30 · Evaluating optimization performance](#chapter-30)

#### Research

- [31 · Reading LLVM research](#chapter-31)
- [32 · Designing a compiler experiment](#chapter-32)

#### Integrated case study

- [33 · Following a function through LLVM](#chapter-33)

[Track pathway](../../docs/T72-llvm.md) · [Proficiency criteria](../../docs/proficiency/T66-T75.md#t72-llvm)

The [verification record](#appendix-01) distinguishes checks of this edition from the original course’s toolchain evidence. Assessments remain separate from the reading material.

#### Appendix

- [Verification record](#appendix-01)

#### Reading navigation

Each entry links to its previous and next entry at the top and bottom. The index is the starting point, and the verification appendix follows chapter 33. When adding or reordering entries, update the entry numbers and both navigation bars.

---

**← Previous · [Index](#reading-index) · [Next →](#chapter-00)**

**[Back to volume contents](#volume-contents)**

---

## Chapter 00

**[LLVM · Formal academic edition](#reading-index) / 00 · Prologue — What LLVM is and where it came from / Entry 1 of 35**

**[← Previous](#reading-index) · [Index](#reading-index) · [Next →](#chapter-01)**

---

### 00 · Prologue — What LLVM is and where it came from

A compiler translates a program into another representation whilst preserving the behaviour required by the source language. That description sounds straightforward until we ask what the compiler should know, when it should know it, and which decisions it should postpone. LLVM grew out of an attempt to answer those questions across the lifetime of a program.

Today LLVM names a family of compiler technologies. It includes a low-level intermediate representation, libraries for analyzing and transforming that representation, code generators for many architectures, and tools for building and inspecting compilation pipelines. Other projects in the wider LLVM ecosystem address source-language parsing, linking, debugging and higher-level representations.

The distinction between the original research vision and the infrastructure used today is useful. The vision explains the design. The infrastructure gives us concrete mechanisms to study.

#### What LLVM is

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

#### A toolchain and a set of libraries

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

#### The problem that motivated LLVM

A traditional ahead-of-time compilation workflow translates source files into object files, links them and runs the resulting program. Separate compilation makes development manageable. Changing one source file need not require recompiling every other file.

That boundary also limits what a compiler can see. When compiling a call to a function defined elsewhere, the compiler may know the function's signature but lack its body. It cannot simply inline the body or analyze all of its effects. Whole-program analysis can expose more information, but repeatedly analyzing a large program can be expensive.

Chris Lattner's 2002 master's thesis, *LLVM: An Infrastructure for Multi-Stage Optimization*, developed a design in which a common representation could support optimization at several stages. Lattner and Vikram Adve's 2004 CGO paper described a framework for analysis and transformation across compilation, linking and execution. The project originated at the University of Illinois.

The central idea was to retain useful program information in a representation that was low level enough to support efficient compilation. Later stages could then use that information when more context became available. The research described opportunities beyond the first source-to-object compilation, including runtime and offline analysis.

This was a research ambition with practical constraints. An optimizer that discovers a slightly faster program after an impractically long compilation may be unsuitable for everyday use. The thesis explicitly considers the tension between extensive interprocedural or profile-guided optimization and compilation cost.

The original design should not be read as a promise that every contemporary LLVM build automatically performs lifelong optimization. Modern applications use particular combinations of ahead-of-time compilation, link-time optimization, JIT compilation and profiling. Each requires a toolchain or runtime that connects the relevant stages.

#### A short history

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

#### LLVM in programming-language and compiler research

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

#### Why one representation is not enough for every problem

A high-level language can express concepts such as array shapes, tensor operations, ownership or pattern matching. By the time a computation is represented as low-level loads, stores and arithmetic, some of that structure may be difficult to recover.

Consider a matrix multiplication. At a high level, a compiler can see matrices, dimensions and a multiplication operation. It may choose tiling or a specialized implementation using that structure. After lowering to nested loops and address arithmetic, recovering the original operation requires more analysis and may be impossible in the general case.

MLIR addresses this broader representation problem by supporting multiple extensible levels of IR. A dialect can represent operations appropriate to a particular domain or stage. Transformations can progressively lower those operations toward representations suitable for machine code generation.

LLVM IR remains useful near the lower end of such a pipeline. A compiler can preserve high-level structure while it is valuable, then lower toward LLVM IR when the remaining work benefits from its mature code generation infrastructure. Different compiler designs choose different boundaries.

#### Static compilation, linking and JIT compilation

In ahead-of-time compilation, a toolchain can generate machine code before the program runs. Object files contain machine code and associated information such as symbols and relocations. A linker resolves references and combines compatible inputs into a program or library.

Link-time optimization can retain IR until linking, when the toolchain has more information about definitions and uses across compilation units. This may enable inlining or removal of unused definitions across former boundaries. The exact opportunities depend on symbol visibility, linkage rules and the chosen LTO mode.

A just-in-time compiler generates code while a process is running. It can use runtime information, but it must also manage compilation latency, symbol resolution and the lifetime of generated code. LLVM's ORC facilities support building such systems. A JIT embedding must still ensure that generated functions use a compatible calling convention and that code remains alive while callers use it.

These modes illustrate the original motivation for multiple compilation stages. They also show why LLVM is infrastructure rather than a complete policy for every language runtime.

#### What makes a transformation correct

Optimization is a change of representation. The compiler needs to know that the changed program respects the semantics of the original. For ordinary fixed-width integers, adding zero preserves the bit pattern. Moving a load across a store is more complicated because the store might change the bytes being read.

Some source languages define integer overflow to wrap. Others impose different rules depending on the type and operation. LLVM represents additional promises through flags such as `nsw`. A frontend must only attach a promise when the source contract or a proof justifies it. Incorrect promises can make later transformations unsound.

This is why the course repeatedly distinguishes structural verification from semantic reasoning. The LLVM verifier can detect a value used where its definition is unavailable. It cannot generally prove that a frontend implemented the intended source language or that a custom optimization preserves all defined behaviors.

#### The compiler ideas behind LLVM

The history of compiler research extends well beyond LLVM. Early high-level language systems faced the problem of translating mathematical and procedural descriptions into efficient machine programs. The IBM FORTRAN project of the 1950s made this tension especially visible. Its designers wanted programmers to spend less effort preparing machine instructions while still obtaining code competitive with hand-written programs. The [1957 FORTRAN paper](https://www.bitsavers.org/pdf/ibm/704/FORTRAN_paper_1957.pdf) describes that practical motivation.

A compiler can divide the work into a frontend, a middle end and a backend. The frontend interprets the source language. The middle end analyzes and transforms an intermediate representation. The backend maps operations to a target machine. This organization is a useful model even though real compilers may combine stages or introduce several intermediate representations.

Consider a language with checked integer arithmetic. Its frontend must arrange for overflow to produce the behavior specified by the language. A language with wrapping arithmetic has a different contract. Both can use LLVM, but the frontend must express the distinction in the generated IR. Reusing a backend does not erase the semantic differences between languages.

##### Why intermediate representations matter

An intermediate representation gives compiler components a shared vocabulary. Without one, a transformation written for one source language or processor may be difficult to reuse elsewhere. With a shared representation, several frontends can feed common analyses and several backends can consume the results.

The choice of representation also determines which facts remain visible. A source-level matrix multiplication carries shape and indexing information. Lower it to individual loads and additions and a later pass may have to reconstruct the matrix structure. A compiler can therefore use a sequence of representations, preserving high-level information until the transformations that need it have run.

##### SSA and the analysis of programs

Static single assignment gives each named value one definition in the program text. The influential [1991 paper by Cytron and colleagues](https://cs.gmu.edu/~white/CS640/p451-cytron.pdf) developed methods for constructing SSA and control-dependence structures. LLVM adopted SSA as a central part of its representation.

SSA makes data dependencies explicit. Suppose a source variable receives different values on two branches and is then read after the branches join. A phi instruction records the value associated with each incoming control-flow edge. An analysis can inspect those definitions directly. Loops introduce a related issue because a value can be carried from one iteration to the next.

LLVM's SSA form applies to its value definitions. Memory is still mutable. Two loads through different pointers can observe the same storage, and an intervening store can change the result. This is why dominance and data-flow analysis work alongside alias analysis and memory-effect reasoning.

#### Reading the original LLVM research

The 2004 paper considered a compiler representation useful at several points in a program's lifetime. Its authors evaluated retained information, representation size and analysis costs, among other properties. One historical result reported an average of about 68 percent of static memory accesses with reliably inferred type information across the C benchmarks studied. The results varied substantially by program.

That result concerned the authors' analysis and the benchmarks of the time. It is not a speedup measurement or a guarantee about present-day LLVM. Modern LLVM uses opaque pointers, and a load's type does not establish the source type of the underlying object. Chapter 31 follows the paper's evidence more closely.

The research connects several enduring questions. How much information should an intermediate representation retain? When is it worth analyzing a whole program? How can a transformation remain correct when source languages have different rules? How much compilation time is acceptable in exchange for better generated code? These questions explain why compiler design involves both language semantics and systems engineering.

##### Beyond the original representation

A language runtime may compile frequently executed code while a program is running. Such a system can use observed information, but must also manage compilation latency and the lifetime of generated code. LLVM's ORC facilities provide components for building JIT systems. The embedding runtime still decides when to compile and how to manage callers.

Other workloads benefit from higher-level operations that LLVM IR does not directly represent. MLIR provides extensible representations and transformations at multiple levels. A compiler can represent tensor or loop structure in a suitable dialect and lower it toward LLVM IR when machine-oriented code generation becomes appropriate. The [MLIR rationale](https://mlir.llvm.org/docs/Rationale/Rationale/) explains the motivation.

LLVM is therefore a meeting place for several areas of study. Language semantics explains what must be preserved. Graph algorithms and data-flow analysis explain how facts are derived. Architecture and operating-system conventions explain the final code and its execution environment. The chapters separate these areas long enough to study their mechanisms, then reconnect them in the integrated case study.

#### Why study LLVM

LLVM offers a concrete way to connect programming-language concepts with executable systems. SSA connects graph theory and data-flow analysis to actual compiler representations. Optimization legality connects language semantics to transformations. Instruction selection and register allocation connect abstract operations to processor constraints.

The material is useful when building a language, reading compiler research, investigating performance or debugging generated code. It also provides a practical setting for studying the cost of an analysis and the evidence needed to evaluate a proposed improvement.

The course does not assume that every reader intends to contribute to LLVM itself. A systems programmer may focus on generated code and ABI boundaries. A language researcher may focus on lowering and semantic preservation. A compiler engineer may follow the full sequence through passes, machine instructions and testing.

#### How the course develops

| Stage | Main focus |
| --- | --- |
| Foundation | Read IR, follow control flow, understand memory and translate simple expressions |
| Independent application | Inspect pipelines, reason about legality, implement a pass and read target output |
| Advanced study | Analyze dominance, poison, aliasing, loops, linking and machine-level behavior |
| Research | Evaluate research claims and design reproducible compiler experiments |

The chapters use small examples so that individual decisions remain visible. Chapter 07 introduces a runnable expression frontend. Chapter 13 develops a pass plugin. Chapter 33 follows a function through several compilation boundaries.

The stage labels describe the intended scope of study. Reading a chapter does not establish a proficiency grade. The separate [track pathway](../../docs/T72-llvm.md) and [proficiency criteria](../../docs/proficiency/T66-T75.md#t72-llvm) describe the expected knowledge.

#### Historical and technical reading

The following sources provide additional context. The explanations above are intended to stand on their own.

- [Chris Lattner, LLVM: An Infrastructure for Multi-Stage Optimization, 2002](https://llvm.org/pubs/2002-12-LattnerMSThesis.html) — the original thesis and its research motivation.
- [Chris Lattner and Vikram Adve, LLVM: A Compilation Framework for Lifelong Program Analysis & Transformation, 2004](https://llvm.org/pubs/2004-01-30-CGO-LLVM.html) — the framework's design and original evaluation.
- [LLVM project overview](https://llvm.org/?m=aboutus) — the project's scope and associated components.
- [LLVM Language Reference](https://llvm.org/docs/LangRef.html) — the precise semantics of current IR.
- [MLIR rationale](https://mlir.llvm.org/docs/Rationale/Rationale/) — the motivation for representing computations at multiple abstraction levels.

Begin with [From source to LLVM IR](#chapter-01) or browse the [textbook index](#reading-index).

#### Analytical synthesis

The history of LLVM is best understood in relation to the problem of retaining useful program information across compilation stages. The common representation permits several forms of analysis, although the benefit of any particular transformation remains subject to semantic and practical constraints.

---

**[← Previous](#reading-index) · [Index](#reading-index) · [Next →](#chapter-01)**

**[Back to volume contents](#volume-contents)**

---

## Chapter 01

**[LLVM · Formal academic edition](#reading-index) / 01 · From source to LLVM IR / Entry 2 of 35**

**[← Previous](#chapter-00) · [Index](#reading-index) · [Next →](#chapter-02)**

---

### 01 · From source to LLVM IR

**Stage** — C, working knowledge  
**Competency** — LLVM IR and SSA

Between source code and machine instructions, a compiler proceeds through representations in which different properties of the program become apparent. Each representation makes certain facts easier to see. Source code makes intent and structure accessible to the programmer. Machine code commits to registers, instruction encodings and a particular processor. LLVM IR occupies a useful position between them.

The central idea is that a compiler can reason about a program more easily when the program's operations, types and control flow are explicit. An expression that looks like one line in C may become several instructions in IR. Those instructions can then be analyzed and transformed before the backend chooses machine instructions.

![Source program through frontend and optimization to target code](../T72-llvm/assets/01-from-source-to-ir-1.png)

The frontend interprets the source language. It resolves names, checks types and translates language constructs into IR. Optimization operates on the resulting representation. The backend maps it to the target machine. Real compiler pipelines may contain many passes, and some decisions depend on the target early in compilation.

#### Reading a function

The relation between source operations and IR values may be seen in the following C function.

```c
int twice_plus_one(int x) {
    return x * 2 + 1;
}
```

For a target with 32-bit C integers, one possible representation is

```llvm
define i32 @twice_plus_one(i32 %x) {
entry:
  %twice = mul i32 %x, 2
  %result = add i32 %twice, 1
  ret i32 %result
}
```

The first line describes the function's interface. The return type is `i32`, a 32-bit integer type. The symbol beginning with `@` names the function. The parameter `%x` is a local value with type `i32`. The label `entry` identifies the first basic block. A basic block is a sequence of instructions entered at its beginning and ending with a terminator such as `ret` or `br`.

The multiplication instruction names its result `%twice`. It reads `%x` and the constant 2. The addition reads that result and the constant 1. Finally, `ret` returns the value named `%result`.

For an input of 4, the sequence is

| Instruction | Values read | Result |
| --- | --- | --- |
| `mul` | 4 and 2 | 8 |
| `add` | 8 and 1 | 9 |
| `ret` | 9 | Function returns 9 |

The names beginning with `%` are not necessarily physical registers. They identify values in the intermediate representation. A backend may combine operations, place a value in a register or remove a value entirely.

#### Why values are assigned once

A source variable may receive successive assignments, whereas each ordinary LLVM instruction result has a single static definition. LLVM's ordinary instruction results follow static single assignment, or SSA. Each named instruction result has one definition. Later instructions can use it, but they cannot redefine it.

Suppose a source expression changes a running total twice. An SSA representation gives each intermediate result a different name.

```llvm
%first = add i32 %initial, 3
%second = add i32 %first, 5
```

The two names make the dependency visible.

![Two additions and their intermediate values](../T72-llvm/assets/01-from-source-to-ir-2.png)

An optimizer can inspect where `%first` is used without first determining which assignment most recently changed a source variable. This is particularly useful when a function contains branches or loops. At a join, LLVM uses a special instruction called phi to represent a value selected according to the incoming control-flow edge. The next chapter develops that mechanism.

SSA applies to values, not to all memory. A program can store to the same memory location many times. LLVM represents such effects using instructions such as `load` and `store`. This distinction matters when an optimization considers moving or removing a memory operation.

#### Types and arithmetic

The type i32 specifies a width of 32 bits, whilst the operation determines whether an interpretation as signed or unsigned is required. The same `i32` type can be interpreted using signed or unsigned operations where the instruction distinguishes them. For example, signed and unsigned comparisons use different predicates.

Unflagged integer addition and multiplication wrap modulo the bit width. This behavior differs from the rules for some source languages. In C, signed integer overflow is undefined behavior. A frontend may communicate appropriate assumptions using flags such as `nsw`. When the signed overflow condition is violated, an instruction with that flag can produce poison. Optimizers may rely on these distinctions, so adding flags without justification can change the meaning of a program.

The example above illustrates the shape of the translation. Actual compiler output may include attributes, target information and different instructions. It may also exploit source-language guarantees. Reading IR requires attention to the surrounding function and its attributes.

#### Inspecting real compiler output

With Clang installed, save the C function as `example.c`. The following command asks Clang to emit textual LLVM IR.

```sh
clang -S -emit-llvm -O0 example.c -o example.ll
```

The `-O0` output often contains stack allocations and loads that reflect source variables. Compare it with

```sh
clang -S -emit-llvm -O2 example.c -o example-optimized.ll
```

The optimized output may express the calculation differently. For example, the compiler may use a shift or another equivalent operation. Exact output depends on the compiler version and target. Read the function body and follow its value dependencies before comparing instruction counts.

The useful habit is to ask what each value means, where it is defined and which operations consume it. Once those relationships are clear, the text becomes a compact account of the computation.

#### The boundary between a value and a location

An SSA value and the memory location from which it may have been read must be distinguished. An SSA value is an input or result in the program's representation. A memory location is part of the program's state. An instruction can read a location and produce a new SSA value, or write a value to a location.

Consider a function that updates an integer through a pointer.

```c
int increment(int *p) {
    int old = *p;
    *p = old + 1;
    return old;
}
```

A simplified representation is

```llvm
define i32 @increment(ptr %p) {
entry:
  %old = load i32, ptr %p
  %new = add i32 %old, 1
  store i32 %new, ptr %p
  ret i32 %old
}
```

The parameter `%p` identifies a pointer value. The load reads an integer from the location it points to. The addition creates a new value. The store changes memory and does not create an ordinary result value. The return still uses `%old`, which represents the value read before the store.

If the memory initially contains 12, the function returns 12 and leaves 13 in memory. This distinction explains why an optimizer cannot simply replace the return with `%new`. The two values differ even though the memory location has changed.

The example assumes that the pointer is valid for the access and that the source operation has defined behavior. Real programs introduce further constraints, including alignment, aliasing and concurrent access. A compiler must respect the applicable rules when it moves or removes memory operations.

#### Why a local variable may appear in memory

A frontend can represent a mutable source variable using a stack allocation.

```llvm
define i32 @local_total(i32 %x) {
entry:
  %slot = alloca i32
  store i32 %x, ptr %slot
  %current = load i32, ptr %slot
  %next = add i32 %current, 3
  store i32 %next, ptr %slot
  %final = load i32, ptr %slot
  ret i32 %final
}
```

The pointer `%slot` has one definition even though the memory it identifies receives two stores. Each load has its own result. SSA therefore remains intact while the memory state changes.

For this simple function the storage is unnecessary. A promotion pass can replace the memory operations with SSA values when the allocation and its uses satisfy the pass's requirements. The result can be written as

```llvm
define i32 @local_total(i32 %x) {
entry:
  %next = add i32 %x, 3
  ret i32 %next
}
```

This example connects source-level mutability to the value-oriented representation. It also explains why unoptimized frontend output may look more complicated than a hand-written IR function.

#### Reading a larger instruction

An instruction generally combines an operation, operands and type information. In

```llvm
%wide = sext i32 %small to i64
```

`sext` extends a signed integer to a wider type by copying its sign bit. If `%small` represents -1, the wider result also represents -1. The related `zext` instruction fills the new high bits with zeros. For the same 32-bit pattern, zero extension to 64 bits produces 4294967295.

The difference is visible even though both instructions produce an `i64`. Types alone do not tell the reader which conversion occurred. The operation carries part of the meaning.

#### Reading a compilation pipeline

The textual `.ll` form and binary bitcode represent LLVM IR. A frontend may emit either form. Tools can parse textual IR, serialize bitcode and inspect it again. These representations support analysis and optimization without requiring the original source syntax.

A target can still matter before final code generation. Data layout and target information affect details such as pointer sizes and alignment. When comparing output from two builds, record the compiler version, target and optimization flags. Otherwise a difference in IR may reflect a changed environment rather than a changed source program.

The most useful first reading of a function follows its data dependencies. Start at the return, find the definition of each value it uses, and continue backward. Then inspect memory effects and branches. This approach separates the computation's essential dependencies from incidental names chosen by the frontend.

#### Further reference

The [LLVM Language Reference](https://llvm.org/docs/LangRef.html) defines instruction semantics and types. The explanation above provides the foundation needed for this chapter without requiring a visit to that reference.

#### Analytical synthesis

The distinction between an SSA value and the location in which a program may store it accounts for much of the apparent economy of IR. Following the definitions and uses of a value reveals its computational dependencies, whilst memory effects require a separate examination.

---

**[← Previous](#chapter-00) · [Index](#reading-index) · [Next →](#chapter-02)**

**[Back to volume contents](#volume-contents)**

---

## Chapter 02

**[LLVM · Formal academic edition](#reading-index) / 02 · Control flow and phi / Entry 3 of 35**

**[← Previous](#chapter-01) · [Index](#reading-index) · [Next →](#chapter-03)**

---

### 02 · Control flow and phi

**Stage** — C, working knowledge  
**Competency** — LLVM IR and SSA  
**Previous chapter** — [From source to IR](#chapter-01)

The passage of control through a function is readily described as a sequence until a conditional or a loop introduces alternative paths. A loop, in particular, introduces a path that returns to an earlier part of the function. LLVM represents both using basic blocks and explicit transfers of control.

A basic block contains instructions that execute in order when control enters the block. Its final instruction determines what happens next. A return ends the function. A branch transfers control to another block. The blocks and their possible transfers form a control-flow graph.

#### From an expression to a graph

A function returning the larger of two signed integers affords a simple illustration of the passage from an expression to a control-flow graph.

```c
int larger(int a, int b) {
    if (a > b)
        return a;
    return b;
}
```

One representation uses separate returns. Another joins the paths and returns a selected value.

```llvm
define i32 @larger(i32 %a, i32 %b) {
entry:
  %cond = icmp sgt i32 %a, %b
  br i1 %cond, label %left, label %right
left:
  br label %join
right:
  br label %join
join:
  %value = phi i32 [ %a, %left ], [ %b, %right ]
  ret i32 %value
}
```

The `icmp` instruction compares integers. The predicate `sgt` means signed greater than. The result is an `i1`, which can be used as the condition of a branch. The branch names two destinations, with the true destination first.

![Conditional control flow and the join block](../T72-llvm/assets/02-control-flow-and-phi-1.png)

The arrows represent possible transfers, not simultaneous execution. For one invocation, control takes one branch. The join is reachable from either predecessor.

#### The meaning of phi

The phi instruction selects its value according to the edge by which control enters the block. The pair `[ %a, %left ]` associates the value `%a` with the incoming edge from `left`. The second pair associates `%b` with the edge from `right`.

With inputs 9 and 3, the comparison is true. Control passes through `left` and reaches `join`. The phi selects 9. With inputs 2 and 6, control passes through `right` and the phi selects 6. With equal inputs the comparison is false, and selecting the second value produces the same numeric result.

A phi is not a second comparison. It records the relationship between a value and the path that supplied it. This distinction becomes essential when different branches perform different computations.

```llvm
define i32 @adjust(i1 %increase, i32 %x) {
entry:
  br i1 %increase, label %up, label %down
up:
  %plus = add i32 %x, 1
  br label %join
down:
  %minus = sub i32 %x, 1
  br label %join
join:
  %result = phi i32 [ %plus, %up ], [ %minus, %down ]
  ret i32 %result
}
```

For `x = 10` and a true condition, `%plus` is 11 and the function returns 11. The subtraction block is not executed. For a false condition, `%minus` is 9. The phi receives that value from `down`.

The values `%plus` and `%minus` exist in different parts of the graph. A normal instruction in the join cannot simply use either one on every path. Phi operands are associated with incoming edges, where the corresponding value must be available.

#### Values across loop iterations

The value supplied to a loop header upon first entry may differ from that supplied by the preceding iteration.

```llvm
define i32 @sum_to_n(i32 %n) {
entry:
  br label %test
test:
  %i = phi i32 [ 0, %entry ], [ %next, %body ]
  %sum = phi i32 [ 0, %entry ], [ %updated, %body ]
  %more = icmp slt i32 %i, %n
  br i1 %more, label %body, label %exit
body:
  %updated = add i32 %sum, %i
  %next = add i32 %i, 1
  br label %test
exit:
  ret i32 %sum
}
```

This function sums integers from zero up to, but excluding, a positive `n`. For nonpositive `n`, the initial comparison is false and the function returns zero. Arithmetic uses the fixed-width integer semantics described in the previous chapter.

For `n = 3`, the first entry into `test` comes from `entry`, so both phi instructions select zero. The body computes an updated sum of 0 and a next index of 1. The next visit selects these incoming values from `body`.

| Visit to test | Incoming block | Index | Sum | Continue |
| --- | --- | ---: | ---: | --- |
| First | entry | 0 | 0 | yes |
| Second | body | 1 | 0 | yes |
| Third | body | 2 | 1 | yes |
| Fourth | body | 3 | 3 | no |

The function returns 3. Each named result still has one definition in the written IR. The instruction in the loop may execute repeatedly, producing a value for each dynamic iteration. SSA describes the structure of definitions in the program.

#### Reading larger graphs

When a function becomes complicated, begin with the terminators. List the successors of each block and identify the predecessors of each join. Then inspect phi instructions and match their incoming values to those predecessors. Finally, follow ordinary value dependencies within each block.

LLVM places phi instructions at the beginning of a block, before non-phi instructions. Their incoming entries must match the predecessor edges. A value defined only on one branch cannot be used as though it were available on all branches.

A compiler may replace a branch and phi with a `select` instruction when the transformation is legal. A select chooses between already available values using a condition. It does not provide general control flow for computations with side effects. Understanding that distinction helps explain why apparently similar source expressions can produce different IR shapes.

#### How a frontend represents a changing variable

Consider a running total that starts at zero and changes on each loop iteration. A source-level variable can be assigned repeatedly. In SSA, the value entering an iteration and the value produced by that iteration have different definitions.

The loop from earlier contains two phi instructions. One tracks the index and the other tracks the accumulated sum. Both select initial values on the edge from `entry`. Both select values produced by `body` on the back edge.

![Loop header, body and exit control flow](../T72-llvm/assets/02-control-flow-and-phi-2.png)

The back edge explains why a phi can refer to a name whose definition appears later in the textual listing. The value must be available on that incoming edge. Textual order across blocks does not by itself determine execution order.

For a loop with several exits, the same principle applies. A value computed on one exit path may be unavailable on another. The compiler can introduce a join with a phi or keep separate return blocks. Both forms can represent the same source-level behavior.

#### A conditional with side effects

A branch can protect an operation that is valid only under a condition. Imagine a function that divides by a supplied integer only when that integer is nonzero.

```llvm
define i32 @safe_divide(i32 %x, i32 %denom) {
entry:
  %ok = icmp ne i32 %denom, 0
  br i1 %ok, label %divide, label %fallback
divide:
  %quotient = sdiv i32 %x, %denom
  br label %join
fallback:
  br label %join
join:
  %result = phi i32 [ %quotient, %divide ], [ 0, %fallback ]
  ret i32 %result
}
```

This example also requires the signed division not to overflow, which occurs for the minimum signed value divided by -1. The zero check alone does not establish that condition. The example illustrates a control dependency, and the caller must satisfy the additional division precondition.

Moving the division above the branch would make it execute even when the denominator is zero. LLVM signed division by zero has undefined behavior. A transformation that introduces this behavior on a previously defined path is invalid.

A `select` can choose between values that are already available. It cannot make an earlier division conditional. This is why replacing a branch with a select requires more reasoning than observing that the final values look similar.

#### Dominance and the shape of a graph

A block dominates another when every path from the entry to the latter passes through the former. The entry dominates every reachable block. A block on only one side of a diamond generally does not dominate the join.

This relationship lets a compiler determine whether an ordinary value is available at a use. Within one block, instruction order also matters. Across blocks, a definition must dominate the use. Phi operands are checked on their incoming edges.

Consider a function where the entry computes a common value before branching. Both branches can use that value because every path to either branch passes through the definition. If the computation moves into only one branch, the other branch can no longer use it directly. The graph has changed the availability of the value.

#### From the graph back to the source

Source-level structure and IR structure do not have a one-to-one relationship. An early return can remove the need for a join. A loop may be represented using several blocks for testing, updating and exiting. An optimization may combine blocks or duplicate a small computation.

The stable way to read these forms is to trace control transfers and value dependencies. The source syntax can help explain intent, but the IR itself determines which instructions execute and which values reach a return.

#### Further reference

The [LLVM Language Reference](https://llvm.org/docs/LangRef.html#phi-instruction) specifies phi semantics. The chapter contains the concepts needed to follow the examples independently.

#### Analytical synthesis

A phi instruction records the value associated with each incoming edge of a block. The graph, rather than the order in which blocks happen to be printed, determines which of these values is selected upon entry.

---

**[← Previous](#chapter-01) · [Index](#reading-index) · [Next →](#chapter-03)**

**[Back to volume contents](#volume-contents)**

---

## Chapter 03

**[LLVM · Formal academic edition](#reading-index) / 03 · Checking and transforming IR / Entry 4 of 35**

**[← Previous](#chapter-02) · [Index](#reading-index) · [Next →](#chapter-04)**

---

### 03 · Checking and transforming IR

**Stage** — C, working knowledge  
**Competencies** — Testing and debugging, optimization passes  
**Previous chapters** — [Source to IR](#chapter-01) and [Control flow](#chapter-02)

A transformation of a program alters its representation, and may thereby expose questions which no inspection of its surface form can settle. Sometimes it removes an operation, sometimes it rearranges control flow, and sometimes it introduces a new computation to make later work easier. Each change creates two questions. Is the resulting IR well formed? Does it preserve the behavior required by the original program?

LLVM's verifier helps answer the first question. Establishing the second requires reasoning about instruction semantics and the program's intended behavior. The distinction is central to understanding optimizer bugs.

#### Well-formed programs

The rules of LLVM IR concern types, the structure of control flow and the availability of values at their uses. Every basic block must end with a terminator. An instruction that adds two integers must use compatible types. A value defined in one block must be available wherever an ordinary instruction uses it.

Consider this invalid function.

```llvm
define i32 @broken(i1 %flag) {
entry:
  br i1 %flag, label %yes, label %no
yes:
  %x = add i32 2, 3
  br label %done
no:
  br label %done
done:
  ret i32 %x
}
```

The value `%x` is defined in `yes`. The block `done` can also be reached through `no`. Along that path, control never passes through the definition of `%x`.

![Invalid definition on one path to a join](../T72-llvm/assets/03-checking-and-transforming-ir-1.png)

A definition dominates a use when every path from the function entry to the use passes through the definition. The definition in `yes` does not dominate the return in `done`. LLVM therefore rejects the function.

This rule is about the structure of the control-flow graph. Even if a programmer believes that a particular input will always take the yes branch, the function still contains a path on which the value is unavailable.

#### Repairing the merge

Suppose the intended function returns 5 when the flag is true and 0 otherwise. A phi instruction can express this behavior.

```llvm
define i32 @repaired(i1 %flag) {
entry:
  br i1 %flag, label %yes, label %no
yes:
  %x = add i32 2, 3
  br label %done
no:
  br label %done
done:
  %result = phi i32 [ %x, %yes ], [ 0, %no ]
  ret i32 %result
}
```

The incoming value `%x` is available on the edge from `yes` to `done`. The constant zero is available on the edge from `no`. The return uses `%result`, which is defined in the block containing the return.

Phi operands are treated as uses on their corresponding incoming edges. This is why a value from one predecessor can be an incoming operand even though it does not dominate the entire join block.

The repair is structurally valid, but the choice of zero comes from the specification we supplied. If the intended result on the no path were 7, this function would still pass structural verification while computing the wrong result.

#### Checking with LLVM

Save the repaired function in `example.ll`. With a compatible LLVM installation, assemble and verify it using

```sh
llvm-as example.ll -o example.bc
opt -passes=verify -disable-output example.bc
```

The assembler may detect invalid IR before the second command runs. A successful command normally produces no diagnostic. Tool names and options can vary with the installed LLVM version.

A type error is another way to see the verifier's role. In an instruction such as `add i32 %x, 1`, the operands must have the declared type. Passing an `i64` value where an `i32` is expected requires an explicit conversion with the appropriate semantics. The compiler cannot infer whether truncation, sign extension or zero extension was intended.

#### A small optimization

Consider this function.

```llvm
define i32 @identity_chain(i32 %x) {
entry:
  %a = add i32 %x, 0
  %b = mul i32 %a, 1
  ret i32 %b
}
```

Adding zero and multiplying by one preserve an ordinary integer value. The optimizer can replace the uses of `%b` with `%x` and remove the two instructions.

```llvm
define i32 @identity_chain(i32 %x) {
entry:
  ret i32 %x
}
```

The transformation reduces the number of instructions and leaves the result unchanged for ordinary values. LLVM's full semantics also include poison and other special cases. A general optimization must respect the applicable rules for those values and any instruction flags.

![Transformation and verification stages](../T72-llvm/assets/03-checking-and-transforming-ir-2.png)

To inspect a standard optimization pipeline, save the original function and run

```sh
opt -S -passes=instcombine example.ll -o optimized.ll
```

Instruction combining can simplify this kind of expression. Inspect the output and compare the returned value with the original data dependencies. Exact output can vary across LLVM versions.

#### Why correctness needs more than a verifier

The structural validity of a replacement leaves open the question whether it preserves the behaviour of the original computation. For nonnegative signed integers the results agree. For a negative odd integer they can differ. Signed division rounds toward zero, while an arithmetic right shift preserves the sign bit and effectively rounds downward.

For example, signed division of -3 by 2 gives -1. Arithmetic right shift of the two's-complement representation of -3 by one gives -2. Both instructions can appear in well-formed IR. The proposed replacement needs an additional condition or a correction for negative inputs.

This small example illustrates why a transformation's preconditions matter. Structural checks can catch malformed output. Behavioral tests can reveal counterexamples. A correctness argument explains why the transformation is valid throughout the permitted input space.

#### Reading diagnostics

When a verifier reports a dominance error, locate the definition and each use of the named value. Draw the incoming paths to the use. When it reports a phi problem, compare the incoming entries with the block's predecessors. For type errors, trace the declared types of the operands and any conversions.

These steps establish a practical method for investigating broken IR. Start with the smallest function that exhibits the issue, preserve the relevant control flow and inspect the result after each transformation. Once the structure is valid, compare behavior against the intended specification.

#### The difference between a proof and a test

A test compares behaviour on selected executions with an expected result, and its evidential scope is consequently limited. Tests are especially useful when a transformation has a small counterexample. They can demonstrate that a transformation is wrong. A passing set of tests generally cannot establish that it is correct for every possible input.

For a 32-bit input, even one integer parameter admits more than four billion bit patterns. A test suite that examines a few hundred values covers a tiny portion of that space. The situation becomes more complex when memory and control flow are involved.

A correctness argument focuses on the semantic relationship between the original and transformed programs. For the identity chain above, the argument follows from the arithmetic rules for unflagged integer operations. For a more complicated transformation, the argument may require facts about a branch condition, a range of values or whether two pointers can refer to the same memory.

The practical workflow combines these methods. The verifier checks structural invariants. Tests look for concrete behavioral differences. Analysis establishes the conditions under which a transformation is legal.

#### Memory and ordering

Consider two stores through pointers.

```llvm
define i32 @observe(ptr %p, ptr %q) {
entry:
  store i32 1, ptr %p
  store i32 2, ptr %q
  %value = load i32, ptr %p
  ret i32 %value
}
```

Assume both pointers are valid and consider two cases. If they refer to distinct, nonoverlapping locations, the function returns 1. If they refer to the same location, the second store changes the value that the load reads, and the function returns 2.

An optimization that replaces the load with the constant 1 would be wrong for the second case. The IR would remain well formed. Its types and control flow would be valid. The error would come from an unjustified assumption about aliasing.

An analysis can sometimes establish that the locations do not overlap. A frontend can also provide appropriate information when source-language rules justify it. Such information must accurately describe the program. Incorrect assumptions can make otherwise sound optimizations produce unexpected results.

This example illustrates why memory transformations require reasoning beyond the value dependencies visible in SSA. The order of memory operations can matter even when the operations have no ordinary SSA dependency on one another.

#### Reading a transformation as a change in dependencies

A transformation often becomes easier to understand when the original and replacement are considered together.

```llvm
; Before
%a = add i32 %x, 0
%b = mul i32 %a, 1

; After
; Uses of %b can refer to %x.
```

The original computation creates a chain from `%x` to `%a` to `%b`. Removing the chain requires updating every use of the removed values. Leaving a use behind would create an invalid reference.

The operation is straightforward because both instructions are pure arithmetic in this example. An instruction that writes memory cannot be removed merely because its result is unused. Its effect may be observable elsewhere.

A pass also needs to maintain the structural information that other passes rely on. When a transformation changes control flow, previously computed information about dominance or loops may become invalid. LLVM's pass infrastructure provides ways to report which analyses remain valid.

#### Understanding the scope of a diagnostic

A diagnostic describes a particular failure in the input the tool examined. A parser may reject a malformed instruction before the verifier can inspect the function. A verifier may accept an instruction's syntax and later reject its relationship to other instructions.

For example, the invalid function at the beginning of this chapter uses a value on a path where its definition is unavailable. The syntax of the return is recognizable. The problem becomes apparent when the function's control-flow graph and value definitions are considered together.

When investigating an optimization failure, preserve the original input and the transformed output. Compare the smallest relevant functions and record the tool version and pass pipeline. A change in the pipeline can expose or conceal a bug by changing the representation supplied to a later pass.

This record makes a failure easier to reproduce and helps distinguish a malformed transformation from an incorrect assumption about source behavior. It also provides the context needed to explain the issue to another compiler developer.

#### Further reference

The [LLVM Language Reference](https://llvm.org/docs/LangRef.html) and [New Pass Manager documentation](https://llvm.org/docs/NewPassManager.html) provide formal details and implementation guidance.

#### Analytical synthesis

Structural verification and semantic justification answer different questions. A well-formed replacement may still alter the behaviour of a defined execution, so that the proposed transformation requires an argument in addition to a successful verifier run.

---

**[← Previous](#chapter-02) · [Index](#reading-index) · [Next →](#chapter-04)**

**[Back to volume contents](#volume-contents)**

---

## Chapter 04

**[LLVM · Formal academic edition](#reading-index) / 04 · Types and data layout / Entry 5 of 35**

**[← Previous](#chapter-03) · [Index](#reading-index) · [Next →](#chapter-05)**

---

### 04 · Types and data layout

**Stage** — C · Foundation

The representation of a source value must be settled before the operations upon it can be interpreted. LLVM provides types for describing values and operations, while a target data layout describes how those values occupy memory. This distinction explains why an arithmetic instruction can be portable even when the address of a structure field is target dependent.

#### Bits and interpretation

The type iN denotes an integer of N bits, without itself specifying a signed or unsigned interpretation. The type does not specify whether those bits represent a signed or unsigned number. For example, `i8 255` and `i8 -1` denote the same eight bits. An unsigned comparison interprets them as 255, whereas a signed comparison interprets them as −1.

```llvm
define i1 @negative(i8 %x) {
entry:
  %result = icmp slt i8 %x, 0
  ret i1 %result
}

define i16 @signed_widen(i8 %x) {
entry:
  %result = sext i8 %x to i16
  ret i16 %result
}

define i16 @unsigned_widen(i8 %x) {
entry:
  %result = zext i8 %x to i16
  ret i16 %result
}
```

For the input byte FF in hexadecimal, sign extension produces FFFF and zero extension produces 00FF. Truncation removes high bits. A frontend must choose conversions according to its source language, including its rules for integer promotion. Ordinary integer addition wraps modulo 2^N. Flags such as `nsw` and `nuw` introduce additional conditions whose violation produces poison. Chapter 18 develops the consequences.

Floating-point types carry a format, such as `float` or `double`. Floating-point operations have their own rules for rounding, NaNs and signed zero. Replacing a floating-point expression with an algebraically equivalent real-number expression can change its result. Fast-math flags grant particular permissions and should reflect the language's numerical contract.

#### Values and storage

Arrays contain a fixed number of elements of one type. Structures contain an ordered sequence of fields. A pointer in modern LLVM IR is generally written `ptr`, optionally with an address space. A load states the type of the value read from memory. The pointer alone does not tell the reader whether the bytes hold an integer, a float or part of a larger object.

```llvm
%Record = type { i8, i32, i16 }
@sample = global %Record { i8 1, i32 42, i16 7 }
```

The initializer describes field values. It does not specify that the fields occupy exactly seven consecutive bytes. Alignment requirements may leave gaps. The target data layout determines these requirements and the allocation size used when placing consecutive objects in an array.

#### Deriving a layout

Suppose that the target aligns i8 to one byte, i16 to two and i32 to four, and that the structure has four-byte alignment. Start at offset zero. Place each field at the first offset satisfying its alignment. After the last field, round the total size up to the structure alignment.

| Region | Byte offsets | Explanation |
| --- | --- | --- |
| First field | 0 | One byte |
| Padding | 1–3 | Align the next field to four |
| Second field | 4–7 | Four bytes |
| Third field | 8–9 | Already aligned to two |
| Tail padding | 10–11 | Round size to twelve |

An array of these records has a stride of twelve bytes under these assumptions. The second record's i32 is at offset 12 + 4 = 16. Using the sum of field sizes would yield the wrong address. Tail padding matters even when the final field of an individual record has already been accessed.

A packed structure, written `<{ i8, i32, i16 }>`, suppresses the ordinary padding between these fields. Its i32 begins at offset one. This can make a load less efficiently implemented on some targets and requires care with alignment claims. The alignment attached to a load is a promise about the actual address.

#### Consulting LLVM

In LLVM's C++ API, a module's `DataLayout` can answer questions about allocation sizes and field offsets. A frontend should obtain the layout from its target machine and attach it to the module before making target-dependent decisions.

```cpp
const llvm::DataLayout &DL = M.getDataLayout();
const llvm::StructLayout *SL = DL.getStructLayout(RecordTy);
uint64_t offset = SL->getElementOffset(1);
llvm::TypeSize stride = DL.getTypeAllocSize(RecordTy);
```

This fragment assumes an existing module and a sized structure type. The allocation size is represented by TypeSize, which can also represent scalable sizes. Code that needs a plain integer must establish that the size is fixed. Pointer widths can vary by address space, so even a seemingly harmless assumption that every pointer is eight bytes can be wrong.

#### Why the layout belongs to the target

Hard-coded field offsets already embody a choice of representation, even when a module is inspected without execution. Retargeting such a module requires revisiting those choices. Prefer typed address calculations where possible and use the target's layout API where concrete sizes are necessary. Chapter 05 connects these rules to the instructions that calculate and access addresses.


#### Reading a data-layout string

A module's data-layout string encodes target representation choices. Consider this deliberately small illustrative layout.

```llvm
target datalayout = "e-p:64:64-i32:32-i64:64"
%Record = type { i8, i32, i64 }
```

The initial e denotes little endian. The p entry describes a 64-bit pointer with 64-bit ABI alignment in the default address space. The integer entries give ABI alignment in bits. Real target layouts contain more entries and should be obtained from the target machine.

With one-byte alignment for i8 and the indicated integer alignments, the fields begin at offsets 0, 4 and 8. The structure occupies 16 bytes when its alignment is eight bytes. A second element in an array begins 16 bytes after the first. These offsets follow the stated layout assumptions.

Endianness affects how a multi-byte integer is represented in memory. For example, the i32 bit pattern 0x01020304 has bytes 04 03 02 01 in increasing address order on a little-endian target. Its arithmetic value remains 0x01020304 when loaded with the corresponding type. Interpreting individual bytes requires the target's byte order.

A frontend must keep the source language's layout rules consistent with the selected ABI. LLVM's layout API computes the IR type's layout. It cannot determine which source-language fields should have been included in that type.

#### Analytical synthesis

The width of an IR type does not by itself determine its allocation size, alignment or the offsets of aggregate fields. These questions belong to the target data layout, which must accompany any argument that depends upon the arrangement of storage.

---

**[← Previous](#chapter-03) · [Index](#reading-index) · [Next →](#chapter-05)**

**[Back to volume contents](#volume-contents)**

---

## Chapter 05

**[LLVM · Formal academic edition](#reading-index) / 05 · Addressing and memory / Entry 6 of 35**

**[← Previous](#chapter-04) · [Index](#reading-index) · [Next →](#chapter-06)**

---

### 05 · Addressing and memory

**Stage** — C · Foundation

An SSA value retains its identity, whilst the contents of a memory location may undergo repeated alteration. LLVM makes this distinction visible through separate instructions for calculating an address, reading it and writing it. Understanding that separation is essential when reading optimized code or implementing a frontend.

#### Address calculation

The getelementptr instruction, commonly abbreviated GEP, calculates a pointer from a base and a sequence of indices. It does not read memory. Its source element type tells LLVM how to interpret the indices.

```llvm
define i32 @element(ptr %base, i64 %index) {
entry:
  %address = getelementptr i32, ptr %base, i64 %index
  %value = load i32, ptr %address, align 4
  ret i32 %value
}
```

Assume the base points to the first element of an array, the index is valid and the address is four-byte aligned. On a target with a four-byte allocation size for i32, index 2 advances eight bytes. The load reads the four bytes at that address. The alignment is justified by the assumptions, not by GEP itself.

For structures, the first index steps through objects of the source type and the next index selects a field. Structure field indices must be constant integers. Array indices can be computed at run time.

```llvm
%Record = type { i8, i32 }

define i32 @field(ptr %records, i64 %index) {
entry:
  %p = getelementptr %Record, ptr %records, i64 %index, i32 1
  %v = load i32, ptr %p, align 4
  ret i32 %v
}
```

Under the layout from chapter 04, each record occupies eight bytes and the second field begins at offset four. The calculated address is the base plus index × 8 + 4. If the first index were zero, the expression would select a field of the first record. The initial index is needed because the base is a pointer to a record.

#### Bounds and promises

An ordinary GEP may calculate an address outside the object, without thereby making an eventual load valid. That does not make an eventual load valid. An `inbounds` GEP imposes additional constraints on the pointer calculation and can produce poison when those constraints are violated. A pointer one past an array may be useful as an iteration sentinel, but it cannot be dereferenced as an element.

A frontend translating a checked array access can branch on the index before loading. If indices are signed, checking only that the index is less than the length admits negative values. An unsigned comparison can implement both bounds checks when the length and index representations satisfy the intended range assumptions.

#### Reading and writing

A store changes memory and produces no SSA result. Consider two loads separated by a store.

```llvm
define i32 @difference(ptr %p, ptr %q) {
entry:
  %before = load i32, ptr %p, align 4
  store i32 9, ptr %q, align 4
  %after = load i32, ptr %p, align 4
  %delta = sub i32 %after, %before
  ret i32 %delta
}
```

If p and q refer to the same valid i32 object, the second load reads 9. If their accessed byte ranges are disjoint, the second load reads the same value as the first, assuming no other relevant changes. The distinction is called aliasing. Distinct pointer names do not establish disjointness. A compiler needs evidence about the underlying objects and access sizes before eliminating the second load.

The example uses ordinary memory accesses. Concurrent access has additional language and LLVM rules. Atomic instructions carry an ordering that constrains interactions with other atomic operations. Volatile accesses preserve certain observable accesses and are useful for cases such as some device interfaces. Volatile does not by itself provide interthread synchronization.

#### Local variables and promotion

A frontend may represent a mutable local by means of an allocation in the entry block.

```llvm
define i32 @increment(i32 %x) {
entry:
  %slot = alloca i32, align 4
  store i32 %x, ptr %slot, align 4
  %old = load i32, ptr %slot, align 4
  %next = add i32 %old, 1
  store i32 %next, ptr %slot, align 4
  %result = load i32, ptr %slot, align 4
  ret i32 %result
}
```

The slot has storage for an i32 during the function invocation. When its address does not escape and its uses satisfy the promotion pass's requirements, LLVM can replace the loads and stores with SSA values. Here the result can be represented by a single addition. If the address is passed to a function that may retain or modify it, promotion becomes a different problem.

The distinction matters for language implementation. A mutable source variable does not require a mutable machine location throughout execution. Its storage may disappear after optimization. A source-level address that can be observed, on the other hand, introduces constraints that a compiler must preserve.

#### Inspecting a transformation

Save the preceding function in `increment.ll` and use a compatible LLVM installation.

```sh
opt -passes='mem2reg' -S increment.ll -o promoted.ll
```

Inspect `promoted.ll` for the disappearance of the slot and its accesses. Promotion constructs SSA values where control flow requires them. Chapter 17 explains how dominance and merge points determine those values.

#### Analytical synthesis

An address calculation establishes where an access would occur, without performing the access itself. The validity of a load or store depends upon the object and the applicable promises, matters which an address calculation alone cannot determine.

---

**[← Previous](#chapter-04) · [Index](#reading-index) · [Next →](#chapter-06)**

**[Back to volume contents](#volume-contents)**

---

## Chapter 06

**[LLVM · Formal academic edition](#reading-index) / 06 · Modules and function interfaces / Entry 7 of 35**

**[← Previous](#chapter-05) · [Index](#reading-index) · [Next →](#chapter-07)**

---

### 06 · Modules and function interfaces

**Stage** — C · Foundation

The organization of a program commonly extends beyond the body of any one function. Functions call one another, refer to global objects and cross boundaries between separately compiled files. LLVM modules organize these relationships and carry information needed to generate compatible code.

#### Definitions and declarations

A module contains functions and global variables, for which the distinction between a definition and a declaration is fundamental. A definition supplies a body or initializer. A declaration describes something whose definition is supplied elsewhere.

```llvm
declare i32 @external_count(ptr)

define i32 @count_plus_one(ptr %p) {
entry:
  %count = call i32 @external_count(ptr %p)
  %result = add i32 %count, 1
  ret i32 %result
}
```

The declaration establishes the type used at the call site. The eventual linked program must resolve the symbol to a compatible implementation when it is needed. LLVM can verify the local structure of the module without proving that an external library actually implements the declared interface.

A global variable differs from a local SSA value because it denotes storage. Its initializer supplies initial contents. A global marked `constant` carries a promise that its contents will not be modified under the relevant semantics. An ordinary `global` can be writable.

#### Linkage and visibility

Linkage determines the manner in which definitions participate in linking. An `internal` function is local to its module. An externally linked definition can be referenced from other modules. Some linkage kinds permit multiple definitions or allow a definition to be discarded under specific conditions. These distinctions influence whether the optimizer can assume it knows the implementation of a call.

Visibility is a related object-format concept that affects how symbols are exposed across dynamic linking boundaries. Its meaning depends on the target and platform. A function's presence in the IR does not automatically imply that it will be exported by a shared library.

Suppose one module defines an internal helper and a public entry point. The helper's body may be inlined or removed if no remaining use requires it. If a symbol can be replaced through the platform's linking rules, assumptions about its implementation need additional justification.

#### Function signatures and calling conventions

The IR signature describes the types of the parameters and result, whilst the calling convention governs cooperation between caller and callee. The calling convention specifies how caller and callee cooperate at the machine boundary. On a real target, this includes register and stack use, preserved registers and rules for returning values.

```llvm
define i32 @combine(i32 %a, i32 %b) {
entry:
  %sum = add i32 %a, %b
  ret i32 %sum
}
```

The addition is simple, but its machine implementation depends on the target. A platform ABI may pass the arguments in particular registers and return the result in a designated register. A different ABI may choose different registers. The target triple alone is not a replacement for checking the calling convention and relevant parameter attributes.

An aggregate result can require special handling. Frontends may lower a source-level structure return into a pointer parameter with an `sret` attribute, following platform ABI rules. Interoperability therefore requires compatible lowering on both sides of a call, including attributes where applicable.

#### Attributes as promises

Attributes communicate properties upon which an optimizer may rely. A function with a restrictive memory-effects attribute permits reasoning about which memory it can read or write. An attribute that promises a function returns constrains assumptions about control flow. Such promises must be justified by the implementation and the precise LLVM semantics.

For example, incorrectly marking a function as having no memory effects can allow an optimizer to remove a call whose result is unused even though the function writes to a file. Verifier success does not establish that the promise is true. The frontend or transformation that adds the attribute is responsible for its validity.

#### From modules to a program

An LLVM module can be serialized as bitcode or emitted as a target object. Object files contain sections, symbols and relocation records. A linker combines compatible objects, resolves references and applies or preserves relocations as appropriate for the output.

A small C example makes the boundary concrete.

```c
/* helper.c */
int twice(int x) { return x * 2; }
```

```c
/* main.c */
extern int twice(int);
int main(void) { return twice(3) == 6 ? 0 : 1; }
```

With a compatible Clang toolchain, compile the files separately and then link them.

```sh
clang -c helper.c -o helper.o
clang -c main.c -o main.o
clang main.o helper.o -o demo
./demo
```

The declaration lets main.c compile before the body of twice is available. The linker supplies the connection. A missing helper object typically produces an unresolved-symbol error. A mismatched declaration can be more dangerous because symbol resolution alone does not establish ABI compatibility.

Link-time optimization can preserve IR until a later stage, giving the optimizer visibility across translation units. This changes when some optimization decisions occur. The external interface must still obey the program's linking and ABI contracts.

#### Analytical synthesis

A declaration supplies the information required to refer to a definition, whilst linkage determines how definitions participate in the completed program. A compatible function signature is necessary at a call boundary, where the calling convention also governs the transfer of arguments and results.

---

**[← Previous](#chapter-05) · [Index](#reading-index) · [Next →](#chapter-07)**

**[Back to volume contents](#volume-contents)**

---

## Chapter 07

**[LLVM · Formal academic edition](#reading-index) / 07 · From tokens to a frontend / Entry 8 of 35**

**[← Previous](#chapter-06) · [Index](#reading-index) · [Next →](#chapter-08)**

---

### 07 · From tokens to a frontend

**Stage** — C · Foundation

The frontend determines the interpretation of source constructs before presenting their operations to LLVM. LLVM knows how to add two integer values. It does not know whether a name in the source language refers to a local variable, whether multiplication binds more tightly than addition, or what should happen when a program divides by zero. Those decisions belong to the language implementation.

The [runnable expression compiler](../T72-llvm/examples/expression.py) follows a small example all the way from text to LLVM IR. Its language accepts decimal integers, the parameters x and y, parentheses, unary minus and the operators +, − and *. Arithmetic wraps modulo 2^64. This intentionally small contract lets us examine the boundaries between the frontend's stages.

#### Lexical analysis

Lexical analysis groups characters into tokens, preserving the information needed to relate each token to the source. For the text `x + 3 * y`, the token stream contains a name, a plus sign, an integer, a star, another name and an end marker. Each token also carries the position at which it began.

| Text | Kind | Zero-based position |
| --- | --- | ---: |
| x | name | 0 |
| + | + | 2 |
| 3 | int | 4 |
| * | * | 6 |
| y | name | 8 |
| end of input | end | 9 |

Whitespace separates tokens but is otherwise ignored in this language. The lexer matches at the current position, so it cannot silently skip an unrecognized character. For example, `x @ y` stops at the at sign. The reported column is one-based for the reader.

A token is already more useful than a raw string. The parser can distinguish the name `x` from the integer `3` without repeating character-level decisions. The example stores the original spelling too, which makes diagnostics easier.

#### Parsing and precedence

The parser constructs a tree in which the precedence of the operators determines the relation among the subexpressions. Multiplication has higher precedence than addition, so the right child of the addition is a multiplication.

![Expression tree for x plus three times y](../T72-llvm/assets/07-frontend-pipeline-1.png)

The example uses precedence climbing. Each binary operator has a numeric precedence. A call to `expression(minimum)` reads an initial operand and then consumes operators whose precedence is at least the minimum. When it parses the right operand, it raises the minimum by one. This makes operators of the same precedence associate to the left.

For `x - y - 1`, the first subtraction parses its right operand with a minimum above subtraction's precedence. That recursive call reads y and stops before the second minus. The outer call builds x − y, then consumes the next minus and builds (x − y) − 1. Parentheses explicitly start a new expression and require a matching closing parenthesis.

Unary minus uses a still higher minimum. Thus `-x * y` groups as `(-x) * y`. These choices are language rules implemented by the parser. LLVM cannot recover the intended grouping if the parser gets it wrong.

#### Names and semantic checks

A syntactically well-formed tree may nevertheless contain a reference to an unknown name. The example checks names during emission and accepts only x and y. A larger frontend normally resolves names in a separate semantic pass, associates each use with a declaration, and checks types before emitting IR. This separation helps report several useful errors without creating partially valid output.

The example's tree uses tuples. A binary node contains an operator and two child nodes. A name node retains its source position. Real languages often use explicit node classes and source spans covering entire expressions, allowing diagnostics to underline the relevant text.

#### Running the example

From this directory, run the following with Python 3.

```sh
python3 examples/expression.py 'x + 3 * y'
```

The program writes an LLVM function named `expression`. Its first arithmetic instruction multiplies 3 by y. Its second adds x to the product. The output is text, so generating it does not require LLVM to be installed. A compatible LLVM toolchain is needed to verify or compile it.

The implementation is deliberately limited. It has no declarations, floating-point values, function calls or control flow. Those features require additional syntax and semantic rules. The next chapter follows the existing tree into SSA values and explains where control flow changes that process.

#### Implementation · Tokens and parsing

The following two listings are the first part of the example. The token records preserve both spelling and position. The scanner anchors each match at the current offset, so invalid characters cannot disappear between matches.

```python
"""Compile an integer expression over x and y to LLVM IR."""
import re
import sys
from dataclasses import dataclass

@dataclass(frozen=True)
class Token:
    kind: str
    text: str
    pos: int

def tokenize(source):
    tokens = []
    pattern = re.compile(r"\s+|[0-9]+|[A-Za-z_][A-Za-z_0-9]*|[()+*\-]")
    pos = 0
    while pos < len(source):
        match = pattern.match(source, pos)
        if not match:
            raise ValueError(f"unexpected character at column {pos + 1}")
        s = match.group()
        if not s.isspace():
            kind = "int" if s.isdigit() else "name" if s[0].isalpha() or s[0] == "_" else s
            tokens.append(Token(kind, s, pos))
        pos = match.end()
    tokens.append(Token("end", "", pos))
    return tokens
```

The end token makes the end of input explicit. It also gives a position for errors such as an expression ending with a plus sign. The parser can inspect the next token without separately handling an empty list.

```python
class Parser:
    def __init__(self, tokens):
        self.tokens = tokens
        self.i = 0

    def peek(self):
        return self.tokens[self.i]

    def take(self):
        t = self.peek()
        self.i += 1
        return t

    def expect(self, kind):
        if self.peek().kind != kind:
            raise ValueError(f"expected {kind} at column {self.peek().pos + 1}")
        return self.take()

    def expression(self, minimum=0):
        t = self.take()
        if t.kind == "int":
            n = int(t.text)
            if n >= 2**64:
                raise ValueError(f"integer out of range at column {t.pos + 1}")
            left = ("int", n)
        elif t.kind == "name":
            left = ("name", t.text, t.pos)
        elif t.kind == "-":
            left = ("neg", self.expression(30))
        elif t.kind == "(":
            left = self.expression()
            self.expect(")")
        else:
            raise ValueError(f"expected expression at column {t.pos + 1}")
        precedence = {"+": 10, "-": 10, "*": 20}
        while precedence.get(self.peek().kind, -1) >= minimum:
            op = self.take().kind
            right = self.expression(precedence[op] + 1)
            left = (op, left, right)
        return left
```

The call to expression with a minimum precedence is the key to grouping. For x + 3 * y, the outer call first reads x. It consumes plus and asks for a right operand with minimum 11. That call reads 3 and then accepts multiplication because 20 is at least 11. The multiplication's right operand is parsed with minimum 21 and contains y. When the parser reaches the end marker, it returns the multiplication to the addition.

The precedence table gives the end marker and closing parenthesis a fallback precedence of minus one. Since normal minimum values are nonnegative, these tokens end the binary-operator loop. The surrounding caller then checks whether the token is the expected closing parenthesis or end marker.

For x - y - 1, the right operand of the first subtraction is parsed with minimum 11. The next subtraction has precedence 10, so it remains for the outer call. The resulting tree groups the operations from the left. Raising the right-hand minimum is what makes this associativity explicit.

The parser constructs a tree and does not emit instructions. This separation allows the compiler to change its output representation without changing precedence rules. Chapter 08 supplies the emitter for this tree.

#### Analytical synthesis

Lexical analysis, parsing and semantic checking establish distinct properties of a source program. A tree may be grammatically well formed whilst containing an unknown name, and the frontend must retain sufficient source information to explain that failure.

---

**[← Previous](#chapter-06) · [Index](#reading-index) · [Next →](#chapter-08)**

**[Back to volume contents](#volume-contents)**

---

## Chapter 08

**[LLVM · Formal academic edition](#reading-index) / 08 · Lowering expressions and variables / Entry 9 of 35**

**[← Previous](#chapter-07) · [Index](#reading-index) · [Next →](#chapter-09)**

---

### 08 · Lowering expressions and variables

**Stage** — C · Foundation

Lowering translates a representation of source constructs into one whose operations and dependencies are explicit in IR. In the [expression compiler](../T72-llvm/examples/expression.py), the parser produces a tree and the emitter produces LLVM instructions. The emitter's central operation returns the name or literal representing the value of each subtree.

#### Recursive emission

The expression x + 3 * y has addition at its root, with multiplication in the right subtree. The tree's root is addition. To emit it, first obtain the left operand, then emit the right subtree. A name such as x already has an IR representation, `%x`. The multiplication needs a new instruction. Its result becomes the right operand of the addition.

```llvm
define i64 @expression(i64 %x, i64 %y) {
entry:
  %v0 = mul i64 3, %y
  %v1 = add i64 %x, %v0
  ret i64 %v1
}
```

The implementation maintains a counter to generate distinct local names. Emitting an instruction appends it to the current block and returns its name. A literal needs no instruction. A variable reference needs no instruction when the variable already denotes an SSA value.

For `(x + y) * (x - y)`, the emitter generates two independent results before multiplying them. Their order follows the traversal. For this language, the arithmetic operations have no side effects and wrap on overflow. A language with trapping arithmetic or effectful calls would require additional reasoning about evaluation order.

#### The environment

The compiler maintains an environment in which source names are associated with their bindings. A binding can contain a type, a declaration location and a representation. For an immutable local, the representation may be an SSA value. For a mutable local, an initial implementation can use a stack allocation.

Suppose a source program declares x, changes x, and then reads it. The frontend can emit a store for the initial value, a load to obtain the old value, an addition, a store for the new value and a final load. The local's source-level name remains stable while its contents change.

```llvm
define i32 @increment(i32 %initial) {
entry:
  %slot = alloca i32, align 4
  store i32 %initial, ptr %slot, align 4
  %old = load i32, ptr %slot, align 4
  %next = add i32 %old, 1
  store i32 %next, ptr %slot, align 4
  %result = load i32, ptr %slot, align 4
  ret i32 %result
}
```

For a promotable local, the memory-to-register pass can replace this sequence with the addition and return. Entry-block allocations used only in suitable loads and stores are a common frontend strategy. Escaping addresses and other uses can prevent direct promotion.

#### Scope and shadowing

A nested scope may introduce a binding which conceals an outer binding of the same name. An implementation can keep a stack of maps. Name lookup starts at the innermost map and proceeds outward. On leaving the scope, the compiler removes its map.

For example, an outer x might refer to `%a` while an inner x refers to `%b`. After the inner scope ends, a reference to x must again resolve to `%a`. Mutating the outer map when introducing the inner binding would lose that information. The emitted IR could still verify while computing the wrong result.

#### Conditional values

The representation of a conditional expression may require distinct blocks for the two alternatives and a merge for their values. Imagine a language expression that returns x + 1 when a condition is true and x − 1 otherwise.

```llvm
define i32 @adjust(i1 %condition, i32 %x) {
entry:
  br i1 %condition, label %yes, label %no
yes:
  %up = add i32 %x, 1
  br label %join
no:
  %down = sub i32 %x, 1
  br label %join
join:
  %result = phi i32 [ %up, %yes ], [ %down, %no ]
  ret i32 %result
}
```

The phi chooses the value associated with the edge that entered the join block. If a branch itself contains a conditional, its final predecessor may be a newly created block. The emitter must record the actual block that branches to the join. It must also avoid adding a branch after a terminator when a branch already returned.

A select can represent some conditional values without branching, but the instructions producing its operands may execute before the select. If one side performs an observable action, evaluating both sides can violate source semantics.

#### Verification and limits

The LLVM verifier checks structural properties such as type consistency and phi predecessors. It cannot determine whether a source name resolved to the intended binding. A useful implementation keeps source-level semantic checks separate from IR construction and preserves source locations for diagnostics.

The runnable example writes textual IR to standard output. Real frontends often use LLVM's APIs and an IR builder to manage types, insertion points and instruction construction. The same invariants still apply. Every block needs a terminator, and each SSA use must be dominated by its definition.

#### Implementation · Emitting the tree

The following listing continues the parser implementation from chapter 07. It emits a function with two parameters and one return value. Its arithmetic is modulo 2^64 because the generated integer operations have no overflow flags.

```python
def compile_expression(source):
    parser = Parser(tokenize(source))
    tree = parser.expression()
    parser.expect("end")
    lines = ["define i64 @expression(i64 %x, i64 %y) {", "entry:"]
    counter = 0

    def emit(node):
        nonlocal counter
        kind = node[0]
        if kind == "int":
            return str(node[1])
        if kind == "name":
            if node[1] not in ("x", "y"):
                raise ValueError(f"unknown name {node[1]} at column {node[2] + 1}")
            return "%" + node[1]
        if kind == "neg":
            a, b, op = "0", emit(node[1]), "sub"
        else:
            a = emit(node[1])
            b = emit(node[2])
            op = {"+": "add", "-": "sub", "*": "mul"}[kind]
        name = f"%v{counter}"
        counter += 1
        lines.append(f"  {name} = {op} i64 {a}, {b}")
        return name

    result = emit(tree)
    lines.extend([f"  ret i64 {result}", "}"])
    return "\n".join(lines) + "\n"
```

The lines list begins with a function definition and an entry block label. Each recursive emit call returns an operand spelling. Integer nodes return a decimal literal. Name nodes resolve to the parameter names already declared in the function header. Unknown names are rejected before the function is printed.

For an operator node, the emitter first obtains its operands. Recursive calls may append instructions before the current instruction is emitted. The counter gives each result a distinct local name. Returning that name lets the parent use the result as an operand.

For (x + y) * (x - y), the left subtree emits an addition, the right subtree emits a subtraction and the root emits a multiplication. The resulting function is

```llvm
define i64 @expression(i64 %x, i64 %y) {
entry:
  %v0 = add i64 %x, %y
  %v1 = sub i64 %x, %y
  %v2 = mul i64 %v0, %v1
  ret i64 %v2
}
```

The order of definitions makes every temporary available before its use in this single block. With branches, textual ordering alone would be insufficient. The definition must dominate its use, and a phi's incoming values are associated with predecessor edges.

The compiler returns one complete string. This means an error encountered during recursive emission cannot leave a partial module on standard output. A larger compiler may build an in-memory module, run semantic checks before emission and write the module only after verification.

#### Analytical synthesis

The environment of bindings supplies the connection between a source name and its current representation. Conditional expressions require particular care, since the blocks which produce their values must agree with the incoming edges of any merge.

---

**[← Previous](#chapter-07) · [Index](#reading-index) · [Next →](#chapter-09)**

**[Back to volume contents](#volume-contents)**

---

## Chapter 09

**[LLVM · Formal academic edition](#reading-index) / 09 · Frontend diagnostics and correctness / Entry 10 of 35**

**[← Previous](#chapter-08) · [Index](#reading-index) · [Next →](#chapter-10)**

---

### 09 · Frontend diagnostics and correctness

**Stage** — C · Foundation

The compiler must provide an executable representation for the machine and an intelligible account of errors for the person who wrote the source. For the latter audience, an explanation is required when the program is invalid. A frontend must preserve enough information to connect a decision in the compiler back to the source text that caused it.

#### Locating an error

The [expression compiler](../T72-llvm/examples/expression.py) stores a zero-based position on each token. It reports a one-based column when it encounters an unexpected character, a missing operand or an unknown name. For `x + )`, the parser expects an expression after the plus sign and reports column 5. For `unknown * 2`, name resolution reports column 1.

These errors arise at different stages. The lexer cannot classify an unexpected character. The parser can classify a closing parenthesis but cannot use it as the beginning of an operand. Name resolution understands the syntax but cannot find the declaration. Keeping these distinctions makes the diagnostic more precise.

A larger frontend typically stores a file identifier and start and end offsets. It can map offsets to line and column numbers when rendering a message. Keeping offsets in the syntax tree also permits diagnostics that point to a use and its earlier declaration.

#### Preserve the language contract

The verifier establishes properties of the emitted IR, whilst the language contract determines whether the translation is correct. It cannot prove that a translation implements the source language. Consider a language with left-to-right argument evaluation.

```llvm
declare i32 @next()
declare i32 @combine(i32, i32)

define i32 @run() {
entry:
  %first = call i32 @next()
  %second = call i32 @next()
  %result = call i32 @combine(i32 %first, i32 %second)
  ret i32 %result
}
```

If next increments a counter, reversing the calls or exchanging their results can change the answer. Both versions can be structurally valid IR. The frontend must implement the source language's sequencing rule explicitly.

Numeric rules are equally important. The example compiler specifies wrapping 64-bit arithmetic and emits ordinary integer operations without overflow flags. A language that traps on overflow needs a different lowering, such as an overflow intrinsic followed by a branch to a trap handler. Adding `nsw` alone does not implement a trap.

#### Comparing implementations

A small interpreter for the source tree provides one means of comparing the intended result with that of compiled execution. The interpreter should implement the source rules directly. For wrapping arithmetic, it can mask results to 64 bits after each operation. Comparing the two implementations across boundary values can expose mistakes in precedence, operand order and conversions.

The comparison needs a clear representation contract. For instance, the bit pattern with all 64 bits set can be displayed as either an unsigned value or a signed value. Comparing raw bit patterns avoids confusing a display convention with a computation error.

Agreement on sampled inputs provides evidence, not a proof for all programs. If both implementations share a faulty parser, their results can agree on the wrong tree. Independent parser tests and source-level examples help cover that blind spot.

#### Distinguishing errors from defects

An unknown name constitutes a source error, whereas a reference to a nonexistent basic block ordinarily indicates a compiler defect. An instruction referring to a nonexistent basic block is usually a compiler defect. Report the former with a source location and a concise description. For the latter, preserve the generated IR and the tool's diagnostic so the compiler can be debugged.

A practical pipeline checks semantic validity before producing output, then verifies the completed LLVM module. If verification fails, avoid presenting the partially generated module as a successful compilation. When reporting an internal defect, include the source input, compiler version and relevant intermediate representation where available.

#### Inspecting the example

The example exits with a nonzero status on a handled error and writes its diagnostic to standard error. Successful IR goes to standard output. This separation allows a shell to redirect the IR to a file without mixing diagnostic text into it.

```sh
python3 examples/expression.py 'x + 3 * y' > expression.ll
llvm-as expression.ll -o expression.bc
```

The second command requires a compatible LLVM installation. Successful assembly checks the IR's structural validity. Establishing that the compiled function implements the intended source expression requires an additional semantic argument or comparison.

#### Implementation · The command-line boundary

The final part of the expression compiler separates generated output from diagnostics.

```python
if __name__ == "__main__":
    try:
        if len(sys.argv) != 2:
            raise ValueError("usage: expression.py 'x + 3 * y'")
        print(compile_expression(sys.argv[1]), end="")
    except ValueError as error:
        print(error, file=sys.stderr)
        sys.exit(1)
```

The argument count is checked before reading the expression. A ValueError from tokenization, parsing or name resolution is caught at the boundary. The program prints the message to standard error and exits with status 1. Successful compilation prints only IR to standard output.

For example, the command below writes a module to a file when compilation succeeds.

```sh
python3 examples/expression.py '(x + y) * (x - y)' > expression.ll
```

A shell may create or truncate the output file before Python starts. A failed invocation therefore does not guarantee that the destination is unchanged. A build system that needs atomic replacement can write to a temporary file and rename it only after the compiler and verifier succeed.

The implementation reports the first error encountered. A production frontend may recover at statement boundaries and report several errors, but recovery requires a rule for where parsing resumes. Without one, a single missing delimiter can produce many misleading follow-on messages.

#### Analytical synthesis

A source position, preserved through tokenization and parsing, makes it possible to locate a semantic error in the original text. A verifier failure in emitted IR instead calls for examination of the compiler, whose output must satisfy the structural rules independently of the source diagnostic.

---

**[← Previous](#chapter-08) · [Index](#reading-index) · [Next →](#chapter-10)**

**[Back to volume contents](#volume-contents)**

---

## Chapter 10

**[LLVM · Formal academic edition](#reading-index) / 10 · Passes and pipelines / Entry 11 of 35**

**[← Previous](#chapter-09) · [Index](#reading-index) · [Next →](#chapter-11)**

---

### 10 · Passes and pipelines

**Stage** — B · Independent application

The arrangement of passes determines which facts and opportunities for transformation become available at each stage of compilation. A pass examines an IR unit, such as a function or module, and may modify it. Analysis passes compute information that transformations can use.

#### Why a pipeline matters

One pass may disclose an opportunity for a subsequent transformation. Promoting a local stack slot to SSA values may reveal a constant expression. Folding that expression may make a branch unreachable. Removing the unreachable block may simplify a phi.

![Conceptual optimization pass sequence](../T72-llvm/assets/10-pass-pipelines-1.png)

This is a conceptual sequence. Real LLVM pipelines vary with optimization level, target and version. Some passes combine several of these operations.

#### Inspecting a pipeline

The `opt` tool accepts a pass pipeline. Given a module in `input.ll`, a command can request instruction combining.

```sh
opt -S -passes=instcombine input.ll -o output.ll
```

The output is textual IR. Compare definitions and uses in the two files. A change in names alone carries little meaning. A change in control flow or memory effects deserves closer inspection.

#### Analysis preservation

An analysis result pertains to a particular state of the IR, and may cease to be valid when the control-flow graph changes. If a pass changes the control-flow graph, a cached dominator tree may no longer describe the function. A transformation must update the analysis or report that it is invalidated.

#### A pipeline in practice

Consider a function that allocates a local integer, stores 4, loads it and adds 2. Promotion can eliminate eligible memory traffic. Constant propagation can then expose the result 6. A later simplification can remove unused computations.

Each stage operates on the output of earlier stages. Inspecting only the final result hides which pass enabled a particular change. Capture intermediate IR when investigating a surprising optimization.

A pass that leaves control flow unchanged may preserve some analyses, but that fact alone does not preserve every analysis. Memory changes can invalidate memory-related results.

#### Reading a pipeline step by step

Consider a function that stores 4 in a local slot, loads it and branches on whether the loaded value is positive. One branch adds 2 and the other returns 0.

Promotion can replace the load with the known value 4. Constant folding can then replace the comparison with true. Control-flow simplification can remove the unreachable branch. Dead-code elimination can remove instructions whose results are no longer used.

The passes cooperate because each changes the representation available to the next. In a real pipeline, a pass may perform several of these steps. To identify the source of a surprising change, inspect intermediate output at a known pass boundary.

The pipeline also has analysis dependencies. A pass that changes the graph must update or invalidate dominance information. A later pass must not use an old dominator tree as if it described the new graph.

#### Examining intermediate states

Take a function that stores 4 into a local slot, loads it and branches on whether it exceeds 2. The true branch returns the loaded value plus 2. The false branch returns zero.

Promotion can replace the load with 4 when the slot is eligible. Constant folding can replace the comparison with true. Control-flow simplification can remove the unreachable branch. Dead-code elimination can then remove computations no longer used.

![Simplifying a memory-based function to a constant return](../T72-llvm/assets/10-pass-pipelines-2.png)

This diagram separates conceptual steps. LLVM passes may combine them. When diagnosing a change, capture IR at specific pass boundaries and compare the relevant function. A final diff alone cannot tell which pass introduced a particular change.

Analyses have their own dependencies. A graph-changing pass may invalidate dominance information. A memory transformation can invalidate memory analyses even if the graph is unchanged. A correct pipeline communicates these invalidations before later passes reuse cached results.

#### A pipeline you can trace

Consider the following complete module. Save it as `pipeline.ll`. It contains a stack slot whose value is known immediately after a store.

```llvm
define i32 @pipeline() {
entry:
  %slot = alloca i32
  store i32 4, ptr %slot
  %v = load i32, ptr %slot
  %cond = icmp sgt i32 %v, 2
  br i1 %cond, label %yes, label %no
yes:
  %r = add i32 %v, 2
  ret i32 %r
no:
  ret i32 0
}
```

Use a matching LLVM installation to inspect three successive stages.

```sh
opt -S -passes='mem2reg' pipeline.ll -o promoted.ll
opt -S -passes='instcombine' promoted.ll -o folded.ll
opt -S -passes='simplifycfg' folded.ll -o simplified.ll
```

Promotion can replace the load with 4 because the slot has a single reaching store and its address does not escape. Instruction combining can evaluate the comparison and addition. Control-flow simplification can remove the branch whose condition is now constant. The resulting function can return 6 directly. Exact intermediate text depends on the LLVM release, and a pass may perform more simplification than this conceptual account suggests.

The order matters. Running a simplifier before promotion might leave the load in place because the simplifier is not necessarily performing the required memory analysis. A later pass may revisit the expression after promotion has exposed the constant.

#### Pipeline structure

The new pass manager distinguishes module, call graph, function and loop units. An adaptor lets a pass at one level invoke a manager at another. For example, `function(instcombine,simplifycfg)` requests these function passes through a module-level pipeline. A module pass may examine multiple functions and global definitions. A function pass should respect the restrictions of its scope when interacting with other functions.

Use `opt -print-passes` to inspect names supported by the installed version. With `-debug-pass-manager`, opt reports pass execution and analysis activity. This output is useful when a transformation runs more often than expected.

#### Analysis lifetime

A dominator tree records relations in the current graph, which may be altered by the addition of an edge. If a pass adds an edge bypassing a formerly dominating block, the old tree may become incorrect. A subsequent transformation using that stale tree could move a value to a place where its definition does not dominate its use.

Preservation is a contract between a transformation and the analysis manager. A pass can preserve everything when it changes nothing. After a change it can invalidate analyses conservatively, or preserve specific results that remain valid or have been updated. Preserving the control-flow graph does not automatically preserve memory analyses after replacing a load or store.

#### Analytical synthesis

Promotion may expose a constant to a later simplification, and simplification may in turn make a branch unreachable. The validity of cached analyses must be considered at each transformation, since a changed graph may render a former conclusion obsolete.

---

**[← Previous](#chapter-09) · [Index](#reading-index) · [Next →](#chapter-11)**

**[Back to volume contents](#volume-contents)**

---

## Chapter 11

**[LLVM · Formal academic edition](#reading-index) / 11 · Constants and dead code / Entry 12 of 35**

**[← Previous](#chapter-10) · [Index](#reading-index) · [Next →](#chapter-12)**

---

### 11 · Constants and dead code

**Stage** — B · Independent application

A computation whose operands are known may be evaluated during compilation, and its result may then inform the treatment of subsequent instructions. Constant folding evaluates an operation whose operands are known constants. Propagation makes the resulting fact available to other instructions.

```llvm
define i32 @constant_example() {
entry:
  %a = add i32 4, 5
  %b = mul i32 %a, 3
  ret i32 %b
}
```

The addition yields 9, and the multiplication yields 27. The return can therefore use the constant 27 directly. Once the intermediate instructions have no uses and no observable effects, they can be removed.

#### Reachability

A constant branch condition may render a block unreachable, although its removal may require corresponding changes to phi inputs. Removing that block may require updating phi inputs in its successors. This is a graph transformation as well as a simplification of arithmetic.

#### Effects and dead values

The absence of uses of a result does not suffice to establish that the producing instruction may be removed. A call may write memory or perform another observable action. A volatile load has observable requirements. Dead-code elimination must account for effects and the semantics of the instruction.

The distinction is easiest to see by comparing an unused addition with an unused call. The addition has no ordinary side effects. The call may modify state even when its return value is ignored.

#### Folding across a branch

Suppose a comparison tests whether the constant 4 is greater than 2. Its result is true. Replacing the conditional branch with an unconditional branch makes the other successor unreachable from that point.

If the removed block previously reached a join, the join's phi entries must be updated. A value with one remaining incoming edge may then be replaced with that incoming value where legal.

Constant folding thus creates opportunities for graph simplification. The final result may be a direct return even though the original function contained several blocks.

#### A complete constant example

```llvm
define i32 @folded() {
entry:
  %x = add i32 4, 5
  %condition = icmp sgt i32 %x, 6
  br i1 %condition, label %yes, label %no
yes:
  ret i32 %x
no:
  ret i32 0
}
```

The addition yields 9. Substituting 9 into the comparison gives true. The branch therefore always enters yes, and no becomes unreachable. The function can return 9 directly.

The reasoning proceeds through three distinct facts. The operands are constants. The comparison has a fixed result. The other block cannot be reached from entry. Each fact enables a different kind of simplification.

If the addition were replaced by a call with unknown effects, the same reasoning would not justify removing the call. Even a known return value does not imply that evaluating the call has no observable effect.

#### Propagating a constant through control flow

```llvm
define i32 @fold() {
entry:
  %a = add i32 4, 5
  %test = icmp sgt i32 %a, 6
  br i1 %test, label %yes, label %no
yes:
  ret i32 %a
no:
  ret i32 0
}
```

The addition folds to 9. Substituting 9 into the comparison gives true. The conditional branch can become an unconditional branch to yes. Once no is unreachable, its return can be removed. The remaining function can return 9 directly.

In a larger function, a removed edge may supply an operand to a phi. The transformation must remove the corresponding incoming entry and simplify the phi where appropriate. The control-flow graph and value graph must stay consistent.

An unused instruction can be removed only when its effects permit removal. An unused call can still write memory or otherwise affect observable behavior. A volatile access has additional constraints. Dead-code reasoning therefore considers effects as well as use counts.

#### Dataflow across a control-flow graph

Local folding handles operands that are already constants. A dataflow analysis can carry facts across block boundaries. For each program point, the analysis records what it knows about a value. A simple constant-propagation domain can distinguish an unknown incoming fact, a known constant and a value that may differ between paths.

Consider a branch that assigns 4 on the left and 4 on the right. At the join, both incoming paths agree, so the merged fact is 4. If the right branch assigns 7 instead, the merged value cannot be represented as one constant. A simple analysis records it as varying.

| Left fact | Right fact | Merged fact |
| --- | --- | --- |
| 4 | 4 | 4 |
| 4 | 7 | Varying |
| 4 | No reachable path | 4 |

The last row requires tracking reachability. An unreachable predecessor does not contribute a runtime value. Sparse conditional constant propagation combines value information with executable-edge information, allowing it to discover facts that an analysis of all syntactic paths would miss.

#### Reaching a fixed point

A worklist algorithm begins with the entry facts and revisits affected blocks as their inputs change. When a block's input changes, the analysis recomputes its output. If the output changes, successors are added to the worklist. Processing continues until no fact changes.

Loops explain why a single forward pass is insufficient. A back edge can introduce a new fact into a header that was already visited. With a finite-height domain and monotone updates, the process reaches a fixed point. The representation and update rules determine both precision and cost.

#### A worked data-flow analysis

Imagine a simplified analysis with three kinds of facts for each SSA value. The bottom fact means no executable value has yet been established. A constant fact contains one bit pattern. The top fact means the analysis cannot describe the value as a single constant. These are analysis facts, distinct from LLVM's `undef` and poison values.

| Merge | Result |
| --- | --- |
| Bottom and 4 | 4 |
| 4 and 4 | 4 |
| 4 and 7 | Top |
| Top and 4 | Top |

Consider this function.

```llvm
define i32 @choose() {
entry:
  %c = icmp eq i32 3, 3
  br i1 %c, label %left, label %right
left:
  br label %join
right:
  br label %join
join:
  %v = phi i32 [ 4, %left ], [ 7, %right ]
  %r = mul i32 %v, 2
  ret i32 %r
}
```

The comparison makes only the left edge executable. Although the phi has two syntactic inputs, only the left input contributes to an execution. Its value is therefore 4, allowing the multiplication to become 8. An analysis that merges both incoming constants without considering reachability loses this fact.

An illustrative command is `opt -S -passes='sccp,simplifycfg' choose.ll -o result.ll`. The first pass uses conditional constant propagation and the second simplifies the resulting graph. Inspect the output to see which instructions remain.

#### How a worklist discovers facts

An implementation can maintain a queue of changed values and a queue of newly executable edges. Initially the entry block is executable. When a comparison becomes constant, its branch marks one successor edge executable. When an edge becomes executable, phi nodes in its destination are revisited. When a value changes, its users are revisited.

A loop can revise a constant into a varying fact. Suppose a loop phi receives 0 from entry and an incremented value from the back edge. Before the back edge is known executable, the phi may appear constant. Once the back edge contributes 1, the merge becomes top in this simple domain. The analysis must propagate that change to users. Monotone transitions through a finite-height domain ensure termination.

#### Dead code and effects

After folding, an instruction can become unused. An unused multiplication can ordinarily be removed. An unused call that writes a file cannot be removed merely because its return value is unused. Similarly, volatile accesses carry observable requirements. LLVM's actual dead-code passes consult instruction semantics and side-effect information. Eliminating a computation and eliminating an unreachable block are separate decisions, even when one enables the other.

#### Analytical synthesis

Constant propagation across a graph requires a distinction between facts not yet discovered and values which may vary at run time. Repeated application of the transfer rules yields a fixed point, subject to the assumptions of the analysis.

---

**[← Previous](#chapter-10) · [Index](#reading-index) · [Next →](#chapter-12)**

**[Back to volume contents](#volume-contents)**

---

## Chapter 12

**[LLVM · Formal academic edition](#reading-index) / 12 · Optimization legality / Entry 13 of 35**

**[← Previous](#chapter-11) · [Index](#reading-index) · [Next →](#chapter-13)**

---

### 12 · Optimization legality

**Stage** — B · Independent application

An optimization is justified only insofar as the replacement respects the behaviours permitted by the original IR. A transformation may remove choices permitted by an original program, but it cannot introduce behavior forbidden for a defined execution.

#### Integer arithmetic

Unflagged integer addition wraps at the specified bit width. Flags such as `nsw` and `nuw` state that a particular kind of overflow does not occur. Violating such a flag can produce poison. A pass must establish the flag's precondition before introducing it.

```llvm
%wrapped = add i8 %x, 1
%checked = add nsw i8 %x, 1
```

For the signed input 127, the first instruction yields the bit pattern interpreted as −128. The second yields poison, since its promise of no signed overflow has been violated. Substitution of one instruction for the other therefore requires a semantic justification.

#### Speculation

An instruction moved ahead of a branch may execute upon a path on which it was formerly absent. Arithmetic whose inputs present no difficulty can often be speculated, whilst division by a possibly zero denominator requires a further argument.

#### Profitability

A legal transformation may nevertheless prove unprofitable for the target and workload in question. Duplication can shorten a chain of dependencies at the expense of code size and register pressure. The judgement of profitability should accordingly rest upon representative measurements, with the argument for correctness established separately.

#### A counterexample to a tempting rewrite

Replacing signed division by two with arithmetic right shift by one seems natural. For 6 both give 3. For -3, signed division gives -1 because it rounds toward zero. Arithmetic shift gives -2 because the sign-extended bit pattern corresponds to rounding downward.

A range analysis proving the input nonnegative can justify the simpler rewrite. Without that proof, the transformation needs a correction or a different implementation.

The counterexample is small enough to reason about by hand. It exposes the precise missing precondition, which is more useful than a general claim that the optimization sometimes fails.

#### Legality depends on the input domain

The proposed replacement of signed division by an arithmetic shift must be considered over the entire domain of permitted inputs. Division rounds toward zero, whilst the shift rounds negative odd values downward. Thus, for −3, division by two yields −1 and the shift yields −2.

If analysis establishes that `x` is nonnegative at the instruction, the two operations agree for every ordinary integer input in that range. In the absence of such a fact the rewrite is invalid. An alternative implementation may account for the sign before shifting, provided that its intermediate operations also respect LLVM's semantics.

Three questions arise from the example. Does the rewrite produce well-formed IR, preserve the permitted behaviour, and execute efficiently upon the target? An affirmative answer to any one of these questions leaves the others open. The backend may already lower division by a constant efficiently, in which case an explicit rewrite can add complexity without improving execution time.

#### A legality argument with a counterexample

Consider replacing signed division by two with an arithmetic right shift by one. For positive 6, both produce 3. For negative -3, division rounds toward zero and produces -1. Arithmetic right shift preserves the sign bit and produces -2.

The counterexample identifies the missing condition. If analysis proves the input nonnegative at the instruction, the ordinary integer results agree. Without that fact, the proposed rewrite is invalid. A proof must cover every permitted input, including the cases excluded by earlier control flow.

#### Flags and speculative execution

The addition of `nsw` to an integer addition may introduce poison upon signed overflow. The pass must establish the absence of that overflow wherever the operation executes. A fact established upon one incoming path does not, without further reasoning, hold after the paths have joined.

The movement of an operation out of a conditional may enlarge its domain of execution. Division guarded against a zero denominator can become undefined if moved before the guard. An arithmetic instruction which merely produces unobserved poison presents a different case, and the legality argument must distinguish the precise semantics of the instructions involved.

Profitability is a separate question. Even a legal rewrite may increase code size or register pressure. Compare target output and representative measurements before attributing a performance improvement to the transformation.

#### A legality argument over bit patterns

For unflagged `i32` addition, the addition of zero preserves every 32-bit pattern. This establishes the arithmetic identity for ordinary values. The transformation must also account for the semantics of poison and undef and for any flags attached to the operation.

A rewrite may be valid in one direction whilst failing in the reverse direction. The removal of a restrictive flag can make an operation more defined, whereas its addition can introduce poison where the original operation supplied a concrete result. LLVM's refinement rules express this directionality.

#### A guarded division

Suppose that a function tests the divisor for zero and performs signed division only upon the nonzero path. Movement of the division ahead of the test can introduce undefined behaviour upon the zero path. There is a further exceptional case when the minimum signed integer is divided by −1.

The legality analysis must establish the preconditions of an operation at its proposed location. A fact available after a branch may be absent before it. Dominance and reasoning about value ranges can establish the points at which such facts hold.

This is why a transformation's matching pattern is only part of its implementation. The legality predicate must account for the complete semantic conditions. The profitability decision can then consider target costs separately.

#### A transformation with a missing precondition

Consider a division guarded against a zero divisor. The following IR also guards against signed overflow.

```llvm
define i32 @safe_div(i32 %a, i32 %b) {
entry:
  %zero = icmp eq i32 %b, 0
  br i1 %zero, label %fallback, label %check
check:
  %min = icmp eq i32 %a, -2147483648
  %neg = icmp eq i32 %b, -1
  %overflow = and i1 %min, %neg
  br i1 %overflow, label %fallback, label %divide
divide:
  %q = sdiv i32 %a, %b
  ret i32 %q
fallback:
  ret i32 0
}
```

Were the division moved to entry, it would execute for inputs which formerly returned zero. LLVM signed division is undefined both for a zero divisor and for the minimum signed value divided by −1. A subsequent branch cannot repair an operation already executed with invalid operands. A hoist therefore requires proof that both cases are impossible at the destination, or a transformation which preserves the guards.

#### Memory and execution paths

Suppose that a load occurs only when a pointer is nonnull. Its movement ahead of the check may result in a null dereference. Even nonnullness does not establish that the required number of bytes can be accessed with the necessary alignment. The argument must concern the particular access as well as the pointer.

A store cannot in general be moved across a load which may access the same bytes. In the sequence `store 1, p` followed by `load q`, the load may obtain 1 when the pointers alias. Reversal could expose the previous value. Disjoint byte ranges can justify the change for ordinary accesses, subject to the other ordering constraints.

#### Refinement and flags

For 127 plus 1, an unflagged `i8` addition yields the hexadecimal bit pattern 80. With `nsw`, the same inputs yield poison. The appearance of signed arithmetic in the source is insufficient grounds for introducing the flag. A source contract or a proven range must exclude signed overflow.

Poison may propagate through instructions and trigger undefined behaviour at particular uses, including a branch condition. Removing a restrictive flag can render a program more defined. The two directions of a rewrite consequently require separate arguments, as the account of poison in chapter 18 further illustrates.

#### Legality and cost

A transformation which preserves behaviour may still be unprofitable. Hoisting an inexpensive operation can lengthen the live range of its result and increase register pressure. Duplication may reduce dependency latency whilst enlarging the instruction footprint. A target cost model estimates these effects, but its estimate cannot override a failed legality check.

#### Analytical synthesis

The distinction between signed division and arithmetic shift illustrates the importance of the input domain. Agreement on positive examples leaves negative cases unresolved, and an added overflow promise requires an independent justification.

---

**[← Previous](#chapter-11) · [Index](#reading-index) · [Next →](#chapter-13)**

**[Back to volume contents](#volume-contents)**

---

## Chapter 13

**[LLVM · Formal academic edition](#reading-index) / 13 · Writing an LLVM pass / Entry 14 of 35**

**[← Previous](#chapter-12) · [Index](#reading-index) · [Next →](#chapter-14)**

---

### 13 · Writing an LLVM pass

**Stage** — B · Independent application  
**Prerequisites** — [Pass pipelines](#chapter-10), [Optimization legality](#chapter-12)

A transformation pass operates upon an LLVM representation and may make use of facts supplied by analysis passes. An analysis pass computes information, while a transformation pass changes IR. A transformation can use analysis results to decide which changes are legal. The smallest useful example replaces integer addition by zero with the original operand.

LLVM already performs this simplification. Implementing it ourselves makes the mechanics visible without introducing a difficult legality argument.

#### The transformation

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

#### Implementing the function pass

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

#### Why preservation is reported

The pass manager may retain analysis results, whose validity must be considered after a transformation. A transformation returns a preservation claim describing which results remain valid. This example invalidates all analyses after a change. That choice can cause extra computation, but it avoids claiming that an analysis remains valid without examining its contract.

When no instruction changes, the pass returns all analyses preserved. A production implementation could preserve additional analyses after establishing that their required properties remain unchanged.

#### Building and running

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

#### Interpreting the result

The verifier checks the resulting IR's structure. Inspecting the output establishes that the intended rewrite occurred for this example. The semantic argument rests on the identity x + 0 = x under fixed-width integer arithmetic and the applicable LLVM value semantics.

A more ambitious pass needs a broader legality analysis. Replacing a load, for example, requires reasoning about intervening writes. Moving an instruction across a branch can introduce execution on a path where the original instruction never ran. These concerns motivate the memory and control-flow analyses developed later in the course.

#### Extension boundaries

This example does not handle vector zero constants, left-hand zero operands or every form of integer simplification. It deliberately keeps the transformation narrow so the reader can inspect the matching and replacement logic. A production implementation also needs careful handling of debug information, pipeline integration and compile-time cost.

The [new pass manager documentation](https://llvm.org/docs/NewPassManager.html) provides optional reference detail. The implementation above should be read with the LLVM version used for the build.

#### Reading the mutation loop

The pass visits the instructions of each block and advances the iterator before deleting an instruction. The iterator is advanced before deletion because erasing an instruction invalidates an iterator pointing to that instruction. The saved next position remains usable for this local deletion. The replacement operand has the same type as the addition result, as required by the binary instruction.

For a value used twice, replaceAllUsesWith updates both uses. Erasing first would leave dangling references. Conversely, replacing uses without erasing leaves a dead instruction behind. These are separate operations with separate purposes.

The matcher handles scalar integer constants on the right. It does not match a vector zero or an addition with zero on the left. The narrow matching rule affects coverage, while the identity establishes the rewrite for matching ordinary integer values. LLVM's poison and undef semantics also matter when extending the matcher to other instructions or flags.

#### Build and verification sequence

From the example project directory, with LLVM's CMake package discoverable, run

```sh
cmake -S . -B build -DLLVM_DIR="$(llvm-config --cmakedir)"
cmake --build build
opt -load-pass-plugin ./build/RemoveAddZero.so \
  -passes='function(remove-add-zero),verify' -S example.ll -o result.ll
```

The last command assumes a Linux shared-library filename and a single-configuration build. Adjust the path for the actual platform. Use the same LLVM installation for llvm-config, the build and opt. A plugin compiled against an incompatible LLVM build may fail to load.

The verifier checks IR structure. Inspect result.ll for the multiplication using the original argument. The [CI run](https://github.com/sguzman/cs-education/actions/runs/51856405908) built the plugin and exercised the pipeline with LLVM 18.1.3 on Ubuntu 24.04. LLVM's C++ API and packaging can vary.

#### Analysis invalidation

The example returns no preserved analyses after a change. The pass does not change control-flow edges, but this conservative answer avoids depending on the validity of cached results. A refined implementation could preserve specific control-flow analyses after establishing their contracts. Returning all preserved after arbitrary mutation would allow stale results to be reused.


#### Keeping a regression fixture with the pass

The [example fixture](../T72-llvm/examples/remove-add-zero/test.ll) checks a matching addition, a result with two uses and an addition that must remain unchanged. Chapter 27 explains the FileCheck directives. After building the plugin, the fixture can be run with opt and FileCheck using the plugin's actual path.

The two-use case is important because the pass replaces an SSA definition. Updating only one consumer would leave another use of the old instruction. Erasing the instruction afterward would violate the IR's use relationships. The nonzero case constrains the matcher's scope.

The fixture checks textual output and the pipeline includes the verifier. Neither establishes semantic correctness for every input. The arithmetic identity and the instruction's poison behavior remain part of the justification. The [CI workflow](../../.github/workflows/llvm-textbook.yml) built the plugin and passed the FileCheck fixture with LLVM 18.1.3 on Ubuntu 24.04.

#### Analytical synthesis

The removal of an addition by zero illustrates the relation between a local rewrite and the preservation of analysis results. Even where control flow is unchanged, a conservative preservation claim is appropriate unless the pass establishes which cached facts remain valid.

---

**[← Previous](#chapter-12) · [Index](#reading-index) · [Next →](#chapter-14)**

**[Back to volume contents](#volume-contents)**

---

## Chapter 14

**[LLVM · Formal academic edition](#reading-index) / 14 · Targets and assembly / Entry 15 of 35**

**[← Previous](#chapter-13) · [Index](#reading-index) · [Next →](#chapter-15)**

---

### 14 · Targets and assembly

**Stage** — B · Independent application

LLVM IR describes operations without assigning every value to a particular machine register. Code generation selects instructions for a particular architecture and arranges them according to its calling convention and machine constraints.

#### One computation, several forms

An IR addition can map to different machine instructions on x86-64 and AArch64. One architecture may combine an address calculation with a load. Another may need a separate instruction. The target's instruction set shapes the available choices.

```sh
clang -S -O2 -target x86_64-linux-gnu example.c -o example.s
```

The command requests assembly for the stated target. Cross-target compilation may require additional target support or a suitable sysroot, especially when source files include system headers.

#### Registers and calling conventions

An ABI specifies the placement of arguments and results, together with the registers which a function must preserve. A function that calls another function must account for registers that the callee may overwrite.

#### Register allocation

The IR can name many values, while a processor has a limited number of registers. Register allocation assigns machine locations to values that are live at the same time. When registers are insufficient, some values may be spilled to memory. The resulting loads and stores can affect performance.

#### A call across a boundary

Imagine a function computes a value, calls another function, and uses the value afterward. The backend must ensure that the value survives the call. It may place the value in a callee-saved register or spill it to the stack.

The ABI determines which registers are preserved. A function using a callee-saved register must restore the caller's original value before returning. Stack alignment rules also apply at call boundaries.

These requirements explain instructions that appear unrelated to the source expression. They are part of the contract that allows independently compiled functions to cooperate.

#### Comparing target output

Consider a function returning its argument plus one. Its IR can use a single addition. On x86-64, a backend may use an instruction that computes an address-like expression without changing flags. On AArch64, an add-immediate instruction can express the same computation.

The choice depends on the ABI as well as the instruction set. Arguments arrive in designated locations and the result must leave in the designated return location. A short function may therefore include a move or use an instruction that combines the move with arithmetic.

For a function that calls another function, live values must survive the call. The backend may save a register or use a register preserved by the callee. Inspecting only the arithmetic instruction misses that surrounding obligation.

When comparing targets, record the triple and CPU features. Cross-compilation output describes the selected target. It does not establish performance on the machine doing the compilation.

#### A concrete target comparison

Consider the C function `int next(int x) { return x + 1; }`. For defined signed inputs, the frontend can emit an integer addition with a signed-no-overflow promise. A typical x86-64 System V implementation can use an instruction such as `lea eax, [rdi + 1]` in Intel syntax. An AArch64 implementation can use `add w0, w0, #1` followed by a return. These are illustrative sequences. Exact output depends on the toolchain and target.

On System V AMD64 the first integer argument is normally passed in the RDI register family and an integer result is returned in EAX. The LEA instruction computes an address-shaped expression without loading memory. Here it can compute the arithmetic result. AArch64 uses the low 32-bit view of its first argument register for an int and returns the result in the same register family.

#### Inspecting the target choice

With Clang available, the following commands request assembly for two target triples. The source has no system headers, so it often needs no target sysroot for this limited compilation step.

```sh
clang -O2 -S -target x86_64-linux-gnu next.c -o x86.s
clang -O2 -S -target aarch64-linux-gnu next.c -o arm.s
```

Read the function label, argument location, computation and return. Assembly directives describe metadata and object layout. They are not all executable instructions. Cross-compilation here does not imply that the host can execute the output.

A function calling another function has additional obligations. The caller must preserve values that remain live across the call. The callee must restore registers designated as callee-saved when it modifies them. Stack alignment and argument placement follow the selected ABI. These rules explain why a small source change can introduce a prologue or stack traffic.

#### Reading an ABI boundary

Consider the C function below on a System V AMD64 target.

```c
int sum3(int a, int b, int c) {
    return a + b + c;
}
```

The first three integer arguments are passed in the low 32-bit portions of RDI, RSI and RDX. The integer result is returned in EAX. One possible instruction sequence in Intel syntax is

```asm
sum3:
    lea eax, [rdi + rsi]
    add eax, edx
    ret
```

The first instruction calculates the low 32 bits of the address-shaped expression. LEA does not read memory. The addition then includes the third argument. The return instruction transfers control to the caller. This is illustrative assembly, and a compiler may choose another sequence.

On AArch64, the corresponding integer arguments normally arrive in w0, w1 and w2. The result is returned in w0. Two add instructions can combine the arguments. The register names and instructions differ, while the source-level interface remains the same.

#### Calls and saved state

A caller cannot assume that caller-saved registers retain their contents across a call. If a value is still needed afterward, the compiler can move it into a callee-saved register or spill it to a stack slot. A function that modifies a callee-saved register must restore the caller's original value before returning.

For example, in `int f(int x) { return g(x) + x; }`, x remains live across the call to g. The return value of g usually arrives in the same register family that initially held x. The compiler must preserve x somewhere before the call. This explains a possible register save in a function whose source contains no local arrays.

#### Target triples and features

A target triple identifies architectural and platform conventions. The processor features selected for that target further constrain the available instructions. Two x86-64 compilations can use different vector instructions if their target feature sets differ. Enabling an instruction set can produce code that fails on processors lacking that feature.

When comparing generated assembly, record the target, optimization level and CPU features. Assembly produced for a specific CPU is not necessarily suitable for every machine in the same architecture family.


#### A target changes the data model

A target triple identifies a platform family, including architecture and operating-system conventions. The data model is a separate part of the contract. On common 64-bit Unix systems using LP64, C long and pointers are both 64 bits. On 64-bit Windows using LLP64, pointers are 64 bits while long is 32 bits.

Consider a function returning sizeof(long). The frontend can determine this value from the selected C target model before instruction selection. The same source can therefore produce different constants in IR. Changing only the backend target of already lowered IR cannot reconstruct the original C type decision.

The data layout describes the representation used by LLVM for target-dependent memory calculations. The ABI additionally governs how functions exchange values. An aggregate may be passed in registers on one platform and indirectly on another. Correct cross-language calls require agreement on both representation and calling convention.

#### A call with a live value

Consider the source below.

```c
extern int transform(int);
int combine(int x) {
    return transform(x) + x;
}
```

On System V AMD64 the first integer argument normally arrives in the EDI register family, and an int result is returned in EAX. The call may overwrite caller-saved registers, including EDI. Since x is needed after the call, the compiler must preserve it in some way.

One possible sequence saves x in a callee-saved register, calls transform, then adds the saved value to EAX. If the function changes a callee-saved register, it must restore that register's incoming value before returning. The save and restore are obligations to the caller of combine.

A different allocation might spill x to the stack. The ABI also imposes stack alignment rules at calls. These requirements explain why the prologue and epilogue can contain instructions that have no direct source expression counterpart.

#### Compare compilation targets

Save the function in combine.c and compile without linking.

```sh
clang -O2 -S -target x86_64-linux-gnu combine.c -o sysv.s
clang -O2 -S -target aarch64-linux-gnu combine.c -o arm.s
```

The source has no system headers, which avoids a common cross-compilation dependency. The compiler still needs the relevant backend. The assembly can be generated on a host that cannot execute the target instructions.

Trace the incoming argument, the call, the preserved value and the return register. On AArch64, a common ABI passes the first integer argument in w0 and returns an int in w0. A call can overwrite that register. The preserved value may move into a callee-saved register or memory.

Exact instructions vary with compiler version, target and optimization settings. The useful comparison is the sequence of obligations fulfilled by each target. The arithmetic result must agree with the source for defined inputs.

#### Analytical synthesis

The target determines the available instructions and the conventions by which functions exchange values. A comparison of assembly listings is meaningful only when the target, features and compilation settings are sufficiently specified.

---

**[← Previous](#chapter-13) · [Index](#reading-index) · [Next →](#chapter-15)**

**[Back to volume contents](#volume-contents)**

---

## Chapter 15

**[LLVM · Formal academic edition](#reading-index) / 15 · Instruction selection and scheduling / Entry 16 of 35**

**[← Previous](#chapter-14) · [Index](#reading-index) · [Next →](#chapter-16)**

---

### 15 · Instruction selection and scheduling

**Stage** — B · Independent application

Instruction selection relates the operations of IR to the forms supported by a particular target machine. A load, an address calculation and an addition may become one memory-operand instruction plus a copy. On a different target, the load and addition remain separate. The meaning comes from the IR and target contract; the number of instructions follows from the available encodings and selection decisions.

#### Follow one function

```llvm
define i32 @indexed_add(ptr %base, i64 %index, i32 %extra) {
entry:
  %addr = getelementptr i32, ptr %base, i64 %index
  %value = load i32, ptr %addr, align 4
  %sum = add i32 %value, %extra
  ret i32 %sum
}
```

The address is base + index × the allocation size of i32. For the targets below that size is four bytes. The load reads the addressed i32, and the addition combines it with extra. The caller must provide a valid four-byte-aligned address for the load. Integer addition wraps modulo 2^32.

The LLVM 19.1 library generated this x86-64 System V function with a generic CPU and Intel assembly syntax. Directives are omitted here.

```asm
indexed_add:
    mov eax, edx
    add eax, dword ptr [rdi + 4*rsi]
    ret
```

RDI holds base, RSI holds index and EDX holds extra. The move places extra in the return register. The add reads memory using a scaled-index addressing mode and adds it to EAX. The address calculation and load are part of the memory operand. The instruction also updates flags, which this function does not use.

The AArch64 Linux target generated

```asm
indexed_add:
    ldr w8, [x0, x1, lsl #2]
    add w0, w8, w2
    ret
```

X0 and X1 hold the address and index. The shift by two scales the index by four in the load's addressing mode. W2 holds the low 32 bits of extra. The add writes the result to W0. AArch64 uses a load followed by an arithmetic instruction for this case.

These are observed outputs from the [target lab](../T72-llvm/examples/target-lab/README.md), not promises about every LLVM version or optimization pipeline. Chapter 24 follows the selected machine instruction before register allocation.

#### How SelectionDAG reaches a target instruction

SelectionDAG represents operations and their dependencies as a graph. A data edge connects a result to the operation consuming it. Memory operations also carry ordering dependencies through chain values. A chain is a compiler representation of ordering, not a hardware register.

For the example, the address calculation feeds the load, and the load feeds the add. A target-specific pattern can recognize an address with a legal scale and fold it into the memory operand. The x86 add can itself take that memory operand. Selection must still preserve the load's ordering and the value used by the addition.

Legalization makes operations suitable for the target. A type or operation without a direct instruction can be expanded, promoted or lowered to a helper where appropriate. For example, splitting a wide addition into two W-bit halves requires adding the carry from the low half to the high half. The low result alone does not determine the full sum.

GlobalISel uses generic machine instructions and typically proceeds through IR translation, legalization, register-bank selection and instruction selection. Target support and pipeline choices differ. Both frameworks ultimately produce machine instructions with target operand constraints.

#### Scheduling and constraints

The scheduler must respect dependencies as well as estimates of the resources available on the target. Consider two independent loads of latency four and an add of latency one on an illustrative machine that can issue a load each cycle.

| Issue cycle | Operation | Result available |
| ---: | --- | ---: |
| 0 | Load a | 4 |
| 1 | Load b | 5 |
| 5 | Add a and b | 6 |

The add waits for b. Issuing both loads early overlaps latency. These numbers describe a model, not a measurement of a specific processor. A possibly aliasing store can prevent reordering a load, and moving a load earlier can increase the time its result occupies a register.

#### Reproducing the observation

The [target lab](../T72-llvm/examples/target-lab/README.md) includes the input and the LLVM 19 C API emitter used for these listings. With a conventional LLVM installation, llc can emit assembly from the same input. Compare the actual instruction operands, not just the line counts. Different target features and later passes can change the selected sequence.

#### Analytical synthesis

A dependency graph permits the selector to recognize combinations of operations which may correspond to one target instruction. Scheduling must subsequently respect both dependencies and resource constraints, so an apparently economical instruction sequence need not have the shortest execution time.

---

**[← Previous](#chapter-14) · [Index](#reading-index) · [Next →](#chapter-16)**

**[Back to volume contents](#volume-contents)**

---

## Chapter 16

**[LLVM · Formal academic edition](#reading-index) / 16 · Debugging a miscompilation / Entry 17 of 35**

**[← Previous](#chapter-15) · [Index](#reading-index) · [Next →](#chapter-17)**

---

### 16 · Debugging a miscompilation

**Stage** — B · Independent application

A report of miscompilation concerns a failure to preserve the behaviour required by the source or IR semantics. Investigating one begins with a reproducible example and a precise description of the expected behavior.

#### Preserve the evidence

An investigation requires the original source, compiler version, target, flags and observed output. Capture IR before and after the suspected transformation when possible. A change in optimization level can help localize the problem, although it does not identify the faulty pass by itself.

#### Reduce carefully

A reducer removes parts of an input whilst preserving a specified property, such as a particular crash or wrong result. The reduced case is valuable only if the property still indicates a real bug. For example, introducing undefined behavior into a C program can invalidate a comparison between outputs.

LLVM provides `llvm-reduce` for reducing IR and related inputs using an interestingness test. The test should distinguish the intended failure from unrelated parse errors or tool failures.

#### Interpret the result

A verifier failure suggests broken IR structure. A behavioral mismatch requires examining the relevant semantics. Comparing the smallest original and transformed functions often makes the missing precondition visible.

#### Distinguishing a bad test from a compiler bug

A source program that overflows a signed C integer can have undefined behavior. If two optimization levels produce different results for that execution, the difference alone does not establish a compiler defect.

A reduced example should retain defined behavior on the input that demonstrates the mismatch. Record the exact compiler revision and command line. Compare the relevant source semantics with the IR before and after the suspected pass.

When the discrepancy survives those checks, the reduced case can become a focused regression test. The test should capture the original failure rather than merely checking that the compiler exits successfully.

#### Localizing a wrong-code report

Suppose a program returns different results at two optimization levels. First establish the source's defined behavior for the input. Record the compiler revision, target and complete command line. A difference caused by undefined source behavior does not establish a compiler bug.

Next capture IR and identify where the relevant behavior changes. A pass can be correct on its own input even when an earlier pass produced incorrect IR. Comparing adjacent pipeline states is therefore more informative than comparing only the initial and final files.

A reducer can remove unrelated functions and instructions while preserving a specific failure predicate. For a wrong-code case, that predicate should compare observable behavior on defined inputs. It should reject parse failures and unrelated crashes.

The final report should include the reduced input, expected and actual behavior, commands, versions and target. A small case makes the violated precondition easier to identify.

#### A diagnostic investigation

Consider a report that a function returns different values at optimization levels O0 and O2. Preserve the original source and the exact command lines first. Record the compiler version and target. A reproducible difference is evidence of a problem worth investigating, but source-language undefined behavior can make the comparison invalid.

For example, signed overflow in C can invalidate the expected result. If the input causes overflow, the optimized program is not required to behave like a wrapping arithmetic model. Check the source contract before examining optimizer output.

#### Comparing adjacent stages

Once the input is known to be defined, capture IR from the frontend and inspect the relevant function. If its behavior already disagrees with the source, the frontend or the interpretation of the source contract needs investigation.

If the initial IR is correct, examine successive transformation boundaries. A pass may introduce a change that becomes observable only after another pass runs. Compare the actual meaning of the functions, including flags and memory effects, rather than relying on textual differences alone.

A pipeline can be narrowed to isolate a transformation. Record the smallest pipeline that reproduces the discrepancy and retain the original pipeline for context. A reduced pipeline can change the shape of the input, so failure to reproduce after removing a pass does not automatically identify that pass as incorrect.

#### Preserving the result

A useful report includes a reduced source or IR file, the expected and observed results, the exact invocation and the target. Explain why the input is defined. When possible, identify the first transformation whose output violates the intended semantics.

The verifier remains valuable throughout. It can identify malformed IR close to the point where it was introduced. A successful verifier run leaves semantic investigation open.

#### Establishing a trustworthy comparison

Suppose two optimization levels produce different results for a C program. First establish that the source execution has defined behavior. Signed overflow, uninitialized reads and invalid pointer accesses can invalidate the comparison. A sanitizer can reveal some violations, but a clean run does not establish the absence of all undefined behavior.

Record the exact command, compiler version, target and input. Preserve the original program before reducing it. If the failure depends on a particular CPU feature or linker option, include that information in the reproduction.

#### Capturing compiler stages

Clang can emit LLVM IR without running the usual optimization pipeline.

```sh
clang --version
clang -O0 -S -emit-llvm input.c -o initial.ll
clang -O2 -S -emit-llvm input.c -o optimized.ll
```

The O0 output can contain optnone attributes that prevent many optimization passes from running. For experiments with opt, Clang's version-specific options can disable O0's optnone insertion. Alternatively, capture IR from the original failing pipeline. The O0 and O2 outputs can differ in frontend decisions too, so a textual diff alone cannot identify a faulty pass.

For a reproducible opt failure, inspect the installed tool's pass-printing options. Printing IR before and after a suspected pass can locate the first relevant change. Keep a copy of the full pipeline because changing the pipeline may change the failure.

#### Reduction with a precise predicate

A reducer repeatedly proposes smaller inputs and runs an interestingness test. The test exits successfully only when the property of interest still holds. For a specific compiler crash, a script can check both failure status and a distinctive diagnostic.

```sh
#!/bin/sh
log=$(mktemp)
trap 'rm -f "$log"' EXIT
opt -passes='default<O2>' -disable-output "$1" >"$log" 2>&1
status=$?
[ "$status" -ne 0 ] || exit 1
grep -Fq 'specific assertion text' "$log"
```

Replace the pipeline and diagnostic with those from the actual failure. Make the script executable, then run `llvm-reduce --test=./interesting.sh input.ll`. An unrelated parse error should fail the predicate. The example is a template and does not demonstrate an existing crash.

For a wrong-code bug, a crash predicate is insufficient. The test must compile and run the candidate under controlled conditions, compare the relevant behavior and reject invalid candidates. Reduction can introduce undefined behavior, so inspect the final result against the language rules.

#### Reporting the finding

A useful report contains the reduced input, expected and actual behavior, target, tool versions and exact commands. Explain why the expected behavior follows from the source or IR semantics. If a particular pass appears responsible, include adjacent IR snapshots. A short reproduction with a clear semantic argument gives maintainers evidence they can act on.

#### Analytical synthesis

A discrepancy between optimization levels is a starting point for investigation, since an undefined source execution may admit the observed difference. The original input, tools and invocation should be preserved whilst the first stage at which the behaviour diverges is identified.

---

**[← Previous](#chapter-15) · [Index](#reading-index) · [Next →](#chapter-17)**

**[Back to volume contents](#volume-contents)**

---

## Chapter 17

**[LLVM · Formal academic edition](#reading-index) / 17 · Dominance and SSA construction / Entry 18 of 35**

**[← Previous](#chapter-16) · [Index](#reading-index) · [Next →](#chapter-18)**

---

### 17 · Dominance and SSA construction

**Stage** — A · Advanced study

Static single assignment gives each value one definition in the text of a function, although that definition may execute repeatedly. A loop can still compute a new value on every iteration because an instruction can execute repeatedly. The static definition is unique in the program text, while its dynamic result can differ between executions.

Dominance determines where a definition is available along every path from entry. The relation underlies the placement of merge values, the checking of IR and the justification of certain movements of computations.

#### Dominance as a graph property

A block D dominates a reachable block U if every path from the function entry to U passes through D. Every block dominates itself. The entry dominates every reachable block. Dominance depends on the graph, including edges that may be unlikely in practice.

Consider this control-flow graph.

![Control flow graph for dominance example](../T72-llvm/assets/17-dominance-and-ssa-1.png)

Left dominates itself, but it cannot dominate Join. The path through Right reaches Join without visiting Left. Join dominates Exit because every path to Exit passes through Join.

A definition in a block which dominates a use is available along every path to that use, provided that instruction order within a block is respected. Phi operands are checked upon their incoming edges. Thus a definition in Left may supply the Left-to-Join operand even though Left does not dominate Join.

#### Computing dominator sets

A simple algorithm associates a set Dom(B) with each reachable block B. Set Dom(Entry) to {Entry}. Initialize every other set to all reachable blocks. Repeatedly apply this rule until no set changes.

```text
Dom(B) = {B} union intersection(Dom(P) for each predecessor P of B)
```

For the graph above, the fixed point is

| Block | Dominators |
| --- | --- |
| Entry | Entry |
| Left | Entry, Left |
| Right | Entry, Right |
| Join | Entry, Join |
| Exit | Entry, Join, Exit |

Intersection is essential to the calculation. A union would admit the false conclusion that Left dominates Join merely because one path passes through Left. Beginning with the larger sets, the algorithm removes unsupported candidates until convergence. Cycles may require several rounds, whilst unreachable blocks require separate treatment because dominance is defined in relation to entry.

The immediate dominator is the closest strict dominator of a block. For Join it is Entry, and for Exit it is Join. Connecting each block to its immediate dominator produces the dominator tree, which is distinct from the graph of possible control transfers.

#### Placing merge values

Suppose a source variable x starts at zero. Left assigns 10; Right leaves it unchanged. Exit returns x. At Join, neither the definition in Left nor a single replacement constant can describe both paths.

```llvm
define i32 @conditional(i1 %flag) {
entry:
  br i1 %flag, label %left, label %right
left:
  br label %join
right:
  br label %join
join:
  %x = phi i32 [ 10, %left ], [ 0, %right ]
  ret i32 %x
}
```

The phi selects the value associated with the predecessor which transferred control. No comparison is executed at the join to make this selection. LLVM requires the phi instructions to precede the ordinary instructions of their block.

The dominance frontier of D comprises blocks for which D dominates a predecessor but does not strictly dominate the block itself. Join lies in the frontier of Left. At such a point, a definition arriving from Left may meet a definition arriving along another path.

A classical placement procedure begins with the blocks which define x and examines their dominance frontiers for candidate phi instructions. Since a newly inserted phi is itself a definition, its frontier may require further examination. The procedure continues until no additional placement is needed. Pruned SSA employs liveness to avoid a phi where x cannot be used before it is overwritten.

#### Renaming definitions

After the merge values have been placed, the dominator tree may be traversed with a stack of current definitions for each source variable. On entry to a block, push its phi definitions. Process ordinary instructions in order, replacing reads with the current stack top and pushing each new definition. For each outgoing edge, fill the corresponding incoming operand in successor phis. Visit dominator-tree children, then pop definitions introduced in this block.

The stack restores the definition visible in the parent when traversal proceeds to a sibling. Without this restoration, a definition from Left might incorrectly appear in Right. The resulting IR could fail dominance verification or, if another valid value were substituted, silently compute an incorrect result.

#### The loop header

A loop header may require a merge between the initial value and one supplied by a later iteration.

```llvm
define i32 @count(i32 %n) {
entry:
  br label %header
header:
  %i = phi i32 [ 0, %entry ], [ %next, %body ]
  %more = icmp slt i32 %i, %n
  br i1 %more, label %body, label %exit
body:
  %next = add i32 %i, 1
  br label %header
exit:
  ret i32 %i
}
```

For n equal to 2, the first entry supplies 0. The body computes 1 and returns to the header, which selects 1 before the body computes 2. On the final visit the header selects 2 and exits. The one static phi instruction has thus been executed three times.

The header lies in its own dominance frontier because it dominates the back-edge predecessor but does not strictly dominate itself. This explains why frontier-based placement naturally finds loop-carried values.

#### Promotion from memory

A frontend can initially represent a mutable local with an entry-block allocation and loads and stores. LLVM's mem2reg pass promotes eligible allocations, using control-flow information to construct SSA values. Direct promotion requires suitable uses of the allocation; passing its address to an arbitrary function can prevent it.

The distinction between a source variable and a storage location is important. A source variable can change while its optimized representation consists entirely of SSA values. Conversely, an address observable by other code can require storage to remain.

To inspect the result, save an eligible allocation example from chapter 05 as increment.ll and run

```sh
opt -S -passes='mem2reg,verify' increment.ll -o promoted.ll
```

Inspect the removed loads and stores and the values that replace them. Promotion must preserve the behavior of the original memory-based function. The verifier checks structural invariants of the result, including dominance and phi predecessor relationships.

#### Analytical synthesis

Dominance provides the graph property needed to establish whether a definition is available at a use. Phi inputs are associated with incoming edges, and construction of SSA must account for the definitions reaching those edges.

---

**[← Previous](#chapter-16) · [Index](#reading-index) · [Next →](#chapter-18)**

**[Back to volume contents](#volume-contents)**

---

## Chapter 18

**[LLVM · Formal academic edition](#reading-index) / 18 · Poison and undefined behavior / Entry 19 of 35**

**[← Previous](#chapter-17) · [Index](#reading-index) · [Next →](#chapter-19)**

---

### 18 · Poison and undefined behavior

**Stage** — A · Advanced study

LLVM distinguishes concrete bit patterns, undefined values and poison, each of which imposes different obligations upon a transformation. It also distinguishes producing a problematic value from triggering undefined behavior. These distinctions let optimizers reason about computations that may be moved or simplified while preserving the behavior required by the original program.

#### Concrete arithmetic and promises

An unflagged integer addition wraps modulo the integer width. For i8, 127 + 1 produces hexadecimal 80. Interpreted as a signed two's-complement number, that bit pattern is −128.

An addition marked nsw promises that signed overflow does not occur. If it does, the result is poison. The nuw flag makes the corresponding unsigned promise. For example, 255 + 1 overflows unsigned i8, while 127 + 1 overflows signed i8.

```llvm
define i8 @wrap(i8 %x) {
entry:
  %v = add i8 %x, 1
  ret i8 %v
}

define i8 @promised(i8 %x) {
entry:
  %v = add nsw i8 %x, 1
  ret i8 %v
}
```

For a concrete input of 127, wrap returns the bit pattern 80. The second function computes poison. The flag is therefore a semantic promise, and inserting it requires a justification such as a proven input range.

#### Propagation and observation

Most instructions propagate poison from their operands, and a comparison using a poison operand may itself produce poison. Branching on a poison condition triggers undefined behavior. Other uses, including using a poison pointer for a memory access, can also trigger undefined behavior.

```llvm
define i32 @guarded(i1 %take, i32 %x) {
entry:
  %sum = add nsw i32 %x, 1
  %result = select i1 %take, i32 %sum, i32 0
  ret i32 %result
}
```

With a concrete false take, select chooses zero even if sum is poison. With a true take and the maximum signed x, the result is poison. Select does not propagate poison from its unselected value operand. A poison condition is a different case and makes the result poison.

Returning poison is not automatically immediate undefined behavior in every function. The caller's use and attributes matter. A noundef return contract, for example, excludes poison and undef from the returned value.

#### Immediate undefined behavior

Certain operations trigger immediate undefined behaviour when their conditions are violated. Integer division by zero is one example. Signed division also has an overflow case for the minimum signed value divided by minus one.

A compiler cannot generally move such a division before a guard that excludes the invalid inputs. On an input that previously took the fallback path, the moved operation could already trigger undefined behavior. Selecting the fallback afterward would not undo that execution.

This distinction explains why speculative execution of an unselected poison-producing addition can be legal while speculative execution of an unguarded division can be illegal. The instruction's precise semantics determine the answer.

#### Undef and freeze

Undef represents an unspecified value whose uses need not agree. A regular function parameter, by contrast, denotes the supplied value consistently within the execution, absent special values. Freeze takes an undef or poison operand and chooses a concrete value that remains stable across uses of that freeze result.

```llvm
define i1 @stable(i32 %x) {
entry:
  %v = freeze i32 %x
  %same = icmp eq i32 %v, %v
  ret i1 %same
}
```

For a concrete x, freeze preserves x. If x is poison or undef, the chosen value is arbitrary but both operands of the comparison refer to that same frozen result. The comparison is true. Two separate freeze instructions need not make the same choice.

Freeze cannot recover an intended value that was lost through an invalid computation. It is useful when the permitted semantics allow an arbitrary stable choice.

#### Refinement

An optimization may remove nondeterministic choices permitted by the original program. It must not introduce behavior forbidden for an execution where the original was defined. This directional relationship is called refinement.

Removing nsw from an addition can make the result more defined. Adding nsw can introduce poison on an input where the original wrapped. An argument about equality of ordinary mathematical results is insufficient to justify the second change.

When reviewing a transformation, identify the operations that can produce poison or immediate undefined behavior, then follow their uses. Pay particular attention to newly executed operations, branch conditions, memory addresses and attributes. The [LLVM language reference](https://llvm.org/docs/LangRef.html#poison-values) supplies the version-specific instruction rules.


#### Why a select is not a bitwise operation

A select can prevent poison in an unselected value from propagating. A bitwise operation generally propagates poison from either operand. This matters when replacing control-dependent logic with arithmetic.

```llvm
define i1 @choose_false() {
entry:
  %r = select i1 false, i1 poison, i1 false
  ret i1 %r
}

define i1 @combine_false() {
entry:
  %r = and i1 false, poison
  ret i1 %r
}
```

The first function selects false. The second computes poison under the instruction's propagation rules. An optimizer may refine a poison result to a concrete value, so optimized output can look more defined than the original instruction. That does not make the two source expressions interchangeable in both directions.

A branch on poison triggers undefined behavior. Replacing a defined false condition with poison can therefore introduce undefined behavior in a surrounding function. The legality of a rewrite depends on the values that can occur and on the direction of the transformation.

#### Following a promise through a branch

Suppose a function checks that a signed i8 value lies between 0 and 100, then adds one on the accepted path. Every accepted value has a signed sum between 1 and 101. This range fits in i8, so an nsw addition on that path has a justification.

If the addition is moved before the check, it can produce poison for other inputs. Whether this is legal depends on how that poison is used. A select can discard an unselected poison value, while a branch on a comparison of that value can trigger undefined behavior. A pass must follow the uses and the control-flow conditions together.

#### Analytical synthesis

A violation of an arithmetic promise may produce poison without immediately triggering undefined behaviour. The consequences depend upon subsequent uses, and a transformation which introduces a new observation of poison may invalidate an otherwise plausible argument.

---

**[← Previous](#chapter-17) · [Index](#reading-index) · [Next →](#chapter-19)**

**[Back to volume contents](#volume-contents)**

---

## Chapter 19

**[LLVM · Formal academic edition](#reading-index) / 19 · Alias analysis and memory effects / Entry 20 of 35**

**[← Previous](#chapter-18) · [Index](#reading-index) · [Next →](#chapter-20)**

---

### 19 · Alias analysis and memory effects

**Stage** — A · Advanced study

The analysis of memory is complicated by the possibility that several pointers designate overlapping storage. An optimizer needs evidence about those accesses before moving a load, eliminating a store or reusing an earlier value.

#### A load across a store

```llvm
define i32 @difference(ptr %p, ptr %q) {
entry:
  %before = load i32, ptr %p, align 4
  store i32 9, ptr %q, align 4
  %after = load i32, ptr %p, align 4
  %delta = sub i32 %after, %before
  ret i32 %delta
}
```

Assume valid aligned accesses to ordinary memory. If p and q refer to the same i32 object, the store changes the value read by the second load. If their accessed byte ranges are disjoint, the second load reads the same value as the first and the difference is zero. Distinct SSA pointer names alone establish neither case.

For a concrete same-object execution, let the initial value be 4. The first load reads 4, the store writes 9, the second load reads 9 and the result is 5. Replacing the second load with the first would incorrectly return zero.

#### Querying locations

LLVM alias analysis considers memory locations in relation to access size and the available information about pointers. NoAlias establishes disjointness for the query. MustAlias indicates the same starting location. PartialAlias describes known overlap without identical starting locations. MayAlias is conservative when the available information cannot establish a stronger answer.

Access size matters. A four-byte load starting at offset zero overlaps a four-byte store starting at offset two. Different addresses can therefore overlap. A one-byte store at offset eight would be disjoint from that load when the offsets refer to the same valid object.

The query result is only part of a legality argument. Volatile operations have observable access requirements, and atomics have ordering rules. A pass must account for those semantics before deleting or moving operations.

#### Calls and effects

A call may modify memory even when its result is unused. It may write through a pointer argument, access global state or interact with other observable resources. LLVM attributes can summarize relevant effects, but an incorrect summary can make an otherwise reasonable optimization unsound.

Consider a load from p, a call to update(q), and another load from p. If the call may write through q and p may alias q, the second load cannot generally be replaced by the first. If analysis establishes that the call cannot modify p's location, reuse may become legal, subject to the other access rules.

#### MemorySSA

MemorySSA organizes potential memory dependencies into a graph. A MemoryDef represents an operation that may modify memory or impose relevant ordering. A MemoryUse represents a read-like access. A MemoryPhi merges incoming memory states at control-flow joins.

Imagine a store to p followed by a store to q and then a load from p. The memory graph can connect the load to the later store as a potential clobber. A walker can consult alias information to skip the store to q if it cannot affect p, then reach the earlier store. The memory graph organizes the search, while alias analysis supplies location-specific evidence.

MemorySSA is not a separate SSA value for every byte. A memory definition can affect many locations, and a potential clobber is not proof of an actual overlap. Transformations must update the representation or invalidate it when their changes require that.

#### Limits of inference

The meaning of a noalias contract depends upon where and how it is attached. It is not a blanket assertion that every pointer in a function is distinct. Frontends must establish the contract before emitting it.

When an optimization fails to occur, inspect the actual accesses and call effects. A conservative result can be correct even if a particular execution happens to use disjoint objects. Improving precision requires evidence valid for all executions covered by the transformation.


#### Following a potential clobber

Consider two stores followed by a load. All accesses in this example are valid, aligned, ordinary i32 accesses.

```llvm
define i32 @last(ptr %p, ptr %q) {
entry:
  store i32 4, ptr %p, align 4
  store i32 9, ptr %q, align 4
  %v = load i32, ptr %p, align 4
  ret i32 %v
}
```

If p and q designate the same i32, the result is 9. If the accessed ranges are disjoint, the result is 4. When overlap is possible, forwarding 4 unconditionally is unsound. If the ranges partially overlap, the resulting bytes depend on the target's byte order and the overlapping region.

A MemorySSA view can represent the first store as a memory definition, the second as another definition and the load as a use. A clobber query for the load asks which preceding definition may affect its location. If alias analysis proves the second store disjoint, a walker can skip it and reach the first store. Otherwise the second store remains a possible clobber.

The graph alone does not prove that a load can be replaced by a stored value. A forwarding transformation also needs compatible access sizes and types, the right reaching definition on every path and the relevant ordering rules. A store on only one arm of a branch cannot supply the value on the other arm.

#### Conservatism in practice

An analysis can return MayAlias even when a particular run uses different allocations. The transformation must be correct for all inputs allowed by the function's contract. A conservative answer can prevent an optimization while remaining correct.

Suppose the function has a branch that stores through q only on one path. At the join, the memory state can merge the path with the store and the path without it. A query must account for both incoming states. If q cannot alias p, both paths can lead back to the same relevant store. If q may alias p, the paths can produce different values and a single unconditional replacement needs more evidence.

Pointer inequality is insufficient for arbitrary byte ranges. A four-byte access beginning at offset 0 overlaps a four-byte access beginning at offset 2. A proof must describe the locations and sizes actually accessed.

#### Analytical synthesis

The safety of reusing a load depends upon the intervening operations and the locations they may affect. An inconclusive alias result leaves the possible dependence in place, even if the particular execution under observation happens to use distinct allocations.

---

**[← Previous](#chapter-18) · [Index](#reading-index) · [Next →](#chapter-20)**

**[Back to volume contents](#volume-contents)**

---

## Chapter 20

**[LLVM · Formal academic edition](#reading-index) / 20 · Loop analysis / Entry 21 of 35**

**[← Previous](#chapter-19) · [Index](#reading-index) · [Next →](#chapter-21)**

---

### 20 · Loop analysis

**Stage** — A · Advanced study

A loop introduces a path by which control may return to a previously visited block. LLVM's loop analyses identify natural loops with headers and back edges. A loop header dominates the blocks belonging to the natural loop.

A loop may contain an induction variable that changes by a fixed amount on each iteration. Scalar Evolution can describe some such values symbolically. A simple sequence starting at zero and increasing by one can be represented as a recurrence.

Loop-invariant code motion can move computations out of a loop when the operands and semantics permit it. An invariant expression is not automatically safe to execute before the loop. A loop with zero iterations would previously have skipped the expression entirely.

Loop transformations also affect exits, phi nodes and cached analyses. Tracking these relationships is as important as changing the instruction that motivated the transformation.

#### A simple recurrence

An index beginning at zero and increasing by one yields the sequence 0, 1, 2, 3 and so forth. Scalar Evolution can represent some induction variables as recurrences, subject to the IR's arithmetic semantics.

```llvm
%i = phi i32 [ 0, %entry ], [ %next, %body ]
%next = add i32 %i, 1
```

These instructions belong in different blocks of a complete loop. The phi selects the initial value on entry and the updated value on the back edge. The recurrence alone does not determine the trip count. The exit condition and possible wraparound also matter.

A loop-invariant load may appear safe to move outside the loop because its address does not change. A store inside the loop may alter the loaded bytes. Even without such a store, moving the load before a zero-trip loop can introduce an invalid access. Both memory dependence and execution conditions matter.

#### Trip counts and exit conditions

Consider a loop that starts i at zero, tests i less than n, and increments i by one. For a small positive n, the body executes n times. For n equal to zero, it executes no times.

```llvm
define i32 @sum_indices(i32 %n) {
entry:
  br label %test
test:
  %i = phi i32 [ 0, %entry ], [ %next, %body ]
  %sum = phi i32 [ 0, %entry ], [ %updated, %body ]
  %more = icmp slt i32 %i, %n
  br i1 %more, label %body, label %exit
body:
  %updated = add i32 %sum, %i
  %next = add i32 %i, 1
  br label %test
exit:
  ret i32 %sum
}
```

For n equal to 4, the body adds 0, 1, 2 and 3, returning 6. The sum uses wrapping i32 arithmetic. The mathematical formula n(n-1)/2 needs care if used as a replacement, because intermediate multiplication can overflow at a different point from the original computation.

#### Loop transformations

Unrolling duplicates part of the loop body to reduce branch overhead and expose independent operations. An unrolled loop must handle counts that are not multiples of the unroll factor. A remainder loop or guarded tail can process the final iterations.

A transformation must preserve exits and any effects performed by the body. Moving a load outside a loop can be invalid when the loop executes zero times and the pointer is not valid for a load. A guard can sometimes make the motion legal, at the cost of additional control flow.

Scalar Evolution can derive symbolic properties of induction variables. Its conclusions depend on predicates and overflow assumptions. A recurrence describing an index does not by itself prove that every access using that index is within bounds.

#### Deriving a loop's behavior

For the sum-indices function, the loop header carries two values. At entry, the index and sum are both zero. After one body execution, the index is one and the sum remains zero. After the next execution, the index is two and the sum is one. The next execution produces index three and sum three.

| Header visit | Index | Sum | Continue when n = 3 |
| --- | ---: | ---: | --- |
| 1 | 0 | 0 | yes |
| 2 | 1 | 0 | yes |
| 3 | 2 | 1 | yes |
| 4 | 3 | 3 | no |

An invariant is a statement that holds at each relevant point. Here, for the small nonoverflowing example, the sum at the header is the sum of the integers strictly below the current index. Initialization establishes the invariant. One body execution adds the current index and increments it, preserving the statement. The exit condition then connects the invariant to the result.

#### Fixed-width arithmetic

The sum in the actual IR has a fixed width, whilst a mathematical account may express its value by a congruence. A mathematical proof can instead state that the accumulated value is congruent to the mathematical sum modulo 2 to the power 32. This formulation accommodates wrapping arithmetic.

Replacing the loop with a closed formula requires care. Multiplication followed by division in a fixed-width type may lose information before division. A wider intermediate or another justified formulation may be required.

Loop transformations use these facts to reason about iteration counts and dependencies. A correct transformation must account for zero iterations, exits and arithmetic constraints as well as the common positive case.

#### Identifying a natural loop

Suppose entry branches to header, header branches to body or exit, and body branches back to header. Header dominates body. The edge from body to header is a back edge, and the natural loop includes the header and blocks that can reach the back-edge source without passing through the header again.

A loop may have several back edges or exits. A control-flow graph can also be irreducible, with a cyclic region entered at multiple points. Such a region does not necessarily have a single dominating header and cannot simply be treated as one natural loop.

#### Induction and trip counts

```llvm
define i32 @sum(ptr %a, i64 %n) {
entry:
  br label %header
header:
  %i = phi i64 [ 0, %entry ], [ %next, %body ]
  %acc = phi i32 [ 0, %entry ], [ %sum, %body ]
  %more = icmp ult i64 %i, %n
  br i1 %more, label %body, label %exit
body:
  %p = getelementptr i32, ptr %a, i64 %i
  %v = load i32, ptr %p, align 4
  %sum = add i32 %acc, %v
  %next = add i64 %i, 1
  br label %header
exit:
  ret i32 %acc
}
```

Assume n is a valid array length and the pointer supports each access. The induction variable starts at zero and increases by one on each body execution. With n equal to three, the body visits indices 0, 1 and 2, then the header exits at 3. With n equal to zero, the body never executes and the result is zero.

Scalar evolution can describe certain values as recurrences, including an initial value and a step. Its ability to derive a trip count depends on the exit condition and facts about overflow. A syntactically simple increment is insufficient when wraparound could change termination.

Loop transformations must also respect memory dependencies. Unrolling replicates body operations and reduces branch overhead, but increases code size. Vectorization can combine iterations when the dependence and numerical rules allow it. The fact that two iterations use different indices does not establish independence if their pointers can overlap.


#### Deriving a trip count

Take a loop with an integer induction variable initialized to 2, incremented by 3 and tested against 12 before each iteration. Assume mathematical integer arithmetic, or a fixed-width representation for which the relevant operations do not overflow.

The body sees 2, 5, 8 and 11. The next value is 14, which fails the test. There are four body executions. For an initial value a, positive step d and strict upper bound b, the count under these assumptions is zero when a is at least b. Otherwise it is the ceiling of (b − a) / d.

The assumptions are part of the derivation. A signed comparison and an unsigned comparison can disagree on the same bits. A wrapping increment can invalidate the monotonicity argument. An early exit from the body can shorten the actual execution. Scalar evolution represents supported recurrences and derives facts only where its reasoning applies.

#### Dependences between iterations

Consider a loop assigning `a[i] = a[i - 1] + 1` for increasing i, starting at 1. Iteration i reads the value written by iteration i − 1. With initial a[0] equal to 10, the next values become 11, 12 and 13. Computing all iterations independently from the original array could give different results.

A loop that writes `out[i] = in[i] + 1` can be easier to vectorize when the relevant input and output ranges are disjoint. If out overlaps in, the relationship between iterations may change. A compiler can sometimes use a runtime overlap check and select a safe scalar path when the vectorized path's assumptions do not hold.

#### Unrolling and its remainder

For a loop of ten elements and an unroll factor of four, two full groups cover indices 0–3 and 4–7. A remainder handles 8 and 9. The transformed loop must avoid loading indices 10 and 11. For fewer than four elements, the full-group loop may execute zero times.

Unrolling can reduce branch overhead and expose independent operations. It can also increase code size and register pressure. A legality argument establishes that the same required effects occur in the correct order. A cost model then estimates whether the larger body is worthwhile.

#### Analytical synthesis

A recurrence describes how an induction value changes between iterations, whilst a trip count depends upon the exit condition and arithmetic assumptions. Unrolling must preserve the work of any remaining iterations and the order of dependent memory effects.

---

**[← Previous](#chapter-19) · [Index](#reading-index) · [Next →](#chapter-21)**

**[Back to volume contents](#volume-contents)**

---

## Chapter 21

**[LLVM · Formal academic edition](#reading-index) / 21 · The new pass manager / Entry 22 of 35**

**[← Previous](#chapter-20) · [Index](#reading-index) · [Next →](#chapter-22)**

---

### 21 · The new pass manager

**Stage** — A · Advanced study

The new pass manager coordinates transformations with the analyses whose results they require. Analyses compute facts about an IR unit. Transformations may change that unit and must communicate which analysis results remain valid.

A function pass runs on a function. A module pass can inspect or modify the containing module. Adaptors connect passes operating at different levels, allowing a module pipeline to run a function pipeline over individual functions.

A pass that changes no IR can preserve analyses. A pass that modifies the control-flow graph should invalidate any analysis it cannot update correctly. Incorrect preservation may cause a later pass to act on stale facts.

When debugging a pipeline, record the ordered pass names and LLVM version. The same transformation can behave differently when an earlier pass changes the shape of the input.

#### Reading a nested pipeline

A pipeline can contain a module-level pass and a function-level pass. An adaptor applies the function pipeline to functions in the module.

```sh
opt -S -passes='function(instcombine,simplifycfg)' input.ll -o output.ll
```

Here the function pipeline first combines instructions and then simplifies control flow. The command assumes a compatible LLVM installation. Inspect the resulting function to see which computations and blocks remain.

Analysis managers cache results so passes can reuse expensive work. A pass returning `PreservedAnalyses::none()` tells the manager not to assume cached analyses remain valid. This conservative choice is useful during development. More precise preservation requires establishing that the analysis remains correct after the change.

#### Pipeline scope and analysis lifetime

The scope of a transformation determines the IR unit which it may inspect and modify. A function pass works on one function. A module pass can reason about global variables and relationships between functions. Adaptors connect these scopes.

```sh
opt -S -passes='function(instcombine,simplifycfg)' input.ll -o output.ll
```

The function pipeline combines instructions and then simplifies control flow. A constant comparison exposed by the first pass may allow the second to remove a branch. The output is the result of the whole pipeline, so inspecting it alone may hide which pass made a particular change.

#### Preserving analyses

A dominator tree describes the current control-flow graph, and an edge redirection may render the former tree incorrect. If a pass redirects an edge, the old tree may become incorrect. The pass can update the tree using appropriate utilities or invalidate it so that the analysis manager recomputes it.

A conservative pass can return `PreservedAnalyses::none()` after a change. A pass that makes no changes can return `PreservedAnalyses::all()`. More selective preservation can reduce recomputation, but it requires an argument for each preserved analysis.

Analysis lifetime matters during development. A stale result can make a later pass appear to be the source of a bug. The earlier pass may have changed the graph without invalidating the cached result. Compare pipelines with and without the earlier transformation and inspect the preservation claims.

The cost of recomputation is a performance concern. Correctness comes first. Once the transformation is stable, measure analysis cost before introducing more complex preservation logic.

#### How analysis invalidation works

Imagine a function with blocks entry, left, right and join. A dominator analysis computes that entry dominates join. Neither left nor right dominates join because each can be bypassed. A transformation then proves that the right edge is unreachable and removes it. The remaining path to join now passes through left.

The old dominator tree is conservative for some questions but no longer describes the current graph. Another transformation that assumes the tree is exact can make an incorrect decision. The first pass must either update the tree or invalidate it.

The new pass manager associates analysis results with IR units. A pass requests an analysis through the appropriate analysis manager. The manager can reuse a cached result or compute a new one. After a transformation, the preservation result informs the manager which cached analyses can remain.

Preservation concerns the analysis's contract. Changing an arithmetic instruction may leave the control-flow graph unchanged, but a value-based analysis can still become invalid. Conversely, a pass that updates a dominator tree correctly may preserve that analysis despite changing edges.

#### Connecting pass scopes

A module contains functions, and a function contains basic blocks. A module pass may need information across functions. A function pass operates on one function. Adaptors bridge these scopes. The pipeline expression `function(instcombine,simplifycfg)` runs the function pipeline over functions in a module.

The order matters. An instruction simplification can expose a constant branch that control-flow simplification removes. Reversing the order may leave work for a later pass. The final result can be equivalent while the intermediate states differ.

For a custom pass, begin with conservative invalidation. Once correctness is established, measure whether recomputing analyses matters. Selective preservation is an optimization of the compiler itself and requires its own correctness argument.

#### Following the analysis cache

A function analysis manager caches results keyed by function and analysis type. When a pass requests a dominator tree, the manager can compute it on demand or return a valid cached result. The next transformation receives the same manager and can request that analysis again.

Suppose a pass splits an edge in the control-flow graph. A cached dominator tree may no longer describe the function. The pass must update the tree or allow invalidation. Returning a preservation claim is part of the transformation's correctness contract.

A pass that changes only an arithmetic operand may leave dominance unchanged. It can potentially preserve the dominator tree while invalidating analyses that depend on value facts. The correct preservation set follows from each analysis's contract.

#### Adaptors and nesting

A module pipeline can run a function pipeline through a function adaptor. A function pipeline can run loop passes through a loop adaptor. The nesting determines the IR unit and analysis manager supplied to each pass.

```sh
opt -passes='function(mem2reg,instcombine,simplifycfg)' \
  -debug-pass-manager -disable-output pipeline.ll
```

The diagnostic output shows the pass and analysis execution order for the installed version. It is useful for understanding why an analysis runs again after a transformation. The command expects the module from chapter 10 in pipeline.ll.

Cross-level analysis access has restrictions. A function pass cannot freely mutate arbitrary other functions or assume that a module analysis is available for recomputation. Adaptors and proxies coordinate these boundaries. These restrictions help maintain valid caches and support predictable execution.


#### An analysis result is a cached claim

Suppose a function analysis computes a dominator tree. A transformation requests it, uses the tree to identify a legal replacement and changes an operand without changing the control-flow graph. The tree can remain valid because dominance depends on paths between blocks. A value-range analysis may need invalidation because the operand changed.

Now suppose a second transformation adds an edge from entry directly to a join. A definition that previously dominated the join may no longer do so. Reusing the old tree can make an illegal replacement appear valid. The pass must update the tree or allow the analysis manager to recompute it.

PreservedAnalyses is the return value that communicates the transformation's preservation claim. Returning none is conservative. Returning all after a mutation is justified only if every relevant cached analysis remains valid. A pass can preserve a particular analysis when its contract permits it.

#### Follow a nested pipeline

Consider a module containing two functions. A module pass manager can invoke a function pass manager through an adaptor. The function manager then runs its passes on one function at a time.

```sh
opt -passes='function(mem2reg,instcombine,simplifycfg)' \
  -debug-pass-manager -disable-output input.ll
```

For each eligible function, promotion may replace suitable local memory with SSA values. Instruction combining then simplifies operations, and control-flow simplification can remove unnecessary branches. The diagnostic trace records pass and analysis activity in the installed LLVM version.

A loop pass has a narrower scope and receives analyses appropriate to the loop and its containing function. Loop transformations can change the loop structure itself. The pass must keep the loop manager's view consistent with those changes. This is why loop pass APIs carry additional update machinery.

#### Analysis dependencies

An analysis may depend upon another analysis, so that invalidation of the latter can affect the former. If a transformation invalidates a prerequisite, a dependent result may also require invalidation. LLVM's analysis infrastructure gives results a way to participate in this process.

The practical rule is to identify the facts a result actually stores. A tree of control-flow relationships has different dependencies from an analysis of memory effects. A pass that only changes arithmetic can leave one valid while invalidating the other.

A transformation can also maintain an analysis incrementally. For example, a dominator-tree updater can record changes to control-flow edges. Incremental maintenance can save recomputation, but it becomes another correctness obligation. Start with conservative invalidation and measure before introducing a more complicated update strategy.

#### Reading pass behavior

Use `opt -print-passes` to inspect available names. A pipeline name may be accepted at one IR level and require an adaptor at another. When a pass appears to do nothing, inspect the input for its prerequisites and for attributes such as optnone that can affect execution.

The debug trace describes execution order. To study the actual rewrite, inspect IR at the relevant boundary. A pass can run and make no change, or make a change that later passes erase. Keep these observations separate when diagnosing pipeline behavior.

#### Analytical synthesis

The scope of an analysis is tied to the IR unit it describes. When a transformation alters that unit, its preservation claim determines which cached results may still be used and which must be recomputed.

---

**[← Previous](#chapter-20) · [Index](#reading-index) · [Next →](#chapter-22)**

**[Back to volume contents](#volume-contents)**

---

## Chapter 22

**[LLVM · Formal academic edition](#reading-index) / 22 · Building a small frontend / Entry 23 of 35**

**[← Previous](#chapter-21) · [Index](#reading-index) · [Next →](#chapter-23)**

---

### 22 · Building a small frontend

**Stage** — A · Advanced study

A small frontend may represent the constructs of its source language in a tree distinct from the LLVM representation. The syntax tree describes source constructs. A code generator visits those constructs and emits IR while maintaining an environment of bindings.

For a binary expression, emit the left and right operands in the order required by the source language. Check their types before selecting an operation. The resulting LLVM value can be returned to the visitor for use by the enclosing expression.

A conditional expression requires additional blocks and a merge. The emitter must record the actual predecessor of each incoming value. Nested conditionals can change that predecessor during recursive emission.

Keep semantic diagnostics attached to source locations. A malformed source program should produce a useful language-level diagnostic. Invalid IR after successful semantic checking normally indicates a compiler defect.

#### Lowering a conditional

A frontend for an expression language can represent an if-expression using three new blocks after the condition. It emits a conditional branch, generates each arm and connects the resulting blocks to a merge.

```llvm
define i32 @absolute(i32 %x) {
entry:
  %negative = icmp slt i32 %x, 0
  br i1 %negative, label %neg, label %keep
neg:
  %n = sub i32 0, %x
  br label %merge
keep:
  br label %merge
merge:
  %r = phi i32 [ %n, %neg ], [ %x, %keep ]
  ret i32 %r
}
```

This function uses wrapping subtraction. For the minimum signed value, the result cannot represent the mathematical absolute value in the same signed width. A source language that traps or uses larger integers needs different lowering. The frontend's semantic rules determine the correct implementation.

#### An expression language from source to IR

Consider a small language with integer literals, variables, addition and conditional expressions. Its semantics specify 32-bit wrapping arithmetic and evaluation of only the selected conditional arm. These choices determine the IR an emitter may produce.

The expression `if x < 0 then 0 - x else x` can lower to a branch and phi.

```llvm
define i32 @magnitude(i32 %x) {
entry:
  %negative = icmp slt i32 %x, 0
  br i1 %negative, label %neg, label %keep
neg:
  %n = sub i32 0, %x
  br label %merge
keep:
  br label %merge
merge:
  %result = phi i32 [ %n, %neg ], [ %x, %keep ]
  ret i32 %result
}
```

For x equal to -4, the negative arm computes 4. For x equal to 4, the keep arm supplies 4. The minimum signed value remains the same bit pattern after wrapping subtraction. A language that promises an unbounded mathematical absolute value would need a different representation.

#### Emitter state

An emitter ordinarily maintains a current function, an insertion block and an environment of source bindings. Recursive generation can change the insertion block. In particular, a nested conditional may create its own merge block. The outer conditional must record the actual block from which the inner expression exits.

Keep type checking separate enough that the emitter receives resolved names and compatible types. If a source expression is invalid, report the source location before constructing malformed IR. Verify each generated function during development to catch structural defects close to their origin.

A reference interpreter for the same small language can serve as a behavioral comparison. Its arithmetic and evaluation order must match the language specification. A discrepancy is meaningful only when both implementations are given a defined input.

#### Building an emitter around an explicit tree

A small frontend can represent expressions as a tagged tree. Each node has a kind and the information needed for that kind. A literal contains a value. A name contains a binding identifier. An addition contains two child expressions.

A recursive emitter returns an LLVM value for each expression. For a literal, it constructs a constant. For a name, it consults the current environment. For addition, it emits the two children and creates an add instruction in the current block. The source language determines the order in which the children are evaluated.

```text
emit(Add(left, right), environment, builder):
    a = emit(left, environment, builder)
    b = emit(right, environment, builder)
    return builder.add(a, b)
```

This pseudocode assumes type checking has established compatible operand types and that the language evaluates left before right. The builder carries the current insertion point. The returned value represents the result of this expression, not a mutable source variable.

#### Conditional expressions

A conditional changes the control-flow state of the emitter, since the condition and alternatives occupy distinct blocks. Emit the condition in the current block, then branch to separate blocks for the two arms. Emit each arm and record the block where it finishes. If an arm falls through, branch from that final block to the merge.

The merge receives a phi with one value for each incoming edge. An arm that returns from the function does not contribute an edge to the merge. Nested expressions may create additional blocks, so the original arm's entry block is not necessarily its final predecessor.

#### Separating errors

Resolve names and validate types before emitting IR where practical. A source-level error should identify the source span and explain the violated rule. A verifier failure after semantic checking points toward a compiler implementation defect. Keep a small interpreter for the language's defined semantics when comparing behavior, including integer overflow and evaluation order.

#### Extending the expression compiler

Chapter 07's executable frontend handles straight-line arithmetic. Adding a conditional requires a representation for the condition and both arms, a type rule for the condition, and a control-flow-aware emitter. A parser alone cannot implement conditional evaluation.

Consider a source expression that calls one of two functions depending on a condition. The emitter should branch before emitting the calls into their respective blocks. If it emits both calls and selects between their results, both calls occur. That changes behavior whenever the unselected call has an observable effect.

#### Builder state

An IR builder has an insertion point. When recursively emitting a nested conditional, the insertion point can move from the original branch block to an inner join. The outer conditional must use the block that actually reaches its join as the phi predecessor.

A useful emitter contract returns the generated value and records whether control flow still continues. A branch ending in a return has no outgoing edge to the join. It therefore contributes no incoming phi value. If neither branch continues, the enclosing expression cannot produce a value in a reachable join.

#### Mutable locals and promotion

An implementation can allocate local slots in the entry block, initialize them with stores and emit loads for reads. This approach delegates much of SSA construction to promotion. It still needs a scope environment that maps each declaration to the correct slot.

A local whose address escapes to a call may remain in memory because the call can observe or modify it. Promotion is an optimization opportunity, not a language correctness requirement. The initial IR must already implement the source semantics when run without promotion.


#### Lowering nested control flow

A frontend must track where it is currently emitting instructions. Consider a source expression with an outer conditional whose true arm contains another conditional. Each arm may create blocks of its own.

The outer true arm begins in outer.true. The inner conditional branches to inner.yes or inner.no, then joins at inner.join. The outer arm reaches outer.join from inner.join. The phi at outer.join therefore names inner.join as the predecessor for the true-arm result.

```llvm
define i32 @nested(i1 %a, i1 %b, i32 %x) {
entry:
  br i1 %a, label %outer.true, label %outer.false
outer.true:
  br i1 %b, label %inner.yes, label %inner.no
inner.yes:
  %up = add i32 %x, 1
  br label %inner.join
inner.no:
  %down = sub i32 %x, 1
  br label %inner.join
inner.join:
  %inner = phi i32 [ %up, %inner.yes ], [ %down, %inner.no ]
  br label %outer.join
outer.false:
  br label %outer.join
outer.join:
  %result = phi i32 [ %inner, %inner.join ], [ 0, %outer.false ]
  ret i32 %result
}
```

The incoming block for %inner is inner.join. Naming outer.true would be incorrect because that block does not branch to outer.join. A recursive emitter should record the builder's actual insertion block after emitting each arm.

#### Terminating expressions

Some source constructs terminate the enclosing function rather than producing a value for a subsequent merge. An emitter must distinguish an arm that produces a value and continues from one that has already terminated. Adding another branch after a return would create malformed IR.

If one arm terminates, only the continuing arm contributes an edge to the join. If both terminate, there may be no reachable join at all. Represent this outcome explicitly in the emitter's return type or control state. A bare value pointer is insufficient to describe all these cases.

#### Scope and type information

Keep a stack of lexical environments. A binding records the source type and its current representation, such as an SSA value or a slot. On entering a scope, push a frame. On leaving, pop it. Lookup proceeds from the innermost frame outward.

A type-checking pass can resolve names and validate branch result types before IR emission. For a conditional expression, the language must specify how the arm types are reconciled. A compiler might require identical types or insert an allowed conversion. LLVM's phi requires compatible incoming types, but the verifier cannot choose the source language's conversion policy.

#### Testing the translation boundary

Compare the source interpreter and compiled function on inputs that exercise each branch, including nested branches and shadowed bindings. For effectful expressions, compare the order and number of effects as well as the result. A test that only checks the final integer can miss an extra call whose return value was discarded.

The runnable expression frontend in chapters 07 and 08 covers straight-line arithmetic. The nested example here shows the additional control-flow state needed to extend that design.


#### Short-circuit evaluation

Consider a language in which logical and evaluates its right operand only when the left operand is true. If both operands call functions, the order and number of calls are part of the language's behavior.

```llvm
declare i1 @left()
declare i1 @right()

define i1 @both() {
entry:
  %a = call i1 @left()
  br i1 %a, label %evaluate, label %join
evaluate:
  %b = call i1 @right()
  br label %join
join:
  %result = phi i1 [ false, %entry ], [ %b, %evaluate ]
  ret i1 %result
}
```

When left returns false, control moves directly to join. The phi supplies false without calling right. When left returns true, the evaluate block calls right and its result reaches join.

A frontend that emits both calls in entry and then computes an LLVM and instruction would call right on both paths. The resulting IR could verify successfully while violating the source language's short-circuit rule.

The same lowering strategy extends to an expression on the right that creates its own blocks. After recursively emitting that expression, record the final continuing block and use it as the phi predecessor. If the expression terminates control flow, it contributes no edge to the join.

This example also illustrates a semantic boundary in testing. Comparing only the returned boolean can miss the extra call when right has an observable effect. A source interpreter and compiled execution can instead record the call sequence as well as the result.

#### Analytical synthesis

The emitter must maintain both the current insertion point and the environment in which source names are interpreted. Nested conditionals make the distinction especially important, since recursive emission may change the block from which a value reaches a merge.

---

**[← Previous](#chapter-21) · [Index](#reading-index) · [Next →](#chapter-23)**

**[Back to volume contents](#volume-contents)**

---

## Chapter 23

**[LLVM · Formal academic edition](#reading-index) / 23 · Linking and JIT compilation / Entry 24 of 35**

**[← Previous](#chapter-22) · [Index](#reading-index) · [Next →](#chapter-24)**

---

### 23 · Linking and JIT compilation

**Stage** — A · Advanced study

Compilation may yield a relocatable object or generate executable code within an existing process. In either case, a function that refers to another definition needs a way to find that definition. Linking establishes those connections under the platform's symbol and relocation rules.

#### From an external reference to an address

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

#### Link-time optimization

Separate compilation ordinarily limits the information available about other files. Link-time optimization can retain IR until the linker has additional information about definitions, references and visibility. An optimizer may then inline a helper across a former translation-unit boundary or remove an unneeded definition when the linking rules allow it.

The linker and optimizer cooperate because symbol visibility and possible replacement affect which transformations are legal. Full LTO and ThinLTO organize the work differently. ThinLTO uses summaries and selective importing to support scalable cross-module optimization. The choice affects build cost and available optimization context.

#### A JIT with ORC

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

#### Resolving external symbols

If the generated function calls a host helper, its IR declaration supplies a signature. The JIT also needs a definition or a configured symbol resolver. A missing definition can cause materialization to fail during lookup. The embedding application must ensure that a resolved address has the expected ABI.

An external symbol can be exposed through a definition in a JIT library or through a process symbol generator when the platform makes that symbol available. Dynamic symbol visibility and name mangling matter. C linkage can simplify the naming boundary for C++ helpers, but it does not remove the need to match signatures.

#### Resource lifetime

An address into generated code remains valid only whilst the corresponding resources remain allocated and executable. ORC resource trackers can group definitions for removal. An application replacing compiled functions must coordinate removal with callers that may still be executing the old code.

For example, a service can publish a new function while retaining ownership of the old compilation until its active callers finish. A synchronization and ownership scheme must make that guarantee explicit. A successful lookup establishes that the symbol was available at lookup time.

#### Connecting the two paths

An object linker and a JIT both resolve references and arrange code and data according to target rules. The JIT additionally manages compilation and executable memory inside an ongoing process. This introduces runtime concerns such as latency, concurrent calls and resource lifetime.

The [ORC design documentation](https://llvm.org/docs/ORCv2.html) describes the underlying layers. The example above demonstrates the narrower in-process path, including the ownership and error boundaries that a larger embedding must handle.

#### Analytical synthesis

Static linking and JIT compilation both require the resolution of references, although the time and manner of resolution differ. In the JIT case, the lifetime of an address remains subject to the lifetime of the resources which contain the generated code.

---

**[← Previous](#chapter-22) · [Index](#reading-index) · [Next →](#chapter-24)**

**[Back to volume contents](#volume-contents)**

---

## Chapter 24

**[LLVM · Formal academic edition](#reading-index) / 24 · Machine-level representation / Entry 25 of 35**

**[← Previous](#chapter-23) · [Index](#reading-index) · [Next →](#chapter-25)**

---

### 24 · Machine-level representation

**Stage** — A · Advanced study

LLVM IR represents values and control flow, whilst machine IR makes the constraints of the target instruction set explicit. Machine IR describes target instructions, virtual and physical registers, operand constraints, memory references and machine blocks. Its serialized form is called MIR. A function can remain in machine representation through several passes while its register and instruction properties change.

#### Read a real selected function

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

#### Read the same value across a call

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

#### Reading the surrounding metadata

A MIR file may contain several YAML documents, including embedded IR which supplies names for source values and memory references. The machine-function document records properties such as register classes, frame objects and live-ins. A frame object can represent a local allocation or spill slot. Its purpose follows from the instructions that access it.

Machine instructions can carry implicit uses, definitions, register masks and memory operands. These are part of the machine-level contract. A transformation that edits only explicit operands can accidentally discard a flag dependency or a call clobber.

#### Reproducing and comparing snapshots

The [target lab](../T72-llvm/examples/target-lab/README.md) records how the snapshots were generated. With llc, use the same triple and CPU when comparing pass boundaries. Pass names and MIR syntax can change across LLVM releases. Chapter 25 explains how allocation changes the call example.

#### Analytical synthesis

A machine representation records such matters as virtual registers, operand constraints and memory references. Comparison of snapshots is most informative when the compilation stage and target are fixed, since each stage may alter the representation.

---

**[← Previous](#chapter-23) · [Index](#reading-index) · [Next →](#chapter-25)**

**[Back to volume contents](#volume-contents)**

---

## Chapter 25

**[LLVM · Formal academic edition](#reading-index) / 25 · Register allocation / Entry 26 of 35**

**[← Previous](#chapter-24) · [Index](#reading-index) · [Next →](#chapter-26)**

---

### 25 · Register allocation

**Stage** — A · Advanced study

Register allocation assigns the values required by a computation to a finite supply of physical registers. A value is live where some future path may use its current contents. Two values whose live ranges interfere cannot occupy the same overlapping physical register at that point. The allocator must also satisfy register classes, tied operands and calling-convention constraints.

#### Trace a value through a call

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

#### Derive liveness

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

#### Interference and tied operands

Suppose a and b feed c = a + b, and a is needed again afterward. Immediately before the addition, a and b are live. Immediately afterward, a and c are live. If the instruction can overwrite b, its register can hold c. Overwriting a would destroy a value needed later.

An instruction that ties its destination to its first input may require a copy if that input remains live. Coalescing can eliminate copies when the source and destination can share a register. Merging their live ranges can create new interference, so the decision requires more than observing a copy instruction.

#### Spills and splitting

When no suitable register is available, the allocator may store a value in a spill slot and reload it near a later use. Splitting can keep a frequently used segment in a register while placing another segment in memory. The reload itself needs a register and can create new pressure.

A callee-saved register has a cost too. Saving it once around a function can be cheaper than repeated spills in a hot loop, but that depends on execution frequency and the surrounding allocation. A stack access in final assembly may also be a local object or a register save. Inspect the machine frame information before classifying it as a spill.

#### Compare the two snapshots

Chapter 24 shows the selected and allocated forms of combine. The [selected snapshot](../T72-llvm/examples/target-lab/call-selected.mir) exposes virtual registers and the call mask. The [allocated snapshot](../T72-llvm/examples/target-lab/call-allocated.mir) shows physical assignments. The later assembly adds frame handling. These boundaries explain why allocation output and final assembly need not be identical.

#### Analytical synthesis

Liveness describes the paths along which a value may still be required, and interference constrains which values may share a register. Calls and operand constraints may require copies or spills even where the number of simultaneously live values appears modest.

---

**[← Previous](#chapter-24) · [Index](#reading-index) · [Next →](#chapter-26)**

**[Back to volume contents](#volume-contents)**

---

## Chapter 26

**[LLVM · Formal academic edition](#reading-index) / 26 · ABI and object emission / Entry 27 of 35**

**[← Previous](#chapter-25) · [Index](#reading-index) · [Next →](#chapter-27)**

---

### 26 · Application binary interfaces and object files

**Stage** — A · Advanced study

The distinction between the instruction set and the application binary interface is essential to cooperation between independently compiled components. An application binary interface (ABI) defines agreements that let independently compiled code cooperate. These include argument passing, return values, stack alignment, preserved registers, and the representation of externally visible objects. An object file carries code and data together with symbols and relocation records that a linker can use to connect separately compiled units.

#### Follow an aggregate across a boundary

Consider this C interface on two 64-bit platforms.

```c
#include <stdint.h>

struct Pair {
    uint64_t first;
    uint64_t second;
};

struct Pair make_pair(uint64_t a, uint64_t b) {
    return (struct Pair){a, b};
}
```

Under the System V AMD64 ABI, this ordinary two-eightbyte integer aggregate is classified into two INTEGER components. The arguments arrive in RDI and RSI, and the result is returned in RAX and RDX. Under the Microsoft x64 ABI, this 16-byte aggregate is returned through caller-provided storage. The caller passes its address as a hidden first argument in RCX. The visible arguments move to RDX and R8, and the callee returns the storage address in RAX.

The source signature alone therefore does not tell you the machine signature. A frontend must apply the platform ABI before emitting LLVM IR. On the indirect-return path, LLVM IR commonly represents the return storage with a pointer parameter marked `sret`. The exact attributes and types depend on the frontend and target. The backend then implements the lowered calling convention.

| Interface | System V AMD64 | Microsoft x64 |
| --- | --- | --- |
| First visible argument | RDI | RDX |
| Second visible argument | RSI | R8 |
| Result | RAX and RDX | Memory addressed by RCX, address returned in RAX |

Classification depends on the aggregate's fields and layout. For example, a simple struct containing a double followed by a uint64_t can use SSE and INTEGER classes under System V AMD64. Its result can occupy XMM0 and RAX. Unaligned fields and C++ object semantics can change the decision. Consult the ABI for the actual target and source-language rules.

#### What the object file leaves unresolved

Suppose that a call instruction begins at address 0x1000 and occupies five bytes. If its destination is 0x1100, the signed displacement relative to the next instruction is 0x1100 − 0x1005 = 0xFB. At compilation time the destination may be unknown. An object writer records a relocation so the linker can fill in the field once placement is known.

For ELF, relocation formulas depend on the relocation type. A PC-relative relocation may use S + A − P, where S is the symbol address, A the addend and P the relocation field address. The addend can account for the difference between P and the next instruction address. A PLT-relative relocation can instead refer to the procedure linkage table entry. The linker may also reject an out-of-range displacement or use a target-specific mechanism when available.

#### Read the boundary

With a Clang toolchain, compile the example separately for the two targets and inspect both emitted IR and assembly. Cross-target compilation may require a target sysroot for system headers. A freestanding variant can use unsigned long long on these particular targets after checking its width.

```sh
clang -target x86_64-unknown-linux-gnu -O1 -S -emit-llvm pair.c -o sysv.ll
clang -target x86_64-pc-windows-msvc -O1 -S -emit-llvm pair.c -o win64.ll
clang -target x86_64-unknown-linux-gnu -O1 -c pair.c -o pair.o
llvm-readobj --symbols --relocations pair.o
```

A function returning only its two inputs may need no external relocation. Add a separate externally declared function and call it to observe a reference that the linker must resolve. Compare the symbol table with the relocation entries to distinguish a definition from a reference.

#### Further reading

The [System V AMD64 ABI](https://gitlab.com/x86-psABIs/x86-64-ABI) specifies classification and relocations. Microsoft documents the [x64 calling convention](https://learn.microsoft.com/en-us/cpp/build/x64-calling-convention) and [software conventions](https://learn.microsoft.com/en-us/cpp/build/x64-software-conventions). LLVM's [language reference](https://llvm.org/docs/LangRef.html) defines the IR attributes.

#### Analytical synthesis

The representation of an aggregate and the placement of its arguments depend upon the applicable ABI. Relocations defer the resolution of certain addresses until linking, when the final placement of the relevant symbols is known.

---

**[← Previous](#chapter-25) · [Index](#reading-index) · [Next →](#chapter-27)**

**[Back to volume contents](#volume-contents)**

---

## Chapter 27

**[LLVM · Formal academic edition](#reading-index) / 27 · Regression testing in LLVM / Entry 28 of 35**

**[← Previous](#chapter-26) · [Index](#reading-index) · [Next →](#chapter-28)**

---

### 27 · Regression testing in LLVM

**Stage** — A · Advanced study

LLVM's regression infrastructure permits a small input to be run through a tool and its output examined for a particular property. The goal is to capture a specific property of a transformation or diagnostic.

A test can run an optimization on a small IR file and use FileCheck directives to describe the relevant output. Checks should focus on the behavior under test. Matching incidental temporary names or unrelated instructions can make a test fragile.

Positive checks establish that expected output appears. Negative checks can establish that an unwanted instruction is absent within a defined region. Their scope matters because a negative check between two matches does not automatically cover the entire file.

A regression test for an optimization should preserve the conditions that made the original case important. When legality depends on an overflow flag or an aliasing relationship, include that condition explicitly.

#### How the test runner works

A RUN directive describes the command that the LLVM test runner executes. It substitutes the input filename for %s. The optimizer writes IR to standard output and FileCheck matches the specified patterns in order. CHECK-LABEL identifies a function region. CHECK-NOT excludes a pattern between surrounding positive matches, so the boundaries determine what it protects.

A positive check alone may pass even if an unwanted instruction remains. A negative check before the return can catch that case. Captures such as [[SUM:%.*]] can connect a definition to a later use while tolerating changes to temporary names.

#### Choosing the right layer

An IR regression test is appropriate for an IR transformation, whilst a target-specific issue may require a code-generation test. A target-specific code-generation issue may require running `llc` with an explicit target triple and checking machine output. A frontend diagnostic may require a source file and a compiler diagnostic verification facility.

Keep the smallest input that demonstrates the relevant behavior. Include the target data layout, attributes or flags only when they affect the property being tested. Omitting a necessary condition can make a test meaningless. Retaining unrelated details can make it brittle.

Textual checks protect particular output properties. They can catch a regression in the expected transformation, but they do not establish semantic correctness for all inputs. Combine them with a legality argument and, where appropriate, additional validation.

#### A focused FileCheck test

A transformation test can embed checks in an LLVM IR file. For the add-zero pass in chapter 13, a test can require the returned value to be the original argument.

```llvm
; RUN: opt -load-pass-plugin %plugin -passes='function(remove-add-zero)' -S %s | FileCheck %s
; CHECK-LABEL: define i32 @identity(
; CHECK-SAME: i32 %x)
; CHECK-NEXT: entry:
; CHECK-NEXT: ret i32 %x
define i32 @identity(i32 %x) {
entry:
  %v = add i32 %x, 0
  ret i32 %v
}
```

The RUN line illustrates a lit test using a project-defined %plugin substitution. That substitution must be configured in the test suite. For a standalone invocation, replace it with the built plugin path. FileCheck matches patterns in order. CHECK-NEXT requires the next matching line to be immediately adjacent, which makes this example sensitive to formatting.

#### Testing the boundary

A positive test shows that the intended rewrite occurs, whilst a negative case establishes a limit upon the match. A negative case with addition by a nonzero value checks that the matcher leaves an unrelated instruction alone. A second function can exercise multiple uses of the replaced result.

Keep checks focused on the property under test. Matching every line of an entire module makes harmless formatting and metadata changes unnecessarily disruptive. Structural checks complement semantic reasoning and do not prove the transformation correct.


#### The pass fixture in the example project

The [regression fixture](../T72-llvm/examples/remove-add-zero/test.ll) contains three functions. The first checks the basic rewrite, the second checks replacement of multiple uses and the third checks that an unrelated addition remains intact.

```llvm
; RUN: opt -load-pass-plugin %plugin -passes='function(remove-add-zero),verify' -S %s | FileCheck %s

; CHECK-LABEL: define i32 @identity(
; CHECK-NOT: add i32
; CHECK: ret i32 %x
define i32 @identity(i32 %x) {
entry:
  %sum = add i32 %x, 0
  ret i32 %sum
}

; CHECK-LABEL: define i32 @two_uses(
; CHECK-NOT: add i32
; CHECK: %product = mul i32 %x, %x
; CHECK: ret i32 %product
define i32 @two_uses(i32 %x) {
entry:
  %sum = add i32 %x, 0
  %product = mul i32 %sum, %sum
  ret i32 %product
}

; CHECK-LABEL: define i32 @add_one(
; CHECK: %sum = add i32 %x, 1
; CHECK: ret i32 %sum
define i32 @add_one(i32 %x) {
entry:
  %sum = add i32 %x, 1
  ret i32 %sum
}
```

The RUN directive uses a project-defined %plugin substitution. For a standalone build, supply the actual plugin path. With Bash and the LLVM tools available, the equivalent invocation is

```sh
set -o pipefail
opt -load-pass-plugin "$PLUGIN" \
  -passes='function(remove-add-zero),verify' -S test.ll |
  FileCheck test.ll
```

Run this from the example project directory after setting PLUGIN to the built library's path. The [CI run](https://github.com/sguzman/cs-education/actions/runs/51856405908) ran the equivalent invocation against the built plugin with LLVM 18.1.3.

CHECK-LABEL separates the function regions. CHECK-NOT applies between the surrounding positive matches, so its scope is deliberately limited. The two-use case checks that both operands now refer to the original parameter. The final case protects against an overbroad matcher that would incorrectly remove addition by one.

The CI test passed for these fixtures, establishing the checked output properties. It would not prove correctness for every integer width, flag combination or input. The pass's semantic argument and the verifier address additional obligations.

#### Analytical synthesis

A focused test should distinguish the intended transformation from changes which merely happen to produce similar text. Positive and negative cases together describe the boundary of the rewrite, whilst structural verification checks the well-formedness of its result.

---

**[← Previous](#chapter-26) · [Index](#reading-index) · [Next →](#chapter-28)**

**[Back to volume contents](#volume-contents)**

---

## Chapter 28

**[LLVM · Formal academic edition](#reading-index) / 28 · Reducing a failing case / Entry 29 of 35**

**[← Previous](#chapter-27) · [Index](#reading-index) · [Next →](#chapter-29)**

---

### 28 · Reducing a failing case

**Stage** — A · Advanced study

A reducer seeks a smaller input which retains a specified failure or other property. The property may be a particular crash or a behavioral difference. A useful reduction removes distractions while keeping the evidence relevant.

An interestingness test should check the specific failure. Treating every nonzero exit code as success can lead the reducer to a simple syntax error. The resulting file would be small but would no longer demonstrate the original problem.

For a miscompilation, compare behavior under controlled conditions and preserve the assumptions that make the original program defined. Capture the compiler version, target and pipeline alongside the reduced input.

After reduction, inspect the smallest differing transformation. A minimal example can expose a missing precondition much more clearly than a large application trace.

#### Preserving the failure

Imagine an input that crashes an optimization pass. An interestingness script should run that pass and recognize the specific crash signature. A parse error should count as uninteresting.

The reducer repeatedly proposes smaller inputs and asks the script whether the property remains. It can remove functions, blocks or instructions while maintaining the chosen condition.

For a wrong-code report, the condition is harder. The script must compare results under conditions where the original program has defined behavior. A reduced input that introduces undefined behavior may preserve a difference while losing the evidence of a compiler bug.

#### Designing the failure predicate

A reducer requires a precise definition of the property which makes an input interesting. For a crash, a useful predicate can require that a particular command fails with the same diagnostic signature. A general nonzero exit code is too broad. It accepts a missing executable, a syntax error and the original crash equally.

Suppose an optimization pipeline crashes while processing one function in a large module. The reducer can delete other functions, remove instructions and simplify constants. After each change it runs the predicate. A candidate is retained only if the relevant failure persists.

For a crash that occurs after successful parsing, the predicate can first verify the candidate IR and then run the failing pipeline. The verification step excludes malformed inputs that would fail before reaching the pass. The crash check should distinguish the intended failure from unrelated errors.

```sh
llvm-reduce --test=./interesting.sh input.ll -o reduced.ll
```

The test script receives the candidate filename from the reducer. A zero exit status means the candidate is interesting. The script should use the exact tool version and pass pipeline that produced the original failure. A timeout should be treated deliberately so an unrelated hang does not become the new target.

#### Reducing wrong code

A wrong-code predicate is more demanding. Imagine that two versions of a function return different results for a fixed input. Removing an instruction might preserve the difference while introducing undefined behavior. The reduced example would then cease to establish a compiler defect.

For example, deleting a guard may expose division by zero. A comparison of outputs after that deletion is no longer evidence that the optimizer changed defined behavior. Keep the source contract and validity checks part of the predicate where possible.

A useful reduction record includes the original command, tool revision, target, input, expected result and observed result. After reduction, inspect the remaining program manually. Confirm that the failure still has the same cause and that the reduced input remains within the language's defined domain.

#### From reduction to diagnosis

The smallest file is not always the most explanatory file. A slightly larger example may retain a branch or attribute that makes the violated assumption clear. Preserve a readable account of why the transformation is wrong, then place the minimal regression case at the appropriate layer of the test suite.

#### A concrete reduction workflow

Suppose `opt` crashes on a particular valid IR file under a known pass pipeline. Preserve the original input before reducing it. Record the LLVM revision, target and exact command. The following shell script illustrates a predicate for a crash with a distinctive diagnostic. Replace the pipeline and signature with the actual observed failure before using it.

```sh
#!/bin/sh
candidate=$1
opt -passes=verify -disable-output "$candidate" >/dev/null 2>&1 || exit 1
log=$(mktemp) || exit 1
trap 'rm -f "$log"' EXIT
opt -passes='function(instcombine)' -disable-output "$candidate" >"$log" 2>&1
status=$?
[ "$status" -ne 0 ] || exit 1
grep -Fq 'REPLACE_WITH_OBSERVED_SIGNATURE' "$log"
```

The script rejects invalid input first. It then records the failing command's output and checks for a specific signature. The placeholder deliberately prevents an unrelated failure from being accepted. A real crash predicate may also check the signal or stack frame. Use a timeout appropriate to the original failure and reject timeouts when reducing a crash.

```sh
chmod +x interesting.sh
llvm-reduce --test=./interesting.sh original.ll -o reduced.ll
```

A zero script exit status means interesting. The reducer can remove functions, blocks and instructions while retaining candidates accepted by the predicate. Afterward, rerun the original command on the reduced file and inspect the diagnostic.

#### Wrong-code reduction

A wrong-code report needs a behavioral predicate. One approach compares a reference result with the transformed result for a fixed, defined input. The predicate must reject parse errors, execution failures and timeouts. It must also preserve the assumptions that make the comparison meaningful.

For example, removing a zero-denominator guard can create undefined behavior. If the reduced program now differs between builds, the difference may be permitted by the language. A reducer cannot infer the intended source contract from arbitrary output differences.

The final report should explain the smallest relevant semantic discrepancy. Include the target, revision, commands, inputs and expected behavior. A readable explanation of the violated precondition helps maintainers decide where to place a regression test.

#### Designing the interestingness test

A reducer trusts the exit status of its test. If the test accepts any failure, the reducer can replace the original bug with an unrelated syntax error. Start by running the test on the original input and on a known noninteresting input.

For a crash, require the specific diagnostic and a failing tool status. For wrong code, require successful compilation and execution under both configurations, then compare the relevant results. Apply time limits where a candidate could hang. A timeout should normally reject the candidate unless hanging is the property being reduced.

#### Interpreting a reduced result

A reducer may preserve a symptom whilst changing its cause. Review the final candidate for source-level undefined behavior, invalid assumptions and changes to the test's environment. Retain the original reproducer and rerun both cases.

Reduction is not necessarily a proof of minimality. The result depends on the available transformations and search order. A small readable case is useful even when another reduction might make it smaller.

#### Analytical synthesis

The interestingness test defines what the reducer is permitted to preserve. If it accepts an arbitrary failure, the reduced input may cease to exhibit the defect under investigation, and the final candidate must therefore be examined anew.

---

**[← Previous](#chapter-27) · [Index](#reading-index) · [Next →](#chapter-29)**

**[Back to volume contents](#volume-contents)**

---

## Chapter 29

**[LLVM · Formal academic edition](#reading-index) / 29 · Semantic validation / Entry 30 of 35**

**[← Previous](#chapter-28) · [Index](#reading-index) · [Next →](#chapter-30)**

---

### 29 · Semantic validation

**Stage** — A · Advanced study

Translation validation compares a particular output with its input under a model of their permitted behaviours. It aims to establish that the output refines the behavior permitted by the input under the relevant semantics.

A direct argument may suffice for simple arithmetic. For more complex IR, a tool can encode a bounded problem for a solver, provided that the model includes the relevant features, among them finite-width integers, poison and memory.

A successful bounded check has a scope. It may cover only supported instructions or a limited number of loop iterations. Record those limits when interpreting the result.

Validation complements regression testing. Regression tests guard against the recurrence of known defects, whilst semantic analysis may disclose a family of counterexamples beyond the examples selected for testing.

#### Refinement and bounded checks

A source IR function may permit several behaviours under the semantic model. A correct optimization must produce behaviour permitted by the source according to the relevant refinement relation. Agreement upon a few sampled outputs cannot establish this condition.

A solver-based validator can encode a pair of functions and search for a counterexample. If it finds one, inspect the input and the semantic assumptions. If it finds none within a bound, the result applies to the modeled domain and bound.

The scope of a check may be limited by loops, external calls and memory. Unsupported features and timeouts should be recorded explicitly, since an inconclusive result supplies no evidence of correctness.

#### A bounded validation result

Consider a loop that repeatedly adds one to an 8-bit value. A proposed transformation replaces several iterations with a multiplication or addition by the iteration count. For ordinary wrapping arithmetic, a proof can use modular arithmetic. If the original operations carry overflow flags, the proof must also track when poison may arise.

A bounded validator may unroll a loop for a chosen number of iterations and encode the resulting paths as constraints. It then searches for an input upon which the transformed program violates the behaviour permitted by the source. A satisfying assignment supplies a candidate counterexample for examination.

An unsatisfiable result establishes the encoded property for the modeled domain. If the encoding covers only four iterations, it does not by itself establish correctness for a million iterations. An independent invariant or induction argument can extend the result.

#### Interpreting tool outcomes

A timeout establishes only that the tool did not resolve the query within its allotted resources. Unsupported instructions can also prevent a conclusion. Keep these outcomes separate from a successful check.

Where a counterexample involves memory, the modeled allocation, alignment and aliasing assumptions require examination. Where it involves poison, the value must be followed to the use at which the difference becomes observable. The counterexample bears upon the transformation only insofar as its assumptions correspond to the actual context.

#### A directional counterexample

Consider two functions that differ only in an overflow promise.

```llvm
define i8 @src(i8 %x) {
entry:
  %r = add i8 %x, 1
  ret i8 %r
}

define i8 @tgt(i8 %x) {
entry:
  %r = add nsw i8 %x, 1
  ret i8 %r
}
```

For x equal to 126, both return the bit pattern 127. For x equal to 127, the source wraps to hexadecimal 80. The target produces poison because signed overflow violates nsw. The target has introduced invalidity for an input where the source returned a concrete value. The rewrite is therefore not a valid general refinement.

If the transformation runs in the opposite direction, removing nsw makes the overflowing case more defined. The direction of comparison is essential. Testing only nonoverflowing inputs would miss the distinction.

#### A guarded operation

Suppose a source function branches around division when the divisor is zero. Moving the division before the branch can introduce immediate undefined behavior on the zero-divisor path. A later select cannot undo that execution. For signed division, the minimum signed value divided by minus one is another invalid case.

Contrast this with an unselected poison-producing addition. A select with a concrete condition does not propagate poison from its unselected value operand. A transformation still needs to account for the condition and the other uses of the value.

#### Translation validation

A translation validator compares a particular source and target representation under a model of their semantics. Alive2 is one research tool for LLVM IR refinement checks. Its supported operations, bounds and LLVM compatibility matter to the result.

For an installation with a compatible alive-tv, save the preceding source and target functions in a file and run

```sh
alive-tv example.ll
```

The names src and tgt identify the pair in this form of the tool's input. The example is intentionally invalid as a general transformation. A useful result identifies a counterexample or explains why the check could not be completed. The command has not been run as part of this course revision.

A counterexample must be interpreted under the tool's model and assumptions. A timeout is inconclusive. A bounded loop check can establish a result only within its modeled bounds. Unsupported instructions or mismatched tool versions can prevent a meaningful conclusion.

#### Combining evidence

The LLVM verifier checks structure, whilst focused regression tests preserve the intended rewrite and its boundary cases. Semantic reasoning or translation validation investigates preservation of behaviour. Each form of evidence addresses a different mode of failure.

For a transformation which adds flags, the analysis establishing the required range must be identified and its validity examined on every path on which the instruction executes. A fact known only after a branch cannot justify moving the instruction ahead of that branch. The relation between control flow and semantic promises is therefore central to the validation of a pass.


#### Enumerating a small semantic model

The following Python program models one specific rewrite over all 256 concrete i8 bit patterns. It compares wrapping addition with addition carrying a signed no-overflow promise.

```python
def signed8(bits):
    return bits if bits < 128 else bits - 256

def wrap_add_one(bits):
    return (bits + 1) & 255

def nsw_add_one(bits):
    value = signed8(bits) + 1
    if not -128 <= value <= 127:
        return None  # model poison for this example
    return value & 255

for bits in range(256):
    source = wrap_add_one(bits)
    target = nsw_add_one(bits)
    if target is None:
        print(f"x={signed8(bits)}: source=0x{source:02x}, target=poison")
```

The program reports

```text
x=127: source=0x80, target=poison
```

The input supplies a counterexample to the addition of `nsw` without a range proof. The source returns a concrete wrapped value, whilst the target produces poison. The program represents poison by `None` solely to distinguish it from an ordinary bit pattern.

The model excludes undef, memory, control flow and the several ways in which poison may be observed. Its enumeration is exhaustive only over the stated domain of concrete inputs. A general transformation requires an argument concerning the additional cases and the context in which the result is used.

#### Relating a counterexample to a pass

Suppose that an analysis establishes that x lies between 0 and 100 on one branch. The addition of one there cannot overflow signed i8, and the fact may justify `nsw` at that location. Movement ahead of the branch requires a new argument, since x could then be 127.

A validation record should include the original and transformed IR, target assumptions, relevant attributes and the exact tool version. A counterexample may then be traced to the first changed assumption. Where the validator times out or cannot model an instruction, the result remains inconclusive.

#### Analytical synthesis

Refinement is directional, since the target may resolve choices left open by the source whilst remaining within its permitted behaviours. A bounded check supplies evidence only within the model and resources employed, so that an inconclusive result cannot establish correctness.

---

**[← Previous](#chapter-28) · [Index](#reading-index) · [Next →](#chapter-30)**

**[Back to volume contents](#volume-contents)**

---

## Chapter 30

**[LLVM · Formal academic edition](#reading-index) / 30 · Evaluating optimization performance / Entry 31 of 35**

**[← Previous](#chapter-29) · [Index](#reading-index) · [Next →](#chapter-31)**

---

### 30 · Performance evaluation

**Stage** — R · Research literacy

An assertion concerning the performance of an optimization requires a specified workload, comparison and measure. A pass can reduce instruction count while increasing compilation time or leaving execution time unchanged. Before collecting numbers, identify the workload, target, baseline pipeline and outcome. A useful claim says which of these changed and which remained fixed.

#### Choose the quantity

Compiler throughput measures completed work per unit time, whilst compilation latency measures the elapsed time for one compilation.  Generated-program runtime measures execution of the output. Memory use can mean peak resident set size or allocation volume, which answer different questions. Record each quantity separately and state where its measurement begins and ends.

For a fixed workload, speedup is baseline time divided by candidate time. If a program takes 120 ms before a change and 100 ms afterward, the speedup is 1.2× and elapsed time falls by 16.7%. A 20% increase in throughput and a 16.7% decrease in time describe the same idealized comparison. Across workloads, report individual results as well as a summary. The geometric mean of positive speedup ratios gives each workload equal weight on a logarithmic scale. It does not predict total time for a workload mix unless the weighting matches that mix.

#### Design a comparison

Hold the compiler revision, target, optimization flags, input and machine configuration fixed except for the intended change. Record whether caches are warm, whether linking is included and whether the process runs concurrently with other work. Randomize or alternate baseline and candidate order to reduce drift. Repeat across independent process launches when startup or machine state matters.

A paired experiment records a baseline and candidate observation close together. The ratio within each pair can help reveal drift, although pairing cannot remove all noise. Inspect the distribution, including outliers. Many iterations inside one process do not establish variation between machines or builds. Report the number of independent runs and avoid treating a small median difference as proof of a general improvement.

#### Separate mechanism from outcome

Suppose that InstCombine removes an addition by zero. An IR comparison establishes that the transformation occurred. It cannot establish that a whole application runs faster. The backend may already eliminate the addition, and another bottleneck may dominate. To measure runtime, compile both variants to the same target, verify equivalent behavior, run representative inputs and measure the resulting executables under comparable conditions.

A compiler-time experiment has a different boundary. The [research experiment](#chapter-32) times an LLVM pass pipeline on synthetic IR. Its result describes pass execution on that input and machine. The experiment records IR changes separately and makes no claim about application runtime.

#### Interpret limitations

A microbenchmark is useful when it isolates a mechanism. A representative suite reveals whether that mechanism matters across programs. Keep unsuccessful cases in the report. Record target CPU settings, LLVM version, input construction and raw observations so another reader can repeat the comparison. When a result changes across machines or workloads, describe that dependence as part of the finding.

LLVM's [benchmarking guidance](https://llvm.org/docs/Benchmarking.html) discusses sources of noise and measurement discipline.

#### Analytical synthesis

A change in IR may establish that a transformation occurred without establishing a gain in execution time. Compilation cost, workload variation and measurement conditions must be considered before a broader performance claim can be sustained.

---

**[← Previous](#chapter-29) · [Index](#reading-index) · [Next →](#chapter-31)**

**[Back to volume contents](#volume-contents)**

---

## Chapter 31

**[LLVM · Formal academic edition](#reading-index) / 31 · Reading LLVM research / Entry 32 of 35**

**[← Previous](#chapter-30) · [Index](#reading-index) · [Next →](#chapter-32)**

---

### 31 · Reading LLVM research

**Stage** — R · Research literacy

A compiler research paper ordinarily presents a problem, a proposed mechanism and evidence offered in support of its claims. Reading compiler research means keeping these three things separate. A mechanism can be elegant while its measured benefit depends on a particular workload. A historical result can remain influential even when the implementation and hardware have changed.

#### Start with the problem

The 2004 paper [LLVM: A Compilation Framework for Lifelong Program Analysis & Transformation](https://llvm.org/pubs/2004-01-30-CGO-LLVM.pdf) presents a framework for analysis and transformation across a program's lifetime. Its intermediate representation makes program structure available to transformations at different stages. The paper belongs to an era when researchers were exploring how to retain useful program information beyond conventional source compilation.

Read its representation and architecture descriptions before comparing them with today's [language reference](https://llvm.org/docs/LangRef.html). The paper explains design goals and historical choices. The current reference defines current IR semantics. A feature described in one may have evolved substantially in the other.

#### Follow one mechanism through ThinLTO

[ThinLTO: Scalable and Incremental LTO](https://research.google/pubs/thinlto-scalable-and-incremental-lto/) addresses the cost of whole-program optimization. A compiler can optimize a translation unit independently, but cross-module opportunities require information about definitions elsewhere. Combining all IR into one large optimization unit can impose substantial memory and time costs.

ThinLTO records summaries of modules. A whole-program analysis phase uses the combined summaries to plan decisions such as importing definitions. Parallel backend jobs then load their own modules and selected imported definitions and perform optimization and code generation. The [LLVM ThinLTO documentation](https://llvm.org/docs/ThinLTO.html) describes the implementation workflow.

Consider modules A and B. A calls a small function defined in B. A summary can identify that call and describe properties of B's definition. The global planning step may choose to import the definition into A. The backend optimizing A can then consider inlining it. The import is a decision, and the eventual inlining still depends on optimization legality and profitability.

A cache adds another dependency. If A's output depends on an imported definition from B, a change to that definition can invalidate the cached result for A. A change to an unrelated module may leave A's result reusable, provided all relevant inputs and decisions remain unchanged. This is why incremental compilation requires careful dependency tracking.

#### Read the evidence

The comparison configuration, workload suite, hardware and measured quantities determine the scope of the reported evidence. A claim about link time does not establish an improvement in runtime. A peak-memory result can depend on how many backend jobs run concurrently. A cold-cache build and an incremental rebuild answer different questions.

When a paper reports an aggregate, inspect individual workloads and the definition of the aggregate. A geometric mean gives equal weight to ratios on a log scale. A production build may instead be dominated by a small number of large targets. The right interpretation depends on the intended deployment.

#### Connect the result to implementation

Separate the paper's algorithm from details in a current release. Import heuristics, cache keys and pipeline defaults can change. Use the current documentation and source when reproducing implementation behavior, and record the revision. If the original experiment cannot be reproduced, state which parts of the claim are supported by the paper and which have been checked independently.

The next chapter demonstrates this distinction on a small pass experiment. It measures one concrete pipeline boundary and preserves raw observations, making its limited claim inspectable.

#### Analytical synthesis

The historical importance of a result does not remove the need to examine the conditions under which it was obtained. A comparison between the paper's mechanism and a contemporary implementation should distinguish the algorithm from the defaults and heuristics of a particular release.

---

**[← Previous](#chapter-30) · [Index](#reading-index) · [Next →](#chapter-32)**

**[Back to volume contents](#volume-contents)**

---

## Chapter 32

**[LLVM · Formal academic edition](#reading-index) / 32 · Designing a compiler experiment / Entry 33 of 35**

**[← Previous](#chapter-31) · [Index](#reading-index) · [Next →](#chapter-33)**

---

### 32 · Designing a compiler experiment

**Stage** — R · Research literacy

An experiment is most readily interpreted when its intervention and the limits of its measurement have been stated in advance. Does an additional optimization pass remove a particular IR pattern, and what does it cost to run? This question concerns compiler work. It does not establish whether the resulting program runs faster.

#### The intervention

The [target lab](../T72-llvm/examples/target-lab/README.md) contains a Python script that calls LLVM's C API. It constructs 500 functions with the following shape, changing the multiplication constant across functions.

```llvm
define i32 @f0(i32 %x) {
entry:
  %a = add i32 %x, 0
  %r = mul i32 %a, 3
  ret i32 %r
}
```

The baseline runs `verify`. The candidate runs `function(instcombine),verify`. InstCombine can replace the addition by zero with its operand. The verifier checks structural IR invariants. It does not prove semantic equivalence between the input and output.

After the transformation, the example can have this form.

```llvm
define i32 @f0(i32 %x) {
entry:
  %r = mul i32 %x, 3
  ret i32 %r
}
```

The multiplication remains useful for distinguishing functions from a trivial return. The experiment counts occurrences of the original addition pattern in printed IR. That count is a narrow mechanism check and cannot detect every possible transformation.

#### Measurement boundary

For each run, the script creates a fresh LLVM context and parses the same source. It starts a monotonic timer immediately before `LLVMRunPasses` and stops immediately after the call. Parsing, module printing and disposal fall outside the timed interval. Pipeline parsing and pass-manager setup inside the call are included. No machine target is supplied, and no executable is generated.

The essential timing boundary is shown here.

```python
start = time.perf_counter_ns()
failure = run_passes(mod, pipeline.encode(), None, opts)
elapsed = time.perf_counter_ns() - start
```

The full [script](../T72-llvm/examples/target-lab/pass_bench.py) handles LLVM errors and releases the context, module and options. Each configuration receives a warm-up outside the recorded runs. Seven pairs follow, with a seeded shuffle determining order within each pair. This reduces a fixed ordering bias while leaving the experiment susceptible to other system activity.

#### Read the recorded result

The [recorded JSON](../T72-llvm/examples/target-lab/bench.json) contains every observation from one local run with LLVM 19.1. Median baseline time was 0.357 ms and median candidate time was 4.913 ms. The pattern count was 500 after the baseline and zero after the candidate in every pair. The candidate therefore did more work at this boundary and removed the target pattern.

These times depend on the machine and process state. The run used one process, and its first candidate observation was noticeably slower than later observations. Seven pairs within that process provide limited evidence about independent launches. The ratio of medians is not a measure of application speedup.

To reproduce the experiment on a compatible system, run `python3 pass_bench.py` from the lab directory. Record the LLVM library version, operating system, CPU and relevant load conditions alongside the output. The script's library selection and platform assumptions are documented in the lab README.

#### Extend the claim carefully

A full compilation experiment would include parsing, optimization, code generation and perhaps linking. Compare identical inputs with the pass inserted at a specified pipeline position. Check output correctness and measure elapsed time and memory across representative programs. The new pass may remove work downstream, or the downstream pipeline may already perform the same simplification.

A runtime experiment additionally requires comparable executables and representative inputs. Inspect generated code to see whether the difference survives instruction selection. If both configurations produce identical machine code, a runtime difference needs another explanation. Preserve raw data and report cases where the proposed change has no benefit.

#### Analytical synthesis

The recorded experiment measures work in a particular LLVM context and configuration. A change in IR or in pass duration alone does not establish the performance of a complete compilation or of the resulting program.

---

**[← Previous](#chapter-31) · [Index](#reading-index) · [Next →](#chapter-33)**

**[Back to volume contents](#volume-contents)**

---

## Chapter 33

**[LLVM · Formal academic edition](#reading-index) / 33 · Case study — Following a function through LLVM / Entry 34 of 35**

**[← Previous](#chapter-32) · [Index](#reading-index) · [Next →](#appendix-01)**

---

### 33 · Case study — Following a function through LLVM

The case of a function which sums positive array elements affords a connected view of the representations developed throughout the course. A small function provides enough structure to examine frontend lowering, SSA, optimization and target code. The commands assume a compatible installation of Clang and LLVM tools. Output varies with version and target.

#### The source contract

Consider a C function which sums the positive elements of an array. The caller supplies a valid array of at least n elements when n is positive. For this example, assume the sum remains within the range of a signed C integer.

```c
int sum_positive(const int *values, int n) {
    int total = 0;
    for (int i = 0; i < n; ++i) {
        int value = values[i];
        if (value > 0)
            total += value;
    }
    return total;
}
```

Two values change in the loop. The index identifies the next element, whilst the total records the positive values already visited. If n is nonpositive, the body is never executed and the function returns zero.

For the array containing 3, −2 and 5, the successive totals are 3, 3 and 8. The negative element advances the index without altering the total.

#### A value-oriented representation

The following hand-written IR emphasizes the control-flow structure. A frontend may initially use stack slots for local variables and promote them later.

```llvm
define i32 @sum_positive(ptr %values, i32 %n) {
entry:
  br label %test
test:
  %i = phi i32 [ 0, %entry ], [ %next, %latch ]
  %total = phi i32 [ 0, %entry ], [ %updated, %latch ]
  %continue = icmp slt i32 %i, %n
  br i1 %continue, label %body, label %exit
body:
  %index = sext i32 %i to i64
  %address = getelementptr i32, ptr %values, i64 %index
  %value = load i32, ptr %address, align 4
  %positive = icmp sgt i32 %value, 0
  br i1 %positive, label %include, label %latch
include:
  %added = add i32 %total, %value
  br label %latch
latch:
  %updated = phi i32 [ %total, %body ], [ %added, %include ]
  %next = add i32 %i, 1
  br label %test
exit:
  ret i32 %total
}
```

This example assumes a target with 64-bit address indices and four-byte alignment for the array elements. The source contract supplies valid accesses. The IR uses unflagged addition, which wraps at the bit width. On the defined source inputs described above, that agrees with the intended integer sum.

Upon first entry, the header phi for the index selects zero. On subsequent visits it selects the incremented value supplied by the latch. The total has a corresponding header phi, whilst a second phi in the latch merges the path on which the element was skipped with that on which it was added.

![Control flow of the positive-sum loop](../T72-llvm/assets/33-case-study-1.png)

The graph displays the possible transfers of control, whilst the value dependencies require separate examination. In particular, the latch selects a total according to its predecessor. The header phi receives that selected value on the next iteration.

#### Inspecting the frontend

Save the C source as `sum.c`. Clang can emit textual IR.

```sh
clang -S -emit-llvm -O0 sum.c -o sum-O0.ll
clang -S -emit-llvm -O2 sum.c -o sum-O2.ll
```

The unoptimized file often contains allocations, loads and stores for local variables. The storage associated with the index and total can be followed into the loop body, where the increment occurs. The optimized file may have a substantially different structure, including unrolled or vectorized code.

A comparison of optimization levels reveals the effects of entire pipelines and cannot of itself identify the pass responsible for each change. Clang's usual O0 output may carry an `optnone` attribute which prevents many optimization passes. An explicit pipeline therefore requires suitable input without that attribute, or the hand-written IR above.

#### Inspecting a transformation

Save the hand-written function as `sum.ll`. The following commands separate structural verification from a small simplification pipeline.

```sh
llvm-as sum.ll -o sum.bc
opt -passes=verify -disable-output sum.bc
opt -S -passes='function(instcombine,simplifycfg)' sum.ll -o simplified.ll
```

The first command parses and assembles the IR, the second checks its structural invariants, and the third runs instruction combining and control-flow simplification. The resulting branches, phi nodes and value dependencies are the points of comparison. The exact output depends upon the LLVM version.

A transformation can replace a branch and phi with a select when the relevant computations and semantics permit it. In this example, the load remains inside the loop's executing path. Moving it before the loop would be invalid for a zero-trip invocation whose pointer is never dereferenced.

#### From IR to machine code

The backend selects instructions for the target. On one architecture the array address may fit directly into a memory operand with a scaled index, whilst on another it may require a separate instruction. The ABI determines how the pointer and length are received and where the result is returned.

```sh
llc -filetype=asm sum.ll -o sum.s
```

The default target depends upon the module and tool configuration. A comparison should therefore record the target triple and CPU features. The argument locations, loop branch and return register provide a starting point for tracing the memory access and accumulation.

A loop may execute fewer machine instructions and yet take longer to complete. Dependencies, branch prediction, memory access patterns and the execution resources of the target all influence runtime. A performance claim consequently requires a representative workload and repeated measurements.

#### Investigating a surprising result

Suppose that a modified compiler includes negative elements in the total. A defined input, such as the three-element array above, permits comparison of the source result with the original and transformed IR. If the original IR is already incorrect, the frontend lowering requires investigation. If the difference first appears after a pass, the assumptions of that transformation should be examined.

The input, compiler revision, target and commands should be preserved whilst the case is reduced to one retaining the behavioural difference. A structurally valid module may still compute an incorrect result, so verification supplies only one part of the investigation.

#### What the example connects

The frontend expresses the source contract, and SSA makes the changing values explicit. Optimization draws upon control-flow and value facts to justify rewrites, whilst the backend maps the result to machine constraints. Debugging follows the evidence across these boundaries to locate the first incorrect representation.

#### Connecting the boundaries

The source-level function has a contract before it acquires an LLVM implementation. Its parameters, arithmetic and control flow can be traced into the initial IR, where the integer widths and overflow flags must be checked against the source-language rules.

At the optimization boundary, the disappearance of a definition calls for an explanation. Promotion may remove a stack slot and a known condition may simplify a branch. A remaining load may be necessary because a call could modify the same memory.

At the machine boundary, the selected ABI determines the argument locations and return register. The instructions can then be followed with attention to any stack traffic. A single addressing mode may implement both an IR address calculation and a load.

The final assembly is specific to the target and toolchain. The exact commands and actual output should be retained, since an illustrative sequence need not be emitted by every compiler. Structural verification and matching sample results provide useful evidence, whilst semantic reasoning covers the cases left open by those checks.

#### A complete execution trace

For the array [3, −2, 5] with n equal to 3, the test block receives the index and total from its entering predecessor. At entry both values are zero. Each execution of the body loads the element at the current index.

| Header visit | Index | Total on entry | Loaded value | Total on the latch |
| --- | ---: | ---: | ---: | ---: |
| First | 0 | 0 | 3 | 3 |
| Second | 1 | 3 | −2 | 3 |
| Third | 2 | 3 | 5 | 8 |
| Fourth | 3 | 8 | No load | No latch |

On the second visit the positive comparison is false. Control passes directly from body to latch, and the latch phi selects the old total. On the first and third visits, the include block computes a new total which the latch phi selects. In either case the latch computes the next index.

At the fourth header visit the comparison is false, and the exit block returns the header's total, 8. No access to element 3 occurs. For n equal to zero, the first visit proceeds directly to exit and the pointer is never dereferenced.

#### Establishing the loop invariant

At the header the index denotes the number of elements already processed, whilst the total is the sum of the positive elements among them. Initially the processed prefix is empty and both values are zero.

Assume that the invariant holds at a header visit with index less than n. The body reads the next element, adding it in the include block if it is positive and leaving the total unchanged otherwise. The latch increments the index in either case. The values entering the next header therefore describe the prefix extended by one element.

When the test fails for nonnegative n, the processed prefix contains n elements and the return value is the required sum. For nonpositive n the initial test fails and the result is zero. The argument assumes valid accesses for the processed elements and that the source's signed sum does not overflow.

#### A possible control-flow simplification

The branch on positivity can sometimes be represented with a select. The loop body below illustrates the local value change within the surrounding loop.

```llvm
define i32 @positive_contribution(i32 %total, i32 %value) {
entry:
  %positive = icmp sgt i32 %value, 0
  %added = add i32 %total, %value
  %updated = select i1 %positive, i32 %added, i32 %total
  ret i32 %updated
}
```

The addition is unflagged and wraps at 32 bits. When the value is negative, the select chooses the previous total. The unselected addition introduces neither an invalid memory access nor a call. The loop can accordingly retain the load on its executing path and use the selection to update the total.

The illustration concerns a local transformation, and a particular LLVM pipeline may still emit a branch. A backend may choose a branch even where the IR contains a select. Were the conditional arm to contain an observable call, execution of both arms before the select could change the behaviour.

#### Separating correctness and performance

The invariant explains the source algorithm, whilst the IR trace shows how its values pass through the graph. A transformed function can be compared on the same valid inputs, with attention to the changed operations and their preconditions. The verifier can establish that phi operands match predecessors and that definitions dominate their uses.

A performance comparison requires the target and the actual machine code to be recorded. Branch and select versions may differ in dependency length, prediction behaviour and instruction count. Since the distribution of positive values affects branch prediction, measurements upon one distribution cannot establish a result for every workload.

#### Analytical synthesis

The loop invariant states the source-level property, whilst the IR trace explains how the index and accumulated value pass through the graph. A claim about a proposed transformation requires both a semantic account of the changed paths and separate evidence for any claimed performance benefit.

---

**[← Previous](#chapter-32) · [Index](#reading-index) · [Next →](#appendix-01)**

**[Back to volume contents](#volume-contents)**

---

## Appendix 01

**[LLVM textbook](#reading-index) / LLVM course verification / Entry 35 of 35**

**[← Previous](#chapter-33) · [Index](#reading-index) · Next →**

---

### LLVM · Formal academic edition verification

The following record is reproduced from the [contemporary course verification](../T72-llvm/verification.md). Its recorded toolchain results and editorial review concern the original examples and course, which this edition references without changing. The formal academic edition preserves the source listings and tables. Repository link, volume and site checks are recorded separately by the publishing workflow. No new toolchain execution or learner assessment is implied by this editorial adaptation.


#### Editorial depth review

The review used the five [T72 competency criteria](../../docs/proficiency/T66-T75.md#t72-llvm). The chapter references below identify where the relevant mechanisms are taught. The review does not assign a learner a grade.

| Competency | Foundation and guided reading | Independent and advanced treatment |
| --- | --- | --- |
| LLVM IR and SSA | Chapters 01–02 trace values, branches and phi inputs | Chapters 04–05, 17–19 explain layout, dominance, poison and memory constraints. Chapter 29 models a directional counterexample. |
| Frontend construction | Chapters 07–09 trace tokens, parsing, name resolution and emission | Chapter 22 explains nested control flow and short-circuit effects. The expression compiler is included in the examples directory and its implementation is explained in the text. |
| Optimization passes | Chapters 10–12 explain pipelines, propagation and legality | Chapter 13 develops a pass. Chapters 19–21 and 29 connect memory facts, analysis invalidation and refinement to transformation decisions. |
| Code generation and targets | Chapters 04 and 14–15 explain layout, ABI choices, selection and scheduling | Chapters 24–26 develop machine IR, liveness, allocation, object references and ABI boundaries. |
| Testing and debugging | Chapter 03 distinguishes malformed IR from wrong behavior | Chapters 16, 27–29 cover reduction, focused regression checks and semantic validation. Chapters 30–33 connect measurement, research evidence and an integrated trace. |

The worked examples provide a basis for guided study and independent implementation. A learner's ability to work independently on unfamiliar cases still requires separate evidence under the rubric. No assessment has been administered.

#### IR verification

The complete LLVM IR function listings were parsed and verified using the LLVM 19.1 shared library. In the latest check, 56 complete function listings passed. The first listing in chapter 03 failed dominance verification as intended and is explicitly presented as invalid IR. The separate pass fixture also passed structural verification.

This check covers isolated IR structure. It does not establish semantic equivalence, validate illustrative assembly or exercise shell commands. Instruction-only fragments were excluded.

#### Expression frontend

The Python expression compiler was previously run with `x + 3 * y`, `x + )` and `unknown * 2`. The first generated the expected two arithmetic instructions. The latter two reported a syntax error and an unknown-name error respectively. The chapter 29 enumeration of concrete i8 inputs was also run and identified the expected overflowing input.

#### Repository checks

The repository's `python3 scripts/check.py` passed on a local snapshot of the Markdown files and file paths. It checked local Markdown links and 69 catalog IDs.

#### Target lab and pass measurement

LLVM 19.1's shared library emitted the assembly and MIR snapshots in [the target lab](../T72-llvm/examples/target-lab/README.md). The indexed function was emitted for x86-64 and AArch64. The call example was captured after instruction selection and after virtual-register rewriting. These outputs were generated locally, then inspected against the chapter explanations.

The lab's pass benchmark ran on 500 generated functions. Seven paired observations followed warm-ups. The verifier-only pipeline retained 500 add-zero patterns and InstCombine followed by verification retained zero. The recorded median pass times were 0.357 ms and 4.913 ms respectively. The [raw observations](../T72-llvm/examples/target-lab/bench.json) preserve the individual times. This measures one process and does not establish runtime or whole-compilation performance.

#### Independent LLVM 19.1 C API smoke checks

The [ORC smoke script](../T72-llvm/examples/target-lab/orc_smoke.py) compiled and executed the same twice function through LLVM's C API and returned 42 for 21. The [pass smoke script](../T72-llvm/examples/target-lab/pass_smoke.py) performed an equivalent add-zero rewrite through the C API on the plugin's fixture. It verified the module before and after, observed two rewrites and retained the addition by one.

Run the scripts with Python 3 and an LLVM 19.1 shared library. Set `LLVM_LIBRARY` to the library path when necessary.

```sh
python3 learning/T72-llvm/examples/target-lab/orc_smoke.py
python3 learning/T72-llvm/examples/target-lab/pass_smoke.py
```

These checks exercise LLVM's underlying functionality independently of the C++ examples verified below.

#### GitHub Actions toolchain verification

The [successful CI run](https://github.com/sguzman/cs-education/actions/runs/51856405908) built and tested the examples at commit `92443ac66aca5bdfbfda4a5d11f6482b241dd251` on Ubuntu 24.04 with LLVM and Clang 18.1.3.

| Check | Result |
| --- | --- |
| C++ pass plugin | Built and linked successfully |
| `opt` and FileCheck | Regression fixture passed, including the two-use and add-one cases |
| C++ ORC JIT host | Built and linked, returned 42 |
| Repository checks | Local Markdown links and 69 catalog IDs passed |

The [workflow](../../.github/workflows/llvm-textbook.yml) runs on relevant pushes and can be dispatched manually. The successful run verifies the tested Linux configuration. Other LLVM releases and platforms may require adjustments. The subsequent smoke scripts and prose edits do not change the C++ sources tested in that run.

---

**[← Previous](#chapter-33) · [Index](#reading-index) · Next →**

**[Back to volume contents](#volume-contents)**
