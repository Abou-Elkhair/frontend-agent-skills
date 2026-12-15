# Review a specific revision

Example only. A reviewer returns a pending submission with an expected revision and a nonempty reason. Derive actor and organization from the authenticated context. Verify assignment and state. Update the matching revision conditionally. Save decision, history and any event for later delivery in one transaction. On a conflict reload current state without overriding the later decision.

Use a request key scoped to principal and operation for retriable commands. Bind it to the request payload. Replay the recorded outcome for a matching repeat. Reject reuse with different input. Provide a status lookup after an uncertain timeout. Keep downstream consumers idempotent.

For file intake define supported types, limits, private storage and a lifecycle. For messages use sandbox providers in tests. For webhooks follow the vendor's official validation mechanism and deduplicate deliveries. Separate read freshness requirements from write consistency.

Consult [OpenAPI](https://spec.openapis.org/oas/latest.html) and [HTTP semantics](https://www.rfc-editor.org/rfc/rfc9110).
