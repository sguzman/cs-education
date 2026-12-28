**[Victorian reading edition](README.md) / 25 · Entry 26 of 26**

**[← Previous](24-queries-and-indexes.md) · [Index](README.md) · [Return to index](README.md)**

# 25 · Of caches and the uncertainty of a copied observation

To the reader of a cache, the convenience of a ready copy is considerable, though the authority for its contents resides elsewhere. The convenience is purchased with a question of time. How old may the copy be, and what must happen when the original changes? Until the answer is given, an invalidation message is only a gesture towards consistency.

## A copy overtaken

Let a reader miss in the cache and fetch revision 1 from the database. Before the reader fills the cache, a writer commits revision 2 and invalidates the old entry. The reader then inserts revision 1. The invalidation has occurred, yet the cache again contains an obsolete value. A time-to-live limits the residence of the entry under ordinary conditions, while leaving the contest between the reader and writer quite possible.

A version-aware design may retain a revision marker when invalidating. If revision 2 is already known, an atomic conditional fill can reject revision 1. The comparison and insertion must occur together at the cache boundary. A separate check followed by a write leaves another interval for the same race. Define the scope and monotonicity of revisions, including what happens when a record is deleted and recreated.

## The limits of a marker

A marker may be evicted, lost during a restart or never published because the writer crashes after committing. In these cases the cache can forget that a newer revision exists. A durable change stream or outbox can improve the delivery of invalidations, though it introduces delay and duplicate messages. A replica used for fills may itself lag behind the primary. State which stale reads are acceptable and for how long, and choose a read path appropriate to that promise.

For an authorization revocation or another decision requiring current authority, a stale cached permission may be unacceptable. Consult the authoritative source or use a protocol with the required consistency properties. A short expiry alone does not establish immediate revocation.

## Many readers at the same door

When a popular entry expires, many callers may fetch it at once. Local single-flight coordination can share one in-progress fetch among callers in a process. Define who owns that work if one caller cancels. A local mechanism does not coordinate other processes. Expiry jitter, bounded refresh and capacity limits may reduce synchronized load. A distributed lease needs expiry and ownership rules, and a late holder must not overwrite a newer result.

A cache outage may send the whole workload to the database. Bound fallback concurrency and test the degraded mode. Where stale data is permitted, a controlled stale response may preserve availability. Where it is forbidden, return a defined failure rather than silently weakening the contract.

## Measure the bargain

Observe hit and miss rates, source load, fill latency, rejected stale fills, invalidation delay and the age of served entries where measurable. Even a very high proportion of successful cache lookups may be accompanied by incorrect answers. Test the interleaving of a miss, a write, an invalidation and a delayed fill. Also test marker loss, replica lag, duplicate invalidations and process restart. Compare the operational cost of the chosen mechanism with the value of the saved work and the consequences of a stale result.

## A careful account of the race

At the first moment the reader misses and obtains revision 1 from the source. At the second the writer commits revision 2. At the third the cache receives the invalidation, and at the fourth the delayed reader fills the old value. The order of these events is sufficient to defeat a simple delete-on-write policy. A test can hold the reader between its fetch and fill, perform the write and invalidation, then release the reader.

With a retained revision marker, the invalidation can advance the known revision to 2. The fill must compare revision 1 against that marker atomically and decline to replace it. If the marker disappears before the fill, this particular defense is lost. A complete design must say how marker loss is detected or bounded, and how the database commit is connected to publication of the invalidation.

For a frequently read display, a bounded period of staleness may be acceptable. For a permission that has just been revoked, the same delay may violate the contract. Classify the data before selecting the mechanism. Test both a cache outage and the recovery of a cold cache, when many concurrent misses may otherwise fall upon the source at once.

## Authorities and related examples

- [Redis's cache-aside guide](https://redis.io/docs/latest/develop/use-cases/cache-aside/)
- [Redis client-side caching documentation](https://redis.io/docs/latest/develop/clients/client-side-caching/)
- [Contemporary edition of this chapter](../T76-rust-backend/25-cache-consistency.md)

---

**[← Previous](24-queries-and-indexes.md) · [Index](README.md) · [Return to index](README.md)**
