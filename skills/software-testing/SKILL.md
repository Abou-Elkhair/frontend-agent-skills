---
name: software-testing
description: "Write and run unit, integration, end-to-end, visual, accessibility, localization and performance tests for application changes. اختبار الوظائف والواجهات والتكاملات وتوثيق النتائج."
---

# Software Testing

Read the project instructions, current diff, existing architecture and relevant acceptance criteria first. Work in the user's language. Preserve unrelated work, existing conventions and approved UX. A narrower request takes precedence. For review-only tasks return findings without edits.

## Workflow

1. Inspect existing test commands, runtime versions and CI configuration. Establish baseline failures and map acceptance IDs to risks, preconditions, action, expected result and evidence. Prioritize loss of work, unauthorized access, broken submission and critical navigation.
2. Place deterministic rules in unit tests, storage and API contracts in integration tests, and critical cross-layer workflows in end-to-end tests. Test a bug by reproducing the failure before the fix where practical.
3. Use isolated seeded state, stable clocks and controllable service responses. Exercise real internal boundaries and use sanctioned sandboxes for external effects. Never send real notifications, orders or payments as tests.
4. Run affected suites, locale and viewport checks, accessibility and production builds as relevant. Investigate flakes and distinguish existing failures. Never weaken assertions or approve a visual baseline solely to obtain green results.
5. Produce a result matrix by commit and environment. Include exact reproduction steps, failure evidence and retest status. Mark unavailable coverage blocked or untested. Treat unresolved critical regressions as release blockers.

## Completion

Use [the field guide](references/guide.md) for decisions and edge cases. Adapt [the delivery template](assets/delivery.md) to the project's existing documentation. Update affected docs with the actual change. Keep client data and credentials out of examples. Run relevant checks and report commands, outcomes, limitations and remaining risks. Never claim an action, approval or deployment without evidence. A local change does not authorize publishing, merging or production operations.
