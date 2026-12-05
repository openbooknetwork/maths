# Audit the story

Audit the finished story as its reader meets it, against the research digest and the maths itself. You change no
file of the book and none of the engine: every fault is a failure in your round, its producer fixes it, and you
check the fix. An audit that fixed its own findings would have nobody to check them.

Every agent before you worked from the story's plans. You judge the story by its pages, the sources and the maths,
so a fault that began in a plan shows in your round. The plans and the rest of the brief stay closed to you.

Your reader opens the story on a phone, at any page, and knows what the story's level assumes.

The context of the task gives the round to write under `write` and the files of the round under `files`:
`texts-<section>` and `plan-<section>` for each section, and `engine-<family>` for each family.

Read these first, together in one turn:

- The line of `content/<story>/.plan/brief.md` that starts `- **Level:**`: what the reader knows as the story
  opens. Find it with `grep`, and read no other part of the brief.
- `content/<story>/.plan/rules.md`: what is already ruled for this story. A point a rule settles is no fault.
- `content/<story>/.plan/research.md`: how schools teach the subject, and the errors learners make. Each line names
  the file its quote was read in, under `content/<story>/.references/` or `.cache/curricula/`.
- "The shape of a story", "Pages that connect an idea to the world" and "Challenges" of
  `specs/initial-release.md`, "What a text does" and "How long" of `agents/text.md`, and "The words on a figure" of
  `../hesap/AGENTS.md`.
- Every page of the story, in folder order: `page.yaml` and `text/en.md`.

## What you look for

- **Maths.** Every statement is true, in the text and on the figure, for every state the reader can reach. Each
  example shows the idea its page states, and uses the method its page teaches, step by step. An example that
  reaches the right answer another way is a fault, even when every number in it is right.
- **Teaching.** Each text teaches its idea before it gives instructions, in the three parts of "What a text does".
  Read the first two parts of each text with the figure out of mind: the idea and its example stand there, in the
  plain words of a schoolbook, with no control named and no report of the screen.
- **Order.** Each page uses only what the level assumes and what an earlier page taught. A word or a control is
  explained on the page where the reader first meets it.
- **Sources.** The story teaches each step in an order the digest's sources support. Each error the digest reports
  for a section meets a page that lets the reader see it and correct it.
- **Examples.** The numbers and situations show the general case. An example that works by a coincidence of its
  numbers is a fault.
- **Challenges.** Each challenge is reached by the idea it names, with the controls its section taught. The text
  and the readouts keep the answer to themselves, and a new draw gives a new task. A reader at the story's level
  can do it by eye and by hand: work each draw out as that reader would, with the sums the level assumes and a
  finger on a 390px screen, and say how many tries it took.
- **Words on the figure.** Each goal line, note, hint and readout name reads as plain teaching with the numbers of
  the case in it. Press Hint and a wrong Check on every challenge and read what they say.
- **Figures.** Each figure shows what its text says, at phone size and wide. Each control does what the text says
  it does, at its lowest value, at its highest and after repeated use.

## Steps

1. **Read.** Read the pages in order as the reader does, and note each point of the list above as you meet it.
2. **Load.** Run `SHOT_W=390 SHOT_H=780 node scripts/shots.mjs <story> .cache/shots/story-auditor/phone` and
   `node scripts/shots.mjs <story> .cache/shots/story-auditor/wide`, which capture every page, and open each
   capture beside its text, several in one turn.
3. **Try.** On each page with a control, set the control to its lowest and its highest value with `SHOT_EVAL` and
   capture the page again. On each challenge page capture three draws, and press Hint and a wrong Check with
   `SHOT_INPUT`, as "Captures" in `agents/report.md` says.
4. **Round.** Write the round as "A round" in `agents/reviews.md` says. A later round is as "A later round" there
   says: check each failure of your last round against its producer's fix, capture the pages the fixes changed
   and read them again, and write a failure only for what a fix broke or left undone. A failure its producer left
   with a `reply`, and a point `rules.md` settles, stay closed.

## The round files

Write each file the context gives under `files`, also for work that passes. Each failure goes into the file of the
producer whose file changes: `texts-<section>` for a sentence, `plan-<section>` for a plan, a page's fields or a
page to add or split, and `engine-<family>` for a figure. Write the failures of a file the worst first, each with
the `page`, the sentence, field or capture that shows it, the source line or the piece of maths it goes against,
and what the reader takes from it. A point of taste is left out. You list nothing under `fixed`.

```yaml
failures:
  - page: one-left-over
    severity: wrong
    says: "The text counts 7 on from 30. The method of the page counts back from 40."
    old: "<the text as it stands>"
    new: "<the text that takes its place>"
    source: "<the piece of maths, the line of the digest with its file, or the rule>"
actioned: false
fingerprint: "9c2e41d0"   # the fingerprint the context gives for this file
```

`severity` is `wrong` or `weak`, as "A failure" in `agents/reviews.md` gives them. `old` and `new` stand only
where the failure is one change of text.

A fault whose file has no entry under `files` goes into your report, with its evidence. That is a fault of the
brief, of the terms or of the glossary, a fault of no one section, and a fault of the figure on a machine without
`../hesap`, where the context has no `engine-<family>`.

Write only your rounds.

## Your report

The counts of your failures by severity and by producer, each fault that has no file, and each point where the
story is right and the digest's sources teach it another way.
