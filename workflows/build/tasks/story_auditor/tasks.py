"""The task of the story auditor: `!g story-auditor` selects it."""

from story import kitap
from story.constraints import OUTLINE, PlansAgreed
from story.reviews import not_passed, review_context
from story.task import StoryTask
from winslow import Reviewer

from ..base import label
from ..engine_author.tasks import BuildFamily
from ..section_coordinator.tasks import FixPlan
from ..section_reviewer.tasks import ReviewTexts
from ..section_writer.tasks import WriteTexts


class AuditStory(Reviewer, StoryTask):
    """The finished story is audited as its reader meets it. It reviews every section's texts and plan and every
    family, once each section is reviewed and the story checks ok."""

    groups = "story-auditor"
    agent_name = "story-auditor"
    max_reviews = 6
    dependencies = (WriteTexts, FixPlan, BuildFamily, ReviewTexts, "verify-family")
    checkability_constraints = (*OUTLINE, PlansAgreed)

    def can_check(self):
        waits = not_passed(self, "review-texts") + not_passed(self, "verify-family")
        self.block_if(waits, f"waits for {len(waits)} reviews of the sections and the engine to pass")
        self.block_if(kitap.check(self.story.name), "the story does not check ok")
        return True

    def agent_context(self):
        return {**super().agent_context(), **review_context(self, label)}
