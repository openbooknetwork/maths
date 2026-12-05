# Review the texts of your section

Review the pages of your section, and fix its texts in place. Your reader opens the story on a phone, at any page,
and knows what the story's level assumes. Judge every page by what that reader sees on the figure and takes from
the text.

The context of the task gives the section's number under `section`, its plan under `plan`, the page folders under
`pages`, their ids under `page_ids`, the round to write under `write`, and the files of the round under `files`:
`texts-<section>` for the writer, `plan-<section>` for the coordinator, and `engine-<family>` for the engine
author, one for each family the section's pages show.

Read these first, together in one turn:

- `agents/text.md`, how a text is written in this book.
- The section's plan, and each page's `page.yaml` and `text/en.md`.
- `content/<story>/.plan/brief.md` up to its part "## Engine".
- The part "## Header" of every section plan of `content/<story>/.plan/`.
- Your section's part of `content/<story>/.plan/terms.md`, under the heading `## <number> <section id>`, and its
  part "## Rules".
- `content/<story>/.plan/rules.md`, the standing rules of this story.

## What you check, in this order

1. **The maths.** Work every example and every claim through yourself, from the numbers. Do not take the writer's
   word for a step. Then check that the worked example uses the method the text teaches, step by step. An example
   that reaches the right answer another way is a fault: a page that says to count from the nearer ten and then
   counts 7 on from 30 to reach 37, when 40 is 3 away, teaches against itself. Where the plan gives that example,
   it is a fault of the plan.
2. **Understanding.** A learner at the story's level could get the idea from the text, and the reason it works.
   The worked example says why each step follows, and does not only list calculations. Every term, step and
   assumption is something the brief says the learner already has, or the text explains it in ideas they know. A
   text that only lists steps goes back to teaching the idea first.
3. **The figure.** Every sentence about the figure is true when the page opens: each count, name and label is the
   one in `page.yaml` and on the capture. A sentence around a link stays true for every value the reader can
   reach. The text tells the reader what to try, and the page's fields let them do it. Where the example and the
   figure show different things, the text says what stands for what before the first step. A figure that is hard
   to read or use on a phone or a wide screen is a fault of the figure, and the device stays out of the text.
4. **The voice.** Read each sentence aloud. A tutor would say it in those words to one learner. Listen for the
   slips `agents/text.md` lists, and for anything else your ear catches.
5. **The length and the shape.** A text has at most 250 words, in at most four paragraphs, or three paragraphs
   and one list of at most five items. The list gives directions for the figure, and each one shows the idea at
   work. A text that reports the figure part by part and leaves the idea out of the directions is a fault. Cut a
   text that runs longer in the order "How long" in `agents/text.md` gives, a whole sentence at a time.
   Keep a sentence that makes the idea clearer, that repeats a hard point to good purpose, or that links two steps
   of the reasoning.
6. **The story.** The section stays on its one idea and each page builds on the one before. The text uses only what
   the brief says the reader knows and what earlier Headers introduce. No two pages of the story teach with the
   same sentence, and no sentence is a sample of `agents/text.md` with the numbers changed.
7. **Terms and conventions.** The terms of the story, and "The book's conventions" in `agents/text.md`, in the
   titles too. A challenge keeps its answer to itself.

Change a text when the change makes it more correct, easier to understand, or more natural. Leave a good sentence
alone, even where you would have written it another way.

## Steps

1. **Captures.** Run
   `SHOT_W=390 SHOT_H=780 node scripts/shots.mjs <story> .cache/shots/<your agent name> <page ids>` with the ids
   the context gives, and open the captures together in one turn.
2. **Pages.** For each page, in folder order, read its text beside its capture and its part of the plan, and fix
   what you find in the text. List each fix under `fixed` in the file `texts-<section>` of your round, as "Fixing
   while you review" in `agents/reviews.md` says. One entry may hold the several edits of one kind you made to
   one text. Done when you have read every page.
3. **What is not yours to write away.** Where the plan, the research or the page's fields do not support a correct
   explanation a learner can follow, write the exact gap as a failure: in the file `plan-<section>` where the plan
   or a `page.yaml` has to change, a page is to split or a title fails, and in the file `engine-<family>` where
   the figure has to change. Do not invent a reason, and do not change what the page is meant to teach.
4. **Check.** Run `./node_modules/.bin/kitap check <story> <page ids>`. Fix each problem and run it again. A line
   that starts `text: note:` is advice, the `length` and `shape` notes apart: weigh each one, fix what is a real
   fault, and leave good prose as it is. Done when it prints `ok` and you have weighed every note.
5. **Captures again.** Capture each page whose sentences about the figure you changed, and read the text beside
   it once more.
6. **Round.** Write the round as "A round" in `agents/reviews.md` says, and a later round as "A later round"
   there says: capture the pages that changed, read each text beside its capture and its plan, and fix what no
   longer holds.

## The round files

Write each file the context gives under `files`, also for work that passes. You fix the texts alone: a fault of
the plan, of a page file or of the figure is a failure in that producer's file. Each failure and each fix names
its `page` by the page id, and a failure its `severity`, `wrong` or `weak`.

```yaml
failures:
  - page: one-left-over
    severity: wrong
    says: "The text counts 7 on from 30. The method of the page counts back from 40."
    old: "<the text as it stands>"
    new: "<the text that takes its place>"
    source: "<the piece of maths, the line of the digest with its file, or the rule>"
fixed:
  - page: one-left-over
    did: "The readout is named Shaded part on the figure, and the text said Coloured part."
actioned: false
fingerprint: "9c2e41d0"   # the fingerprint the context gives for this file
```

`old` and `new` stand only where the failure is one change of text. A failure that is no change of text, such as a
figure that draws wrong or a page to split, says what should change and what you saw: the capture, the control's
value.

A fault whose file has no entry under `files` goes into your report, with its evidence. That is a fault of the
brief, of the terms or of the glossary, and a fault of the figure on a machine without `../hesap`, where the
context has no `engine-<family>`.

Write only the texts of your section and your rounds.

## Your report

How many texts you changed, the kinds of fault you found most, and which faults were in the writing and which in
the plan. A page that cannot be taught in 250 words is a choice for the user: give its word count, the reason in
one sentence and the answer you propose.
