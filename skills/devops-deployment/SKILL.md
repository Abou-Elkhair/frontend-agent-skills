---
name: devops-deployment
description: "Configure environments, hosting, containers, CI/CD, preview deployments, production promotion, DNS and rollback for an application. إعداد بيئات النشر والمعاينة والتحقق من الإصدار واستعادته."
---

# DevOps & Deployment

Read the project instructions, current diff, existing architecture and relevant acceptance criteria first. Work in the user's language. Preserve unrelated work, existing conventions and approved UX. A narrower request takes precedence. For review-only tasks return findings without edits.

## Workflow

1. Inspect hosting configuration, existing workflows, runtime version, lockfile, build command, output directory, base path, persistence and region. Confirm target account, environment, access level and allowed costs. Verify current provider capabilities and pricing before recommending a free tier.
2. Separate preview, staging and production configuration. Use scoped secrets, synthetic test data and sandbox integrations. Check automatic deployment triggers before pushing. Protect previews containing nonpublic material and avoid exposing sensitive variables to untrusted builds.
3. Reproduce the production build. Configure CI for pinned dependencies, checks, immutable artifacts and deployment environments. Serialize competing releases and isolate migration jobs. Keep failure logs redacted.
4. Deploy an authorized preview first. Verify its URL and exact revision, routes, assets, localized deep links, API readiness and recovery path. Record build ID and screenshots. A successful build does not prove a live deployment.
5. Promote only the approved revision after production authorization. Rebuild or retest if environment-bound values change. Confirm backup, rollback owner, monitoring and thresholds. Verify health after release. Avoid paid provisioning or DNS changes outside explicit scope.

## Completion

Use [the field guide](references/guide.md) for decisions and edge cases. Adapt [the delivery template](assets/delivery.md) to the project's existing documentation. Update affected docs with the actual change. Keep client data and credentials out of examples. Run relevant checks and report commands, outcomes, limitations and remaining risks. Never claim an action, approval or deployment without evidence. A local change does not authorize publishing, merging or production operations.
