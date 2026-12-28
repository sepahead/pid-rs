# Can we trust the sign of a very small contribution?

Sepehr Mahmoudian · 26 December 2026. Cite this study with the exact repository revision and [software citation](../../../CITATION.cff).

A room occupancy report shows a tiny positive number. Is it really above zero? Can a short calculation settle the question? The room study contains **four printed residues where the exact answer is zero**. Three concern a component. One concerns a difference. All four have absolute value $10^{-80}$ nats. Follow the [room example](../../../README.md#5-when-do-shorter-calculations-decide-the-sign) and the [full derivations](../../../MATHEMATICAL_RESULTS_GUIDE_CURRENT.md). The [print edition](../../../output/pdf/mathematical-results-guide-current.pdf) includes the hypotheses and the failed comparisons.

## Choose a calculation

* For the sign of an atom on a table of counts, use the [exact products](../../formal/sxpid3-decoded-real-means/README.md) when feasible. They were already sufficient. A rounded decimal is unsafe near zero.
* For a rational interval from the masses alone, use the two-moment calculation below. On two office and twelve room tables the stronger version settled all 252 signs. The older second-order interval left 55 open. An earlier high-precision interval calculation already resolved those 55.
* For an accurate **positive** value, recover the argument of the logarithm when feasible. Five terms after range reduction gave the stated precision for all 184 positive averages. The stronger moment interval gave it for 29. This comparison concerns arithmetic, with no speed measurement or inference about the population.

These are results of the project. The underlying measure is the categorical partial information decomposition (PID) of [Makkeh, Gutknecht and Wibral (MGW), equations 6–8, 13 and 15 and Appendix A](https://arxiv.org/abs/2002.03356v5). Their definition gives the contributions. It does not specify these shorter numerical bounds. The extremal probability comparison is classical. See [Denuit, Lefèvre and Shaked, Theorem 5.2 and proof of Theorem 5.4](https://files.ele-math.com/articles/mia-01-56.pdf#page=17). The project applies that technique to this particular integral and proves how the resulting intervals compare. No claim of first publication.

## The question at a single observation

Take a probability distribution on finitely many categorical sources and a finite target. Fix a joint observation of positive probability. A pattern lists exactly the source positions that agree with this observation. A rule accepts a pattern if it contains every position of at least one listed group. Use a nonempty family of nonempty groups, none contained in another. Count an accepted row once. A **local** value concerns this one observation. The mean weights the local values by joint probabilities. All logarithms are natural. The unit is a nat.

First use the distribution of source patterns. Then repeat with the distribution conditional on the observed target. In each case let $u$ be the mass accepted by the rule. The observed row itself ensures $u>0$. Invert the cumulative values $-\ln u$ by subtracting all lower contributions. A lower rule accepts at least every pattern that this rule accepts. This gives one **atom**, the contribution at this rule. The first calculation gives its informative component and the second gives its misinformative component. Subtract the second from the first to obtain the signed atom.

Keep all patterns that fail the rule and are maximal under inclusion among the failures. Determine them on the full set of possible agreement patterns, before looking at their masses. Let $k$ count them and $w_i$ be the mass of pattern $i$ for $1\le i\le k$. There is at least one. A component vanishes if and only if a width $w_i$ is zero. Deleting a zero changes the problem. For two inputs and a rule requiring both, the two patterns with just one agreement are maximal. The empty pattern is not maximal. With $u=w_1=w_2=1/3$ the component is $\ln(4/3)$ although the empty pattern has zero mass. With $u=w_1=1/2$ and $w_2=0$ the component is zero. Deleting the second width would give $\ln 2$.

For positive widths define $C=(k-1)!\prod_i w_i$. Introduce independent auxiliary variables $Z_i$ uniform on $[0,w_i]$, and put $Z=\sum_i Z_i$. They express an integral. No assumption of independence between sensors enters. For the component $P$ the project derives

$$
P=C\,\mathbb E[(u+Z)^{-k}].
$$

[Localisation and alternating sum](BoxOrder.lean) · [Integral](BoxIntegral.lean) · [Elementary bounds](BoxBounds.lean) · [Local and average support](BoxSupport.lean). These are statements A9–A11 in the [register](../result-map/README.md). Conditioning cannot give mass to a pattern absent in the source law. Hence a strictly positive misinformative part requires a strictly positive informative part. The converse fails for a target equal to the full input.

## What the four later statements add

Use $\mu=\sum_i w_i/2$, the mean of $Z$. Its second and fourth central moments are $v=\sum_i w_i^2/12$ and $m=3v^2-\sum_i w_i^4/120$. Set $h=u+\mu$, $J=C/h^k$, $r=\mu/h$, $a=v/\mu^2$ and $b=m/\mu^4$. Thus $0<r<1$. A common rescaling of all masses leaves $J,r,a,b$ unchanged.

### A12. Choosing the upper endpoint

The bound from the maximum integrand is $G=C/u^k$. For the second-order Taylor bound add $Ck(k+1)v/(2u^{k+2})$ to $J$. For the paired fourth-order bound replace $u$ in that correction by $h$, then add

$$
\frac{Ck(k+1)(k+2)(k+3)m}{48}
\left(u^{-k-4}+(u+2\mu)^{-k-4}\right).
$$

Pairing uses equal weight for opposite deviations from the mean. It improves the unpaired fourth-order upper endpoint. It can still lose to second order. For $u=1/5$ and two widths $2/5$, the true value is $\ln(9/5)$. The upper endpoints for the rectangle, second, paired fourth and unpaired fourth orders are $4,76/9,14188364/1265625,1772/81$. In this case even the rectangle wins. The [unique crossing](SwitchRate.lean) depends on the shape of the widths. The [proof for the actual component](TaylorAtom.lean) shows that the smaller of the rectangle and paired fourth endpoints is already the smallest of the three upper bounds. The [original note](../../archive/retained-worktree-fragments-20261113/payload/shared-pending-v1/output/POSITIVE_CATEGORICAL_COMPONENT_BOUNDS_2026_10_11.md.txt) warned about the raw fourth order.

### A13. Tighter bounds from two moments

Write $q=((Z-\mu)/\mu)^2$. It lies in $[0,1]$ and has first and second moments $a,b$. By symmetry, $P=J\mathbb E[F(q)]$, where

$$
F(y)=\tfrac12\left((1-r\sqrt y)^{-k}+(1+r\sqrt y)^{-k}\right)
$$

for $0\le y\le1$. The odd powers cancel after multiplication by the common denominator. For rational inputs no square root is needed. Compute two weighted sums of function values. With a function $f$ and moments $A,B$ such that $A^2<B<A<1$, use

| End | Two locations | Weight at the second location |
|---|---|---|
| Lower | $0,\ B/A$ | $A^2/B$ |
| Upper | $(A-B)/(1-A),\ 1$ | $(B-A^2)/(1-2A+B)$ |

Give the first location the remaining weight. These sums integrate every quadratic with the specified moments exactly. A quadratic that agrees with $f$ and its first derivative at the interior location and agrees at the end of the interval bounds $f$ on one side. This uses the nonnegative third divided differences of the two functions here. See [interpolation](Quadratic.lean) and [comparison](Quadrature.lean). Multiply each sum by $J$.

1. For the basic interval take $f=F$, $A=a$, $B=b$.
2. With at least two widths, take $A=3a$, $B=5b$ and $f(y)=\int_0^1 F(yx^2)\,dx$. The centred sum has a symmetric density that decreases weakly away from the centre. This lets one average over uniform intervals of different radii first. Their squared radii after scaling have these two moments. The [integral proof](OddBounds.lean) works directly with antiderivatives. The [strict comparison](Nested.lean) puts both new endpoints strictly inside the first interval.
3. With one positive width alone, use the basic interval. Then $3a=5b=1$ and the table for the second construction does not apply. If any width is zero, return zero before either calculation.

[Local values](MomentApplication.lean) · [Averages and signs](MixtureApplication.lean) · [Two alternative arguments](PRIMITIVE-PLAN.md). These are valid bounds. The extreme two-point distributions need not be laws of actual sums of uniforms.

### A14. Exact ratios for up to three widths

Write $s=1-r$, $t=1+r$, $E=2r^2(1-3a)$. For one, two or three positive widths, respectively, [the ratio formulas](SmallWidth.lean) give

$$
\exp(P)-1=\frac{J}{s},\qquad \frac{J}{st},\qquad
\frac{J}{s(st^2+Et-J/2)} .
$$

Count different patterns separately, even at equal widths. For the two equal widths $2/5$ in A12, $J=4/9$ and $r=2/3$, so $1+J/(st)=1+(4/9)/(5/9)=9/5$. These summaries already contain enough information for the exact logarithm argument in this example. There is no reason to infer that a moment interval is optimal among all uses of the same inputs.

### A15. Relative error after range reduction

For $R=\exp(P)>1$ choose an integer $e\ge0$ and $1\le H<2$ such that $R=2^e H$. Use $\ln R=e\ln 2+\ln H$. To evaluate either logarithm with argument $x\in[1,2]$, put $z=(x-1)/(x+1)$ and choose an integer $j\ge1$. The sum $L$ and the remaining width $W$ are

$$
L=2\sum_{i=0}^{j-1}\frac{z^{2i+1}}{2i+1},\qquad
W=\frac{2z^{2j+1}}{(2j+1)(1-z^2)}.
$$

All omitted terms are nonnegative. Replace each omitted denominator by the first one and sum a geometric series to get the upper bound $L+W$. Since $0\le z\le1/3$ and $L\ge2z$, the width is at most $2L$ times $9/[16(2j+1)9^j]$. This remains true under nonnegative weighted addition. For a positive total divide the half-width by the lower endpoint. This bounds the relative error of the arithmetic midpoint. Two terms suffice for one per cent. Five suffice for four parts per million. At $R=2$ one term gives $W/(2L)=1/48$ and fails the first width test. Four terms give $L=53056/76545$, $W=1/78732$ and $W/(2L)=35/3820032$. This exceeds $4/10^6$. Up to four terms fail the second. Failure of this test alone says nothing conclusive about the actual error. [Series](LogSeries.lean) · [Scaling and sums](RangeReduction.lean) · [Thresholds](LogGuarantee.lean).

## Recorded tables and results

![A proved sign and a high-precision value answer different questions](figures/component-precision.svg)

<a href="https://raw.githubusercontent.com/sepahead/pid-rs/main/assets/figures/component-precision.png"><img src="../../../assets/zoom.svg" alt="Zoom in" width="100" height="28"></a>

**Which four values?** In the room study the table for 10 January 2018 has two exact zeros in the components that use the target. Their printed values have opposite signs. The pooled table for presence has two more, one in the component without the target and one in the difference. Their printed values are positive. All four have magnitude $`10^{-80}`$ nats. The two office tables supply none. The earlier summary conflated the two studies. The [four entries and their signs](recount.json) identify the table, rule and component. The earlier sign decisions stand.

Use the [retained counts](../../archive/retained-worktree-fragments-20261113/payload/shared-pending-v1/output/data/component-bound-screen-20261011/input-analysis.json.txt), SHA-256 `b9061eb4c84ff9d3a5372ce359df5b78524cb23b44e89177e4947ce7bfba633c`. Each row gives the ordered categories for light, carbon dioxide and temperature (four possible values each), a target label and a positive multiplicity. For the two [occupancy detection](https://archive.ics.uci.edu/dataset/357/occupancy+detection) tables the target is absence or presence and the totals are 2,665 and 9,752 observations. For [room occupancy estimation](https://archive.ics.uci.edu/dataset/864/room+occupancy+estimation), use counts zero to three, then repeat with counts above zero merged. Use five days with 126, 1,716, 1,063, 997 and 1,048 observations, and their pool of 4,950, for each target. The days, pool and reclassified tables overlap. This check starts at the tables. It does not test the original sensor calibration or sampling plan.

There are 109 occupied joint cells across these 14 tables. Each cell gives two components for each of 18 rules. This gives 3,924 local values. Frequency weighting gives 504 component means. Of these numbers 2,085 and 184, respectively, are positive. Report relative error only on those positive values. For each of the 252 differences of means subtract upper from lower and lower from upper. Positive lower endpoints certify positive signs. Negative upper endpoints certify negative signs. A singleton at zero certifies zero. Leave every other case open. The sign reference compares the two products of exact ratios, each raised to its row multiplicity.

| Interval | Local at 1% | Local at four parts per million | Mean at 1% | Mean at four parts per million | Positive | Negative | Zero | Open |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Second order | 957 | 313 | 21 | 0 | 45 | 4 | 148 | 55 |
| Convexity, one moment | 1,384 | 622 | 58 | 6 | 77 | 10 | 148 | 17 |
| Basic two moments | 1,607 | 1,019 | 87 | 23 | 84 | 12 | 148 | 8 |
| Mixture, with fallback | 1,836 | 1,195 | 120 | 29 | 89 | 15 | 148 | 0 |
| Ratio, two terms | 2,085 | 1,284 | 184 | 49 | 89 | 15 | 148 | 0 |
| Ratio, five terms | 2,085 | 2,085 | 184 | 184 | 89 | 15 | 148 | 0 |

For the one-moment row use $JF(a)$ and $J[1-a+aF(1)]$, from convexity. For the second-order lower endpoint use the same formula as for the upper endpoint with $u+2\mu$ in place of $u$ in the correction. Applying either series directly to the net local ratio also gave the last two sign totals. Invert ratios below one before taking the logarithm, then negate and reverse the limits. No relative error bound for signed atoms follows. [Results with separate counts for each number of widths](results.json) · [All eight extra signs from the mixture and all four residues](recount.json).

For one, two and three widths, respectively, the mixture calculation certifies four parts per million for 727 of 1,021, 444 of 910 and 24 of 154 positive local components. For positive means the counts are 9 of 80, 20 of 92 and 0 of 12. Among all 2,085 positive local values, paired fourth order beats second order for the upper endpoint 1,595 times and loses 490 times. The rectangle beats paired fourth order 521 times. The simple bound $\ln(1+\min_i w_i/u)$ alone is a smaller upper bound than the mixture in 1,069 cases. An upper bound alone need not decide a sign.

**Correction to the decimal reference.** Label source positions by bits 1, 2 and 4 in order. A group has the sum of its bits as its code. Separate groups with a plus sign. On 10 January 2018 in the four-class table the misinformative components at 05 and 07 have residues $10^{-80}$ and $-10^{-80}$ nats. In the pooled presence table the informative component and signed mean at 03+05+06 each have residue $10^{-80}$ nats. All four are exactly zero. The earlier directed intervals and integer sign comparisons stand. The [old calculations](../../archive/retained-worktree-fragments-20261113/payload/shared-pending-v1/output/data/component-bound-screen-20261011/analysis-normal.json.txt) and [recheck plan](RECOUNT.md) distinguish those results.

## Repeat the checks

From this directory use Python 3.15.0 with its standard library. The programs read the archived data as text. Use fresh output files outside the checkout. The finite comparison enumerates 39,477 pairs of pattern tables and rules for up to three sources. There is one full match. Each other pattern has count zero, one or two. The [second calculation](recount.py) uses a separate computation of counts and intervals. It compares with the first program and shares the input tables. Neither is an independent recording.

```sh
set -eu
out=$(mktemp -d)
for mode in IBS OIBS
do
  python3 -"$mode" compare.py
  python3 -"$mode" recount.py > "$out/$mode.json"
  cmp recount.json "$out/$mode.json"
  python3 -"$mode" test.py > "$out/$mode.log"
  cat "$out/$mode.log"
done
cmp "$out/IBS.log" "$out/OIBS.log"
```

For the optional proof runs use the [toolchain and dependency instructions](../statement-proofs/README.md) and [build workflow](../../../.github/workflows/reader-guide.yml). Set `LEAN_BIN` to the binary directory of stock Lean 4.34.1, `MATHLIB` to the prepared mathlib checkout at `d13f23b723b8a846827a245b89c10fc7d3f11612`, and `Z3` and `CVC5` to the executables of Z3 4.16.0 and cvc5 1.4.2. Use the same shell and output directory.

```sh
for mode in IBS OIBS
do
  python3 -"$mode" replay.py --execute "$LEAN_BIN" "$MATHLIB" > "$out/lean-$mode"
  python3 -"$mode" smt/replay.py --execute "$Z3" "$CVC5" > "$out/smt-$mode"
  tail -n 1 "$out/lean-$mode"
  tail -n 1 "$out/smt-$mode"
done
cmp "$out/lean-IBS" "$out/lean-OIBS"
cmp "$out/smt-IBS" "$out/smt-OIBS"
```

Omitting `--execute` reads stored records only. The new group has 227 named theorems among 301 named entries, 43 applications and 43 changed applications rejected at their intended sites. Rejection means the named result no longer applies as written. Some changed propositions remain true. Each solver checked 32 separate algebraic cases, with satisfiable assumptions, 20 unsatisfiable negations and 12 counterexamples. These finite or algebraic tests cannot establish the integrals. See the [proof inputs](Proof.sha256), [solver plan](smt/PLAN.md), [attempts](development/history/attempts.json), [checks](REVIEW.md) and [comparison rules](EXECUTION.md).

## Rust implementation and computational cost

The [categorical Rust implementation](../../../crates/pid-core/src/sxpid.rs) provides `pid_core::stable::categorical::discrete_sxpid3_averaged` without optional features. Supply equal-length category vectors for three sources and a target. It computes floating-point means. The moment intervals, exact comparisons and their proofs here are offline research tools. They add no public Rust API. There is no fitted model, cancellation service, resampling, runtime comparison or hard real-time claim.

For $s$ occupied rows, $n$ sources and $m_0$ rules, comparing all ordered pairs of rows takes order $ns^2$ symbol comparisons. A table of pattern masses for one query has $2^n$ entries. Each listed rule can be tested by checking all its groups against each pattern. Retain all zero-mass patterns. Given the maximal patterns, the sums of powers and the width product need order $k$ arithmetic operations. Both moments and the rational functions can be evaluated by recurrences linear in $k$. The generic alternating product uses $2^k$ factors. The three closed forms avoid that expansion here. After scaling, a series costs order $j$ terms per logarithm. These counts omit integer bit costs, input storage, all rule generation and output vectors of length $m_0$. Multiplicities can make the exact products large. See the [implementation reference](../../../RUST_IMPLEMENTATION_AND_COST.md). The checks reject unsupported dimensions, altered data, missing cases and unexpected diagnostics. A failed, stopped or incomplete run supplies no result.
