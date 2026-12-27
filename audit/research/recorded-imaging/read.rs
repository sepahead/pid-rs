//! Read small binary tables on stdin. Write all occupied cells and means.
//! For columns 000 through 111 the order is first input, second input, target.
#![forbid(unsafe_code)]
use pid_core::stable::categorical::discrete_sxpid2;
use pid_core::DiscreteMatRef;
use std::collections::BTreeSet;
use std::io::{self, BufRead};

fn main() {
    let mut names = BTreeSet::new();
    for row in io::stdin().lock().lines() {
        let row = row.expect("row");
        let mut fields = row.split_ascii_whitespace();
        let name = fields.next().expect("table identifier");
        assert!(names.insert(name.to_owned()), "duplicate table");
        let counts: Vec<usize> = fields.map(|x| x.parse().expect("integer")).collect();
        assert_eq!(counts.len(), 8, "eight counts");
        assert!(counts.iter().all(|&x| x <= 5000), "count bound");
        let n = counts.iter().sum::<usize>();
        assert!((1..=5000).contains(&n), "size");
        let column = |shift: usize| {
            let mut out = Vec::with_capacity(n);
            for (i, &count) in counts.iter().enumerate() {
                out.extend(std::iter::repeat_n((i >> shift) & 1, count));
            }
            out
        };
        let a = column(2);
        let b = column(1);
        let y = column(0);
        let result = discrete_sxpid2(
            DiscreteMatRef::new(&a, n, 1).expect("first"),
            DiscreteMatRef::new(&b, n, 1).expect("second"),
            DiscreteMatRef::new(&y, n, 1).expect("target"),
        )
        .expect("discrete shared exclusions");
        assert!(result.pointwise_included, "missing local values");
        print!(
            "{name} mean {n} 1 {:.17e} {:.17e} {:.17e}",
            result.mi_s1_t, result.mi_s2_t, result.mi_s1s2_t
        );
        for value in [result.red, result.unq1, result.unq2, result.syn] {
            print!(
                " {:.17e} {:.17e} {:.17e}",
                value.informative_nats(),
                value.misinformative_nats(),
                value.net_nats()
            );
        }
        println!();
        for row in &result.pointwise {
            for source in [&row.s1, &row.s2, &row.t] {
                assert!(source.len() == 1 && source[0] <= 1, "binary label");
            }
            let key = 4 * row.s1[0] + 2 * row.s2[0] + row.t[0];
            print!(
                "{name} {key} {} {:.17e}",
                row.empirical_count, row.empirical_probability
            );
            for value in [row.red, row.unq1, row.unq2, row.syn] {
                print!(
                    " {:.17e} {:.17e} {:.17e}",
                    value.informative_nats(),
                    value.misinformative_nats(),
                    value.net_nats()
                );
            }
            println!();
        }
    }
    assert!(!names.is_empty(), "empty input");
}
