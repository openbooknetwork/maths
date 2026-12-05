"""The plan of a story, as a Winslow workflow: the engine's design, each section's plan with its check, and the
Headers agreed across the sections.

From the root of the repository:

    uv run winslow run --mode headless --check --workflow plan --story comparing-lengths
"""

from winslow import ConfigOption, Workflow


class Plan(Workflow):
    story = ConfigOption(identifier=True, help_text="The story's folder name.")
