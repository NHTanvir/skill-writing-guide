# Procedural steps

Instructions that read like a procedure get followed like one.

## Number the steps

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

## Imperative voice, one action per step

"Read", "run", "write", "ask". A step that does two things hides the second one.

## Make decisions explicit

Write the branch in the step: `If the file has no text layer, tell the user and stop.` A decision buried in a paragraph gets skipped.

## Say what to do

"Keep the brief to one page" works better than "don't write long briefs". Give a reason when the rule is not obvious: "Never put ticket numbers in entries; readers cannot open them."

## Close the loop

End with a check the agent can run, such as the checker or a test command, so it knows when it is done.
