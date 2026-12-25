# T72 LLVM · Content progression

Status: foundation installment published. [Read the first three lessons](T72-llvm/README.md). Remaining lessons are planned.

[Track pathway](../docs/T72-llvm.md) · [Proficiency criteria](../docs/proficiency-milestones.md) · [Online readings](../reading/online-library.md#t72-llvm)

Default lesson language is English, using a contemporary general academic register. Adapt to a different language or register when requested.

## Foundation · C

### 1. LLVM IR and SSA

**Learning target** — trace a simple SSA value and phi node in routine examples and explain the basic result.

**Lesson scope** — Introduce the vocabulary and prerequisites, then work through a small example.

**Evidence** — Explain a worked example and complete a similar one with limited guidance.

### 2. Frontend construction

**Learning target** — identify tokens and an AST node in routine examples and explain the basic result.

**Lesson scope** — Introduce the vocabulary and prerequisites, then work through a small example.

**Evidence** — Explain a worked example and complete a similar one with limited guidance.

### 3. Optimization passes

**Learning target** — identify a basic optimization opportunity in routine examples and explain the basic result.

**Lesson scope** — Introduce the vocabulary and prerequisites, then work through a small example.

**Evidence** — Explain a worked example and complete a similar one with limited guidance.

### 4. Code generation and targets

**Learning target** — trace IR into target assembly in routine examples and explain the basic result.

**Lesson scope** — Introduce the vocabulary and prerequisites, then work through a small example.

**Evidence** — Explain a worked example and complete a similar one with limited guidance.

### 5. Testing and debugging

**Learning target** — identify an IR verifier failure in routine examples and explain the basic result.

**Lesson scope** — Introduce the vocabulary and prerequisites, then work through a small example.

**Evidence** — Explain a worked example and complete a similar one with limited guidance.

## Independent application · B

### 1. LLVM IR and SSA

**Learning target** — translate a small expression into valid LLVM IR.

**Lesson scope** — Recall the foundation example, then apply the method to a new problem and check the result.

**Evidence** — Complete an unfamiliar example independently and justify the method.

### 2. Frontend construction

**Learning target** — lower a small language frontend to LLVM IR.

**Lesson scope** — Recall the foundation example, then apply the method to a new problem and check the result.

**Evidence** — Complete an unfamiliar example independently and justify the method.

### 3. Optimization passes

**Learning target** — implement a pass with tests for legal transformations.

**Lesson scope** — Recall the foundation example, then apply the method to a new problem and check the result.

**Evidence** — Complete an unfamiliar example independently and justify the method.

### 4. Code generation and targets

**Learning target** — compare generated code across optimization settings.

**Lesson scope** — Recall the foundation example, then apply the method to a new problem and check the result.

**Evidence** — Complete an unfamiliar example independently and justify the method.

### 5. Testing and debugging

**Learning target** — write focused regression tests and reduce a failing example.

**Lesson scope** — Recall the foundation example, then apply the method to a new problem and check the result.

**Evidence** — Complete an unfamiliar example independently and justify the method.

## Advanced mastery · A

### 1. LLVM IR and SSA

**Learning target** — analyze dominance and poison-related constraints in a transformation independently and check assumptions and results.

**Lesson scope** — Build on independent application, compare alternatives, and examine assumptions and failure cases.

**Evidence** — Solve a nonroutine case, defend the approach and document limitations.

### 2. Frontend construction

**Learning target** — justify lowering choices against source-language semantics independently and check assumptions and results.

**Lesson scope** — Build on independent application, compare alternatives, and examine assumptions and failure cases.

**Evidence** — Solve a nonroutine case, defend the approach and document limitations.

### 3. Optimization passes

**Learning target** — evaluate pass correctness and interactions with other passes independently and check assumptions and results.

**Lesson scope** — Build on independent application, compare alternatives, and examine assumptions and failure cases.

**Evidence** — Solve a nonroutine case, defend the approach and document limitations.

### 4. Code generation and targets

**Learning target** — analyze target data layout and instruction-selection effects independently and check assumptions and results.

**Lesson scope** — Build on independent application, compare alternatives, and examine assumptions and failure cases.

**Evidence** — Solve a nonroutine case, defend the approach and document limitations.

### 5. Testing and debugging

**Learning target** — diagnose a miscompile using semantic counterexamples and tool output independently and check assumptions and results.

**Lesson scope** — Build on independent application, compare alternatives, and examine assumptions and failure cases.

**Evidence** — Solve a nonroutine case, defend the approach and document limitations.

## Review and further study

If foundation work needs step-by-step support, revisit the relevant example using the D criterion in the proficiency rubric. If prerequisites remain unclear, identify the missing concept and return to its introduction. For research, select one advanced target, read a primary paper and formulate a question with a reproducible evaluation plan.
