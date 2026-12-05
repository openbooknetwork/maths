"""The English texts of a section's pages, `pages/<folder>/text/en.md`."""

from winslow import fingerprint

from . import kitap
from .disk import written


class SectionTexts:
    """The texts of one section. It holds no state: every answer is read from the story's folder."""

    def __init__(self, story, plan):
        self.story, self.plan = story, plan

    @property
    def files(self):
        return [self.story / "pages" / folder / "text" / "en.md" for folder in self.plan.pages]

    def lacks(self):
        """A line for each page of the plan whose text is missing or empty."""
        return [f"the page `{file.parent.parent.name}`: no text" for file in self.files if not written(file)]

    def check_lacks(self):
        """A line for each problem the book's check finds on the section's pages."""
        return [f"kitap check: {line}" for line in kitap.check(self.story.name, self.plan.page_ids)]

    def fingerprint(self):
        # Winslow asks a producer for its fingerprint before its gate, and winslow.fingerprint() raises with no path
        files = self.files
        return fingerprint(*files) if files else "no pages"
