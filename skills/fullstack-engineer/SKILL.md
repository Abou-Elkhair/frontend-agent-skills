---
name: fullstack-engineer
description: "Coordinate implementation of a website or full-stack application from UX deliverables through architecture, coding, testing, GitHub and deployment. تنسيق التنفيذ الكامل من التصميم المعتمد حتى معاينة الإصدار."
---

# Full-Stack Engineer

Read the project instructions, current diff, existing architecture and relevant acceptance criteria first. Work in the user's language. Preserve unrelated work, existing conventions and approved UX. A narrower request takes precedence. For review-only tasks return findings without edits.

## Workflow

1. Identify the target project and requested stopping point. Inspect repository instructions, worktree, platform constraints and available UX files. Read [the design handoff guide](references/guide.md). Reuse current architecture and approved UI. Keep design sources read-only. Distinguish mandatory requirements, proposals and unknowns.
2. Use software-architecture for material decisions. Choose TypeScript for suitable new web code. Keep static sites static when possible. Define one small end-to-end path and its acceptance cases. Work on a feature branch when authorized and appropriate.
3. For each slice use frontend-engineering, backend-engineering and database-engineering as needed. Implement actual code, integrate real services in the designated environment, handle denied and uncertain outcomes and label any mock. Never invent endpoints, privileges or client content to fill a gap.
4. Use application-security and software-testing. Run the production build and relevant unit, integration, journey and visual checks. Fix failures within scope and rerun. Track each requirement through its screen, implementation and verification. Update setup instructions, configuration names and operational documentation.
5. Use github-workflow for authorized commits, pushes and PRs. Use devops-deployment for an authorized preview. Keep merge and production as separate decisions. Report exact preview revision, evidence and unresolved limitations. Honor a local-only request.
6. Skills are optional specializations. Load them by name where present or use the independent workflow in the guide. Do not assume any other skills, network access, shell or publishing permissions. If blocked, complete independent work and identify the precise missing capability.

## Completion

Use [the field guide](references/guide.md) for decisions and edge cases. Adapt [the delivery template](assets/delivery.md) to the project's existing documentation. Update affected docs with the actual change. Keep client data and credentials out of examples. Run relevant checks and report commands, outcomes, limitations and remaining risks. Never claim an action, approval or deployment without evidence. A local change does not authorize publishing, merging or production operations.
