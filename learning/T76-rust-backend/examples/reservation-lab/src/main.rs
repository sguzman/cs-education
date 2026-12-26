use reservation_lab::{ReservationBook, ReserveError, SeatLabel};

fn main() -> Result<(), Box<dyn std::error::Error>> {
    let seat = SeatLabel::parse("A7").map_err(|error| format!("invalid seat: {error:?}"))?;
    let book = ReservationBook::new();
    let first = book.reserve(42, seat.clone(), 10);
    let second = book.reserve(42, seat, 11);
    println!("First request: {first:?}");
    println!("Second request: {second:?}");
    assert!(first.is_ok());
    assert_eq!(second, Err(ReserveError::SeatTaken));
    Ok(())
}
