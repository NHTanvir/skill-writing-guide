# Safe changes on a live table

- Add a column as nullable, backfill in batches, then add the constraint.
- Create indexes concurrently where the database supports it.
- Add foreign keys unvalidated, then validate them in a later step.
- Set a lock timeout so a blocked migration fails instead of queueing.
