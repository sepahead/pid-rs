//! One offline comparison for one recorded table. Feed k then k*k counts by row.
//! The caller tests data identity and numerical agreement. No image I/O here.
#![forbid(unsafe_code)]
use pid_core::stable::categorical::{
    discrete_sxpid2_averaged, discrete_sxpid2_averaged_with_budget,
    discrete_sxpid2_resource_estimate,
};
use pid_core::{DiscreteMatRef, PidError, ResourceBudget};
use std::io::{self, Read};

type Checked<T> = Result<T, Box<dyn std::error::Error>>;

fn table() -> Checked<(usize, usize, Vec<usize>)> {
    let mut buffer = String::new();
    io::stdin().lock().take(1025).read_to_string(&mut buffer)?;
    if buffer.len() > 1024 {
        return Err("long input".into());
    }
    let mut words = buffer.split_ascii_whitespace();
    let k = words.next().ok_or("missing size")?.parse::<usize>()?;
    if !matches!(k, 2 | 4 | 8) {
        return Err("band count".into());
    }
    let mut counts = Vec::with_capacity(k * k);
    let mut n = 0;
    for _ in 0..k * k {
        let c = words.next().ok_or("missing cell")?.parse::<usize>()?;
        if c > 4_000_000 - n {
            return Err("too many rows".into());
        }
        n += c;
        counts.push(c);
    }
    if words.next().is_some() {
        return Err("extra field".into());
    }
    if n < 3_000_000 {
        return Err("too few rows".into());
    }
    Ok((k, n, counts))
}

fn main() -> Checked<()> {
    let (k, n, counts) = table()?;
    let (mut a, mut b, mut t) = (Vec::new(), Vec::new(), Vec::new());
    a.try_reserve_exact(n)?;
    b.try_reserve_exact(n)?;
    t.try_reserve_exact(n)?;
    for (index, &c) in counts.iter().enumerate() {
        a.extend(std::iter::repeat_n(index / k, c));
        b.extend(std::iter::repeat_n(index % k, c));
    }
    t.resize(n, 0);
    let x = DiscreteMatRef::new(&a, n, 1)?;
    let y = DiscreteMatRef::new(&b, n, 1)?;
    let target = DiscreteMatRef::new(&t, n, 1)?;

    // No pointwise output. At most 64 occupied triples, irrespective of n.
    let estimate = discrete_sxpid2_resource_estimate(x, y, target, false)?;
    let bytes = estimate.estimated_bytes;
    let ops = estimate.operations_hint;
    if bytes > 4_000_000_000 || ops > 513_000_000_000_000 || estimate.pairwise_distances != 0 {
        return Err("outside study budget".into());
    }
    let mut budget = ResourceBudget::default();
    if !matches!(discrete_sxpid2_averaged(x,y,target),
        Err(PidError::ResourceLimitExceeded {
            operation:"discrete_sxpid2_averaged",resource:"bytes",requested,limit:1_073_741_824,..
        }) if requested == bytes && requested > 1_073_741_824)
    {
        return Err("expected byte refusal".into());
    }
    budget.max_bytes = u64::try_from(bytes)?;
    if !matches!(discrete_sxpid2_averaged_with_budget(x,y,target,budget),
        Err(PidError::ResourceLimitExceeded {
            operation:"discrete_sxpid2_averaged",resource:"operations_hint",requested,limit:10_000_000_000,..
        }) if requested==ops && requested > 10_000_000_000)
    {
        return Err("expected work refusal".into());
    }
    budget.max_operations_hint = ops;
    budget.max_threads = 1;
    let sx = discrete_sxpid2_averaged_with_budget(x, y, target, budget)?;
    if sx.pointwise_included || !sx.pointwise.is_empty() {
        return Err("unexpected pointwise output".into());
    }
    print!("{k} {n} {bytes} {ops}");
    for term in [sx.red, sx.unq1, sx.unq2, sx.syn] {
        print!(
            " {:.17e} {:.17e} {:.17e}",
            term.informative_nats(),
            term.misinformative_nats(),
            term.net_nats()
        );
    }
    println!(
        " {:.17e} {:.17e} {:.17e}",
        sx.mi_s1_t, sx.mi_s2_t, sx.mi_s1s2_t
    );
    Ok(())
}
