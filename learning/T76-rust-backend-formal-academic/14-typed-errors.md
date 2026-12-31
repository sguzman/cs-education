**[Rust backend architecture · Formal academic edition](README.md) / 14 · Typed errors across service boundaries / Entry 15 of 26**

**[← Previous](13-ownership-domain-model.md) · [Index](README.md) · [Next →](15-http-contracts.md)**

---

# 14 · Typed errors across service boundaries

The value of a failure report to its caller depends upon the decision the caller can make in consequence of it. “Something went wrong” might require a retry, a corrected request, a conflict response or an alert. A raw database error may contain more detail than a client should see. Error design connects those two facts: retain enough information internally to diagnose the failure, and expose a stable contract appropriate to the layer receiving it.

## Expected outcomes and exceptional failures

Rust distinguishes a successful value from an error by means of `Result<T, E>`. `Option<T>` says a value may be absent without explaining why. Which one to use follows the interface's meaning. Looking up a reservation that may not exist might return `Result<Option<Reservation>, StoreError>`: the database operation can fail, and a successful lookup can find no row. A booking operation might instead treat a missing event as a domain-level failure because that operation cannot proceed.

Not every negative outcome is an infrastructure fault. “Seat already reserved” can be an expected contention result. A malformed seat label is a validation failure. An unavailable database prevents determining the answer. Collapsing all three into one error forces clients and operators to guess; treating every one as a panic can unnecessarily terminate a task or process.

A panic indicates an unrecoverable failure in the current execution context; depending on the build and runtime it may unwind or abort. Libraries should generally use typed errors for expected failures. Invariant violations may justify a panic in some contexts, but avoid using `unwrap` on untrusted input or ordinary network failures. Recovery after a panic is not a substitute for a correct process-level failure strategy.

## Define a vocabulary at the right boundary

A reservation operation may distinguish `InvalidInput`, `EventNotFound`, `SeatTaken` and `StorageUnavailable`. These are conceptual categories; actual Rust enums may carry identifiers or sources where appropriate. The adapter translates a database-specific uniqueness violation into `SeatTaken` **only when it identifies the relevant seat constraint**. A unique violation on an unrelated internal identifier, a serialization failure and a broken connection are different events.

The translation point is an information boundary. If every database problem becomes `StorageUnavailable` without retaining a cause, a log may not distinguish a misconfigured schema from a temporary disconnect. On the other hand, returning the driver's complete error text to an HTTP client can reveal table names, SQL and potentially sensitive input. Keep a source chain or structured internal context for authorized diagnostics; return a deliberately designed public message and stable error code.

A versioned public API should not promise that every internal failure maps to a distinct user-facing code. A finite set of documented responses is easier for clients to handle. Log detail and client detail can evolve at different rates, provided the mapping remains consistent with the contract and privacy requirements.

## Propagation and conversion

The `?` operator yields the contained value upon success and propagates an error upon failure. When error types differ, Rust's propagation machinery can use an applicable conversion, commonly provided with `From`. It does not magically infer which domain meaning should be assigned to every database error. An overly broad conversion may erase a distinction that a higher layer needs.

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

In this instance, both functions use the same error type, and the borrow ends after creating the owned output. In a service, `map_err` can add context or translate one error to another. Be precise about where a source is retained. A custom enum variant can contain a source error; the error's display text, debug representation and structured log fields should be chosen intentionally. Do not put credentials or complete request bodies into those fields.

## Decide whether a retry is safe

The classification of an error does not by itself determine whether the operation may safely be retried. A transient connection error on an idempotent read may be retryable within the remaining deadline. A client-side timeout after sending a write has an uncertain outcome: retry only under a protocol that makes repeating the same logical operation safe. A validation error generally needs corrected input, and a deterministic seat conflict will not be fixed by immediately repeating the same request.

Transaction errors are also specific. PostgreSQL serialization failures require retrying the *whole transaction* from its beginning, including the reads that led to the decision, if retrying is appropriate. Retrying only the final statement can reuse a decision made under an invalidated snapshot. Cap retries, respect the operation deadline and avoid repeating external side effects that are not part of the database transaction. Deadlocks and ambiguous commits have their own handling requirements; classify based on the driver's reliable error metadata and the application's protocol rather than matching arbitrary human-readable messages.

## Map an outcome to a transport contract

One possible mapping of reservation outcomes to HTTP responses is malformed input to `400`, unauthenticated access to `401` with the appropriate challenge, forbidden access to `403`, an unavailable event to `404`, a seat conflict to `409`, temporary overload to `503` and unexpected failure to `500`. These are choices to document in context, not a universal table. For example, an API may deliberately avoid revealing whether a protected resource exists. A server generating a `401` response must include an appropriate `WWW-Authenticate` challenge; the selected authentication scheme determines its contents.

The error body might contain a stable application code, a human-readable message and a support correlation ID. The message should not expose driver details. Do not assert that every `500` response is safe to retry or that every `409` is permanent. Clients need documented operation-specific semantics. [RFC 9110](https://www.rfc-editor.org/rfc/rfc9110.html) defines HTTP status semantics; the application defines its own error model within them.

## Evidence from an error path

An increase in reported conflicts may be examined by comparing the client's response with the service's internal classification. The spike might reflect normal competition for a popular seat, a deployment that incorrectly maps unrelated database errors to conflict, or repeated retries using fresh keys. Useful diagnostics include the stable error category, the specific constraint identifier internally, operation and trace IDs, and aggregate counts. Check that identifiers do not become unbounded metric labels; a unique request ID belongs in a log or trace, not on every metric time series.

Test each mapping at its own layer. A unit test can check that a known domain error becomes the documented response. An adapter integration test can provoke the seat uniqueness violation and a distinct unrelated violation. A request-level test can confirm that the response does not contain raw SQL. These checks support a particular contract; they do not prove that every driver failure has been modeled.

See [The Rust Book on error handling](https://doc.rust-lang.org/book/ch09-00-error-handling.html), [`Result`](https://doc.rust-lang.org/std/result/), and [PostgreSQL serialization failure handling](https://www.postgresql.org/docs/current/mvcc-serialization-failure-handling.html). The next chapters follow the API and transaction guarantees that these error categories describe.

## Analytical synthesis

An error category is valuable insofar as it supports a justified decision by the receiving layer. A conflict, a validation failure and an uncertain write may require different actions even where all three arise from a failed request. Internal diagnostic context should preserve the distinction without disclosing implementation details to the client.

---

**[← Previous](13-ownership-domain-model.md) · [Index](README.md) · [Next →](15-http-contracts.md)**
