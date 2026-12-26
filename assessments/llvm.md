# LLVM working-knowledge assessment

## Purpose

Measure a starting point before studying the [LLVM textbook](../learning/T72-llvm/README.md), then compare performance on fresh questions after study. This is a low-stakes screening assessment. It samples recognition and reasoning about short examples. It cannot establish implementation or research competence on its own.

The five competencies follow the [T72 milestones](../docs/proficiency/T66-T75.md#t72-llvm).

| Competency | Form A | Form B |
| --- | ---: | ---: |
| LLVM IR and SSA | 4 | 4 |
| Frontend construction | 4 | 4 |
| Optimization passes | 4 | 4 |
| Code generation and targets | 4 | 4 |
| Testing and debugging | 4 | 4 |
| Total | 20 | 20 |

## Taking a form

Each form has two batches of ten. Each batch contains two questions per competency. Batch 1 emphasizes foundations and batch 2 uses short applications. You can stop after either batch, skip an item or answer “I don't know.” Start only when you explicitly choose to take the quiz.

Form A is the initial baseline. Form B uses fresh questions on similar objectives after study. Record the study interval and whether notes or references were used. The forms were reviewed for coverage and intended difficulty, but their difficulty has not been statistically equated.

In chat, present only the question and its four options. Use a selectable interface when available and confirm that submitted selections actually reach the conversation. If the interface cannot send answers back, explain the limitation and offer a copyable answer form with a copy button if supported. Use the fallback only with the learner's agreement. Never invent a submission or score.

## Scoring

Correct answers earn one point. Incorrect and explicit “I don't know” answers earn zero. Skipped or missing responses remain unassessed. Report correct out of attempted and coverage out of available for each competency and the form. If nothing was answered, report not assessed. Exclude ambiguous items and record the reason and any revised totals.

For a complete form, each answer changes the overall percentage by five points. Within a competency, each of four answers changes its percentage by 25 points. These are screening results. Do not convert four answers into a stable competency grade or infer a degree level.

The [grading model](../docs/grading-model.md) defines the later evidence weights and grade bands. Stable competency scoring requires at least 20 reviewed questions across sessions, along with the applicable delayed, transfer and applied evidence for a final grade. A high screen score alone cannot satisfy the B or A working-knowledge milestones.

## Comparing attempts

After Form A, explain missed questions and identify topics to read. After study, use Form B without exposing its key in advance. Compare matched competency totals and overall accuracy alongside coverage, dates, conditions and elapsed time. Treat differences as descriptive because the samples are small and the forms may differ in difficulty. Keep both attempts and any item corrections.

## Files and records

The [question bank](banks/llvm.json) and [answer key](keys/llvm.json) are separate files. Both are public in this repository. Avoid opening the key before an attempt. Keep personal results in private storage using the [record template](record-template.json) and [session protocol](../docs/assessment-sessions.md). No attempt or grade is recorded here.

Run `python3 scripts/check-llvm-assessment.py` to check the bank's structure, coverage and key alignment. This check does not validate question difficulty or semantic correctness.
