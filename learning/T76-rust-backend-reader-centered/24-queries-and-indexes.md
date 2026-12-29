**[Rust backend architecture · Reader-centered edition](README.md) / 24 · Query plans, indexes and data access patterns / Entry 25 of 26**

**[← Previous](23-channels-and-workers.md) · [Index](README.md) · [Next →](25-cache-consistency.md)**

---

# 24 · Query plans, indexes and data access patterns

A reservation query can return correct rows and still be too expensive at the intended load. We'll follow the access pattern into an index and a query plan, then examine what the database must pay for that index.

## Start with an access pattern

Suppose the API lists one account's active reservations, newest first, twenty at a time. The index should be considered against those filters and that ordering. The query filters by account and status, orders by creation timestamp and needs a stable tie-breaker when two rows have the same timestamp. A possible index design begins with the equality filters and then the ordering columns, but the useful order depends on the actual query, selectivity and database planner. A partial index for active rows may be appropriate if the query predicate and workload match; the planner must be able to establish that the query's condition implies the index predicate.

A composite index is not simply a bag of independent indexes. For a B-tree index, the ordering of columns influences which ranges and sort orders it can support efficiently. An index beginning with `account_id` can help restrict work for a particular account; if the query does not constrain that leading column, its effectiveness for another filter can be different. PostgreSQL can combine some indexes with bitmap operations, but that may not preserve an ordering without a sort. Test the actual plan rather than assuming a particular index will be selected.

A cursor for descending pagination can include both `created_at` and a unique ID. The next query requests items strictly after that composite position in the chosen ordering. The timestamp and ID must be compared consistently with the `ORDER BY`, including null behavior. Such a cursor can reduce offset-shift problems, but it does not create a stable snapshot across requests. If the product requires a complete point-in-time export, define a separate snapshot strategy and resource budget.

## Work through a keyset page

For a keyset page, assume `created_at` and `reservation_id` are non-null and the ID is unique. The pair gives each row a stable place in the ordering. For a fixed account and active status, the first page uses the following order.

```sql
SELECT reservation_id, created_at
FROM reservations
WHERE account_id = $1 AND status = 'active'
ORDER BY created_at DESC, reservation_id DESC
LIMIT 20;
```

For a subsequent page, pass the final row's timestamp and ID as the cursor. In PostgreSQL, a row comparison can express the strict boundary for these two descending columns.

```sql
SELECT reservation_id, created_at
FROM reservations
WHERE account_id = $1 AND status = 'active'
  AND (created_at, reservation_id) < ($2, $3)
ORDER BY created_at DESC, reservation_id DESC
LIMIT 20;
```

If two rows share a timestamp, the ID breaks the tie. For example, after `(12:00, 91)`, a row at `(12:00, 90)` remains eligible. A timestamp-only comparison would skip it. The account filter must come from the authorized request context on every page. Changes to timestamps or membership during traversal can still cause omissions or repeats, so this is not a snapshot.

A candidate partial index for this exact filter and ordering is shown below. Inspect the actual plan with representative data before deciding whether to keep it.

```sql
CREATE INDEX reservations_active_page_idx
ON reservations (account_id, created_at DESC, reservation_id DESC)
WHERE status = 'active';
```

## Inspect what the planner did

Read a PostgreSQL plan in two stages. `EXPLAIN` describes the planned execution, while `EXPLAIN ANALYZE` actually runs the statement. For statements that modify data, execution has real effects unless an appropriate test setup and rollback strategy are used, and not all effects are necessarily transactional. Use a safe environment and understand the statement before running it. The plan can reveal scans, joins, sorts, row estimates and timing, but its interpretation requires context.

If a plan estimates ten rows and actually processes one million, an inaccurate estimate may cause a poor join or scan choice. Outdated statistics, skew, correlated columns and parameter-specific distributions are possible contributors. An apparently slow plan can also be correct for a different data distribution. Check actual versus estimated rows, buffers or I/O information where available, query parameters, lock waits and concurrent load. Do not infer that the database ignored a useful index merely because a sequential scan appears: for a small table or a query selecting most rows, a sequential scan can be cheaper.

Measure the complete application path as well as the query. A query may execute quickly after a long wait for a connection or a lock. Returning thousands of rows can shift cost into network transfer and deserialization. A query timer that begins after pool acquisition omits queue time; both measurements are useful when named clearly.

## Indexes impose write costs

Every additional index needs maintenance when rows change. A unique index can enforce a rule, while a read index trades write cost and space for an access path. A unique index can enforce a business invariant; an index used only for a rarely used report may have a different value. Evaluate the read benefit against actual write volume and operational budget.

Index creation on a busy table is a migration with database-specific locking and failure behavior. PostgreSQL's concurrent index build can reduce blocking of writes compared with a standard build, but it has restrictions and can leave an invalid index after certain failures. It cannot be treated as a generic zero-risk step. Consult the documentation for the deployed version and rehearse on representative data.

## Investigate an N+1 access pattern

Imagine fetching twenty reservations and then looking up each customer separately. That creates twenty-one round trips for one page. A join or a batched lookup can reduce round trips, but the replacement must preserve authorization, handle missing records correctly and avoid unintentionally multiplying rows. A single enormous join can move too much data or create duplicate rows; a batch should have bounded size and a documented ordering strategy.

Measure query count per request, query and pool-wait duration, rows returned and end-to-end latency. If most of the latency comes from pool wait or serialization, reducing one query's execution time may have little effect. Compare before and after on the same data and concurrency, and check both error rate and business behavior. Query plans are evidence within that investigation, not the whole performance result.

## Test semantics and plans separately

Check pagination and authorization against a fixed data set first. Compare plans and latency separately under a representative workload. Rigidly asserting an exact query plan in a functional test is often brittle because a valid planner can choose a different plan as statistics, data or versions change. If a performance-sensitive invariant needs monitoring, define a measurable threshold and environment rather than assuming one plan string is universally correct.

See PostgreSQL's [using EXPLAIN](https://www.postgresql.org/docs/current/using-explain.html), [multicolumn indexes](https://www.postgresql.org/docs/current/indexes-multicolumn.html) and [CREATE INDEX](https://www.postgresql.org/docs/current/sql-createindex.html). SQL and planner behavior vary by database and version; these examples are a way to reason about a particular workload, not portable optimizer guarantees.

## How the pieces fit

A good index follows the access pattern and earns its write cost. Verify the rows and authorization independently of whether the planner chose the expected access path.

---

**[← Previous](23-channels-and-workers.md) · [Index](README.md) · [Next →](25-cache-consistency.md)**
