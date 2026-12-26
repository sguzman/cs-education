//! A single owner consumes commands from a bounded, process-local channel.
//!
//! `send` and `recv` block. There is no deadline, durable queue or async
//! runtime here; see the reading unit for the policies production needs.
use crate::{Reservation, ReservationBook, ReserveError, SeatLabel};
use std::sync::mpsc::{self, SyncSender};
use std::thread::{self, JoinHandle};

#[derive(Debug, PartialEq, Eq)]
pub enum WorkerError {
    Unavailable,
    Panicked,
}

enum Command {
    Reserve {
        event_id: u64,
        seat: SeatLabel,
        account_id: u64,
        reply: SyncSender<Result<Reservation, ReserveError>>,
    },
}

pub struct Worker {
    sender: SyncSender<Command>,
    thread: JoinHandle<()>,
}

impl Worker {
    /// Queue capacity is the number of waiting commands. A capacity of zero
    /// creates a rendezvous channel. The active command is not in the queue.
    pub fn start(queue_capacity: usize) -> Self {
        let (sender, receiver) = mpsc::sync_channel(queue_capacity);
        let thread = thread::spawn(move || {
            let book = ReservationBook::new();
            while let Ok(Command::Reserve { event_id, seat, account_id, reply }) = receiver.recv() {
                let result = book.reserve(event_id, seat, account_id);
                // A caller may have stopped waiting. That does not undo the
                // operation, and the worker can continue processing commands.
                let _ = reply.send(result);
            }
        });
        Self { sender, thread }
    }

    /// Enqueue a command and wait for its result. Both waits may block.
    pub fn reserve(
        &self,
        event_id: u64,
        seat: SeatLabel,
        account_id: u64,
    ) -> Result<Result<Reservation, ReserveError>, WorkerError> {
        let (reply, receiver) = mpsc::sync_channel(1);
        self.sender.send(Command::Reserve { event_id, seat, account_id, reply })
            .map_err(|_| WorkerError::Unavailable)?;
        receiver.recv().map_err(|_| WorkerError::Unavailable)
    }

    /// Closing the final sender lets the worker drain queued commands and
    /// exit. This join has no timeout; a blocked worker can delay shutdown.
    pub fn close_and_join(self) -> Result<(), WorkerError> {
        let Self { sender, thread } = self;
        drop(sender);
        thread.join().map_err(|_| WorkerError::Panicked)
    }
}

#[cfg(test)]
mod tests {
    use super::*;

    #[test]
    fn worker_returns_conflict_and_drains_on_close() {
        let worker = Worker::start(2);
        let seat = SeatLabel::parse("A7").unwrap();
        assert!(worker.reserve(42, seat.clone(), 10).unwrap().is_ok());
        assert_eq!(worker.reserve(42, seat, 11).unwrap(), Err(ReserveError::SeatTaken));
        assert_eq!(worker.close_and_join(), Ok(()));
    }

    #[test]
    fn lost_response_does_not_undo_work_or_stop_worker() {
        let worker = Worker::start(2);
        let seat = SeatLabel::parse("A7").unwrap();
        let (reply, receiver) = mpsc::sync_channel(1);
        worker.sender.send(Command::Reserve {
            event_id: 42, seat: seat.clone(), account_id: 10, reply,
        }).unwrap();
        drop(receiver);
        // Both commands use this sender sequentially: the second follows the first.
        assert_eq!(worker.reserve(42, seat, 11).unwrap(), Err(ReserveError::SeatTaken));
        assert_eq!(worker.close_and_join(), Ok(()));
    }
}
