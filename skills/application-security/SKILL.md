---
name: application-security
description: "Implement secure defaults and review defensive application controls in owned code, including access policies, privacy and secrets handling. تطبيق الضوابط الدفاعية وحماية بيانات العملاء وأسرار المشروع."
---

# Application Security

Read the project instructions, current diff, existing architecture and relevant acceptance criteria first. Work in the user's language. Preserve unrelated work, existing conventions and approved UX. A narrower request takes precedence. For review-only tasks return findings without edits.

## Workflow

1. Establish the authorized codebase and intended policy. Document sensitive data, retention, trust boundaries, service identities, roles and deployment environments. Avoid collecting real secrets or customer data.
2. Use maintained framework authentication and session controls. Apply least privilege and deny unspecified access. Enforce authorization at the trusted service for each action, resource and tenant. Include exports, background jobs and cached responses.
3. Validate data types and limits, use parameterized storage access, context-appropriate output handling and framework protections for requests. Prefer established libraries for cryptography. Scope client-visible configuration separately from server credentials.
4. Review declared dependencies, lockfiles, supported versions, logging, secret storage and environment separation using official guidance. If a secret appears exposed, avoid repeating it and coordinate authorized rotation. Keep sensitive material out of diffs, tests and logs.
5. Implement requested defensive changes and verify using expected allow/deny cases on isolated fixtures. Document policy, evidence, residual gaps and owner. Keep work defensive. Do not probe live services or generate exploit steps.

## Completion

Use [the field guide](references/guide.md) for decisions and edge cases. Adapt [the delivery template](assets/delivery.md) to the project's existing documentation. Update affected docs with the actual change. Keep client data and credentials out of examples. Run relevant checks and report commands, outcomes, limitations and remaining risks. Never claim an action, approval or deployment without evidence. A local change does not authorize publishing, merging or production operations.
