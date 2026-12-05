"""The tasks of the plan checker, one for each section: a checker takes the one whose `section` is its own."""

from story.constraints import OUTLINE, EngineDesigned
from story.reviews import review_context
from story.task import SectionTask
from winslow import Reviewer

from ..section_coordinator.tasks import WritePlan


class CheckPlan(Reviewer, SectionTask):
    """The plan of one section is checked before anything is built from it. It is the reviewer of a review cycle:
    Winslow asks it for a round once the plan is whole, and for a new one each time the plan changes."""

    groups = "plan-checker"
    agent_name = "plan-checker-{section}"
    max_reviews = 6
    dependencies = WritePlan
    checkability_constraints = (*OUTLINE, EngineDesigned)

    def agent_context(self):
        return {**super().agent_context(), **review_context(self, lambda p: "plan")}
