# Policy review example

Create a table with role, organization, object state, operation and permitted output fields. A reviewer may read assigned records. A submitter might see public feedback but not an internal note. Confirm the policy. Apply the same field projection to detail, list, exports, notifications and events. Do not rely on hidden controls.

Check session expiration and revoked roles using test identities. Prohibit production data in previews. Keep credentials in a managed secret store. Use redacted audit events recording the action, outcome and correlation ID. Plan retention and access to the audit trail. A passing automated report is evidence for its individual checks only.

Map relevant controls to [OWASP ASVS](https://owasp.org/www-project-application-security-verification-standard/) and [authorization guidance](https://cheatsheetseries.owasp.org/cheatsheets/Authorization_Cheat_Sheet.html). Record applicable version and exceptions.
