//! Small examples of Tokio task ownership and cooperative shutdown.
//! This is not an HTTP server, durable queue, or external-operation protocol.
use std::sync::atomic::{AtomicBool, Ordering};
use std::sync::Arc;

/// Test-visible evidence that the future owning this guard was dropped.
pub struct DropSignal(pub Arc<AtomicBool>);

impl Drop for DropSignal {
    fn drop(&mut self) {
        self.0.store(true, Ordering::SeqCst);
    }
}

/// An idle worker watches a shutdown flag. The sender may also close the
/// channel; either event ends the loop. No in-flight work is modeled.
pub async fn wait_for_shutdown(mut shutdown: tokio::sync::watch::Receiver<bool>) {
    loop {
        if *shutdown.borrow() {
            return;
        }
        if shutdown.changed().await.is_err() {
            return;
        }
    }
}

#[cfg(test)]
mod tests {
    use super::*;
    use std::future::pending;
    use std::time::Duration;
    use tokio::sync::{oneshot, watch};
    use tokio::time::timeout;

    const DEADLINE: Duration = Duration::from_secs(2);

    #[tokio::test]
    async fn dropping_a_pending_future_drops_its_owned_guard() {
        let dropped = Arc::new(AtomicBool::new(false));
        let observed = dropped.clone();
        let (started_tx, started_rx) = oneshot::channel();
        let future = async move {
            let _guard = DropSignal(observed);
            let _ = started_tx.send(());
            pending::<()>().await;
        };
        let mut future = Box::pin(future);
        tokio::select! {
            _ = &mut future => panic!("pending future unexpectedly completed"),
            result = started_rx => result.expect("future did not start"),
        }
        assert!(!dropped.load(Ordering::SeqCst));
        drop(future);
        assert!(dropped.load(Ordering::SeqCst));
    }

    #[tokio::test]
    async fn dropping_a_join_handle_detaches_its_task() {
        let (started_tx, started_rx) = oneshot::channel();
        let (release_tx, release_rx) = oneshot::channel();
        let (finished_tx, finished_rx) = oneshot::channel();
        let handle = tokio::spawn(async move {
            let _ = started_tx.send(());
            if release_rx.await.is_ok() {
                let _ = finished_tx.send(());
            }
        });
        timeout(DEADLINE, started_rx).await.unwrap().unwrap();
        drop(handle);
        release_tx.send(()).unwrap();
        timeout(DEADLINE, finished_rx).await.unwrap().unwrap();
    }

    #[tokio::test]
    async fn abort_then_join_observes_cancellation_and_drops_guard() {
        let dropped = Arc::new(AtomicBool::new(false));
        let observed = dropped.clone();
        let (started_tx, started_rx) = oneshot::channel();
        let handle = tokio::spawn(async move {
            let _guard = DropSignal(observed);
            let _ = started_tx.send(());
            pending::<()>().await;
        });
        timeout(DEADLINE, started_rx).await.unwrap().unwrap();
        handle.abort();
        let error = timeout(DEADLINE, handle).await.unwrap().unwrap_err();
        assert!(error.is_cancelled());
        assert!(dropped.load(Ordering::SeqCst));
    }

    #[tokio::test]
    async fn cooperative_worker_is_signalled_and_joined() {
        let (shutdown_tx, shutdown_rx) = watch::channel(false);
        let handle = tokio::spawn(wait_for_shutdown(shutdown_rx));
        shutdown_tx.send(true).unwrap();
        timeout(DEADLINE, handle).await.unwrap().unwrap();
    }
}
