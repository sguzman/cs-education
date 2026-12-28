**[Victorian reading edition](README.md) / 14 · Entry 15 of 26**

**[← Previous](13-ownership-domain-model.md) · [Index](README.md) · [Next →](15-http-contracts.md)**

# 14 · Of the several kinds of error at a service boundary

An error earns its place in an interface by informing its recipient what course of action remains open. The caller of a reservation operation may correct a label, choose another seat, wait for a dependency or recover the outcome of an uncertain write. Where every failure bears the same name, the recipient must make these several decisions by conjecture.

## The vocabulary of the boundary

Rust's Result contains a successful value or an error. Option describes the presence or absence of a value without assigning a reason. A successful lookup can find no reservation, so Result<Option<Reservation>, StoreError> can distinguish absence from a failed query. An operation which requires an existing reservation may instead treat absence as a domain error.

A seat conflict can be an expected outcome under ordinary competition. A malformed label is a validation failure. A database outage prevents the service from establishing the answer. A panic has different consequences, which depend on the runtime and build configuration. Routine negative outcomes deserve explicit handling.

## Follow the conversion

The working paper defines an empty-label error. require_label returns a borrowed slice on success. The question mark in first_label propagates the error if validation fails, and the successful path copies the slice into an owned String. The caller receives an independent value. Error conversion through the question mark requires compatible error types or an appropriate conversion.

At a storage boundary, retain the structured cause for authorized diagnostics. Map a particular constraint violation to a seat conflict only after identifying the constraint. A failure of the idempotency key or a different foreign key cannot safely be given the same meaning. A storage timeout may also leave the outcome uncertain.

## From domain outcome to HTTP

The transport maps stable domain categories to documented responses. A malformed input may receive a client error, a seat conflict a conflict response, and an unexpected storage failure a service error. The chosen contract determines the precise mapping. A 401 response requires an applicable authentication challenge.

An error body can carry a stable code, a useful message and a support identifier. Raw SQL, credentials and internal exception details should remain outside the response. Neither a 500 nor a 409 by itself determines whether a retry is safe. The operation's idempotency and the state of its effects matter.

## Evidence for the mapping

Suppose conflicts suddenly increase. Competition for a popular seat is one explanation. A release which maps every database error to conflict is another. Repeated submissions with fresh keys provide a third. Compare categorized counts, traces and the structured constraint information retained internally.

A unit test can check the response for a known domain error. An adapter test can provoke the seat constraint and a different violation. A request-level test can confirm that internal SQL is not exposed. A unique request identifier belongs in an appropriately controlled log or trace, where it can aid investigation, rather than in an unbounded metric label.

Serialization failures require a new transaction and a fresh decision. A connection lost during commit requires recovery of an uncertain result. These two errors may both interrupt a request, but their evidence and safe next steps differ.

## Distinguishing absence from failure

Consider a lookup with two outer outcomes, success and storage failure. Within success there may be a reservation or no reservation. A nested Result and Option can express the three cases. If the handler treats the storage failure as absence, it may tell the caller that a reservation has disappeared when the service has merely lost contact with storage.

The small parser paper returns a borrowed slice from require_label. The caller's first_label uses the question mark to leave early on an error and copies the successful slice into a String. The lifetime of the slice is tied to the input. The returned String owns its contents, so the caller need not retain the original text. The compiler checks the error conversion when the two functions use different error types.

## A translation at the database door

Suppose a driver reports a unique violation. Examine the structured constraint name or other documented identifying information before translating it. The seat constraint denotes a contest for the seat. A violation of the idempotency key denotes a contest for the request record, and may require reading its existing outcome. An unexpected constraint failure may indicate a defect. Treating all three as a seat conflict would obscure the evidence.

Retain the underlying cause where operators can examine it, with appropriate redaction. Give the caller a stable category and a correlation identifier. Decide separately whether a retry is safe. A transient error before a write and a lost connection during commit can look alike at the transport layer while leaving quite different obligations for recovery.

## A table of decisions in words

For an invalid label, the caller can change the input. For an occupied seat, the caller can choose another seat or accept the recorded conflict. For a known serialization abort, the service may retry the entire transaction within its deadline. For an unknown commit outcome, the caller should recover through the original scoped key. For an unfamiliar error, preserve the uncertainty and provide a support path. Test each translation and its fallback at the boundary where the original information is available.

## Working papers

The paper traces an error through a borrowed result and into an owned string.

```rust
#[derive(Debug, PartialEq, Eq)]
enum ParseError { Empty }

fn require_label(raw: &str) -> Result<&str, ParseError> {
    if raw.is_empty() { Err(ParseError::Empty) } else { Ok(raw) }
}

fn first_label(raw: &str) -> Result<String, ParseError> {
    let label = require_label(raw)?;
    Ok(label.to_owned())
}
```

## Authorities and related examples

- [RFC 9110](https://www.rfc-editor.org/rfc/rfc9110.html)
- [The Rust Book on error handling](https://doc.rust-lang.org/book/ch09-00-error-handling.html)
- [`Result`](https://doc.rust-lang.org/std/result/)
- [PostgreSQL serialization failure handling](https://www.postgresql.org/docs/current/mvcc-serialization-failure-handling.html)
- [Contemporary edition of this chapter](../T76-rust-backend/14-typed-errors.md)

---

**[← Previous](13-ownership-domain-model.md) · [Index](README.md) · [Next →](15-http-contracts.md)**
