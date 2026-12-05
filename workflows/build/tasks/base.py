"""What the tasks of the build share: the task of one family of the engine, the task of one section that waits
for the families of its pages, and the name a reviewer's file takes for each producer."""

from story.brief import family_parameters
from story.disk import ROOT
from story.plans import plans
from story.task import SectionTask, StoryTask
from winslow import Parameter


class FamilyTask(StoryTask):
    """A task of one family of the engine. A machine without the engine's repository skips it."""

    class Meta:
        abstract = True

    family = Parameter()

    @classmethod
    def get_parameters(cls, workflow_config):
        return family_parameters(workflow_config)

    def is_eligible(self):
        if not self.engine.here:
            self.skip("this machine holds no ../hesap: the story goes as far as the installed engine draws it")
        return True

    def depends_on(self, task):
        return getattr(task, "family", self.family) == self.family

    def earlier(self):
        """The families the brief names before this one."""
        families = self.brief.families
        return families[:families.index(self.family)]

    def agent_context(self):
        pages = self.engine.pages(self.family)
        used = [plan for plan in plans(self.story) if set(plan.pages) & set(pages)]
        return {"instructions": self.instructions, "family": self.family, "pages": pages,
                "page_ids": [folder[4:] for folder in pages],
                "plans": [str(plan.file.relative_to(ROOT)) for plan in used]}


class BuildSection(SectionTask):
    """A task of one section that waits for the engine: of the families, it depends on those of its pages."""

    class Meta:
        abstract = True

    def depends_on(self, task):
        family = getattr(task, "family", None)
        return super().depends_on(task) and (family is None or family in self.engine.families(self.plan.pages))


def label(producer):
    """What a reviewer's file of a producer is about, as the reviewer's context names it."""
    name = producer.get_name()
    if name == "build-family":
        return f"engine-{producer.family}"
    return {"write-texts": "texts", "fix-plan": "plan"}[name] + f"-{producer.section}"
