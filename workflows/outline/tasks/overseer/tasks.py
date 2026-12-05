"""The tasks of the overseer: `!g overseer` selects them. They are the brief, the points where the outline waits
for a ruling, and the story's rules. A person gives a ruling, or the agent that stands in for one, and
`.plan/rulings.yaml` keeps it as the digest of what was agreed.
"""

from story.constraints import OUTLINE
from story.disk import written
from story.task import StoryTask

from ..researcher.tasks import WriteDigest
from ..terms.tasks import DecideTerms


class WriteBrief(StoryTask):
    """The brief is written: `.plan/brief.md` says what the story teaches and lists its sections, and the story
    has its `story.yaml`."""

    groups = "overseer"
    agent_name = "overseer"
    what = "the brief"

    def lacks(self):
        return self.brief.lacks()


class AgreeTerms(StoryTask):
    """The terms as they stand are agreed. A change of terms.md afterwards asks for the agreement again."""

    groups = "overseer"
    agent_name = "overseer"
    dependencies = DecideTerms
    checkability_constraints = OUTLINE[:3]

    def check(self):
        value = self.terms.digest
        if not self.rulings.agrees(value, "terms"):
            self.require_action("the terms as they stand are not agreed in .plan/rulings.yaml",
                                context={"agree": value, "instructions": self.instructions})
        return True


class SettleBrief(StoryTask):
    """Each point of the digest against the brief is settled, and each unread address a section rests on. A change
    of those two parts of research.md afterwards asks for the ruling again."""

    groups = "overseer"
    agent_name = "overseer"
    dependencies = (WriteDigest, AgreeTerms)
    checkability_constraints = OUTLINE[:4]

    def check(self):
        value = self.research.digest
        if not self.rulings.agrees(value, "against-the-brief"):
            self.require_action("the points against the brief as they stand are not settled in .plan/rulings.yaml",
                                context={"agree": value, "instructions": self.instructions})
        return True


class AgreeBrief(StoryTask):
    """The brief as it stands is agreed. A change of the brief afterwards asks for the agreement again, a change
    of its "Engine" part aside."""

    groups = "overseer"
    agent_name = "overseer"
    dependencies = SettleBrief
    checkability_constraints = OUTLINE[:5]

    def check(self):
        value = self.brief.digest
        if not self.rulings.agrees(value, "brief"):
            self.require_action("the brief as it stands is not agreed in .plan/rulings.yaml",
                                context={"agree": value, "instructions": self.instructions})
        return True


class WriteRules(StoryTask):
    """The standing rules of the story are written in `.plan/rules.md`."""

    groups = "overseer"
    agent_name = "overseer"
    dependencies = AgreeBrief
    checkability_constraints = OUTLINE[:6]
    what = "the rules"

    def lacks(self):
        return [] if written(self.story / ".plan" / "rules.md") else [".plan/rules.md is not written"]
