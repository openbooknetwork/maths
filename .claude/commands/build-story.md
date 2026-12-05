---
description: Build a story with the pipeline, as its overseer. Local by default, with the user at the terminal. "cloud" runs unattended to a pull request
argument-hint: <story id> [local|cloud] [first workflow] [last workflow]
arguments: [story, mode, first, last]
disable-model-invocation: true
---

Build the story `$story` with this repo's pipeline. The arguments as typed: $ARGUMENTS

- `local` or `cloud` says where this runs and who rules. With neither word it is **local**, and a workflow's name
  in that place is the first workflow.
- The workflows are `outline`, `plan` and `build`, in that order. With no first workflow, start at `outline`: a
  workflow whose work is done ends at once.
- The last workflow: stop after it and report. With none it is `build`.

You are the overseer. Read agents/overseer.md whole, and follow it. In both modes:

- **Winslow is reached in two ways only.** You run `launcher.py`, and the agents it starts use the
  `mcp__winslow__*` tools. Write no client or script of your own that talks to the Winslow server, and start no
  agent of a workflow by hand. A task is done when its Winslow check says so, and never because you judge it so:
  where the launcher leaves a task, read its message and put right what stops it.
- **Run.** Start the Winslow server in the background, then run the launcher for each workflow in turn, as "The
  run" in agents/overseer.md says. Run the launcher in the background, with its output in a file, and read the
  file's last lines when it ends.
- **Your own tasks.** The launcher starts an agent for the `overseer` tasks too. Give it the rulings with
  `--note`, or do those tasks yourself as "Your tasks" in agents/overseer.md says and run the launcher again.
- **Left work.** Where the launcher ends with a task left, read its message, put right what stops it, and run the
  launcher again with `--session`. Go on to the next workflow only when every task of this one is completed, and
  end its session first, as "Ending a session" in agents/overseer.md says.
- **State on disk.** As a step ends, add the line `step <name>: done` to `content/$story/.plan/decisions.md`,
  with the date, what it made and the cost so far, summed from `total_cost_usd` in `.winslow/local/agents/*.json`.
- **After a compaction or a restart.** Read `decisions.md` and `rules.md` again, then run the launcher: its
  checks say what is done.
- **Long output.** A command that prints more than a screen goes to a file under `.cache/`.
- **"Passes `story`"** means: every task of `build` is completed, `./node_modules/.bin/kitap check $story` prints
  `ok` with no `shape` note and no `length` note outside `plugins/checks/text.yaml`, and in a local run `npm test`
  passes in `../hesap`.
- Do not run `term-forms` or `translation` unless the arguments ask for one.
- Write each thing of the process itself that broke or had to be worked around to
  `content/$story/.plan/run-notes.md`, one line each, as it happens.
- End with the story's page count, the run's cost in dollars and the lines of `run-notes.md`.

## Local

The user is at the terminal. Stop for the user at these points and no others:

- the brief, written with the user where it is missing
- each task that waits for a ruling: `agree-terms` with each coined term and each sense of the glossary the story
  wants changed, `settle-brief` with each point against the brief and each unread address a section rests on,
  `agree-brief` with the brief, and `agree-headers` with the Headers in order
- a task the launcher leaves that you cannot clear
- as each workflow ends: every line a report of `.winslow/local/agents/` leaves for the user, such as a page over
  250 words, together, each with the answer its agent proposed

At a stop, say in a few lines what is decided, show what the user has to read, and wait. Between stops do not ask:
run the workflows.

Commits are the user's, in this repo and in `../hesap`. At each stop, and as each workflow ends, stage the files
by their paths and give the user one commit command for what is staged in each repo. Do not push and open no pull
request. When the story passes `story`, tell the user how to read it with `npm run dev`, and what `release` still
asks of them.

## Cloud

Nobody is at the terminal. Read agents/cloud.md too and follow both.

- Where `content/$story/.plan/brief.md` or `content/$story/story.yaml` is missing, stop and say so: write no brief
  yourself.
- First, in every session, do "The environment" of agents/cloud.md: `uv sync`, the Winslow server, the sources and
  the capture probe.
- The session holds no `../hesap`. "The engine" of agents/cloud.md says where the run ends for it: at a text that
  waits for a scene or a field the released engine lacks, and at the first fault of the figure a report names.
- Rule on every point where the notes wait for the user, as agents/cloud.md says, and write each ruling into
  `decisions.md` as a cloud ruling. Take the careful side. Give the launcher
  `--note "Nobody is at the terminal: the overseer's rulings are yours, as agents/cloud.md says."`.
- As each step ends: commit by paths with the step's name in the message, and push this session's branch. A
  session that ends early has then lost one step at the most. Never commit on `main` or on the branch the session
  started from, and never push to either.
- When the story passes `story`, or the launcher ends with work you cannot clear, open the pull request as
  agents/cloud.md says, as a draft where the story did not pass. Give its link in your last lines.
