//! A process-local teaching example; it does not provide durable reservations.
pub mod worker;

use std::collections::HashMap;
use std::sync::{Arc, Mutex};

/// An owned, validated label. Its private field prevents bypassing the constructor.
#[derive(Debug, Clone, PartialEq, Eq, Hash)]
pub struct SeatLabel(String);

#[derive(Debug, Clone, PartialEq, Eq)]
pub enum LabelError {
    Empty,
    Invalid,
}

impl SeatLabel {
    /// Accepts 1–12 ASCII letters or digits. Case is significant in this demo.
    pub fn parse(raw: &str) -> Result<Self, LabelError> {
        if raw.is_empty() {
            return Err(LabelError::Empty);
        }
        if raw.len() > 12 || !raw.bytes().all(|byte| byte.is_ascii_alphanumeric()) {
            return Err(LabelError::Invalid);
        }
        Ok(Self(raw.to_owned()))
    }

    pub fn as_str(&self) -> &str {
        &self.0
    }
}

#[derive(Debug, Clone, PartialEq, Eq)]
pub struct Reservation {
    pub event_id: u64,
    pub seat: SeatLabel,
    pub account_id: u64,
}

#[derive(Debug, Clone, PartialEq, Eq)]
pub enum ReserveError {
    SeatTaken,
    StateUnavailable,
}

/// Shared ownership of one mutex-protected map. Clones refer to the same map.
/// This is NOT a database: state is lost on process exit, and another process
/// has its own map. No authentication or idempotency is implemented.
#[derive(Debug, Default, Clone)]
pub struct ReservationBook {
    inner: Arc<Mutex<HashMap<(u64, SeatLabel), Reservation>>>,
}

impl ReservationBook {
    pub fn new() -> Self {
        Self::default()
    }

    /// Check and insert under one lock, so callers sharing this book cannot
    /// both reserve the same event and seat. Distinct events are independent.
    pub fn reserve(
        &self,
        event_id: u64,
        seat: SeatLabel,
        account_id: u64,
    ) -> Result<Reservation, ReserveError> {
        let mut entries = self.inner.lock().map_err(|_| ReserveError::StateUnavailable)?;
        let key = (event_id, seat.clone());
        if entries.contains_key(&key) {
            return Err(ReserveError::SeatTaken);
        }
        let reservation = Reservation { event_id, seat, account_id };
        entries.insert(key, reservation.clone());
        Ok(reservation)
    }

    pub fn lookup(&self, event_id: u64, seat: &SeatLabel) -> Result<Option<Reservation>, ReserveError> {
        let entries = self.inner.lock().map_err(|_| ReserveError::StateUnavailable)?;
        Ok(entries.get(&(event_id, seat.clone())).cloned())
    }
}

#[cfg(test)]
mod tests {
    use super::*;
    use std::sync::{Arc, Barrier};
    use std::thread;

    #[test]
    fn validates_input_and_retains_owned_value() {
        assert_eq!(SeatLabel::parse(""), Err(LabelError::Empty));
        assert_eq!(SeatLabel::parse("A-7"), Err(LabelError::Invalid));
        assert_eq!(SeatLabel::parse("é"), Err(LabelError::Invalid));
        assert_eq!(SeatLabel::parse("ABCDEFGHIJKLM"), Err(LabelError::Invalid));
        let label = {
            let temporary = String::from("A7");
            SeatLabel::parse(&temporary).unwrap()
        };
        assert_eq!(label.as_str(), "A7");
    }

    #[test]
    fn same_seat_in_distinct_events_can_be_reserved() {
        let book = ReservationBook::new();
        let seat = SeatLabel::parse("A7").unwrap();
        assert!(book.reserve(10, seat.clone(), 1).is_ok());
        assert!(book.reserve(11, seat.clone(), 2).is_ok());
        assert_eq!(book.lookup(10, &seat).unwrap().unwrap().account_id, 1);
        assert_eq!(book.lookup(11, &seat).unwrap().unwrap().account_id, 2);
    }

    #[test]
    fn competing_callers_get_one_success_and_one_conflict() {
        let book = ReservationBook::new();
        let seat = SeatLabel::parse("A7").unwrap();
        let barrier = Arc::new(Barrier::new(3));
        let mut threads = Vec::new();
        for account in [10, 11] {
            let (book, seat, barrier) = (book.clone(), seat.clone(), barrier.clone());
            threads.push(thread::spawn(move || {
                barrier.wait();
                book.reserve(42, seat, account)
            }));
        }
        barrier.wait();
        let results: Vec<_> = threads.into_iter().map(|thread| thread.join().unwrap()).collect();
        assert_eq!(results.iter().filter(|result| result.is_ok()).count(), 1);
        assert_eq!(results.iter().filter(|result| matches!(result, Err(ReserveError::SeatTaken))).count(), 1);
        let winner = results.into_iter().find_map(Result::ok).unwrap();
        assert_eq!(book.lookup(42, &seat).unwrap(), Some(winner));
    }
}
