# Tokio cancellation lab

> Reference record from the original track. Dates, measurements and verification claims below refer to that record.

This small example accompanies [deadlines and cancellation](../03-cancellation.md), [task scheduling](../09-task-scheduling.md), and [cancellation and shutdown](../11-cancellation-shutdown.md). Eight tests distinguish dropping a directly owned future, dropping a spawned task's join handle, requesting abort and observing task termination, signaling and joining a cooperative idle worker, closing admission while draining controlled in-flight and previously buffered jobs, and draining or aborting a local TCP connection.

The [source](../../T76-rust-backend/examples/tokio-cancellation/src/lib.rs) uses `oneshot` signals to establish that a task actually started before it is detached or aborted. Deadlines bound the test's waits; the tests do not use a guessed sleep to establish task ordering. The drain example closes its receiver, processes any already buffered jobs, and joins active tasks. A controlled signal holds one job in flight while the test observes admission close; it then releases that job and checks that shutdown completes. A second test queues two jobs before shutdown and checks that both are joined. The separate TCP example accepts a loopback connection, stops admission and either lets that connection finish or aborts the server after a drain deadline. The demo does not impose an active-task limit or reap completed connections until shutdown; it is not a production server design.

```sh
cd learning/T76-rust-backend/examples/tokio-cancellation
cargo test --locked
```

The Tokio version is fixed in the manifest, and the complete dependency resolution is committed in the lockfile. Cargo may need network access the first time to download the locked packages. Tests use Tokio's current-thread test runtime and validate only the illustrated behavior on the tested version. The loopback TCP case does not cancel a remote database transaction or prove a remote operation stopped. A started `spawn_blocking` closure has different cancellation behavior and is not exercised here.

