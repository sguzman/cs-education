# T71 Linux kernel engineering · Content progression

Status: curriculum outline, lessons not written.

[Track pathway](../docs/T71-linux-kernel.md) · [Proficiency criteria](../docs/proficiency-milestones.md) · [Online readings](../reading/online-library.md#t71-linux-kernel-engineering)

Default lesson language is English, using a contemporary general academic register. Adapt to a different language or register when requested.

## Foundation · C

### 1. Kernel architecture

**Learning target** — distinguish user and kernel execution in routine examples and explain the basic result.

**Lesson scope** — Introduce the vocabulary and prerequisites, then work through a small example.

**Evidence** — Explain a worked example and complete a similar one with limited guidance.

### 2. Processes and scheduling

**Learning target** — identify a task state transition in routine examples and explain the basic result.

**Lesson scope** — Introduce the vocabulary and prerequisites, then work through a small example.

**Evidence** — Explain a worked example and complete a similar one with limited guidance.

### 3. Memory management

**Learning target** — distinguish virtual pages and allocations in routine examples and explain the basic result.

**Lesson scope** — Introduce the vocabulary and prerequisites, then work through a small example.

**Evidence** — Explain a worked example and complete a similar one with limited guidance.

### 4. Filesystems and device interfaces

**Learning target** — identify a VFS operation or device interface in routine examples and explain the basic result.

**Lesson scope** — Introduce the vocabulary and prerequisites, then work through a small example.

**Evidence** — Explain a worked example and complete a similar one with limited guidance.

### 5. Build and debugging

**Learning target** — identify a kernel configuration option in routine examples and explain the basic result.

**Lesson scope** — Introduce the vocabulary and prerequisites, then work through a small example.

**Evidence** — Explain a worked example and complete a similar one with limited guidance.

## Independent application · B

### 1. Kernel architecture

**Learning target** — trace a syscall through relevant kernel subsystems.

**Lesson scope** — Recall the foundation example, then apply the method to a new problem and check the result.

**Evidence** — Complete an unfamiliar example independently and justify the method.

### 2. Processes and scheduling

**Learning target** — trace scheduling behavior in a controlled workload.

**Lesson scope** — Recall the foundation example, then apply the method to a new problem and check the result.

**Evidence** — Complete an unfamiliar example independently and justify the method.

### 3. Memory management

**Learning target** — explain allocation and mapping choices in a kernel example.

**Lesson scope** — Recall the foundation example, then apply the method to a new problem and check the result.

**Evidence** — Complete an unfamiliar example independently and justify the method.

### 4. Filesystems and device interfaces

**Learning target** — implement a small testable kernel interface in a VM.

**Lesson scope** — Recall the foundation example, then apply the method to a new problem and check the result.

**Evidence** — Complete an unfamiliar example independently and justify the method.

### 5. Build and debugging

**Learning target** — build and boot a test kernel and inspect logs.

**Lesson scope** — Recall the foundation example, then apply the method to a new problem and check the result.

**Evidence** — Complete an unfamiliar example independently and justify the method.

## Advanced mastery · A

### 1. Kernel architecture

**Learning target** — analyze subsystem boundaries and execution-context constraints independently and check assumptions and results.

**Lesson scope** — Build on independent application, compare alternatives, and examine assumptions and failure cases.

**Evidence** — Solve a nonroutine case, defend the approach and document limitations.

### 2. Processes and scheduling

**Learning target** — evaluate scheduling and locking behavior using kernel evidence independently and check assumptions and results.

**Lesson scope** — Build on independent application, compare alternatives, and examine assumptions and failure cases.

**Evidence** — Solve a nonroutine case, defend the approach and document limitations.

### 3. Memory management

**Learning target** — analyze memory lifetime and concurrency constraints independently and check assumptions and results.

**Lesson scope** — Build on independent application, compare alternatives, and examine assumptions and failure cases.

**Evidence** — Solve a nonroutine case, defend the approach and document limitations.

### 4. Filesystems and device interfaces

**Learning target** — review error paths and resource lifetime across an interface independently and check assumptions and results.

**Lesson scope** — Build on independent application, compare alternatives, and examine assumptions and failure cases.

**Evidence** — Solve a nonroutine case, defend the approach and document limitations.

### 5. Build and debugging

**Learning target** — design a regression test and diagnose a reproducible kernel failure independently and check assumptions and results.

**Lesson scope** — Build on independent application, compare alternatives, and examine assumptions and failure cases.

**Evidence** — Solve a nonroutine case, defend the approach and document limitations.

## Review and further study

If foundation work needs step-by-step support, revisit the relevant example using the D criterion in the proficiency rubric. If prerequisites remain unclear, identify the missing concept and return to its introduction. For research, select one advanced target, read a primary paper and formulate a question with a reproducible evaluation plan.
