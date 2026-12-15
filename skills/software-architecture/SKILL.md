---
name: software-architecture
description: "Plan system boundaries, data flows, stack choices, technical architecture or an incremental refactor before implementation. اختيار بنية المشروع والتقنيات وتوثيق القرارات."
---

# Software Architecture

Read the project instructions, current diff, existing architecture and relevant acceptance criteria first. Work in the user's language. Preserve unrelated work, existing conventions and approved UX. A narrower request takes precedence. For review-only tasks return findings without edits.

## Workflow

1. Establish users, core transactions, content ownership, latency and availability needs, data sensitivity, growth assumptions, team skills, runtime constraints, budget and release cadence. Flag unknowns that change the decision.
2. Trace one representative task through the current code. Read dependency manifests, lockfiles, deployment config and tests. Preserve existing architecture unless evidence supports change. Identify any dependency cycles and ownership gaps relevant to this task.
3. Compare the smallest viable approach and one credible alternative. Default to TypeScript for new web code when appropriate. Use the project's existing language for maintenance. Record cost, operational burden, failure modes and what evidence would reverse the decision.
4. Define domain modules, public contracts, ownership, data lifetimes, cache invalidation, environment boundaries and external adapters. Plan errors, observability and recovery at the same time as success. Include measurable performance budgets with clearly identified assumptions.
5. Deliver an editable diagram, folder map with reasons, short architecture decision record, dependency plan and ordered vertical slices. For implementation requests build the smallest working path and exercise the critical boundary before expanding.

## Completion

Use [the field guide](references/guide.md) for decisions and edge cases. Adapt [the delivery template](assets/delivery.md) to the project's existing documentation. Update affected docs with the actual change. Keep client data and credentials out of examples. Run relevant checks and report commands, outcomes, limitations and remaining risks. Never claim an action, approval or deployment without evidence. A local change does not authorize publishing, merging or production operations.
