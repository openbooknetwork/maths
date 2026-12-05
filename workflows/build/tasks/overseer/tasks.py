"""The task of the overseer: `!g overseer` selects it. Winslow does its work itself."""

from story import disk
from story.constraints import OUTLINE, PlansAgreed
from story.task import StoryTask


class LinkEngine(StoryTask):
    """The book runs an engine that draws the story: the source in ../hesap, or the installed one where it
    already draws every page."""

    groups = "overseer"
    agent_name = "overseer"
    checkability_constraints = (*OUTLINE, PlansAgreed)

    def is_eligible(self):
        if not self.engine.here:
            self.skip("this machine holds no ../hesap")
        return True

    def check(self):
        return self.engine.linked or not self.engine.problems()

    def run(self):
        lines, ok = disk.run(["npm", "install", "--no-save", "../hesap"])
        self.logger.info("\n".join(lines[-20:]))
