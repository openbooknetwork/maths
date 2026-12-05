"""The plan of a section, `.plan/<number>-<section id>.md`, with the page files its Contract names."""

import hashlib
import re

from winslow import fingerprint

from .brief import Brief
from .markdown import part

# A page is named in the Contract by its folder, in backticks: `110-will-the-sofa-go-through-the-doorway`.
PAGE = re.compile(r"`(\d{3}-[a-z0-9]+(?:-[a-z0-9]+)*)`")
PARTS = ("Header", "Content", "Interactivity", "Challenge", "Contract", "Sources")


class SectionPlan:
    """The plan of one section. It holds no state: every answer is read from the story's folder."""

    def __init__(self, story, number, id):
        self.story, self.number, self.id = story, number, id
        self.file = story / ".plan" / f"{number}-{id}.md"

    @property
    def text(self):
        return self.file.read_text() if self.file.is_file() else ""

    @property
    def pages(self):
        """The page folders the Contract names, in order, each once. A plan's own file name is no page."""
        plans = {file.stem for file in self.file.parent.glob("[0-9][0-9][0-9]-*.md")}
        named = dict.fromkeys(PAGE.findall(part(self.text, "Contract")))
        return [folder for folder in named if folder not in plans]

    @property
    def page_ids(self):
        """Each page folder without its number, as `kitap check` and `scripts/shots.mjs` take it."""
        return [folder[4:] for folder in self.pages]

    @property
    def header(self):
        return part(self.text, "Header")

    def page_file(self, folder):
        return self.story / "pages" / folder / "page.yaml"

    def lacks(self):
        """What the plan lacks, a line each: nothing where it is whole."""
        if not self.file.is_file():
            return [f"the file .plan/{self.file.name}"]
        text, pages = self.text, self.pages
        lacks = [f"## {title} in {self.file.name}" for title in PARTS if not part(text, title)]
        if not pages:
            lacks.append(f"a page folder named in the Contract of {self.file.name}")
        return lacks + [f"pages/{folder}/page.yaml" for folder in pages if not self.page_file(folder).is_file()]

    def fingerprint(self):
        """What stands for the plan as its reviewers read it: the plan file and each page file it names."""
        return fingerprint(self.file, *(self.page_file(folder) for folder in self.pages))


def plans(story):
    """The plan of each section of the story's brief, in the brief's order."""
    return [SectionPlan(story, number, id) for number, id in Brief(story).sections]


def headers_digest(story):
    """What stands for the Headers as the user agrees them: None where a plan is missing."""
    found = plans(story)
    if not found or any(not plan.file.is_file() for plan in found):
        return None
    return hashlib.sha256("\0".join(plan.header for plan in found).encode()).hexdigest()
