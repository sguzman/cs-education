**[Victorian reading edition](README.md) / 24 · Entry 25 of 26**

**[← Previous](23-channels-and-workers.md) · [Index](README.md) · [Next →](25-cache-consistency.md)**

# 24 · Of query plans, indexes and the order of pages

The correctness of an answer does not of itself commend the labour by which the database has obtained it. The investigator must attend both to the rows requested and to the path the database takes in finding them. An index is an additional structure, maintained at some cost, whose value depends upon the work actually demanded of it.

## The order of a page

Consider a list of active reservations for one account, ordered by creation time and then by reservation identifier, both descending. The identifier breaks ties between rows with the same timestamp. The first page returns the first twenty rows in that order. For the next page, use the final pair from the preceding page as the cursor and select pairs strictly less than it. The first SQL paper shows the predicate.

The ordering fields must have defined null handling. For the simple tuple comparison shown, use non-null fields and a unique tie-breaker within the relevant scope. Bind cursor values as parameters and verify the caller's account scope independently. A cursor does not grant permission. If rows are inserted or changed between pages, a live listing can differ from a snapshot. Decide whether this is acceptable or whether the operation needs a snapshot or other stable view.

## The access path

A suitable index can begin with the account key and continue with the ordering pair. A partial index restricted to active rows may help when the query predicate permits its use. The working SQL illustrates the relationship. Check the database's actual plan with representative data. The planner may reasonably choose a sequential scan for a small table or a query returning much of it.

An estimated plan describes the planner's expectations. An analyzed plan executes the statement and reports actual observations. Use it with care, particularly for statements that modify data. Compare estimated and actual row counts, loops, buffer activity and time. A large estimation error may suggest stale statistics or correlated values. One execution with the data already warm affords little account of the behaviour of the query under a concurrent load.

## The price of the index

Each insertion and relevant update must maintain the index. Storage, write amplification and maintenance matter, especially when several similar indexes cover the same work. A concurrent index build has its own operational restrictions and can leave an invalid index after failure. Consult the deployed database version's documentation and rehearse the operation against a representative workload.

## The multiplication of small queries

A page of twenty reservations followed by one customer lookup per row can issue twenty-one queries. A join or a bounded batch lookup may reduce the round trips. Check the semantics carefully. A join can duplicate reservations when the relationship is one-to-many, and a batch must restore the desired association and ordering. Preserve account scoping in either design.

Test pages with equal timestamps, empty results, a final partial page and changes between requests. Test permissions and cursor handling separately from query plans. A correct answer does not prove an efficient access path, and a favorable plan does not prove that the query returns the right account's rows.

## A page under examination

Let two reservations share a creation time and have identifiers 31 and 30. In descending order, 31 precedes 30. A cursor ending at the pair containing 31 permits the next query to include 30. A predicate using the timestamp alone would skip it. Bind the pair as values and keep the account predicate in every query.

The first SQL paper obtains the initial page. The second applies the strict tuple comparison for the next page. The third proposes an index matching the account and ordering for active reservations. The planner may still prefer another path for a small table. Compare estimated and actual rows under representative distributions, including accounts with unusually many reservations.

An analyzed plan executes the statement. Use a safe environment and take particular care with writes or functions having side effects. A transaction rolled back afterward does not necessarily undo every external effect. Record the database version, statistics and data shape along with the plan. A plan from an empty development table has little bearing on a crowded production account.

## Working papers

The statements show the first page, the subsequent page and a possible supporting index. The index is a design candidate whose use must be checked against the actual workload.

```sql
SELECT reservation_id, created_at
FROM reservations
WHERE account_id = $1 AND status = 'active'
ORDER BY created_at DESC, reservation_id DESC
LIMIT 20;
```

```sql
SELECT reservation_id, created_at
FROM reservations
WHERE account_id = $1 AND status = 'active'
  AND (created_at, reservation_id) < ($2, $3)
ORDER BY created_at DESC, reservation_id DESC
LIMIT 20;
```

```sql
CREATE INDEX reservations_active_page_idx
ON reservations (account_id, created_at DESC, reservation_id DESC)
WHERE status = 'active';
```

## Authorities and related examples

- [using EXPLAIN](https://www.postgresql.org/docs/current/using-explain.html)
- [multicolumn indexes](https://www.postgresql.org/docs/current/indexes-multicolumn.html)
- [CREATE INDEX](https://www.postgresql.org/docs/current/sql-createindex.html)
- [Contemporary edition of this chapter](../T76-rust-backend/24-queries-and-indexes.md)

---

**[← Previous](23-channels-and-workers.md) · [Index](README.md) · [Next →](25-cache-consistency.md)**
