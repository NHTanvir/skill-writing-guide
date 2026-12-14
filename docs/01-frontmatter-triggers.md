# Frontmatter and triggers

The agent sees every skill's `name` and `description` all the time, and nothing else until a description matches the task. Frontmatter is the part of a skill that decides whether it is ever used.

## Name

Lowercase letters, digits and single hyphens, at most 64 characters, and exactly the folder name.

| Name | Result |
|---|---|
| `pdf-summarizer` in `pdf-summarizer/` | passes |
| `My-Skill`, `a--b`, `-a`, `a_b` | `name-format` |
| `orders` in `orders-helper/` | `name-dir` |

### "name must match the parent directory name": how do I fix it?

Make the two the same. Rename the folder or change `name:`. The checker prints both: `name 'orders' must equal the directory name 'orders-helper'`. Pick the name you want users to type, and rename the folder to match.

## Description

At most 1,024 characters, third person, in three parts: what it does, `Use when ...`, `Don't use for ...`.

Bad:

```yaml
description: Helps with PDFs.
```

Good:

```yaml
description: Summarises a PDF into a one-page brief. Use when the user asks to summarise or digest a PDF file. Don't use for filling in forms or editing PDFs.
```

### What should a skill description say?

- The concrete job, in the user's own verbs: "summarise", "migrate", "review".
- The situations and file types that should fire it.
- The near misses it should leave alone. This stops it from firing on a neighbour's job.

Avoid "I", "you" and "we": a description is read by the agent as a fact about the skill, not as a message.

### Why is my skill not triggering?

Check these in order:

1. **The description is vague.** "Helps with documents" matches everything and nothing. Name the files and verbs.
2. **There is no `Use when`.** The agent has to guess when to load it.
3. **Another skill's description is closer.** Add a `Don't use for` line to the other skill, and a clearer `Use when` to yours.
4. **The frontmatter does not parse.** Run `check_skill.py`; a `frontmatter` failure means the skill may be invisible.
5. **It is not where the agent looks.** See [07-where-agents-load-skills.md](07-where-agents-load-skills.md), then reload or restart the agent.
6. **It was never tested.** Write [trigger cases](06-testing-triggers.md) and run them.
