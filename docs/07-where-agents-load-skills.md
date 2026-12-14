# Where agents load skills from

Paths below come from each agent's own documentation or from the agent table of the `skills` installer (`npx skills`). Check them against your version; agents change.

### Where do Codex, Cursor and Gemini CLI load skills from?

| Agent | For you (all projects) | For one project |
|---|---|---|
| Codex | `~/.agents/skills/` | `.agents/skills/` (also searched up to the project root) |
| Cursor | `~/.agents/skills/`, `~/.cursor/skills/` | `.agents/skills/`, `.cursor/skills/` |
| Gemini CLI | `~/.gemini/skills/` or `~/.agents/skills/` | `.gemini/skills/` or `.agents/skills/` |
| Claude Code | `~/.claude/skills/` | `.claude/skills/` |
| OpenCode | `~/.agents/skills/` | `.agents/skills/` |
| GitHub Copilot | `~/.copilot/skills/` | `.agents/skills/` |
| Antigravity | `~/.gemini/config/skills/` | `.agents/skills/` |
| OpenClaw | `~/.openclaw/skills/` | not documented |

Cursor also reads the Claude and Codex folders. In Gemini CLI, a skill in a higher tier hides a same-named skill in a lower one: workspace, then user, then extension, then built-in.

## One-line installs

```bash
# one skill from a repository, for you, into a named agent
npx skills add owner/repo --skill skill-writing-guide -a codex -g

# Gemini CLI
gemini skills install https://github.com/owner/repo.git --scope user

# GitHub CLI, pinned to a commit
gh skill install owner/repo skills/skill-writing-guide/SKILL.md --agent claude-code --pin <commit>
```

Restart the agent, or reload skills if it has a command for it, after installing.
