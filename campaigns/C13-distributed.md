# C13 · Replication and consistency

State: planned, optional  
Depends on: relevant [C02](C02-graduate-core.md) modules and [T04-distributed](../docs/T04-distributed.md) preparation

## Research question

How does a replicated service behave under controlled failures?

## Readings

Use B006, B007 from the [book catalog](../reading/books.md). Select chapters after reviewing prerequisites. Record the editions and sections used.

## Tasks

- [ ] Read P001 and P002 in the research guide. Define the failure model and consistency property.
- [ ] Implement a bounded replicated key-value prototype or use a small existing test harness.
- [ ] Inject controlled delays and failures in a local test environment. Check histories against the stated property and report counterexamples.
- [ ] Write a report connecting the question, method, evidence and limitations.

## Exit criteria

Store the artifact, tests or derivations, and report in `evidence/C13/`. Record a proficiency rating and remaining gaps. Set a narrower scope before starting if the baseline indicates missing prerequisites.
