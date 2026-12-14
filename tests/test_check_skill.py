from __future__ import annotations

import importlib.util
import re
import subprocess
import sys
from pathlib import Path
from types import ModuleType

import pytest

ROOT = Path(__file__).resolve().parent.parent
CHECKER = ROOT / "skills" / "skill-writing-guide" / "scripts" / "check_skill.py"


def load() -> ModuleType:
    spec = importlib.util.spec_from_file_location("check_skill", CHECKER)
    assert spec and spec.loader
    module = importlib.util.module_from_spec(spec)
    sys.modules["check_skill"] = module
    spec.loader.exec_module(module)
    return module


check_skill = load()


def make(
    tmp_path: Path,
    folder: str = "demo-skill",
    name: str | None = None,
    description: str | None = None,
    body: str = "# Demo\n\n1. Do it.\n",
) -> Path:
    directory = tmp_path / folder
    directory.mkdir(parents=True, exist_ok=True)
    name = folder if name is None else name
    description = (
        "Does a thing. Use when asked to do the thing. Don't use for other things."
        if description is None
        else description
    )
    (directory / "SKILL.md").write_text(
        f"---\nname: {name}\ndescription: {description}\n---\n\n{body}"
    )
    return directory


def rules(directory: Path, level: str | None = None) -> list[str]:
    return [f.rule for f in check_skill.check(directory) if level is None or f.level == level]


def test_good_examples_pass() -> None:
    for example in sorted((ROOT / "examples" / "good").iterdir()):
        assert check_skill.check(example) == [], example.name
        assert check_skill.main([str(example)]) == 0


def test_the_guides_own_skill_passes_its_own_checker() -> None:
    assert check_skill.check(ROOT / "skills" / "skill-writing-guide") == []


def test_bad_examples_fail_with_the_exact_message() -> None:
    expected = {
        "name-mismatch": "FAIL name-dir SKILL.md:2 name 'orders' must equal the directory name 'name-mismatch'",
        "nested-refs": "FAIL refs-nested references/db/v1.md:1 keep references one level deep: references/<file>.md, no subfolders",
        "long-skill": "FAIL skill-lines SKILL.md:501 SKILL.md has 501 lines; the limit is 500. Move detail into references/",
    }
    for name, message in expected.items():
        findings = [str(f) for f in check_skill.check(ROOT / "examples" / "bad" / name)]
        assert findings == [message], name
        assert check_skill.main([str(ROOT / "examples" / "bad" / name)]) == 1


def test_name_must_match_directory(tmp_path: Path) -> None:
    findings = check_skill.check(make(tmp_path, "bar", name="foo"))
    assert [(f.rule, f.line) for f in findings] == [("name-dir", 2)]
    assert findings[0].hint == "name 'foo' must equal the directory name 'bar'"


@pytest.mark.parametrize("bad", ["My-Skill", "a--b", "-a", "a-", "a_b", "a b", "x" * 65])
def test_name_rejects_uppercase_and_double_hyphen(tmp_path: Path, bad: str) -> None:
    assert "name-format" in rules(make(tmp_path, bad, name=bad))


@pytest.mark.parametrize("good", ["a", "a1", "pdf-summarizer", "x" * 64])
def test_valid_names_pass(tmp_path: Path, good: str) -> None:
    assert "name-format" not in rules(make(tmp_path, good))


def test_description_over_1024_fails(tmp_path: Path) -> None:
    prefix = "Use when asked. Don't use for more. "
    at_limit = prefix + "x" * (1024 - len(prefix))
    assert "desc-length" not in rules(make(tmp_path, "ok-skill", description=at_limit))
    over = at_limit + "y"
    findings = check_skill.check(make(tmp_path, "over-skill", description=over))
    assert [f.hint for f in findings if f.rule == "desc-length"] == [
        "description is 1025 characters; the limit is 1024"
    ]


def test_missing_dont_use_trigger_warns(tmp_path: Path, capsys: pytest.CaptureFixture[str]) -> None:
    folder = make(tmp_path, "warn-skill", description="Does a thing. Use when asked to do it.")
    assert rules(folder, "WARN") == ["desc-dont-use"] and rules(folder, "FAIL") == []
    assert check_skill.main([str(folder)]) == 0
    assert "PASS warn-skill: 0 fail, 1 warn" in capsys.readouterr().out
    assert (
        rules(
            make(
                tmp_path, "d2", description="Does a thing. Use when asked. Do not use for the rest."
            ),
            "WARN",
        )
        == []
    )
    assert rules(make(tmp_path, "d3", description="Does a thing."), "WARN") == [
        "desc-use-when",
        "desc-dont-use",
    ]


def test_third_person_is_a_warning(tmp_path: Path) -> None:
    folder = make(
        tmp_path,
        "person",
        description="I help you write things. Use when asked. Don't use for code.",
    )
    assert rules(folder, "WARN") == ["desc-person"]


def test_skill_md_over_500_lines_fails(tmp_path: Path) -> None:
    header = "---\nname: long-skill\ndescription: Use when asked. Don't use for more.\n---\n"
    folder = tmp_path / "long-skill"
    folder.mkdir()
    (folder / "SKILL.md").write_text(header + "".join(f"line {n}\n" for n in range(500 - 4)))
    assert len((folder / "SKILL.md").read_text().splitlines()) == 500 and rules(folder) == []
    (folder / "SKILL.md").write_text(header + "".join(f"line {n}\n" for n in range(500 - 3)))
    assert rules(folder) == ["skill-lines"]


def test_nested_reference_dir_fails(tmp_path: Path) -> None:
    folder = make(tmp_path)
    (folder / "references").mkdir()
    (folder / "references" / "flat.md").write_text("ok")
    assert rules(folder) == []
    (folder / "references" / "db").mkdir()
    (folder / "references" / "db" / "v1.md").write_text("nested")
    findings = check_skill.check(folder)
    assert [(f.rule, f.file) for f in findings] == [("refs-nested", "references/db/v1.md")]


def test_broken_relative_link_fails(tmp_path: Path) -> None:
    folder = make(
        tmp_path,
        body="# Demo\n\nSee [the API](references/missing.md) and [site](https://x.test) and [top](#demo).\n",
    )
    findings = check_skill.check(folder)
    assert [(f.rule, f.file, f.line, f.hint) for f in findings] == [
        ("link-broken", "SKILL.md", 8, "link 'references/missing.md' does not exist")
    ]
    (folder / "references").mkdir()
    (folder / "references" / "missing.md").write_text("now it exists")
    assert check_skill.check(folder) == []


def test_links_in_code_and_with_fragments(tmp_path: Path) -> None:
    folder = make(
        tmp_path,
        body="# Demo\n\n```\n[x](nope.md)\n```\n\nInline `[y](nope.md)` too. See [a](references/a.md#part) and [b](references/a%20b.md).\n",
    )
    (folder / "references").mkdir()
    (folder / "references" / "a.md").write_text("a")
    (folder / "references" / "a b.md").write_text("b")
    assert check_skill.check(folder) == []


def test_backslash_path_warns(tmp_path: Path) -> None:
    folder = make(
        tmp_path, body="# Demo\n\nRead references\\api.md first.\n\n```\nC:\\temp\\x.txt\n```\n"
    )
    findings = check_skill.check(folder)
    assert [(f.level, f.rule, f.line) for f in findings] == [("WARN", "path-backslash", 8)]


def test_readme_inside_skill_fails(tmp_path: Path) -> None:
    folder = make(tmp_path)
    (folder / "README.md").write_text("for people")
    (folder / "references").mkdir()
    (folder / "references" / "Changelog.md").write_text("history")
    findings = check_skill.check(folder)
    assert sorted((f.rule, f.file) for f in findings) == [
        ("forbidden-file", "README.md"),
        ("forbidden-file", "references/Changelog.md"),
    ]


def test_block_scalar_description_parsed(tmp_path: Path) -> None:
    folder = tmp_path / "block-skill"
    folder.mkdir()
    (folder / "SKILL.md").write_text(
        "---\nname: block-skill\ndescription: >\n  Does a thing across\n  two lines. Use when asked.\n  Don't use for others.\nmetadata:\n  author: me\n  tags: [a, b]\n---\nBody\n"
    )
    assert check_skill.check(folder) == []
    keys = check_skill.parse_frontmatter((folder / "SKILL.md").read_text().splitlines())
    assert (
        keys["description"][0]
        == "Does a thing across two lines. Use when asked. Don't use for others."
    )
    assert keys["description"][1] == 3 and keys["metadata"][0] == ""


def test_literal_and_quoted_scalars() -> None:
    lines = ["---", 'name: "quoted-name"', "description: |", "  first", "  second", "---"]
    keys = check_skill.parse_frontmatter(lines)
    assert keys["name"][0] == "quoted-name" and keys["description"][0] == "first\nsecond"
    single = check_skill.parse_frontmatter(
        ["---", "name: 'x'", "description: it: has a colon", "---"]
    )
    assert single["description"][0] == "it: has a colon"


@pytest.mark.parametrize(
    ("text", "message", "line"),
    [
        ("no frontmatter", "must start with a --- frontmatter block", 1),
        ("---\nname: x\n", "never closed", 1),
        ("---\nname: x\n\tdescription: y\n---\n", "tabs are not allowed", 3),
        ('---\nname: "unfinished\n---\n', "never ends with it", 2),
        ("", "must start with a --- frontmatter block", 1),
    ],
)
def test_frontmatter_errors_are_clear(tmp_path: Path, text: str, message: str, line: int) -> None:
    folder = tmp_path / "bad-fm"
    folder.mkdir()
    (folder / "SKILL.md").write_text(text)
    findings = check_skill.check(folder)
    assert [(f.rule, f.line) for f in findings] == [("frontmatter", line)]
    assert message in findings[0].hint


def test_missing_skill_md_and_missing_fields(tmp_path: Path) -> None:
    empty = tmp_path / "empty-skill"
    empty.mkdir()
    assert rules(empty) == ["skill-md-missing"]
    nothing = tmp_path / "nothing"
    nothing.mkdir()
    (nothing / "SKILL.md").write_text("---\nlicense: MIT\n---\nBody\n")
    assert rules(nothing) == ["name-missing", "desc-missing"]


def run(*args: str) -> subprocess.CompletedProcess[str]:
    return subprocess.run([sys.executable, str(CHECKER), *args], capture_output=True, text=True)


def test_exit_codes_0_1_2(tmp_path: Path) -> None:
    good = run(str(ROOT / "examples" / "good" / "git-changelog"))
    assert good.returncode == 0 and good.stdout.strip() == "PASS git-changelog: 0 fail, 0 warn"
    bad = run(str(ROOT / "examples" / "bad" / "name-mismatch"))
    assert bad.returncode == 1 and "FAIL name-dir" in bad.stdout
    assert run().returncode == 2 and "Usage" in run().stderr
    missing = run(str(tmp_path / "nope"))
    assert missing.returncode == 2 and "is not a folder" in missing.stderr
    assert (
        run(
            str(ROOT / "examples" / "good" / "git-changelog"),
            str(ROOT / "examples" / "bad" / "name-mismatch"),
        ).returncode
        == 1
    )
    assert run("--help").returncode == 2


def test_the_checker_is_one_small_standard_library_file() -> None:
    source = CHECKER.read_text()
    assert len(source.splitlines()) <= 250
    imports = set(re.findall(r"^(?:from|import) (\w+)", source, re.M))
    assert imports <= {"__future__", "re", "sys", "dataclasses", "pathlib", "urllib"}
