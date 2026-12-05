# Reporting

For every agent of `.claude/agents/`: how it keeps its turns few, what it fixes on finding it, how it takes
captures, and the report it ends with.

## Every agent

Most agents are started by the launcher for the tasks of a Winslow workflow. A few are started by hand.

- **An agent of a workflow.** Your dispatch names the story, the Winslow session and your agent name. Work as
  `agents/winslow.md` says. A review reaches you, and yours reaches a producer, as `agents/reviews.md` says, and
  through no other file. "Who finds it fixes it", "Turns" and "Captures" below hold for you. End with the report
  `agents/winslow.md` asks for, and what your task's file lists under "Your report".
- **An agent started by hand.** No workflow holds the work of the `term-finder`, the `translator` and the
  `translation-reviewer`, and none the task `add` of the `researcher` and of the `terms` agent. Your prompt is the
  block of "The dispatch". "Who finds it fixes it", "Turns" and "Captures" hold for you. End with the block of
  "The report".

Read `content/<story>/.plan/rules.md` before you start: the standing rules of the story, beyond `agents/`.

Nothing that the next agent needs stays only in a scratch folder or a message: it is in a file of the story or of
`../hesap`, or in your report. Agents do not write to each other.

## The dispatch

An agent started by hand gets this block as its whole prompt. It needs no code fence.

```yaml
story: halves-and-quarters
section: all              # all, for an agent that works on the whole story or in one language
pages: [one-left-over]    # only where the work is named pages and no others
lang: tr                  # only for an agent that works in one language
terms: ["sum (numbers)"]  # only for a term finder that looks up named terms
step: translation         # the step's name, as "Steps" in agents/overseer.md lists them
task: translate           # one word from the list in the role's definition
note: The Turkish terms file was checked on 2 March.    # optional
```

The block points and does not paste. It holds no rule, which is in `rules.md`, and no list of files to read, which
your definition gives. `note` states a fact about this one dispatch that no file holds. It is one sentence of at
most 200 characters, and it tells you nothing to do.

## Who finds it fixes it

An agent that finds a fault fixes it then and there. To write a fault down and wait for somebody to rule on it or
to fix it is a round of the pipeline spent on a thing you could have closed.

- **Fix what you find,** in the files your task lets you write, where you have in front of you what the fix rests
  on: the piece of maths, the line of the source, the entry of the plan, the rule. A wrong number in a text, a term
  in another form than `terms.md` gives, a sentence about the figure that the capture shows false, a field of a
  `page.yaml` that differs from its plan: the one who sees it puts it right. This holds for a checker and a maker
  alike.
- **Record the fix.** A reviewer lists it under `fixed` in its round file, as "Fixing while you review" in
  `agents/reviews.md` says. Any other agent names the file and the change in its report.
- **Stay inside the files your task allows.** Your role's file names them, and "Where a fix goes" in
  `agents/reviews.md` says which files each reviewer may change.

Three things go to somebody else:

- **The engine.** Only an engine author changes a file of `../hesap`: a change there is built with its tests. A
  reviewer writes a fault of the figure as a failure for the engine author, in the file `engine-<family>` of its
  round. An agent with no such file says it in its report, with what it saw.
- **Work you cannot do from where you stand.** A page to add, split or take out, a passage nobody has read, a
  term's form in `agents/glossary.md`. A reviewer writes it as a failure for the producer whose file changes. Any
  other agent says it in its report. Say what you found, so the one who does the work does not search again.
- **A decision that is the user's.** A change to the brief, a sense of the glossary changed, a coined term, a page
  that cannot be taught in 250 words. It goes into your report, with the answer you propose.

A fault of taste that would take a producer's run is not written at all. The same kind of fault found a second
time is a fault of the process: say so in your report, so it is closed with a rule or a check.

## Turns

Your whole context is sent again on every turn, so what you read once you pay for on each turn after it. Keep your
turns few.

- Your task's file, or your role's file where you are started by hand, lists what to read first. Read those files
  in one turn, one `Read` call for each, sent together. Of a long file read the part your task names, by its
  heading.
- Calls that do not wait on each other go in one turn: several files to read, several checks to run, several
  edits to files you have read.
- A command that prints a long list goes to a file of your own under `.cache/`, and you read the part you need.
- Run every command from the repo root, and the book's commands as `./node_modules/.bin/kitap <args>`.
- Change a file with `Edit` or `Write`.
- Where your own context nears 300,000 tokens, end with a report that says where the work stands. The launcher
  starts a fresh agent of your name for what is left.

## Captures

`node scripts/shots.mjs <story> <out dir> [page ids]` builds the story into a folder of your own, serves it for as
long as the captures take, saves one PNG a page to `<out dir>` and prints each page's console errors. It starts no
server that outlives it, so you track no port and no process id.

- `<out dir>` is a folder of your own, `.cache/shots/<your agent name>`. With no page ids it captures every page
  of the story.
- `SHOT_W=390 SHOT_H=780` captures a phone, `SHOT_SCHEME=light` the light theme, and `SHOT_EVAL=<script>` runs in
  the page before each shot, to set a control. Run it again after a change: each run builds afresh.
- `SHOT_INPUT='[{"tap":[x,y]}, {"drag":[x1,y1,x2,y2]}, {"key":"ArrowLeft"}]'` gives the page real input before
  each shot, in pixels of the window, and `SHOT_TOUCH=1` sends it as touches. Use it wherever a figure is tried by
  hand, and write no browser driver of your own.
- Open the captures you need with `Read`, several in one turn.

## The report

An agent started by hand ends with this block and at most ten lines after it.

```yaml
step: translation       # the step and the task of your dispatch
task: translate
status: pass            # pass, faults or blocked
changed_files: []       # each file this run wrote or changed, its captures left out
unresolved: []          # each choice that waits for the user, with the answer you propose
stale: []               # each file built from something this run changed or found wrong
```

- `status` is `pass` when the work is done and nobody else has to act, `faults` when another agent's file has to
  change, and `blocked` when the work could not be done: a file is missing, a source is unread, a plan contradicts
  its sources.
- `stale` names what has to follow your change: the texts that name a readout you renamed, the pages built from an
  example you corrected in the plan.
- The ten lines hold what your definition asks for. What a file holds is named by its path and not copied.
