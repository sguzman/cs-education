# Textbook writing guide

## The reading experience

Write teaching material that a reader can learn from directly. Use clear, enjoyable 2020s general academic English by default, and respect any register or language the reader selects. Develop ideas in a natural sequence, with concrete examples and enough explanation to make the reasoning visible.

A textbook is a sustained treatment. Give each topic the space it needs and divide it into as many chapters or supporting files as the subject warrants. Avoid compressing a complex subject into a few short summaries. Length alone is no measure of depth, and repetition does not add depth.

## Introduce the subject

Begin with a substantive prologue. Explain what the subject is, its scope, the problems it addresses and how its major parts fit together. Give readers a reason to care and enough orientation to understand the first chapter.

Include relevant history, the research or practical problems that motivated the field, important developments and connections to neighboring disciplines. Distinguish historical designs from current practice. Explain why the ideas matter in programming-language research or other relevant contexts when appropriate. Ground historical claims in reliable sources.

Describe the route through the textbook, including prerequisites and how the material develops in difficulty. The prologue should make sense to a reader who has not yet learned the topic.

## Teach through the chapters

- Introduce terminology when it becomes useful and explain it in context.
- Build from foundations toward independent application and advanced reasoning. Connect chapters so later material can rely on earlier explanations.
- Explain mechanisms, assumptions, tradeoffs and limitations. Show how a result follows, including intermediate steps where they matter.
- Use worked examples, traced code, concrete cases, tables or diagrams to illuminate difficult ideas. Explain what the example shows and where its assumptions apply.
- Match the depth of explanations to the track's proficiency criteria. Cover the working knowledge needed at each stage without implying that reading proves mastery.
- Keep the instructional content self-contained. References and links can extend it, but a link to a book, paper or documentation page cannot substitute for the explanation.
- Avoid generic filler, repeated summaries and unexplained lists of terms. Prefer a coherent account that helps the reader understand why one idea leads to the next.

## Keep assessment separate

Do not add practice problems, quizzes, exercises, answer keys, prompts requiring a response or graded activities to the reading material unless the user explicitly requests them. Fully explained worked examples are welcome. Keep assessment work separate and follow the user's instructions when designing or administering it.

## Diagrams and navigation

Place useful visuals alongside the explanation. Keep diagrams readable and accurate, with meaningful labels and alternative text. Prefer embedded, repository-local images with editable sources when a diagram depends on a renderer that may fail. Check the actual rendered output and image paths.

At the top of each textbook entry, show the series, current title and position in the reading order. Include previous, index and next links where available. Repeat navigation at the bottom. Keep entry numbering and links consistent when the series changes.

## Review and verification

Read the material against the intended scope and proficiency criteria. Check that the prologue supplies context, examples explain the mechanisms and later chapters develop the promised depth. Check code, diagrams, Markdown links and navigation when tools are available. Record what was checked and what remains unverified. Avoid claiming a build or a complete treatment on the strength of a structural check alone.


## Complete volumes

Every literature series has a complete Markdown file and a single-page reading view on the site. Keep the individual chapters and appendices as the editable sources in a directory under `learning/` with a `README.md` index. Include all Markdown notes and appendices in that directory, including those in subdirectories. The generated `COMPLETE.md` collects them in reading order and preserves code, tables and references. Linked source files and external resources remain at their original locations.

After changing a series, run `python3 scripts/build-literature-volumes.py` and commit the regenerated volumes with the source changes. Run `python3 scripts/build-literature-volumes.py --check` to verify that the volumes are current. The site links each series and chapter to its complete view and offers a Markdown download. Edit the chapter sources rather than the generated volume.
