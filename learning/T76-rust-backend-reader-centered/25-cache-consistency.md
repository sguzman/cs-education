**[Rust backend architecture · Reader-centered edition](README.md) / 25 · Caches, consistency and stale observations / Entry 26 of 26**

**[← Previous](24-queries-and-indexes.md) · [Index](README.md) · Next →**

---

# 25 · Caches, consistency and stale observations

An event title can sometimes be a few minutes old. A claim that a seat is free needs a different standard of freshness. We'll follow a cached copy through a read, a write and an invalidation to see where stale data can reappear.

## Choose what the cache means

Suppose the service caches an event title for five minutes. The database holds the authoritative value, and the cache's contract may allow a renamed title to lag. The database remains the source of the authoritative value, while the cache holds a copy with a freshness policy. A time-to-live bounds the age of a cache entry only relative to the cache's own expiration and refresh behavior; upstream replication lag, stale reloads and clock or implementation details can complicate an end-to-end freshness claim.

Now consider seat availability. The service may cache a view for display, but two users can act on the same view. The reservation transaction and its unique constraint must decide which write can commit. Showing “available” is a potentially stale observation; returning “reserved” after a successful transaction is a stronger claim. The API should present the distinction and handle a conflict gracefully when the view becomes stale.

## The invalidate-after-write race

A cache-aside reader loads from the database after a miss and then fills the cache. Even if a writer invalidates after committing, the reader may still insert an older value. On update, the service commits to the database and invalidates the cache. But consider this interleaving:

1. Reader R misses and reads old value V1 from the database.
2. Writer W commits V2 and invalidates the cache.
3. R stores the previously read V1 in the cache after that invalidation.

The cache now holds V1 even though the invalidation happened after the database commit. A TTL may limit how long this stale value remains, but the invalidation alone did not guarantee freshness. A version-aware cache write, a coordinated protocol, or bypassing the cache for operations that require stronger consistency are possible approaches. Each needs an actual implementation and failure model; merely adding a version field without atomically checking it at the cache boundary does not prevent an older write from winning.

## Work through a version-aware cache

Let reader R load revision 7 while writer W commits revision 8. Deleting the cache entry alone leaves R free to put revision 7 back. If invalidation simply deletes the entry, R can still write revision 7 into the empty cache. Comparing only against the current cached value cannot detect the problem because the newer value has disappeared.

One possible protocol retains a revision marker when invalidating. W publishes a marker for revision 8, and R may install revision 7 only if an atomic cache operation permits it. A marker at revision 8 rejects that older fill. A later reader can load revision 8 and replace the marker under the same comparison rule.

The marker itself creates obligations. If it expires or is evicted before an older in-flight fill finishes, the old value can reappear. If W commits and crashes before publishing the marker, the cache can still be stale. A durable notification or reconciliation process can improve eventual convergence, while a read requiring the latest committed value needs a stronger protocol or a direct authoritative read. Specify the acceptable stale window, failure behavior and revision scope before choosing a mechanism. A version number by itself supplies none of these guarantees.

## Stampedes and local coordination

When a popular entry expires, many callers may load it at once. A per-key single-flight mechanism lets one local task load while the others wait. The loader must complete the shared state on success, failure or cancellation so waiters do not remain stuck forever. Failure caching, retry delay and a maximum wait need explicit policies. Local single-flight coordinates only one process; multiple replicas can still load the same key simultaneously.

Serving a stale value while refreshing can protect a dependency from a burst, but only if the data's freshness contract permits it. A bounded stale window, clear metrics and a fallback policy matter. For authorization decisions or rapidly changing access revocations, stale data can have security consequences; determine the acceptable policy with the actual identity system and product requirements. Do not use stale-if-error as an undocumented default for every data type.

## Invalidation across replicas

Each replica may have its own cache. Invalidation messages can be delayed, lost or reordered, and a restarting instance can miss them entirely. An invalidation message sent to all replicas may be delayed, dropped or processed out of order depending on the transport. A restart can miss messages that were sent while the instance was offline. A shared cache reduces some coordination but becomes another dependency and still requires a consistency and failure policy. When its connection fails, decide whether to bypass it, serve bounded stale data, reject work or degrade a feature; bypassing can overload the database if every instance does it at once.

Versions can help consumers reject an older update after a newer one, provided version assignment and comparison have a well-defined ordering for that key. Do not compare wall-clock timestamps from unsynchronized hosts as though they automatically establish a total order. A database-assigned monotonic revision may be useful, but its scope, transaction boundary and overflow behavior must be specified.

## Measure the tradeoff

A high hit rate tells us how often the cache served a value. Measure backend load, latency, entry age, refresh failures and observable stale responses too. Record backend request rate, cache latency, entry age where measurable, load and refresh failures, evictions and the rate of stale responses when the system can observe them. A 99% hit rate can hide a correctness problem if the remaining 1% causes a synchronized surge or if popular entries are systematically stale. Test cold starts, simultaneous misses, invalidation races and cache outages against the documented contract.

The correct design follows the value's role. A cached display can be eventually consistent within an explicit tolerance; a transactional write must still enforce its durable invariant; a security decision needs a deliberate freshness and revocation policy. Caching improves performance only when the cost, failure modes and meaning of a stale answer are acceptable for that particular operation.

[Redis's cache-aside guide](https://redis.io/docs/latest/develop/use-cases/cache-aside/) describes the read and invalidation pattern. [Redis client-side caching documentation](https://redis.io/docs/latest/develop/clients/client-side-caching/) explains invalidation tracking and its connection behavior. The revision-marker protocol above is a design example whose atomic operations and recovery rules must be implemented separately.

## How the pieces fit

Define how stale each cached value may be. Version-aware writes or another coordination protocol can prevent an older read from refilling a newer cache entry, while expiry and invalidation govern the remaining window.

## Reflection

A quick answer is satisfying until we discover it describes an older world. Once we name how fresh the answer needs to be, the tradeoff becomes easier to judge.

---

**[← Previous](24-queries-and-indexes.md) · [Index](README.md) · Next →**
