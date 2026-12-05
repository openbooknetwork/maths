"""The rulings of a story, `.plan/rulings.yaml`: what a person agreed, each as the digest of the part as it stood.
A person writes them, or the agent that stands in for one.

    terms:
      agreed: 3f9a1c...       # Terms.digest when the terms were agreed
    against-the-brief:
      agreed: 7c1e02...       # Research.digest when every point was settled
    brief:
      agreed: a81b44...       # Brief.digest when the brief was agreed
    headers:
      agreed: 0d52e7...       # headers_digest when the Headers were agreed
"""

from .disk import load


class Rulings:
    """The rulings of one story. It holds no state: every answer is read from the story's folder."""

    def __init__(self, story):
        self.file = story / ".plan" / "rulings.yaml"

    def read(self):
        """The file as a mapping: an empty one where it is missing or is no mapping."""
        return load(self.file)

    def agrees(self, value, part="brief"):
        """True when a part of the story as it is now is the one that was agreed. `value` is what stands for the
        part as it is now."""
        agreed = self.read().get(part)
        return bool(value) and isinstance(agreed, dict) and agreed.get("agreed") == value
