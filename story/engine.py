"""What a story needs from hesap, the engine that draws its figures: the families its pages show, whether the
book runs the engine's source, and whether the engine draws each page as its page file asks."""

from winslow import fingerprint

from . import kitap
from .disk import HESAP, ROOT, load, run

INSTALLED = ROOT / "node_modules" / "@openbooknetwork" / "hesap"


class Engine:
    """The engine as one story uses it. It holds no state: every answer is read from the disk."""

    def __init__(self, story):
        self.story = story

    @property
    def here(self):
        """True on a machine that holds the engine's repository."""
        return HESAP.is_dir()

    @property
    def linked(self):
        """True when the book runs the engine's source in place of the installed release."""
        return INSTALLED.resolve() == HESAP.resolve()

    def family_of(self, folder):
        """The family of a page's scene: the text before `/` in `hesap.scene` of its page file."""
        hesap = load(self.story / "pages" / folder / "page.yaml").get("hesap")
        scene = hesap.get("scene") if isinstance(hesap, dict) else None
        # a scene named by its family alone, `line`, is of that family
        return scene.split("/")[0] if isinstance(scene, str) else None

    def pages(self, family):
        """The page folders of the story whose scene is of the family."""
        pages = self.story / "pages"
        folders = sorted(folder.name for folder in pages.iterdir()) if pages.is_dir() else []
        return [folder for folder in folders if self.family_of(folder) == family]

    def families(self, folders):
        """The families of some page folders, each once."""
        return list(dict.fromkeys(family for family in map(self.family_of, folders) if family))

    def problems(self, page_ids=()):
        """The problems of the book's check that are the engine's or a page file's. A line that starts `text:`
        is the writer's."""
        return [line for line in kitap.check(self.story.name, page_ids) if not line.startswith("text:")]

    def tests(self):
        """What the engine's tests print, and whether they pass."""
        return run(["npm", "test"], cwd=HESAP)

    def fingerprint(self, family):
        """What stands for a family as its verifier reads it: its source, the kit, and the tests of both."""
        if not self.here:
            return "no engine"
        tests = HESAP / "test"
        return fingerprint(HESAP / "src" / "families" / family, HESAP / "src" / "kit",
                           *sorted(tests.glob(f"{family}-*.test.mjs")), *sorted(tests.glob("kit-*.test.mjs")))
