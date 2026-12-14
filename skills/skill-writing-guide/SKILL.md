---
name: skill-writing-guide
description: Writes and reviews Agent Skills (SKILL.md folders) so they trigger reliably, stay small and pass a checker. Use when the user asks to create, improve, review or debug a skill, or when a skill does not trigger. Don't use for writing the tasks a skill describes, for slash commands or for prompts that are not skills.
---

# Writing an Agent Skill

A skill is a folder with a `SKILL.md`. The agent reads only the `name` and `description` of every skill, and loads the rest when the description matches the task. So the description decides whether the skill is ever used, and every other line costs context once it is.

## Steps

1. **Pick the folder name.** Lowercase letters, digits and single hyphens, at most 64 characters, for example `pdf-summarizer`. The `name` in the frontmatter must be exactly the folder name.
2. **Write the description first.** One to three sentences, third person: what the skill does, then `Use when ...` with the situations that should fire it, then `Don't use for ...` with the near misses. At most 1,024 characters. Use [assets/SKILL.template.md](assets/SKILL.template.md) as the starting file.
3. **Write numbered steps.** Imperative voice, one action per step, a decision as an explicit `if ... then ...`. Say what to do, not what to avoid, and give each rule a reason when it is not obvious.
4. **Keep `SKILL.md` under 500 lines.** Move long detail into `references/<topic>.md`, one level deep, and say when to read it: `Read references/api.md when the user asks about errors.`
5. **Put repeatable work in `scripts/`.** A script is a small command line program: arguments in, result on stdout, a one-line actionable error on stderr, exit code 0 for success, 1 for a failure, 2 for bad usage.
6. **Check the folder.** Run `python3 scripts/check_skill.py <skill-dir>`. Fix every `FAIL` line and read every `WARN` line. Re-run until it prints `PASS`.
7. **Test the triggers.** Copy [assets/triggers.template.md](assets/triggers.template.md) to `<skill-dir>/triggers.md`, fill in 10 prompts that should fire the skill and 10 that should not, and try them in a fresh session. Re-run them after every change to the description.
8. **Tell the user where it loads from.** See [references/checklist.md](references/checklist.md) for the full checklist and [references/examples.md](references/examples.md) for bad and good pairs.

## Rules

- Do not put a README, a changelog or install notes inside the skill folder. They are for people; the folder is for the agent.
- Use forward slashes in every path, and relative links such as `references/api.md`.
- A skill does one job. If the description needs "and also", write two skills, or one short router skill that points to the others.
- Do not claim a skill works in an agent you did not try it in.

## When you are asked to review a skill

Run the checker, then walk through [references/checklist.md](references/checklist.md) and report each `[manual]` item as pass or fail with the line it concerns. Suggest the smallest change that fixes each failure.
