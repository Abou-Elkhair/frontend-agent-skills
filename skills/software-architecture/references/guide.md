# Choosing boundaries

| Signal | Starting point | Reconsider when |
| --- | --- | --- |
| Bilingual portfolio and client-side inquiry link | Static content, locale routes, typed content schema | Editors require workflow or messages must be persisted |
| Team dashboard with approvals | Single deployable application, feature modules, relational persistence | Independent scaling or compliance boundaries justify separation |
| Long-running report export | Durable job record and worker, bounded retries, progress UI | Volume or provider limits require queue isolation |

Keep UI dependencies pointing toward stable domain contracts. A feature may own its handlers, policy, persistence adapter and tests. Extract shared code after multiple callers demonstrate the same semantics. Avoid a repository layer that merely renames ORM calls. Prefer a functional core for complex decisions and small adapters for clocks, persistence and external effects.

For a review workflow, define who can transition a particular revision, which state change must be atomic and how stale reviewers learn about it. Identify trust boundaries on the diagram. Measure API latency separately from frontend rendering. Record a rollback path and migration compatibility before replacing a module.

Use [C4](https://c4model.com/) for diagrams and [architecture decision records](https://adr.github.io/) for decision history.
