"""The task of the researcher: `!g researcher` selects it."""

from story.constraints import OUTLINE
from story.task import StoryTask


class WriteDigest(StoryTask):
    """The research digest is written: `.plan/research.md` says how schools teach each section of the brief, and
    lists each point against the brief and each address that was not read."""

    groups = "researcher"
    agent_name = "researcher"
    # named as a string: the overseer's file imports this one through the terms' file
    dependencies = "write-brief"
    checkability_constraints = OUTLINE[:1]
    what = "the digest"

    def lacks(self):
        return self.research.lacks(self.brief.sections)
