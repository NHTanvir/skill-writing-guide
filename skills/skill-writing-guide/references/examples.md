# Bad and good, side by side

Each pair shows a failing snippet, the fix and, where a check exists, the message from `check_skill.py`.

## 1. The name must match the folder

Bad, in `skills/orders-helper/SKILL.md`:

```yaml
name: orders
```

`FAIL name-dir SKILL.md:2 name 'orders' must equal the directory name 'orders-helper'`

Good:

```yaml
name: orders-helper
```

## 2. The description needs triggers

Bad:

```yaml
description: Helps with PDFs.
```

`WARN desc-use-when ...` and `WARN desc-dont-use ...`

Good:

```yaml
description: Summarises a PDF into a one-page brief. Use when the user asks to summarise or digest a PDF file. Don't use for filling in forms or editing PDFs.
```

## 3. The description must be specific

Bad (passes the checker, still fails to trigger):

```yaml
description: Use when working with documents. Don't use for other things.
```

Good: name the file types and the user's verbs, as in pair 2. Judged by hand: checklist item 9.

## 4. Keep SKILL.md short

Bad: 600 lines of API detail in `SKILL.md`.

`FAIL skill-lines SKILL.md:501 SKILL.md has 600 lines; the limit is 500. Move detail into references/`

Good: a 60-line `SKILL.md` that says `Read references/api.md when the user asks about error codes.`

## 5. References stay one level deep

Bad: `references/db/v1.md`

`FAIL refs-nested references/db/v1.md:1 keep references one level deep: references/<file>.md, no subfolders`

Good: `references/db-v1.md`

## 6. Links and paths must work everywhere

Bad: `See [the API](references/api.md) and references\errors.md`, where `references/api.md` does not exist.

`FAIL link-broken SKILL.md:8 link 'references/api.md' does not exist`
`WARN path-backslash SKILL.md:8 use forward slashes in paths: references/api.md`

Good: create the file, and write `references/errors.md`.

## 7. Steps, not prose

Bad:

```markdown
You might want to think about checking the changelog and maybe also updating it if needed.
```

Good:

```markdown
1. Read the existing changelog and copy its headings.
2. If the last release tag is missing, ask the user which commit to start from.
3. Add one sentence per user-visible change.
```

Judged by hand: checklist items 16 and 17.

## 8. Scripts that explain themselves

Bad:

```python
print("Error")
sys.exit(1)
```

Good:

```python
print("error: pdftotext is not installed; install poppler-utils", file=sys.stderr)
sys.exit(1)
```

Exit 0 for success, 1 for a failure, 2 for bad usage. Judged by hand: checklist item 18.
