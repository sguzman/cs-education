**[Rust backend architecture · Reader-centered edition](README.md) / 04 · Ownership and service boundaries / Entry 5 of 26**

**[← Previous](03-cancellation.md) · [Index](README.md) · [Next →](05-data-correctness.md)**

---

# 04 · Ownership and service boundaries

A request enters as bytes and eventually becomes a decision about a reservation. Follow it through the transport, domain and storage layers with us. At each boundary, ask what the next component owns, which rules have already been checked and which failures it can meaningfully report.

## Borrowing and ownership

When a function receives `&str`, it borrows a view into UTF-8 text owned elsewhere. A `String` owns its buffer, which matters if the value must survive the request. Borrowing is useful when a function only needs to inspect text during a call. When a record must outlive the request buffer, the record needs owned data or another owner whose lifetime is sufficient.

```rust
struct Reservation {
    seat: String,
}

fn make_reservation(seat: &str) -> Reservation {
    Reservation { seat: seat.to_owned() }
}
```

The conversion allocates owned text for the record. If the caller already owns a String and no longer needs it, a function that accepts a String can move it into the record instead. The appropriate interface depends on whether callers can transfer ownership and whether the function must retain the value.

Lifetimes describe relationships between references and their owners. Adding a lifetime annotation cannot make a temporary buffer live longer. Likewise, reserving capacity does not make arbitrary future mutation safe while shared references remain live. Rust's borrowing rules protect the validity of those references.

## An interface expresses a promise

The parameter type gives a caller a useful clue about the promise being made. A borrowed view is limited by its owner's lifetime, while an owned `String` can be retained. A function returning a reference must tie the output to an owner whose lifetime the compiler can check.

This choice becomes visible when a handler creates a request body buffer and passes a slice to another component. A background task cannot retain a borrow after the buffer is destroyed. Moving an owned string into the task makes the ownership transfer explicit. Cloning is another option with an allocation cost that depends on the amount of data. Shared ownership can avoid copying a large immutable buffer.

## Domain rules and transport

Imagine using the reservation rule from a command-line tool as well as an HTTP handler. A dependency on framework request types would make that harder. A reservation rule concerns seat identifiers and whether a reservation can be made.

A domain function can accept a validated value and return a domain result. The transport layer translates incoming data and maps errors to HTTP responses. Validation of a business invariant must occur at a boundary that every caller uses. Checking only the HTTP handler leaves other entry points free to bypass the rule.

## Errors as data

A caller needs to distinguish a conflict from invalid input or an unavailable store. `Result<T, E>` gives those outcomes an explicit place in the interface. Those cases can require different responses and different logging.

```rust
enum ReservationError {
    InvalidSeat,
    AlreadyReserved,
    StorageUnavailable,
}
```

An error enum exposes meaningful cases to callers. A public library may mark an enum `#[non_exhaustive]` when future variants are expected. Downstream code must then include a fallback when matching it. That choice preserves room for evolution while requiring callers to decide how to handle unfamiliar cases.

## Crate boundaries

One possible workspace puts domain rules, service wiring and the storage adapter in separate crates. Follow the dependencies to see which changes can remain local. The domain crate defines rules without depending on an HTTP framework. The service crate wires requests to the rules. The adapter translates persistence operations into the chosen database interface.

These boundaries have costs. Additional crates can complicate builds and introduce interfaces that change together anyway. Start with boundaries that reflect actual responsibilities, and split further when independent reuse or dependency control justifies the extra structure.

[The Rust Book on ownership](https://doc.rust-lang.org/book/ch04-00-understanding-ownership.html) and [recoverable errors](https://doc.rust-lang.org/book/ch09-02-recoverable-errors-with-result.html) provide the language foundations.

## How the pieces fit

Let transport interpret the request, the domain enforce its rules and the adapter handle persistence. The types can make the handoff explicit without making every layer depend on the same framework.

---

**[← Previous](03-cancellation.md) · [Index](README.md) · [Next →](05-data-correctness.md)**
