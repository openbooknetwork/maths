"""The rules more than one workflow rests on. Each reads the story's folder through the task that holds it, and
gives its reason with a rejection."""

from winslow import Constraint

from .disk import tally, written
from .plans import headers_digest, plans


class BriefWritten(Constraint):
    def apply(self, task):
        lacks = task.brief.lacks()
        self.reject_if(lacks, f"the brief lacks: {tally(lacks)}")
        return True


class DigestWritten(Constraint):
    def apply(self, task):
        lacks = task.research.lacks(task.brief.sections)
        self.reject_if(lacks, f"the digest lacks: {tally(lacks)}")
        return True


class TermsWritten(Constraint):
    def apply(self, task):
        lacks = task.terms.lacks(task.brief.sections)
        self.reject_if(lacks, f"the terms lack: {tally(lacks)}")
        return True


class TermsAgreed(Constraint):
    def apply(self, task):
        self.reject_if(not task.rulings.agrees(task.terms.digest, "terms"), "the terms as they stand are not agreed")
        return True


class BriefSettled(Constraint):
    def apply(self, task):
        settled = task.rulings.agrees(task.research.digest, "against-the-brief")
        self.reject_if(not settled, "the points against the brief are open")
        return True


class BriefAgreed(Constraint):
    def apply(self, task):
        self.reject_if(not task.rulings.agrees(task.brief.digest, "brief"), "the brief as it stands is not agreed")
        return True


class RulesWritten(Constraint):
    def apply(self, task):
        self.reject_if(not written(task.story / ".plan" / "rules.md"), ".plan/rules.md is not written")
        return True


class EngineDesigned(Constraint):
    def apply(self, task):
        lacks = task.brief.engine_lacks()
        self.reject_if(lacks, f"the brief's Engine part lacks: {tally(lacks)}")
        return True


class PlansAgreed(Constraint):
    def apply(self, task):
        broken = [plan for plan in plans(task.story) if plan.lacks()]
        self.reject_if(broken, f"{len(broken)} plans are not whole")
        agreed = task.rulings.agrees(headers_digest(task.story), "headers")
        self.reject_if(not agreed, "the Headers as they stand are not agreed")
        return True


# What `outline` leaves, in its order. A task of `outline` takes the start of it up to what it waits for.
OUTLINE = (BriefWritten, DigestWritten, TermsWritten, TermsAgreed, BriefSettled, BriefAgreed, RulesWritten)
