# Can we reproduce the eleven displayed ratios without an optimiser?

**Sepehr Mahmoudian · 26 December 2026**

## Question and status before the additional arithmetic

This is a retrospective check of F4 and F5 on binary categorical
sources. It uses the two published quantities in the [Makkeh,
Gutknecht and Wibral paper](https://arxiv.org/pdf/2002.03356v5),
sections II and IV. Use their informative and misinformative parts.
Subtract to get signed atoms in nats. The atom formulas, the binary
bound, the candidate family, the historical numbers and two advisory
model critiques with decimal checks were visible. No hidden target
or independent replication is claimed.

At revision `9ccb3580bcafa63f6982a08f8669efddb6b0585a` the following
four sources had these SHA-256 digests. Prefix the links with that
revision when comparing the earlier text. The main and companion
documents have corrections in this edition.

| File | Earlier digest |
|:---|:---|
| [Main](../../../../output/BINARY_SXPID_ALLOCATION_BOUND_2026_10_13.md) | `f1a43ccc745f69021af507c8e95dc655107feff1bf8f2d8e8a7d1cfbb9f9c676` |
| [Alternatives](../../../../output/BINARY_SXPID_BOUND_ALTERNATIVES_2026_10_13.md) | `ade8f3e763bcb0d514327277f88ef5492e1bb7b2362de9220eedbb8a1a2c4b02` |
| [Review](../../../evidence/math-stats-review-adjudication-2026-10-30.md) | `42f58067396ecc6a91ad7298d5ae2d301db22a14e8a4287881555c17eb944432` |
| [Inert search listing](../../../evidence/math-stats-review-adjudication-2026-10-30/binary-constant-search.py.txt) | `e9abc49bdb96b532aafec2ed0cfe60cedb5371df53150bb85bd85ee082d1b47d` |

The search report displays three decimal places. Its program rounds
the final cell masses to six places. The full candidate arrays and
successful termination diagnostics are unavailable here. A rounded
mass of zero is compatible with a positive probability. The historical
search remains an observation, even if a different argument gives
the same decimal answers.

## Inputs and comparison

Let $X$ be fair and $C$ an independent bit with probability $p$
of one, $0<p\le1/2$. Let the target $T$ indicate $X\ne C$. Retain
the joint law of $X,T$ and replace $C$ by a constant. For each of
the four signed atoms take the absolute value of the change in its
mean, then sum to obtain $D$. Write $h$ for the entropy of $C$
and $L$ for the unconditional mean negative logarithm of the
probability of matching either source. Use the proof in section 6.

$$
h=-(1-p)\ln(1-p)-p\ln p,\qquad
L=-(1-p)\ln(1-p/2)+p\ln(2/(1+p)),\qquad D/h=3-2L/h.
$$

1. At each entropy floor in nats, find the smallest multiple of
   $2^{-32}$ in $(0,1/2]$ whose entropy reaches the floor. Use binary
   search and verify the preceding point separately. The entropy is
   strictly increasing to $1/2$ because the derivative is
   $\ln((1-p)/p)>0$ in the interior. Floors and predicted ratios
   in order are 0.6, 0.4, 0.2, 0.1, 0.05, 0.02 and 0.005 with
   2.209, 2.306, 2.432, 2.522, 2.588, 2.652 and 2.717.
2. Also use exactly $p=10^{-2},10^{-4},10^{-6},10^{-8}$ with
   expected ratios 2.579, 2.766, 2.839 and 2.877.
3. Use positive rational arithmetic for logarithm arguments. For
   $x\ge1$ divide by a power of two until $1\le y<2$. Bound $\ln y$
   and $\ln2$ with 24 terms of the odd series and the geometric tail.
   Handle a reciprocal by swapping and negating endpoints. Exclude a
   zero divisor. Require each whole ratio interval strictly inside
   its printed rounding cell of half-width 0.0005. Reject any ambiguous
   floor decision. No retries on a more favourable grid.
4. Calculate the same ratio directly using decimal logarithms with
   90 digits and the positive integer counts of the four possible
   observations. Count the joint target in each matching pool.
   Recompute after replacing the second bit. Require agreement with
   the rational enclosure expanded by at most $10^{-72}$ for this
   numerical comparison alone. It confers no proof about decimal
   rounding. Compare the signed atom values, not just the norm.
5. On the same fair independent source table compare a constant
   target with a copy of $X$. Check the distinct values of $D$ and
   the positive joint entropy after replacement. Reject zero entropy
   in a ratio, a nonpositive logarithm argument, a false displayed
   digit, a violated floor, a wrong target after replacement,
   deletion of an observation and a reversed signed atom.
   Check the specific reason in each case.

## Choices and limits

| Route | Cost and reason to use or reject |
|:---|:---|
| Leave the October text | No cost, but it overstates what the rounded output identifies. |
| Count the source labels | Cheap check of the prior. It loses the target coupling needed by $D$. |
| Direct prediction loss | Sufficient to compare forecasts under that loss. It does not recover the allocation. |
| Use only mutual information | It fixes sums of contributions. The individual changes require the matching event. |
| Use a nonnegative decomposition | A different measure can remove cancellation. It changes the question. |
| Read off the optimiser cells | Six decimal places can conceal positive cells. Reconsider if all original cells and runs become available. |
| Repeat a stochastic search | Substantial computation. Even identical output would give no global upper bound. |
| Enumerate all binary targets | Finite for deterministic response rules only. The question admits stochastic targets. |
| Reduce to seven labels | Preserves specified averages. Useful for compactness. Does not calculate a rounded feasible witness. |
| Reduce to four labels | Keeps or increases the ratio. The resulting optimisation is still continuous. |
| Substitute the exact family | Direct calculation at eleven points. Sufficient for feasibility, not optimality. |
| Independently invert count tables | Slightly more arithmetic. Checks signs and the target under replacement. |

Use the last two routes and the direct prior counterexample. Both
readers share the family and the paper. Neither tests future sensor
performance. No sampling, timing, Rust implementation, formal proof
or global optimisation result is proposed.

The new calculation is an exposed development check in this directory.
Use CPython 3.14.6 and the standard library, no network or new inputs,
one fixed list and both normal and optimised modes, 300 seconds per run.
A failure stays recorded. A correction requires a separate disposition.
The writer and checker have common access. There is no protected judge,
human review, formal execution or strict selection credit.
