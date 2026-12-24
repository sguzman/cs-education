# C11 · Concurrent storage

State: planned, optional  
Depends on: relevant [C02](C02-graduate-core.md) modules and [T02-systems](../docs/T02-systems.md) preparation

## Research question

How does lock granularity affect throughput and tail latency?

## Readings

Use B002, B003 from the [book catalog](../reading/books.md). Select chapters after reviewing prerequisites. Record the editions and sections used.

## Tasks

- [ ] Study synchronization, memory locality and storage interfaces. Derive the invariants for a concurrent map.
- [ ] Implement a thread-safe storage prototype and a coarse-lock baseline. Test concurrent operations.
- [ ] Benchmark read-heavy and write-heavy workloads at several thread counts. Report variance and bottlenecks.
- [ ] Write a report connecting the question, method, evidence and limitations.

## Exit criteria

Store the artifact, tests or derivations, and report in `evidence/C11/`. Record a proficiency rating and remaining gaps. Set a narrower scope before starting if the baseline indicates missing prerequisites.
