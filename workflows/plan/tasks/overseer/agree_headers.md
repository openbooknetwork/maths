# Agree the Headers across the sections

Every plan is checked by now. Read the part "## Header" of each plan of `content/<story>/.plan/`, the files
`<number>-<section id>.md`, in the sections' order, and check:

- Each "Assumes" is taught by an earlier section or by the story's level.
- Each term and control appears first in the section that introduces it.
- Each example and each reader action belongs to one section.
- Each challenge uses what its section and the earlier ones taught, and the last challenge combines several.

A fault is put right in the plan, by you, with the user where it is more than a clause. Write what you changed and
why to `content/<story>/.plan/decisions.md`. Winslow sees the change and asks the plan's checker and the engine
architect again: run the launcher for `plan` again, and this task waits until their rounds pass. A fault that
changes the brief asks for the brief's agreement again, in `outline`.

Who agrees:

- With the user present, show the Headers in the sections' order, and ask. The work goes on when the user agrees
  them.
- In a cloud run it is yours, as "Rulings" in `agents/cloud.md` says.

The context of the task gives under `agree` the value that stands for the Headers as they are now. Write it to
`content/<story>/.plan/rulings.yaml`:

```yaml
headers:
  agreed: <the value of `agree` in the context>
```

Keep the other parts of the file. A change of a Header after this asks for the agreement again, with a new value.
The `build` workflow waits for it: a fix of `build` that changes a Header blocks every task there until the
Headers are agreed again.

## Your report

Each fault you put right in a plan, and what the user said to the Headers.
