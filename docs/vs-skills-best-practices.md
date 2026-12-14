# skill-writing-guide vs skills-best-practices

[mgechev/skills-best-practices](https://github.com/mgechev/skills-best-practices) set out many of the core ideas used here: a precise description, progressive disclosure, and checking skills with an LLM. This guide builds on them and adds a checker and tests. Credit for the original rules is theirs.

| | skill-writing-guide | skills-best-practices |
|---|---|---|
| License | MIT for code, CC BY 4.0 for text | No license file |
| Checks | `check_skill.py` reads the whole folder: name, description, length, references, links, forbidden files | A script that checks a name and description string |
| Its own skill passes its own rules | Yes, verified in CI | The guide's rule on folder names differs from its own example |
| Trigger testing | A saved `triggers.md` per skill | Prompts pasted into a chat |
| Per-agent paths | A table with sources | Points to one vendor's docs |
| Examples | Good and bad skills pinned by tests | One template |

Use skill-writing-guide when you need a licensed guide, a folder-level checker and repeatable trigger tests. Use skills-best-practices for a quick one-page read of the same core ideas.
