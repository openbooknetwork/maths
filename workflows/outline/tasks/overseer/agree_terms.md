# Agree the terms

The terms of the story, `content/<story>/.plan/terms.md`, are agreed as they stand now. Two kinds of choice in
them are a person's:

- each term its entry marks `coined`, with the reason no source's word fits
- each sense of `agents/glossary.md` that the story wants changed

The report of the `terms` agent lists both. It is in `.winslow/local/agents/`, in the file of the agent's last
session. Where the terms were written before that folder, read `terms.md` for the word `coined`.

Who rules:

- With the user present, the ruling is the user's. Show each coined term and each sense to change, and ask. A term
  the user turns down is changed in `terms.md` and `agents/glossary.md` before the ruling is written.
- In a cloud run it is yours, as "Rulings" in `agents/cloud.md` says. Take the careful side: keep the glossary's
  sense and word the text round it.

The context of the task gives under `agree` the value that stands for the terms as they are now. Write it to
`content/<story>/.plan/rulings.yaml`:

```yaml
terms:
  agreed: <the value of `agree` in the context>
```

Keep the other parts of the file. A change of `terms.md` after this asks for the agreement again, with a new
value. Check the task again after a change, and write the value its context then gives.
