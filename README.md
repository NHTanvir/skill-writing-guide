# skill-writing-guide — how to write agent skills (SKILL.md best practices, checker, examples)

A licensed, tested guide to writing Agent Skills, with a meta-skill your agent can follow and a one-file checker that reads the actual skill folder.

```bash
python3 skills/skill-writing-guide/scripts/check_skill.py path/to/my-skill
```

```
FAIL name-dir SKILL.md:2 name 'orders' must equal the directory name 'orders-helper'
WARN desc-use-when SKILL.md:3 say when to use it, for example "Use when the user asks to ..."
FAIL my-skill: 1 fail, 1 warn
```

## The ten rules

1. **Name the folder like the skill.** Lowercase letters, digits and single hyphens; `name` equals the folder. [01](docs/01-frontmatter-triggers.md)
2. **The description is the trigger.** What it does, `Use when ...`, `Don't use for ...`, third person, at most 1,024 characters. [01](docs/01-frontmatter-triggers.md)
3. **Keep SKILL.md under 500 lines.** Move detail into `references/`. [02](docs/02-progressive-disclosure.md)
4. **References are one level deep** and each one is mentioned with the situation that calls for it. [02](docs/02-progressive-disclosure.md)
5. **Links are relative, paths use forward slashes.** [02](docs/02-progressive-disclosure.md)
6. **Write numbered, imperative steps** with decisions spelled out. [03](docs/03-procedural-steps.md)
7. **Put repeatable work in small scripts** that fail with a fix on stderr and exit 0, 1 or 2. [04](docs/04-scripts.md)
8. **One job per skill.** Use a short router skill when you must combine. [05](docs/05-composition.md)
9. **Keep trigger cases** (10 should fire, 10 should not) next to the skill and re-run them. [06](docs/06-testing-triggers.md)
10. **Know where your agents load skills from.** [07](docs/07-where-agents-load-skills.md)

Every message the checker prints, and its fix: [08](docs/08-checker-messages.md).

## Use it from an agent

Install the meta-skill, then ask your agent to write or review a skill:

```bash
npx skills add NHTanvir/skill-writing-guide --skill skill-writing-guide
```

The skill is in [`skills/skill-writing-guide/`](skills/skill-writing-guide/SKILL.md): a short workflow, a [20-item checklist](skills/skill-writing-guide/references/checklist.md), [eight bad-to-good pairs](skills/skill-writing-guide/references/examples.md), and templates for a new skill and its trigger cases.

## For coding agents

```
Before saving any new skill, follow skills/skill-writing-guide/SKILL.md.
Run: python3 skills/skill-writing-guide/scripts/check_skill.py <skill-dir>  (fix every FAIL line, re-run)
Re-run the prompts in <skill-dir>/triggers.md after each description change.
```

## The checker

One file, standard library only, about 175 lines, Python 3.11 or newer. It prints `FAIL`, `WARN` and a final `PASS` or `FAIL` line and exits 0 (no failures), 1 (a failure) or 2 (bad usage). It never calls a model.

`examples/good/` holds three skills that must pass; `examples/bad/` holds three that must fail with an exact message. Tests pin both, and the guide's own meta-skill is checked in CI, so the guide cannot drift from its rules.

## Docs

- [Frontmatter and triggers](docs/01-frontmatter-triggers.md): why a skill does not trigger, what a description says
- [Progressive disclosure](docs/02-progressive-disclosure.md): how long `SKILL.md` should be
- [Procedural steps](docs/03-procedural-steps.md)
- [Scripts](docs/04-scripts.md)
- [Composition](docs/05-composition.md)
- [Testing triggers](docs/06-testing-triggers.md)
- [Where agents load skills from](docs/07-where-agents-load-skills.md)
- [Checker messages](docs/08-checker-messages.md)
- [skill-writing-guide vs skills-best-practices](docs/vs-skills-best-practices.md)

## What this is not

Not a published validator package (that is `skills-validator-lite`). No model-graded evaluations or API calls; use a tool such as skillgrade for those. No docs website, catalog, marketplace or installer. No translations yet. It does not cover every vendor-specific frontmatter field.

## Development

```bash
uv sync
uv run ruff check . && uv run mypy && uv run pytest
python3 tools/check_links.py        # relative Markdown links in README, docs and skills
```

Scripts, templates, examples and tests are MIT licensed. The guide text is CC BY 4.0 (see `LICENSE-docs`).
