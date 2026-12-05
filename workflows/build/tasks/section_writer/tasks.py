"""The tasks of the section writer, one for each section: a writer takes the one whose `section` is its own."""

from story.constraints import OUTLINE, PlansAgreed
from story.reviews import not_passed
from story.texts import SectionTexts
from winslow import Producer

from ..base import BuildSection
from ..section_coordinator.tasks import FixPlan


class WriteTexts(Producer, BuildSection):
    """The texts of one section are written: one for each page of its plan, and the book's check passes on them.
    A writer starts once the engine draws the section's figures. Its reviewers are the section reviewer and the
    story auditor."""

    groups = "section-writer"
    agent_name = "section-writer-{section}"
    dependencies = (FixPlan, "verify-family")
    checkability_constraints = (*OUTLINE, PlansAgreed)
    what = "the texts"

    @property
    def texts(self):
        """The section's texts, read from the disk on each call."""
        return SectionTexts(self.story, self.plan)

    def can_check(self):
        # A text names the figure in the engine's own words, so the figure stands first.
        found = self.engine.problems(self.plan.page_ids)
        self.block_if(found, f"the engine does not draw {len(found)} pages of the section as their page files ask")
        waits = not_passed(self, "verify-family")
        self.block_if(waits, f"waits for {len(waits)} families of the engine to be verified")
        return True

    def lacks(self):
        # The book's check runs once every text is there: before that it reports only what is missing.
        return self.texts.lacks() or self.texts.check_lacks()

    def review_fingerprint(self):
        return self.texts.fingerprint()
