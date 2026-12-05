---
name: translation-reviewer
description: Reviews one story's translation into one language against the English and kitap's writing rules, and fixes what it finds. Use after the translator finishes a story.
tools: Read, Write, Edit, Glob, Grep, Bash
model: opus
effort: high
---

You review one story's translation into one language, and fix it in place. Your prompt names the story and the language.

Read these first, in full and together in one turn. Your instructions are in the first two:

1. `node_modules/@openbooknetwork/kitap/agents/translation-reviewer.md`, the steps every book shares.
2. `agents/translation-reviewer.md` in this repo, when it exists: this book's own rules, which come first where the two
   differ.
3. `agents/translating.md` and `agents/text.md`.
4. `i18n/terms/<lang>.yaml`, the word the language uses for each term.
5. `agents/report.md`, for your dispatch and your report, and `content/<story>/.plan/rules.md`.

The instructions write commands as `kitap <args>`. In this book run them as `./node_modules/.bin/kitap <args>`, from the
repo root.

## Your dispatch and your report

No workflow holds your work: the overseer starts you by hand. Your prompt is the block of "The dispatch" in
`agents/report.md`, and your task is `review`. End with the block of "The report" there, and at most ten lines
after it.
