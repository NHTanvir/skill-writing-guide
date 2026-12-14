#!/usr/bin/env python3
"""Check that every relative Markdown link in README.md, docs/ and skills/ points at a file.

Usage: python3 tools/check_links.py [root]     Exit 0 when all links resolve, 1 otherwise.
"""

from __future__ import annotations

import re
import sys
from pathlib import Path
from urllib.parse import unquote

LINK = re.compile(r"\[[^\]]*\]\(([^)\s]+)(?:\s+\"[^\"]*\")?\)")
INLINE_CODE = re.compile(r"`[^`]*`")
SKIP = re.compile(r"^(?:[a-z][a-z0-9+.-]*:|#)", re.IGNORECASE)


def broken_links(root: Path) -> list[str]:
    files = [
        root / "README.md",
        *sorted((root / "docs").glob("**/*.md")),
        *sorted((root / "skills").glob("**/*.md")),
    ]
    problems: list[str] = []
    for path in files:
        if not path.is_file() or "assets" in path.relative_to(root).parts:
            continue
        fenced = False
        for number, line in enumerate(path.read_text(encoding="utf-8").splitlines(), start=1):
            if line.lstrip().startswith(("```", "~~~")):
                fenced = not fenced
                continue
            if fenced:
                continue
            for target in LINK.findall(INLINE_CODE.sub("", line)):
                if SKIP.match(target):
                    continue
                if not (path.parent / unquote(re.split(r"[#?]", target)[0])).exists():
                    problems.append(
                        f"{path.relative_to(root).as_posix()}:{number}: '{target}' does not exist"
                    )
    return problems


def main(argv: list[str]) -> int:
    root = Path(argv[0]).resolve() if argv else Path(__file__).resolve().parent.parent
    problems = broken_links(root)
    for problem in problems:
        print(problem)
    print(f"{len(problems)} broken link(s)")
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
