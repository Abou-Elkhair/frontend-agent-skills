---
name: frontend-engineering
description: "Build production web or native screens from Figma, UX handoffs or a design system. Implement responsive interactions, localization, accessibility, visual parity and performance. تنفيذ الشاشات المعتمدة ودعم العربية والإنجليزية وتوافق المقاسات."
---

# Frontend Engineering

Read the project instructions, current diff, existing architecture and relevant acceptance criteria first. Work in the user's language. Preserve unrelated work, existing conventions and approved UX. A narrower request takes precedence. For review-only tasks return findings without edits.

## Workflow

1. Map approved screen, state and requirement IDs to routes, components, copy, theme values, data sources and acceptance tests. Inspect actual Figma frames or exports when provided. Preserve hierarchy, content, spacing and interaction. Flag missing or conflicting design references.
2. Follow the existing rendering model, router, package manager and token source. Select static generation, server rendering or client rendering by freshness, personalization and indexing needs. Limit browser-only code to real interactions. Use typed boundary models rather than leaking transport objects into views.
3. Implement semantic controls, responsive layouts, localized content and state transitions. Preserve filters, scroll position, keyboard focus and URL history as specified. Handle pending, stale, empty, denied, failed and retry states. Prevent old responses replacing current data.
4. Integrate real endpoints when available. Mark any mock or missing service. Optimize fonts, responsive images, layout stability and initial JS. Include localized metadata, canonical links and indexing rules for public sites.
5. Run production build, type checks, interaction tests and matched screenshot comparisons. Deliver working source, route inventory, parity evidence and unresolved deviations. Never silently redesign a screen.

## Completion

Use [the field guide](references/guide.md) for decisions and edge cases. Adapt [the delivery template](assets/delivery.md) to the project's existing documentation. Update affected docs with the actual change. Keep client data and credentials out of examples. Run relevant checks and report commands, outcomes, limitations and remaining risks. Never claim an action, approval or deployment without evidence. A local change does not authorize publishing, merging or production operations.
