**[Victorian reading edition](README.md) / 02 · Entry 3 of 26**

**[← Previous](01-futures.md) · [Index](README.md) · [Next →](03-cancellation.md)**

# 02 · Of the common register and its locks

There is a small but consequential interval between consulting a common register and making an entry therein. The question concerns the compass of the clerk’s exclusive charge, and the length of time for which that charge must endure.

## Ownership and the guard

An Arc gives several owners access to the same allocation. To clone the Arc is to add an owner, without copying the underlying value. The thread-safety of that value still matters. An Arc by itself does not grant permission to mutate it freely.

A mutex gives its guard exclusive access until the guard is dropped. In the counter example below, the increment takes place while the guard is held. The guard leaves scope when the function returns. The example treats a poisoned lock as a failure and assumes the counter will not overflow. A service must decide what it will do when either assumption is false.

A read-write lock admits several readers or one writer. Its benefit depends on the duration and frequency of those accesses. An atomic counter can serve an independent statistic, provided the increment is an atomic read-modify-write operation. Two separate atomic operations, one to read and one to write, may still lose an increment. Relaxed ordering can be sufficient for an independent statistic, while publication of unrelated state requires a suitable ordering argument.

## The interval that must be protected

Suppose two clerks each read that A7 is free, release the register, and then enter their respective names. Every individual access may have been protected, yet the rule of one reservation per seat has been broken. The check and the insertion must therefore lie within the same protected interval, lest the very fact upon which the second act depends be altered in the meantime. Conversely, there is little reason to hold the lock while formatting a response after the decision is complete.

The compiler prevents data races in safe Rust, but a stale decision remains a logical possibility. The process-local reservation lab places the check and insertion under one mutex. Other processes do not share that mutex and must rely on an appropriate database constraint.

## Leaving the room before the letter is sent

The second example copies a name while holding the guard, then releases the guard before awaiting publication. If publication were a network operation, other callers could meanwhile use the register. The copy is a snapshot. It may no longer be current when the publication finishes.

Where freshness matters, a version can accompany the value. A task reads both, computes outside the lock, and then checks the version and writes under the same lock. Every relevant update must advance the version, and reuse or wraparound requires care. A failed comparison demands a fresh decision.

An async mutex permits a task to await acquisition without blocking a worker thread. Holding it through a slow operation may still serialize every caller. For a cache miss, a per-key in-flight record can let one task load the value while others await it. Failure and cancellation must complete or remove the record, lest the waiting callers be left indefinitely. This coordination remains local to the process.

## The scope of the guard

In the counter paper, follow the declaration of the guard and the expression which changes the count. The lock remains held until the guard is dropped. A small block can make that interval visible. If an early return occurs, ordinary scope-based destruction releases the guard. A poisoned standard mutex reports that a panic occurred while the lock was held. Recovering the contained value requires a judgment about the invariant which may have been interrupted.

Consider a ledger with a count and a set of occupied seats. Making the count atomic and protecting the set with a mutex does not make a joint update atomic. An observer might see the new count and the old set. If the pair must agree at every observation, protect their relationship within one appropriate synchronization boundary or design a protocol which explicitly permits intermediate states.

## When the work outlives the guard

Suppose a task copies a record and sends a notice after releasing the lock. The copy allows other tasks to proceed, but the record may change while the notice is in transit. If the notice describes the earlier event, include its revision and time. If it claims to describe the present state, decide how that claim is to be checked. A fresh check can itself become stale immediately afterward.

Try the versioned update with two tasks that read the same revision. The first commits an update and advances the revision. The second must reject its stale comparison and reconsider the operation. A version that changes only on some relevant writes cannot provide this protection. The same caution applies if identifiers or revisions are reused.

## Working papers

The first paper protects an increment. The second illustrates taking a snapshot before an asynchronous publication.

```rust
use std::sync::{Arc, Mutex};

fn increment(counter: &Arc<Mutex<u64>>) {
    let mut value = counter.lock().expect("counter lock poisoned");
    *value += 1;
}
```

```rust
use std::sync::Mutex;

async fn publish_name(name: &Mutex<String>) {
    let snapshot = {
        let guard = name.lock().expect("name lock poisoned");
        guard.clone()
    };
    publish(snapshot).await;
}

async fn publish(name: String) {
    // Stand-in for an asynchronous I/O operation.
    println!("{name}");
}
```

## Authorities and related examples

- [Tokio's shared-state discussion](https://tokio.rs/tokio/tutorial/shared-state)
- [The Rust Book](https://doc.rust-lang.org/book/ch16-03-shared-state.html)
- [reservation lab](../T76-rust-backend/examples/reservation-lab/README.md)
- [Contemporary edition of this chapter](../T76-rust-backend/02-shared-state.md)

---

**[← Previous](01-futures.md) · [Index](README.md) · [Next →](03-cancellation.md)**
