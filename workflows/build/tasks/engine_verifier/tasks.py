"""The tasks of the engine verifier, one for each family: a verifier takes the one whose `family` is its own."""

from story.constraints import OUTLINE, PlansAgreed
from story.reviews import review_context
from winslow import Reviewer

from ..base import FamilyTask
from ..engine_author.tasks import BuildFamily


class VerifyFamily(Reviewer, FamilyTask):
    """The change of one family in hesap is verified. It is the reviewer of a review cycle: Winslow asks it for a
    round once the family is built, and for a new one each time the family or the kit changes."""

    groups = "engine-verifier"
    agent_name = "engine-verifier-{family}"
    max_reviews = 6
    dependencies = BuildFamily
    checkability_constraints = (*OUTLINE, PlansAgreed)

    def agent_context(self):
        return {**super().agent_context(), **review_context(self, lambda p: "engine")}
