"""Keep the skills loadable, linked and split between the core and optional gear."""

import json
import re

import pytest

from mixlab import ROOT, SKILLS

PLUGINS = {
    p["name"]: [s.rsplit("/", 1)[1] for s in p["skills"]]
    for p in json.loads((ROOT / ".claude-plugin/marketplace.json").read_text("utf-8"))["plugins"]
}
FOLDERS = sorted(p.parent.name for p in SKILLS.glob("*/SKILL.md"))
PAGES = [*SKILLS.rglob("*.md"), *(ROOT / "workflows").glob("*.md"), *ROOT.glob("*.md")]


def slug(heading):
    return re.sub(r"[^\w\- ]", "", heading.strip().lower()).replace(" ", "-")


def test_every_skill_is_in_one_plugin_and_the_readme():
    assert sorted(PLUGINS["worship-audio"] + PLUGINS["worship-audio-gear"]) == FOLDERS
    readme = (ROOT / "README.md").read_text("utf-8")
    assert all(f"`{name}`" in readme for name in FOLDERS)


@pytest.mark.parametrize("name", FOLDERS)
def test_skill_file(name):
    text = (SKILLS / name / "SKILL.md").read_text("utf-8")
    head = re.match(r"---\nname: (.+)\ndescription: (.+)\n---\n", text)
    assert head and head[1] == name
    assert len(head[2]) <= 1024 and ": " not in head[2]  # an unquoted ": " breaks YAML
    for script in re.findall(r"<skill-dir>/(scripts/\w+\.py)", text):
        assert (SKILLS / name / script).is_file(), script
    assert "<skill-dir>" not in text or "`<skill-dir>` is the folder" in text
    for page in re.findall(r"`(references/[\w-]+\.md)`", text):
        assert (SKILLS / name / page).is_file(), page


@pytest.mark.parametrize("page", PAGES, ids=lambda p: p.relative_to(ROOT).as_posix())
def test_links(page):
    for link in re.findall(r"\]\(([^)\s]+)\)", page.read_text("utf-8")):
        if link.startswith("http"):
            continue
        path, _, anchor = link.partition("#")
        target = (page.parent / path).resolve() if path else page
        assert target.exists(), link
        if anchor:
            headings = re.findall(r"^#+ (.+)$", target.read_text("utf-8"), re.M)
            assert anchor in map(slug, headings), link


def test_skills_and_workflows_name_no_single_assistant():
    for page in [*SKILLS.rglob("SKILL.md"), *(ROOT / "workflows").glob("*.md")]:
        assert not re.search(r"\bClaude\b|CLAUDE_|\.claude\b|\bAstra\b", page.read_text("utf-8")), page


def test_core_does_not_depend_on_gear():
    products = re.compile(r"\b(REAPER|Waves|SuperRack|Behringer|WING|Roland|LV1)\b")
    for name in PLUGINS["worship-audio"]:
        for page in (SKILLS / name).rglob("*.md"):
            text = page.read_text("utf-8")
            assert not any(gear in text for gear in PLUGINS["worship-audio-gear"]), page
            assert not products.search(text), page
