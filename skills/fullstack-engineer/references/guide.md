# Design handoff and execution

Use the latest approved UX bundle or equivalent user-supplied material. The design library can remain in a separate repository. Never assume permission to edit it. The product repository owns implementation and release evidence.

| Input | Engineering decision |
| --- | --- |
| strategy.md, research-plan.md | Outcomes, guardrails and hypotheses. Keep unapproved ideas out of scope. |
| prd.md, backlog.csv, permissions.csv | Features, exclusions, server checks and acceptance cases |
| architecture.md, sitemap.mmd, flows.mmd, transitions.csv | Routes, navigation, state machine and recovery |
| screens.csv, wireframes.html, interaction-notes.md | State inventory, back, focus and keyboard behavior |
| ui.html, Figma, mapping.csv, handoff.md, tokens | Visual authority, component properties, assets, responsive behavior |
| handoff.json | Stable records, parent IDs, upstream versions, open decisions and approvals |

From the installed skill directory run `python3 scripts/inspect_ux.py /path/to/project/ux` for a read-only inventory of the five-plane format. Supply the project UX folder with one handoff.json under each included stage. External inputs are acceptable for a partial start. The script never imports project code. Check files and semantic conflicts manually. Treat a draft as provisional, never as approval. A handoff approved for design does not authorize publication.

## Independent workflow

- Map a requirement to route, module, data owner, permission, state and test. Keep public interfaces small. Use project tooling, inspect scripts before executing and keep a single compatible lockfile.
- For a static bilingual project gallery use approved copy and asset ratios, locale-aware URLs, responsive images and native links. Test a refreshed detail URL and back-to-filter. Avoid services the business did not request.
- For versioned reviews conditionally transition the assigned pending revision in one transaction. Preserve the draft on a conflict, reconcile ambiguous outcomes and prevent duplicate notifications. Test with synthetic roles. Keep schema changes compatible with the running version.
- Verify the resulting diff and targeted tests. Compare rendered screens with the exact reference at the same viewport, locale and state. Report data or UX deviations. If the target is a preview, verify an isolated environment, exact deployed SHA, direct routes and API health. Never substitute a local URL for a public preview.
- For authorized Git work fetch before updating, fast-forward clean tracking branches only, stage only intended paths, inspect the index, commit and push a named feature branch. Compare remote and local commit IDs. Preserve unrelated changes and pause on unresolved conflicts. Never force an update. Require approval for merge, production or billable resources.

Use the [Agent Skills specification](https://agentskills.io/specification) for folder portability.
