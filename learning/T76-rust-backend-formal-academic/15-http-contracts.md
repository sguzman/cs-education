**[Rust backend architecture · Formal academic edition](README.md) / 15 · HTTP contracts, validation and retry semantics / Entry 16 of 26**

**[← Previous](14-typed-errors.md) · [Index](README.md) · [Next →](16-isolation-transactions.md)**

---

# 15 · HTTP contracts, validation and retry semantics

An HTTP contract specifies the observable behaviour of an operation under invalid input, concurrent requests and loss of a response. An endpoint path and a JSON example are a beginning, not the whole contract. For a reservation service, a caller needs to know which identity is acting, what constitutes the same logical request, what response means a seat was reserved, and how to recover from an uncertain outcome.

## Follow a request across boundaries

The request `POST /events/42/reservations` provides a seat label and an idempotency key. Before the domain operation runs, the server needs limits on request body size and parsing work. It authenticates the caller under its chosen scheme, validates the input, and authorizes the caller for this event and operation. The exact ordering can depend on the framework and threat model, but none of those checks alone establishes availability. The storage layer must still protect the shared invariant when concurrent requests arrive.

The response should make successful creation distinguishable from rejected input, lack of authorization, a seat conflict, overload and an unexpected failure. It should document a machine-readable error code and any retry guidance. Authentication and authorization errors require care: `401` requires an applicable `WWW-Authenticate` challenge; whether a protected resource's existence is revealed is an application policy. The service should not return database exception text simply because it needs to explain an error.

A documented maximum request size applies at the point bytes enter the service. A validation function that checks the parsed string after a 500 MB body was buffered is too late to bound that memory use. Similar boundaries apply to nesting depth, decompression, query pagination and timeouts. Limits need an explicit response and should be consistent across proxies and application servers.

## Safe and idempotent are distinct

HTTP designates a method as safe when its defined semantics are essentially read-only from the client's perspective. Incidental effects such as access logging can still occur. An idempotent method has the same intended effect when repeated as when performed once; the server may still log every request, and repeated responses need not be identical. `GET`, `HEAD`, `OPTIONS` and `TRACE` are defined as safe; safe methods, `PUT` and `DELETE` are defined as idempotent. These are method semantics, not proof that a particular implementation follows them.

For example, repeating `DELETE /reservations/9` can have the same intended final effect—reservation 9 absent—even if the first response is `204` and the next is `404`, if the API defines that behavior. In contrast, sending a fresh `POST` that creates a reservation twice can produce two effects unless the application has an additional retry-safety design. A client must not assume that a non-idempotent request is safe to retry merely because it received no response. RFC 9110 discusses automatic retries and the distinction between method semantics and implementation.

## Idempotency keys are a protocol, not a header alone

In this example the key is scoped to the authenticated account and operation, and the representation of the request's meaning is recorded with its result. The representation needs a documented canonicalization: JSON whitespace and object-key order should not accidentally make semantically equivalent requests different if the contract says they are equivalent. Conversely, omitting a meaningful field can make genuinely different requests appear identical. If a digest is used as a compact representation, the service still needs a specified canonical form and an appropriate established implementation; the digest is not an authorization mechanism.

Consider these events:

1. Client C sends key K to reserve seat A7. The service atomically commits the reservation and its completed idempotency result in one local transaction.
2. The response is lost. C retries the **same logical request** with K. The service finds the completed result and returns the documented equivalent outcome, without creating another reservation.
3. C sends K with seat A8. The service detects the mismatch and rejects reuse; returning A7's success as if A8 were reserved would be incorrect.
4. Another account uses the same textual key K. Whether it is independent depends on the documented scope. A global lookup that ignores the account scope can return another user's result and create a data exposure.

Concurrent duplicate submissions need their own coordination. A unique constraint on the scoped key can establish a single durable owner, but the code must handle the loser of a concurrent insert, an in-progress owner and transaction failure. Whether a second request waits, receives an in-progress response or retries later is a contract choice. Define key retention: after expiration, the service may no longer recognize a very late retry. Effects outside the same transaction require their own provider protocol and reconciliation; a local table does not guarantee exactly-once external execution.

The [PostgreSQL transaction lab](../T76-rust-backend/examples/postgres-transactions/README.md) implements a small local `reserve_once` function and tests concurrent same-key replay and rollback. It does not implement an authenticated HTTP endpoint, canonicalize input or enforce a retention policy.

## Versions and conditional updates

Two clients may read the same reservation, alter it independently and subsequently submit conflicting changes. A version column and an HTTP entity tag can express an optimistic concurrency precondition. For example, the client reads a representation with a strong ETag, then submits an update with `If-Match` containing the value it observed. If the selected representation no longer matches, the server normally rejects the conditional request with `412 Precondition Failed` rather than silently applying it to the newer state. RFC 9110 defines precondition evaluation and exceptions; an API must choose tags and evaluation consistently with the actual selected representation.

The database must enforce the check and update together. An `UPDATE ... WHERE id = ? AND version = ?` that increments the version can implement a compare-and-update pattern. Checking the version in one query and later updating without the predicate reintroduces a race. Zero updated rows can mean a stale version, a missing object, or an authorization condition depending on the query; the application should not guess without designing how it distinguishes them. A version-based ETag is valid only if it changes whenever the representation relevant to that validator changes; a timestamp with insufficient resolution may not be a safe substitute.

## Pagination and changing data

An endpoint that returns a large collection of reservations requires both a limit and an ordering. Offset pagination is simple, but inserts or deletions between pages can cause duplicates or omissions as positions shift. A cursor based on a stable, unique ordering key can avoid some shifts; for a nonunique sort key, include a tie-breaker such as an ID. A cursor alone does not create a snapshot. If the contract promises a consistent point-in-time traversal, the storage and retention design must provide that guarantee, and long-lived database snapshots have operational costs.

A response should say whether the cursor expires, whether new items can appear during traversal, and which filters and sort order the cursor applies to. Treat opaque cursors as untrusted input: validate size and structure. If a cursor conveys authorization-relevant state, the server must still validate the caller's current permissions.

## Evolution without accidental breakage

The addition of an optional response field may be compatible with clients that ignore unknown fields, while clients that reject them may fail. Removing a field, changing its meaning or turning an optional field into a required input can break existing integrations. Write down the supported compatibility policy and test actual representative consumers. Versioning a URL does not automatically make a semantic change safe; old behavior must remain available for the promised support period.

An API deployment should also account for mixed versions of servers and database schemas. A new server that writes a field the old server cannot interpret may fail during a rolling deployment or rollback. Chapter 17 develops expand-and-contract migration. The [HTTP semantics specification](https://www.rfc-editor.org/rfc/rfc9110.html) is the primary source for method, status and conditional request semantics; the rest of this chapter describes an example application contract, not guarantees provided automatically by HTTP.

## Analytical synthesis

An HTTP contract comprises the observable consequences of repetition, competition and failure as well as the representation of a successful response. A conditional update concerns the version observed by the client, whereas an idempotency key concerns the identity of an operation. The two mechanisms may be required by the same endpoint.

---

**[← Previous](14-typed-errors.md) · [Index](README.md) · [Next →](16-isolation-transactions.md)**
