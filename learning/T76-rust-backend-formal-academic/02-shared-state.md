**[Rust backend architecture · Formal academic edition](README.md) / 02 · Shared state, locks and ownership / Entry 3 of 26**

**[← Previous](01-futures.md) · [Index](README.md) · [Next →](03-cancellation.md)**

---

# 02 · Shared state, locks and ownership

Where several tasks have access to shared state, the service must determine which changes are required to occur together. A counter is simple. A cache is more demanding because lookup, loading and insertion may overlap with other requests. The right synchronization strategy follows from the invariant the service needs to preserve.

## Ownership and access

The type `Arc<T>` provides reference-counted shared ownership of a value. Cloning an Arc creates another owner of the same allocation without copying the underlying value or granting arbitrary mutable access. The thread-safety properties of the Arc remain dependent upon those of its contained type.

A mutex affords exclusive access for the duration of a guard, and the guard releases the lock upon being dropped. A read-write lock permits multiple readers or one writer. The relative merits of these mechanisms depend upon the access pattern and degree of contention, since prolonged read locks may themselves delay writers.

```rust
use std::sync::{Arc, Mutex};

fn increment(counter: &Arc<Mutex<u64>>) {
    let mut value = counter.lock().expect("counter lock poisoned");
    *value += 1;
}
```

The guard returned by the lock provides access to the protected number. The increment takes place during the guard's lifetime, and the guard is dropped upon return from the function. The example assumes that overflow does not occur and treats poisoning as a failure. Production code must determine how each condition is to be handled.

An atomic integer supports operations such as an indivisible increment without a mutex around a separate read and write. A read followed by a write does not in itself constitute an atomic increment. The required read-modify-write operation and memory ordering must be chosen in accordance with the invariant. Relaxed ordering may suffice for an independent statistics counter, although it does not publish unrelated state.

## Choosing a synchronization boundary

Suppose that a handler increments a request counter and then reads a cached value. If the count alone is relevant, an atomic increment may suffice. If the count and cache entry must change together, separate atomic operations do not make the pair indivisible. A mutex covering the combined state expresses the latter invariant more directly.

The scope of the lock should encompass the smallest operation that must appear indivisible to other users of the same lock. Formatting a response or awaiting a network operation while holding it increases contention without necessarily protecting further shared state. Premature release may nevertheless invalidate a decision before the corresponding update.

Safe Rust prevents many data races through its type system. A logical race may still arise when a task checks a value under a lock, releases the lock and subsequently acts upon a decision that another task has rendered obsolete.

## Locks across suspension

A guard retained across an await may exclude other tasks from the protected state throughout an I/O wait. A blocking mutex presents an additional risk if its acquisition blocks an executor worker. Should the holder require that worker to resume and release the lock, progress may cease.

One means of limiting the critical section is to extract the data required for an external operation while the lock is held, release the guard and thereafter await the operation.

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

The inner scope exhibits the lifetime of the guard. Publication is awaited only after the guard has been released. The illustrative publication function prints the value, whereas an actual implementation might perform I/O. The snapshot may meanwhile become stale, and correctness may require a version check or another coordination mechanism before the result is applied.

An asynchronous mutex permits a task to wait without blocking an operating-system worker thread. Its API may permit a guard to be held across an await, although a long critical section can still serialize requests. The choice among a short synchronous lock, an asynchronous lock and message passing depends upon the work performed under exclusive access.

## A snapshot and a version

Consider a configuration entry consisting of a value and a version number. A task reads both under a lock and releases it while computing an update. Another task may alter the entry during that interval. Upon reacquiring the lock, the first task can compare the current version with the snapshot and reconsider the update if they differ.

The avoidance of a long-held lock introduces a possible conflict that must be handled. Every relevant update must change the version, and the comparison and write must occur under the same protection. Version wraparound or reuse requires additional care.

The [reservation lab](../T76-rust-backend/examples/reservation-lab/README.md) shows a check and insert under one `Mutex` and runs two competing threads against the same process-local state. It does not replace a database constraint.

## Coordinating a cache

Consider ten requests for the same absent cache key. Independent loading may produce ten identical expensive requests. A per-key in-flight entry permits one task to load the value while the others await its result, leaving requests for other keys free to proceed. Failure or cancellation of the loader must complete or remove the entry, lest subsequent requests wait indefinitely.

The coordination described here is local to the process. Separate service processes possess separate memory unless an explicit mechanism coordinates them. A process-local mutex therefore cannot enforce a database invariant across all instances.

[Tokio's shared-state discussion](https://tokio.rs/tokio/tutorial/shared-state) covers lock scope and task scheduling. [The Rust Book](https://doc.rust-lang.org/book/ch16-03-shared-state.html) explains shared state and mutexes.

## Analytical synthesis

The appropriate unit of synchronization is determined by the invariant. Two individually atomic updates may still expose an intermediate state in which their relationship is false. Where an observer requires the relationship to hold, the protocol must coordinate the pair as a unit or make the intermediate state explicitly admissible.

---

**[← Previous](01-futures.md) · [Index](README.md) · [Next →](03-cancellation.md)**
