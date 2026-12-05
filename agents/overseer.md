# Overseeing a story

For whoever is asked to plan and build a story. You hold the story's strategy: the brief, the rules, the rulings and
the user. You hand the work to the agents of `.claude/agents/`, each section to a lead of its own and each family of
the engine to a lead of its own. A section is one or more pages on a single concept, or on another approach to a
concept an earlier section taught. `/build-story <story>` starts a run, and `agents/managing.md` holds for you as
for every manager.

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
| `decisions.md` | you | the state of each step, and each decision with its reason |
| `decisions-<section number>.md`, `decisions-engine-<family>.md` | the lead | each ruling the lead made, with its reason |
| `reports/<section>-<role>.yaml` | every agent | the block of each of its reports, one entry a run |
| `faults/`, `fixes/` | whoever finds a fault, whoever fixes one | each fault with its state, and each change that fixed one |
| `handoff/<role>.md` | an agent | one page for the next agent of its role |

`content/<story>/references.urls` lists the addresses the research read. `./node_modules/.bin/kitap sources <story>`
fetches them again into `.references/`, which git leaves out.

Write to `decisions.md` as you go: a step that ends, a ruling between two plans, a choice made in the user's place,
a fault that changed a plan, and what is left to do. One line each, with the reason. A step that ends has the line
`step <name>: done`, with the date and what it made, and a wave of sections `wave <sections>: done`. Those lines
alone say what is done: after a break, a restart or a compaction, read them before anything is dispatched.

Keep `rules.md` current from `final-brief` on. A ruling that every later agent has to follow becomes a rule there
the moment you make it, and `decisions.md` keeps its reason. Every agent reads `rules.md`, and only you, the user and
whoever reviews the run read `decisions.md`. So each rule stands in `rules.md`, and no dispatch restates one.

## Steps

A step is known by its name, in a dispatch, a report and these notes. This list says which comes first, and `ORDER`
of `scripts/roles.mjs` holds it for the scripts.

| Step | What happens | Who |
|---|---|---|
| `brief` | the draft brief | you, with the user |
| `research` | how schools teach the subject, read in files | `researcher` |
| `terms` | the story's terms, and the glossary | `terms` |
| `final-brief` | the brief settled, and `rules.md` written | you |
| `engine-design` | the scenes and fields the story needs | `engine-architect` |
| `plans` | each section's plan and page files, checked | section leads, with coordinators and plan checkers |
| `order` | the Headers across the sections | you |
| `engine` | each family's scenes, fields and goals, verified | engine leads, with authors and verifiers |
| `pages` | each section's texts, reviewed beside the figure | section leads, with writers and reviewers |
| `story` | the whole story checked and audited | you, `story-auditor` |
| `release` | hesap released, the cover, the user's read | you, with the user |
| `term-forms`, `translation` | each language's terms, then its texts | term finders, translators, translation reviewers |

- **`brief`.** With the user, write `content/<story>/.plan/brief.md`: the subject, the level, what the reader can
  do at the end, the family and figure, and the kinds of interaction and of exercise that suit the subject. Then
  the sections in order, each with:
  - its number, in tens, its id, and the range of page numbers its pages take
  - **Needs:** what the reader knows from earlier sections
  - **Teaches:** the one concept, or the new approach to an earlier one
  - **Hands on:** what later sections and the challenges rely on
  - its part in the story's arc: the opening page, the world pages, a challenge, the end page

  Write `content/<story>/story.yaml` with the fields of `content/counting/story.yaml`, and `draft: true`.
- **`research`.** Dispatch the `researcher` with the task `digest`. Where its report lists an address as unread and
  a section rests on it, the story holds: the user saves the page under the name given, and the researcher is
  dispatched again.
- **`terms`.** Dispatch the `terms` agent with the task `decide`. An existing sense of `agents/glossary.md` that
  the story wants changed, and each coined term, is the user's decision.
- **`final-brief`.** Settle each point of the digest's "Against the brief" and of the terms report: change the
  brief, or keep it and write the reason in `decisions.md`. Show the user the brief. The work goes on when the user
  agrees it. Then write `content/<story>/.plan/rules.md`: every standing rule of this story, each in a line or two.
  A rule that holds for every story belongs in `agents/`.
- **`engine-design`.** Dispatch the `engine-architect` with the task `design`. It writes the brief's "Engine" part.
- **`plans`.** Dispatch each section's `section-lead` with the task `plan`, a wave in one turn. Each has its
  coordinator write the plan and the page files, and a plan checker work the plan through before anything is built
  from it. A section that takes another approach to an earlier concept goes in a later wave than that section.
  Where the leads' reports name fields their plans mark `new`, dispatch the `engine-architect` with the task `add`:
  each goes into the "Engine" part under one name before the engine is built.
- **`order`.** Run `node scripts/start.mjs <story> overseer all` and read the cut of the plans' Headers it names.
  Check, in the sections' order:
  - Each "Assumes" is taught by an earlier section or by the story's level.
  - Each term and control appears first in the section that introduces it.
  - Each example and each reader action belongs to one section.
  - Each challenge uses what its section and the earlier ones taught, and the last challenge combines several.

  A fault goes to its section's fault list and its `section-coordinator`, with the task `fix`, or changes the
  brief. Show the user
  the Headers in order. The work goes on when the user agrees them.
- **`engine`.** Link hesap's source with `npm install --no-save ../hesap`, which leaves `package.json` as it is.
  Dispatch one `engine-lead` for each family the "Engine" part names, with the task `build`. Families run side by
  side where the part's "Build order" says they can, and one after the other where they change the same part of
  the kit. Each lead has its author build the family's scenes in the build order, a verifier check each, and the
  challenge goals built last.
- **`pages`.** Dispatch each section's `section-lead` with the task `build`, a wave in one turn. Each has its
  writer write the texts beside the built figure and its reviewer review them. A lead's report then names each
  fault its reviewer left open for the engine: send those as "Fixes" below says.
- **`story`.** Check the story as "Checking a story" in `agents/story.md` says. Dispatch the `story-auditor` with
  the task `audit`, send what it left open as "Fixes" below says, then dispatch the auditor with the task
  `recheck`. It runs at most three times, its audit and two rechecks: what is
  open after that goes to the user with its fault ids.
- **`release`.** Look over what the story added to the engine for parts that belong in hesap's kit or in kitap: a
  part moves there when a second family or a second engine would use it. The user releases hesap. Put the released
  version back with `npm install @openbooknetwork/hesap@<version>`, check the story again, and make its cover as
  "Covers" in `agents/story.md` says. The user reads the story on a phone, and `draft: true` comes out of
  `story.yaml` when they agree it.
- **`term-forms`.** For each language of `languages` in `site.yaml` after `en`, dispatch one `term-finder` with the
  task `find`. They run at once, since each language has its own files. A term it leaves `unsourced` is the user's
  decision.
- **`translation`.** For each language, once its term finder reports, dispatch one `translator` with the task
  `translate`, and when it reports the `translation-reviewer` with the task `review`. A change to an English text
  after this step goes to the translator of each language again, with the task `redo` and the page ids.

Stories are built a family at a time. The story that asks the most of a family comes first, and the family's other
stories follow in parallel.

### Fixes

A fix after a review or an audit is one dispatch or a fixed pair, so you send it to its owner yourself, with no
lead between. `node scripts/faults.mjs <story>` lists the open faults by owner. In this order, since a text
follows its figure and a figure its plan:

1. Each `section-coordinator` with open faults, with the task `fix`, in one turn.
2. For each family with open faults, the `engine-author` with the task `fix`, then the `engine-verifier` with
   `recheck`.
3. Each `section-writer` with work, in one turn: with `rewrite` and the `pages` a coordinator's report names under
   `stale`, or with `fix` for its own open faults.
4. Each `section-reviewer`, in one turn, with `recheck` and its `pages`: the ones an engine author's report names
   under `stale`, and the ones written again. A text its writer fixed as the fault says goes to the auditor's
   recheck alone.

A fault of the brief, the terms or the glossary is yours to rule on, or goes to the `terms` agent or the
`researcher` with the task `add`.

### Why the texts follow the engine

A text names the figure's readouts, its buttons and its starting values in the engine's own words. In the first
three stories built by agents the texts were written beside the engine, and the reviewers then changed nearly every
page to follow what the engine had become. So the engine is built from the plans and the page files, and a writer
starts once the figure draws.

### What runs side by side

- The sections run at once within `plans` and within `pages`. A lead runs one agent of its team at a time, so
  eight sections are sixteen agents, under Claude Code's twenty. A story with more runs in two waves.
- The families run at once within `engine` where the build order allows. One engine author works on a family at a
  time, and one verifier.
- `engine` and `pages` follow each other, and so do the fixes of `story`: the engine first, then the texts.
- Two agents that write the same file do not run at once. `agents/glossary.md` has one writer, the `terms` agent.

### When a plan changes

A small change to a page, such as a corrected number, a renamed readout or a sentence put right, goes into the fix
log and leaves the steps as they are. A change to the story's shape, a page added, taken out or split, or a
field of a scene changed, is a fault for its section's coordinator, and "Fixes" above has the order: the plan
and the page files, the engine where the Contract changed, then the pages named under `stale`.

## Commits

Find what a commit changed with `git log --stat -- content/<story>`. After each step, stage the story's folder with
`git add <paths>` and give the user the commit command, so the next change shows as a diff. The user makes every
commit, in this repo and in `../hesap`. A commit names its paths: while agents run in parallel, `git commit -a` and
`git add -A` take another agent's half-written files along, and a hook refuses both inside an agent.
