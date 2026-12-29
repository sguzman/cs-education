**[Rust backend architecture · Reader-centered edition](README.md) / 20 · Service identity, authorization and operational configuration / Entry 21 of 26**

**[← Previous](19-performance-investigation.md) · [Index](README.md) · [Next →](21-durable-work.md)**

---

# 20 · Service identity, authorization and operational configuration

A valid Rust program can still disclose someone else's reservation or start with unsafe operational settings. Follow the request's identity and the service's configuration through the boundaries where each decision is made.

## Identity and permission are separate decisions

Authentication establishes an identity under a chosen protocol. Authorization decides whether that identity may act on a particular reservation. A valid credential for account C does not by itself authorize C to read another account's reservation. The application must bind the authenticated principal to the requested event and reservation and evaluate its policy at the appropriate boundary.

For example, `GET /reservations/123` receives a valid session for account C. A handler that loads row 123 by identifier and returns it without checking ownership permits access to any reservation whose identifier can be supplied. A safer design includes the account scope in the authorized lookup or performs an equivalent policy check before exposing the result. The exact policy may allow venue staff or administrators broader access, but those roles need explicit conditions and tests. Obscure or random-looking IDs are not an authorization rule.

An idempotency lookup is also an authorization boundary. Scope keys to the relevant principal and operation, and never return a stored response for a different account merely because the textual key matches. A background job that acts for a user needs an explicit model for whose authority it carries and whether permission is re-evaluated at execution time. Long delays, revoked roles and deleted accounts can make the answer different from the moment the job was submitted.

## Establish a trust boundary

A reverse proxy may terminate the secure connection. The application still needs to know which proxy and forwarded information it can trust. Whether the connection between proxy and application also needs protection depends on the actual network and threat model. The application must know which proxy addresses it trusts before accepting forwarded client IP or scheme headers. If it accepts such headers directly from arbitrary clients, an attacker can supply misleading values; even a trusted proxy needs a clear policy for replacing or appending headers.

Never invent authentication or cryptographic protocols. Use maintained libraries and established protocols appropriate to the deployment. Validate credentials according to the protocol and library's documented requirements, including intended audience, issuer, expiry and signature verification where relevant; the exact requirements depend on the token format and issuer. A service should not accept a token for another service merely because it is syntactically well formed. Plan key or credential rotation using the issuer's documented process, and avoid logging raw credentials.

Transport security protects traffic in transit under its configured trust assumptions. It does not make a caller authorized or sanitize logs after decryption. If the service calls another service, define the identity and permissions of that outbound call separately from the end user's identity. A broad service credential can accidentally turn the service into a confused deputy if the application does not enforce the user's authorization before acting.

## Input, output and data handling

Treat request fields and stored user-generated text as untrusted when they influence queries or output. Bind SQL values as parameters. Identifiers and sort directions often cannot be supplied as ordinary value parameters; select them from an explicit allowlist rather than interpolating arbitrary input. Validate sizes and expected forms, and apply context-appropriate output encoding if data later appears in HTML.

A validation error should identify what the caller can fix without disclosing internal table structure or credentials. A support correlation ID can help operators find an authorized internal trace. Logs and traces should follow a data classification and retention policy: raw request bodies, access tokens and personal information should not be recorded indiscriminately. Redaction is a control to test, not a promise that every sensitive value has been recognized.

## Configuration is an input to the service

Read configuration as input. Validate the database endpoint, pool size, deadlines and credentials before accepting traffic where possible. Configuration should be parsed and validated at startup where feasible: reject a negative timeout or a pool setting outside the supported range with a clear, non-secret diagnostic. Make defaults intentional. A missing production credential should not silently select a development database or disable authentication.

Secrets differ from ordinary configuration because their exposure and rotation have direct consequences. Use the deployment's established secret delivery mechanism, restrict access, avoid printing values in startup logs and error messages, and support rotation according to the credential provider's rules. Environment variables can be convenient but are visible to processes and tooling under some circumstances; choosing them requires understanding the environment rather than assuming they are universally secret. A secret manager also has availability and access-control assumptions that must be included in the operational design.

When configuration changes without a code change, record enough non-secret metadata to reproduce a behavior: configuration version or digest, feature flags, deployment revision and relevant limits. A digest of configuration is only a correlation aid; it is not proof that secret material is safe to publish, and low-entropy secrets must not be exposed through guessable representations.

## Deployment readiness and shutdown

Keep liveness and readiness distinct. One asks whether the process should restart, while the other asks whether it should receive traffic. Making liveness depend on every downstream dependency can cause a fleet to restart repeatedly during an external outage; declaring readiness while the service cannot handle any work can send traffic into failure. Design checks around the real operational behavior and distinguish temporarily degraded features from total inability to serve.

During deployment, stop new admission, account for load-balancer propagation, drain tracked work for a bounded interval and handle the remainder as described in [chapter 11](11-cancellation-shutdown.md). An instance can be killed without graceful notice, so durable writes and job processing still need crash recovery. Config changes, database migrations and binary versions must be compatible across the rollout and rollback window.

## Evidence and limits

Use tests to examine cross-account access, insufficient permission, oversized input and redaction. Integration checks need the real authorization behavior. Integration tests should use the actual authorization integration where its semantics matter; a unit test with a permissive fake cannot establish that a production gateway passes trustworthy identity. Review dependencies and their configuration as well as application code, and avoid treating a dependency update alone as proof of a security property.

The [OWASP authorization guidance](https://cheatsheetseries.owasp.org/cheatsheets/Authorization_Cheat_Sheet.html), [OWASP SQL injection prevention guidance](https://cheatsheetseries.owasp.org/cheatsheets/SQL_Injection_Prevention_Cheat_Sheet.html), and [RFC 9110 authentication semantics](https://www.rfc-editor.org/rfc/rfc9110.html#section-11) provide further context. They do not replace a service-specific threat model, operational policy or review of the selected libraries.

## How the pieces fit

Identity, permission and trusted configuration each have their own boundary. Readiness and shutdown decisions also affect which requests reach an instance during a release.

## Reflection

The gap after a commit is easy to overlook because the main operation already succeeded. Keeping the intention to notify lets recovery continue from a fact we can verify.

---

**[← Previous](19-performance-investigation.md) · [Index](README.md) · [Next →](21-durable-work.md)**
