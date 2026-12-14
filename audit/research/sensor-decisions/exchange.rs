//! Print binary64 components for the offline count-table audit in exchange.py.
#![forbid(unsafe_code)]

use pid_core::stable::categorical::discrete_sxpid2;
use pid_core::{DiscreteMatRef, PidResult};

fn emit(id: usize, counts: [usize; 8]) -> PidResult<()> {
    let states: Vec<usize> = counts
        .into_iter()
        .enumerate()
        .flat_map(|(state, count)| std::iter::repeat_n(state, count))
        .collect();
    let column = |shift: usize| states.iter().map(|s| (s >> shift) & 1).collect::<Vec<_>>();
    let (x, y, t) = (column(2), column(1), column(0));
    let n = states.len();
    let result = discrete_sxpid2(
        DiscreteMatRef::new(&x, n, 1)?,
        DiscreteMatRef::new(&y, n, 1)?,
        DiscreteMatRef::new(&t, n, 1)?,
    )?;
    print!(
        "{id} {:016x} {:016x} {:016x}",
        result.syn.informative_nats().to_bits(),
        result.syn.misinformative_nats().to_bits(),
        result.syn.net_nats().to_bits()
    );
    for point in result.pointwise {
        let state = 4 * point.s1[0] + 2 * point.s2[0] + point.t[0];
        let plus = point.empirical_probability * point.syn.informative_nats();
        let minus = point.empirical_probability * point.syn.misinformative_nats();
        print!(" {state} {:016x} {:016x}", plus.to_bits(), minus.to_bits());
    }
    println!();
    Ok(())
}

fn main() -> PidResult<()> {
    for mask in 1..=255 {
        emit(mask, std::array::from_fn(|i| (mask >> i) & 1))?;
    }
    emit(256, [0, 1, 1, 1, 2, 1, 5, 1])?;
    emit(257, [0, 1, 2, 1, 1, 1, 5, 1])
}
