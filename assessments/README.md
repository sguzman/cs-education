# Assessment screens

Version **screen-v0.1** contains 300 draft multiple-choice questions across 59 tracks. T01 has ten foundation and application questions. T02–T59 have five recognition questions each, one per competency. These are early screens and need richer application and delayed forms before stable scoring.

## Chat rounds

A round contains at most 10 questions. R01 covers T01. Other rounds pair two tracks with five questions each. You can take either half alone, skip tracks, or choose another track at any time. The pairing is only for convenience.

| Round | Tracks | Questions |
| --- | --- | ---: |
| R01 | T01 | 10 |
| R02 | T02 + T03 | 10 |
| R03 | T04 + T05 | 10 |
| R04 | T06 + T07 | 10 |
| R05 | T08 + T09 | 10 |
| R06 | T10 + T11 | 10 |
| R07 | T12 + T13 | 10 |
| R08 | T14 + T15 | 10 |
| R09 | T16 + T17 | 10 |
| R10 | T18 + T19 | 10 |
| R11 | T20 + T21 | 10 |
| R12 | T22 + T23 | 10 |
| R13 | T24 + T25 | 10 |
| R14 | T26 + T27 | 10 |
| R15 | T28 + T29 | 10 |
| R16 | T30 + T31 | 10 |
| R17 | T32 + T33 | 10 |
| R18 | T34 + T35 | 10 |
| R19 | T36 + T37 | 10 |
| R20 | T38 + T39 | 10 |
| R21 | T40 + T41 | 10 |
| R22 | T42 + T43 | 10 |
| R23 | T44 + T45 | 10 |
| R24 | T46 + T47 | 10 |
| R25 | T48 + T49 | 10 |
| R26 | T50 + T51 | 10 |
| R27 | T52 + T53 | 10 |
| R28 | T54 + T55 | 10 |
| R29 | T56 + T57 | 10 |
| R30 | T58 + T59 | 10 |

Question files are in `banks/`. Answer keys and explanations are in `keys/`. Both are public in this repository. Avoid opening keys before answering if you want an unassisted check. Question IDs identify the track and form, for example T01-S01.

## Use in chat

No quiz is started until the learner explicitly opts in. Use the in-chat single-select widget with its submission control when available. See the [session protocol](../docs/assessment-sessions.md) for result handling. T60 is planned and has no question form yet. The earlier text-only R01 display was a preview, not a completed attempt.

Use selectable options and the widget's submit control. After submission, use the key to explain results and record available responses privately. Use a different form for a later mastery check.

## Scope and limitations

Recognition screens sample vocabulary and concept identification. They do not establish problem-solving mastery. T01 includes some application items, but ten items still cannot support stable competency scores. Each question is a draft and may be disputed or retired. See [session protocol](../docs/assessment-sessions.md) for scoring, privacy and future forms.

## LLVM working-knowledge baseline

[T72 LLVM](llvm.md) uses a progressive 40-question baseline in four batches of ten. The earlier v1 screens are archived and withdrawn. A fresh follow-up form remains to be developed.

## Rust backend architecture

[T76 baseline](rust-backend-architecture.md) is an independent 40-question role-focused assessment in four batches of ten. Start only on request. The bank and key are separate public files. No personal answers are included.
