//! A reproducible *measurement exercise*, not a capacity estimate for a service.
//! Four threads issue unique in-memory reservations against one mutex.
use reservation_lab::{ReservationBook, SeatLabel};
use std::sync::{Arc, Barrier};
use std::thread;
use std::time::Instant;

const WORKERS: usize = 4;
const PER_WORKER: usize = 5_000;

fn percentile_us(sorted_ns: &[u128], numerator: usize) -> f64 {
    // Nearest rank, one-based; all configured runs contain observations.
    let rank = (numerator * sorted_ns.len()).div_ceil(100);
    sorted_ns[rank.saturating_sub(1)] as f64 / 1_000.0
}

fn run(label: &str, per_worker: usize) {
    let book = ReservationBook::new();
    let barrier = Arc::new(Barrier::new(WORKERS + 1));
    let mut threads = Vec::new();
    for worker in 0..WORKERS {
        let book = book.clone();
        let barrier = barrier.clone();
        let labels: Vec<_> = (0..per_worker)
            .map(|i| SeatLabel::parse(&format!("S{}", worker * per_worker + i)).unwrap())
            .collect();
        threads.push(thread::spawn(move || {
            let mut samples = Vec::with_capacity(labels.len());
            let mut failures = 0;
            barrier.wait();
            for label in labels {
                let start = Instant::now();
                if book.reserve(42, label, worker as u64).is_err() {
                    failures += 1;
                }
                samples.push(start.elapsed().as_nanos());
            }
            (samples, failures)
        }));
    }
    let start = Instant::now();
    barrier.wait();
    let mut all = Vec::with_capacity(WORKERS * per_worker);
    let mut failures = 0;
    for worker in threads {
        let (samples, bad) = worker.join().expect("worker thread panicked");
        all.extend(samples);
        failures += bad;
    }
    let elapsed = start.elapsed();
    all.sort_unstable();
    let total = all.len();
    let success = total - failures;
    let throughput = success as f64 / elapsed.as_secs_f64();
    println!("run={label} workers={WORKERS} attempts={total} success={success} failures={failures} elapsed_ms={:.3} success_per_sec={throughput:.1} p50_us={:.3} p95_us={:.3} p99_us={:.3}",
        elapsed.as_secs_f64() * 1000.0, percentile_us(&all, 50), percentile_us(&all, 95), percentile_us(&all, 99));
    assert_eq!(failures, 0, "the all-unique workload should not conflict");
}

fn main() {
    run("warmup", 500);
    for run_number in 1..=3 {
        run(&run_number.to_string(), PER_WORKER);
    }
}
