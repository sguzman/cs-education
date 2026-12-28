**[Victorian reading edition](README.md) / 20 · Entry 21 of 26**

**[← Previous](19-performance-investigation.md) · [Index](README.md) · [Next →](21-durable-work.md)**

# 20 · Of identity, authority and the ordering of operations

At the public entrance of the service, a request may present itself in the most irreproachable form and yet come from a person without authority to make it. A request may be perfectly formed and yet concern a reservation which belongs to another account. The design must distinguish the identity of the caller from the permission to perform the particular action.

## The authority of a request

Authentication establishes a principal by a defined and verified means. Authorization asks whether that principal may perform this operation upon this resource. A valid identity token confers no universal permission. The particular action and the particular resource remain to be examined. Validate the token according to the configured issuer, audience, signature and time requirements. Do not accept an account identifier in a request body as proof of ownership. Derive or check account scope against the principal and enforce the rule on reads as well as writes.

An endpoint which retrieves a reservation by its identifier alone may disclose another account's record. Scope the lookup to the authorized account or enforce an equivalent policy at the data boundary. Test a caller who possesses a real identifier from a different account. Include list, update and cancellation paths, where an overlooked route can undo the care bestowed upon creation.

## The limits of trust

A reverse proxy may supply information about the original connection. Such information is trustworthy only when the deployment ensures that requests arrive through a configured trusted proxy and that the relevant headers are controlled there. Direct access to the application can otherwise permit a caller to invent the same headers. Protect transport with TLS at the appropriate boundaries and document where it terminates.

Treat input as data throughout its passage. Bound request sizes, validate types and allowed values, and use parameterized queries for values. A dynamic sort column cannot ordinarily be supplied as a value parameter. Select it from an explicit allowlist of known SQL expressions. Encode output for the context in which it is placed. Avoid placing secrets, bearer tokens or unnecessary personal records in logs.

## Configuration and change

A missing secret or an invalid deadline should be discovered at startup when possible. Validate configuration as a whole, including relationships such as a pool limit and the maximum number of admitted operations. Supply secrets through the deployment's protected mechanism and arrange rotation with an overlap or other tested transition. A rotation that succeeds in the secret store can still strand a process holding an old credential.

Readiness answers the question whether an instance should receive traffic. Liveness concerns the health of the process which is already running. A transient dependency outage may warrant removing readiness without repeatedly restarting the process. During shutdown, stop admitting new work, allow a bounded interval for in-flight operations, and preserve durable work for recovery. Explain what happens to requests whose response is lost after commit.

## Evidence for the boundary

Exercise invalid, expired and wrongly scoped credentials, cross-account identifiers, overlarge bodies, unexpected sort values and missing configuration. Test trusted and untrusted proxy paths according to the actual deployment. Verify that logs remain useful without disclosing credentials. A passing test of a policy function cannot establish that every route invokes it. Inspect route integration and test the deployed trust boundaries as well.

Security depends upon assumptions about the surrounding system. Record which components are trusted, which are exposed and who can change configuration. Revisit the assumptions when a new client, proxy or administrative interface is introduced.

## A request across the threshold

Let a valid principal for account A request a reservation belonging to account B. A successful signature check establishes the identity asserted by the trusted issuer. It supplies no permission for B's record. The lookup or policy layer must reject the access without revealing information which the public contract reserves to B.

Consider also a client who supplies a sort expression containing SQL syntax. A value parameter is appropriate for a seat label, while the choice of sort expression must come from the service's own allowlist. Reject an unknown choice. Test the actual route with both values, and ensure that the same rule applies to administrative paths exposed to callers.

During a credential rotation, observe the behavior of an instance which has not yet received the new secret. A tested overlap or coordinated restart can avoid a sudden loss of database access. During a rolling shutdown, readiness may take time to propagate. The application must therefore enforce its own admission state while the routing system catches up. Record what became unready, what drained and what remains uncertain.

## Authorities and related examples

- [OWASP authorization guidance](https://cheatsheetseries.owasp.org/cheatsheets/Authorization_Cheat_Sheet.html)
- [OWASP SQL injection prevention guidance](https://cheatsheetseries.owasp.org/cheatsheets/SQL_Injection_Prevention_Cheat_Sheet.html)
- [RFC 9110 authentication semantics](https://www.rfc-editor.org/rfc/rfc9110.html#section-11)
- [Contemporary edition of this chapter](../T76-rust-backend/20-service-security-operations.md)

---

**[← Previous](19-performance-investigation.md) · [Index](README.md) · [Next →](21-durable-work.md)**
