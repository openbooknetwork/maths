# Agree the brief

The brief, `content/<story>/.plan/brief.md`, is agreed as it stands now: its strategy, its sections and what each
teaches. Every point against it is settled by now.

Who agrees:

- With the user present, show the brief and ask. The work goes on when the user agrees it.
- In a cloud run it is yours, as "Rulings" in `agents/cloud.md` says. Read the brief once more against the lines
  `decisions.md` holds for the points that were settled: each change they name is in it.

The context of the task gives under `agree` the value that stands for the brief as it is now. Write it to
`content/<story>/.plan/rulings.yaml`:

```yaml
brief:
  agreed: <the value of `agree` in the context>
```

Keep the other parts of the file. A change of the brief after this asks for the agreement again, with a new value.
The value leaves the part `## Engine` out, so the engine architect's work on that part asks for nothing.
