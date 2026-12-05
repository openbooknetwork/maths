"""The tasks of the section coordinator in the build, one for each section: a coordinator takes the one whose
`section` is its own."""

from story.constraints import OUTLINE
from story.task import SectionTask
from winslow import Producer


class FixPlan(Producer, SectionTask):
    """The plan of one section as the build sees it: the same files as `write-plan`, with the reviewers of the
    build. The plan is whole when the build starts, so the task asks its coordinator only when a review of the
    build has failures for the plan."""

    groups = "section-coordinator"
    agent_name = "section-coordinator-{section}"
    checkability_constraints = OUTLINE
    what = "the plan"

    def lacks(self):
        return self.plan.lacks()

    def review_fingerprint(self):
        return self.plan.fingerprint()
