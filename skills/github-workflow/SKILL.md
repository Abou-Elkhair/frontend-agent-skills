---
name: github-workflow
description: "Manage Git and GitHub operations including clone, fetch, pull, branches, conflict resolution, selective commits, push, pull requests, merge, revert and releases. إدارة الفروع والسحب والحفظ والرفع وطلبات الدمج."
---

# GitHub Workflow

Read the project instructions, current diff, existing architecture and relevant acceptance criteria first. Work in the user's language. Preserve unrelated work, existing conventions and approved UX. A narrower request takes precedence. For review-only tasks return findings without edits.

## Workflow

1. Identify the intended repository, authorized actions, source branch, target and remote. Check repository instructions, branch protection and deployment triggers. Inspect working tree, staged changes, upstream and history. Never include unrelated edits, credentials or generated output by accident.
2. Read [the Git runbook](references/guide.md) before synchronization. Fetch the intended remote and compare local and remote commits. Pull with fast-forward only when appropriate. Preserve local commits and unresolved work. Prefer an isolated feature branch or worktree for new changes.
3. Run relevant checks and review the complete diff. Stage explicit files or hunks, inspect the staged patch and commit with the project's message convention. Stop on unrelated staged hunks until isolated. Respect hooks and signing requirements.
4. Push only an authorized named branch, validate its remote SHA, and open a PR when requested. Report checks, preview, known risks and rollback. A rejected push requires inspecting divergence. Never force-push, discard work or rewrite shared history by default.
5. Merge only with approval for that target and reviewed revision. Verify new commits, required checks, merge result and downstream deployments. Revert shared changes with a new reviewed change. Tag or publish releases only when requested.

## Completion

Use [the field guide](references/guide.md) for decisions and edge cases. Adapt [the delivery template](assets/delivery.md) to the project's existing documentation. Update affected docs with the actual change. Keep client data and credentials out of examples. Run relevant checks and report commands, outcomes, limitations and remaining risks. Never claim an action, approval or deployment without evidence. A local change does not authorize publishing, merging or production operations.
