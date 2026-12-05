"""The tasks of the section reviewer, one for each section: a reviewer takes the one whose `section` is its
own."""

from story.constraints import OUTLINE, PlansAgreed
from story.reviews import not_passed, review_context
from winslow import Reviewer

from ..base import BuildSection, label
from ..engine_author.tasks import BuildFamily
from ..section_coordinator.tasks import FixPlan
from ..section_writer.tasks import WriteTexts


class ReviewTexts(Reviewer, BuildSection):
    """The texts of one section are reviewed beside its figures and its plan. It reviews the section's texts and
    plan, and the families its pages show: a fault of the plan or of the figure is a failure for that producer."""

    groups = "section-reviewer"
    agent_name = "section-reviewer-{section}"
    max_reviews = 6
    # "verify-family" as a string: the verifier's file imports the author's, as this one does
    dependencies = (WriteTexts, FixPlan, BuildFamily, "verify-family")
    checkability_constraints = (*OUTLINE, PlansAgreed)

    def can_check(self):
        waits = not_passed(self, "verify-family")
        self.block_if(waits, f"waits for {len(waits)} families of the engine to be verified")
        return True

    def agent_context(self):
        return {**super().agent_context(), **review_context(self, label)}
