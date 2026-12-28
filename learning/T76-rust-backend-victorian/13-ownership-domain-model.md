**[Victorian reading edition](README.md) / 13 · Entry 14 of 26**

**[← Previous](12-repeatable-delivery.md) · [Index](README.md) · [Next →](14-typed-errors.md)**

# 13 · Of ownership, lifetimes and the modelling of the domain

Whoever entrusts a function with a piece of text must first determine whether the function is to retain it or merely inspect it. The parser borrows or copies a portion of them, the domain examines a value, and the storage adapter may retain it while a query is sent. At each passage the question of ownership accompanies the question of meaning.

## The transfer of a value

A String owns its growable UTF-8 buffer. Moving it to another binding transfers responsibility without necessarily copying the text. The former binding can no longer be used. Cloning the String creates a separate copy of its contents.

A shared string slice borrows text from its owner. A mutable reference grants exclusive access for the duration of the borrow under Rust's aliasing rules. Non-lexical lifetimes can end a borrow at its last use. The compiler still requires the referenced data to remain valid whenever the reference is used.

In the first working paper, the validation function examines a borrowed label. The caller retains the String and may print it afterwards. The length is measured in bytes. The ASCII check makes accepted characters one byte each, though the example's rule is less restrictive than the alphanumeric constructor in the next paper.

## The duration of the claim

A lifetime annotation describes a relationship between references and owners. It cannot prolong the life of a local String which is destroyed on return. An async future may borrow an input across suspension so long as the owner remains alive. An independently spawned task has stronger lifetime requirements, and moving a reference does not make its referent owned.

Borrowing can spare an allocation while retaining a large request buffer for the sake of one small field. Copying that field may allow the buffer to be released earlier. An Arc can share a long-lived allocation, while adding shared ownership and the possibility that data remains alive longer than expected. Measure retained memory as well as copying costs.

## A value made valid at its entrance

The second paper wraps a String in a SeatLabel. The constructor first rejects emptiness, then excessive length or non-alphanumeric bytes. Only after validation does it allocate the owned value. The private field prevents callers outside the module from constructing an arbitrary label. A constructor accepting an already owned String could avoid a copy while enforcing the same rule.

The type establishes syntax. It cannot establish that the seat exists, that the caller is authorized or that the seat remains available. Those facts depend on external state and may change. A type named AvailableSeat would promise too much if it were built from an unprotected check.

## The public boundary

The reservation lab's library owns the label, book and typed errors. The book retains a clone in its map and returns an owned reservation. The result can outlive the mutex guard, at the cost of copying the label. A reference into the locked map would instead have to remain tied to the guard.

The worker module moves commands through a channel and returns results through a reply channel. Moving a command permits the sender's local input to go out of scope. A dropped reply receiver does not undo the operation. The interface must say what the caller can infer from a missing response.

A transport can translate input into a domain command. An application operation coordinates the work, and a storage adapter translates its interface into database operations. A trait may express a meaningful variation, though a concrete API can suffice. Separate crates are useful when they enforce a dependency direction or enable reuse. Their maintenance has a cost.

## Errors and unsafe assumptions

Only the relevant seat constraint should become AlreadyReserved. Another uniqueness violation or a broken connection has a different meaning. The adapter's contract must also describe timeouts, transactions and retries.

Safe Rust prevents many memory errors while leaving authorization, stale snapshots and database invariants to the design. Unsafe code requires a specific account of ownership, aliasing, initialization, lifetimes and thread access as relevant. A claim that a block has worked in tests does not establish those obligations. Prefer an existing safe abstraction when it supplies the required operation.

## Follow the value through a call

In the first paper, the caller retains its String after the validation function returns. The ampersand supplies a view into the existing allocation. The function's return value is a Boolean and contains no reference to that allocation. The caller may consequently use the original label at once. Were the function to return a slice, the compiler would require the owner to remain alive for the slice's use.

The second paper makes a small private wrapper around owned text. Its parser rejects an empty string and then checks the length and permitted ASCII bytes. The length is in bytes. Since only ASCII is accepted, each accepted character occupies one byte. This particular grammar admits more labels than the theatre may actually possess. Existence remains a separate question for the event data.

The constructor copies the accepted input into a String. A caller which already owns a suitable allocation might prefer a constructor taking a String. Such an interface transfers ownership on the successful path, and must say what happens to the input on failure. A borrowed interface may be easier to call when the text comes from a larger request buffer.

## A boundary that survives refactoring

Suppose the HTTP framework changes its request type. If the domain accepts a SeatLabel and an account scope rather than the framework's request, the parsing adapter can change without altering the rule for a reservation. A command-line tool can construct the same value. The database adapter must still translate the result of a contested write accurately.

There is a temptation to create a trait for every operation. A trait earns its place when a real variation or dependency direction calls for it. A concrete function with a small input and result may be sufficient. In either case, examine which module owns the invariant and which modules may construct or modify the value. A private field is of little assistance if another public path permits unchecked construction.

## The limits of the type

A validated label proves a proposition about its representation. It proves nothing of a caller's permission or of the current availability of a seat. Those facts can change after parsing. A type which declares a seat reserved must be constructed only after the relevant durable operation succeeds. Its name should leave room for the subsequent cancellation of the reservation.

## Working papers

The first paper borrows a string. The second constructs a validated, owned label. Both are independent examples.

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

## Authorities and related examples

- [Rustonomicon](https://doc.rust-lang.org/nomicon/)
- [Rust Book's ownership chapters](https://doc.rust-lang.org/book/ch04-00-understanding-ownership.html)
- [lifetime chapter](https://doc.rust-lang.org/book/ch10-03-lifetime-syntax.html)
- [reservation lab](../T76-rust-backend/examples/reservation-lab/README.md)
- [Contemporary edition of this chapter](../T76-rust-backend/13-ownership-domain-model.md)

---

**[← Previous](12-repeatable-delivery.md) · [Index](README.md) · [Next →](14-typed-errors.md)**
