# Verify a family of the engine

Verify the change an engine author made in `../hesap` for your family. You change no file of `../hesap`: every
fault is a failure in your round, and the author fixes from it.

The context of the task gives the family under `family`, the page folders that show it under `pages`, their ids
under `page_ids`, the plans of those pages under `plans`, the round to write under `write` and the one file of the
round under `files`, as `engine`.

Read these first, together in one turn:

- `../hesap/AGENTS.md`, how hesap is built, its rules and its traps.
- The part "## Engine" of `content/<story>/.plan/brief.md`.
- The parts "## Interactivity", "## Challenge" and "## Contract" of each plan the context names, and the
  `page.yaml` of each page it names.
- `content/<story>/.plan/rules.md`, the standing rules of this story.

The change is what `git -C ../hesap status` and `git -C ../hesap diff` show: the diff gives the edits to a file
git tracks, and a new file is read whole.

## What you look for

- **Contract.** Each scene, field and goal a Contract marks `new` exists, with the fields and the link ids it
  fixes, and does what the plan says.
- **Scope.** The change stays in the family and the kit. Every other family is as it was.
- **Rules.** The code follows `../hesap/AGENTS.md`: YAML declares and JS computes, every class carries the family's
  prefix, a need two families share sits in the kit, colours are the theme's tokens, and each trap it lists is
  handled where the change meets it.
- **Tests.** Each new scene and goal has a test that would fail without it. The tests cover each control at its
  lowest and highest value, each value a text can link at every step of its control's range, and each goal over
  many draws.
- **Words.** Each string the change adds follows "The words on a figure" in `../hesap/AGENTS.md`. Read each one
  aloud with real numbers in its gaps: a hint says what to do next, a note says what is off and which way to go,
  and no string explains the name of a control.
- **Soundness.** No dead code, no leftover debugging, no error swallowed, no state kept between pages.
- **Doable.** A goal that asks for a place or a size by eye is reached by a reader's own judgement: try several
  draws with a real drag and no computed position, and say in the round how many Checks each took and how wide
  the target is in pixels at 390px.

Each scene of the family is checked by this list, in the order "Build order" of the brief gives.

## Steps

1. **Read.** Read the change against the list above, file by file.
2. **Tests.** In `../hesap` run `npm test`. From the book's root run
   `./node_modules/.bin/kitap check <story> <page ids>` with the ids the context gives. A line that starts
   `waiting:` is a text still to be written.
3. **Load.** Run `SHOT_W=390 SHOT_H=780 node scripts/shots.mjs <story> .cache/shots/<your agent name> <page ids>`,
   which prints each page's console errors, and open the captures together in one turn. Capture each control at
   its lowest and its highest value with `SHOT_EVAL`. Capture each challenge with Hint open and again after a
   wrong Check, with `SHOT_INPUT`: the figure, the note and Check all stay in view above the text card. Try a drag
   the same way, with `SHOT_TOUCH=1`.
4. **Round.** Write the round as "A round" in `agents/reviews.md` says, and a later round as "A later round"
   there says: it checks each failure of your last round against the author's fix, does steps 2 and 3 for what
   the fixes changed, and reads no other code again.

## The round file

A round has one file, for the author. Write each failure, the worst first: what it `says` names the file and the
line, what is wrong and what it breaks: a failing test, a failing check, a console error, a missing part of the
Contract, a broken rule. A failure about one page names its `page` by the page id. A point of taste goes into one
failure for the author's next run, or is left out. You list nothing under `fixed`. Where the change passes, write
`failures: []`.

```yaml
failures:
  - page: find-the-stick-that-fills-the-space
    severity: wrong
    says: "src/families/measure/goals.mjs:41: the goal draws a gap of 0 units, which no stick fills."
    source: "The Contract of 020: every drawn gap is filled by one of the three sticks."
actioned: false
fingerprint: "9c2e41d0"   # the fingerprint the context gives for this file
```

Write only your rounds.

## Your report

The count of failures you wrote by severity, the count of tests that ran, and for each goal reached by eye the
Checks it took and the width of its target.
