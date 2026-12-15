# Safe evolution example

To add review history, preserve existing status reads. Introduce a separate event table with submission, tenant, revision, actor, timestamp and event type. For existing records without provenance label the initial snapshot explicitly. Do not invent historical reviewers.

Backfill by stable cursor in bounded resumable batches. Compare expected versus actual keys and verify a second run is harmless. Start writing through the new path while the previous application remains compatible. Retire old columns in a later approved change only after all readers have migrated. An application rollback should still read valid data. A reverse migration that loses new records requires a separate recovery plan.

For a queue filtered by tenant and state and sorted newest-first, compare a composite index ending with time and unique ID against the current plan. Validate pagination under tied timestamps. For document stores document the atomic unit and how duplicated values converge.

Check engine-specific [PostgreSQL constraints](https://www.postgresql.org/docs/current/ddl-constraints.html) and [transactions](https://www.postgresql.org/docs/current/transaction-iso.html) or equivalent current vendor references.
