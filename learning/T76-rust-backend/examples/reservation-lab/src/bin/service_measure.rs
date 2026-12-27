//! A loopback HTTP-shaped teaching fixture. This is not a general HTTP server.
use reservation_lab::{ReservationBook, ReserveError, SeatLabel};
use std::io::{self, BufRead, BufReader, Read, Write};
use std::net::{SocketAddr, TcpListener, TcpStream};
use std::sync::{Arc, Barrier};
use std::thread;
use std::time::{Duration, Instant};

const WORKERS: usize = 4;
const PER_WORKER: usize = 500;
const IO_LIMIT: Duration = Duration::from_secs(5);

fn respond(mut stream: TcpStream, book: &ReservationBook) -> io::Result<()> {
    stream.set_read_timeout(Some(IO_LIMIT))?;
    stream.set_write_timeout(Some(IO_LIMIT))?;

    // Limit the request line and headers together. The fixture has no body.
    let mut reader = BufReader::new(&mut stream).take(4097);
    let mut first = String::new();
    reader.read_line(&mut first)?;
    let mut bytes = first.len();
    if bytes > 4096 || !first.ends_with("\r\n") {
        return Err(io::Error::new(io::ErrorKind::InvalidData, "request line limit"));
    }
    loop {
        let mut header = String::new();
        if reader.read_line(&mut header)? == 0 {
            return Err(io::Error::new(io::ErrorKind::UnexpectedEof, "incomplete headers"));
        }
        bytes += header.len();
        if bytes > 4096 {
            return Err(io::Error::new(io::ErrorKind::InvalidData, "header limit"));
        }
        if header == "\r\n" {
            break;
        }
    }
    drop(reader);

    let seat = first.strip_prefix("POST /reserve/")
        .and_then(|rest| rest.strip_suffix(" HTTP/1.1\r\n"))
        .and_then(|raw| SeatLabel::parse(raw).ok());
    let status = match seat {
        Some(seat) => match book.reserve(42, seat, 10) {
            Ok(_) => "201 Created",
            Err(ReserveError::SeatTaken) => "409 Conflict",
            Err(ReserveError::StateUnavailable) => "500 Internal Server Error",
        },
        None => "400 Bad Request",
    };
    write!(stream, "HTTP/1.1 {status}\r\nContent-Length: 0\r\nConnection: close\r\n\r\n")?;
    stream.flush()
}

fn request(addr: SocketAddr, label: &str) -> io::Result<u16> {
    let mut stream = TcpStream::connect_timeout(&addr, IO_LIMIT)?;
    stream.set_read_timeout(Some(IO_LIMIT))?;
    stream.set_write_timeout(Some(IO_LIMIT))?;
    write!(stream, "POST /reserve/{label} HTTP/1.1\r\nHost: localhost\r\nContent-Length: 0\r\nConnection: close\r\n\r\n")?;
    let mut response = String::new();
    stream.read_to_string(&mut response)?;
    response.lines().next()
        .and_then(|line| line.split_whitespace().nth(1))
        .and_then(|status| status.parse().ok())
        .ok_or_else(|| io::Error::new(io::ErrorKind::InvalidData, "missing status"))
}

// Nearest-rank percentile for a nonempty, sorted set of nanosecond samples.
fn percentile(sorted_ns: &[u128], percent: usize) -> f64 {
    sorted_ns[(percent * sorted_ns.len()).div_ceil(100) - 1] as f64 / 1_000.0
}

fn run(label: &str, per_worker: usize, idle: Duration) -> io::Result<()> {
    let attempts = WORKERS * per_worker;
    let listener = TcpListener::bind("127.0.0.1:0")?;
    listener.set_nonblocking(true)?;
    let addr = listener.local_addr()?;
    let server = thread::spawn(move || -> io::Result<usize> {
        let book = ReservationBook::new();
        let deadline = Instant::now() + Duration::from_secs(30);
        let mut accepted = 0;
        let mut server_errors = 0;
        while accepted < attempts && Instant::now() < deadline {
            match listener.accept() {
                Ok((stream, _)) => {
                    accepted += 1;
                    if respond(stream, &book).is_err() {
                        server_errors += 1;
                    }
                }
                Err(e) if e.kind() == io::ErrorKind::WouldBlock => thread::sleep(idle),
                Err(e) => return Err(e),
            }
        }
        if accepted != attempts {
            return Err(io::Error::new(io::ErrorKind::TimedOut, "server did not accept every attempt"));
        }
        Ok(server_errors)
    });

    let barrier = Arc::new(Barrier::new(WORKERS + 1));
    let mut threads = Vec::new();
    for worker in 0..WORKERS {
        let barrier = barrier.clone();
        let labels: Vec<_> = (0..per_worker)
            .map(|i| format!("S{}", worker * per_worker + i))
            .collect();
        threads.push(thread::spawn(move || {
            let mut samples = Vec::with_capacity(per_worker);
            let mut failures = 0;
            barrier.wait();
            for label in labels {
                let start = Instant::now();
                if !matches!(request(addr, &label), Ok(201)) {
                    failures += 1;
                }
                samples.push(start.elapsed().as_nanos());
            }
            (samples, failures)
        }));
    }

    let start = Instant::now();
    barrier.wait();
    let mut all = Vec::with_capacity(attempts);
    let mut failures = 0;
    for thread in threads {
        let (samples, bad) = thread.join().expect("client worker panicked");
        all.extend(samples);
        failures += bad;
    }
    let server_errors = server.join().expect("server panicked")?;
    let elapsed = start.elapsed();
    all.sort_unstable();
    let success = attempts - failures;
    println!(
        "service_run={label} idle_us={} workers={WORKERS} attempts={attempts} success={success} failures={failures} server_errors={server_errors} elapsed_ms={:.3} success_per_sec={:.1} p50_us={:.3} p95_us={:.3} p99_us={:.3}",
        idle.as_micros(), elapsed.as_secs_f64() * 1_000.0, success as f64 / elapsed.as_secs_f64(),
        percentile(&all, 50), percentile(&all, 95), percentile(&all, 99)
    );
    if failures != 0 || server_errors != 0 {
        return Err(io::Error::other("fixture observed failures"));
    }
    Ok(())
}

fn main() -> io::Result<()> {
    let baseline = Duration::from_micros(200);
    let candidate = Duration::from_micros(50);
    run("warmup_baseline", 50, baseline)?;
    run("warmup_candidate", 50, candidate)?;
    for i in 1..=3 {
        // Alternate the first configuration to reduce fixed ordering effects.
        let order = if i % 2 == 1 {
            [("baseline", baseline), ("candidate", candidate)]
        } else {
            [("candidate", candidate), ("baseline", baseline)]
        };
        for (name, idle) in order {
            run(&format!("{name}_{i}"), PER_WORKER, idle)?;
        }
    }
    Ok(())
}

#[cfg(test)]
mod tests {
    use super::*;

    #[test]
    fn loopback_responses_distinguish_success_conflict_and_invalid_label() {
        let listener = TcpListener::bind("127.0.0.1:0").unwrap();
        let addr = listener.local_addr().unwrap();
        let server = thread::spawn(move || {
            let book = ReservationBook::new();
            for _ in 0..3 {
                let (stream, _) = listener.accept().unwrap();
                respond(stream, &book).unwrap();
            }
        });
        assert_eq!(request(addr, "A7").unwrap(), 201);
        assert_eq!(request(addr, "A7").unwrap(), 409);
        assert_eq!(request(addr, "bad-").unwrap(), 400);
        server.join().unwrap();
    }
}
