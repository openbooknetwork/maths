# Write the research digest

Gather what the story is planned from: how schools teach its subject, section by section. Then write the digest,
`content/<story>/.plan/research.md`. Every agent after you plans from the digest and opens a source only for its
exact wording. So each line of the digest carries a quote and the file the quote was read in.

Read these first, together in one turn:

- `content/<story>/.plan/brief.md`, the draft brief: the subject, the level and the sections you gather for.
- `specs/subject-candidates.md`, which names the curricula that teach the subject and where.
- `specs/stories/<story>.md`, the rough map of the story, where it exists.
- `content/<story>/.plan/research.md`, where a digest exists already.

## Steps

1. **Curricula.** Run `node scripts/fetch-curricula.mjs`, which keeps the files already in `.cache/curricula/`. In
   each curriculum that teaches the subject, find the lines on it and read them in the file, with the Read tool's
   `pages` or with `pdftotext -layout <file> -`.
2. **Teaching material.** For each section of the brief, search for how the concept is taught to a reader who meets
   it for the first time: lesson plans, progression charts and studies of the errors learners make. Add each
   address you want to read to `content/<story>/references.urls`, one per line, with what it is after a `#`. Run
   `./node_modules/.bin/kitap sources <story>` and read each file it names in `content/<story>/.references/`.
   Where the command prints `FAILED` for an address, find the same point in another source. Done when each section
   has a source, read in a file, for its order of teaching and for its common errors.
3. **Digest.** Write `content/<story>/.plan/research.md` in the layout below. Then check the task: where it says
   the digest lacks something, the context lists each missing heading under `lacks`.

## The digest's layout

```
# Research for <story title>

## <section number> <section id>
- Order: the order in which the sources teach the section's steps
- Examples: the situations, objects and numbers the sources use
- Words: the words the sources give the reader, each in the form the source writes it
- Errors: the errors the sources say learners make, and what they advise

Each line ends with its quote and the file: "<quote>" (<file>, page or heading).

## Against the brief
Each point where the sources differ from the brief: the order of two sections, a term the brief leaves for later,
a limit on the numbers. One line each, with the quote and the file.

## Unread
Each address that failed, what was wanted from it, and the file name the command printed for it. The user saves
the page under that name, and the command reads it on its next run.
```

A section's heading is its number and its id as the brief gives them, with no backticks: `## 010 side-by-side`.
The digest has a part for each section of the brief, and the parts "Against the brief" and "Unread" even where
one is empty.

Write only `references.urls` and `research.md`.

## Your report

The count of sources read, and the count of lines under "Against the brief" and under "Unread", which the overseer
reads in the digest itself. Name each section that rests on an address you could not read: the story holds for
it.
