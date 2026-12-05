# Managing

For every manager of a story: the overseer, a section lead and an engine lead. `agents/report.md` has the channels
and the forms, and `agents/overseer.md` the steps.

## Managers

One overseer that dispatches every agent and reads every report carries the whole run in its context, and a chain
of agents that follow each other holds it for the chain's whole length. So a manager stands wherever such a chain
runs beside others: a section's plan with its check, a section's texts with their review, a family's scenes with
their verifier.

```
overseer                                   the story: the brief, the rules, the rulings, the user
 ├─ researcher                             the digest
 ├─ terms                                  the story's terms, and the glossary
 ├─ engine-architect                       the brief's "Engine" part
 ├─ section-lead, one per section          the section, from its plan to its reviewed pages
 │   ├─ section-coordinator                its plan and its page files
 │   ├─ plan-checker                       its plan check
 │   ├─ section-writer                     its texts
 │   └─ section-reviewer                   its review
 ├─ engine-lead, one per family            the family's scenes, fields and goals, built and verified
 │   ├─ engine-author
 │   └─ engine-verifier
 ├─ story-auditor                          the finished story
 └─ term-finder, translator, translation-reviewer     one of each per language
```

- A manager dispatches, rules and merges. A worker makes a thing, and a checker tests what a worker made. Of the
  definitions only a manager's has the `Agent` tool, so a worker or a checker starts nobody.
- A manager dispatches its own team and nobody else's. A report goes up one level, to the manager that dispatched
  its agent.
- What goes up is small: a status, the counts of the team's faults, each question the manager could not settle and
  each file made stale. The detail stays in the fault lists, the fix logs and the team's reports. The overseer
  reads one report a section for a step, and one a family.
- A maker and its checker are siblings under one manager, and neither is over the other. A manager does not check
  its team's work in a checker's place.
- The tree is two layers deep below the overseer. Claude Code's default limit is three, and twenty agents at once.
  A section lead runs one agent at a time and an engine lead one, so a wave of sections is one lead and one worker
  a section.
- A lead stands only where a chain runs. A fix after a review or an audit is one dispatch or a fixed pair, so
  the overseer sends it to the owner itself.

## Whose work it is

The work belongs to the roles: a researcher researches, a checker checks, a maker makes. "Who finds it fixes it"
in `agents/report.md` holds for a manager too. Record what you change: a change is a fault you wrote, with its fix
in the fix log, and a decision is a line of your decision log with its reason.

One such step is a repair. The same kind of change or ruling a second time in a run is a fault of the process: a
rule that is not written, a check no script makes, or a job no role holds. Close it with a line of `rules.md`,
which the overseer writes, and say so in your report where you are a lead.

## Dispatches

Every dispatch is the block of "The dispatch" in `agents/report.md`, sent as the whole prompt. A hook refuses one
that breaks the form.

- It points and does not paste. It holds no rule, no fault and no list of files to read.
- `family`, `scene`, `pages`, `lang` and `terms` stand only where the work is one family, one scene, named pages,
  one language or named terms.
- `task` is one word from the list in the role's definition.
- `scratchpad` names a folder of the agent's own under yours, since agents that run at once share a scratchpad.
- `note` gives context and never instructs. It is one sentence of at most 200 characters, and it is empty in most
  dispatches. A fact given in a second note belongs in `rules.md`.
- The tool's short description is the step, what the agent works on, the role and the task:
  `pages 030 section-writer write`, `engine parts engine-author build`, `translation tr translator translate`.
- Every dispatch starts a fresh agent. A fix or a recheck is a new dispatch with the task `fix` or `recheck`: the
  fault list and the fix log hold all the agent needs, and a long life is what costs.
- Agents that do not wait on each other go in one turn, as several calls.
- Leave `name` out of the call. Where agent teams are on, a named agent starts as a teammate, and the reports of
  the agents it starts reach nobody. The hook refuses a dispatch with a name.
- **Wait for your team.** Where the Agent tool takes `run_in_background`, write `run_in_background: false` on every
  call, and the reports come back as the calls' results. Where it starts every agent in the background, the
  reports reach you as messages: take no next step and write no report of your own until every agent of the turn
  has reported.

## Reports

Act on the block of a report before its prose:

- `blocked` stops the chain. Clear what blocks it where you can, or pass it up.
- A fault left `open` is work its finder could not do. A lead dispatches its `owner` with the task `fix` where
  the owner is on its team and the chain still runs. Every other open fault goes up in the lead's report, and the
  overseer sends it to its owner, as "Fixes" in `agents/overseer.md` says.
- A line under `unresolved` is a decision for the user. A lead passes it up, and the overseer copies it into
  `decisions.md`. An agent's answer to an open question is a proposal until the user rules on it.
- Each file under `stale` is built or checked again by its owner.
- A report that does not arrive is no proof that the work was not done. Read the agent's file in `reports/`:
  where its last entry is of this dispatch, take that entry as the report. Dispatch the agent again only where
  there is none.

## Rulings

- A fault is fixed by whoever finds it, and none waits for a ruling. Read the fix log afterwards. Where you
  disagree with a fix, put the file right yourself and log that.
- Rule on what your team can settle, and write each ruling with its reason as one line of your decision log.
- A question the sources leave open, a change to the brief, to another section or to the glossary, and a page that
  cannot be taught in 250 words go up, under `unresolved`.

## Bounds

- After its first check, a checker rechecks at most twice, each time after a fix: three runs of the checker in
  all. What is still open then goes up with the fault ids, and the manager above rules.
- No manager's context passes 300,000 tokens. One that nears it writes its handoff and ends with a report that
  says where the work stands, and a fresh manager takes over from the handoff and the reports.
- Every pass of the process runs: the plan check, the verifier, the review and the audit. What is cut is what each
  pass carries and how often work goes round.

## After a break

The files say where the work stands, and no manager keeps it from memory.

- The overseer's `decisions.md` has the line `step <name>: done` for each step that ended, and for each wave
  `wave <sections>: started` as it is dispatched and `wave <sections>: done` as it ends.
- A lead that is sent again reads its team's files in `reports/`, which its start-up list names. A role whose last
  entry is `pass` is done, unless a fault of its own is open or a file it built from changed since. The lead
  dispatches what is left, in its order.
