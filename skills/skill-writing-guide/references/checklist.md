# Checklist

`[auto]` items are checked by `scripts/check_skill.py` (the rule id is in brackets). `[manual]` items need a person or an agent to judge.

## Frontmatter

1. `[auto]` The skill has a `SKILL.md` (`skill-md-missing`).
2. `[auto]` The frontmatter opens and closes with `---` and is readable (`frontmatter`).
3. `[auto]` `name` is present (`name-missing`).
4. `[auto]` `name` is lowercase letters, digits and single hyphens, at most 64 characters (`name-format`).
5. `[auto]` `name` equals the folder name (`name-dir`).
6. `[auto]` `description` is present (`desc-missing`) and at most 1,024 characters (`desc-length`).
7. `[auto]` The description says `Use when` (`desc-use-when`) and `Don't use` (`desc-dont-use`).
8. `[auto]` The description is in the third person (`desc-person`).
9. `[manual]` The description names concrete situations and file types, not "helps with documents".

## Structure

10. `[auto]` `SKILL.md` has at most 500 lines (`skill-lines`).
11. `[auto]` Files in `references/` sit directly in it, not in subfolders (`refs-nested`).
12. `[auto]` No README or CHANGELOG inside the skill (`forbidden-file`).
13. `[auto]` Every relative Markdown link points at a file that exists (`link-broken`).
14. `[auto]` Paths use forward slashes (`path-backslash`).
15. `[manual]` Each reference file is mentioned in `SKILL.md` with the situation that calls for reading it.

## Instructions

16. `[manual]` The workflow is numbered steps in the imperative voice, one action each.
17. `[manual]` Rules say what to do, and give a reason when it is not obvious.
18. `[manual]` Scripts print a one-line fix on stderr and use exit codes 0, 1 and 2.

## Testing

19. `[manual]` `triggers.md` has 10 prompts that should fire the skill and 10 that should not.
20. `[manual]` The trigger prompts were run again after the last change to the description.
