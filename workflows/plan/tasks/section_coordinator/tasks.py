"""The tasks of the section coordinator, one for each section: a coordinator takes the one whose `section` is its
own."""

from story.constraints import OUTLINE, EngineDesigned
from story.task import SectionTask
from winslow import Producer


class WritePlan(Producer, SectionTask):
    """The plan of one section is written, with the page file of each page its Contract names. Its reviewers are
    the section's plan checker and the engine architect."""

    groups = "section-coordinator"
    agent_name = "section-coordinator-{section}"
    # named as a string: the architect's file holds both tasks of the architect, and imports this one
    dependencies = "design-engine"
    checkability_constraints = (*OUTLINE, EngineDesigned)
    what = "the plan"

    def lacks(self):
        return self.plan.lacks()

    def review_fingerprint(self):
        return self.plan.fingerprint()
