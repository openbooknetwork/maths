"""The three workflows load as Winslow loads them, each with its task graph, on a finished story of content/."""

import sys

import pytest
from winslow import Reviewer, Task
from winslow.conf import settings
from winslow.orchestrator import Orchestrator
from winslow.review.graph import review_graph

from story.disk import CONTENT, ROOT
from story.reviews import reviewer_passed
from story.task import StoryTask

STORY = "comparing-lengths"
WORKFLOWS = {"outline": 7, "plan": 9, "build": 13}
SECTIONS, FAMILY = ("010", "020", "030"), "measure"


def load(name, story, monkeypatch):
    """The workflow of that name for the story, with its tasks, as `winslow show --initialize` builds it."""
    monkeypatch.setattr(sys, "argv", ["winslow", "show", "--workflow", name, "--initialize", "--story", story])
    base, unknown = Orchestrator.parse_args()
    orchestrator = Orchestrator(base, unknown_args=unknown)
    orchestrator.workflow_registry.collect_classes(orchestrator.directory)
    orchestrator._collect_caches()
    kind = orchestrator.workflow_registry[name]
    workflow = kind(orchestrator.orchestrator_config, orchestrator._parse_workflow_args(kind),
                    root_dir=orchestrator.directory)
    workflow.initialize_tasks()
    return workflow


def every_task(monkeypatch):
    return [task for name in WORKFLOWS for task in load(name, STORY, monkeypatch).tasks]


def runs(task):
    """True for a task Winslow does itself."""
    return type(task).run is not Task.run


@pytest.fixture(autouse=True)
def story():
    if not (CONTENT / STORY).is_dir():
        pytest.skip(f"{STORY} is not in content/")


@pytest.mark.parametrize("name", WORKFLOWS)
def test_each_workflow_loads_its_task_graph(name, monkeypatch):
    assert len(load(name, STORY, monkeypatch).tasks) == WORKFLOWS[name]


def test_every_task_has_its_instructions_and_an_agent_of_its_group(monkeypatch):
    for task in every_task(monkeypatch):
        (group,) = task.groups if isinstance(task.groups, (list, tuple)) else (task.groups,)
        assert task.get_agent_name().startswith(group), task
        if not runs(task):
            assert task.instructions and (ROOT / task.instructions).is_file(), task


def test_every_task_that_is_no_reviewer_says_what_its_work_lacks(monkeypatch):
    """`lacks()` of StoryTask gives nothing, so a task that takes it and the check as they are is never asked."""
    for task in every_task(monkeypatch):
        if isinstance(task, Reviewer) or runs(task):
            continue
        kind = type(task)
        assert kind.lacks is not StoryTask.lacks or kind.check is not StoryTask.check, task


def reviewed_by(monkeypatch, name):
    """The task and parameters of each producer a reviewer reviews, by the reviewer's task and parameters."""
    found = review_graph(load(name, STORY, monkeypatch), {"story": STORY})
    producers = {p["key"]: (p["task"], *p["parameters"].values()) for p in found["producers"]}
    return {(r["task"], *r["parameters"].values()): {producers[key] for key in r["reviewed"]}
            for r in found["reviewers"]}


def test_the_reviewers_of_the_plan(monkeypatch):
    plans = {("write-plan", section) for section in SECTIONS}
    assert reviewed_by(monkeypatch, "plan") == {
        **{("check-plan", section): {("write-plan", section)} for section in SECTIONS},
        ("add-fields",): plans,
    }


def test_the_reviewers_of_the_build(monkeypatch):
    engine = ("build-family", FAMILY)
    section = {s: {("write-texts", s), ("fix-plan", s), engine} for s in SECTIONS}
    assert reviewed_by(monkeypatch, "build") == {
        ("verify-family", FAMILY): {engine},
        **{("review-texts", s): section[s] for s in SECTIONS},
        ("audit-story",): set().union(*section.values()),
    }


def test_each_of_the_four_checkers_has_three_rounds(monkeypatch):
    for task in every_task(monkeypatch):
        if isinstance(task, Reviewer) and task.get_name() != "add-fields":
            assert task.max_reviews == 6, task


def test_every_task_of_the_adopted_story_is_complete(monkeypatch):
    reviews = ROOT / settings.REVIEWS_DIR
    if not any(reviews.glob(f"*-{STORY}-*")):
        pytest.skip(f"{settings.REVIEWS_DIR} holds no folder of {STORY}: the story is not adopted on this machine")
    for task in every_task(monkeypatch):
        if not task._check_eligibility():
            continue
        assert not task.lacks(), task
        if isinstance(task, Reviewer):
            assert reviewer_passed(task), task
