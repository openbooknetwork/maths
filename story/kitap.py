"""The book's own check, `kitap check`, as the tasks read it."""

import re

from .disk import run

# The lines of a failed check that are no problem: what waits for a translation, a note, a count of pages.
ASIDE = re.compile(r"^(?:waiting:|\w+: note:|[a-z]{2}: \d+ pages without)")


def problems(lines):
    """The problems among the lines a failed `kitap check` prints. Its last line is the count."""
    return [line for line in lines[:-1] if not ASIDE.match(line)]


def check(story, page_ids=()):
    """The problems `./node_modules/.bin/kitap check <story> [page ids]` prints: none where it ends well."""
    lines, ok = run(["./node_modules/.bin/kitap", "check", story, *page_ids])
    # a check that ends on an error prints that one line and no count: the line is then the problem
    return [] if ok else problems(lines) or lines[-1:]
