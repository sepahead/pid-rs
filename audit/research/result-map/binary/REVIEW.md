# Can we identify a distribution from the printed ratios?

**Sepehr Mahmoudian · 26 December 2026** · [Calculation plan](PLAN.md) ·
[Full argument](../../../../output/BINARY_SXPID_ALLOCATION_BOUND_2026_10_13.md) ·
[Guide, pages 233–240](../../../../output/pdf/mathematical-results-guide-current.pdf)

No. We can reproduce all eleven displayed ratios with explicit
distributions. Rounding hides information that we would need to
identify what the optimiser returned. This distinction also matters
when an instrument reports a rounded zero.

## Three corrections to F4 and F5

1. **F5-1. Retained entropy.** The main report at
   [lines 83–88 of the earlier revision](https://github.com/sepahead/pid-rs/blob/9ccb3580bcafa63f6982a08f8669efddb6b0585a/output/BINARY_SXPID_ALLOCATION_BOUND_2026_10_13.md#L83-L88)
   incorrectly said all entropies involving the constant vanish.
   The entropy of a pair of readings is still that of the retained
   reading. The displayed atom vector already kept its mutual
   information with the target. No value in the bound changes.
2. **F5-2. Dependence on the target.** The companion at
   [lines 51–85](https://github.com/sepahead/pid-rs/blob/9ccb3580bcafa63f6982a08f8669efddb6b0585a/output/BINARY_SXPID_BOUND_ALTERNATIVES_2026_10_13.md#L51-L85)
   placed the continuity of the entire movement on the space of
   source probabilities. It holds on the space of weighted
   conditional tables. Compare two independent fair switches with
   a constant target and with the first switch copied to the target.
   The source laws agree. The sums of absolute changes are zero and
   four times the natural logarithm of four thirds in nats. Compactness
   away from zero entropy still works with the weights and conditional
   tables as parameters.
3. **F5-3. Which distributions were found?** The [October review,
   section 3 item 10](../../../evidence/math-stats-review-adjudication-2026-10-30.md)
   reports what was concluded then. Its exact-structure claim is
   superseded. The code used a lower limit on entropy, not an
   equality constraint. It recorded probabilities to six decimal
   places. Neither the printed ratios nor an apparent zero cell
   establish the exact form of the optimiser's result. The preserved
   program does not save every restart or document convergence for each.
   Keep the earlier search as an exploratory observation. The [new
   records](ratios.json) answer a feasibility question.

## What was checked

**Derivation.** Use the [plan and original digests](PLAN.md).
The [defining paper](https://arxiv.org/pdf/2002.03356v5) supplies the
matching rule, the separation of components and component
nonnegativity. The project supplies the movement calculation, its
binary bound and finite reductions. For the upper estimate, take
the absolute value **after** forming the signed mean at each position.
Keep the exact change at the retained position. Treat both orders
of the informative and misinformative match costs. For the lower
estimate keep the exclusive-or target on all rows, even after
the second input has been replaced.

**Separate challenges.** Two model reviews first read the same two
reports without seeing one another's decisions. One checked the
binary ceiling by expansion, conditional averaging, both branches
and the rare-bit limit. The other checked which data each reduction
preserves and whether a rounded record identifies the target law.
Both flagged F5-1 and F5-2. The second explicitly flagged F5-3.
Both found the same ratios to three decimals using the analytic
family with a numerical inversion of entropy. The subsequent
[check](ratios.py) used a fixed rational grid and verified both
neighbours of each crossing. It had access to the earlier answers.
The order of review supplies no human, institutional or data
independence. The software comparisons share the same family,
interpreter and host.

**Arithmetic.** If the rare bit has probability $p=n/2^{32}$,
the chosen $n$ values for the seven floors, in decreasing order
of the floor, are 1235285863, 589624785, 216918042, 88070494,
37421906, 12572712 and 2547493. For each reduced fraction $p=u/v$
the exact counts for the pairs $00,01,10,11$ are $v-u,u,v-u,u$.
The target values are $0,1,1,0$. There are four occupied rows with
total weight $2v$. No expansion into billions of rows is needed.

For $1\le y\le2$, write $z=(y-1)/(y+1)$. Then $0\le z\le1/3$.
The logarithm equals the integral of $2/(1-t^2)$ from zero to $z$.
The first 24 terms integrate the powers $t^0,t^2,\ldots,t^{46}$.
On the integration interval the remainder is positive or zero and
at most $2t^{48}/(1-z^2)$. This gives the upper tail bound
$2z^{49}/[49(1-z^2)]$. Apply the same rule to the factor two from
each power removed during normalisation. Invert the interval for a
reciprocal by negating and exchanging endpoints. A negative multiplier
also exchanges the endpoints. Divide intervals only by positive ones.

The [results](ratios.json) give **integer endpoints in units of**
$10^{-17}$. For example, the floor 0.6 has ratio between
2.20914487893564223 and 2.20914487893564224. Both endpoints round
to 2.209. The remaining six round to 2.306, 2.432, 2.522, 2.588,
2.652 and 2.717. The four exact powers of ten in the plan give
2.579, 2.766, 2.839 and 2.877. A second calculation counts every
matching source and target event and inverts the two-source values
before and after replacement. It uses decimal logarithms with
90 significant digits and checks all four signed means in each
vector. Its tolerance applies only to this comparison. The first
calculation decides the rounding with integer arithmetic.

## Reproduction and refusal tests

From the repository root, use CPython 3.14.6 on the standard library.
The observed operating system used Apple Silicon. No data downloads,
external solvers, linear algebra packages or random generator are
needed. The plan was fixed before writing this additional arithmetic.
Use a 300-second budget per invocation. Both modes finished in the
first pair at 21:20 UTC on 26 December. A later check using CPython
3.15.0 gave the same bytes. Compare only after a successful exit.

~~~sh
set -eu
d=audit/research/result-map/binary
out=$(mktemp -d)
for mode in IBS OIBS
do
    python3 "-$mode" "$d/ratios.py" > "$out/$mode"
    cmp "$out/$mode" "$d/ratios.json"
done
~~~

| Record | SHA-256 |
|:---|:---|
| Plan | `2cc501f3d1d73eb4a568844c4a5461bc8d7d2ada755c1bb83f9c626ce0a7a599` |
| Check | `8bb00d4ab9d559cbd8e1f5447ef6359242055ca45f034958148ae189c305a7fc` |
| Both outputs | `2897632cc386c55ed8111925999f794d5b2acf1d3449f03bbd91529232a359a3` |

The seven adverse cases must reject division by zero entropy,
a zero logarithm argument, a false last digit, an infeasible floor,
a recomputed target, lost counts and a reversed signed contribution.
The test compares each actual exception with its intended cause.
The 24-term estimate is for these logarithms. It is not a guarantee
for arbitrary signed cancellation or for the Rust evaluator.

**Integration challenge.** A separate print reader identified
another ambiguity. A linear dependence requires coefficients that
are not all zero. It need not use every column. For example, take
seven copies of a conditional table concentrated at 00 and one
concentrated at 11. The coefficient on the last column must be zero.
The weight argument uses only the existence of both signs. The
guide now specifies original minus collapsed and keeps the original
target in each row. Neither the seven-label construction nor the
four-label construction gives an encoder for recorded targets.
An improved universal upper bound or an admissible ratio above
three would change the present mathematical conclusion.

**Rust implementation and computational cost.** The [main note,
section 8](../../../../output/BINARY_SXPID_ALLOCATION_BOUND_2026_10_13.md)
identifies the Rust method and its limits. This separate Python
check performs 31 bisection steps at each of seven floors and two
direct decompositions for each of eleven laws, plus controls.
It keeps counts instead of expanded rows. Arbitrary precision has a
cost that depends on the sizes of the intermediate integers. No
runtime comparison, bound implementation in Rust, sensor study,
statistical guarantee, priority claim or verification of the
historical optimisation is implied.
