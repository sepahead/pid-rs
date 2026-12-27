//! Scope-limited reader for the two-source informative components.
//! Each line has the case name, mode (both / constant) and triples
//! of (source 1 label, source 2 label, multiplicity) for the positive cells.
#![forbid(unsafe_code)]

use pid_core::stable::categorical::{
    discrete_sxpid2, discrete_sxpid2_resource_estimate, discrete_sxpid2_with_budget,
};
use pid_core::{DiscreteMatRef, PidError, ResourceBudget};
use std::collections::{BTreeMap, BTreeSet};
use std::io::{self, BufRead};

fn close(a: f64, b: f64) {
    assert!((a - b).abs() <= 1e-11, "component {a} versus {b}");
}

fn check(cells: &BTreeMap<(usize, usize), usize>, paired: bool) -> [f64; 4] {
    let n: usize = cells.values().sum();
    assert!((1..=2_000_000).contains(&n), "size");
    let mut a = Vec::with_capacity(n);
    let mut b = Vec::with_capacity(n);
    let mut t = Vec::with_capacity(n);
    let mut rows = BTreeMap::<usize, usize>::new();
    let mut cols = BTreeMap::<usize, usize>::new();
    let mut keys = BTreeMap::new();
    for (index, (&(i, j), &count)) in cells.iter().enumerate() {
        a.extend(std::iter::repeat_n(i, count));
        b.extend(std::iter::repeat_n(j, count));
        let code = if paired { index } else { 0 };
        t.extend(std::iter::repeat_n(code, count));
        keys.insert((i, j), code);
        *rows.entry(i).or_default() += count;
        *cols.entry(j).or_default() += count;
    }
    let x = DiscreteMatRef::new(&a, n, 1).expect("first");
    let y = DiscreteMatRef::new(&b, n, 1).expect("second");
    let target = DiscreteMatRef::new(&t, n, 1).expect("target");
    let default = discrete_sxpid2(x, y, target);
    let sx = if n == 2_000_000 {
        assert!(
            !paired && cells.keys().all(|&(i, j)| i < 2 && j < 2),
            "activity table"
        );
        let budget = 2_256_004_800;
        let estimate = discrete_sxpid2_resource_estimate(x, y, target, true).expect("estimate");
        assert_eq!(
            estimate.estimated_bytes,
            u128::from(budget),
            "study estimate"
        );
        assert!(
            matches!(
                default,
                Err(PidError::ResourceLimitExceeded {
                    operation: "discrete_sxpid2",
                    resource: "bytes",
                    requested: 2_256_004_800,
                    limit: 1_073_741_824,
                    ..
                })
            ),
            "expected default refusal"
        );
        let mut limit = ResourceBudget::default();
        limit.max_bytes = budget;
        assert_eq!(
            estimate.operations_hint, 128_001_498_001_088,
            "study operations"
        );
        assert!(
            matches!(
                discrete_sxpid2_with_budget(x, y, target, limit),
                Err(PidError::ResourceLimitExceeded {
                    operation: "discrete_sxpid2",
                    resource: "operations_hint",
                    requested: 128_001_498_001_088,
                    limit: 10_000_000_000,
                    ..
                })
            ),
            "expected operation refusal"
        );
        limit.max_operations_hint = 128_001_498_001_088;
        discrete_sxpid2_with_budget(x, y, target, limit)
    } else {
        default
    }
    .expect("categorical PID");
    assert!(
        sx.pointwise_included && sx.pointwise.len() == cells.len(),
        "support"
    );
    let mut sums = [0.0; 4];
    let mut seen = BTreeSet::new();
    for x in &sx.pointwise {
        assert_eq!((x.s1.len(), x.s2.len(), x.t.len()), (1, 1, 1), "labels");
        let (i, j) = (x.s1[0], x.s2[0]);
        assert!(seen.insert((i, j)), "duplicate state");
        assert_eq!(x.t[0], keys[&(i, j)], "target");
        let c = cells[&(i, j)];
        assert_eq!(c, x.empirical_count, "cell");
        let w = c as f64 / n as f64;
        close(w, x.empirical_probability);
        let (r, s) = (rows[&i] as f64, cols[&j] as f64);
        let u = r + s - c as f64;
        let plus = [
            (n as f64 / u).ln(),
            (u / r).ln(),
            (u / s).ln(),
            (r * s / (c as f64 * u)).ln(),
        ];
        for (k, v) in [x.red, x.unq1, x.unq2, x.syn].into_iter().enumerate() {
            close(plus[k], v.informative_nats());
            close(if paired { 0.0 } else { plus[k] }, v.misinformative_nats());
            close(if paired { plus[k] } else { 0.0 }, v.net_nats());
            sums[k] += w * plus[k];
        }
    }
    let mut returned = [0.0; 4];
    for (k, v) in [sx.red, sx.unq1, sx.unq2, sx.syn].into_iter().enumerate() {
        returned[k] = v.informative_nats();
        close(sums[k], returned[k]);
        close(if paired { 0.0 } else { sums[k] }, v.misinformative_nats());
        close(if paired { sums[k] } else { 0.0 }, v.net_nats());
    }
    close(sx.mi_s1_t, if paired { sums[0] + sums[1] } else { 0.0 });
    close(sx.mi_s2_t, if paired { sums[0] + sums[2] } else { 0.0 });
    close(sx.mi_s1s2_t, if paired { sums.iter().sum() } else { 0.0 });
    returned
}

fn main() {
    let mut cases = BTreeSet::new();
    for line in io::stdin().lock().lines() {
        let line = line.expect("input");
        let mut words = line.split_ascii_whitespace();
        let name = words.next().expect("identifier");
        assert!(cases.insert(name.to_owned()), "duplicate name");
        let both = match words.next() {
            Some("both") => true,
            Some("constant") => false,
            _ => panic!("mode"),
        };
        let mut cells = BTreeMap::new();
        let mut ints = words.map(|s| s.parse::<usize>().expect("integer"));
        while let Some(i) = ints.next() {
            let j = ints.next().expect("second index");
            let count = ints.next().expect("count");
            assert!(
                i < 1000 && j < 1000 && (1..=2_000_000).contains(&count),
                "limits"
            );
            assert!(cells.insert((i, j), count).is_none(), "repeated cell");
            assert!(cells.len() <= 1000, "support limit");
        }
        let v = check(&cells, false);
        if both {
            let other = check(&cells, true);
            for k in 0..4 {
                close(v[k], other[k]);
            }
        }
        println!(
            "{name} {} {} {:.17e} {:.17e} {:.17e} {:.17e}",
            if both { 2 } else { 1 },
            cells.len(),
            v[0],
            v[1],
            v[2],
            v[3]
        );
    }
    assert!(!cases.is_empty(), "no cases");
}
