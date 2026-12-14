---
name: git-changelog
description: Writes changelog entries for users from the commits since the last release. Use when the user asks for release notes, a changelog entry or a summary of what changed since the last tag. Don't use for bumping versions, creating tags or writing commit messages.
---

# Git changelog

## Steps

1. Find the last release tag with `git describe --tags --abbrev=0`. If there is none, ask the user which commit to start from.
2. List the commits since then with `git log <tag>..HEAD --pretty=format:%s`.
3. Read the existing changelog file and copy its headings and style exactly.
4. Group the changes using [references/groups.md](references/groups.md).
5. Write each entry as one plain sentence about the effect for a user.
6. Leave out internal work: refactors, tests, build changes.

## Rules

- Never put ticket or pull request numbers in an entry.
- Do not change version numbers or create tags. Edit the changelog text only.
