# Checker messages

`python3 skills/skill-writing-guide/scripts/check_skill.py <skill-dir>` prints one line per finding:

```
FAIL name-dir SKILL.md:2 name 'orders' must equal the directory name 'orders-helper'
```

`FAIL` makes the exit code 1. `WARN` does not. Exit code 2 means bad usage (no folder given, or not a folder). A clean run ends with `PASS <name>: 0 fail, 0 warn`.

| Rule | Level | What it means | Fix |
|---|---|---|---|
| `skill-md-missing` | FAIL | The folder has no `SKILL.md` | Add one |
| `frontmatter` | FAIL | The file does not start with `---`, never closes it, has tab indentation or an unterminated quote | Fix the block at the line shown |
| `name-missing` | FAIL | No `name:` | Add it |
| `name-format` | FAIL | Not lowercase letters, digits and single hyphens, or over 64 characters | Rename, for example `my-skill` |
| `name-dir` | FAIL | `name` differs from the folder | Make them the same |
| `desc-missing` | FAIL | No `description:` | Say what it does and when to use it |
| `desc-length` | FAIL | Over 1,024 characters | Shorten; move detail into the body |
| `desc-use-when` | WARN | No `Use when` | Add the situations that should fire it |
| `desc-dont-use` | WARN | No `Don't use` or `Do not use` | Name the near misses |
| `desc-person` | WARN | Uses I, you, we, my or our | Write it in the third person |
| `skill-lines` | FAIL | `SKILL.md` has more than 500 lines | Move detail into `references/` |
| `refs-nested` | FAIL | A file sits in a subfolder of `references/` | Flatten it: `references/<file>.md` |
| `forbidden-file` | FAIL | A `README.md` or `CHANGELOG.md` inside the skill | Move it out |
| `link-broken` | FAIL | A relative link in `SKILL.md` or `references/*.md` points at nothing | Create the file or fix the link |
| `path-backslash` | WARN | A path like `references\api.md` in `SKILL.md` | Use forward slashes |

Links inside code blocks and inline code are ignored, and so are files in `assets/` (templates hold placeholders). The checker reads the folder only; it never calls a model.

The same messages are pinned by tests against the files in `examples/good` (must pass) and `examples/bad` (must fail with the exact message).
