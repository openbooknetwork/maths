"""The task of the overseer: `!g overseer` selects it. The Headers of the plans are read across the sections and
agreed, and `.plan/rulings.yaml` keeps the agreement."""

from story.constraints import OUTLINE, EngineDesigned
from story.plans import headers_digest
from story.reviews import not_passed
from story.task import StoryTask

from ..engine_architect.tasks import AddFields
from ..plan_checker.tasks import CheckPlan


class AgreeHeaders(StoryTask):
    """The Headers as they stand are agreed. A change of a plan's Header afterwards asks for the agreement
    again."""

    groups = "overseer"
    agent_name = "overseer"
    dependencies = (AddFields, CheckPlan)
    checkability_constraints = (*OUTLINE, EngineDesigned)

    def can_check(self):
        waits = not_passed(self, "check-plan") + not_passed(self, "add-fields")
        self.block_if(waits, f"waits for {len(waits)} reviews of the plans to pass")
        return True

    def check(self):
        value = headers_digest(self.story)
        if not self.rulings.agrees(value, "headers"):
            self.require_action("the Headers as they stand are not agreed in .plan/rulings.yaml",
                                context={"agree": value, "instructions": self.instructions})
        return True
