# T68 CUDA · Content progression

Status: curriculum outline, lessons not written.

[Track pathway](../docs/T68-cuda.md) · [Proficiency criteria](../docs/proficiency-milestones.md) · [Online readings](../reading/online-library.md#t68-cuda)

Default lesson language is English, using a contemporary general academic register. Adapt to a different language or register when requested.

## Foundation · C

### 1. CUDA execution model

**Learning target** — identify threads, blocks and grids in routine examples and explain the basic result.

**Lesson scope** — Introduce the vocabulary and prerequisites, then work through a small example.

**Evidence** — Explain a worked example and complete a similar one with limited guidance.

### 2. Device memory

**Learning target** — trace a host-device buffer transfer in routine examples and explain the basic result.

**Lesson scope** — Introduce the vocabulary and prerequisites, then work through a small example.

**Evidence** — Explain a worked example and complete a similar one with limited guidance.

### 3. Streams and synchronization

**Learning target** — identify a dependency between two launches in routine examples and explain the basic result.

**Lesson scope** — Introduce the vocabulary and prerequisites, then work through a small example.

**Evidence** — Explain a worked example and complete a similar one with limited guidance.

### 4. CUDA tooling and libraries

**Learning target** — identify the purpose of nvcc and a profiler in routine examples and explain the basic result.

**Lesson scope** — Introduce the vocabulary and prerequisites, then work through a small example.

**Evidence** — Explain a worked example and complete a similar one with limited guidance.

### 5. Kernel optimization

**Learning target** — interpret a simple bandwidth estimate in routine examples and explain the basic result.

**Lesson scope** — Introduce the vocabulary and prerequisites, then work through a small example.

**Evidence** — Explain a worked example and complete a similar one with limited guidance.

## Independent application · B

### 1. CUDA execution model

**Learning target** — implement a kernel with correct grid indexing.

**Lesson scope** — Recall the foundation example, then apply the method to a new problem and check the result.

**Evidence** — Complete an unfamiliar example independently and justify the method.

### 2. Device memory

**Learning target** — use appropriate CUDA memory allocation and access patterns.

**Lesson scope** — Recall the foundation example, then apply the method to a new problem and check the result.

**Evidence** — Complete an unfamiliar example independently and justify the method.

### 3. Streams and synchronization

**Learning target** — compose asynchronous operations with explicit ordering.

**Lesson scope** — Recall the foundation example, then apply the method to a new problem and check the result.

**Evidence** — Complete an unfamiliar example independently and justify the method.

### 4. CUDA tooling and libraries

**Learning target** — use CUDA tools and libraries to validate a computation.

**Lesson scope** — Recall the foundation example, then apply the method to a new problem and check the result.

**Evidence** — Complete an unfamiliar example independently and justify the method.

### 5. Kernel optimization

**Learning target** — compare baseline and optimized kernels for correctness and runtime.

**Lesson scope** — Recall the foundation example, then apply the method to a new problem and check the result.

**Evidence** — Complete an unfamiliar example independently and justify the method.

## Advanced mastery · A

### 1. CUDA execution model

**Learning target** — analyze warp divergence and launch configuration trade-offs independently and check assumptions and results.

**Lesson scope** — Build on independent application, compare alternatives, and examine assumptions and failure cases.

**Evidence** — Solve a nonroutine case, defend the approach and document limitations.

### 2. Device memory

**Learning target** — evaluate coalescing and shared-memory layout with measurements independently and check assumptions and results.

**Lesson scope** — Build on independent application, compare alternatives, and examine assumptions and failure cases.

**Evidence** — Solve a nonroutine case, defend the approach and document limitations.

### 3. Streams and synchronization

**Learning target** — analyze overlap and race hazards across streams independently and check assumptions and results.

**Lesson scope** — Build on independent application, compare alternatives, and examine assumptions and failure cases.

**Evidence** — Solve a nonroutine case, defend the approach and document limitations.

### 4. CUDA tooling and libraries

**Learning target** — diagnose a measured bottleneck with profiling evidence independently and check assumptions and results.

**Lesson scope** — Build on independent application, compare alternatives, and examine assumptions and failure cases.

**Evidence** — Solve a nonroutine case, defend the approach and document limitations.

### 5. Kernel optimization

**Learning target** — justify optimization choices using occupancy, bandwidth and precision evidence independently and check assumptions and results.

**Lesson scope** — Build on independent application, compare alternatives, and examine assumptions and failure cases.

**Evidence** — Solve a nonroutine case, defend the approach and document limitations.

## Review and further study

If foundation work needs step-by-step support, revisit the relevant example using the D criterion in the proficiency rubric. If prerequisites remain unclear, identify the missing concept and return to its introduction. For research, select one advanced target, read a primary paper and formulate a question with a reproducible evaluation plan.
