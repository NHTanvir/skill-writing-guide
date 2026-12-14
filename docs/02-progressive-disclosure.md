# Progressive disclosure

A skill is loaded in three layers: the `name` and `description` always, `SKILL.md` when the skill fires, and references or scripts only when the instructions send the agent there. Put each piece of information in the lowest layer that still works.

### How long should SKILL.md be?

At most 500 lines, and shorter is better. The checker fails at 501. A skill that needs more than that has detail that belongs in `references/`.

Bad: 600 lines of API detail in `SKILL.md`.

Good: a 60-line `SKILL.md` with the workflow, and:

```markdown
Read [references/api.md](references/api.md) when the user asks about error codes.
```

## One level deep

References sit directly in `references/`: `references/db-v1.md`, not `references/db/v1.md`. An agent that opens one reference should not have to open another to understand it. The checker fails nested files with `refs-nested`.

## Say when to read each file

A reference the instructions never mention is never read. Every file in `references/` should have a line in `SKILL.md` that names the situation that calls for it.

## Links

Use relative Markdown links with forward slashes. The checker fails a link whose target does not exist (`link-broken`, with the line number) and warns on a backslash path (`path-backslash`).

## Keep the folder for the agent

No `README.md` or `CHANGELOG.md` inside the skill (`forbidden-file`). Put them in the repository around it.
