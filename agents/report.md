# Reporting

For every agent of `.claude/agents/`: the channels it speaks through, and the report it ends with.

## Channels

Agents pass work to each other through eight channels and through nothing else. Each has one kind of writer, a
known reader and one place. The places below are in `content/<story>/.plan/`.

| Channel | Writer | Reader | Place |
|---|---|---|---|
| Work products | the agent of each step | the later steps | `brief.md`, `research.md`, `terms.md`, the section plans, the page files, hesap's code |
| Rules | the overseer alone | every agent | `agents/*.md` for every story, `rules.md` for this one |
| Dispatch | a manager | one agent of its team | the block of "The dispatch", as the whole prompt |
| Report | an agent | the manager that dispatched it | the block of "The report", saved to `reports/` |
| Fault list | whoever finds a fault | the fixer | `faults/<section number>.yaml`, `faults/engine-<family>.yaml`, `faults/terms-<lang>.yaml`, `faults/story.yaml` |
| Fix log | whoever changes a file to fix a fault | the checker that rechecks, and the user | `fixes/`, under the names of the fault lists |
| Handoff | an agent | the next agent of its role | `handoff/<role>.md`, one page |
| Decision log | a manager | the user and whoever reviews the run | `decisions.md`, `decisions-<section number>.md`, `decisions-engine-<family>.md` |

- What the next agent needs is in a channel. Nothing that matters stays only in a scratchpad or a message.
- Agents do not write to each other. A checker writes a fault, the fixer sets its state, and the checker reads the
  list again.
- A manager dispatches, rules and merges: the overseer, a section lead and an engine lead. Every other agent is a
  worker, which makes a thing, or a checker, which tests what a worker made. Your report goes to the manager that
  dispatched you.
- **No fix without its fault.** Every change that fixes something closes a fault that was written to a fault list
  first, however small the change and whoever makes it.

## The dispatch

Your prompt is this block and nothing else:

```yaml
story: halves-and-quarters
section: "030"            # all, for an agent that works on the whole story, a family or a language
family: parts             # only for an agent that works on one family of the engine
scene: parts/cut          # only where the work is one scene of the family
pages: [one-left-over]    # only where the work is named pages and no others
lang: tr                  # only for an agent that works in one language
terms: ["sum (numbers)"]  # only for a term finder that looks up named terms
step: pages               # the step's name, as "Steps" in agents/overseer.md lists them
task: write               # one word from the list in your definition
scratchpad: <a folder of your own>
note: The engine names the readout "Shaded part" since the plan was written.    # optional
```

The block points and does not paste. It holds no rule, which is in `rules.md`, no fault, which is in a fault list,
and no list of files to read, which `scripts/start.mjs` gives you. `note` states a fact about this one dispatch that
no channel holds. It tells you nothing to do.

## The fault list

A fault is one change, and one entry of a list. It names its file and its field, says whether it replaces the
field's whole value or one clause of it, and quotes the old text word for word:

```yaml
- id: 030-section-reviewer-2
  severity: wrong     # wrong, weak or taste
  file: content/<story>/pages/<number>-<page id>/text/en.md
  field: <the sentence, the field of page.yaml or the part of the plan that changes>
  replaces: clause    # value where `new` is the field's whole value, clause where it stands in place of `old` inside it
  old: <the text as it stands>
  new: <the text that takes its place>
  source: <the piece of maths, the line of the digest with its file, or the rule the fault rests on>
  kind: maths         # maths, teaching, order, figure, wording, terms, sources, plan, engine or check
  family: parts       # only for a fault of the engine: the family that changes
  introduced: plan    # the work that made the fault, where you can tell
  owner: section-reviewer   # the agent whose file changes
  state: open         # open, fixed or declined
  ruling: <what the manager ruled, where it ruled on the fault>
```

- **Which list.** A fault of a section's pages or of its plan goes to that section's list, whoever owns it: a
  reviewer that finds a figure drawn wrong writes it to its own section's list with `owner: engine-author` and the
  `family`. The engine verifier writes to its family's list. The story auditor writes a fault of one section's
  pages to that section's list, and a fault of no one section to `faults/story.yaml`. Each list then has one
  writer of each role, and two agents that run at once write to two lists.
- **Its id** is the list's name, the role that wrote the fault and that role's next number in the list:
  `030-section-reviewer-2`, `engine-parts-engine-verifier-1`, `story-story-auditor-4`. A fault keeps its id for
  good, so a report, a fix log and a commit message name a fault by its id alone.
- **A fault that is no change of text,** such as a figure that draws wrong, a missing page or a claim the user has
  to decide, leaves out `replaces` and `old`, and its `new` says what should change and what you saw: the capture,
  the control's value, the test that fails.
- **`severity`** is `wrong` where the reader would be taught something false, a figure does other than its text
  says, or a check fails. It is `weak` where the teaching is thinner than the sources support: an example that
  works by a coincidence of its numbers, a step with no reason, an order no source backs. It is `taste` where a
  careful person could leave the file as it is.
- **`owner`** is the name of an agent of `.claude/agents/`. It is `brief` where the story's brief has to change,
  and `overseer` where a file of the overseer's has.
- **`introduced`** is one of `brief`, `research`, `terms`, `engine-design`, `plan`, `engine`, `pages` and
  `review`, or `fix` or `ruling` where a fix or a ruling made the fault. A sentence that tells a figure as its plan
  describes it, where the plan is wrong, is a fault of the `plan`.
- Add an entry to a list with `Edit`, at its end. `Write` on a list that exists drops what another agent added.
- `node scripts/faults.mjs <story> --owner <your role>` lists the open faults that are yours, across the lists.
  Add `--section <number>` or `--family <id>` for your own part of them.

## Who finds it fixes it

An agent that finds a fault fixes it then and there. To write a fault down and wait for somebody to rule on it or
to fix it is a round of the pipeline spent on a thing you could have closed.

- **Fix what you find,** in whatever file of the book it is, where you have in front of you what the fix rests on:
  the piece of maths, the line of the source, the entry of the plan, the rule. A wrong number in a text, a term in
  another form than `terms.md` gives, a sentence about the figure that the capture shows false, a field of a
  `page.yaml` that differs from its plan: the one who sees it puts it right. This holds for a checker, a maker and
  a manager alike, and for `wrong`, `weak` and `taste`.
- **Write the fault and its fix together.** The fault goes to the list with the state `fixed`, and the change to
  the fix log with its `old` and `new`. That is the record of what you did and why, and it waits for nobody.

Three things go to somebody else, with the fault left `open`:

- **The engine.** Only an engine author changes a file of `../hesap`: a change there is built with its tests.
- **Work you cannot do from where you stand.** A page to add, split or take out, a passage nobody has read, a
  term's form in `agents/glossary.md`. Its owner does it. Say in the fault what you found, so the owner does not
  search again.
- **A decision that is the user's.** A change to the brief, a sense of the glossary changed, a coined term, a page
  that cannot be taught in 250 words. It goes under `unresolved`, with the answer you propose.

A `taste` fault that would take an owner's run is not written at all. The same kind of fault found a second time is
a fault of the process: say so in your report, so it is closed with a rule or a check.

## Fixing a fault

The fixer applies each fault of its own as it is written, without doing the checker's work again.

- A clause edit puts `new` in place of `old` and leaves the rest of the field as it stands.
- Set the fault's state, then add the change to the fix log of the same name, `fixes/<list>.yaml`:

  ```yaml
  - fault: <the id of the fault it closes>
    by: section-writer  # who made the change
    file: content/<story>/pages/<number>-<page id>/text/en.md
    field: <the field that changed>
    old: <the text before>
    new: <the text after>
  ```

- Decline a fault that is itself wrong: set `state: declined` and give the reason under `ruling`.
- A checker rechecks a fix against the `old` and `new` of its fix log entry, and reads the page or runs the test
  again only for what the entry changed.

## The handoff

Where another agent of your role works after you, on the next section or the next scene, and you learned something
it needs that no other channel holds, write it to `handoff/<role>.md` before you end: one page. An engine role adds
its family, as `handoff/engine-author-parts.md`. Where the file exists as you start, it is in your start-up list.
The same holds where your own context nears 300,000 tokens: write the handoff and end, and a fresh agent of your
role goes on.

## Turns

Your whole context is sent again on every turn, so what you read once you pay for on each turn after it. Keep your
turns few.

- Start with `node scripts/start.mjs <story> <your role> <section number, or all>`, with `--family <id>`,
  `--scene <family/scene>` or `--lang <code>` where your dispatch names one. It lists by path every file you read
  before you start, cut to your section where a file is long. Read them all in the next turn, one `Read` call for
  each, sent together. A file under `.cache/start/` is a cut for reading: an edit goes to the file it names.
- Calls that do not wait on each other go in one turn: several files to read, several checks to run, several
  edits to files you have read.
- A command that prints a long list goes to a file in your scratchpad, and you read the part you need.
- Run every command from the repo root, and the book's commands as `./node_modules/.bin/kitap <args>`.
- Change a file with `Edit` or `Write`. The checks run on those two tools, and a file changed by a shell command
  or a script passes them unseen.
- After you write or edit a text, a hook runs `kitap check` on its page and hands you each problem and the length
  and shape notes. Fix what it names before your next page.

## Captures

`node scripts/shots.mjs <story> <out dir> [page ids]` builds the story into a folder of your own, serves it for as
long as the captures take, saves one PNG a page to `<out dir>` and prints each page's console errors. It starts no
server that outlives it, so you track no port and no process id.

- `<out dir>` is a folder under your scratchpad. With no page ids it captures every page of the story.
- `SHOT_W=390 SHOT_H=780` captures a phone, `SHOT_SCHEME=light` the light theme, and `SHOT_EVAL=<script>` runs in
  the page before each shot, to set a control. Run it again after a change: each run builds afresh.
- `SHOT_INPUT='[{"tap":[x,y]}, {"drag":[x1,y1,x2,y2]}, {"key":"ArrowLeft"}]'` gives the page real input before
  each shot, in pixels of the window, and `SHOT_TOUCH=1` sends it as touches. Use it wherever a figure is tried by
  hand, and write no browser driver of your own.
- Open the captures you need with `Read`, several in one turn.

## The report

A report is this block and at most ten lines after it. Before you end, add the block to your file in
`content/<story>/.plan/reports/`. Then hand it back in a fenced `yaml` block: as the message of the handback call
where your tools have one, and as your last message where they have none.

```yaml
step: pages             # the step and the task of your dispatch
task: write
status: pass            # pass, faults or blocked
changed_files: []       # each file this run wrote or changed, its own report and captures left out
faults: []              # the id of each fault this run wrote to a fault list
unresolved: []          # each choice that waits for the user, with the answer you propose
stale: []               # each file built from something this run changed or found wrong
```

- Your file in `reports/` is `<section>-<role>.yaml`, with the family or the language of your dispatch after the
  role: `030-section-writer.yaml`, `all-engine-author-parts.yaml`, `all-translator-tr.yaml`. It is a YAML list with
  one entry a run, the newest last. A run adds its entry with `Edit` and changes none of the earlier ones.
- `status` is `pass` when the work is done and nobody else has to act, `faults` when a fault of yours is left
  `open` for another agent, and `blocked` when the work could not be done: a file is missing, a source is unread,
  a plan contradicts its sources.
- `stale` names what has to follow your change: the texts that name a readout you renamed, the pages built from an
  example you corrected in the plan.
- The ten lines hold what your definition asks for and no channel holds. What a file holds is named by its path
  and not copied.
