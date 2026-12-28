//! Independent pair test and categorical shared-exclusion calculation.
//! Compile as a standalone client of the pinned pid-core library. No NCP dependency.
#![forbid(unsafe_code)]

use pid_core::stable::categorical::discrete_sxpid2_averaged;
use pid_core::DiscreteMatRef;
use std::collections::BTreeSet;
use std::error::Error;

type Record = [usize; 5];

fn commands(limited: bool) -> BTreeSet<(usize, usize, usize)> {
    let mut table = BTreeSet::new();
    for x in 0..=if limited { 5 } else { 50 } {
        for y in 0..=if limited { 5 } else { 10 } {
            for z in 0..=if limited { 10 } else { 0 } {
                let mut value = 0_i32;
                for part in [-1000 * z, -100 * x, 1000 * y] {
                    value = (value + part).clamp(-5000, 5000);
                }
                let q = ((value + 5000) / 100) as usize;
                table.insert(((x + 10 * z).min(50) as usize, y as usize, q));
            }
        }
    }
    table
}

fn conflicts(rows: &[Record]) -> usize {
    // A difference is harmless if even the union of two possible faulty groups
    // cannot hide all changed fields. Bit 0 represents u and bit 4 represents c.
    let masks = [0b00011_usize, 0b00110, 0b01000, 0b10000];
    let mut total = 0;
    for (i, row) in rows.iter().enumerate() {
        for other in &rows[..i] {
            if row[3] != other[3] {
                let delta = (0..5)
                    .filter(|&j| row[j] != other[j])
                    .fold(0, |a, j| a | (1 << j));
                if masks
                    .iter()
                    .any(|a| masks.iter().any(|b| delta & !(a | b) == 0))
                {
                    total += 1;
                }
            }
        }
    }
    total
}

fn label(name: &str, q: usize) -> usize {
    // Count the admissible labels below q, independently of the ceiling formula.
    let rank = (0..q).filter(|p| *p % 10 == 0 || *p % 10 >= 5).count();
    match name {
        "absent" => 0,
        "sign" => usize::from(q >= 50) + usize::from(q > 50),
        "raw5" => q & 31,
        "raw6" => q & 63,
        "mod51" => q % 51,
        "reserve" if q == 100 => 51,
        "reserve" => q % 51,
        "copy" => q,
        "rank" => rank,
        "rank31" => rank % 31,
        "rank32" => rank & 31,
        _ => unreachable!("fixed list of codes"),
    }
}

fn main() -> Result<(), Box<dyn Error>> {
    for limited in [false, true] {
        let table = commands(limited);
        if table.len() != if limited { 186 } else { 561 } {
            return Err("incorrect support".into());
        }
        for key in [
            "absent", "sign", "raw5", "raw6", "mod51", "reserve", "copy", "rank", "rank31",
            "rank32",
        ] {
            if !limited && key.starts_with("rank") {
                continue;
            }
            let rows: Vec<Record> = table
                .iter()
                .map(|&(u, v, q)| [u, v, v, q, label(key, q)])
                .collect();
            let count = conflicts(&rows);
            for critical in [false, true] {
                let mut first = Vec::new();
                let mut second = Vec::new();
                let mut targets = Vec::new();
                for &[u, v, w, q, c] in &rows {
                    first.extend(if critical { [u, c] } else { [q, 0] });
                    second.extend(if critical { [w, c] } else { [u, v] });
                    targets.push(q);
                }
                let pid = discrete_sxpid2_averaged(
                    DiscreteMatRef::new(&first, rows.len(), 2)?,
                    DiscreteMatRef::new(&second, rows.len(), 2)?,
                    DiscreteMatRef::new(&targets, rows.len(), 1)?,
                )?;
                println!(
                    "{} {key} {critical} {count} {:.17e} {:.17e} {:.17e} {:.17e}",
                    rows.len(),
                    pid.red.informative_nats(),
                    pid.red.misinformative_nats(),
                    pid.red.net_nats(),
                    pid.mi_s1s2_t
                );
            }
        }
    }
    Ok(())
}
