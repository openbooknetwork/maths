# Settle the points against the brief

Three things are settled before the brief is agreed:

- **Each point of "Against the brief"** in `content/<story>/.plan/research.md`: a place where the sources differ
  from the brief. Change the brief, or keep it and write the reason to `content/<story>/.plan/decisions.md`.
- **Each address of "Unread"** in the same file that a section rests on. With the user present the story holds:
  the user saves the page under the file name the digest gives. Then start the `researcher` by hand with the task
  `add`, as "Your tasks" in `agents/overseer.md` says. An address no section rests on needs no ruling.
- **Each place where the terms differ from the brief's wording.** The report of the `terms` agent lists them.
  Change the brief to the term's form, or write the reason to `decisions.md`.

Who rules:

- With the user present, the ruling is the user's. Show each point, and ask.
- In a cloud run it is yours, as "Rulings" in `agents/cloud.md` says. Take the careful side.

Change the brief first. Then check the task: its context gives under `agree` the value that stands for the two
parts of the digest as they are now. Write it to `content/<story>/.plan/rulings.yaml`:

```yaml
against-the-brief:
  agreed: <the value of `agree` in the context>
```

Keep the other parts of the file. A change of "Against the brief" or of "Unread" after this asks for the ruling
again, with a new value. A change to the sections of the brief, their numbers or their ids, makes the digest and
the terms ask for their work again. That work is the researcher's and the terms agent's.
