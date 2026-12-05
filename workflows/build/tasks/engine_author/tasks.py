"""The tasks of the engine author, one for each family. One agent works them all, a family at a time: each
family's check runs every test of ../hesap, and one agent name keeps a second author out of that repository."""

from story.constraints import OUTLINE, PlansAgreed
from story.reviews import not_passed
from winslow import Producer

from ..base import FamilyTask
from ..overseer.tasks import LinkEngine


class BuildFamily(Producer, FamilyTask):
    """What the story needs from one family of hesap is built: the engine draws each page of the family as its
    page file asks, and the engine's tests pass. Its reviewers are the family's verifier, the reviewers of the
    sections that show the family, and the story auditor."""

    groups = "engine-author"
    agent_name = "engine-author"
    dependencies = (LinkEngine, "verify-family")
    checkability_constraints = (*OUTLINE, PlansAgreed)
    what = "the engine"

    def depends_on(self, task):
        # its own verifier depends on it, so that one is left out: with it the graph has a circle
        return task.family in self.earlier() if task.get_name() == "verify-family" else True

    def can_check(self):
        unlinked = not self.engine.linked and self.engine.problems()
        self.block_if(unlinked, "the book does not run the engine's source")
        # the families are built one after the other: two authors in the kit would wake each other's verifier
        waits = not_passed(self, "verify-family")
        self.block_if(waits, f"waits for the family {waits[0].family if waits else ''} to be verified")
        return True

    def lacks(self):
        found = self.engine.problems([folder[4:] for folder in self.engine.pages(self.family)])
        if found:
            return found
        lines, ok = self.engine.tests()
        return [] if ok else lines[-20:]

    def review_fingerprint(self):
        return self.engine.fingerprint(self.family)
