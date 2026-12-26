# LLVM working-knowledge baseline

## Purpose

The baseline samples starting knowledge before reading the [LLVM textbook](../learning/T72-llvm/README.md). It follows the five [T72 competencies](../docs/proficiency/T66-T75.md#t72-llvm). It is a screening assessment, not a certification of independent implementation or research ability.

## Progression

The baseline has **40 questions in four batches of ten**. Each batch includes two questions for each competency. The sequence moves from broad orientation to reading small examples, applying concepts and finally reasoning about more demanding cases. Difficulty increases by design, although individual familiarity varies.

| Batch | Questions | Intended level |
| --- | --- | --- |
| 1 | 1–10 | Orientation to compilers, LLVM and testing. Plain-language concepts without tool syntax. |
| 2 | 11–20 | Reading small IR and frontend examples, basic transformations, assembly and checks. |
| 3 | 21–30 | Applying concepts to short situations involving control flow, memory, target code and tests. |
| 4 | 31–40 | More demanding reasoning about semantic promises, analysis validity, target layout and diagnosis. |

Each batch stays at its stated level as far as practical. You may stop after any batch or skip a question. Later batches are optional. The final batch contains advanced material and is not a prerequisite for beginning the textbook.

## Taking the baseline

Use the selectable multiple-choice HUD with four options per question and an “I don't know” choice. The HUD prepares a text record for copying into chat when direct submission is unavailable. Grade only answers actually received. Present one batch at a time and state the total and remaining batches each time. Do not show answers before submission. Obtain consent before starting a replacement attempt.

## Scoring and interpretation

Correct answers earn one point. Incorrect and explicit “I don't know” answers earn zero. Skips and missing answers remain unassessed. Report correct out of attempted, coverage and the batch level. Each competency has eight items across the full baseline. Report its raw results separately, with coverage. Do not infer a stable proficiency grade from this small screen.

The [grading model](../docs/grading-model.md) defines the evidence needed for a reportable competency grade. The baseline is useful for choosing reading priorities. Keep results private and record the bank version, date, conditions and item IDs.

## Follow-up

A fresh, level-matched form is needed for a fair post-study comparison. The previous v1 forms are withdrawn from current use because their progression was inadequate. They remain archived in [the old bank](banks/llvm-v1.json) and [old key](keys/llvm-v1.json). A new parallel follow-up form has yet to be written and reviewed. Do not compare v1 scores with this baseline.

## Materials

The [current bank](banks/llvm.json) and [key](keys/llvm.json) are separate public files. Avoid opening the key before attempting the baseline. Use `python3 scripts/check-llvm-assessment.py` to check structure and coverage. This does not establish psychometric calibration.
