//! Discrete shared-exclusions PID (`i^sx_∩`, Makkeh–Gutknecht–Wibral 2021) on canonical logic
//! gates. See tests/sxpid_reference.rs for the stored two-source pointwise
//! vectors from Abzinger/SxPID and the separate mean for AND from IDTxl.
//! The program calculates each table locally in nats. Run with
//!
//! ```text
//! cargo run --release --example discrete_sxpid
//! ```
//!
//! Each table uses four equally likely input pairs. The signed atoms sum to
//! the joint mutual information in exact arithmetic. Compare the stored sum
//! and the returned joint value before rounding either to four decimals.
use pid_core::stable::categorical::{discrete_sxpid2, DiscreteSxPid2Result};
use pid_core::DiscreteMatRef;

/// Build an exactly-enumerated 2-input gate from `(s1, s2, t)` rows.
fn gate(rows: &[(usize, usize, usize)]) -> DiscreteSxPid2Result {
    let (mut s1, mut s2, mut t) = (Vec::new(), Vec::new(), Vec::new());
    for &(a, b, c) in rows {
        s1.push(a);
        s2.push(b);
        t.push(c);
    }
    let n = rows.len();
    let s1 = DiscreteMatRef::new(&s1, n, 1).unwrap();
    let s2 = DiscreteMatRef::new(&s2, n, 1).unwrap();
    let t = DiscreteMatRef::new(&t, n, 1).unwrap();
    discrete_sxpid2(s1, s2, t).unwrap()
}

fn show(name: &str, note: &str, r: &DiscreteSxPid2Result) {
    let sum = r.unq1.net_nats() + r.unq2.net_nats() + r.syn.net_nats() + r.red.net_nats();
    println!("{name}  ({note})");
    println!(
        "  Red = {:>7.4}   Unq1 = {:.4}   Unq2 = {:.4}   Syn = {:.4}",
        r.red.net_nats(),
        r.unq1.net_nats(),
        r.unq2.net_nats(),
        r.syn.net_nats(),
    );
    println!(
        "  Sum = {sum:.4}   Joint information = {:.4}   Difference = {:+.6e}",
        r.mi_s1s2_t,
        sum - r.mi_s1s2_t
    );
}

fn main() {
    // XOR: T = S1 ⊕ S2.
    show(
        "XOR ",
        "negative signed shared information for this gate",
        &gate(&[(0, 0, 0), (0, 1, 1), (1, 0, 1), (1, 1, 0)]),
    );
    // AND: T = S1 ∧ S2.
    show(
        "AND ",
        "I_min would give Red = 0.2158, i^sx attributes less",
        &gate(&[(0, 0, 0), (0, 1, 0), (1, 0, 0), (1, 1, 1)]),
    );
    // COPY: T = (S1, S2) encoded as 2*s1 + s2; independent sources.
    show(
        "COPY",
        "T = (S1,S2), independent sources, two-bit copy",
        &gate(&[(0, 0, 0), (0, 1, 1), (1, 0, 2), (1, 1, 3)]),
    );

    // Compare the two components at each occupied row.
    let xor = gate(&[(0, 0, 0), (0, 1, 1), (1, 0, 1), (1, 1, 0)]);
    println!("\nXOR pointwise redundancy (each realization, nats):");
    for p in &xor.pointwise {
        println!(
            "  s1={:?} s2={:?} t={:?}  count={} p={:.3}  red(net)={:+.4}  [inf {:+.4} − misinf {:+.4}]",
            p.s1,
            p.s2,
            p.t,
            p.empirical_count,
            p.empirical_probability,
            p.red.net_nats(),
            p.red.informative_nats(),
            p.red.misinformative_nats()
        );
    }
}
