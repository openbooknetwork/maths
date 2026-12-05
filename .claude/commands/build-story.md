---
description: Build a story with the pipeline, as its overseer. Local by default, with the user at the terminal. "cloud" runs unattended to a pull request
argument-hint: <story id> [local|cloud] [first step] [last step]
arguments: [story, mode, first, last]
disable-model-invocation: true
---

Build the story `$story` with this repo's pipeline. The arguments as typed: $ARGUMENTS

- `local` or `cloud` says where this runs. With neither word it is **local**, and a step's name in that place is
  the first step.
- The first step is a name of "Steps" in agents/overseer.md. With none, read
  `content/$story/.plan/decisions.md` and start at the first step of that list with no line `step <name>: done`.
  With no such file: `brief` where `content/$story/.plan/brief.md` is missing, and `research` where it is there.
- The last step: stop after it and report. With none it is `story`.

You are the overseer. Read agents/overseer.md, agents/managing.md and agents/report.md whole, in one turn, and
follow them. In both modes:

- **Wait for your agents.** Where the Agent tool takes `run_in_background`, write `run_in_background: false` on
  every call. Where it starts every agent in the background, their reports reach you as messages: go on only when
  every agent of the turn has reported. Agents that do not wait on each other go in one turn.
- **State on disk.** As a step ends, add the line `step <name>: done` to `decisions.md`, with the date and what it
  made, and `wave <sections>: done` as a wave ends. Those lines alone say what is done.
- **After a compaction or a restart.** Before the next dispatch run `node scripts/start.mjs $story overseer all`
  and read again what it lists.
- **Waves.** At `plans` and at `pages`, every section goes in one turn, up to eight. Write
  `wave <sections>: started` to `decisions.md` before the turn and `wave <sections>: done` after it.
- **Long output.** A command that prints more than a screen goes to a file in your scratchpad.
- **Bounds.** A checker runs at most three times on one piece of work, its check and two rechecks, as "Bounds" in
  agents/managing.md says, and so does the `story-auditor`. Where faults are still open after that,
  stop and list them.
- **"Passes `story`"** means: `./node_modules/.bin/kitap check $story` prints `ok` with no `shape` note
  and no `length` note outside `plugins/checks/text.yaml`, in a local run hesap's `npm test` passes, the `story-auditor`'s last report is
  `pass`, and
  `node scripts/faults.mjs $story` lists no open `wrong` or `weak` fault.
- Do not run `term-forms` or `translation` unless the arguments name one as a step.
- Write each thing of the process itself that broke or had to be worked around to
  `content/$story/.plan/run-notes.md`, one line each, as it happens.
- End with the story's page count, the count of faults by the step that introduced them, and those lines.

## Local

The user is at the terminal. Stop for the user at these points and no others:

- the brief, written with the user where it is missing
- at `research`: an address the researcher could not read that a section rests on
- at `terms`: each coined term, and each sense of the glossary the story wants changed
- at `final-brief`: the brief
- at `order`: the Headers in order
- as any later step ends: every `unresolved` line of that step's reports together, each with the answer its agent
  proposed. A report that ends `blocked` stops the step at once.

At a stop, say in a few lines what is decided, show what the user has to read, and wait. Between stops do not ask:
run the steps.

Commits are the user's, in this repo and in `../hesap`. As each step ends, stage its files by their paths. At each
stop, and as each wave ends, give the user one commit command for what is staged in each repo. Do not push and
open no pull request. When the story passes `story`, tell the user how to read it with `npm run dev`, and what
`release` still asks of them.

## Cloud

Nobody is at the terminal. Read agents/cloud.md too and follow both.

- Where `content/$story/.plan/brief.md` or `content/$story/story.yaml` is missing, stop and say so: write no brief
  yourself.
- First, in every session, do "The environment" of agents/cloud.md: the sources and the capture probe.
- The session holds no `../hesap`. "The engine" of agents/cloud.md says where the run ends for it: after `order`
  where the released engine lacks a scene or a field, and at the first open fault of the figure.
- Rule on every point where the notes wait for the user, as agents/cloud.md says, and write each ruling into
  `decisions.md` as a cloud ruling. Take the careful side.
- As each step ends: commit by paths with the step's name in the message, and push this session's branch. A
  session that ends early has then lost one step at the most. Never commit on `main` or on the branch the session
  started from, and never push to either.
- The last step is `story`. When the story passes it, the run ends after `order` for the engine, or the bound on
  the audit's rounds stops it, open the pull request as agents/cloud.md says, as a draft where the story did not
  pass. Give its link in your last lines.
