// Read-only observer in a private, test-only source export. See PLAN.md.
use super::*;
use std::fs::{File, OpenOptions};
use std::io::{BufWriter, Write};

type Trace = BufWriter<File>;

fn labels(rows: &[Vec<u8>]) -> String {
    rows.iter()
        .map(|r| r.iter().map(u8::to_string).collect::<Vec<_>>().join(","))
        .collect::<Vec<_>>()
        .join(" ")
}

fn matrices(w: &mut Trace, n: usize, general: bool) -> Vec<Vec<u8>> {
    let budget = ResourceBudget::default();
    let token = CancellationToken::new();
    let fixed = discrete_antichains_3();
    let raw = if general {
        antichains_n_with_cancellation(n, budget, &token).unwrap()
    } else if n == 3 {
        fixed.iter().map(|r| r.to_vec()).collect()
    } else {
        NODES2.iter().map(|r| r.to_vec()).collect()
    };
    writeln!(
        w,
        "R {}{} {}",
        if general { 'g' } else { 's' },
        n,
        labels(&raw)
    )
    .unwrap();
    let rules: Vec<_> = raw
        .iter()
        .map(|r| {
            let mut out = r.clone();
            if !general && n == 3 {
                while out.last() == Some(&0) {
                    out.pop();
                }
            }
            out
        })
        .collect();
    let m = rules.len();
    let order = if general {
        topo_order_n_with_cancellation(&rules, budget, &token).unwrap()
    } else if n == 3 {
        crate::discrete_pid::probe::order(&fixed)
    } else {
        // Order of evaluation inside invert2. No order predicate exists in this path.
        vec![3, 0, 1, 2]
    };
    write!(w, "T").unwrap();
    for i in &order {
        write!(w, " {i}").unwrap();
    }
    writeln!(w).unwrap();
    if general || n == 3 {
        for i in 0..m {
            write!(w, "Z ").unwrap();
            for j in 0..m {
                let below = if general {
                    leq_n(&rules[j], &rules[i])
                } else {
                    crate::discrete_pid::probe::below(fixed[j], fixed[i])
                };
                write!(w, "{}", u8::from(below)).unwrap();
            }
            writeln!(w).unwrap();
        }
    }
    for k in 0..=m {
        let mut v = vec![0.0; m];
        if k == m {
            for (j, x) in v.iter_mut().enumerate() {
                *x = (j as f64 + 1.0) * if j % 2 == 0 { 1.0 } else { -1.0 };
            }
        } else {
            v[k] = 1.0;
        }
        let y = if general {
            mobius_n_with_cancellation(&rules, &order, &v, budget, &token).unwrap()
        } else if n == 3 {
            let z = discrete_mobius_inversion_3(&fixed, &v);
            assert!(z.iter().map(|a| &a.antichain_sets).eq(rules.iter()));
            z.iter().map(|a| a.value).collect()
        } else {
            invert2(v.try_into().unwrap()).to_vec()
        };
        write!(w, "V {k}").unwrap();
        for a in y {
            write!(w, " {a}").unwrap();
        }
        writeln!(w).unwrap();
    }
    rules
}

fn triple(w: &mut Trace, a: f64, b: f64, c: f64) {
    write!(
        w,
        " {:016x}{:016x}{:016x}",
        a.to_bits(),
        b.to_bits(),
        c.to_bits()
    )
    .unwrap();
}

fn observed(w: &mut Trace, key: &[Vec<usize>], count: usize, prob: f64, atoms: &[SxPointwiseAtom]) {
    write!(w, "P ").unwrap();
    for col in key {
        assert_eq!(col.len(), 1);
        write!(w, "{}", col[0]).unwrap();
    }
    write!(w, " {count} {:016x}", prob.to_bits()).unwrap();
    for a in atoms {
        triple(
            w,
            a.informative_nats(),
            a.misinformative_nats(),
            a.net_nats(),
        );
    }
    writeln!(w).unwrap();
}

fn averages(w: &mut Trace, atoms: &[SxAveragedAtom]) {
    write!(w, "A").unwrap();
    for a in atoms {
        triple(
            w,
            a.informative_nats(),
            a.misinformative_nats(),
            a.net_nats(),
        );
    }
    writeln!(w).unwrap();
}

fn case(w: &mut Trace, general: bool, rules: &[Vec<u8>], cols: &[&[usize]]) {
    let n = cols.len() - 1;
    let size = cols[0].len();
    write!(w, "C").unwrap();
    for col in cols {
        write!(w, " ").unwrap();
        for x in *col {
            write!(w, "{x}").unwrap();
        }
    }
    writeln!(w).unwrap();
    let x: Vec<_> = cols
        .iter()
        .map(|c| DiscreteMatRef::new(c, size, 1).unwrap())
        .collect();
    if general {
        let z = discrete_sxpid_n(&x[..n], x[n]).unwrap();
        assert_eq!(z.antichains, rules);
        assert!(z.pointwise_included);
        for p in z.pointwise {
            observed(
                w,
                &p.realization,
                p.empirical_count,
                p.empirical_probability,
                &p.atoms,
            );
        }
        averages(w, &z.atoms);
    } else if n == 3 {
        let z = discrete_sxpid3(x[0], x[1], x[2], x[3]).unwrap();
        assert_eq!(z.antichains, rules);
        assert!(z.pointwise_included);
        for p in z.pointwise {
            observed(
                w,
                &[p.s0, p.s1, p.s2, p.t],
                p.empirical_count,
                p.empirical_probability,
                &p.atoms,
            );
        }
        averages(w, &z.atoms);
    } else {
        let z = discrete_sxpid2(x[0], x[1], x[2]).unwrap();
        assert!(z.pointwise_included);
        for p in z.pointwise {
            observed(
                w,
                &[p.s1, p.s2, p.t],
                p.empirical_count,
                p.empirical_probability,
                &[p.unq1, p.unq2, p.syn, p.red],
            );
        }
        averages(w, &[z.unq1, z.unq2, z.syn, z.red]);
    }
}

#[test]
fn report() {
    let output = std::env::var_os("PID_COORDINATE_TRACE").unwrap();
    let mut w = BufWriter::new(
        OpenOptions::new()
            .create_new(true)
            .write(true)
            .open(output)
            .unwrap(),
    );
    for (n, general) in [(2, false), (2, true), (3, false), (3, true), (4, true)] {
        let rules = matrices(&mut w, n, general);
        let menus: &[&[&[usize]]] = &[
            &[&[0]],
            &[&[0, 0], &[0, 1]],
            &[&[0, 0, 0], &[0, 0, 1], &[0, 1, 0], &[0, 1, 1], &[0, 1, 2]],
        ];
        for &menu in menus {
            let cases = menu.len().pow(n as u32 + 1);
            for k in 0..cases {
                let mut index = k;
                let mut cols = vec![menu[0]; n + 1];
                for c in cols.iter_mut().rev() {
                    *c = menu[index % menu.len()];
                    index /= menu.len();
                }
                case(&mut w, general, &rules, &cols);
            }
        }
        if n == 3 {
            case(
                &mut w,
                general,
                &rules,
                &[&[0, 0, 0], &[0, 0, 1], &[0, 0, 0], &[0, 0, 1]],
            );
            case(
                &mut w,
                general,
                &rules,
                &[&[1, 1, 1], &[0, 1, 1], &[1, 0, 1], &[1, 1, 0]],
            );
            case(
                &mut w,
                general,
                &rules,
                &[&[0, 0, 0], &[0, 0, 1], &[0, 0, 0], &[0, 0, 0]],
            );
            case(
                &mut w,
                general,
                &rules,
                &[&[0, 1], &[0, 1], &[0, 1], &[0, 1]],
            );
        }
        writeln!(w, "E").unwrap();
        w.flush().unwrap();
    }
}
