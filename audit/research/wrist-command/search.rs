//! Deterministic screen for a stale group copied within one trajectory.
//! This is a proposal mechanism. Only the checked simulator transcripts settle a case.
#![forbid(unsafe_code)]
use std::cmp::Reverse;
use std::collections::BTreeMap;
use std::io::{self, BufRead};

type Bias = [i32; 5];
type Key = (i32, i32, i32);
type Case = (Bias, usize, Reverse<usize>);
type Pair = (
    Bias,
    Bias,
    usize,
    usize,
    Reverse<usize>,
    Reverse<usize>,
    Key,
);
type Store = BTreeMap<(Key, usize), [Option<Case>; 2]>;
const N: usize = 64;

#[derive(Default, Copy, Clone)]
struct Cell {
    above_rest: f64,
    blocked: usize,
    pending: i32,
}

impl Cell {
    fn next(&mut self, current: i32, decay: &[f64; 201]) -> i32 {
        let mut count = std::mem::take(&mut self.pending);
        let mut t = std::mem::take(&mut self.blocked);
        let eq = f64::from(current) / 25.0;
        while t < 200 {
            let wait = if eq <= 15.0 {
                201
            } else {
                (100.0 * ((eq - self.above_rest) / (eq - 15.0)).ln())
                    .ceil()
                    .max(1.0) as usize
            };
            if wait > 200 - t {
                self.above_rest = eq + (self.above_rest - eq) * decay[200 - t];
                break;
            }
            t += wait;
            if t <= 190 {
                count += 1;
            } else {
                self.pending += 1;
            }
            t += 20;
            self.above_rest = 0.0;
            self.blocked = t.saturating_sub(200);
        }
        count
    }
}

#[derive(Default, Copy, Clone)]
struct Body {
    x: f64,
    v: f64,
    estimate: f64,
    rate: f64,
}

impl Body {
    fn offset(&self) -> i32 {
        (-20.0 * self.rate).round_ties_even().clamp(-100., 100.) as i32
    }
    fn advance(&mut self, a: f64, (kx, kv): (f64, f64)) {
        self.x += 0.02 * (self.v + 0.01 * a);
        self.v += 0.02 * a;
        self.estimate += 0.02 * self.rate;
        let distance = self.x - self.estimate;
        self.estimate += kx * distance;
        self.rate += kv * distance;
    }
}

struct Model {
    gain: [(f64, f64); N],
    decay: [f64; 201],
}

impl Model {
    fn new() -> Self {
        let (mut xx, mut xv, mut vv) = (0.04, 0.0, 400.0);
        let gain = std::array::from_fn(|_| {
            xx += 0.04 * xv + 0.0004 * vv + 0.002;
            xv += 0.02 * vv;
            vv += 0.02;
            let k = (xx / (xx + 0.04), xv / (xx + 0.04));
            vv -= k.1 * xv;
            xv *= 1.0 - k.0;
            xx *= 1.0 - k.0;
            k
        });
        Self {
            gain,
            decay: std::array::from_fn(|i| (-0.01 * i as f64).exp()),
        }
    }

    fn run(&self, bias: Bias) -> [[i32; 8]; N] {
        let mut cells = [Cell::default(); 5];
        let mut bodies = [Body::default(); 2];
        std::array::from_fn(|tick| {
            let [a, b] = bodies.map(|s| s.offset());
            let [x, y, j, k, trim] = std::array::from_fn(|i| {
                cells[i].next(bias[i] + if i < 2 { a } else { b }, &self.decay)
            });
            let z = j + k;
            let u = (10 * z + x).min(50);
            let q = 50 - u + 10 * y;
            bodies[0].advance(f64::from(q - 50) / 10., self.gain[tick]);
            bodies[1].advance(f64::from(y - trim) / 2., self.gain[tick]);
            [u, y, q, x, z, trim, a, b]
        })
    }
}

fn record<T: Ord>(place: &mut Option<T>, item: T) {
    if place.as_ref().is_none_or(|old| item < *old) {
        *place = Some(item);
    }
}

fn combine(best: &mut Option<Pair>, key: Key, a: Case, c: Case) {
    record(best, (a.0, c.0, a.1, c.1, a.2, c.2, key));
}

#[derive(Default)]
struct Search {
    all: Store,
    adjacent: Store,
    within: [Option<Pair>; 2],
    candidates: [usize; 2],
    plans: usize,
}

impl Search {
    fn visit(&mut self, bias: Bias, rows: [[i32; 8]; N]) {
        self.plans += 1;
        let mut events: [Vec<(Key, Case)>; 2] = Default::default();
        for (i, &[u, v, q, ..]) in rows.iter().enumerate() {
            for (j, &[other, w, request, ..]) in rows.iter().enumerate().skip(i + 1) {
                if (q - request).abs() != 32 {
                    continue;
                }
                // Copy the earlier u,v together, or copy the earlier command.
                // The first option must agree with the current west count.
                for side in 0..2 {
                    if side == 0 && v != w {
                        continue;
                    }
                    let key = if side == 0 {
                        (u, v, request)
                    } else {
                        (other, w, q)
                    };
                    let event = (bias, j + 1, Reverse(i + 1));
                    self.candidates[side] += 1;
                    events[side].push((key, event));
                    record(&mut self.all.entry((key, j + 1)).or_default()[side], event);
                    if j == i + 1 {
                        record(
                            &mut self.adjacent.entry((key, j + 1)).or_default()[side],
                            event,
                        );
                    }
                }
            }
        }
        for (ka, a) in &events[0] {
            for (kc, c) in &events[1] {
                if ka == kc {
                    combine(&mut self.within[0], *ka, *a, *c);
                    if a.1 == a.2 .0 + 1 && c.1 == c.2 .0 + 1 {
                        combine(&mut self.within[1], *ka, *a, *c);
                    }
                }
            }
        }
    }

    fn report(&self) {
        println!(
            "plans {} A {} C {}",
            self.plans, self.candidates[0], self.candidates[1]
        );
        for (kind, table) in [&self.all, &self.adjacent].iter().enumerate() {
            let mut same_tick = None;
            let mut pooled = None;
            let mut by_key: BTreeMap<Key, [Option<Case>; 2]> = BTreeMap::new();
            let mut common = 0;
            for (&(key, _), pair) in *table {
                if let [Some(a), Some(c)] = *pair {
                    combine(&mut same_tick, key, a, c);
                    common += 1;
                }
                for (side, item) in pair.iter().enumerate() {
                    if let Some(event) = item {
                        record(&mut by_key.entry(key).or_default()[side], *event);
                    }
                }
            }
            for (&key, pair) in &by_key {
                if let [Some(a), Some(c)] = *pair {
                    combine(&mut pooled, key, a, c);
                }
            }
            println!("class {kind} keys {} common {common}", by_key.len());
            for (class, witness) in [
                ("within", self.within[kind]),
                ("tick", same_tick),
                ("pool", pooled),
            ] {
                match witness {
                    None => println!("{kind} {class} absent"),
                    Some((a, c, t, s, Reverse(i), Reverse(j), (u, v, q))) => {
                        println!("{kind} {class} {a:?} {c:?} {t} {s} {i} {j} {u} {v} {q}");
                    }
                }
            }
        }
    }
}

fn main() -> Result<(), Box<dyn std::error::Error>> {
    let model = Model::new();
    if std::env::args().nth(1).as_deref() == Some("read") {
        for line in io::stdin().lock().lines() {
            let values = line?
                .split_whitespace()
                .map(str::parse::<i32>)
                .collect::<Result<Vec<_>, _>>()?;
            let b: Bias = values
                .try_into()
                .map_err(|_| "supply five integer currents")?;
            if b.iter().any(|&p| !(0..=2000).contains(&p)) {
                return Err("current out of range".into());
            }
            println!("{:?}", model.run(b));
        }
        return Ok(());
    }
    let mut search = Search::default();
    for x in (414..=464).step_by(2).chain((638..=702).step_by(2)) {
        for y in [
            0, 490, 550, 600, 630, 655, 676, 680, 685, 700, 720, 765, 820, 880, 950, 1150, 1250,
            1550, 2000,
        ] {
            for b in [
                440, 450, 465, 480, 500, 530, 560, 600, 630, 650, 660, 680, 698,
            ] {
                for c in (400..=465).step_by(5) {
                    for d in [0, 1100, 2000] {
                        let currents = [x, y, b, c, d];
                        search.visit(currents, model.run(currents));
                    }
                }
            }
        }
    }
    if search.plans != 612_066 {
        return Err("wrong plan count".into());
    }
    search.report();
    Ok(())
}

#[cfg(test)]
mod tests {
    use super::*;

    // These are algebraic rows. The first two fields are u,v and field 2 is q.
    const HIGH: [i32; 8] = [0, 0, 50, 0, 0, 0, 0, 0];
    const LOW: [i32; 8] = [32, 0, 18, 2, 3, 0, 0, 0];
    const MID: [i32; 8] = [21, 0, 29, 1, 2, 0, 0, 0];

    #[test]
    fn same_tick_two_plans() {
        let mut left = [LOW; N];
        left[0] = HIGH;
        let mut right = [HIGH; N];
        right[0] = LOW;
        let mut store = Search::default();
        store.visit([0; 5], left);
        assert!(store.adjacent[&((0, 0, 18), 2)][1].is_none());
        store.visit([1; 5], right);
        let key = ((0, 0, 18), 2);
        assert!(store.adjacent[&key].iter().all(Option::is_some));
        assert!(store.all[&key].iter().all(Option::is_some));
        assert_eq!(store.within, [None, None]);
    }

    #[test]
    fn within_plan_and_lag() {
        let mut reversal = [HIGH; N];
        reversal[1] = LOW;
        let mut store = Search::default();
        store.visit([2; 5], reversal);
        assert_eq!(store.within[0], store.within[1]);
        let hit = store.within[0].expect("two directions");
        assert_eq!((hit.2, hit.3, hit.6), (2, 3, (0, 0, 18)));
        let mut lagged = [HIGH; N];
        lagged[1] = MID;
        lagged[2] = LOW;
        lagged[3] = MID;
        let mut store = Search::default();
        store.visit([2; 5], lagged);
        assert!(store.within[0].is_some());
        assert!(store.within[1].is_none());
        assert!(store.adjacent.is_empty());
    }

    #[test]
    fn west_disagrees() {
        let mut rows = [LOW; N];
        rows[0] = [10, 1, 50, 0, 1, 0, 0, 0];
        let mut store = Search::default();
        store.visit([0; 5], rows);
        assert_eq!(store.candidates, [0, N - 1]);
    }

    #[test]
    fn endpoints() {
        let model = Model::new();
        for (current, first) in [
            (0, 0),
            (600, 1),
            (800, 2),
            (1100, 3),
            (1500, 4),
            (1900, 5),
            (2000, 5),
        ] {
            let mut cell = Cell::default();
            assert_eq!(cell.next(current, &model.decay), first);
        }
        let mut cell = Cell::default();
        assert_eq!(cell.next(1800, &model.decay), 4);
        assert_eq!(cell.pending, 1);
        assert_eq!(cell.next(0, &model.decay), 1);
    }
}
