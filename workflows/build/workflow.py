"""The build of a story, as a Winslow workflow: the engine linked, each family built and verified, then each
section's texts written and reviewed, and the whole story audited.

From the root of the repository:

    uv run winslow run --mode headless --check --workflow build --story comparing-lengths
"""

from winslow import ConfigOption, Workflow


class Build(Workflow):
    story = ConfigOption(identifier=True, help_text="The story's folder name.")
