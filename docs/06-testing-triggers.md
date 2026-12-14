# Testing triggers

The checker proves the folder is well formed. It cannot prove the skill fires when it should. For that, keep a list of prompts next to the skill and run it.

## The file

Copy [`assets/triggers.template.md`](../skills/skill-writing-guide/assets/triggers.template.md) to `<skill-dir>/triggers.md`. It has 10 prompts that should fire the skill and 10 that should not, including the closest misses you can think of.

## The routine

1. Install only the skill under test, in a fresh agent session.
2. Send each prompt and mark whether the skill loaded.
3. Fix the description, not the prompt, when a case fails.
4. Run the whole list again after every change to the description. A fix for one case often breaks another.

## Why keep the file

A one-off check in a chat window is gone by the next edit. A saved list is a regression test: anyone can re-run it, and a reviewer can see what the skill is meant to handle.

For automated, model-graded evaluations of skills, use a dedicated tool such as [mgechev/skillgrade](https://github.com/mgechev/skillgrade). This guide does not make model calls.
