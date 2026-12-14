# Scripts

Put work that must be exactly right, or that repeats, in a script in `scripts/` and tell the agent to run it. A script costs no context until it runs, and it does the same thing every time.

## Small command line programs

- Take arguments, not prompts: an agent cannot answer a question mid-run.
- Print the result on stdout.
- Print problems on stderr as one line that says how to fix it.
- Use exit codes the instructions can rely on: **0** success, **1** the work failed, **2** bad usage or missing input.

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

## Keep them boring

Use the standard library where you can. Say in `SKILL.md` which interpreter and version the script needs, and what to do when it is missing. Do not make the agent read the script to use it: the usage line in `SKILL.md` is enough.

## Paths

Use forward slashes and paths relative to the skill folder, so the same command works on every system.
