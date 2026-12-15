---
name: database-engineering
description: "Design schemas, ERDs, constraints, transaction boundaries, indexes, data migrations, tenant isolation and recovery plans. تصميم البيانات وترحيلها ومراجعة الأداء وخطة الاستعادة."
---

# Database Engineering

Read the project instructions, current diff, existing architecture and relevant acceptance criteria first. Work in the user's language. Preserve unrelated work, existing conventions and approved UX. A narrower request takes precedence. For review-only tasks return findings without edits.

## Workflow

1. Inspect schema history, engine version, ORM and deployment order. Map data ownership, cardinality, access patterns, retention, deletion policy, tenancy and expected scale. Preserve the current engine unless a measured requirement justifies switching.
2. Produce an editable ERD and data dictionary. Make invariants explicit using types, nullability, unique keys, foreign keys and checks where supported. Establish units, currency precision, time zone semantics and intentional denormalization.
3. Design transactions and isolation for competing writers. Scope references and unique keys by tenant where needed. Choose indexes from real predicates, sorts and representative query plans. Consider write overhead and storage.
4. Implement versioned migrations using the project's tooling. Prefer expand, backfill, verify and contract. Use disposable, representative synthetic data for rehearsal. Require specific authorization, backup and recovery planning before destructive or production changes.
5. Test fresh install, upgrade, duplicate writes, invalid relationships, tenant boundaries and rollback or forward repair. Report timings, locks, verification counts and restore evidence where actually measured.

## Completion

Use [the field guide](references/guide.md) for decisions and edge cases. Adapt [the delivery template](assets/delivery.md) to the project's existing documentation. Update affected docs with the actual change. Keep client data and credentials out of examples. Run relevant checks and report commands, outcomes, limitations and remaining risks. Never claim an action, approval or deployment without evidence. A local change does not authorize publishing, merging or production operations.
