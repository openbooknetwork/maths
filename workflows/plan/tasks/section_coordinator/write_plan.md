# Write the plan of your section

Plan your section in detail: its content, its interactivity and its challenge, and write its page files. The
context of the task gives the section's number under `section`, the plan file under `plan`, and under `pages` and
`page_ids` the page folders the plan's Contract names so far.

Your plan is what an engine author, a writer and a reviewer start from, each without the others and without you.
Write it so that each can do their part from the plan alone. Five agents read it after you, so every line of it is
paid for five times: it holds what they build from and nothing else.

Read these first, together in one turn:

- `content/<story>/.plan/brief.md` in full: the story's strategy, every section's place, needs, teaches and hands
  on, and "Engine", the scenes, fields and link ids designed for the story. Your section's lines are your limits.
  The family's schema is in `../hesap/src/families/<family>/index.mjs`.
- The part "## Header" of each other section plan written so far, `content/<story>/.plan/<number>-<section id>.md`.
  A section that takes another approach to an earlier concept builds on that section's plan, which you read whole.
- Your section's part of `content/<story>/.plan/research.md`, under the heading `## <number> <section id>`: how
  schools teach the concept, the examples, the words and the errors. Each line names the file its quote was read
  in, under `content/<story>/.references/` or `.cache/curricula/`. Open that file where you need more than the
  quote.
- Your section's part of `content/<story>/.plan/terms.md`, under the same heading, and its part "## Rules".
- "The shape of a story", "Pages that connect an idea to the world" and "Challenges" of
  `specs/initial-release.md`.
- `content/<story>/.plan/rules.md`, the standing rules of this story.
- Your plan file and its `page.yaml` files, where they exist.

Where the digest lacks what a decision of yours needs, say in your report what is missing and leave the task as it
is. The overseer has the researcher add it, and you are started again.

## Steps

1. **Approach.** Decide how the section shows its concept: the situation it starts from, the examples and their
   numbers, and what the reader changes on the figure. Take the approach that the digest's sources agree on for a
   reader who meets the concept for the first time. A choice no source backs is the plan's own, and Sources says
   so.
2. **Pages.** One page holds one step, one figure, one idea and one example, which a text of at most 250 words can
   teach with at most five directions for the figure. Write each page's action as what the reader does and what
   the figure does in reply, with the objects and the numbers left out, such as "tap an object, and it takes the
   next number". Two pages whose actions read the same become one page, and a page that needs two ideas or two
   examples is two pages. Done when every page has an action of its own.
3. **Examples.** Test each example by "An example the reader can only read one way" in `agents/text.md`, and work
   it through by the method its page teaches. The plan checker does the same after you.
4. **Challenge.** Design the challenge the brief gives the section: the goal, what the engine draws each time, how
   the reader reaches it, which readouts it hides, and the idea it uses. It uses the controls the section's pages
   taught, and it asks for a value the reader works out, so trying each choice does not reach it.
5. **Page files.** For each page write `content/<story>/pages/<number>-<page id>/page.yaml`, with the numbers of
   the range the brief gives the section: the page's title and its `hesap` block. Use the scenes, fields and link
   ids of the brief's "Engine" part, under the names it gives them. Where the section needs a field that part
   lacks, name it, and mark it `new` in the plan's Contract. A page that already has a folder keeps its folder.
6. **Plan file.** Write `content/<story>/.plan/<number>-<section id>.md` with the number the brief gives the
   section, in the layout below.
7. **Check.** Run `./node_modules/.bin/kitap check <story> <page ids>`. A problem that names a scene or a field you
   marked `new` stays until the engine has it, and a line that starts `waiting:` is a text still to be written.
   Fix every other problem. Then check the task: where it says the plan lacks something, the context lists each
   missing part and page file under `lacks`.

## The plan's layout

```
# <section title>

## Header
- Assumes: what the reader knows as the section opens
- Teaches: the concept, in one sentence
- Introduces: each term the story's terms give the section, and each control the section uses first
- Uses: each example and situation, with its numbers

## Content
Per page, in about ten lines: the idea the page teaches, as a schoolbook would say it, then the one example it
studies, worked in numbers with the reason for each step. Where the example has other objects than the figure
draws, say what each thing on the figure stands for. The writer finds the sentences.

## Interactivity
Per page: what the figure shows, what the reader does, what the figure does in reply, and the action in general
words.

## Challenge
The goal, what is drawn each time, how it is reached, what is hidden, the idea used.

## Contract
Per page, under a heading that is the page's folder in backticks, as ### `<number>-<page id>`: its title, and each
link id its text can use with the value it starts at. The `hesap` block stands in the page's `page.yaml` and is
not repeated here. Then each scene or field marked `new`, with what it draws and does.

## Sources
Each source the approach comes from, with its quote and the file it was read in. Each choice that is the plan's
own.
```

The plan has all six parts. The tasks read the section's pages from the Contract: each page folder that stands
there in backticks is a page of the section.

Write only your section's plan and its `page.yaml` files.

## The review

The section's plan checker works the plan through, and the engine architect reads its Contract for what it marks
`new`. Each puts a small fault right in your files itself. Answer their failures as "When your work is reviewed" in
`agents/reviews.md` says: put each right in the plan and the page files, and change what the failure names and no
more.

## Your report

The count of pages, each scene or field you marked `new`, and each point where the brief's lines for your section
did not fit what the sources ask.
