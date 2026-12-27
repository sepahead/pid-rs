# Can we distinguish a real sign from a rounding error?

Sepehr Mahmoudian · December 2026. Cite the revision containing these files.

**Four numbers that looked nonzero are exactly zero.** This concerns
[the earlier decimal table](../../archive/retained-worktree-fragments-20261113/payload/shared-pending-v1/output/data/component-bound-screen-20261011/analysis-normal.json.txt).
The earlier interval and product calculations survive this comparison.
A printed number as small as one part in ten to the power 80 can be a
rounding residue. There is no general threshold below which a true
contribution must vanish.

## Reconstruct the zero

Read the [definition, units and counts](README.md) first. The three
sources are the light, carbon dioxide and temperature categories, in
that order. For the pooled second office study the target here is
presence. The target has two values. Use the rule that accepts a row
when it matches at least two of the three source positions. It is
labelled `03+05+06`. The labels 03, 05 and 06 denote the three pairs.

At the first occupied key all three source categories and the target
are zero. That key has count 4,502 of 4,950. The maximal failing
patterns each match exactly one position. Their counts are 141, 0
and 0 for the input table and 71, 0 and 0 after selecting target zero.
A zero width makes the corresponding product zero. Equivalently, two
opposite terms in the alternating sum have identical arguments for
each choice of the other patterns. The calculation cancels exactly.
At **each** of the ten occupied keys at least one width vanishes for
each component. Thus both means and their difference are zero.
The stored informative mean and signed mean each show a positive
residue. The other two residues are in the misinformative means at
`05` and `07` on 10 January 2018 for the original four labels.
[The recount](recount.json) identifies the affected values and signs.

This is why a high-precision decimal cannot decide an exact tie. On
finite counts one can instead multiply rational factors raised to their
multiplicities. Comparing the resulting products determines the sign.
For this table the integral also *explains* the tie through a missing
pattern. No new sensor, forecasting or clinical conclusion follows.

## What was needed beyond the original definition

The [categorical definition](https://arxiv.org/abs/2002.03356v5) gives
the average and its components. The project relates the alternating
sum to an integral over a rectangular region. Its side lengths are
probability masses. The independent variables in an integral
representation are auxiliary. They impose no independence between
the physical sensors. The argument requires positive query mass.
Omit unobserved queries. A zero width is a separate branch.

The [plans for the integral](PLAN.md), [Taylor comparison](TAYLOR-PLAN.md),
[upper bound](ENVELOPE-PLAN.md), [moment calculation](MOMENT-PLAN.md)
and [antiderivative proof](PRIMITIVE-PLAN.md) preserve alternatives.
The first mathematical readings addressed two different risks. The
first was attributing an older moment inequality to the project. The
second was assuming that bounding all probability laws with two given
moments gives the best possible result for this particular integral.
These model critiques shared the proof materials and saw existing
results. They give no evidence of unseen tests or human acceptance.

- Denuit, Lefèvre and Shaked give the underlying comparison for specified
  moments. See [Theorem 5.2 on page 601 and the proof on pages 605–606](https://files.ele-math.com/articles/mia-01-56.pdf#page=17).
  The project supplies the reduction to this integral, the comparison
  of the resulting intervals, and the formal checks for the stated
  domain. It claims no priority for the general moment principle.
- A fourth-order correction can give a worse upper bound than second
  order. The [example with two equal widths](README.md#a12-choosing-the-upper-endpoint)
  also shows the advantage of the simplest upper bound. Keep it.
  The paired fourth-order calculation beats second order 1,595 times
  and loses 490 times in the 2,085 positive local cases.
- A strictly tighter interval can fail a precision test. Matching two
  moments of a mixture of uniform distributions closed eight additional
  signs. With only one positive width the required strict moment
  inequalities fail. Use the first interval there. Equal widths in
  different positions still count separately. The [two-moment proof](Nested.lean)
  does not establish optimality given the original masses.
- Where the exact ratio is available, a short series for its logarithm
  can win. The [relative error result](LogGuarantee.lean) concerns a
  positive value and a specified stopping rule. A difference of two
  such values can be arbitrarily close to zero. A relative error
  guarantee for each value need not survive the subtraction.

## What the two computations tested

Follow the [execution rules](EXECUTION.md), [recount](RECOUNT.md),
[comparison choices](COMPARISONS.md) and [additional baseline](BASELINES.md).
This was a retrospective comparison. The input and outputs were visible.
The second calculation used the same count tables with a different
event test, recurrence and solution for the two weights. The 14 tables
overlap. They are a finite test collection, with no claim of independent
draws, population coverage or predictive validation.

1. Check all 39,477 small pattern and rule cases. Read all 109 occupied
   keys across the office tables. Check 18 rules and both components
   per key. This gives 3,924 local quantities. Use the observed
   frequencies to obtain 504 means and subtract the two means at each
   of 252 positions. For a lower endpoint subtract the upper endpoint
   of the second term from the lower endpoint of the first.
2. Count only the 2,085 positive local values and 184 positive means for
   the relative tests. For signs include zeros. The six [comparison rows](results.json)
   leave 55, 17, 8, 0, 0 and 0 signs open. The fully resolved totals
   agree with the products on 89 positive, 15 negative and 148 zero
   positions. The mixture with the one-width fallback meets the four
   parts per million criterion at 29 of 184 positive means. The
   five-term rule meets it at all 184. Neither procedure is needed to
   count the signs when exact products are feasible.
3. Two runs of each final program under ordinary and optimized Python
   used the same inputs. Compare the output with the retained [first](results.json)
   and [second](recount.json) records. The checks of altered inputs and
   calculations rejected 52 changes at the intended tests in each mode.
   [Commands](README.md#repeat-the-checks). This is agreement on the
   tested inputs. The two programs share the scientific specification.

## Failed attempts and the formal boundary

- The first calculation of a difference omitted a squared factor when
  restoring its magnitude after division. Its identity test failed.
  A later file checksum did not make that run successful. The [recount plan](RECOUNT.md)
  preserves the correction. The sign comparison was unchanged.
- The second implementation first let an empty sum become a floating
  value after division in the one-width case. A later attempt used
  the wrong position for a signed value. The next calculation kept
  rational arithmetic and used the recorded node. An ambiguous
  mutation was also excluded before the final test. Results from
  those failed attempts receive no acceptance.
- The [75 recorded attempts](development/history/attempts.json) include
  35 replayed sources, 31 development errors, six earlier successful
  steps, one malformed test and two expected type errors. An earlier
  set of 21 altered applications was incomplete. A syntax error in
  the next set could not establish rejection. The final set reached
  all 43 type checks. A failure to apply the original proof is not
  a mathematical counterexample. Some altered upper bounds were weaker
  and still true.
- The [Lean record](../statement-proofs/runs/bounds.txt) covers 301 named
  entries including 227 theorem declarations, 43 direct uses, their
  43 altered counterparts and a fresh kernel replay. The [solver record](../statement-proofs/runs/intervals.txt)
  has 32 cases per solver. Each solver found satisfiable assumptions,
  20 inconsistent negations and 12 counterexamples. These are algebraic
  cases. The solvers did not prove the integration steps. See the [tool
  and trust review](../statement-proofs/REVIEW.md) and the [cross-study
  checks](../../evidence/december-review-2026-12-26.md).

No claim about floating-point execution in Rust, missing data or future
observations follows from an exact real inequality. The [cost discussion](README.md#rust-implementation-and-computational-cost)
separates the implemented computation from these checks.
