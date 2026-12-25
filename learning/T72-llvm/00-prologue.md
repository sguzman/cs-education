**[LLVM textbook](README.md) / 00 · Prologue — Why study LLVM? / Entry 1 of 35**

**[← Previous](README.md) · [Index](README.md) · [Next →](01-from-source-to-ir.md)**

---

# 00 · Prologue — Why study LLVM?

A program can be correct in the language in which it was written and still run slowly, behave differently after a compiler change, or fail when linked to another component. Understanding the path from source text to machine code makes these events easier to investigate. LLVM gives us a concrete setting in which to study that path.

LLVM is an infrastructure for building compilers and related program-analysis tools. Its intermediate representation, usually called LLVM IR, is a language for describing computations. Frontends translate source programs into IR. Optimization passes analyze and transform that representation. Backends generate code for particular processors. These components share a representation, so a language implementation can reuse substantial parts of the compilation process.

## What this course is for

This course develops the ability to read LLVM IR, explain how a frontend produces it, reason about optimization legality, interpret target output and investigate compiler failures. These abilities are useful when building a language, examining generated code, working on performance or contributing to compiler infrastructure.

The course begins with values and control flow. It then introduces memory, modules and frontend translation. Optimization chapters explain how analyses justify changes to a program. Backend chapters connect IR to instruction selection, registers and object files. The final chapters address validation, measurement and research.

## How to read the course

The foundation stage introduces the vocabulary and mechanisms needed to follow a small program. Independent study builds on those mechanisms to implement and investigate compiler components. Advanced study examines semantic constraints and the limits of analyses. Research chapters introduce ways to evaluate a new idea and interpret evidence.

The stages describe learning scope. Reading a chapter does not automatically establish a proficiency grade. The separate track rubric defines the evidence needed for that judgment.

Examples use small functions so that the reader can follow each value and control-flow edge. Diagrams appear beside the ideas they explain. Tool commands are included where they illuminate the representation, and the text explains the relevant output. External references provide optional depth. The chapters should remain understandable on their own.

## A running example

Imagine a language that evaluates integer expressions. The source expression `x * 2 + 1` looks simple. Its IR can contain a multiplication followed by an addition. An optimizer may replace or combine operations when the semantics permit it. A backend may choose an instruction sequence that looks quite different again.

The value of studying the intermediate stages is that each change becomes explainable. We can identify which component made a decision, which facts justified it and which assumptions would make it invalid.

Begin with [From source to IR](01-from-source-to-ir.md). The [course index](README.md) gives the complete reading order.

---

**[← Previous](README.md) · [Index](README.md) · [Next →](01-from-source-to-ir.md)**
