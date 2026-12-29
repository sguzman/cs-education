**[Rust backend architecture · Reader-centered edition](README.md) / 02 · Shared state, locks and ownership / Entry 3 of 26**

**[← Previous](01-futures.md) · [Index](README.md) · [Next →](03-cancellation.md)**

---

# 02 · Shared state, locks and ownership

Imagine two tasks reaching the same cache entry. Each can be correct about what it saw, yet together they can make a change that violates the service's rule. We'll decide what must remain true while the tasks overlap, then choose a way to protect that rule.

## Ownership and access

First, consider what an additional owner actually receives from `Arc<T>`. It shares the allocation through reference counting, while the contained type still determines which thread-safety guarantees are available. Cloning an Arc creates another owner of the same allocation. It does not clone the underlying value and does not by itself permit arbitrary mutation. The type's thread-safety properties still depend on the contained type.

A mutex provides exclusive access while a guard is held. The guard releases the lock when it is dropped. A read-write lock permits multiple readers or one writer. The choice depends on the access pattern and contention, and a read-write lock can still produce long waits when held for too long.

```rust
use std::sync::{Arc, Mutex};

fn increment(counter: &Arc<Mutex<u64>>) {
    let mut value = counter.lock().expect("counter lock poisoned");
    *value += 1;
}
```

The lock returns a guard that can be used to access the protected number. The increment occurs while the guard exists. When the function returns, the guard is dropped. The example assumes the counter will not overflow and treats a poisoned lock as a failure. Production code must decide how to handle those cases.

An atomic integer can support simple operations such as increments without a mutex around a separate read and write. An atomic read followed by an atomic write is not necessarily an atomic increment. Use an atomic read-modify-write operation when that is the required invariant. Memory ordering determines how operations relate to other memory accesses. Relaxed ordering can be sufficient for an independent statistics counter, but it does not publish unrelated state.

## Choosing a synchronization boundary

Suppose the count and the cached value must change together. The synchronization boundary needs to cover the pair if readers must never see them out of step. If only the count matters, an atomic increment may suffice. If the count and cache entry must change together, separate atomic operations do not automatically make the pair indivisible. A mutex around the combined state can express that invariant more directly.

The lock's scope should cover the smallest operation that must appear indivisible to other users of the same lock. Holding it while formatting a response or waiting for a network call increases contention without protecting additional shared memory. Releasing it too early can also be wrong if another task can invalidate the decision before the update.

The type system prevents many data races in safe Rust. It does not prevent logical races such as checking a value under a lock, releasing the lock, and later acting on an outdated decision. The distinction is visible in the cache example below.

## Locks across suspension

Picture a task holding a guard while it waits for I/O. Other tasks may need that same guard before they can proceed. A blocking mutex can be especially dangerous if a task blocks an executor worker trying to acquire the lock. If the holder needs that worker to resume and release it, progress can stop.

One useful pattern is to extract the data needed for an external operation while holding the lock, release the guard, then await the operation.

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

The inner scope makes the guard's lifetime visible. The handler awaits publication after releasing the lock. The example's publish function only prints the value, while a real implementation might wait for I/O. The snapshot may become stale if another task changes the value. If correctness depends on the value remaining unchanged, the design needs a version check or another coordination strategy before applying the result.

An asynchronous mutex can wait without blocking a worker thread. It can be held across an await when its API permits, but long critical sections can still serialize requests. The choice between a short synchronous lock, an async lock and message passing depends on the operations performed while access is exclusive.

## A snapshot and a version

A version number gives us a way to recognize that the world changed while we were away from the lock. A task reads both under a lock, then releases the lock while computing an update. Another task may change the entry during that computation. On returning, the first task can reacquire the lock and compare the current version with its snapshot. If the version differs, it must reconsider the update.

This approach avoids holding a lock during slow work. It introduces a conflict path that must be handled. The version must change on every relevant update, and the comparison and write must occur under the same protection. A version that can wrap or be reused requires additional care.

The [reservation lab](../T76-rust-backend/examples/reservation-lab/README.md) shows a check and insert under one `Mutex` and runs two competing threads against the same process-local state. It does not replace a database constraint.

Suppose the snapshot was version 4 and the current entry is version 5. An update computed from version 4 may overwrite someone else's work. Compare and update under the same lock, and make sure every relevant writer advances the version. If versions can be reused, equality alone can hide an intervening change.

## Coordinating a cache

Now imagine ten requests arriving for the same missing key. We can let one loader do the work and let the others wait for its result. Requests for different keys can continue independently. The design must remove or complete the entry when loading fails or the loader is canceled. Otherwise later requests can wait indefinitely.

This is a local coordination mechanism. Separate service processes have separate memory unless the system explicitly coordinates them. A process-local mutex cannot enforce a database invariant across all instances.

[Tokio's shared-state discussion](https://tokio.rs/tokio/tutorial/shared-state) covers lock scope and task scheduling. [The Rust Book](https://doc.rust-lang.org/book/ch16-03-shared-state.html) explains shared state and mutexes.

## How the pieces fit

Choose the boundary around the invariant. A lock that protects one value cannot keep a related value consistent unless the update covers both.

## Reflection

It can be unsettling to see two perfectly reasonable actions produce an impossible result together. Giving the shared rule a clear home makes that uncertainty more manageable.

---

**[← Previous](01-futures.md) · [Index](README.md) · [Next →](03-cancellation.md)**
