**[Rust backend architecture · Formal academic edition](README.md) / 13 · Ownership, lifetimes and domain models / Entry 14 of 26**

**[← Previous](12-repeatable-delivery.md) · [Index](README.md) · [Next →](14-typed-errors.md)**

---

# 13 · Ownership, lifetimes and domain models

The transfer of a value between bindings ordinarily entails a transfer of ownership. The server receives bytes in a buffer; a parser interprets them; the domain operation may outlive the parsing step; and a storage adapter may need values long enough to send a query. Rust makes these lifetimes explicit enough that a service can avoid accidental use-after-free, but the compiler does not decide which layer ought to own business rules.

This chapter moves from a single value to a service boundary. It complements [chapter 04](04-domain-boundaries.md): first we trace ownership through a request, then we consider how to encode an invariant and what an abstraction must promise its callers.

## Moving a value is a transfer of responsibility

Consider a request parser that produces a `String` containing a seat identifier. A `String` owns its growable UTF-8 buffer. Assigning that value to another binding normally moves ownership: after the move, the original binding can no longer be used. A clone made before the move provides a separate owned value. The buffer does not need to be copied merely because ownership moved; the `String` value that owns it is transferred. A `clone()` of a `String`, by contrast, creates a separate owned string with a copy of its contents.

A shared reference `&str` borrows a string slice. It provides a view into text owned elsewhere and cannot outlive the referenced data. It is often a useful parameter for code that needs to inspect text but does not need to keep it. `&mut T` grants exclusive mutable access for the duration of a borrow; `&T` allows shared access under Rust's aliasing rules. Non-lexical lifetimes often allow a borrow to end at its last use rather than at the closing brace, but the underlying rule remains that access must be valid while the reference is used.

```rust
fn valid_seat_label(label: &str) -> bool {
    !label.is_empty() && label.len() <= 12 && label.is_ascii()
}

fn main() {
    let label = String::from("A7");
    assert!(valid_seat_label(&label));
    println!("{label}"); // the function borrowed rather than consumed it
}
```

The length test is in **bytes**, as `str::len` specifies; requiring ASCII makes each accepted character one byte. This simple example is not a complete venue's seat-label policy. Its purpose is to show that validation can borrow data without acquiring its ownership. A real system must decide whether to normalize case, which characters are legal and whether equivalent representations should compare equal before it stores an identifier.

## How long must the input live?

Within a single request handler, fields may be borrowed from a temporary JSON buffer to avoid unnecessary allocation. But a background operation that may continue after the handler returns cannot safely borrow a buffer that the handler will drop. The service can instead move an owned request into that operation, or put genuinely shared long-lived data behind an appropriate owner such as `Arc`. The choice should follow the required lifetime; cloning everything can conceal an unclear ownership model and add unnecessary allocations, while borrowing everywhere can make an API impossible to use beyond its caller's scope.

A lifetime annotation describes a relationship; it does not extend the lifetime of a value. For example, a function returning a slice from its input can say that its output is valid no longer than that input. Returning a reference to a local `String` is invalid because the local owner is dropped at return. In an asynchronous function the returned future can hold borrowed inputs across suspension. That is fine while the owner stays alive, but it may not meet the bounds of a separately spawned Tokio task. Chapter 09 explains why moving a reference into `async move` does not make the referred-to value owned.

The use of `Arc` does not in itself provide either a deep copy or mutable access. Cloning an `Arc<T>` adds a shared owner of the same allocation. The contained type must have the necessary thread-safety properties for its intended use. Mutating shared state requires an appropriate synchronization or interior-mutability strategy; the best strategy can instead be to avoid shared mutable state altogether.

## Construct valid domain values

A raw string admits empty, excessively long and otherwise invalid seat labels. A domain type can put validation at construction:

```rust
#[derive(Debug, Clone, PartialEq, Eq)]
struct SeatLabel(String);

#[derive(Debug, PartialEq, Eq)]
enum SeatLabelError { Empty, Invalid }

impl SeatLabel {
    fn parse(raw: &str) -> Result<Self, SeatLabelError> {
        if raw.is_empty() { return Err(SeatLabelError::Empty); }
        if raw.len() > 12 || !raw.bytes().all(|b| b.is_ascii_alphanumeric()) {
            return Err(SeatLabelError::Invalid);
        }
        Ok(Self(raw.to_owned()))
    }
    fn as_str(&self) -> &str { &self.0 }
}
```

The tuple field is private within its module in an actual module design; public code should receive a validated constructor and read-only accessor, not a public field it can fill arbitrarily. The constructor allocates an owned `String` after checking the borrowed input. That cost buys an independent value that can be stored or moved. If the input is already owned, a separate constructor accepting `String` may avoid the copy, but it needs the same invariant checks.

Types protect only the invariant they encode. A syntactically valid seat label does not prove that the seat exists, that the user is authorized to reserve it or that it is still available. Existence and availability depend on external state and can change between a check and a write. Database constraints and transaction design remain necessary. Avoid naming a type `AvailableSeat` if its availability was checked before an unprotected race and can become stale immediately.

## Layering without smuggling assumptions

One possible direction of dependency places the application and domain between transport and persistence adaptation. The HTTP layer converts request data into a domain command, the application operation coordinates its dependencies, and the adapter translates database details into the operation's interface. A port may be a Rust trait or a concrete API; a trait is useful when it represents a meaningful variation, not simply because a design diagram has boxes.

Suppose that a storage interface promises `reserve(event, seat)` returns either a reservation or `AlreadyReserved`. Its implementation must define which uniqueness violation maps to that domain error. A violation of a different constraint, or a connection failure, cannot safely be rewritten as “seat already reserved.” The interface also needs to document transaction, timeout and retry assumptions. An abstraction that hides these facts can make a call site look simpler while making correctness harder to reason about.

Separate input shape from trust. JSON deserialization can tell you that a field is a string, not that the caller can act for an account. Authentication establishes a principal through a chosen mechanism; authorization decides whether that principal can perform this operation on this resource. These checks need a clear owner and must be enforced on every relevant path, including non-HTTP callers.

The [reservation lab](../T76-rust-backend/examples/reservation-lab/README.md) provides a complete program with this ownership pattern and a local concurrency check. Its in-memory book is intentionally not durable.

## Follow the public API through the lab

The file `src/lib.rs` in the reservation lab defines `SeatLabel`, `ReservationBook` and `ReserveError`. The label's inner string is private. A caller uses `SeatLabel::parse` to obtain a valid value, then passes ownership of that value to `reserve`. The book retains a clone in its map and returns an owned reservation. This keeps the returned result independent of the mutex guard, at the cost of copying the label's string.

The `worker` module owns a different boundary. Its command channel transfers a command to a worker thread, and a reply channel carries the result back. Moving the command into the channel allows the sender's local input to go out of scope. The response can outlive the lock guard used by the book. The module still depends on the library's public types, so changes to those types can affect the worker.

A caller that needs to inspect a label without retaining it can borrow `&str`. A caller that needs to queue an operation after the current stack frame ends needs an owner or another lifetime arrangement that keeps the data valid. Choosing a borrowed return value from inside a locked map would tie access to the guard's lifetime. Returning an owned snapshot avoids keeping the lock held by the caller, while the snapshot can become stale after the lock is released.

## Reviewing unsafe assumptions and costs

Memory-safety guarantees in safe Rust do not establish the freshness of snapshots, the validity of authorization or the presence of a database constraint. `unsafe` code adds a narrower obligation: each unsafe block and API must uphold the invariants required by the operations and any unsafe trait implementations. A comment saying “safe because it works” is not enough; it should explain ownership, aliasing, lifetimes, initialization and thread access as relevant. Avoid creating a broad unsafe abstraction when a safe library already supplies the operation. Use the [Rustonomicon](https://doc.rust-lang.org/nomicon/) as background, not as a substitute for reviewing the particular invariants.

An allocation tradeoff is also a measurement question. Borrowing a request body can save a copy but retain a large buffer while one tiny field remains in use. Copying the field can let the buffer be freed earlier. An `Arc` avoids copying the allocation but adds shared ownership and can keep data alive longer than expected. Measure allocations and peak retained memory on representative inputs before treating “zero copy” as automatically cheaper.

The [Rust Book's ownership chapters](https://doc.rust-lang.org/book/ch04-00-understanding-ownership.html) and [lifetime chapter](https://doc.rust-lang.org/book/ch10-03-lifetime-syntax.html) give the language rules behind these examples. The verification record distinguishes compiled lab code from uncompiled chapter snippets; the example's simple validation is educational, not a security policy.

## Analytical synthesis

Ownership determines which value remains available after a transfer, and borrowing determines the period over which a reference may be used. The validity of a seat label is a further property that the domain type must enforce. Keeping these propositions distinct permits the interface to express each obligation precisely.

---

**[← Previous](12-repeatable-delivery.md) · [Index](README.md) · [Next →](14-typed-errors.md)**
