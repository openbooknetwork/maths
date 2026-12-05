# Workflows

The workflows of this folder are Winslow workflows. Before you write or change one, read
https://winslow-workflow.org/agent-guide/ in full: it says which part of Winslow serves each need, and the
rules of a task. This file adds what holds for this repository alone.

## Layout

- One folder for each workflow, in the order a story runs them: `outline/`, `plan/`, `build/`.
- `workflow.py` holds the workflow and its options. A story is the option `story`, its folder name.
- `tasks/` holds one folder for each role, named after it: `tasks/section_coordinator/`. Its `tasks.py` holds
  the role's tasks. Beside it, the markdown file that has a task's name says how to do its work:
  `write_plan.md` for the task `write-plan`. The task's signal names that file in its context, and
  Winslow shows the files of the folder as the docs of each task.
- `tasks/base.py`, where a workflow has one, holds what several tasks of the workflow have, such as the family
  of the engine a task works on.
- What two workflows share is in the package `story/` at the root of the repository, imported by its name:
  `from story.brief import Brief`. A workflow cannot import from another workflow. A class or a function that
  reads the story's folder is there, in a file of its own: `brief.py`, `plans.py`. The rules that two or more
  tasks share are in `story/constraints.py`.

## Roles

- A task names the agent that does it: `agent_name = "<role>"` for a task of the story,
  `"<role>-{section}"` for a task of one section, and `"<role>-{family}"` for a task of one family of the
  engine. One agent works every task of its name, and finds them with the filter `!a <agent name>`.
- Its group is its role, `groups = "section-coordinator"`, for filters alone.
- Work the agent does itself is a task without `run`. Work Winslow does, such as an install, is a task with
  `run`, and names the agent that acts where its run cannot finish.

## Gates and checks

- A task that waits for another says so twice. In `dependencies`, which draws the graph and orders a run. And in
  its gate, `can_check()` or `checkability_constraints`, which reads the disk and blocks the task: Winslow reads
  the dependencies only before a `run()`, and nearly every task here has none. The one case Winslow gates itself
  is a reviewer, which is blocked while a producer it reviews is not complete.
- A task without a `run()` defines `lacks()` and `what`, and takes its `check()` from `StoryTask`. `lacks()` gives
  a line for each thing the work lacks, reads the disk and signals nothing. A reviewer defines neither: Winslow
  completes it from its rounds.
