"""The terms of a story, `.plan/terms.md`, as the terms agent decides them."""

import hashlib

from .markdown import part
from .research import section_lacks


class Terms:
    """The terms of one story. It holds no state: every answer is read from the story's folder."""

    def __init__(self, story):
        self.file = story / ".plan" / "terms.md"

    def lacks(self, sections):
        """What the terms file lacks, a line each: nothing where it is whole."""
        if not self.file.is_file():
            return ["the file .plan/terms.md"]
        text = self.file.read_text()
        return section_lacks(text, sections) + ([] if part(text, "Rules") else ["## Rules"])

    @property
    def digest(self):
        """What stands for the terms as they were agreed: the whole file."""
        return hashlib.sha256(self.file.read_bytes()).hexdigest() if self.file.is_file() else None
