# Assessment sessions

## Format

Use the in-chat interactive single-select quiz widget for optional rounds of at most 10 questions. The learner selects a track and explicitly opts in before any quiz is displayed. The interface should provide selectable answers and its submission control. Do not start a quiz from a request to prepare or discuss assessments. If the widget is unavailable, explain that and let the learner choose an alternative. Do not silently substitute a text test.

Use [screen-v0.1](../assessments/README.md) as draft material. A round may cover one track or two five-question screens. Keep answer keys out of the prompt. After submission, record results only when the selections are available to the assistant. Widget results may stay in the interface. In that case ask the learner to share the selections or result if they want a persistent record. Skips remain unassessed. Do not penalize guessing beyond an incorrect response.

## Before assessment

Review the [proficiency milestones](proficiency-milestones.md) for the selected track. No assessment begins without explicit opt-in. If a copy-and-paste HUD is used, record only the answers actually sent into chat.

## Scoring

- Score correct answers 1 and incorrect or IDK answers 0. IDK counts as incorrect and can also be reported as a subset. Skip and missing responses remain unassessed.
- Report correct/attempted and percentage for each track, alongside attempted/available coverage. If none were attempted, report not assessed.
- Show the competency tag and result for each question. One or two responses are screening evidence only. Do not infer a stable 0–100 competency score from them.
- Explain errors after submission. If a question is ambiguous, retire it and recompute without it. Keep the original attempt and the correction.
- The [grading model](grading-model.md) requires at least 20 reviewed questions per competency across multiple sessions for a stable competency score. Its delayed, transfer and applied evidence categories remain separate. A recognition screen alone cannot satisfy those categories.
- Report the equal-weight track summary only when every competency has reportable evidence. Display all component scores and missing evidence. Do not convert missing evidence to zero.

## Records and privacy

For each attempt record date, track, question IDs, version, submitted answers, outcomes, excluded items and score. Use the [blank record](../assessments/record-template.json). The assistant can keep a running record in the chat and export it for private storage. Completed assessment reports already recorded in this public repository are displayed on the public website at the learner’s request, including answers and explanations. Browser-only attempts remain local unless exported or added to the repository. A chat alone is not a durable cross-conversation record.

## Form development

The current screens are drafts. T02–T59 primarily test recognition. T60 has no question form yet. Develop additional independent forms with worked applications, varied difficulty and reviewed distractors for each competency. Schedule delayed forms after a gap and use fresh questions for transfer. Record sources and review status before treating a form as stable. Optional short written or project evidence follows the grading model.

