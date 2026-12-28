**[Victorian reading edition](README.md) / 15 · Entry 16 of 26**

**[← Previous](14-typed-errors.md) · [Index](README.md) · [Next →](16-isolation-transactions.md)**

# 15 · Of HTTP contracts, validation and the meaning of repetition

An interface, however modest its appearance, establishes a compact between the service and those who depend upon it. Its paths and field names are only the beginning. The promise must extend to malformed requests, competing changes, lost responses and the gradual alteration of the service itself.

## Reception and authority

Consider a POST to an event's reservation endpoint. The edge limits the amount of input and parsing work. The service establishes the caller's identity, validates the seat label and determines whether that caller may act for the account and event. The order can depend on the deployment and threat model. None of these steps establishes that the seat will remain free until a write commits.

A body limit applied after a 500 MB request has been buffered cannot protect the memory already consumed. Decompression, nesting and pagination have their own boundaries. The proxy and application should agree on the limits and the responses they produce.

## Safe and idempotent methods

HTTP calls a method safe when its defined semantics are essentially read-only from the client's perspective. Incidental logging can still occur. An idempotent method has the same intended effect when repeated as when performed once. The answers returned on successive occasions may differ, even where the intended effect remains the same.

GET, HEAD, OPTIONS and TRACE are defined as safe. Safe methods, PUT and DELETE are defined as idempotent. A repeated deletion may first return 204 and later 404 while leaving the resource absent in both cases. A fresh POST can create a second effect, so a missing response is insufficient reason to repeat it without an application contract.

## The key and its meaning

Scope an idempotency key by authenticated account and operation. Store a representation of the request's meaning with the outcome. If JSON whitespace and field order are immaterial under the contract, canonicalization must account for them. Omitting a meaningful field can make different requests appear equal. A digest requires a specified canonical representation and an established implementation. It grants no authority.

Suppose account C reserves A7 under key K and the transaction commits. A matching retry after a lost reply returns the recorded outcome. C's later use of K for A8 is rejected as a mismatch. Another account may use the same text independently when the scope includes the account. A global lookup could disclose C's result.

Concurrent submissions contend for the scoped key. A unique constraint can establish one durable owner, but the losing request needs a defined wait, in-progress response or retry policy. Retention determines when the service may forget a key. The PostgreSQL lab demonstrates a local function and selected concurrent cases. It does not supply authentication, canonicalization or expiration.

## Conditional changes

Two clients may read one reservation and attempt different edits. A strong entity tag and If-Match can express the version the caller observed. A failed precondition normally yields 412, subject to the rules of HTTP. The database must compare the version and update in one operation. A separate read and unconditional write reintroduce the race.

An update affecting no rows can mean a stale version, a missing object or a failed authorization predicate. The application must design how to distinguish the cases. A version-based tag is suitable only if it changes whenever the relevant representation changes.

## Pages and changes

Offset pagination can repeat or omit rows when inserts and deletions shift their positions. A cursor using a stable ordering key can reduce the problem. Include a unique tie-breaker when timestamps are equal. A cursor alone creates no snapshot. A point-in-time traversal requires a storage strategy with its own resource cost.

Bind the cursor to its filters and order, specify expiration and validate its size and structure. Recheck the caller's current authority on every page. A cursor supplied by the client remains untrusted input.

## The obligations of an evolving interface

An optional response field can be harmless to a client which ignores unknown fields and disruptive to one which rejects them. Removing a field or changing its meaning can break either. Test representative consumers and state the support period. During a rolling deployment, old and new servers may share a database. Their compatibility must be considered alongside the API's version.

## The request as a public document

A published contract should name the operation, required fields, account scope, validation rules and response categories. Include the meaning and retention period of an idempotency key. Define which fields contribute to the identity of a request and what happens when two submissions with the same key arrive together. The client should be able to distinguish the operation which is still in hand from that whose result has been entered.

Consider a response lost after a successful commit. A second submission with the original key and the same meaning may recover the stored result. A second submission with a new key asks for a new operation and may encounter a seat conflict. A reused key with a different seat is a mismatch. Exercise all three cases against the actual contract. An HTTP status alone cannot convey the entire history.

## A conditional edit

Suppose two readers receive representation version 7. The first submits an edit with a matching entity tag, and the service advances the version. The second submits its edit with the old tag. An atomic comparison and update prevents the second from silently overwriting the first. A strong validator must reflect changes to the selected representation. Authorization must still be checked when the edit is made.

## A page as a moving view

Imagine a list in descending creation order. A new reservation inserted between page requests may shift an offset and cause an old row to be repeated. A cursor containing the last ordering pair avoids that particular shift, provided the pair is stable and uniquely ordered. Deletions and changes can still alter the view. Bind the cursor to the filters and ordering, limit its size and check the account's current authority for each page.

For an evolving interface, exercise clients which ignore unknown fields and clients which reject them. A change that looks additive to the server can be incompatible with the latter. Publish a support period and test the versions which remain within it. Mixed server versions and shared storage must be included in the release rehearsal.

## Authorities and related examples

- [HTTP semantics specification](https://www.rfc-editor.org/rfc/rfc9110.html)
- [PostgreSQL transaction lab](../T76-rust-backend/examples/postgres-transactions/README.md)
- [Contemporary edition of this chapter](../T76-rust-backend/15-http-contracts.md)

---

**[← Previous](14-typed-errors.md) · [Index](README.md) · [Next →](16-isolation-transactions.md)**
