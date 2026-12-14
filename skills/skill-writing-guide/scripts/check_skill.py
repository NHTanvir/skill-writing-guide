#!/usr/bin/env python3
"""Check Agent Skill folders against the writing guide. Exit 0 pass, 1 fail, 2 usage.

Usage: check_skill.py <skill-dir> [<skill-dir> ...]
Output: one line per finding, `FAIL|WARN <rule> <file>:<line> <fix hint>`, then a PASS or result line.
"""

from __future__ import annotations

import re
import sys
from dataclasses import dataclass
from pathlib import Path
from urllib.parse import unquote

NAME = re.compile(r"^[a-z0-9]+(?:-[a-z0-9]+)*$")
LINK = re.compile(r"\[[^\]]*\]\(([^)\s]+)(?:\s+\"[^\"]*\")?\)")
INLINE_CODE = re.compile(r"`[^`]*`")
BACKSLASH = re.compile(r"\b[\w.-]+\\[\w.-]+\.\w{1,5}\b")
PERSON = re.compile(r"\b(?:I|you|your|my|we|our)\b", re.IGNORECASE)
MAX_NAME, MAX_DESCRIPTION, MAX_LINES = 64, 1024, 500
FORBIDDEN = {"readme.md", "changelog.md"}
RULES = (
    "skill-md-missing", "frontmatter", "name-missing", "name-format", "name-dir", "desc-missing",
    "desc-length", "desc-use-when", "desc-dont-use", "desc-person", "skill-lines", "refs-nested",
    "link-broken", "path-backslash", "forbidden-file",
)  # fmt: skip


@dataclass
class Finding:
    level: str
    rule: str
    file: str
    line: int
    hint: str

    def __str__(self) -> str:
        return f"{self.level} {self.rule} {self.file}:{self.line} {self.hint}"


class FrontmatterError(Exception):
    def __init__(self, line: int, message: str) -> None:
        super().__init__(message)
        self.line = line


def parse_frontmatter(lines: list[str]) -> dict[str, tuple[str, int]]:
    """Read top-level keys. Plain, quoted and `>`/`|` values work; nested mappings are skipped."""
    if not lines or lines[0].strip() != "---":
        raise FrontmatterError(1, "SKILL.md must start with a --- frontmatter block")
    end = next((i for i in range(1, len(lines)) if lines[i].strip() == "---"), None)
    if end is None:
        raise FrontmatterError(1, "the frontmatter block is never closed with ---")
    body, keys, i = lines[1:end], {}, 0
    for number, raw in enumerate(body, start=2):
        if "\t" in raw[: len(raw) - len(raw.lstrip())]:
            raise FrontmatterError(number, "tabs are not allowed for indentation")
    while i < len(body):
        raw = body[i]
        match = re.match(r"^([A-Za-z][\w-]*):\s*(.*)$", raw)
        if not match:
            i += 1
            continue
        key, value, start = match.group(1), match.group(2).strip(), i + 2
        j = i + 1
        while j < len(body) and (body[j].startswith((" ", "\t")) or not body[j].strip()):
            j += 1
        more = [b.strip() for b in body[i + 1 : j] if b.strip()]
        if re.fullmatch(r"[>|][+-]?", value):
            text = (" " if value[0] == ">" else "\n").join(more)
        elif value[:1] in "\"'" and value:
            quote = value[0]
            joined = " ".join([value, *more])
            if len(joined) < 2 or not joined.endswith(quote):
                raise FrontmatterError(
                    start, f"the {key} value starts with {quote} but never ends with it"
                )
            text = joined[1:-1]
        else:
            text = " ".join([value, *more]) if value else ""
        keys[key] = (text, start)
        i = j
    return keys


def _prose(lines: list[str]) -> list[tuple[int, str]]:
    """Lines outside fenced code blocks, with their 1-based numbers."""
    out, fenced = [], False
    for number, line in enumerate(lines, start=1):
        if line.lstrip().startswith(("```", "~~~")):
            fenced = not fenced
        elif not fenced:
            out.append((number, line))
    return out


def check(skill_dir: Path) -> list[Finding]:
    findings: list[Finding] = []

    def add(level: str, rule: str, file: str, line: int, hint: str) -> None:
        findings.append(Finding(level, rule, file, line, hint))

    skill_md = skill_dir / "SKILL.md"
    if not skill_md.is_file():
        return [
            Finding("FAIL", "skill-md-missing", "SKILL.md", 1, f"{skill_dir.name}/ has no SKILL.md")
        ]
    lines = skill_md.read_text(encoding="utf-8").splitlines()
    try:
        meta = parse_frontmatter(lines)
    except FrontmatterError as exc:
        return [Finding("FAIL", "frontmatter", "SKILL.md", exc.line, str(exc))]
    name, name_line = meta.get("name", ("", 1))
    if not name:
        add("FAIL", "name-missing", "SKILL.md", 1, "add `name:` to the frontmatter")
    else:
        if not NAME.match(name) or len(name) > MAX_NAME:
            add("FAIL", "name-format", "SKILL.md", name_line,
                f"name '{name}' must be lowercase letters, digits and single hyphens, at most {MAX_NAME} characters")  # fmt: skip
        if name != skill_dir.name:
            add("FAIL", "name-dir", "SKILL.md", name_line,
                f"name '{name}' must equal the directory name '{skill_dir.name}'")  # fmt: skip
    description, desc_line = meta.get("description", ("", 1))
    if not description.strip():
        add(
            "FAIL",
            "desc-missing",
            "SKILL.md",
            1,
            "add a `description:` that says what the skill does and when to use it",
        )
    else:
        if len(description) > MAX_DESCRIPTION:
            add("FAIL", "desc-length", "SKILL.md", desc_line,
                f"description is {len(description)} characters; the limit is {MAX_DESCRIPTION}")  # fmt: skip
        if "use when" not in description.lower():
            add(
                "WARN",
                "desc-use-when",
                "SKILL.md",
                desc_line,
                'say when to use it, for example "Use when the user asks to ..."',
            )
        if not re.search(r"(don't|do not) use", description, re.IGNORECASE):
            add(
                "WARN",
                "desc-dont-use",
                "SKILL.md",
                desc_line,
                'name a case it should not handle, for example "Don\'t use for ..."',
            )
        if PERSON.search(description):
            add(
                "WARN",
                "desc-person",
                "SKILL.md",
                desc_line,
                "write the description in the third person (no I, you or we)",
            )
    if len(lines) > MAX_LINES:
        add("FAIL", "skill-lines", "SKILL.md", MAX_LINES + 1,
            f"SKILL.md has {len(lines)} lines; the limit is {MAX_LINES}. Move detail into references/")  # fmt: skip
    for path in (
        sorted((skill_dir / "references").rglob("*")) if (skill_dir / "references").is_dir() else []
    ):
        if path.is_file() and len(path.relative_to(skill_dir).parts) > 2:
            add("FAIL", "refs-nested", path.relative_to(skill_dir).as_posix(), 1,
                "keep references one level deep: references/<file>.md, no subfolders")  # fmt: skip
    for path in sorted(
        p for p in skill_dir.rglob("*") if p.is_file() and p.name.lower() in FORBIDDEN
    ):
        add("FAIL", "forbidden-file", path.relative_to(skill_dir).as_posix(), 1,
            "a skill folder holds instructions for an agent; move README and CHANGELOG out of it")  # fmt: skip
    docs = [
        skill_md,
        *sorted((skill_dir / "references").glob("*.md")),
    ]  # assets/ holds templates with placeholders
    for path in docs:
        shown = path.relative_to(skill_dir).as_posix()
        for number, raw in _prose(path.read_text(encoding="utf-8").splitlines()):
            line = INLINE_CODE.sub("", raw)
            for target in LINK.findall(line):
                if re.match(r"^(?:[a-z][a-z0-9+.-]*:|#)", target, re.IGNORECASE):
                    continue
                if not (path.parent / unquote(re.split(r"[#?]", target)[0])).exists():
                    add("FAIL", "link-broken", shown, number, f"link '{target}' does not exist")
            if path == skill_md and BACKSLASH.search(line):
                add(
                    "WARN",
                    "path-backslash",
                    shown,
                    number,
                    "use forward slashes in paths: references/api.md",
                )
    return findings


def main(argv: list[str]) -> int:
    if not argv or argv[0] in ("-h", "--help"):
        print(__doc__, file=sys.stderr)
        return 2
    code = 0
    for argument in argv:
        folder = Path(argument)
        if not folder.is_dir():
            print(f"error: {argument} is not a folder", file=sys.stderr)
            return 2
        findings = check(folder.resolve())
        for finding in findings:
            print(finding)
        fails = sum(f.level == "FAIL" for f in findings)
        warns = len(findings) - fails
        print(f"{'FAIL' if fails else 'PASS'} {folder.name}: {fails} fail, {warns} warn")
        code = 1 if fails else code
    return code


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
