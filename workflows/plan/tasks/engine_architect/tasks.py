"""The tasks of the engine architect: `!g engine-architect` selects them. It designs what the story needs from
hesap before the sections are planned, and reads every plan afterwards for what it marks new."""

from story.constraints import OUTLINE, EngineDesigned
from story.reviews import not_passed, review_context
from story.task import StoryTask
from winslow import Reviewer

from ..plan_checker.tasks import CheckPlan
from ..section_coordinator.tasks import WritePlan


class DesignEngine(StoryTask):
    """The brief has its "Engine" part: the scenes, fields and link ids the story needs, and the build order."""

    groups = "engine-architect"
    agent_name = "engine-architect"
    checkability_constraints = OUTLINE
    what = "the brief's Engine part"

    def lacks(self):
        return self.brief.engine_lacks()


class AddFields(Reviewer, StoryTask):
    """Each scene and field a plan marks new stands in the "Engine" part under one name. It reviews every plan, so
    its round records which version of each plan it read, and a plan that changes asks it again."""

    groups = "engine-architect"
    agent_name = "engine-architect"
    dependencies = (WritePlan, CheckPlan)
    checkability_constraints = (*OUTLINE, EngineDesigned)

    def can_check(self):
        waits = not_passed(self, "check-plan")
        self.block_if(waits, f"waits for {len(waits)} plan checks to pass")
        return True

    def agent_context(self):
        return {**super().agent_context(), **review_context(self, lambda p: f"plan-{p.section}")}
