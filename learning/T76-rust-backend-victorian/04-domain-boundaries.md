**[Victorian reading edition](README.md) / 04 · Entry 5 of 26**

**[← Previous](03-cancellation.md) · [Index](README.md) · [Next →](05-data-correctness.md)**

# 04 · Of ownership and the bounds of the domain

A distinction familiar to the keeper of papers acquires, in the language of Rust, a singular precision. The clerk who must keep the name after the slip has been destroyed needs an enduring record. Rust gives this ordinary distinction a precise form.

## Borrowed and owned values

A string slice, written &str, is a view into text owned elsewhere. A String owns its buffer. In the reservation example below, make_reservation borrows the input and copies it into an owned field. The caller may subsequently release the original buffer. If the caller already owns a String and has no further use for it, an interface accepting that String can transfer ownership without copying the text.

A lifetime describes the relation between a reference and the data to which it may have access. No annotation can furnish a temporary value with an additional hour of existence. A background task which may continue after a request ends must own the data it needs, or share an owner whose lifetime is sufficient. Moving a short-lived reference into the task leaves its referent short-lived.

## The boundary of the domain

An HTTP handler knows about headers, status codes and request bodies. A reservation rule concerns the meaning of a seat and the circumstances in which it may be reserved. If that rule depends directly on a web framework's request type, a command-line caller or background worker must either adopt the framework or duplicate the rule.

A domain operation can instead accept a validated value and return a domain result. Every entry point then passes through the same rule. The transport translates a conflict into the documented response, while a storage failure receives a different treatment. Validation of a label's syntax does not establish that the seat exists or that the caller may reserve it.

## Errors as part of the promise

The error enum below distinguishes an invalid seat, an existing reservation and unavailable storage. A Result carries either a successful value or an error. These cases lead to different decisions. Correcting a malformed label may help, whereas repeating an unchanged request during a storage outage may only add load.

A public library may mark an enum non-exhaustive to permit future variants. A downstream match must then include a fallback. This gives the library room to evolve, while requiring callers to decide how an unfamiliar error will be handled.

## Crates and responsibilities

A workspace might contain a domain crate, a service crate and a storage adapter. The service wires the interfaces together, the domain owns the rules, and the adapter translates database operations. Each additional crate also adds a boundary to maintain. A split is useful when it controls dependencies or supports independent reuse. Where the parts change together, a module boundary may serve more simply.

## A value at the entrance

Consider a seat label which must contain a row letter followed by a number within the theatre's supported range. A parser can construct a seat value only after the syntax and range have been checked. Its fields may remain private so that callers cannot manufacture an invalid value through an ordinary public constructor. A deserializer must use the same validation path. Otherwise the apparent guarantee is lost at the very entrance where it was meant to be established.

There is a difference between an invalid label and a valid label which names no seat in a particular event. The first can be decided from the label's rules. The second requires event data. Keeping these decisions separate makes it possible to test the parser without a database and the reservation policy with a controlled event.

## An interface which permits change

A function accepting a borrowed string may copy it into its result. A function accepting an owned string can take the allocation from the caller. Choose according to the use of the value and the costs which matter, and document whether the returned object retains a borrow. A lifetime parameter describes a relationship which the compiler checks. It supplies no additional storage.

A storage adapter may translate a driver error into a service error while retaining diagnostic context for operators. Public responses should expose only the information promised by the interface. A library's non-exhaustive error type allows new cases, so a downstream caller needs a deliberate fallback. Test that fallback without making an unknown failure appear to be a successful reservation.

## Working papers

The first paper illustrates a borrowed input and an owned field. The second separates domain errors at the service boundary.

```rust
struct Reservation {
    seat: String,
}

fn make_reservation(seat: &str) -> Reservation {
    Reservation { seat: seat.to_owned() }
}
```

```rust
enum ReservationError {
    InvalidSeat,
    AlreadyReserved,
    StorageUnavailable,
}
```

## Authorities and related examples

- [The Rust Book on ownership](https://doc.rust-lang.org/book/ch04-00-understanding-ownership.html)
- [recoverable errors](https://doc.rust-lang.org/book/ch09-02-recoverable-errors-with-result.html)
- [Contemporary edition of this chapter](../T76-rust-backend/04-domain-boundaries.md)

---

**[← Previous](03-cancellation.md) · [Index](README.md) · [Next →](05-data-correctness.md)**
