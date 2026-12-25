# T67 GPU programming · Content progression

Status: curriculum outline, lessons not written.

[Track pathway](../docs/T67-gpu-programming.md) · [Proficiency criteria](../docs/proficiency-milestones.md) · [Online readings](../reading/online-library.md#t67-gpu-programming)

Default lesson language is English, using a contemporary general academic register. Adapt to a different language or register when requested.

## Foundation · C

### 1. Parallel execution models

**Learning target** — identify independent work items in routine examples and explain the basic result.

**Lesson scope** — Introduce the vocabulary and prerequisites, then work through a small example.

**Evidence** — Explain a worked example and complete a similar one with limited guidance.

### 2. GPU memory hierarchy

**Learning target** — identify global and local memory access in routine examples and explain the basic result.

**Lesson scope** — Introduce the vocabulary and prerequisites, then work through a small example.

**Evidence** — Explain a worked example and complete a similar one with limited guidance.

### 3. Parallel algorithms

**Learning target** — trace a parallel reduction in routine examples and explain the basic result.

**Lesson scope** — Introduce the vocabulary and prerequisites, then work through a small example.

**Evidence** — Explain a worked example and complete a similar one with limited guidance.

### 4. Synchronization and correctness

**Learning target** — identify a race in a parallel example in routine examples and explain the basic result.

**Lesson scope** — Introduce the vocabulary and prerequisites, then work through a small example.

**Evidence** — Explain a worked example and complete a similar one with limited guidance.

### 5. Profiling and portability

**Learning target** — interpret a simple kernel timing in routine examples and explain the basic result.

**Lesson scope** — Introduce the vocabulary and prerequisites, then work through a small example.

**Evidence** — Explain a worked example and complete a similar one with limited guidance.

## Independent application · B

### 1. Parallel execution models

**Learning target** — partition an algorithm into GPU work groups.

**Lesson scope** — Recall the foundation example, then apply the method to a new problem and check the result.

**Evidence** — Complete an unfamiliar example independently and justify the method.

### 2. GPU memory hierarchy

**Learning target** — restructure accesses for locality and explain transfer costs.

**Lesson scope** — Recall the foundation example, then apply the method to a new problem and check the result.

**Evidence** — Complete an unfamiliar example independently and justify the method.

### 3. Parallel algorithms

**Learning target** — implement a reduction or scan with correct synchronization.

**Lesson scope** — Recall the foundation example, then apply the method to a new problem and check the result.

**Evidence** — Complete an unfamiliar example independently and justify the method.

### 4. Synchronization and correctness

**Learning target** — test a kernel for ordering and boundary errors.

**Lesson scope** — Recall the foundation example, then apply the method to a new problem and check the result.

**Evidence** — Complete an unfamiliar example independently and justify the method.

### 5. Profiling and portability

**Learning target** — benchmark compute and transfer time separately.

**Lesson scope** — Recall the foundation example, then apply the method to a new problem and check the result.

**Evidence** — Complete an unfamiliar example independently and justify the method.

## Advanced mastery · A

### 1. Parallel execution models

**Learning target** — compare execution models and portability constraints independently and check assumptions and results.

**Lesson scope** — Build on independent application, compare alternatives, and examine assumptions and failure cases.

**Evidence** — Solve a nonroutine case, defend the approach and document limitations.

### 2. GPU memory hierarchy

**Learning target** — evaluate memory traffic and occupancy trade-offs independently and check assumptions and results.

**Lesson scope** — Build on independent application, compare alternatives, and examine assumptions and failure cases.

**Evidence** — Solve a nonroutine case, defend the approach and document limitations.

### 3. Parallel algorithms

**Learning target** — analyze work, span and numerical effects of parallel ordering independently and check assumptions and results.

**Lesson scope** — Build on independent application, compare alternatives, and examine assumptions and failure cases.

**Evidence** — Solve a nonroutine case, defend the approach and document limitations.

### 4. Synchronization and correctness

**Learning target** — justify synchronization across work groups and host execution independently and check assumptions and results.

**Lesson scope** — Build on independent application, compare alternatives, and examine assumptions and failure cases.

**Evidence** — Solve a nonroutine case, defend the approach and document limitations.

### 5. Profiling and portability

**Learning target** — compare implementations across devices with reproducible measurements independently and check assumptions and results.

**Lesson scope** — Build on independent application, compare alternatives, and examine assumptions and failure cases.

**Evidence** — Solve a nonroutine case, defend the approach and document limitations.

## Review and further study

If foundation work needs step-by-step support, revisit the relevant example using the D criterion in the proficiency rubric. If prerequisites remain unclear, identify the missing concept and return to its introduction. For research, select one advanced target, read a primary paper and formulate a question with a reproducible evaluation plan.
