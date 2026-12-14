//! What changes when we estimate information from both sources together?
//!
//! Use the original scales. In the ideal model two independent standard normal
//! sources and independent standard normal noise give `T = S1 + S2 + 0.2 * noise`.
//! The positive noise gives the three variables a joint density. This motivates
//! the support declaration. The 500 deterministic rows cannot verify it.
//! The model does not prescribe the signs of estimated atoms.
//!
//! The experimental two-source partial information decomposition (PID2) uses
//! Ehrlich and colleagues' continuous redundancy estimate and three mutual
//! information estimates of Kraskov, Stögbauer and Grassberger (KSG). All four
//! estimates use the same rows and the third neighbour. Run with
//!
//! ```text
//! cargo run --locked --release -p pid-core --example ksg_and_pid --features experimental-continuous
//! ```
use pid_core::experimental::continuous::{pid2_isx_estimate, Pid2Config, Pid2Result};
use pid_core::MatRef;

/// Plain xorshift64 (left 13, right 7, left 17) and Box–Muller.
/// Retry a zero first draw before taking the logarithm.
struct Rng(u64);
impl Rng {
    fn unit(&mut self) -> f64 {
        self.0 ^= self.0 << 13;
        self.0 ^= self.0 >> 7;
        self.0 ^= self.0 << 17;
        (self.0 >> 11) as f64 / ((1u64 << 53) as f64)
    }
    fn normal(&mut self) -> f64 {
        let u1 = loop {
            let draw = self.unit();
            if draw > 0.0 {
                break draw;
            }
        };
        let u2 = self.unit();
        (-2.0 * u1.ln()).sqrt() * (std::f64::consts::TAU * u2).cos()
    }
}

fn main() -> Result<(), pid_core::PidError> {
    let n = 500;
    let mut rng = Rng(0x1234_5678_9abc_def0);
    let (mut s1, mut s2, mut t) = (Vec::new(), Vec::new(), Vec::new());
    for _ in 0..n {
        let a = rng.normal();
        let b = rng.normal();
        s1.push(a);
        s2.push(b);
        t.push(a + b + 0.2 * rng.normal());
    }

    let s1 = MatRef::new(&s1, n, 1)?;
    let s2 = MatRef::new(&s2, n, 1)?;
    let t = MatRef::new(&t, n, 1)?;

    // Keep the three signed KSG estimates used to construct the atoms.
    let cfg = Pid2Config::assume_regular_full_dimensional();
    let terms = pid2_isx_estimate(s1, s2, t, &cfg)?;
    let pid = Pid2Result::from_estimate(terms)?;
    let sum = pid.redundancy + pid.unique_s1 + pid.unique_s2 + pid.synergy;

    println!("KSG estimates on the same 500 rows (nats):");
    println!("  I(S1; T)     = {:.4}", terms.mi_s1_t);
    println!("  I(S2; T)     = {:.4}", terms.mi_s2_t);
    println!("  I(S1,S2; T)  = {:.4}", terms.mi_s1s2_t);
    println!("\nExperimental continuous PID2 estimates (nats):");
    println!("  Redundancy   = {:.4}", pid.redundancy);
    println!("  Unique(S1)   = {:.4}", pid.unique_s1);
    println!("  Unique(S2)   = {:.4}", pid.unique_s2);
    println!("  Synergy      = {:.4}", pid.synergy);

    // This ordinary sum is a diagnostic. The constructor uses a separate
    // reconstruction check on the represented estimates.
    println!("  Sum before display rounding = {sum:.4}");
    println!(
        "  Sum minus joint estimate = {:+.6e}",
        sum - terms.mi_s1s2_t
    );
    Ok(())
}
