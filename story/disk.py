"""What the tasks read from the disk, and the commands they run."""

import re
import subprocess
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parents[1]
CONTENT = ROOT / "content"
# The engine's repository, beside this one on a machine that builds the engine.
HESAP = ROOT.parent / "hesap"


def written(file):
    """True when the file exists and holds more than white space."""
    return file.is_file() and bool(file.read_text().strip())


def load(file):
    """A YAML file as a mapping: an empty one where it is missing, is no YAML or is no mapping."""
    text = file.read_text() if file.is_file() else None
    try:
        data = yaml.safe_load(text) if text is not None else None
    except yaml.YAMLError:
        data = None
    return data if isinstance(data, dict) else {}


def tally(lacks, *rules, unit="times"):
    """What is lacking in a line: each kind of gap once, with how many have it. Each rule is a pattern and what
    takes its place, applied in order, so that two lacks of one kind read alike."""
    kinds = {}
    for lack in lacks:
        for pattern, to in rules:
            lack = re.sub(pattern, to, lack)
        kinds[lack] = kinds.get(lack, 0) + 1
    return "; ".join(kind if count == 1 else f"{kind} ({count} {unit})" for kind, count in kinds.items())


def first(lacks, count=40):
    """The first lacks of a list, and how many more there are."""
    more = len(lacks) - count
    return lacks[:count] + ([f"and {more} more"] if more > 0 else [])


def run(command, cwd=ROOT, timeout=900):
    """What a command prints, and whether it ended well. A command that cannot run says so."""
    try:
        done = subprocess.run(command, cwd=cwd, capture_output=True, text=True, timeout=timeout)
    except subprocess.TimeoutExpired:
        return [f"{command[0]} did not end within {timeout // 60} minutes"], False
    except FileNotFoundError:
        return [f"{command[0]} cannot be found"], False
    return (done.stdout + done.stderr).strip().splitlines(), done.returncode == 0
