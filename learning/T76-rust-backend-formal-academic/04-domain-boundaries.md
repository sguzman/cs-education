**[Rust backend architecture · Formal academic edition](README.md) / 04 · Ownership and service boundaries / Entry 5 of 26**

**[← Previous](03-cancellation.md) · [Index](README.md) · [Next →](05-data-correctness.md)**

---

# 04 · Ownership and service boundaries

The movement of information among transport, domain logic and storage is a principal concern of Rust backend design. The shape of those boundaries influences both correctness and change. A useful design makes it clear which component owns a value, which rules have been checked and which errors a caller can handle.

## Borrowing and ownership

A borrowed string slice, `&str`, denotes UTF-8 text whose ownership resides elsewhere. A `String` owns its buffer. Borrowing is useful when a function only needs to inspect text during a call. When a record must outlive the request buffer, the record needs owned data or another owner whose lifetime is sufficient.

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

The type of a function's argument expresses a constraint upon its use of the supplied value. A function taking `String` can retain the buffer without another allocation. A function returning a reference must tie the output to an owner whose lifetime the compiler can check.

This choice becomes visible when a handler creates a request body buffer and passes a slice to another component. A background task cannot retain a borrow after the buffer is destroyed. Moving an owned string into the task makes the ownership transfer explicit. Cloning is another option with an allocation cost that depends on the amount of data. Shared ownership can avoid copying a large immutable buffer.

## Domain rules and transport

The responsibilities of an HTTP handler include the interpretation of request bodies, status codes and headers. A reservation rule concerns seat identifiers and whether a reservation can be made. If the rule directly depends on framework request types, using it from a command-line tool or background task becomes harder.

A domain function can accept a validated value and return a domain result. The transport layer translates incoming data and maps errors to HTTP responses. Validation of a business invariant must occur at a boundary that every caller uses. Checking only the HTTP handler leaves other entry points free to bypass the rule.

## Errors as data

The type `Result<T, E>` represents the alternatives of a successful value and an error. A typed error can distinguish invalid input, a conflicting reservation and a storage failure. Those cases can require different responses and different logging.

```rust
enum ReservationError {
    InvalidSeat,
    AlreadyReserved,
    StorageUnavailable,
}
```

An error enum exposes meaningful cases to callers. A public library may mark an enum `#[non_exhaustive]` when future variants are expected. Downstream code must then include a fallback when matching it. That choice preserves room for evolution while requiring callers to decide how to handle unfamiliar cases.

## Crate boundaries

A workspace may contain separate crates for domain rules, service composition and storage adaptation. The domain crate defines rules without depending on an HTTP framework. The service crate wires requests to the rules. The adapter translates persistence operations into the chosen database interface.

These boundaries have costs. Additional crates can complicate builds and introduce interfaces that change together anyway. Start with boundaries that reflect actual responsibilities, and split further when independent reuse or dependency control justifies the extra structure.

[The Rust Book on ownership](https://doc.rust-lang.org/book/ch04-00-understanding-ownership.html) and [recoverable errors](https://doc.rust-lang.org/book/ch09-02-recoverable-errors-with-result.html) provide the language foundations.

## Analytical synthesis

The ownership of a value and the authority to determine its validity are related design questions. A private domain type may express both, provided that its constructors preserve the stated invariant. The transport layer can then change without transferring the business rule into the HTTP framework.

---

**[← Previous](03-cancellation.md) · [Index](README.md) · [Next →](05-data-correctness.md)**
