---
name: backend-engineering
description: "Implement API endpoints, authentication, authorization, integrations, background jobs, event handling and server-side business rules. بناء واجهات البرمجة ومنطق العمل والصلاحيات والتكاملات."
---

# Backend Engineering

Read the project instructions, current diff, existing architecture and relevant acceptance criteria first. Work in the user's language. Preserve unrelated work, existing conventions and approved UX. A narrower request takes precedence. For review-only tasks return findings without edits.

## Workflow

1. Read the permission matrix and state transitions. Map each use case to identity, allowed actors, resource ownership, current state and resulting effects. Keep unresolved privileges disabled.
2. Honor existing REST, GraphQL or server-action conventions. Specify request and response schemas, versioning, stable error codes, pagination, cache scope and compatibility before implementation. Validate at the boundary, enforce policies per resource on the server and return only needed fields.
3. Separate transport, domain rules and persistence where this simplifies change. Place coupled writes in one transaction. Define consistency, retry and duplicate-request behavior. Move slow side effects to reliable background work when justified.
4. Configure external services through injected settings. Handle timeouts, bounded backoff, partial failure, cancellation, redacted logs and correlation IDs. Keep user-facing translations separate from machine-readable error codes.
5. Deliver handlers, migrations if required, API examples and tests for normal, invalid, denied, repeated and concurrent requests. Document operational signals and fallback behavior.

## Completion

Use [the field guide](references/guide.md) for decisions and edge cases. Adapt [the delivery template](assets/delivery.md) to the project's existing documentation. Update affected docs with the actual change. Keep client data and credentials out of examples. Run relevant checks and report commands, outcomes, limitations and remaining risks. Never claim an action, approval or deployment without evidence. A local change does not authorize publishing, merging or production operations.
