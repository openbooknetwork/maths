"""The task every workflow's tasks start from, and the task of one section."""

import inspect
from functools import cached_property
from pathlib import Path

from winslow import Parameter, Producer, Task
from winslow.exceptions import MisconfigurationError, signal_context

from .brief import Brief, section_parameters
from .disk import CONTENT, ROOT, first
from .engine import Engine
from .plans import SectionPlan
from .research import Research
from .reviews import producer_reviews, size
from .rulings import Rulings
from .terms import Terms


def fits(context):
    """True for a context Winslow takes with a signal: JSON data within SIGNAL_CONTEXT_SIZE_BYTES. It raises an
    error of the task for any other, which no agent can answer."""
    try:
        signal_context(context)
    except MisconfigurationError:
        return False
    return True


def within_limit(own, context):
    """The task's own keys under the keys of a signal, cut where the two do not fit a signal together: the task's
    longest keys go, one by one. `context_error` says what was left out. The signal's own keys are never cut."""
    if fits({**own, **context}):
        return {**own, **context}
    own, left = dict(own), []

    def cut():
        said = {"context_error": f"too long for a signal, left out: {', '.join(left)}"} if left else {}
        return {**own, **said, **context}

    while own and not fits(cut()):
        longest = max(own, key=lambda key: size(own[key]))
        del own[longest]
        left.append(f"`{longest}`")
    return cut()


class StoryTask(Task):
    class Meta:
        abstract = True

    # What the task makes, for the message of its check: "the brief".
    what = "the work"

    @property
    def story(self):
        """The story's folder."""
        return CONTENT / self.workflow_config.story

    @property
    def brief(self):
        """The story's brief. It keeps nothing: each answer is read from the disk."""
        return Brief(self.story)

    @property
    def research(self):
        """The story's digest, read from the disk in the same way."""
        return Research(self.story)

    @property
    def terms(self):
        """The story's terms, read from the disk in the same way."""
        return Terms(self.story)

    @property
    def rulings(self):
        """The story's rulings, read from the disk in the same way."""
        return Rulings(self.story)

    @property
    def engine(self):
        """The engine as the story uses it, read from the disk in the same way."""
        return Engine(self.story)

    def lacks(self):
        """What the work lacks, a line each: nothing where it is done. It reads the disk and signals nothing."""
        return []

    def agent_context(self):
        """What every signal of the task names in its context, beside the signal's own keys: the instructions and the
        files its agent works on. A Producer or Reviewer signals before the task's own check, so its signals carry
        this too."""
        return {"instructions": self.instructions}

    def check(self):
        # Winslow calls this on a reviewer too, after its rounds pass: there lacks() gives nothing
        lacks = self.lacks()
        if lacks:
            message = lacks[0] if len(lacks) == 1 else f"{len(lacks)} things are lacking in {self.what}"
            self.require_action(message, context={"lacks": first(lacks)})
        return True

    def with_agent_context(self, context):
        """The context of a signal, with the task's own keys under it. A context that cannot be read is said in
        `context_error`, so a broken file never hides the status."""
        try:
            own = self.agent_context()
            # a producer that leaves its work as it is sets `actioned` in a reviewer's last file
            reviews = producer_reviews(self) if isinstance(self, Producer) else {}
            own = {**own, **({"reviews": reviews} if reviews else {})}
        except Exception as error:  # noqa: BLE001 - any fault of a file the context reads
            own = {"context_error": f"{type(error).__name__}: {error}"}
        return within_limit(own, context or {})

    # Winslow keeps an override of the signals legal, and its _if forms and the review mixins call these.
    def block(self, msg, context=None):
        super().block(msg, context=self.with_agent_context(context))

    def fail(self, msg, context=None):
        super().fail(msg, context=self.with_agent_context(context))

    def require_action(self, msg, context=None):
        super().require_action(msg, context=self.with_agent_context(context))

    @cached_property
    def instructions(self):
        """The file that says how to do the work of the task, from the repository's root: the markdown file beside
        the task's source that has the task's name, `write_brief.md` for `write-brief`. Nothing where the task
        has none. A signal that asks for the work names it in its context."""
        file = Path(inspect.getsourcefile(type(self))).with_name(f"{self.get_name().replace('-', '_')}.md")
        return str(file.relative_to(ROOT)) if file.is_file() else None


class SectionTask(StoryTask):
    """A task of one section: `plan` and `build` both have them."""

    class Meta:
        abstract = True

    section = Parameter()

    @classmethod
    def get_parameters(cls, workflow_config):
        return section_parameters(workflow_config)

    def depends_on(self, task):
        # a task of the whole story is depended on by every section, a task of a section by its own alone
        return getattr(task, "section", self.section) == self.section

    @property
    def plan(self):
        """The section's plan, read from the disk on each call."""
        return SectionPlan(self.story, self.section, dict(self.brief.sections).get(self.section))

    def agent_context(self):
        plan = self.plan
        return {"instructions": self.instructions, "section": self.section,
                "plan": str(plan.file.relative_to(ROOT)), "pages": plan.pages, "page_ids": plan.page_ids}
