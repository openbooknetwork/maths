"""The task of the terms agent: `!g terms` selects it."""

from story.constraints import OUTLINE
from story.task import StoryTask

from ..researcher.tasks import WriteDigest


class DecideTerms(StoryTask):
    """The story's terms are decided: `.plan/terms.md` gives each section its terms, and the rules that tell two
    words apart."""

    groups = "terms"
    agent_name = "terms"
    dependencies = WriteDigest
    checkability_constraints = OUTLINE[:2]
    what = "the terms file"

    def lacks(self):
        return self.terms.lacks(self.brief.sections)
