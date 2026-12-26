**[Rust backend architecture](README.md) / 04 · Ownership and service boundaries / Entry 5 of 13**

**[← Previous](03-cancellation.md) · [Index](README.md) · [Next →](05-data-correctness.md)**

---

# 04 · Ownership and service boundaries

A Rust backend has to move information between transport, domain logic and storage. The shape of those boundaries influences both correctness and change. A useful design makes it clear which component owns a value, which rules have been checked and which errors a caller can handle.

## Borrowing and ownership

A borrowed string slice, `&str`, refers to UTF-8 text owned elsewhere. A `String` owns its buffer. Borrowing is useful when a function only needs to inspect text during a call. When a record must outlive the request buffer, the record needs owned data or another owner whose lifetime is sufficient.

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

A function taking `&str` promises to use a borrowed view only within the permitted lifetime. A function taking `String` can retain the buffer without another allocation. A function returning a reference must tie the output to an owner whose lifetime the compiler can check.

This choice becomes visible when a handler creates a request body buffer and passes a slice to another component. A background task cannot retain a borrow after the buffer is destroyed. Moving an owned string into the task makes the ownership transfer explicit. Cloning is another option with an allocation cost that depends on the amount of data. Shared ownership can avoid copying a large immutable buffer.

## Domain rules and transport

An HTTP handler deals with request bodies, status codes and headers. A reservation rule concerns seat identifiers and whether a reservation can be made. If the rule directly depends on framework request types, using it from a command-line tool or background task becomes harder.

A domain function can accept a validated value and return a domain result. The transport layer translates incoming data and maps errors to HTTP responses. Validation of a business invariant must occur at a boundary that every caller uses. Checking only the HTTP handler leaves other entry points free to bypass the rule.

## Errors as data

Rust's `Result<T, E>` represents either a successful value or an error. A typed error can distinguish invalid input, a conflicting reservation and a storage failure. Those cases can require different responses and different logging.

```rust
enum ReservationError {
    InvalidSeat,
    AlreadyReserved,
    StorageUnavailable,
}
```

An error enum exposes meaningful cases to callers. A public library may mark an enum `#[non_exhaustive]` when future variants are expected. Downstream code must then include a fallback when matching it. That choice preserves room for evolution while requiring callers to decide how to handle unfamiliar cases.

## Crate boundaries

A workspace can hold a domain crate, a service crate and a storage adapter. The domain crate defines rules without depending on an HTTP framework. The service crate wires requests to the rules. The adapter translates persistence operations into the chosen database interface.

These boundaries have costs. Additional crates can complicate builds and introduce interfaces that change together anyway. Start with boundaries that reflect actual responsibilities, and split further when independent reuse or dependency control justifies the extra structure.

[The Rust Book on ownership](https://doc.rust-lang.org/book/ch04-00-understanding-ownership.html) and [recoverable errors](https://doc.rust-lang.org/book/ch09-02-recoverable-errors-with-result.html) provide the language foundations.

---

**[← Previous](03-cancellation.md) · [Index](README.md) · [Next →](05-data-correctness.md)**

