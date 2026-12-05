"""The classes that read a story's folder, on the stories of content/ and on made-up folders."""

import pytest

from story import kitap
from story.brief import Brief
from story.disk import CONTENT
from story.markdown import part
from story.plans import SectionPlan, headers_digest, plans
from story.research import Research
from story.rulings import Rulings
from story.terms import Terms
from story.tools import adopt

LENGTHS, HALVES = CONTENT / "comparing-lengths", CONTENT / "halves-and-quarters"

BRIEF = """# A story

## Strategy

Count in tens.

## Sections

### 010 `first-part` The first part

One.

### 020 `second` The second

Two.

## Engine

### counters/add (`new`)

### line/line

### counters/bar

### Build order

1. counters/add
"""

PLAN = """# The first part

## Header

Teaches one thing.

## Content

## Interactivity

## Challenge

## Contract

Follows `020-second`.

### `110-one-thing`

### `710-try-it`

Uses the figure of `110-one-thing`.

## Sources
"""


def made(tmp_path, brief=BRIEF):
    """A made-up story folder with a brief."""
    story = tmp_path / "a-story"
    (story / ".plan").mkdir(parents=True)
    (story / ".plan" / "brief.md").write_text(brief)
    (story / "story.yaml").write_text("title: A story\ndraft: true\n")
    return story


def test_part_takes_a_heading_up_to_the_next_of_its_level():
    text = "# T\n\n## One\n\na\n\n### Deep\n\nb\n\n## `two` more\n\nc\n"
    assert part(text, "One") == "## One\n\na\n\n### Deep\n\nb"
    assert part(text, "two") == "## `two` more\n\nc"
    assert part(text, "Deep", level=3) == "### Deep\n\nb"
    assert part(text, "Three") == ""


def test_the_sections_and_families_of_two_stories():
    lengths, halves = Brief(LENGTHS), Brief(HALVES)
    assert lengths.sections == [("010", "side-by-side"), ("020", "third-object"), ("030", "units")]
    assert lengths.families == ["measure"]
    assert len(halves.sections) == 5 and halves.families == ["parts", "counters"]


def test_the_families_stand_once_in_the_order_first_named(tmp_path):
    brief = Brief(made(tmp_path))
    assert brief.numbers == ["010", "020"] and brief.families == ["counters", "line"]


def test_the_brief_digest_leaves_the_engine_part_out(tmp_path):
    story = made(tmp_path)
    before = Brief(story).digest
    (story / ".plan" / "brief.md").write_text(BRIEF.replace("### line/line", "### line/square"))
    assert Brief(story).digest == before
    (story / ".plan" / "brief.md").write_text(BRIEF.replace("One.", "One thing."))
    assert Brief(story).digest != before
    assert Brief(tmp_path / "none").digest is None


def test_what_a_brief_lacks(tmp_path):
    assert Brief(made(tmp_path)).lacks() == []
    none = Brief(tmp_path / "none")
    assert len(none.lacks()) == 3 and "brief.md" in none.lacks()[0] and "story.yaml" in none.lacks()[1]
    falling = Brief(made(tmp_path / "falling", BRIEF.replace("### 020", "### 005")))
    assert falling.lacks() == ["section numbers that rise"]


def test_what_the_engine_part_lacks(tmp_path):
    assert Brief(made(tmp_path)).engine_lacks() == []
    assert Brief(made(tmp_path / "b", BRIEF.split("## Engine")[0])).engine_lacks() == ["the part ## Engine"]
    bare = Brief(made(tmp_path / "c", BRIEF.split("### counters/add")[0]))
    assert len(bare.engine_lacks()) == 2 and "Build order" in bare.engine_lacks()[1]


def test_what_the_digest_and_the_terms_lack(tmp_path):
    story = made(tmp_path)
    sections = Brief(story).sections
    research, terms = Research(story), Terms(story)
    assert research.lacks(sections) == ["the file .plan/research.md"]
    assert terms.lacks(sections) == ["the file .plan/terms.md"]
    research.file.write_text("# R\n\n## 010 first-part\n\n## 020 second-to-none\n\n## Unread\n\n- x\n")
    assert research.lacks(sections) == ["## 020 second", "## Against the brief"]
    terms.file.write_text("# T\n\n## 010 first-part\n\n## 020 second\n")
    assert terms.lacks(sections) == ["## Rules"]
    terms.file.write_text("# T\n\n## 010 first-part\n\n## 020 second\n\n## Rules\n\n- one\n")
    assert terms.lacks(sections) == []


def test_the_research_digest_reads_the_two_ruled_parts_alone(tmp_path):
    story = made(tmp_path)
    research = Research(story)
    text = "# R\n\n## 010 first-part\n\na\n\n## Against the brief\n\n- p\n\n## Unread\n\n- u\n"
    research.file.write_text(text)
    before = research.digest
    research.file.write_text(text.replace("\na\n", "\nb\n"))
    assert research.digest == before
    research.file.write_text(text.replace("- p", "- q"))
    assert research.digest != before


def test_the_pages_of_the_three_plans_are_the_storys_page_folders():
    named = [folder for plan in plans(LENGTHS) for folder in plan.pages]
    folders = sorted(folder.name for folder in (LENGTHS / "pages").iterdir() if folder.is_dir())
    assert len(named) == 20 and sorted(named) == folders
    assert plans(LENGTHS)[0].page_ids[0] == "will-the-sofa-go-through-the-doorway"
    assert all(not plan.lacks() for plan in plans(LENGTHS))


def test_what_a_plan_lacks(tmp_path):
    story = made(tmp_path)
    plan = SectionPlan(story, "010", "first-part")
    assert plan.lacks() == ["the file .plan/010-first-part.md"]
    assert headers_digest(story) is None
    plan.file.write_text(PLAN)
    (story / ".plan" / "020-second.md").write_text(PLAN.split("## Contract")[0])
    # the name of another plan's file is no page
    assert plan.pages == ["110-one-thing", "710-try-it"] and plan.page_ids == ["one-thing", "try-it"]
    assert plan.lacks() == ["pages/110-one-thing/page.yaml", "pages/710-try-it/page.yaml"]
    for folder in plan.pages:
        (story / "pages" / folder).mkdir(parents=True)
        (story / "pages" / folder / "page.yaml").write_text("title: x\n")
    assert plan.lacks() == []
    second = SectionPlan(story, "020", "second")
    assert second.lacks() == ["## Contract in 020-second.md", "## Sources in 020-second.md",
                              "a page folder named in the Contract of 020-second.md"]


def test_the_headers_digest_changes_with_a_header_alone(tmp_path):
    story = made(tmp_path)
    one, two = SectionPlan(story, "010", "first-part"), SectionPlan(story, "020", "second")
    one.file.write_text(PLAN)
    two.file.write_text(PLAN)
    before = headers_digest(story)
    one.file.write_text(PLAN.replace("## Sources", "## Sources\n\n- a book"))
    assert headers_digest(story) == before
    one.file.write_text(PLAN.replace("Teaches one thing.", "Teaches two things."))
    assert headers_digest(story) != before


def test_the_problems_of_a_failed_check_leave_out_the_asides():
    lines = [
        "waiting: tr: pages/110-one-thing",
        "text: note: pages/110-one-thing/text/en.md: length: 260 words",
        "tr: 3 pages without a translation",
        "text: pages/110-one-thing/text/en.md: a link to a page that is not there",
        "hesap: pages/710-try-it/page.yaml: unknown field goal",
        "2 problems",
    ]
    assert kitap.problems(lines) == lines[3:5]


@pytest.mark.parametrize("part", ["terms", "against-the-brief", "brief", "headers"])
def test_a_ruling_agrees_with_the_digest_it_holds(tmp_path, part):
    story = made(tmp_path)
    rulings = Rulings(story)
    assert not rulings.agrees("abc", part)
    rulings.file.write_text(f"{part}:\n  agreed: abc\n")
    assert rulings.agrees("abc", part) and not rulings.agrees("abd", part) and not rulings.agrees(None, part)
    assert not any(rulings.agrees("abc", other) for other in ("terms", "brief") if other != part)


def test_the_adoption_names_a_ruling_of_another_version(tmp_path):
    folder = tmp_path / ".plan"
    folder.mkdir()
    (folder / "brief.md").write_text(BRIEF)
    assert adopt.changed(tmp_path) == []
    (folder / "rulings.yaml").write_text(f"brief:\n  agreed: {Brief(tmp_path).digest}\n")
    assert adopt.changed(tmp_path) == []
    (folder / "brief.md").write_text(BRIEF.replace("Count in tens.", "Count in fives."))
    assert adopt.changed(tmp_path) == ["brief"]
