"""The brief of a story, `.plan/brief.md`: what the story teaches and its sections, then the part "Engine" the
engine architect adds, with the scenes and fields the story needs from each family of hesap."""

import hashlib
import re

from .disk import CONTENT
from .markdown import part

SECTION = re.compile(r"^### (\d{3}) `([a-z0-9]+(?:-[a-z0-9]+)*)`", re.M)   # ### 010 `side-by-side` Side by side
FAMILY = re.compile(r"^### ([a-z][a-z0-9-]*)/[a-z0-9-]+", re.M)            # ### measure/line-up (`new`)
ENGINE = re.compile(r"^## Engine", re.M)
BUILD_ORDER = re.compile(r"^### Build order", re.M)


class Brief:
    """The brief of one story. It holds no state: every answer is read from the story's folder."""

    def __init__(self, story):
        self.story = story
        self.file = story / ".plan" / "brief.md"

    @property
    def text(self):
        return self.file.read_text() if self.file.is_file() else ""

    def _parts(self):
        """The text before the line that starts `## Engine`, and the text from that line on."""
        text = self.text
        found = ENGINE.search(text)
        return (text[:found.start()], text[found.start():]) if found else (text, "")

    @property
    def story_part(self):
        """What the user agrees: the brief without its "Engine" part."""
        return self._parts()[0]

    @property
    def engine_part(self):
        """The "Engine" part, empty where the brief has none yet."""
        return self._parts()[1]

    @property
    def sections(self):
        """The sections the brief tells, each as (number, id), in the brief's order."""
        return SECTION.findall(part(self.story_part, "Sections"))

    @property
    def numbers(self):
        return [number for number, _ in self.sections]

    @property
    def families(self):
        """The families of hesap the "Engine" part names, each once, in the order it first names them."""
        return list(dict.fromkeys(FAMILY.findall(self.engine_part)))

    @property
    def digest(self):
        """What stands for the brief as the user agrees it. The architect writes the "Engine" part after the
        agreement, so that part is left out."""
        return hashlib.sha256(self.story_part.encode()).hexdigest() if self.file.is_file() else None

    def lacks(self):
        """What the brief lacks, a line each: nothing where it is whole."""
        lacks = []
        if not self.file.is_file():
            lacks.append("the file .plan/brief.md")
        if not (self.story / "story.yaml").is_file():
            lacks.append(f"content/{self.story.name}/story.yaml")
        numbers = self.numbers
        if not numbers:
            lacks.append("a section heading under Sections, as ### 010 `side-by-side` Side by side")
        elif numbers != sorted(set(numbers)):
            lacks.append("section numbers that rise")
        return lacks

    def engine_lacks(self):
        """What the "Engine" part lacks, a line each: nothing where it is whole."""
        engine = self.engine_part
        if not engine:
            return ["the part ## Engine"]
        lacks = []
        if not self.families:
            lacks.append("a scene heading under Engine, as ### measure/line-up")
        if not BUILD_ORDER.search(engine):
            lacks.append("### Build order under Engine")
        return lacks


def section_parameters(workflow_config):
    """One set of parameters for each section of the story's brief."""
    return [{"section": number} for number in Brief(CONTENT / workflow_config.story).numbers]


def family_parameters(workflow_config):
    """One set of parameters for each family of the story's "Engine" part."""
    return [{"family": family} for family in Brief(CONTENT / workflow_config.story).families]
