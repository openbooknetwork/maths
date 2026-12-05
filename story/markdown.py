"""The parts of a Markdown text, by their headings."""

import re

HEADING = re.compile(r"^(#+)\s+(.*)$")


def part(text, title, level=2):
    """The part of a Markdown text under the heading of that level whose title starts with `title`, backticks
    and case aside, up to the next heading of that level or above. The heading line is included. Empty where
    there is none."""
    lines, inside = [], False
    for line in text.split("\n"):
        head = HEADING.match(line)
        if head and inside and len(head[1]) <= level:
            inside = False
        if head and not inside and len(head[1]) == level:
            inside = head[2].strip().replace("`", "").lower().startswith(title.lower())
        if inside:
            lines.append(line)
    return "\n".join(lines).strip()
