# Can equality hold for a single matching group?

26 December 2026. A retrospective check of the support-change paper and
the statement review at `9ccb3580bcafa63f6982a08f8669efddb6b0585a`.
The original construction, the statements and existing results are visible.
This is a correction check with no selection or empirical credit.

The quantity is the change in mean negative log neighbourhood mass for a
finite categorical source event. Each neighbourhood is a union of one or
more equivalence classes. Specify the ambient joint keys before defining
overlap. Test every implication, including the endpoints of total variation,
the comparison with a linear upper bound, admissibility of the equality
example for one source and the interpretation of a constant target.
Check source, proof, corresponding programs, formal coverage, illustrations
and both printed reports. Do not silently add an unobserved variable.

For each of 1 to 8 groups and distance equal to each multiple of 1/16 from
zero through one, construct the original joint tuples and count collisions.
Compare three approaches on the same permitted event where possible.
Keep the original source coordinates and constant target, add a separating
coordinate outside the rule, or use one distinguishing target label when
necessary. Reject unproved equality for the original tuple construction.
Allow both residuals to be empty and treat empty overlap as a separate case.
Check each load for positive overlap by exact sums of rational weights,
compute the change in the average with direct union matching and compare
the products behind the logarithms exactly. Zero-mass outcomes contribute
no terms. Compare whether the common mass and residual entropy were
computed on the declared keys. Include controls for a missing leaf,
a merged key, membership by intersection, zero assigned to a present cell,
a wrong linear cap, a wrong normalization and an incorrect endpoint.
No Monte Carlo study or application claim. Preserve any first failure.
Reject a control unless the original passes and the change is refused for
the intended reason, using both Python modes and a fixed nonempty roster.
Use standard Python, no network in the calculation. Allow one minute per
process. Record any added case as a later exploration.

Compare alternatives before adoption. Leaving the example unchanged risks
an invalid universal assertion. Restricting the example to two or more
groups loses a case. Taking an arbitrary set with different point names
can prove the abstract result but can miss a collision on a projected law.
A separate categorical field preserves the matching rule and the constant
target but increases the source count. A nonconstant target can distinguish
two source-identical keys but changes the conditional probabilities.
Another construction for one group could preserve all available premises
if it separates the keys and attains the claimed entropy term. A direct
two-state calculation tests that possibility. Replacing the logarithmic
term with its linear upper bound removes a useful strict comparison.
A table of floating-point evaluations only detects some counterexamples.
An exact log product tests equality on a finite set. A general derivation
explains when equality holds. A kernel statement can strengthen the
derivation only if it covers the actual objects. Select the least change
that gives the full correct general claim with a hand calculation and
exact checks on finite inputs. Require separate written critiques before
the repair. Keep any result about this function separate from optimality
for signed atoms. No new estimator or probability guarantee.

## Review of connected calculations before revision

The old report, its outputs and the new criticisms are visible.
This is a retrospective repair. No study of new participants.
Check the full Cartesian product for the binary exclusive-or table.
For the earlier floating-point experiment read the stored source and
reconstruct all 4,000 draws on the recorded interpreter. Compare the
difference between total masses with both differences from unity
using exact ratios of binary64 values. Preserve the original records.
Check the two-step rounding of the confidence index separately.
For the dimension calculation, derive the conditional order density
and the inverse moment using the Poisson hypotheses. Test the smallest
distinguishing rank and specify the distribution that supplies the
independence. Include a negative case at the endpoint of the
concentration event. Read the primary papers at the cited versions.
An exact counterexample suffices to refute the earlier universal
phrasing. If the sampling result or a program conclusion changes,
revisit each of its empirical uses before publication.

Compare retaining the old text, adding a correction link alone,
removing the derivation, transferring the theorem to empirical data,
checking only the printed decimals, a Monte Carlo comparison, direct
analytic integration, exact mass comparison, checking all historical
outputs, a new simulation, comparing the original paper with the
implementation, and an independent combinatorial witness. Prioritize
a proof and a small falsifier in print. Use source replay for numerical
claims. No PID method can by itself identify an invalid sampling
assumption or a misread floating-point weight. Alternative methods
that add cost without answering the same question do not settle it.
Do not change any original experiment or existing proof predicate.
Reject a fix that depends on a changed random stream, a changed source
or a silent change to the meaning of probability. Preserve disagreements.

## What changes in the proof

See [the corrected argument](../../SUPPORT_CHANGE_TOLERANT_AVERAGED_SXPID_CONTINUITY.md#3-unions-of-equivalence-neighborhoods)
and the [14-page report](../../output/pdf/support-change-tolerant-averaged-sxpid-continuity.pdf).
The name D5 locates the result in the [statement list](../research/result-map/SCOPE.md).
Here a key is one possible joint observation of the sources and target.
An atom is the amount left at a node after subtracting the contributions of its
strict predecessors. The units are nats, so the logarithm is natural.

**D5.1.** At the base revision, lines 302–347 of the source and page 5
of the report treated the centre and the one leaf as distinct keys.
With only one source and a constant target they coincide. Indexing weights by
point names can hide this mistake. Assigning the second weight to a dictionary
entry in place of its first weight loses mass. Add the common and residual
weights at the single key instead. With distance one half, the two probability
vectors become (1/2, 1/2) and (1, 0). The change in mean surprise is log 2.
In the first distribution each state contributes half of log 2. In the
second only the certain state contributes, and its surprise is zero.
The repair works for every distance from zero through one.

The general proof uses the intersection with the list of constructed keys.
Other points of the Cartesian product can match the query and have zero
mass. There is no logarithm at an empty query. In the interior, each
overlap term has the same log ratio. With two groups and distance one half,
the common part contributes half of log 3. The lost point contributes
half of log 2. Omitting that second term would make the bound false.
At distance one, there is no overlap and both loads are zero.
Equality holds in the logarithmic bound. Its linear relaxation is strictly
larger at every positive distance. This is sharpness for a source event.
It does not establish a best possible error bound for each signed atom.

The old generator can use an extra coordinate to separate two points.
That changes the ambient tuple. Matching on only the first of two sources
is a different question from allowing either one to match. The corrected
one-source calculation needs no extra coordinate. A target label could also
separate points for a source event, but would alter a conditional event.
The lower example for the latter uses two groups. Page 7 now bounds the
common sum by its own inequality before applying the bound on each load.
Invoking the conclusion about the entire change at that step would leave
a gap. Page 10 names all three singleton groups.

**D5.2.** Williams and Beer [equations 5–6](https://arxiv.org/abs/1004.2515v1)
give the order and inversion. Makkeh, Gutknecht and Wibral
[equation 13 and Theorem IV.3](https://arxiv.org/abs/2002.03356v5)
supply the categorical quantity and its properties. The older pointer to
equation 19 was wrong. The revisions to pages 13–14 clarify what the
literature supplies, which estimates this project derives, and which claims
remain open. No result for continuous measurements follows here.

## Challenges and actual checks

The initial mathematical readings were separate. Both identified the
one-source collision. One focused on the ambient product and the other on
the equality conditions. A later reading of the printed proof found the
page 7 reference error even after the numerical cases passed. A separate
reading of the second report found the rank and support qualifications.
These are advisory model reviews. The reviewers saw the old publications
and shared the same underlying project. There is no independent data,
institutional certification, human sign-off or blind discovery claim.

Run the following from the root with CPython 3.15.0. The flags isolate Python
from user configuration and bytecode caches. The second mode also removes
assertions. The Rust tests used Rust 1.99.1 and the unchanged locked crates.

```sh
set -eu
for flags in -IBS -OIBS
do
  python3 "$flags" audit/research/result-map/support_equality.py
  python3 "$flags" audit/research/result-map/qualification_examples.py
  python3 "$flags" scripts/generate-support-change-tolerant-sxpid-oracle.py --check
done
cargo test --locked --offline -p pid-core --test support_change_tolerant_sxpid_oracle
cargo test --locked --offline --release -p pid-core --test support_change_tolerant_sxpid_oracle
```

- The [exact check](../research/result-map/support_equality.py) ran
  8 group counts times 17 distances in both modes. The old labelling
  had 119 distinct cases and 17 collisions. Each of three constructions
  passed all 136 comparisons of integer products. Eight altered cases
  failed at the intended tests for a missing leaf, duplicate key, wrong
  membership, overlap, load, normalization, endpoint and count type.
  The original generator also exposed the duplicate in the one-group
  construction and separated the two-source case.
- The retained fixture still has SHA-256
  `f66b465346f67c0ac90bd83626e7b46bdf0a1a2435bebcd76f59598f6b1fdf0d`.
  All four Rust tests passed in each profile. The existing magnitude
  checks would not suffice to test the signed equality. The new integer
  products check the direction as well. This is a finite test of the
  proof. There is no new kernel proof or Rust bound evaluator.

## Why the accompanying report changed

Read the [cross-implementation report](../../output/pdf/cross-implementation-reverification.pdf)
with the [arithmetic check](../research/result-map/qualification_examples.py).
The following observations survived independent recalculation in both modes.

1. For the binary exclusive-or target, matching either observed zero input
   and the target zero admits three triples in the full product. Only
   (0, 0, 0) has positive mass. The probability remains one quarter for
   uniform independent input bits.
2. The older floating-point diagnostic compared two totals. It did not
   compare either total with one. Exact fractions from the stored binary
   numbers reproduce the six small-distance rows among 4,000 draws.
   In trial 197 the two totals differ from one by opposite amounts of
   `1/18014398509481984`. In trial 2264 both totals exceed one.
   In trial 1009 the second total is smaller by about
   `2.385 × 10⁻¹⁷`. These are checks on arithmetic. The integer experiment
   imposes equal totals and its retained results stay separate.
3. At nominal error probability 0.29 and 200 values, the exact lower index
   product is 29. The binary calculation gives the predecessor of 29.
   The upper endpoint uses a separate subtraction and rounding. An index
   convention needs both calculations. Neither demonstrates coverage.
4. Conditional on the third arrival in the homogeneous Poisson model, the
   smaller of two scaled earlier arrivals exceeds one half with probability
   one quarter. An unsorted draw has probability one half. Sorting preserves
   the sum of negative logarithms. Its inverse moment gives the correction
   by the rank minus two. The uncorrected factor at rank ten is 9/8.
   The mean diverges at rank two and the second moment diverges at rank
   three. The statement about the printed scale in the source is a reading
   of that version, without author confirmation. No guarantee for arbitrary
   recordings follows.
5. The event that a nonnegative distance is at least zero is certain.
   The one-cell case defeats the old zero-threshold interpretation.
   Keep the positive threshold. In the copy calculation require a
   positive joint mass and show the two component means separately.
   The report distinguishes the diagnostic and the experimental pipeline.

The two reports passed their respective `--exact` and `--cross-toolchain`
readers and Ghostscript. The page review covered 14 and 26 physical pages
in color and grayscale, with enlarged checks on pages 5 and 17 respectively.
Changed pages were compared again after the reference and scope repairs.
The second report retains 56 web links to 40 distinct destinations.
The file digests for these editions are
`5c8ee559637fdb18ebb7bd93f25fd856f4002fdd97f0bd5651d2d5d2d737bc2d`
and `5022834eec7fe7fb1120cf22b013450a9bb2fb2cf9aeebabbaae7e1977dd2674`,
respectively. See the [common challenges and limits](december-review-2026-12-26.md).
