# Tokio cancellation lab

This small example accompanies [deadlines and cancellation](../../03-cancellation.md), [task scheduling](../../09-task-scheduling.md), and [cancellation and shutdown](../../11-cancellation-shutdown.md). Four tests distinguish dropping a directly owned future, dropping a spawned task's join handle, requesting abort and observing task termination, and signaling and joining a cooperative idle worker.

The [source](src/lib.rs) uses `oneshot` signals to establish that a task actually started before it is detached or aborted. Deadlines bound the test's waits; the tests do not use a guessed sleep to establish task ordering. The final worker has no in-flight job to drain, so it is deliberately a minimal shutdown example.

```sh
cd learning/T76-rust-backend/examples/tokio-cancellation
cargo generate-lockfile
cargo test --locked
```

The Tokio version is fixed in the manifest. The initial workflow generates a provisional dependency lockfile for review; do not assume dependency resolution has been fixed until that file is committed. Cargo may need network access the first time to download the locked packages. Tests use Tokio's current-thread test runtime and validate only the illustrated behavior on the tested version. They do not cancel a remote database transaction or prove a remote operation stopped. A started `spawn_blocking` closure has different cancellation behavior and is not exercised here.
