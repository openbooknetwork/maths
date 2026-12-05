"""The outline of a story, as a Winslow workflow: its brief, its research digest and its terms, each agreed, and
its standing rules.

From the root of the repository:

    uv run winslow run --mode headless --check --workflow outline --story comparing-lengths
"""

from winslow import ConfigOption, Workflow


class Outline(Workflow):
    story = ConfigOption(identifier=True, help_text="The story's folder name.")
