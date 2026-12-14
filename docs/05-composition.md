# Composition: router skills and sub-skills

A skill does one job. When a job has clearly separate parts, you have two options.

## Several small skills

Write one skill per part, each with its own `Use when` and `Don't use for`. They stay easy to trigger and easy to test. Make the `Don't use for` lines point at each other: "Don't use for writing the tests; use `test-writer`."

## A router skill

If users ask for the whole job, add a short skill whose only job is to pick the next skill:

```markdown
1. If the user wants to change a schema, follow the `sql-migrations` skill.
2. If the user wants release notes, follow the `git-changelog` skill.
3. Otherwise, ask what they want to do.
```

Keep the router under about 30 lines. It should never repeat what the sub-skills say.

## Avoid

- One large skill with "and also" in its description.
- Skills that depend on each other's names. Not every agent installs the same set; if a skill needs another, say so in its description and check that it is there.
