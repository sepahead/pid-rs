//! Read scheduled integer requests and classify each prefix by exact equality.
//! No simulator, feedback, timing or physical commands are executed here.
#![forbid(unsafe_code)]

use pid_core::stable::categorical::{
    discrete_sxpid2, discrete_sxpid2_averaged, DiscreteSxPid2Result,
};
use pid_core::DiscreteMatRef;
use std::error::Error;
use std::io::{self, Read};

type Result<T> = std::result::Result<T, Box<dyn Error>>;
const TARGET: [usize; 4] = [0, 1, 2, 3];

fn classes<const N: usize>(histories: &[Vec<[i32; N]>; 4]) -> Result<[usize; 4]> {
    let mut keys = [0; 4];
    for (i, history) in histories.iter().enumerate() {
        keys[i] = histories
            .iter()
            .position(|v| v == history)
            .ok_or("lost row")?;
    }
    Ok(keys)
}

fn means(index: usize, tag: &str, data: &DiscreteSxPid2Result) {
    print!("{index} {tag}");
    for a in [&data.red, &data.unq1, &data.unq2, &data.syn] {
        print!(
            " {:.17e} {:.17e} {:.17e}",
            a.informative_nats(),
            a.misinformative_nats(),
            a.net_nats()
        );
    }
    println!(
        " {:.17e} {:.17e} {:.17e}",
        data.mi_s1_t, data.mi_s2_t, data.mi_s1s2_t
    );
}

fn measure(index: usize, e: [usize; 4], w: [usize; 4]) -> Result<()> {
    let a = DiscreteMatRef::new(&e, 4, 1)?;
    let b = DiscreteMatRef::new(&w, 4, 1)?;
    let t = DiscreteMatRef::new(&TARGET, 4, 1)?;
    let all = discrete_sxpid2(a, b, t)?;
    let averaged = discrete_sxpid2_averaged(a, b, t)?;
    if !all.pointwise_included
        || all.pointwise.len() != 4
        || averaged.pointwise_included
        || !averaged.pointwise.is_empty()
    {
        return Err("wrong retention".into());
    }
    let mut seen = [false; 4];
    for row in &all.pointwise {
        let [k] = row.t.as_slice() else {
            return Err("target shape".into());
        };
        let k = *k;
        if k >= 4
            || seen[k]
            || row.s1 != [e[k]]
            || row.s2 != [w[k]]
            || row.empirical_count != 1
            || row.empirical_probability != 0.25
        {
            return Err("wrong label, count or repeated setting".into());
        }
        seen[k] = true;
        print!("{index} {k} {} {}", e[k], w[k]);
        for atom in [&row.red, &row.unq1, &row.unq2, &row.syn] {
            print!(
                " {:.17e} {:.17e} {:.17e}",
                atom.informative_nats(),
                atom.misinformative_nats(),
                atom.net_nats()
            );
        }
        println!();
    }
    means(index, "full", &all);
    means(index, "average", &averaged);
    Ok(())
}

fn execute(input: &str) -> Result<()> {
    let mut rows = input.lines();
    let mut index = 0;
    for run in 0..20 {
        let mut east: [Vec<[i32; 2]>; 4] = std::array::from_fn(|_| Vec::new());
        let mut west: [Vec<[i32; 3]>; 4] = std::array::from_fn(|_| Vec::new());
        for tick in 1..=64 {
            for setting in TARGET {
                let row = rows.next().ok_or("missing request")?;
                let fields = row
                    .split_ascii_whitespace()
                    .map(str::parse)
                    .collect::<std::result::Result<Vec<i32>, _>>()?;
                let [r, t, s, a, b, c, d, z] = fields[..] else {
                    return Err("record length".into());
                };
                if r != run
                    || t != tick
                    || usize::try_from(s)? != setting
                    || fields[3..].iter().any(|q| !(-5000..=5000).contains(q))
                {
                    return Err("run, tick, setting or request out of bounds".into());
                }
                east[setting].push([a, b]);
                west[setting].push([c, d, z]);
            }
            measure(index, classes(&east)?, classes(&west)?)?;
            index += 1;
        }
    }
    if rows.next().is_some() || index != 1280 {
        return Err("unexpected inventory".into());
    }
    measure(index, [0, 0, 2, 2], [0, 1, 0, 1])?;
    measure(index + 1, [0, 0, 2, 3], [0, 1, 2, 2])
}

fn main() -> Result<()> {
    let mut input = String::new();
    io::stdin().take(524_289).read_to_string(&mut input)?;
    if input.len() > 524_288 {
        return Err("too much data".into());
    }
    execute(&input)
}
