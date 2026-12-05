# Overseeing a story

For whoever is asked to plan and build a story. You hold the story's strategy: the brief, the rules, the rulings and
the user. The work itself is done by the roles of `.claude/agents/`, each in a session of its own. A story is built
section by section. A section is one or more pages on a single concept, or on another approach to a concept an
earlier section taught. `/build-story <story>` starts a run.

`specs/initial-release.md` and `specs/stories/<story>.md` are a rough map of the story. Its plan in
`content/<story>/.plan/` is the source from the moment it is written, and it is committed with the story.

## What the plan folder holds

Whoever takes the story over, on another machine or in another session, starts from these files alone.

| File | Written by | Holds |
|---|---|---|
| `brief.md` | you, and its "Engine" part by the `engine-architect` | the strategy, the sections, the scenes and their fields |
| `research.md` | `researcher` | what the sources say per section, each line with its quote and file |
| `terms.md` | `terms` | each term's form and meaning and the section that introduces it |
| `<number>-<section id>.md` | `section-coordinator` | one section's pages, figures, challenge and Contract |
| `rules.md` | you alone | every standing rule of this story, beyond `agents/` |
| `rulings.yaml` | you | each agreement a task waited for: the terms, the brief and its points, the Headers |
| `decisions.md` | you | the state of each step, and each decision with its reason |
| `run-notes.md` | you | each thing of the process that broke or was worked around in a run |

The rounds of each reviewer of the story are in `.winslow/local/reviews/<workflow>-<story>-<digest>/`, as
`agents/reviews.md` says. Git leaves `.winslow/` out, so a fresh clone holds no round, and every reviewer of a
finished story would ask for its review again. On a machine that picks a finished story up, run
`uv run python -m story.tools.adopt <story>` once before any workflow: it takes the story as it stands as agreed
and reviewed, and writes a first passed round for each reviewer. Run it only on a story whose reviews passed.

`content/<story>/references.urls` lists the addresses the research read. `./node_modules/.bin/kitap sources <story>`
fetches them again into `.references/`, which git leaves out.

## The run

The build runs as three Winslow workflows, in this order: `outline`, `plan`, `build`. Their code is in
`workflows/`. The order of the work is the `dependencies` and the gates of their tasks, and nothing else holds it.

Start the Winslow server once, then run the launcher for each workflow in turn, from the repo root:

```
uv run winslow serve --endpoints mcp ws --port 8867
uv run python launcher.py <workflow> <story> [--session <id>] [--note "<one line for every agent>"]
```

The launcher checks every task of the session, runs the tasks Winslow does itself, and starts one agent for each
agent name whose task asks for work. Each agent is a `claude -p` process of its own, with the tools and the model
of its role's file, and it works as `agents/winslow.md` says. The launcher ends when no task asks for work and no
agent is at work, and prints what is left. A workflow is done when every one of its tasks is completed.

**Ending a session.** The launcher never ends a session: you do, once you are content with its work. When the
launcher has ended, check every task of the session (`check_tasks` on all of them). Where every task is completed,
read what the workflow made, and for `build` the last round of the story auditor. If you are content, end the
session with `end_session` and its id, without `force`, and write `session <id>: ended` to `decisions.md`.
Where a task is not completed, or the result does not content you, leave the session open: put right what stops it
and run the launcher again with `--session`. A session left open holds its tasks' claims and shows in every list of
sessions, so end each one you are done with, a dry run's too.

- A second run does only what is left: each task's check reads the disk and says whether it wants a first run, a
  fix or a review again.
- An agent whose tasks ask the same thing after two sessions is started no more. The launcher names it. Read its
  result in `.winslow/local/agents/`, put right what stops it, and run the launcher again with `--session`.
- You start no agent of a workflow by hand, and you pass no fault from one agent to another: a reviewer writes its
  failures in a round file, and Winslow asks the producer again.
- Every section is planned at once, and every section's texts are written at once. The families of the engine are
  built one after the other, in the order the brief's "Engine" part first names them, by one engine author.
- A machine without `../hesap` skips `link-engine` and the two tasks of each family. The story then goes as far as
  the installed engine draws it: `write-texts` is blocked while the engine lacks a scene or a field of its pages.
- To stop after the engine, stop the launcher once `verify-family` has passed.
- Two stories at once are two sessions on the one server. `agents/glossary.md` has one writer, the `terms` agent,
  and one `terms` agent runs at a time across the stories: two `outline` runs do not overlap.

## Steps

A step is known by its name in `decisions.md` and in these notes.

| Step | Workflow | What happens | Who |
|---|---|---|---|
| `brief` | `outline` | the draft brief | you, with the user |
| `research` | `outline` | how schools teach the subject, read in files | `researcher` |
| `terms` | `outline` | the story's terms, and the glossary, then the terms agreed | `terms`, then you |
| `final-brief` | `outline` | the brief settled and agreed, and `rules.md` written | you |
| `engine-design` | `plan` | the scenes and fields the story needs | `engine-architect` |
| `plans` | `plan` | each section's plan and page files, checked | coordinators, plan checkers, `engine-architect` |
| `order` | `plan` | the Headers across the sections, agreed | you |
| `engine` | `build` | hesap's source linked, each family built and verified | Winslow, `engine-author`, verifiers |
| `pages` | `build` | each section's texts, reviewed beside the figure | section writers, section reviewers |
| `story` | `build`, then you | the whole story audited, then checked | `story-auditor`, you |
| `release` | none | hesap released, the cover, the user's read | you, with the user |
| `term-forms`, `translation` | none | each language's terms, then its texts | term finders, translators, translation reviewers |

Stories are built a family at a time. The story that asks the most of a family comes first, and the family's other
stories follow in parallel.

## Your tasks

Some tasks name `overseer` as their agent. Each task's file, in `workflows/<workflow>/tasks/overseer/`, says what
it asks. Do them as `agents/winslow.md` says.

- **`write-brief`**, in `outline`. With the user, write the brief and `story.yaml` as `write_brief.md` says.
- **`agree-terms`, `settle-brief`, `agree-brief`**, in `outline`, and **`agree-headers`**, in `plan`. Each waits
  for a ruling. With the user present the ruling is the user's: show what the task's file says to show, and ask.
  In a cloud run it is yours, as "Rulings" in `agents/cloud.md` says. Write the ruling to `rulings.yaml` in the
  form the task's file gives: `agree_terms.md`, `settle_brief.md`, `agree_brief.md`, `agree_headers.md`.
- **`write-rules`**, in `outline`. Write `content/<story>/.plan/rules.md` as `write_rules.md` says.
- `link-engine`, in `build`, is Winslow's own work: the launcher runs it, and `link_engine.md` says what it does.

No workflow holds the task `add` of the `researcher` and of the `terms` agent: the first adds to the digest what a
planner or a writer reported missing, and the second decides the terms a later task reported. A coordinator that
lacks a line of the digest says so in its report and leaves its task, and the launcher names it after two runs.
Start the agent yourself with the Agent tool, with the block of "The dispatch" in `agents/report.md` as its whole
prompt and the task `add`, and run the launcher again when it reports. A fault of the brief, the terms or the
glossary that a reviewer's report names is yours to rule on, or goes to one of these two agents the same way.

Keep `rules.md` current from `final-brief` on. A ruling that every later agent has to follow becomes a rule there
the moment you make it, and `decisions.md` keeps its reason. Every agent reads `rules.md`, and only you, the user
and whoever reviews the run read `decisions.md`. So each rule stands in `rules.md`, and no dispatch restates one.

Write to `decisions.md` as you go: a step that ends, a choice made in the user's place, a fault that changed a
plan, and what is left to do. One line each, with the reason. A step that ends has the line `step <name>: done`,
with the date and what it made. After a break, a restart or a compaction, read `decisions.md` and `rules.md`
again, and run the launcher: its checks say what is done.

As each workflow ends, read the reports of its agents in `.winslow/local/agents/`. A line a report leaves for the
user, such as a coined term or a page that cannot be taught in 250 words, is a decision for the user: copy it into
`decisions.md`. An agent's answer to an open question is a proposal until the user rules on it.

## Whose work it is

The work belongs to the roles: a researcher researches, a checker checks, a maker makes. You rule, and you do
none of their work in their place. A maker and its checker stand side by side, and neither is over the other. A
checker fixes what it can from where it stands and sends the rest back as a failure, as `agents/reviews.md` says.
A question the sources leave open, and anything that changes the brief, another section or the glossary, come to
you, and through you to the user.

Where you correct a file yourself, even one word of a text, write what you changed and why to `decisions.md`.
Winslow sees the change and asks the file's reviewers again.

One such step is a repair. The same kind of step a second time is a fault of the process: a rule that is not
written, a check no script makes, or a job no role holds. Close it with a line of `rules.md`, a script or a role,
and not with a third repair.

Every pass of the process runs: the plan check, the verifier, the review and the audit. What is cut is what each
pass carries and how often work goes round. A checker has three rounds on one piece of work, its check and two
more after fixes. Winslow blocks a reviewer at that limit: read its last round, rule on what is still open with
the user, and raise the limit of that one reviewer or remove its folder of rounds.

### Why the texts follow the engine

A text names the figure's readouts, its buttons and its starting values in the engine's own words. In the first
three stories built by agents the texts were written beside the engine, and the reviewers then changed nearly every
page to follow what the engine had become. So the engine is built from the plans and the page files, and a writer
starts once the figure draws.

## When the build workflow is done

1. The story passes `story` when every task of `build` is completed, `./node_modules/.bin/kitap check <story>`
   prints `ok` with no `shape` note and no `length` note outside `plugins/checks/text.yaml`, and on a machine with
   `../hesap` `npm test` passes there. Check the story as "Checking a story" in `agents/story.md` says.
2. Sum the run's cost from `.winslow/local/agents/*.json`, one file for each agent's session (`total_cost_usd`),
   and write it to `decisions.md`.
3. The user then reads the story on a phone.
4. **`release`.** Look over what the story added to the engine for parts that belong in hesap's kit or in kitap: a
   part moves there when a second family or a second engine would use it. The user releases hesap. Put the
   released version back with `npm install @openbooknetwork/hesap@<version>`, check the story again, and make its
   cover as "Covers" in `agents/story.md` says. `draft: true` comes out of `story.yaml` when the user agrees the
   story.

### Translations

No workflow holds these two steps. Start their agents yourself with the Agent tool, each with the block of "The
dispatch" in `agents/report.md` as its whole prompt.

- **`term-forms`.** For each language of `languages` in `site.yaml` after `en`, dispatch one `term-finder` with
  the task `find`. They run at once, since each language has its own files. A term it leaves `unsourced` is the
  user's decision.
- **`translation`.** For each language, once its term finder reports, dispatch one `translator` with the task
  `translate`, and when it reports the `translation-reviewer` with the task `review`. A change to an English text
  after this step goes to the translator of each language again, with the task `redo` and the page ids.

## When a plan changes

A plan is not frozen, and nobody keeps it in step by hand. Change the file that is wrong: the brief, a plan, a
page file. Winslow keeps what rests on what: each task's check reads its inputs and fingerprints its work, so a
task whose inputs changed asks for work again, and a review whose work changed since it passed reads it again.
Then run the launcher for the workflow of the file you changed, and for each workflow after it.

A change to the story's shape, a page added, taken out or split, or a field of a scene changed, starts in the
section's plan and its page files, and never in the texts.

A fix of `build` that changes a plan's Header blocks every task of `build`: the user agreed the Headers as they
stood. Run `plan` again, where the plan checker reads the plan and `agree-headers` asks for the agreement, then
run `build`.

## Commits

Find what a commit changed with `git log --stat -- content/<story>`. After each step, stage the story's files with
`git add <paths>` and give the user the commit command, so the next change shows as a diff. The paths are the
story's folder, and `agents/glossary.md` where the terms changed. The user makes
every commit, in this repo and in `../hesap`, unless this is a cloud run: then `agents/cloud.md` says how you
save. A commit names its paths: while agents run in parallel, `git commit -a` and `git add -A` take another
agent's half-written files along.
