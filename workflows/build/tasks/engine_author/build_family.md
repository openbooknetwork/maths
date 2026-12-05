# Build what the story needs from a family of the engine

Build in hesap, the maths engine, what the story needs from one family: the scenes, fields and challenge goals its
plans mark `new`. The engine's source is in `../hesap`, and the book runs that source while you work.

You have one task for each family of the story, and you work them one at a time, in the order Winslow frees them:
the task of a later family is blocked until the family before it is verified. The context of each task gives its
family under `family`, the page folders that show the family under `pages`, their ids under `page_ids`, and under
`plans` the plan of each section with such a page.

Read these first, together in one turn:

- `../hesap/AGENTS.md`, how hesap is built and the traps of its code.
- The part "## Engine" of `content/<story>/.plan/brief.md`: the scenes, their fields and link ids, and the build
  order.
- The parts "## Interactivity", "## Challenge" and "## Contract" of each plan the context names, and the
  `page.yaml` of each page it names. They are your brief, and what a Contract marks `new` is your work.
- `content/<story>/.plan/rules.md`, the standing rules of this story.

Then read the family, in `../hesap/src/families/<family>/`, and what you use of `../hesap/src/kit/`.

## Steps

1. **Build.** Write each `new` scene and field of the family, with the fields and the link ids the Contract fixes.
   Build the scenes in the order "Build order" of the brief gives, and the challenge goals of the family's pages
   last. A part that a second family would use goes into the kit. Add the strings to the family's `i18n/en.yaml`
   and `i18n/tr.yaml`. A Turkish string that holds a school term takes the word `i18n/terms/tr.yaml` gives the
   term. Where that file has no entry for it, leave the Turkish string out, list the term in your report, and
   write no word for it from memory. Add the tests of each new scene and goal in `../hesap/test/`:
   - the scene with each control at its lowest and at its highest value
   - each value a text can link, at every step of its control's range
   - each goal over many draws, with every drawn target reached by the page's controls
2. **Assemble and test.** In `../hesap` run `node scripts/assemble.mjs`, then `npm test`. Fix each failure and run
   them again. Done when `npm test` passes.
3. **Check the pages.** From the book's root run `./node_modules/.bin/kitap check <story> <page ids>` with the ids
   the context gives. A line that starts `waiting:` is a text still to be written, and a line that starts `text:`
   is the writer's. Fix each problem that the engine causes. Done when the engine causes none.
4. **Try it.** Try each new interaction with real input, as the traps in `../hesap/AGENTS.md` say: at 390px wide
   by touch, with `SHOT_W=390 SHOT_H=780 SHOT_TOUCH=1 SHOT_INPUT=<steps> node scripts/shots.mjs <story>
   .cache/shots/engine-author <page id>`, and at a wide size by mouse, with the same command without the first
   three settings. "Captures" in `agents/report.md` gives the steps of `SHOT_INPUT`. Open the capture after each
   try. Done when each one works at both sizes.

Then check the task. It runs the book's check on the family's pages and every test of `../hesap`: where it says
the engine lacks something, the context lists the lines under `lacks`.

`npm test` and `node scripts/assemble.mjs` run over every family. A change of the kit that breaks a test of
another family is yours to put right before the task passes. Other agents work at the same time on the book's
pages. Write only under `../hesap`. Commits there are the user's.

What the next author of this family must know, and the code does not show, goes into `../hesap/AGENTS.md` where
it is a trap of the code, and into your report otherwise.

## The review

The family's verifier reads your change, and later the reviewers of the sections that show the family and the
story auditor look at the figure. Each writes a fault of the engine as a failure for you. Answer as "When your
work is reviewed" in `agents/reviews.md` says: put each failure right in `../hesap` before anything new is built
on it, then do steps 2 to 4, and build nothing new.

## Your report

The scenes, fields and goals you built, what you moved to the kit, the count of tests, and each point where a
Contract could not be built as written. Name each page whose text speaks of a name, a readout or a behaviour you
changed, and each term `i18n/terms/tr.yaml` lacks.
