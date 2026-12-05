"""Takes a story built before Winslow as agreed and reviewed as it stands, so that its workflows read as complete.

    uv run python -m story.tools.adopt <story>

It writes `.plan/rules.md` where the story has none, the four rulings of `.plan/rulings.yaml`, a first passed round
for each reviewer of the three workflows that has no round, and one line of `.plan/decisions.md`.

Git leaves the rounds out, with `.winslow/`. So it runs once on each machine that picks a finished story up: there
it finds the rulings and the line, and writes the rounds alone.

Where a task that is no reviewer lacks something it writes nothing and prints what: only a whole story is agreed.
Where a ruling the story already holds is of another version of its part, it writes nothing either: a part that
changed after its agreement is agreed in its workflow.
"""

import sys
from datetime import date

import yaml
from winslow import Reviewer
from winslow.orchestrator import Orchestrator

from story.brief import Brief
from story.disk import CONTENT
from story.plans import headers_digest
from story.research import Research
from story.reviews import reviewed
from story.rulings import Rulings
from story.terms import Terms

WORKFLOWS = ("outline", "plan", "build")
RULES = "# Story rules\n\nNo rule beyond agents/ so far.\n"
ADOPTED = "adopted for Winslow on"


def load(name, story):
    """The workflow of that name for the story, with its tasks, as `winslow show --initialize` builds it."""
    sys.argv = ["winslow", "show", "--workflow", name, "--initialize", "--story", story]
    base, unknown = Orchestrator.parse_args()
    orchestrator = Orchestrator(base, unknown_args=unknown)
    orchestrator.workflow_registry.collect_classes(orchestrator.directory)
    orchestrator._collect_caches()
    kind = orchestrator.workflow_registry[name]
    workflow = kind(orchestrator.orchestrator_config, orchestrator._parse_workflow_args(kind),
                    root_dir=orchestrator.directory)
    workflow.initialize_tasks()
    return workflow


def eligible(name, story):
    """The eligible tasks of a workflow, loaded now: its parameters are read from the brief as it stands."""
    return [task for task in load(name, story).tasks if task._check_eligibility()]


def lacking(story):
    """What each task that is no reviewer lacks, a line each. `write-rules` is left out: the adoption writes its
    file."""
    lines = []
    for name in WORKFLOWS:
        for task in eligible(name, story):
            if isinstance(task, Reviewer) or task.get_name() == "write-rules":
                continue
            lacks = task.lacks()
            if lacks:
                lines.append(f"{name} {task.identity_key}: {'; '.join(lacks[:3])}")
    return lines


def digests(folder):
    """What stands for each ruled part of the story as it is now."""
    return {"terms": Terms(folder).digest, "against-the-brief": Research(folder).digest,
            "brief": Brief(folder).digest, "headers": headers_digest(folder)}


def changed(folder):
    """The parts whose ruling in `.plan/rulings.yaml` is of another version than the part as it stands now."""
    rulings = Rulings(folder)
    held = rulings.read()
    return [part for part, value in digests(folder).items() if part in held and not rulings.agrees(value, part)]


def write_rulings(folder):
    """The four parts of the story as they stand now, each as agreed. The other parts of the file are kept."""
    rulings = Rulings(folder)
    data = {**rulings.read(), **{part: {"agreed": value} for part, value in digests(folder).items()}}
    rulings.file.write_text(yaml.safe_dump(data, sort_keys=False))


def write_rounds(story):
    """A first passed round for each reviewer with no round. A reviewer one of whose producers lacks something
    gets none, and that producer is printed."""
    for name in WORKFLOWS:
        for task in eligible(name, story):
            if not isinstance(task, Reviewer) or task.review_folder.last_round:
                continue
            broken = [producer.identity_key for producer in reviewed(task) if producer.lacks()]
            if broken:
                print(f"no round for {name} {task.identity_key}: {', '.join(broken)} lacks something")
                continue
            print(f"round: {task.write_review({}, task.get_fingerprints())}")


def main(story):
    folder = CONTENT / story
    if not (folder / "story.yaml").is_file():
        raise SystemExit(f"no story folder content/{story} with a story.yaml")
    lines = lacking(story)
    if lines:
        raise SystemExit("\n".join([f"{story} is not whole, and nothing was written:", *lines]))
    stale = changed(folder)
    if stale:
        raise SystemExit(f"{story} changed after it was agreed, and nothing was written: .plan/rulings.yaml holds "
                         f"another version of {', '.join(stale)}. Agree each in its workflow, then run this again.")
    rules = folder / ".plan" / "rules.md"
    if not rules.exists():
        rules.write_text(RULES)
    write_rulings(folder)
    write_rounds(story)
    decisions = folder / ".plan" / "decisions.md"
    said = decisions.read_text() if decisions.is_file() else ""
    if ADOPTED not in said:
        line = f"- {ADOPTED} {date.today()}: the story as it stands is taken as agreed and reviewed\n"
        decisions.write_text(said + ("" if not said or said.endswith("\n") else "\n") + line)


if __name__ == "__main__":
    if len(sys.argv) != 2:
        raise SystemExit("usage: uv run python -m story.tools.adopt <story>")
    main(sys.argv[1])
