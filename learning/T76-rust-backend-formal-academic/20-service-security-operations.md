**[Rust backend architecture · Formal academic edition](README.md) / 20 · Service identity, authorization and operational configuration / Entry 21 of 26**

**[← Previous](19-performance-investigation.md) · [Index](README.md) · [Next →](21-durable-work.md)**

---

# 20 · Service identity, authorization and operational configuration

The preservation of data invariants constitutes only part of a service's contract. It also needs to decide who may perform an operation, how it obtains configuration, and what happens when a deployment changes. Security here is an architectural responsibility shared by the transport, application and storage boundaries. It is not supplied automatically by using Rust, a web framework or HTTPS.

## Identity and permission are separate decisions

Authentication establishes an identity under a specified protocol. Authorization decides whether that identity can perform a particular action on a particular resource. A valid credential for account C does not by itself authorize C to read another account's reservation. The application must bind the authenticated principal to the requested event and reservation and evaluate its policy at the appropriate boundary.

For example, `GET /reservations/123` receives a valid session for account C. A handler that loads row 123 by identifier and returns it without checking ownership permits access to any reservation whose identifier can be supplied. A safer design includes the account scope in the authorized lookup or performs an equivalent policy check before exposing the result. The exact policy may allow venue staff or administrators broader access, but those roles need explicit conditions and tests. Obscure or random-looking IDs are not an authorization rule.

An idempotency lookup is also an authorization boundary. Scope keys to the relevant principal and operation, and never return a stored response for a different account merely because the textual key matches. A background job that acts for a user needs an explicit model for whose authority it carries and whether permission is re-evaluated at execution time. Long delays, revoked roles and deleted accounts can make the answer different from the moment the job was submitted.

## Establish a trust boundary

A reverse proxy may terminate a secure transport connection and forward the request to the application. Whether the connection between proxy and application also needs protection depends on the actual network and threat model. The application must know which proxy addresses it trusts before accepting forwarded client IP or scheme headers. If it accepts such headers directly from arbitrary clients, an attacker can supply misleading values; even a trusted proxy needs a clear policy for replacing or appending headers.

Never invent authentication or cryptographic protocols. Use maintained libraries and established protocols appropriate to the deployment. Validate credentials according to the protocol and library's documented requirements, including intended audience, issuer, expiry and signature verification where relevant; the exact requirements depend on the token format and issuer. A service should not accept a token for another service merely because it is syntactically well formed. Plan key or credential rotation using the issuer's documented process, and avoid logging raw credentials.

Transport security protects traffic in transit under its configured trust assumptions. It does not make a caller authorized or sanitize logs after decryption. If the service calls another service, define the identity and permissions of that outbound call separately from the end user's identity. A broad service credential can accidentally turn the service into a confused deputy if the application does not enforce the user's authorization before acting.

## Input, output and data handling

Request bodies, headers, path parameters and stored user-generated data must be treated as untrusted wherever they influence parsing, queries or output. Use parameterized database queries for values rather than constructing SQL with user-supplied text. Identifiers and sort directions often cannot be supplied as ordinary value parameters; select them from an explicit allowlist rather than interpolating arbitrary input. Validate sizes and expected forms, and apply context-appropriate output encoding if data later appears in HTML.

A validation error should identify what the caller can fix without disclosing internal table structure or credentials. A support correlation ID can help operators find an authorized internal trace. Logs and traces should follow a data classification and retention policy: raw request bodies, access tokens and personal information should not be recorded indiscriminately. Redaction is a control to test, not a promise that every sensitive value has been recognized.

## Configuration is an input to the service

The reservation service may require a database endpoint, pool limit, request timeout, listen address and credentials. Configuration should be parsed and validated at startup where feasible: reject a negative timeout or a pool setting outside the supported range with a clear, non-secret diagnostic. Make defaults intentional. A missing production credential should not silently select a development database or disable authentication.

Secrets differ from ordinary configuration because their exposure and rotation have direct consequences. Use the deployment's established secret delivery mechanism, restrict access, avoid printing values in startup logs and error messages, and support rotation according to the credential provider's rules. Environment variables can be convenient but are visible to processes and tooling under some circumstances; choosing them requires understanding the environment rather than assuming they are universally secret. A secret manager also has availability and access-control assumptions that must be included in the operational design.

When configuration changes without a code change, record enough non-secret metadata to reproduce a behavior: configuration version or digest, feature flags, deployment revision and relevant limits. A digest of configuration is only a correlation aid; it is not proof that secret material is safe to publish, and low-entropy secrets must not be exposed through guessable representations.

## Deployment readiness and shutdown

A liveness check asks whether the platform should restart the process under its stated policy. A readiness check answers whether this instance should receive the relevant traffic. Making liveness depend on every downstream dependency can cause a fleet to restart repeatedly during an external outage; declaring readiness while the service cannot handle any work can send traffic into failure. Design checks around the real operational behavior and distinguish temporarily degraded features from total inability to serve.

During deployment, stop new admission, account for load-balancer propagation, drain tracked work for a bounded interval and handle the remainder as described in [chapter 11](11-cancellation-shutdown.md). An instance can be killed without graceful notice, so durable writes and job processing still need crash recovery. Config changes, database migrations and binary versions must be compatible across the rollout and rollback window.

## Evidence and limits

Tests may examine cross-account access, insufficient or revoked permissions, unauthenticated requests, oversized input, redaction and configuration validation. Integration tests should use the actual authorization integration where its semantics matter; a unit test with a permissive fake cannot establish that a production gateway passes trustworthy identity. Review dependencies and their configuration as well as application code, and avoid treating a dependency update alone as proof of a security property.

The [OWASP authorization guidance](https://cheatsheetseries.owasp.org/cheatsheets/Authorization_Cheat_Sheet.html), [OWASP SQL injection prevention guidance](https://cheatsheetseries.owasp.org/cheatsheets/SQL_Injection_Prevention_Cheat_Sheet.html), and [RFC 9110 authentication semantics](https://www.rfc-editor.org/rfc/rfc9110.html#section-11) provide further context. They do not replace a service-specific threat model, operational policy or review of the selected libraries.

## Analytical synthesis

The authentication of a principal establishes one fact, while authorization determines whether that principal may perform the requested operation. Trust in forwarded information and configuration introduces further obligations at deployment boundaries. Each obligation should be assigned to a component whose behaviour can be inspected.

---

**[← Previous](19-performance-investigation.md) · [Index](README.md) · [Next →](21-durable-work.md)**
