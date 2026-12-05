# The story pipeline on Winslow

The plan for moving the maths book's story pipeline onto Winslow 0.11, the way `../history` runs. Winslow tasks
hold the flow and the order, and `launcher.py` starts one agent for each agent name that has work. The steps, the
roles, the plan files and the checks stay as they are today. A migration dev builds from this file alone.

Paths without a repo are in this repo. `history/` is `/Users/can/code/openbooknetwork/history`, on `main`.
`winslow/` is `/Users/can/code/winslow`, at the tag `v0.11.0`. `../hesap` is the engine's repo.

## 1. The shape

Three workflows, run in this order for one story. `S` is the count of sections and `F` the count of engine
families of the story.

| Workflow | Today's steps | Tasks |
|---|---|---|
| `outline` | `brief`, `research`, `terms`, `final-brief` | 7 |
| `plan` | `engine-design`, `plans`, `order` | 3 + 2S |
| `build` | `engine`, `pages`, `story` | 2 + 2F + 3S |

`comparing-lengths` has three sections and one family: 7, 9 and 13 tasks, 29 in all.

The engine is built inside `build`, and designed inside `plan`. Two facts of Winslow decide that:

- **A reviewer fails only a producer of its own workflow.** Each reviewer's rounds are in a folder of its own
  workflow (`winslow/src/winslow/review/mixins.py`, `review_folder`). Today a section reviewer and the story
  auditor send a fault of the figure to the engine author and a fault of the plan to the coordinator. So the
  engine, the texts and the audit share the workflow `build`, and `build` holds a producer for each section's plan
  too, `fix-plan`.
- **Winslow fixes the parameters of a workflow when its session starts** (`winslow/docs/parameterization.md`,
  "Full control with get_parameters"). The families are known once the brief has its "Engine" part. So the task
  that writes that part, `design-engine`, is in the workflow before the one with a task for each family.

The steps `release`, `term-forms` and `translation` stay started by hand, as today.

### What Winslow does and does not order

A check does not read `dependencies`. `winslow/src/winslow/runner/base.py`, `_check_task_success`, asks the gate
and the check of the task alone, and `process_task` reads the dependencies only before a `run()`. Nearly every
task here has no `run()`. So each task that waits for another says so twice, as history does:

- in `dependencies`, which draws the graph and orders a run
- in its gate, `can_check()` or `checkability_constraints`, which reads the disk and blocks the task

The one case Winslow gates itself: a reviewer is `BLOCKED` while a producer it reviews is not complete
(`_blocked_on_producers` in the same file).

## 2. Decisions this plan makes

Each is a point the owner's decisions left open. Section 14 lists them again as questions.

1. **Three workflows,** as section 1 says.
2. **Review rounds are not committed,** as in history. They are in Winslow's default place,
   `.winslow/local/reviews/<workflow>-<story>-<digest>/`, which git leaves out with `.winslow/`. The repo has no
   `settings.py`. A fresh clone holds no round, so a story reviewed on one machine asks for every review again on
   another, until it is adopted there.
3. **A finished story is adopted once on each machine.** `story/tools/adopt.py` writes the rulings and a first
   passed round for each reviewer of a story whose reviews passed: one built before Winslow, or one picked up on
   a machine that holds none of its rounds. Without it no finished story reads as complete.
4. **One data file is added:** `.plan/rulings.yaml`, the same file history has. A ruling cannot be read from the
   Markdown files, since an agreed brief and a brief that waits look the same.
5. **`add-fields` is a reviewer.** The engine architect's task `add` reads every plan for what it marks `new`.
   As a reviewer of the plans its round file records which version of each plan it read, so no stamp is added.
6. **`max_reviews = 3`** for the four checkers, which is today's bound of "Bounds" in `agents/managing.md`: a
   check and two rechecks.
7. **The tasks `add` of the researcher and of the terms agent stay started by hand,** like the translation
   steps. They are rare, and nothing on the disk says that one is wanted.
8. **The families of a story are built one after the other,** in the order the "Engine" part first names them.
   The part's "Build order" is prose, and two authors that both change the kit would wake each other's verifier.
9. **A fault found at `order` is fixed by the overseer in the plan,** as history's overseer does. Winslow then
   asks the plan checker again.

## 3. Files of the migration

### 3.1 New files

| File | From | What |
|---|---|---|
| `pyproject.toml`, `uv.lock` | new | section 10 |
| `launcher.py` | `history/launcher.py` | section 8 |
| `story/__init__.py` | history | the docstring alone |
| `story/disk.py` | history, cut | section 4.1 |
| `story/markdown.py` | new | section 4.2 |
| `story/brief.py` | new | section 4.3 |
| `story/research.py`, `story/terms.py` | new | section 4.4 |
| `story/plans.py`, `story/texts.py` | new | sections 4.5 and 4.6 |
| `story/kitap.py`, `story/engine.py` | new | sections 4.7 and 4.8 |
| `story/rulings.py` | history, cut | section 4.9 |
| `story/reviews.py` | history, cut | section 4.10 |
| `story/task.py` | history, cut | section 4.11 |
| `story/constraints.py` | new | section 4.12 |
| `story/tools/__init__.py`, `story/tools/adopt.py` | new | section 11 |
| `workflows/AGENTS.md` | history, adapted | section 9.3 |
| `workflows/outline/`, `workflows/plan/`, `workflows/build/` | new | sections 5 to 7 |
| `agents/winslow.md` | `history/agents/winslow.md` | copied as it is |
| `agents/reviews.md` | `history/agents/reviews.md`, cut | section 9.2 |
| `.claude/agents/overseer.md` | `history/.claude/agents/overseer.md` | "history" becomes "maths" |
| `scripts/story-dir.mjs` | new | `root` and `storyDir`, moved out of `scripts/roles.mjs` |
| `tests/test_story.py`, `tests/test_workflows.py`, `tests/test_launcher.py` | new, new, history | section 12 |
| three files of `content/comparing-lengths/.plan/` | `adopt.py` | section 11 |

`brief.py` shares only its name with history's, which reads a `brief.yaml`.

Not copied from history: `story/changes.py`, `selfcheck.py`, `fingerprint.py`, `parsecache.py`, `claims.py`,
`pagelists.py`, `fullplan.py`, `validators/`, every other file of `story/tools/`, and `tests/test_reviews.py`.

### 3.2 Files deleted

`agents/managing.md`, `scripts/roles.mjs`, `scripts/start.mjs`, `scripts/faults.mjs`, `hooks/dispatch.mjs`,
`hooks/agent-end.mjs`.

No story has a `faults/`, `fixes/`, `reports/` or `handoff/` folder, and none has a `decisions-*.md`, so no file of
`content/` is deleted.

### 3.3 Files rewritten or changed

| File | Change |
|---|---|
| `.gitignore` | section 10 |
| `.claude/settings.json` | section 9.5 |
| `hooks/lib.mjs` | `root` from its own path, no import of `roles.mjs`, no `ROLES` |
| `hooks/edit.mjs` | keeps the branch for a page's text, loses the other branch and its import of `roles.mjs` |
| `hooks/compact.mjs` | new line: read `decisions.md` and `rules.md` again, then run the launcher |
| `scripts/shots.mjs` | imports `root` and `storyDir` from `./story-dir.mjs` |
| `AGENTS.md` | section 9.4 |
| `agents/overseer.md`, `agents/report.md`, `agents/cloud.md` | section 9.1 |
| `agents/text.md` | "How long": "under `unresolved` in your report" becomes "in your report" |
| `.claude/commands/build-story.md` | section 9.6 |
| `.claude/agents/*.md`, the ten roles of a workflow | section 9.7 |
| `.claude/agents/section-lead.md`, `engine-lead.md` | retired, as `history/.claude/agents/section-lead.md` is |
| `.claude/agents/term-finder.md`, `translator.md`, `translation-reviewer.md` | section 9.8 |

`hooks/commit.mjs`, `hooks/install.mjs`, `agents/story.md`, `agents/glossary.md`, `agents/translating.md` and
every other script stay as they are.

## 4. The package `story/`

Every class here reads the story's folder on each call and keeps nothing. Python style, from the owner's rules:
`@classmethod` and never `@staticmethod`, an attribute that a method writes is set in `__init__`, and a comment
is one or two lines that say why.

### 4.1 `story/disk.py`

Kept from `history/story/disk.py`: `ROOT`, `CONTENT`, `written(file)`, `tally(lacks, *rules, unit)` and
`first(lacks, count)`. `load(file)` is kept and calls `yaml.safe_load` itself, since `parsecache` is not copied.
Added: `HESAP = ROOT.parent / "hesap"`, and `run(command, cwd=ROOT, timeout=900)`, copied from
`history/story/maps.py` with the `cwd` argument added. It returns the lines printed and whether the command ended
well. Everything else is cut.

### 4.2 `story/markdown.py`

One function, the Python form of `parts` in today's `scripts/start.mjs`:

```python
def part(text, title, level=2):
    """The part of a Markdown text under the heading of that level whose title starts with `title`, backticks
    and case aside, up to the next heading of that level or above. The heading line is included. Empty where
    there is none."""
```

### 4.3 `story/brief.py`

The brief stays `content/<story>/.plan/brief.md`. Every brief in `content/` has the two forms below.

```python
SECTION = re.compile(r"^### (\d{3}) `([a-z0-9]+(?:-[a-z0-9]+)*)`", re.M)   # ### 010 `side-by-side` Side by side
FAMILY = re.compile(r"^### ([a-z][a-z0-9-]*)/[a-z0-9-]+", re.M)            # ### measure/line-up (`new`)
```

| Member of `Brief(story)` | Gives |
|---|---|
| `file`, `text` | `.plan/brief.md` and its text, `""` where it is missing |
| `story_part` | the text before the line that starts `## Engine`, the whole text where there is none |
| `engine_part` | the text from that line on, `""` where there is none |
| `sections` | `(number, id)` for each `SECTION` match in `part(story_part, "Sections")` |
| `numbers` | the numbers of `sections` |
| `families` | the family of each `FAMILY` match in `engine_part`, each once, in order |
| `digest` | the SHA-256 of `story_part`, `None` where the file is missing |
| `lacks()` | lines: the file, `content/<story>/story.yaml`, a section heading, numbers that rise |
| `engine_lacks()` | lines: the part "## Engine", a family heading in it, its "### Build order" |

`digest` leaves the "Engine" part out, since the architect writes that part after the brief is agreed.

Two functions give the parameters:

```python
def section_parameters(workflow_config):
    return [{"section": number} for number in Brief(CONTENT / workflow_config.story).numbers]

def family_parameters(workflow_config):
    return [{"family": family} for family in Brief(CONTENT / workflow_config.story).families]
```

### 4.4 `story/research.py` and `story/terms.py`

| Member | Gives |
|---|---|
| `Research(story).file` | `.plan/research.md` |
| `Research.lacks(sections)` | lines: the file, `## <number> <id>` of each section, "Against the brief", "Unread" |
| `Research.digest` | the SHA-256 of the parts "Against the brief" and "Unread", joined by a zero byte |
| `Terms(story).file` | `.plan/terms.md` |
| `Terms.lacks(sections)` | lines: the file, `## <number> <id>` for each section, "## Rules" |
| `Terms.digest` | the SHA-256 of the file |

### 4.5 `story/plans.py`

`SectionPlan(story, number, id)` is one section's plan, `.plan/<number>-<id>.md`, with its page files.

| Member | Gives |
|---|---|
| `file` | the plan file |
| `pages` | the page folders its Contract names, in order, each once |
| `page_ids` | each folder without its number, as `kitap check` and `scripts/shots.mjs` take it |
| `header` | `part(text, "Header")` |
| `lacks()` | lines, see below |
| `fingerprint()` | `winslow.fingerprint(file, *page.yaml of each page)` |

`pages` reads the Contract as `pageIds` of `scripts/start.mjs` does: each match of
`` `(\d{3}-[a-z0-9]+(?:-[a-z0-9]+)*)` `` in `part(text, "Contract")` that is no plan's file name.

`lacks()` gives a line for: the file, each of the six parts that is missing (Header, Content, Interactivity,
Challenge, Contract, Sources), a Contract that names no page, and each named page without a
`pages/<folder>/page.yaml`.

`plans(story)` gives the `SectionPlan` of each section of the brief. `headers_digest(story)` is the SHA-256 of
every plan's `header`, in the sections' order, joined by a zero byte, and `None` where a plan is missing.

### 4.6 `story/texts.py`

`SectionTexts(story, plan)`:

| Member | Gives |
|---|---|
| `files` | `pages/<folder>/text/en.md` of each page of the plan |
| `lacks()` | a line for each page whose text is missing or empty |
| `check_lacks()` | `kitap check: <line>` for each problem `kitap.check(story, plan.page_ids)` gives |
| `fingerprint()` | `winslow.fingerprint(*files)`, and the text `no pages` where the plan names none |

`winslow.fingerprint()` raises with no path (`winslow/src/winslow/review/fingerprint.py`), and Winslow asks a
producer for its fingerprint before its gate, so the last row matters.

### 4.7 `story/kitap.py`

```python
def check(story, page_ids=()):
    """The problems `./node_modules/.bin/kitap check <story> [page ids]` prints: none where it ends well."""
```

`kitap check` prints its notes and its `waiting:` lines, then each problem, then `ok` or `<n> problems`, and ends
with 1 where there is a problem (`node_modules/@openbooknetwork/kitap/src/cli.mjs`, `report`). The function runs
it with `disk.run` and returns `[]` where it ended well. Otherwise it returns the lines that are none of these:
a line that starts `waiting:`, a line that matches `^\w+: note:`, a line that matches
`^[a-z]{2}: \d+ pages without`, and the last line. One run takes about 0.4 seconds.

### 4.8 `story/engine.py`

`Engine(story)` reads what the story needs from hesap.

| Member | Gives |
|---|---|
| `here` | `HESAP.is_dir()` |
| `linked` | `node_modules/@openbooknetwork/hesap` resolves to `HESAP` |
| `family_of(folder)` | the text before `/` in `hesap.scene` of the page's `page.yaml` |
| `pages(family)` | the page folders of the story whose family it is |
| `families(folders)` | the families of some page folders, each once |
| `problems(page_ids=())` | the lines of `kitap.check` that do not start `text:` |
| `tests()` | `disk.run(["npm", "test"], cwd=HESAP)`, about five seconds |
| `fingerprint(family)` | see below |

A line that starts `text:` comes from `plugins/checks/text.mjs` and is the writer's. Every other problem is the
engine's or a page file's.

`fingerprint(family)` is `winslow.fingerprint` of these paths, in this order: `HESAP/src/families/<family>`,
`HESAP/src/kit`, then the sorted files `HESAP/test/<family>-*.test.mjs` and `HESAP/test/kit-*.test.mjs`. It is
the text `no engine` where `here` is false.

### 4.9 `story/rulings.py`

Kept from history: the class `Rulings` with `file`, `read()` and `agrees(value, part)`. Cut: `entries`,
`unruled`, `unsettled` and `RULINGS`. The file of a maths story:

```yaml
terms:
  agreed: 3f9a1c...       # Terms.digest when the terms were agreed
against-the-brief:
  agreed: 7c1e02...       # Research.digest when every point was settled
brief:
  agreed: a81b44...       # Brief.digest when the brief was agreed
headers:
  agreed: 0d52e7...       # headers_digest when the Headers were agreed
```

### 4.10 `story/reviews.py`

Kept from `history/story/reviews.py`: `reviewed`, `last_file`, `producer_reviews`, `size` and `depended`.
`review_context(reviewer, label)` is kept without `base`, `same` and the `changed` lists:

```python
def review_context(reviewer, label):
    folder = reviewer.review_folder
    count, fingerprints = folder.last_round, reviewer.get_fingerprints()
    return {
        "write": str(folder.round_path(count + 1)),
        "files": {label(p): {"file": f"{p.identity_key}.yaml", "fingerprint": fingerprints[p.identity_key]}
                  for p in reviewed(reviewer)},
        **({"review": str(folder.round_path(count))} if count else {}),
    }
```

`reviewer_passed(reviewer)` is kept without its last line: it is true when `review_states()` gives a state for
each producer and each is `ReviewState.PASSED`, and false on a `ReviewCycleError`. One function is added:

```python
def not_passed(task, name):
    """The task's dependencies of that task name whose review has not passed the work as it stands."""
    return [t for t in task.dependent_tasks if t.get_name() == name and not reviewer_passed(t)]
```

Cut: `digest`, `fitting`, `section_base`, `changed`, `_changed`, `wrong_changes`, `compartment_of`, `author_of`,
`unchecked`, `_states`, `_unchecked`, `_grounded`, `passed`, `round_passed`, `producer_key`, and the constants
that serve them.

### 4.11 `story/task.py`

Kept from `history/story/task.py`: `fits`, `within_limit` without its branch for the `changed` lists,
`StoryTask` with `story`, `brief`, `rulings`, `agent_context`, `with_agent_context`, the three signal overrides
and `instructions`. `with_agent_context` keeps the key `reviews` of a producer and loses `retype` and
`unchecked`. Cut: `_ContentTypes`, `TypesByStory`, `page_lists` and `populate_missing_context`.

Added to `StoryTask`: the properties `research`, `terms` and `engine`, and one check that every task without a
`run()` shares. `agent_context` gives the instructions in place of history's empty mapping:

```python
    what = "the work"          # what the task makes, for its message: "the brief"

    def lacks(self):
        """What the work lacks, a line each: nothing where it is done. It reads the disk and signals nothing."""
        return []

    def agent_context(self):
        return {"instructions": self.instructions}

    def check(self):
        lacks = self.lacks()
        if lacks:
            message = lacks[0] if len(lacks) == 1 else f"{self.what} lacks {len(lacks)} things"
            self.require_action(message, context={"lacks": first(lacks)})
        return True
```

A reviewer defines no `lacks()` and no `check()`: Winslow completes it from its rounds
(`winslow/docs/review-cycle.md`, "Declare the tasks"). It still inherits `check()` from `StoryTask`, and Winslow
calls an inherited `check()` after the rounds (`_check_overridden` in `winslow/src/winslow/task/task.py`,
`Reviewer._evaluate_check` in `review/mixins.py`). So `lacks()` gives nothing by default: a `lacks()` that raises
puts every reviewer in `ERROR` once its rounds pass. Every task that is no reviewer defines `lacks()` or its own
`check()`, and `tests/test_workflows.py` holds that.

`SectionTask(StoryTask)` is added here, since `plan` and `build` both use it:

```python
class SectionTask(StoryTask):
    class Meta:
        abstract = True

    section = Parameter()

    @classmethod
    def get_parameters(cls, workflow_config):
        return section_parameters(workflow_config)

    def depends_on(self, task):
        # a task of the whole story is depended on by every section, a task of a section by its own alone
        return getattr(task, "section", self.section) == self.section

    @property
    def plan(self):
        return SectionPlan(self.story, self.section, dict(self.brief.sections).get(self.section))

    def agent_context(self):
        return {"instructions": self.instructions, "section": self.section,
                "plan": str(self.plan.file.relative_to(ROOT)), "pages": self.plan.pages,
                "page_ids": self.plan.page_ids}
```

`pages` and `page_ids` in the context stand in for the list `scripts/start.mjs` printed.

### 4.12 `story/constraints.py`

Each is a `winslow.Constraint` whose `apply(self, task)` calls `self.reject_if(lacking, message)` and returns
true (`winslow/docs/constraints.md`, "Reject with a reason").

| Constraint | Rejects when | Message |
|---|---|---|
| `BriefWritten` | `task.brief.lacks()` | `the brief lacks: <tally>` |
| `DigestWritten` | `task.research.lacks(task.brief.sections)` | `the digest lacks: <tally>` |
| `TermsWritten` | `task.terms.lacks(task.brief.sections)` | `the terms lack: <tally>` |
| `TermsAgreed` | `terms.digest` is not agreed as `terms` | `the terms as they stand are not agreed` |
| `BriefSettled` | `research.digest` is not agreed as `against-the-brief` | `the points against the brief are open` |
| `BriefAgreed` | `brief.digest` is not agreed as `brief` | `the brief as it stands is not agreed` |
| `RulesWritten` | not `written(.plan/rules.md)` | `.plan/rules.md is not written` |
| `EngineDesigned` | `task.brief.engine_lacks()` | `the brief's Engine part lacks: <tally>` |
| `PlansAgreed` | a plan has `lacks()` | `<n> plans are not whole` |
| `PlansAgreed` | `headers_digest(story)` is not agreed as `headers` | `the Headers as they stand are not agreed` |

"Agreed as" a part is `task.rulings.agrees(value, part)`.

```python
OUTLINE = (BriefWritten, DigestWritten, TermsWritten, TermsAgreed, BriefSettled, BriefAgreed, RulesWritten)
```

A task of `outline` takes the start of `OUTLINE` up to what it waits for. Every task of `plan` and of `build`
takes all of it.

## 5. The workflow `outline`

`workflows/outline/workflow.py` holds `class Outline(Workflow)` with the option
`story = ConfigOption(identifier=True, help_text="The story's folder name.")`, as
`history/workflows/outline/workflow.py`. `plan` and `build` have the same option.

Every task is a plain task: `StoryTask`, no `run()`, `groups` its role. No task has a parameter.

| Task | Role folder, `agent_name` | `dependencies` | `checkability_constraints` |
|---|---|---|---|
| `write-brief` | `overseer` | none | none |
| `write-digest` | `researcher` | `"write-brief"` | `OUTLINE[:1]` |
| `decide-terms` | `terms` | `WriteDigest` | `OUTLINE[:2]` |
| `agree-terms` | `overseer` | `DecideTerms` | `OUTLINE[:3]` |
| `settle-brief` | `overseer` | `WriteDigest`, `AgreeTerms` | `OUTLINE[:4]` |
| `agree-brief` | `overseer` | `SettleBrief` | `OUTLINE[:5]` |
| `write-rules` | `overseer` | `AgreeBrief` | `OUTLINE[:6]` |

`write-digest` names `"write-brief"` as a string. Each role's tasks are in one file, `tasks/<role>/tasks.py`, and
the overseer's file imports `DecideTerms`, whose file imports `WriteDigest`: the class `WriteBrief` there would
be an import in a circle. History's `FindArticles` names `"write-brief"` for the same reason.

| Task | Its check reads | Instructions |
|---|---|---|
| `write-brief` | `brief.lacks()` | `tasks/overseer/write_brief.md` |
| `write-digest` | `research.lacks(brief.sections)` | `tasks/researcher/write_digest.md` |
| `decide-terms` | `terms.lacks(brief.sections)` | `tasks/terms/decide_terms.md` |
| `agree-terms` | `rulings.agrees(terms.digest, "terms")` | `tasks/overseer/agree_terms.md` |
| `settle-brief` | `rulings.agrees(research.digest, "against-the-brief")` | `tasks/overseer/settle_brief.md` |
| `agree-brief` | `rulings.agrees(brief.digest, "brief")` | `tasks/overseer/agree_brief.md` |
| `write-rules` | `written(.plan/rules.md)` | `tasks/overseer/write_rules.md` |

A ruling task that lacks its ruling gives the digest in its context, as `AgreeBrief` of
`history/workflows/outline/tasks/overseer/tasks.py` does, under the key `agree`:

```python
class AgreeTerms(StoryTask):
    """The terms as they stand are agreed. A change of terms.md afterwards asks for the agreement again."""

    groups = "overseer"
    agent_name = "overseer"
    dependencies = DecideTerms
    checkability_constraints = OUTLINE[:3]

    def check(self):
        value = self.terms.digest
        if not self.rulings.agrees(value, "terms"):
            self.require_action("the terms as they stand are not agreed in .plan/rulings.yaml",
                                context={"agree": value, "instructions": self.instructions})
        return True
```

The three ruling tasks of `outline` and `agree-headers` of `plan` have this form, each with its own digest and its
own part of `rulings.yaml`.

What each instructions file holds:

- `write_brief.md`: the step `brief` of `agents/overseer.md`: the brief's parts, the heading form of 4.3, `story.yaml`
  with `draft: true`
- `write_digest.md`: "Steps" 1 to 3 and "The digest's layout" of `.claude/agents/researcher.md`
- `decide_terms.md`: "Steps" 1 to 4 and "The story file's layout" of `.claude/agents/terms.md`
- `agree_terms.md`: what to show: each term marked `coined`, each sense of the glossary the terms agent's report wants
  changed. Who rules. The ruling's form
- `settle_brief.md`: each point of "Against the brief", each address of "Unread" a section rests on, each place the
  terms differ from the brief. Change the brief or write the reason to `decisions.md`. The ruling's form
- `agree_brief.md`: `history/.../overseer/agree_brief.md`, with the brief as one file and "the user agrees it" of
  `final-brief`
- `write_rules.md`: `history/.../overseer/write_rules.md`, with maths examples of a rule

"Who rules" in each ruling file is the two lines of history's: with the user present the ruling is the user's,
and in a cloud run it is the overseer's, as "Rulings" in `agents/cloud.md` says.

## 6. The workflow `plan`

`class Plan(Workflow)` in `workflows/plan/workflow.py`. Every task takes `checkability_constraints = OUTLINE`,
and the tasks after `design-engine` take `(*OUTLINE, EngineDesigned)`.

| Task | Kind | Role folder | `agent_name` | `dependencies` |
|---|---|---|---|---|
| `design-engine` | plain | `engine_architect` | `engine-architect` | none |
| `write-plan` | `Producer`, a section | `section_coordinator` | `section-coordinator-{section}` | `"design-engine"` |
| `check-plan` | `Reviewer`, a section | `plan_checker` | `plan-checker-{section}` | `WritePlan` |
| `add-fields` | `Reviewer` | `engine_architect` | `engine-architect` | `WritePlan`, `CheckPlan` |
| `agree-headers` | plain | `overseer` | `overseer` | `AddFields`, `CheckPlan` |

`write-plan` names `"design-engine"` as a string: `AddFields` is in the same file as `DesignEngine` and imports
`WritePlan`.

| Task | Reads | Instructions |
|---|---|---|
| `design-engine` | `lacks()` is `brief.engine_lacks()` | `design_engine.md` |
| `write-plan` | `lacks()` is `plan.lacks()`, `review_fingerprint()` is `plan.fingerprint()` | `write_plan.md` |
| `check-plan` | reviews `write-plan` of its section, `max_reviews = 3` | `check_plan.md` |
| `add-fields` | reviews every `write-plan` | `add_fields.md` |
| `agree-headers` | `rulings.agrees(headers_digest(story), "headers")` | `agree_headers.md` |

The gates beyond the constraints:

- `add-fields.can_check()` blocks while `not_passed(self, "check-plan")` gives a task:
  `waits for <n> plan checks to pass`.
- `agree-headers.can_check()` blocks while `not_passed(self, "check-plan")` or `not_passed(self, "add-fields")`
  gives a task.

`CheckPlan` follows `ReviewClaims` of `history/workflows/plan/tasks/research_reviewer/tasks.py`:

```python
class CheckPlan(Reviewer, SectionTask):
    groups = "plan-checker"
    agent_name = "plan-checker-{section}"
    max_reviews = 3
    dependencies = WritePlan
    checkability_constraints = (*OUTLINE, EngineDesigned)

    def agent_context(self):
        return {**super().agent_context(), **review_context(self, lambda p: "plan")}
```

`AddFields` is a `StoryTask`, and its label is `lambda p: f"plan-{p.section}"`.

What each instructions file holds:

- `design_engine.md`: "Steps" 1 to 5 and "The layout of Engine" of `.claude/agents/engine-architect.md`, with its
  reading list
- `write_plan.md`: the reading list, "Steps" 1 to 7 and "The plan's layout" of
  `.claude/agents/section-coordinator.md`, and how a failure is answered
- `check_plan.md`: "What you check, in this order" and "Steps" 1 to 3 of `.claude/agents/plan-checker.md`. A failure
  names its `page`
- `add_fields.md`: the task `add` of `engine-architect.md`: write each `new` scene and field into the "Engine" part
  under one name. A name that differs in a plan is fixed in its Contract and `page.yaml`, or is a failure for its
  coordinator. A plan that marks nothing new passes
- `agree_headers.md`: the four checks of the step `order`, in the sections' order. A fault is put right in the plan
  and written to `decisions.md`. Show the user the Headers. The ruling's form

Every section is planned at once, as a wave is today.

## 7. The workflow `build`

`class Build(Workflow)` in `workflows/build/workflow.py`. `workflows/build/tasks/base.py` holds `FamilyTask`:

```python
class FamilyTask(StoryTask):
    class Meta:
        abstract = True

    family = Parameter()

    @classmethod
    def get_parameters(cls, workflow_config):
        return family_parameters(workflow_config)

    def is_eligible(self):
        if not self.engine.here:
            self.skip("this machine holds no ../hesap: the story goes as far as the installed engine draws it")
        return True

    def depends_on(self, task):
        return getattr(task, "family", self.family) == self.family

    def earlier(self):
        """The families the brief names before this one."""
        families = self.brief.families
        return families[:families.index(self.family)]
```

| Task | Kind | Role folder | `agent_name` |
|---|---|---|---|
| `link-engine` | plain, with `run()` | `overseer` | `overseer` |
| `build-family` | `Producer`, a family | `engine_author` | `engine-author` |
| `verify-family` | `Reviewer`, a family | `engine_verifier` | `engine-verifier-{family}` |
| `fix-plan` | `Producer`, a section | `section_coordinator` | `section-coordinator-{section}` |
| `write-texts` | `Producer`, a section | `section_writer` | `section-writer-{section}` |
| `review-texts` | `Reviewer`, a section | `section_reviewer` | `section-reviewer-{section}` |
| `audit-story` | `Reviewer` | `story_auditor` | `story-auditor` |

`checkability_constraints` is `OUTLINE` for `fix-plan` and `(*OUTLINE, PlansAgreed)` for every other task.

Every `build-family` names the one agent `engine-author`. `lacks()` of each family runs every test of
`../hesap`, so an author at work on a later family makes an earlier family ask too. The launcher starts one
agent for each agent name and none while that agent is at work (`history/launcher.py`, `round`), so one name
keeps a second author out of `../hesap`. The author takes its `family` from each task's context.

| Task | `dependencies` | `depends_on` keeps |
|---|---|---|
| `link-engine` | none | |
| `build-family` | `LinkEngine`, `"verify-family"` | the verifiers of `earlier()` families |
| `verify-family` | `BuildFamily` | its own family |
| `fix-plan` | none | |
| `write-texts` | `FixPlan`, `"verify-family"` | its section, the families of its pages |
| `review-texts` | `WriteTexts`, `FixPlan`, `BuildFamily`, `"verify-family"` | its section, the families of its pages |
| `audit-story` | `WriteTexts`, `FixPlan`, `BuildFamily`, `ReviewTexts`, `"verify-family"` | all |

`"verify-family"` is named as a string where the class would be an import in a circle, as
`history/workflows/build/tasks/section_reviewer/tasks.py` names `"AuditStory"`. "The families of its pages" is
`self.engine.families(self.plan.pages)`. `depends_on` of `FamilyTask` and of `SectionTask` keeps every task that
lacks the parameter, so these three override it:

```python
class BuildFamily(Producer, FamilyTask):
    def depends_on(self, task):
        # its own verifier depends on it, so that one is left out: with it the graph has a circle
        return task.family in self.earlier() if task.get_name() == "verify-family" else True

# WriteTexts and ReviewTexts
    def depends_on(self, task):
        family = getattr(task, "family", None)
        return super().depends_on(task) and (family is None or family in self.engine.families(self.plan.pages))
```
 Winslow drops a dependency on a task that is not eligible
(`winslow/docs/dependencies.md`, "A group dependency survives a skipped task"), so on a machine without
`../hesap` the reviewers review the texts and the plans alone.

### 7.1 Each task

**`link-engine`** is the one task Winslow does itself. Today the overseer links hesap's source at the step
`engine`.

```python
class LinkEngine(StoryTask):
    """The book runs an engine that draws the story: the source in ../hesap, or the installed one where it
    already draws every page."""

    groups = "overseer"
    agent_name = "overseer"
    checkability_constraints = (*OUTLINE, PlansAgreed)

    def is_eligible(self):
        if not self.engine.here:
            self.skip("this machine holds no ../hesap")
        return True

    def check(self):
        return self.engine.linked or not self.engine.problems()

    def run(self):
        lines, ok = run(["npm", "install", "--no-save", "../hesap"])
        self.logger.info("\n".join(lines[-20:]))
```

On a finished story the installed engine draws every page, so the check passes and nothing is installed.
`link_engine.md` says what the run does, and that the released version comes back with
`npm install @openbooknetwork/hesap@<version>` at `release`.

**`build-family`**

- `can_check()` blocks while `not self.engine.linked and self.engine.problems()`:
  `the book does not run the engine's source`. It blocks while `not_passed(self, "verify-family")` gives a task:
  `waits for the family <name> to be verified`.
- `lacks()` gives `self.engine.problems(ids)` for the ids of `self.engine.pages(self.family)`. Where that is
  empty it gives the last 20 lines of `self.engine.tests()` when the tests fail.
- `review_fingerprint()` is `self.engine.fingerprint(self.family)`.
- `agent_context()` adds `family`, `pages` and `page_ids` of the family, and
  `plans`: the plan file of each section with a page of the family. `VerifyFamily` adds the same.
- Instructions: `build_family.md`.

**`verify-family`** reviews `build-family` of its family, by the `depends_on` of `FamilyTask`. `max_reviews = 3`.
Its label is `lambda p: "engine"`.
Instructions: `verify_family.md`.

**`fix-plan`** is the plan of a section as the build sees it: the same files as `write-plan`, with the reviewers
of the build. `lacks()` is `plan.lacks()` and `review_fingerprint()` is `plan.fingerprint()`. The plan is whole
when `build` starts, so the task asks its coordinator only when a review has failures. Instructions:
`fix_plan.md`.

**`write-texts`**

- `can_check()` blocks while `self.engine.problems(self.plan.page_ids)` gives a line:
  `the engine does not draw <n> pages of the section as their page files ask`. It blocks while
  `not_passed(self, "verify-family")` gives a task.
- `lacks()` is `texts.lacks() or texts.check_lacks()`, as `WriteTexts` of history.
- `review_fingerprint()` is `texts.fingerprint()`.
- Instructions: `write_texts.md`.

**`review-texts`** reviews `write-texts` and `fix-plan` of its section and `build-family` of its pages'
families. `max_reviews = 3`. `can_check()` blocks while `not_passed(self, "verify-family")` gives a task. Its
label names what a file is about:

```python
def label(producer):
    name = producer.get_name()
    if name == "build-family":
        return f"engine-{producer.family}"
    return {"write-texts": "texts", "fix-plan": "plan"}[name] + f"-{producer.section}"
```

Instructions: `review_texts.md`.

**`audit-story`** reviews every `write-texts`, `fix-plan` and `build-family`. `max_reviews = 3`. `can_check()`
blocks while `not_passed(self, "review-texts")` or `not_passed(self, "verify-family")` gives a task, and while
`kitap.check(story)` gives a problem: `the story does not check ok`. It uses the same `label`. Instructions:
`audit_story.md`.

### 7.2 What each instructions file holds

- `build_family.md`: the reading list and "Steps" 2 to 5 of `.claude/agents/engine-author.md`. The scenes are built in
  the order of "Build order", the challenge goals last. How a failure is answered: steps 3 to 5
- `verify_family.md`: "What you look for" and "Steps" 2 to 4 of `.claude/agents/engine-verifier.md`. The change is
  `git -C ../hesap diff` and `git -C ../hesap status`. It changes no file of `../hesap`: every fault is a failure
- `fix_plan.md`: the task `fix` of `section-coordinator.md`: put each failure right in the plan and the page files, as
  "When your work is reviewed" in `agents/reviews.md` says. A fix that changes a Header is said in the report
- `write_texts.md`: the reading list and "Steps" 1 to 4 of `.claude/agents/section-writer.md`. The line on the hook
  becomes: run `kitap check` on each page as you save it
- `review_texts.md`: "What you check, in this order" and "Steps" 1 to 5 of `.claude/agents/section-reviewer.md`. It
  fixes the texts alone. A fault of the plan or a page file is a failure in the file `plan-<section>`, and a fault of
  the figure a failure in `engine-<family>`
- `audit_story.md`: the reading list, "What you look for" and "Steps" 1 to 3 of `.claude/agents/story-auditor.md`. It
  fixes nothing. Each failure goes into the file of the producer whose file changes
- `review_texts.md` and `audit_story.md` both say: a fault whose file has no entry under `files` goes into the
  report, with its evidence. That is a fault of the brief, the terms or the glossary, today's `faults/story.yaml`,
  and a fault of the figure on a machine without `../hesap`, where the context has no `engine-<family>`

### 7.3 How the old fault form maps

A fault of today is a failure of a round file. A failure is a mapping, and Winslow reads only that it is one
(`_form_problem` in `winslow/src/winslow/review/files.py`). The keys the maths tasks use:

```yaml
failures:
  - page: one-left-over        # the page id, where the failure is about one page
    severity: wrong            # wrong or weak
    says: "The text counts 7 on from 30. The method of the page counts back from 40."
    old: "<the text as it stands>"       # where the failure is one change of text
    new: "<the text that takes its place>"
    source: "<the piece of maths, the line of the digest with its file, or the rule>"
fixed:
  - page: one-left-over
    did: "The readout is named Shaded part on the figure, and the text said Coloured part."
actioned: false
fingerprint: "9c2e41d0"
```

| Today | In the migration |
|---|---|
| `owner` | the producer whose file holds the failure |
| `state: fixed`, with a fix log entry | an entry under `fixed` |
| `state: open` | a failure |
| `state: declined`, with `ruling` | `actioned: true` with a `reply`, and a person decides |
| `severity: taste` | not written, as today's rule for a fault that would take an owner's run |
| `kind`, `introduced`, `id`, `family`, `replaces` | dropped |
| `stale` of a report | dropped: a change of a producer's files asks each of its reviewers again |

## 8. The launcher

`launcher.py` is `history/launcher.py` with these two changes and no others. `REVIEWS` stays
`Path(".winslow/local/reviews")`:

1. `URL = "http://127.0.0.1:8867/mcp"`, and 8867 in the docstring's `winslow serve` line.
2. `command()` adds `"--add-dir", "../hesap"` before `--output-format` where `Path("../hesap").is_dir()`.

The second change is how an agent reaches the engine's repo. Each agent runs in this repo's root, and the engine
author reads and writes `../hesap` by that path. The dispatch of a verifier carries `family: "<id>"`, since the
launcher writes each parameter of the first task that asks into it. The author's dispatch carries the family of
that one task too, and its other tasks give theirs in their context.

An agent of the launcher runs with hooks off (`"disableAllHooks": true` in `command()`). So the check of a text
after an edit is the writer's own `kitap check`, and the task's check after it.

## 9. Notes, roles and settings

### 9.1 `agents/overseer.md`, `agents/report.md`, `agents/cloud.md`

`agents/overseer.md` is rewritten in the shape of `history/agents/overseer.md`:

| Part | Holds |
|---|---|
| What the plan folder holds | today's table without the old channels of 3.2, with `rulings.yaml` added, and where the rounds are |
| The run | history's part, with the three workflows and port 8867 |
| Steps | today's table with a column for the workflow. `release`, `term-forms` and `translation` have none |
| Your tasks | each overseer task, by its file. `add` of the researcher and the terms agent, started by hand |
| Whose work it is | history's part, which holds what "Whose work it is" of `agents/managing.md` says |
| Why the texts follow the engine | kept as it is |
| When the build workflow is done | "Passes `story`" of 9.6, the cost, the user's read, then `release` as today |
| Translations | history's part, with `term-finder` in place of `name-finder` |
| When a plan changes | history's part. A fix of `build` that changes a Header: run `plan` again, then `build` |
| Commits | today's part |

Its line on the glossary stays: one `terms` agent runs at a time across the stories.

`agents/report.md` is rewritten in the shape of `history/agents/report.md`: "Every agent", "The dispatch" and
"The report" for an agent started by hand, "Who finds it fixes it", "Turns" and "Captures". "Captures" is kept
from today's file as it is. "Turns" loses its line on `scripts/start.mjs` and its line on the hook. "Who finds it
fixes it" keeps today's three things that go to somebody else, and says where each goes: a failure for the
producer, or the report. Cut: "Channels", "The fault list", "Fixing a fault" and "The handoff".

`agents/cloud.md` keeps its parts, with these changes:

- "The environment" adds `uv sync` and the Winslow server to what every session does first.
- "The engine": a cloud session holds no `../hesap`, so `link-engine`, `build-family` and `verify-family` are
  skipped. Where the installed engine lacks a scene or a field, `write-texts` is blocked with that message, the
  launcher ends, and the run ends with its pull request. The engine is built on the user's machine by running
  `build` there.
- "A fault of the figure": a cloud reviewer or auditor has no `engine-<family>` file, so it writes the fault into
  its report. The overseer reads the reports as the launcher ends, and such a fault ends the run with a draft
  pull request that lists it, as today.
- "Rulings" names the overseer's tasks in place of the steps, and "what a lead sends up" becomes what a report
  leaves for a ruling.
- "The pull request" lists each task the launcher left, with its message, in place of each open fault.

### 9.2 `agents/reviews.md`

Copied from `history/agents/reviews.md`. Kept: "Fixing while you review", "A round", "A later round" and "When
your work is reviewed". Cut: "Naming your change", "Check your own change", and each sentence about types,
`after`, `changes`, `retype`, `unchecked` and the `changed` lists. A later round reads the `failures` and the
`fixed` of the reviewer's last round and the pages they name.

"Where a fix goes" is written for maths:

| Reviewer | Changes itself | Writes as a failure |
|---|---|---|
| plan checker | the plan and its page files | a page to add, split or take out, a challenge to design again |
| engine architect, `add-fields` | a name in a Contract or a `page.yaml` | a scene the plan must change |
| engine verifier | nothing | every fault |
| section reviewer | the texts of its section | a fault of the plan, a page file or the figure |
| story auditor | nothing | every fault |

It also holds section 7.3's example, and the rule that a `taste` fault that would take an owner's run is not
written.

### 9.3 `workflows/AGENTS.md`

`history/workflows/AGENTS.md` with: the three workflows, `"<role>-{family}"` beside `"<role>-{section}"`, the
battle form removed, and "What a rule finds missing" removed. Two rules are added:

- A task that waits for another says so in its gate too, as section 1 says.
- A task without a `run()` defines `lacks()` and `what`, and takes its `check()` from `StoryTask`.

### 9.4 `AGENTS.md`

- The line `Before you write or change a workflow, read workflows/AGENTS.md in full.`
- The part "Commits and pull requests" of `history/AGENTS.md`.
- The job table: `agents/managing.md` and "Lead a section or a family of the engine" go. Added: "Work on the
  tasks of a Winslow workflow" with `agents/winslow.md`, and "Review another agent's work in Winslow, or answer
  such a review" with `agents/reviews.md`.
- The pipeline's own parts become `.claude/agents/`, `.claude/settings.json`, `hooks/`, `workflows/`, `story/`,
  `launcher.py` and `scripts/shots.mjs`.
- The agent table loses `section-lead` and `engine-lead` and gains `overseer`.

### 9.5 `.claude/settings.json`

- Removed: the `PreToolUse` entries for `Agent` and for `SubagentHandback`, and the whole `SubagentStop` block.
- Kept: `attribution`, `permissions`, the `Bash` hook, the `Write|Edit` hook and both `SessionStart` hooks.
- `history/.claude/settings.json` sets `UV_NO_SYNC`. Maths leaves it out, so every `uv run` syncs `.venv` with
  `uv.lock` first.

### 9.6 `.claude/commands/build-story.md`

`history/.claude/commands/build-story.md`, with `local` and `cloud` and no `away`, the workflows `outline`,
`plan` and `build`, `kitap` for `harita`, and these parts for maths:

- "Passes `story`": every task of `build` is completed, `./node_modules/.bin/kitap check $story` prints `ok` with
  no `shape` note and no `length` note outside `plugins/checks/text.yaml`, and in a local run `npm test` passes
  in `../hesap`.
- The local stops: the brief, each task that waits for a ruling (`agree-terms`, `settle-brief`, `agree-brief`,
  `agree-headers`), and a task the launcher leaves that the overseer cannot clear. As each workflow ends: every
  line a report of `.winslow/local/agents/` leaves for the user, such as a page over 250 words, each with the
  answer its agent proposed. That is today's stop for the `unresolved` lines.
- Commits are the user's, in this repo and in `../hesap`.
- It ends with the page count, the run's cost and the lines of `run-notes.md`.

### 9.7 The role files of a workflow

Each of the ten is cut to the shape of `history/.claude/agents/section-writer.md`, about 1.5 KB: the front matter,
who the agent is, what its dispatch names, "Work as `agents/winslow.md` says", its tasks with their files, which
notes of `agents/report.md` hold for it, and the files it may write. `name`, `description`, `model` and `effort`
stay as they are. `tools` gains the five tools the launcher test asks for: `mcp__winslow__roster`,
`mcp__winslow__apply_filter`, `mcp__winslow__check_tasks`, `mcp__winslow__run_tasks`, `mcp__winslow__batch`.

| Role | Tasks | Writes only |
|---|---|---|
| `researcher` | `write-digest` | `references.urls`, `research.md` |
| `terms` | `decide-terms` | `terms.md`, `agents/glossary.md` |
| `engine-architect` | `design-engine`, `add-fields` | the brief's "Engine" part, a name in a plan, its rounds |
| `section-coordinator` | `write-plan`, `fix-plan` | its section's plan and `page.yaml` files |
| `plan-checker` | `check-plan` | its section's plan and `page.yaml` files, its rounds |
| `engine-author` | `build-family` | `../hesap` |
| `engine-verifier` | `verify-family` | its rounds |
| `section-writer` | `write-texts` | the `text/en.md` files of its section |
| `section-reviewer` | `review-texts` | the texts of its section, its rounds |
| `story-auditor` | `audit-story` | its rounds |

Where each part of today's role files goes:

| Part of a role file today | Goes to |
|---|---|
| "Start with `node scripts/start.mjs`" | out. The dispatch names the first task, its context the plan and pages |
| the start-up list | "Read these first" of the task's file. A long file is read by the heading of the agent's section |
| "Steps", the layouts, "What you check", "What you look for" | the task's file, as sections 5 to 7 say |
| the step "Open faults", the tasks `fix` and `rewrite` | "When your work is reviewed" of `agents/reviews.md` |
| the task `recheck` | "A later round" of `agents/reviews.md` |
| the step "Report" | "Your report" of the task's file |
| the step "Handoff" | out. What the next agent needs is in a file of the story or of `../hesap`, or in the report |
| "Channels" | out |
| `unresolved` | the report. The overseer reads it in `.winslow/local/agents/` |
| "Rulings" of a lead | the overseer's tasks, and `max_reviews` for "Bounds" |

### 9.8 The roles started by hand

`term-finder`, `translator` and `translation-reviewer` keep their steps. Each loses its `scripts/start.mjs` line
and names its reading list itself, as its entry of `READS` in today's `scripts/start.mjs` has it. "Channels"
becomes: the prompt is the block of "The dispatch" in `agents/report.md`, and the agent ends with the block of
"The report". The term finder's step 6 writes its list of differing strings into its report in place of
`faults/terms-<lang>.yaml`.

## 10. The Python project

`pyproject.toml`:

```toml
[project]
name = "maths-flows"
version = "0.1.0"
description = "The Winslow workflows that build a story of this book."
requires-python = ">=3.12"
dependencies = [
    "winslow[mcp]>=0.11.0",
    "pyyaml>=6",
]
```

`uv sync` writes `uv.lock`, which is committed. The tests run from the repo root:

```
uv run --with pytest python -m pytest -q tests
```

`.gitignore` gains:

```
# The Winslow workflows: their state, logs and environment
.winslow/
.venv/
__pycache__/
.pytest_cache/
```

The rounds are under `.winslow/`, so git leaves them out. `.cache/start/`, where `scripts/start.mjs` wrote its
cuts, is already left out with `.cache/`.

## 11. Finished stories

No story was built with Winslow, so no story has a `rulings.yaml`, a round file or a `rules.md`. Read as it is,
`comparing-lengths` gives:

| Workflow | Completed from the disk | Asks or waits |
|---|---|---|
| `outline` | `write-brief`, `write-digest`, `decide-terms` | `agree-terms` asks, the three after it wait |
| `plan` | none | every task waits for `OUTLINE` |
| `build` | none | every task waits for `OUTLINE` |

`story/tools/adopt.py` takes a finished story as agreed and reviewed as it stands:

```
uv run python -m story.tools.adopt <story>
```

1. Where `.plan/rules.md` is missing it writes one with the heading of `write_rules.md` and the line
   `No rule beyond agents/ so far.`
2. It writes the four digests of section 4.9 into `.plan/rulings.yaml`, and keeps the other parts of the file.
3. For each of `outline`, `plan` and `build` it loads the workflow as `load()` of
   `history/tests/test_workflows.py` does, and sets `sys.argv` itself where the test uses `monkeypatch`. For each
   eligible reviewer with no round, it calls
   `task.write_review({}, task.get_fingerprints())`, the method of `winslow/docs/review-cycle.md`, "The methods".
   It writes no round for a reviewer one of whose producers has `lacks()`, and prints that producer.
4. It adds one line to `.plan/decisions.md`: `adopted for Winslow on <date>: the story as it stands is taken as
   agreed and reviewed`.

It stops before step 1 where an eligible task that is no reviewer has `lacks()`, and prints what. `write-rules` is
left out of that test, since step 1 writes its file. So only a whole story is agreed.

The rounds are not committed, so the adoption runs once on each machine that picks a finished story up. There it
finds the rulings and the line of `decisions.md`, and writes the rounds alone. `agents/overseer.md` says so under
"What the plan folder holds", and `agents/cloud.md` under "The environment".

After the adoption, each of these ends with 0, and starts no agent and no install:

```
uv run winslow run --mode headless --check --workflow outline --story comparing-lengths
uv run winslow run --mode headless --check --workflow plan --story comparing-lengths
uv run winslow run --mode headless --check --workflow build --story comparing-lengths
```

`--check` checks the tasks and runs none (`winslow/src/winslow/orchestrator.py`, the option `check`). A headless
run ends with 1 while a task is not successful, `ACTION_REQUIRED` included
(`winslow/src/winslow/task/status.py`, `UNSUCCESSFUL_STATUSES`).

The state of each story with a plan, by the rules of section 4. `kitap check` prints `ok` for
`comparing-lengths` and `halves-and-quarters`, and `npm test` passes in `../hesap` with 361 tests. The other
stories' checks were not run.

| Story | What stops it beside the adoption |
|---|---|
| `comparing-lengths`, `centimetres-and-metres`, `halves-and-quarters` | nothing |
| `tens-and-ones`, `adding-tens-and-ones` | nothing |
| `adding-within-20` | three Contracts name a page folder that was renamed |
| `number-line` | two Contracts name a page folder that was renamed |
| `fact-families` | two renamed page folders. `research.md` swaps the ids of 020 and 030 |
| `skip-counting` | a Contract names a page 710 that is gone. `research.md` swaps the ids of 020 and 030 |
| `more-and-less` | no `research.md`, no `terms.md`, no "Engine" part, eight renamed page folders |

The migration adopts `comparing-lengths` alone. The other four clean stories are adopted when the owner says so.
The five with a stale plan are released, and their plans are put right before a workflow runs on them. The
stories without a plan folder are prototypes.

## 12. Tests

`tests/test_story.py`, on the stories of `content/` and on made-up folders under `tmp_path`:

- `Brief.sections` and `Brief.families` of `comparing-lengths` are the three sections and `["measure"]`, and of
  `halves-and-quarters` five sections and `["parts", "counters"]`.
- `Brief.digest` stays the same when the "Engine" part changes, and changes with a section's line.
- `SectionPlan.pages` of the three plans of `comparing-lengths` are together its 20 page folders.
- `lacks()` of `Brief`, `Research`, `Terms` and `SectionPlan` on a made-up story: each line of sections 4.3 to 4.5.
- `kitap.check` on recorded output: it drops the `waiting:` lines, the notes and the last line.
- `Rulings.agrees` for each part.

`tests/test_workflows.py`, on `comparing-lengths`, with `load()` of history's test:

- Each of the three workflows loads, with 7, 9 and 13 tasks.
- Every task without a `run()` has an instructions file, and every `agent_name` starts with its group.
- Every task that is no reviewer and has no `run()` defines `lacks()` or `check()` in a class below `StoryTask`.
- `winslow.review.graph.review_graph`: each reviewer reviews the producers of section 7's table.
- Each eligible task of the story is complete: `not task.lacks()`, and `reviewer_passed(task)` for a reviewer. It
  skips where `.winslow/local/reviews/` holds no folder of the story.

`tests/test_launcher.py` is history's file with two names changed and one test added. History's file names two
roles this book lacks, and 14 of its tests fail on them: `"reader"` in `test_roles_are_found` becomes
`"story-auditor"`, and `fact-checker` becomes `section-reviewer` throughout. The test added: `command()` holds
`--add-dir` and `../hesap` when that folder is there.

## 13. The order of the work

Each step ends with its check. The dev commits nothing: the owner makes every commit, and no commit, file or
pull request names an AI as an author.

| Step | Work | Check |
|---|---|---|
| 1 | `pyproject.toml`, `.gitignore`, `uv sync` | `uv run winslow settings` names `.winslow/local/reviews` |
| 2 | `story/` without `tools/`, `tests/test_story.py` | the tests pass |
| 3 | `workflows/outline/` with its seven files of instructions | A below |
| 4 | `workflows/plan/`, with its files | E below |
| 5 | `workflows/build/`, with its files | D below |
| 6 | `story/tools/adopt.py`, run on `comparing-lengths` | the three commands of section 11 end with 0 |
| 7 | `tests/test_workflows.py` | the tests pass |
| 8 | `launcher.py`, the role files, `tests/test_launcher.py` | the tests pass |
| 9 | the notes and the command of section 9 | B below |
| 10 | the deletions, the hooks, `settings.json`, `scripts/shots.mjs` | C below |
| 11 | the end to end test | section 13.1 |

A. `uv run winslow run --mode headless --check --workflow outline --story comparing-lengths` ends with 1. Three
tasks are completed, `agree-terms` asks for the ruling, and three are blocked.

E. `uv run winslow show --workflow plan --initialize --story comparing-lengths` lists 9 tasks.

D. `uv run winslow show --workflow build --initialize --story comparing-lengths` lists 13 tasks.
`uv run winslow show --reviews --workflow build --story comparing-lengths` names the reviewers of section 7.

B. This prints nothing:

```
grep -rnE "start\.mjs|faults\.mjs|roles\.mjs|managing\.md|fault list|fix log|handoff|section-lead|engine-lead" \
  AGENTS.md agents .claude/commands workflows \
  $(ls .claude/agents/*.md | grep -vE "section-lead|engine-lead")
```

C. `for f in hooks/*.mjs scripts/*.mjs; do node --check "$f"; done` prints nothing. `node --check` resolves no
import, so each hook is run once too: `echo '{}' | node hooks/edit.mjs`, `echo '{}' | node hooks/commit.mjs` and
`node hooks/compact.mjs` end with 0.
`./node_modules/.bin/kitap check comparing-lengths` prints `ok`.
`node scripts/shots.mjs comparing-lengths .cache/probe will-the-sofa-go-through-the-doorway` saves one capture.

### 13.1 The end to end test

The test runs `build` on `comparing-lengths` with the texts of one section removed, so that three agents show
the whole flow: a writer, its reviewer and the
auditor. The story is adopted first, so the auditor's round reads the one section that changed.

The copy sits in a folder with no `hesap` beside it. The engine's tasks are then skipped, and no agent can
change the real `../hesap`.

```
mkdir -p ~/code/e2e
rsync -a --exclude /.cache --exclude /dist --exclude /.winslow --exclude /.venv \
  /Users/can/code/openbooknetwork/maths/ ~/code/e2e/maths/
cd ~/code/e2e/maths
uv sync
uv run python -m story.tools.adopt comparing-lengths      # the copy holds no round: .winslow is left out
uv run winslow run --mode headless --check --workflow build --story comparing-lengths      # ends with 0
rm content/comparing-lengths/pages/{210,220,230,610,720}-*/text/en.md
uv run winslow serve --endpoints mcp ws --port 8867 > .winslow-serve.log 2>&1 &
uv run python launcher.py build comparing-lengths --dry-run     # would start section-writer-020 alone
uv run python launcher.py build comparing-lengths --session <the id the dry run printed> > .launcher.log 2>&1
```

The five folders are the pages of the Contract of `.plan/020-third-object.md`.

It passes when:

- `.launcher.log` shows `started section-writer-020`, then `section-reviewer-020`, then `story-auditor`, and
  ends with a `done:` line that has no status but `COMPLETED`, `COMPLETED_PREVIOUSLY` and `SKIPPED`
- the five texts are there, and `./node_modules/.bin/kitap check comparing-lengths` prints `ok`
- `.winslow/local/reviews/build-comparing-lengths-*/` holds a new round of `review-texts` for 020 and of `audit-story`
- `.winslow/local/agents/costs.jsonl` has a line with a cost for each agent

Then stop the server and remove the copy. The session's state is in the copy's `.winslow/` and goes with it, so
no `end_session` call is needed. The copy's folder is the one section 16 names, in place of `~/code/e2e`.

The cost is an estimate, since no run of a maths story through the launcher exists: about 3 to 5 USD for the
writer, 5 to 8 for the reviewer's two rounds, and 3 to 6 for the auditor's round of one section. So 10 to 20 USD
and under an hour. Where a reviewer fails the texts three times the launcher ends with a task blocked at its
limit, at about 35 USD. The same test with all 20 texts removed and no adoption of the reviews is three
writers, three reviewers and a full audit: about 50 to 90 USD.

## 14. Risks and open questions

Each question has the answer this plan builds on.

1. **Are review rounds committed?** No: the owner ruled for history's way. The rounds are in
   `.winslow/local/reviews/`, and `adopt.py` runs once on each machine that picks a finished story up. The cost:
   a story that is half reviewed on one machine asks for those reviews again on another.
2. **Three workflows in place of four?** Yes, for the reasons of section 1. The cost: on the user's machine
   `build` goes on from the engine into the texts. To stop after the engine, stop the launcher once
   `verify-family` has passed.
3. **Is a finished story adopted without a new review?** Yes. Its plan check, verifier, review and audit ran in
   the old pipeline, and `decisions.md` records the adoption. The other way is to pay for every review of every
   story again.
4. **`max_reviews = 3`.** Today's bound. History raised its limits to between 4 and 12 after its runs. A reviewer
   at its limit blocks its producer until a person raises the limit or removes the reviewer's folder
   (`winslow/docs/review-cycle.md`, "The states"). Keep 3, and raise it for one reviewer when a run shows the
   need.
5. **A reviewer's own fix asks it again.** Winslow asks every reviewer after any change, the reviewer that made
   it included. So a plan check or a review that fixes a file takes a second, short round. History runs so.
   Removing that round is an optimisation for later.
6. **A fix of `build` that changes a Header blocks `build`** until the overseer has run `plan` again and agreed
   the Headers. Today no step shows the user a Header that a fix changed. Keep the block: the user agreed the
   Headers. To take it out, `PlansAgreed` drops its second rule.
7. **The plan check does not read a fix of `build`.** `fix-plan` has the section reviewer and the auditor as
   its reviewers, as today's fix order has. The plan checker reads the plan again when `plan` next runs.
8. **Families are built in turn, and each family has one verify,** in place of one verify for each scene. The
   author's file keeps the scenes' order, and the verifier's file its list for each scene. A story with two
   families takes longer. A verify for each scene needs the scenes as parameters, which is a later step. One
   race stays: a change of the kit for a later family wakes the verifier of an earlier one while the author is
   still at work, when the tests pass at that moment. Today's engine lead ran one of the two at a time.
9. **Sections are planned at once.** Today a section that takes another approach to an earlier one goes in a
   later wave, by the overseer's judgement. No file says which section that is. The plan checker and
   `agree-headers` catch a mismatch. Where it costs a run, a line of the brief can name the earlier section.
10. **`add` of the researcher and of the terms agent is started by hand.** A coordinator that lacks a line of
    the digest says so in its report and leaves its task, and the launcher names it after two runs. The overseer
    starts the researcher with the dispatch block of `agents/report.md` and runs the launcher again.
11. **A fault found at `order` that is more than a clause.** The overseer puts it right in the plan with the
    user. The other way is a reviewer task of the overseer over every plan, which every later change of a plan
    would wake.
12. **The cuts of `scripts/start.mjs` go.** An agent reads its section's part of `research.md` and `terms.md` by
    its heading, and the story auditor only the "Level" line of the brief. An agent that reads a whole file
    pays about 10,000 tokens more once in its session.
13. **A change of the kit wakes each family's verifier,** since each family's fingerprint holds `src/kit`. That
    is the check today's verifier makes under "Scope".
14. **The released stories with a stale plan** (section 11) cannot run a workflow until their Contracts name
    the page folders as they are. That is content work, outside this migration.
15. **Two stories at once** need two sessions on the one server, which Winslow allows. `terms` still writes the
    one glossary, so two `outline` runs do not overlap.

## 15. Not verified

- That `claude -p` with `--add-dir ../hesap` lets `Edit` and `Write` change files there without a prompt.
  `claude --help` lists the option. The end to end test does not reach it. Check it at the first story that
  needs engine work, before its `build` runs unattended.
- The lines a headless `--check` run prints. Its exit code is read from the source.
- That a cloud container has `uv`. `hooks/install.mjs` installs the npm packages alone.
- The `kitap check` of the eight stories section 11 does not name as run.
- The costs of section 13.1.

## 16. Rulings on the open questions

The owner was away on 5 Dec 2026 and asked the session that runs the migration to answer the open questions and
go on. These are that session's answers, for the owner to change.

- Questions 2 to 15 of section 14: each stands as this plan answers it.
- Question 1: the owner ruled on 5 Dec 2026 that review rounds are not committed. They are in
  `.winslow/local/reviews/`, as in history, and a finished story is adopted once on each machine.
- Question 14: `comparing-lengths` alone is adopted now. The stories with a stale plan are content work for later.
- The end to end test is the one of section 13.1, three agents on section 020. Its copy goes in a folder of the
  session's scratchpad in place of `~/code/e2e`, still with no `hesap` beside it.
- The points of section 15 that the end to end test does not reach stay open. `--add-dir ../hesap` is checked
  before the first story that needs engine work runs unattended.

## 17. What the build changed

Each line is a place where the build differs from the sections above, with the reason.

- `story/kitap.py`: a check that fails and leaves no problem line gives its last line as the problem. `kitap check`
  prints one `error:` line and no count where it cannot read a story, and by 4.7 that run had no problem.
- `story/engine.py`, `family_of`: a scene named with no `/`, such as `scene: line`, is of the family `line`. Six
  pages of two stories name their scene so.
- `workflows/build/tasks/base.py` also holds `BuildSection`, the `depends_on` that `WriteTexts` and `ReviewTexts`
  share, and `label`. One copy serves both tasks.
- `FamilyTask.agent_context` gives `family`, `pages`, `page_ids` and `plans`, so `build-family` and `verify-family`
  take the same keys from one place.
- `agents/managing.md` was deleted at step 9 and not at step 10: check B reads the folder `agents/`, and the file
  names a fault list and a handoff.
- The `description` of `engine-verifier` and of `story-auditor` changed: each said the agent writes to a fault
  list, and check B reads the role files.
- `story/tools/adopt.py` writes its line of `decisions.md` as a list item, `- adopted for Winslow on ...`, as the
  file's other lines are, and once: a second run adds no second line.
- `agents/reviews.md` has a part "A failure", with the keys of 7.3 and what `wrong` and `weak` mean. The meanings
  stood under "The fault list" of the old `agents/report.md`, which is cut.
- "Captures" and "Turns" of `agents/report.md` name `.cache/shots/<agent name>` and `.cache/` in place of the
  scratchpad. An agent of the launcher is given no scratchpad, and git leaves `.cache/` out.
- "Turns" keeps the limit of 300,000 tokens from "The handoff": the agent ends with a report of where the work
  stands, and the launcher starts a fresh agent of its name.
- "The dispatch" of `agents/report.md` has no `family`, `scene` and `scratchpad`: no agent started by hand works
  on a family, and none is given a scratchpad.
- The term finder lists the differing strings after the ten lines of its report, one line a file.
- `hooks/lib.mjs` lost `role` with `ROLES`: only the two deleted hooks used it.
- `tests/test_workflows.py` has one test beyond section 12: each of the four checkers has `max_reviews = 3`.
- `tests/test_launcher.py`: the added test runs in a made-up folder, so it holds with and without `../hesap`.
- `story/tools/adopt.py` stops where `.plan/rulings.yaml` already holds a ruling of another version of its part,
  and names the part. Section 11 has it write the four digests whatever the file held, so a second run on a story
  whose Header had changed agreed the new Header without a word. `tests/test_story.py` has a test of it.
- `agents/reviews.md`, "A later round": a producer the context names under `tasks` whose last file has no failure
  and nothing under `fixed` is read in full. Without it a round after an adoption, or after pages written again,
  had no failure to check and no page to read.
- `StoryTask.check` says `5 things are lacking in the texts` in place of `the texts lacks 5 things`.
- The `rsync` of 13.1 names its four folders from the root, `/dist`. As `dist` it left out 19 folders of
  `node_modules`, `js-yaml/dist` among them, and `kitap check` could not start in the copy.
- The owner ruled on 5 Dec 2026 that review rounds are not committed. `settings.py` and the folder `reviews/` were
  removed, `launcher.py` reads `.winslow/local/reviews`, and `comparing-lengths` was adopted again into that
  place. Sections 2, 3, 8, 9.1, 10, 11, 12, 13, 14 and 16 say so now. The end to end test of 13.1 adopts the story
  in its copy, since the copy leaves `.winslow` out.

## 18. After the review of the build

- **`max_reviews` is 6 for the four checkers,** where sections 2, 6, 7 and 14 say 3. A reviewer that fixes a file
  and fails it in the same round writes the fingerprint it read first, so Winslow reads its failures as stale and
  asks the reviewer again before the producer (`winslow/src/winslow/review/state.py`, `review_state`). Such a
  round takes two of the limit, so 3 could end a review that today's bound allows. History's plain reviews run
  the same way, with limits of 5 and 8. Writing `after` and `changes` in a mixed round removes the extra round,
  and is left for the optimisation that follows.

## 19. The end to end run

5 Dec 2026, `build` on `comparing-lengths` in a copy with no `hesap` beside it and the five texts of section 020
removed. It finished: `done: {'COMPLETED': 10}`, with the three engine tasks skipped.

| Agent | Sessions | Cost in USD | What it did |
|---|---|---|---|
| `section-writer-020` | 2 | 2.80, 0.21 | wrote the five texts, then fixed one sentence the auditor failed |
| `section-reviewer-020` | 2 | 2.27, 1.35 | rounds 2 and 3 with three fixes of its own, then round 4 on the fix |
| `story-auditor` | 2 | 2.79, 0.46 | round 2 with one failure on page 720, then round 3, which passed |

In all 9.88 USD and 30 minutes. `kitap check comparing-lengths` prints `ok` on the result.

What the run showed:

- **The costs file held no cost.** In a folder Claude Code does not trust, `claude -p` writes a warning before
  its JSON, and the launcher read the whole file as JSON. `result_of` in `launcher.py` now takes the last line
  that is a JSON object, with a test. The costs above are read from the result files.
- **The reviewer started while the writer still wrote.** The check of `write-texts` passed once five texts stood
  and `kitap check` was clean, four minutes before the writer ended, and the writer then changed all five. The
  reviewer read the new versions, so nothing was lost. History's launcher behaves the same. It is a point for
  the optimisation that follows.
- Not run: the engine tasks with work to do, `outline` and `plan` from an empty story, and a cloud session.
