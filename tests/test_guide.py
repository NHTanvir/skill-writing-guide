from __future__ import annotations

import re
import subprocess
import sys
from pathlib import Path

from tests.test_check_skill import ROOT, check_skill

DOCS = ROOT / "docs"


def test_every_checker_rule_is_documented_and_in_the_checklist() -> None:
    table = (DOCS / "08-checker-messages.md").read_text()
    checklist = (ROOT / "skills/skill-writing-guide/references/checklist.md").read_text()
    for rule in check_skill.RULES:
        assert f"`{rule}`" in table, rule
        assert f"`{rule}`" in checklist, rule


def test_every_rule_id_in_the_docs_exists_in_the_checker() -> None:
    mentioned = set()
    for path in [
        *DOCS.glob("*.md"),
        ROOT / "README.md",
        *(ROOT / "skills/skill-writing-guide").rglob("*.md"),
    ]:
        mentioned |= set(
            re.findall(
                r"`((?:(?:name|desc|skill|refs|forbidden|link|path)-[a-z-]+|frontmatter))`",
                path.read_text(),
            )
        )
    unknown = mentioned - {"skill-writing-guide"} - set(check_skill.RULES)
    assert not unknown, unknown


def test_the_bad_pairs_in_the_guide_match_real_checker_output() -> None:
    examples = (ROOT / "skills/skill-writing-guide/references/examples.md").read_text()
    for message in (
        "FAIL name-dir SKILL.md:2 name 'orders' must equal the directory name 'orders-helper'",
        "FAIL refs-nested references/db/v1.md:1 keep references one level deep: references/<file>.md, no subfolders",
    ):
        assert message in examples


def test_the_checklist_has_twenty_numbered_items_tagged_auto_or_manual() -> None:
    lines = (ROOT / "skills/skill-writing-guide/references/checklist.md").read_text().splitlines()
    items = [line for line in lines if re.match(r"^\d+\. `\[(auto|manual)\]`", line)]
    assert len(items) == 20 and [int(i.split(".")[0]) for i in items] == list(range(1, 21))


def test_the_meta_skill_is_short_and_has_the_templates() -> None:
    skill = ROOT / "skills/skill-writing-guide"
    assert len((skill / "SKILL.md").read_text().splitlines()) < 150
    assert (skill / "assets/SKILL.template.md").is_file() and (
        skill / "assets/triggers.template.md"
    ).is_file()
    triggers = (skill / "assets/triggers.template.md").read_text()
    assert len(re.findall(r"^\| (?:[1-9]|10) \|", triggers, re.M)) == 20
    assert (skill / "scripts/check_skill.py").read_text() == (
        ROOT / "skills/skill-writing-guide/scripts/check_skill.py"
    ).read_text()


def test_the_template_skill_passes_once_the_placeholders_are_filled(tmp_path: Path) -> None:
    template = (ROOT / "skills/skill-writing-guide/assets/SKILL.template.md").read_text()
    folder = tmp_path / "my-skill-name"
    (folder / "references").mkdir(parents=True)
    (folder / "references" / "details.md").write_text("details")
    (folder / "SKILL.md").write_text(
        re.sub(r"<[^>]*>", "x", template).replace("x.", "Does x.").replace("xx", "x")
    )
    assert [f for f in check_skill.check(folder) if f.level == "FAIL"] == []


def test_all_relative_links_resolve() -> None:
    result = subprocess.run(
        [sys.executable, str(ROOT / "tools" / "check_links.py")], capture_output=True, text=True
    )
    assert result.returncode == 0, result.stdout


def test_link_checker_reports_a_broken_link(tmp_path: Path) -> None:
    (tmp_path / "docs").mkdir()
    (tmp_path / "README.md").write_text("[ok](docs/a.md) [bad](docs/missing.md)\n")
    (tmp_path / "docs" / "a.md").write_text("[up](../README.md) `[code](nope.md)`\n")
    result = subprocess.run(
        [sys.executable, str(ROOT / "tools" / "check_links.py"), str(tmp_path)],
        capture_output=True,
        text=True,
    )
    assert (
        result.returncode == 1
        and "README.md:1: 'docs/missing.md' does not exist" in result.stdout
        and "1 broken" in result.stdout
    )


def test_licenses_are_present() -> None:
    assert "MIT" in (ROOT / "LICENSE").read_text()
    assert "CC BY 4.0" in (ROOT / "LICENSE-docs").read_text()
