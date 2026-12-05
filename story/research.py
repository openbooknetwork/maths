"""The digest of a story's research, `.plan/research.md`, as the researcher writes it."""

import hashlib
import re

from .markdown import part

RULED = ("Against the brief", "Unread")


def section_lacks(text, sections):
    """The sections with no part `## <number> <id>` in a text, each as that heading."""
    return [f"## {number} {name}" for number, name in sections
            if not re.search(rf"^## {number} {re.escape(name)}\s*$", text, re.M)]


class Research:
    """The digest of one story. It holds no state: every answer is read from the story's folder."""

    def __init__(self, story):
        self.file = story / ".plan" / "research.md"

    @property
    def text(self):
        return self.file.read_text() if self.file.is_file() else ""

    def lacks(self, sections):
        """What the digest lacks, a line each: nothing where it is whole."""
        if not self.file.is_file():
            return ["the file .plan/research.md"]
        text = self.text
        return section_lacks(text, sections) + [f"## {title}" for title in RULED if not part(text, title)]

    @property
    def digest(self):
        """What stands for the points the overseer settles: the parts "Against the brief" and "Unread"."""
        if not self.file.is_file():
            return None
        text = self.text
        return hashlib.sha256("\0".join(part(text, title) for title in RULED).encode()).hexdigest()
