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


/// A controlled unit of work for the drain example. The test owns `release`;
/// an actual application would await a real operation with its own policy.
#[derive(Debug)]
pub struct Job {
    pub started: tokio::sync::oneshot::Sender<()>,
    pub release: tokio::sync::oneshot::Receiver<()>,
}

/// Stop admission on shutdown, accept already buffered jobs, then join them.
/// The caller owns any overall deadline and escalation policy. This example
/// does not bound the number of active tasks beyond its controlled input.
pub async fn drain_jobs(
    mut jobs: tokio::sync::mpsc::Receiver<Job>,
    mut shutdown: tokio::sync::oneshot::Receiver<()>,
    draining: tokio::sync::oneshot::Sender<()>,
) -> Result<usize, tokio::task::JoinError> {
    let mut tasks = tokio::task::JoinSet::new();
    loop {
        tokio::select! {
            _ = &mut shutdown => break,
            job = jobs.recv() => match job {
                Some(job) => {
                    tasks.spawn(async move {
                        let _ = job.started.send(());
                        let _ = job.release.await;
                    });
                }
                None => break,
            }
        }
    }
    jobs.close();
    let _ = draining.send(());
    while let Some(job) = jobs.recv().await {
        tasks.spawn(async move {
            let _ = job.started.send(());
            let _ = job.release.await;
        });
    }
    let mut completed = 0;
    while let Some(result) = tasks.join_next().await {
        result?;
        completed += 1;
    }
    Ok(completed)
}


/// A local TCP teaching server. Shutdown stops admission and joins accepted
/// connections. Each connection waits for one byte, then writes an ack.
/// The caller owns the drain deadline and can abort this server if it expires.
pub async fn tcp_drain_server(
    listener: tokio::net::TcpListener,
    mut shutdown: tokio::sync::oneshot::Receiver<()>,
    admitted: tokio::sync::oneshot::Sender<()>,
    draining: tokio::sync::oneshot::Sender<()>,
) -> std::io::Result<()> {
    use tokio::io::{AsyncReadExt, AsyncWriteExt};
    let mut tasks = tokio::task::JoinSet::new();
    let mut admitted = Some(admitted);
    loop {
        tokio::select! {
            _ = &mut shutdown => break,
            result = listener.accept() => {
                let (mut stream, _) = result?;
                tasks.spawn(async move {
                    let mut byte = [0u8; 1];
                    stream.read_exact(&mut byte).await?;
                    stream.write_all(&byte).await?;
                    Ok::<(), std::io::Error>(())
                });
                if let Some(notify) = admitted.take() {
                    let _ = notify.send(());
                }
            }
        }
    }
    drop(listener);
    let _ = draining.send(());
    while let Some(result) = tasks.join_next().await {
        result.map_err(std::io::Error::other)??;
    }
    Ok(())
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
    #[tokio::test]
    async fn shutdown_closes_admission_and_waits_for_in_flight_work() {
        let (jobs_tx, jobs_rx) = tokio::sync::mpsc::channel(2);
        let (shutdown_tx, shutdown_rx) = oneshot::channel();
        let (draining_tx, draining_rx) = oneshot::channel();
        let (started_tx, started_rx) = oneshot::channel();
        let (release_tx, release_rx) = oneshot::channel();
        let handle = tokio::spawn(drain_jobs(jobs_rx, shutdown_rx, draining_tx));
        jobs_tx.send(Job { started: started_tx, release: release_rx }).await.unwrap();
        timeout(DEADLINE, started_rx).await.unwrap().unwrap();
        shutdown_tx.send(()).unwrap();
        timeout(DEADLINE, draining_rx).await.unwrap().unwrap();
        assert!(jobs_tx.is_closed());
        assert!(!handle.is_finished(), "in-flight work must finish before the drain returns");
        release_tx.send(()).unwrap();
        assert_eq!(timeout(DEADLINE, handle).await.unwrap().unwrap().unwrap(), 1);
    }

    #[tokio::test]
    async fn shutdown_drains_jobs_already_buffered() {
        let (jobs_tx, jobs_rx) = tokio::sync::mpsc::channel(2);
        let (shutdown_tx, shutdown_rx) = oneshot::channel();
        let (draining_tx, draining_rx) = oneshot::channel();
        let (started_a, wait_a) = oneshot::channel();
        let (release_a, released_a) = oneshot::channel();
        let (started_b, wait_b) = oneshot::channel();
        let (release_b, released_b) = oneshot::channel();
        jobs_tx.send(Job { started: started_a, release: released_a }).await.unwrap();
        jobs_tx.send(Job { started: started_b, release: released_b }).await.unwrap();
        shutdown_tx.send(()).unwrap();
        let handle = tokio::spawn(drain_jobs(jobs_rx, shutdown_rx, draining_tx));
        timeout(DEADLINE, draining_rx).await.unwrap().unwrap();
        assert!(jobs_tx.is_closed());
        timeout(DEADLINE, wait_a).await.unwrap().unwrap();
        timeout(DEADLINE, wait_b).await.unwrap().unwrap();
        assert!(!handle.is_finished());
        release_a.send(()).unwrap();
        release_b.send(()).unwrap();
        assert_eq!(timeout(DEADLINE, handle).await.unwrap().unwrap().unwrap(), 2);
    }

    #[tokio::test]
    async fn tcp_connection_finishes_while_server_drains() {
        use tokio::io::{AsyncReadExt, AsyncWriteExt};
        let listener = tokio::net::TcpListener::bind("127.0.0.1:0").await.unwrap();
        let addr = listener.local_addr().unwrap();
        let (shutdown_tx, shutdown_rx) = oneshot::channel();
        let (admitted_tx, admitted_rx) = oneshot::channel();
        let (draining_tx, draining_rx) = oneshot::channel();
        let server = tokio::spawn(tcp_drain_server(listener, shutdown_rx, admitted_tx, draining_tx));
        let mut client = tokio::net::TcpStream::connect(addr).await.unwrap();
        timeout(DEADLINE, admitted_rx).await.unwrap().unwrap();
        shutdown_tx.send(()).unwrap();
        timeout(DEADLINE, draining_rx).await.unwrap().unwrap();
        assert!(!server.is_finished());
        client.write_all(b"X").await.unwrap();
        let mut reply = [0; 1];
        timeout(DEADLINE, client.read_exact(&mut reply)).await.unwrap().unwrap();
        assert_eq!(reply, *b"X");
        timeout(DEADLINE, server).await.unwrap().unwrap().unwrap();
    }

    #[tokio::test]
    async fn tcp_drain_deadline_can_escalate_to_abort() {
        let listener = tokio::net::TcpListener::bind("127.0.0.1:0").await.unwrap();
        let addr = listener.local_addr().unwrap();
        let (shutdown_tx, shutdown_rx) = oneshot::channel();
        let (admitted_tx, admitted_rx) = oneshot::channel();
        let (draining_tx, draining_rx) = oneshot::channel();
        let mut server = tokio::spawn(tcp_drain_server(listener, shutdown_rx, admitted_tx, draining_tx));
        let _client = tokio::net::TcpStream::connect(addr).await.unwrap();
        timeout(DEADLINE, admitted_rx).await.unwrap().unwrap();
        shutdown_tx.send(()).unwrap();
        timeout(DEADLINE, draining_rx).await.unwrap().unwrap();
        // This deadline is the policy under test, not an ordering assumption.
        assert!(timeout(Duration::from_millis(50), &mut server).await.is_err());
        server.abort();
        assert!(timeout(DEADLINE, server).await.unwrap().unwrap_err().is_cancelled());
    }

}
