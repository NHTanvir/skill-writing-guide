---
name: sql-migrations
description: Writes and reviews database migrations that are safe to run on a live system. Use when the user asks to add, change or review a schema migration. Don't use for writing application queries or for running migrations against a database.
---

# SQL migrations

## Steps

1. Read how the project names and orders migrations. Match it.
2. Write the change in small steps that can each be deployed alone. See [references/safe-changes.md](references/safe-changes.md).
3. Write the rollback, or say clearly that the step cannot be rolled back.
4. Check the migration against the list in the reference before you finish.

## Rules

- Never rename or drop a column in the same release that stops using it.
- Do not run the migration. Show the SQL and let the user run it.
