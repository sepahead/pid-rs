# Review record: shared-exclusion redundancy as fault tolerance

## Current review of the office and fault calculations

Sepehr Mahmoudian · 26 December 2026

**Decision.** For a controller with a limit on the number of fields that
can be wrong, what observations are compatible with the report? Which
fitted forecast loses less on this particular recording? The first answer
is exact. It cannot settle the second. Read
[Sections 7.1 to 7.9](EXPOSITION.md#7-experiment-recorded-office-sensors-with-injected-faults)
before using the counts. The September review follows this update.
The old note, checks and experimental files were visible at commit
`9ccb3580bcafa63f6982a08f8669efddb6b0585a`. The [old inventory](prior/manifest-20260926.json.txt)
is the one at that commit, including later additions to its September
record. The date in its name refers to the first experiment.

### Three passes and the decisions they changed

**1. Definitions and derivation.** Use the categorical union at the
observed query from [Makkeh, Gutknecht and Wibral, revision 5](https://arxiv.org/abs/2002.03356v5),
equations 6, 13–15 and 17. See also the
[source-failure interpretation of Milzman](https://arxiv.org/abs/2404.01470v1).
For up to $f$ substitutions in $m$ fields, use the union over groups
of size $m-f$. Assume $0\le f<m$. On the clean supported joint law
the project identifies the matching set and sums the contributions
left out. This is a set statement with a clean score. It does not say
that reports have uniform probability within that set. An exact-change
channel never returns an unchanged row when a field is selected. A stuck
channel can. Training estimates and nonzero added counts define other
forecasts. The distinction applies even with fault-free communications.

**2. Challenge the assumption.** The three plans fix alternative
calculations and refusal conditions. Two model critiques of each
study addressed the numerical and application risks. In addition,
separate critiques of the text and the printed tables challenged the
attribution to smoothing before the last calculation. These critiques
were written separately. The reviewers could see the original data,
earlier code, results and the question. They shared a model family
and workspace. The calculations have common inputs and some common
code. None has independent custody, external review, a hidden evaluation
sample or a human disposition. No selection among runs or comparison
of model efficiency is claimed. The programs, not a vote, checked
the comparisons.

- **F26-1. Missing checks.** With five separate changes, the
  [original program](prior/theory.py.txt) returned success in both
  Python modes. See the [outputs and identities](prior/false-passes.json).
  The word `rejected` in that inventory names the five alterations we
  reject as evidence. Their observed old exit codes are zero. The
  [skipped calculation](prior/skip.diff.txt),
  [nonfinite value](prior/nan.diff.txt),
  [incorrect example](prior/example.diff.txt),
  [hidden nonfinite value](prior/silent.diff.txt) and
  [reused report](prior/report.diff.txt) test distinct failure modes.
  For the last two the output even matched the corresponding unaltered
  December output. A maximum can ignore a nonfinite input. A loop
  count cannot show that the loop visited the requested reports.
  The [new program](python/theory_checks.py) requires finite terms
  and residuals, exact case identities and complete coverage. It also
  checks the analytic examples. In the first revision the empty sum
  for the complement at $f=0$ produced the integer zero, rejected by a
  floating-value check. Starting that sum at floating zero preserved
  the test. The complete result then matched the unaltered December
  run. The initial 20 rejection tests were followed by the
  [21-case suite](python/test_theory_checks.py). Both modes rejected
  all 21 cases with the intended diagnostics. The
  [plan](THEORY-PLAN.md) and [control output](results/dense-controls.txt)
  record the scope. Earlier iterations remain development evidence.
- **F26-2. Draws, rates and support.** The [average plan](AVERAGE-PLAN.md)
  replaces the 20 draws by the full conditional average, with multiplicity.
  Both sets give 39 wins in 40 comparisons on four fields, and 40 in 40
  on five. In the matched four-field comparisons with the two channel
  rules, the largest difference in magnitude changes from about 0.080424
  to 0.0810084 nats per row. The earlier threshold near 0.217903 moves
  to about 0.219911 for one random replacement on the earlier recording
  versus the subset mean. The example at 0.219 is selected after seeing
  the crossings. It gives no estimate of a real fault rate. The
  population theorem does not validate the fitted rule on new states.
  Contrary to G4 in the September review, knowing that humidity ratio
  was calculated from other readings cannot exclude an error in the
  stored ratio alone. That test concerns a report field.
- **F26-3. Which change mattered?** A draft treated five reversals as
  evidence about the added count alone. One rule also changed the
  forecast at zero training weight. The [separate plan](FALLBACK-PLAN.md)
  crosses both choices in every case. The controlled comparisons give
  three reversals from the added count and two from the fallback. The
  original 9 of 16 count holds. The sign of the latter effect changes
  between recordings. Replacing only the fallback when the weights are
  positive must leave every forecast unchanged. A calculation using
  only the unsupported counts confirms the measured contrast with
  either added count. For example, 4,711 unoccupied and 869 occupied
  assignments out of 39,008 give a change of about −0.035803 nats
  per row on the later stuck-high case. The original two mean losses alone do not
  identify the two effects.
  The full table and the other two forecasts suffice here.
- **F26-4. Earlier alternatives.** The [finite game](../../../output/RESEARCH_NOTES_2026_10_10.md)
  had already considered a worst-case decision. Section 10.1 now
  derives the saddle value for its specified four states and explains
  how changing the reporting channel changes the question. It supplies
  no minimax theorem for a fitted office forecast. The classical
  sensor and quorum references in Section 11 concern different inputs
  and loss assumptions.

**3. Reconcile the records.** The checker covers 300 seeded laws,
19,294 nodes, 11,821 occupied rows, 897 budgets and 597 adjacent
comparisons. Across these laws the 613,270 checks test
supported state and label pairs against all allowed reports at the
specified thresholds. They do not enumerate all possible laws.
The 60-system comparison uses different inputs. The raw three
experiments and their intervals stay fixed. A separate recount using
the same files and binary64 arithmetic agreed on the 40 means in
Section 7.9 and on all 32 signs. Across the means and fallback
contrasts the maximum observed difference was below $1.2\times10^{-15}$
nats. Exact signs in Sections 7.8 and 7.9 use rational products on
the stated four-field comparisons. Neither the displayed averages
nor the break-even calculations are exact representations of real
logarithms. The new [PDF](../../../output/pdf/fault-tolerant-shared-exclusions.pdf)
includes the corrections. They affect the description and finite
checks. They do not change the Lean statements or the original data.

### Reproduce the December checks

Use a separate environment. On macOS 26.5.1 arm64, Apple M4 Max,
the runs used CPython 3.14.6 with NumPy 2.4.6. The PyPI arm64 wheels
tagged `macosx_14_0` and `macosx_11_0` had SHA-256 values
`d581b735e177fdcdce6fed8e7e8880a3fb6ee4e3653a3ac6af01c6f4c03effc5`
and `38efbc8de75c7a0fc1ac190162d892787f3f47b57cc291231aafee36b80982b7`.
The first used Accelerate. The second used OpenBLAS.
Use the first for the December comparison. Supply `DATA` as the
absolute path to the unmodified files from
[UCI Occupancy Detection](https://doi.org/10.24432/C5X01N).
Compare all hashes in [MANIFEST.json](MANIFEST.json). Run from this
study directory. Set `OUT` to a new directory outside the sources.

~~~sh
set -eu
mkdir "$OUT"
export VECLIB_MAXIMUM_THREADS=1 OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1
for mode in IB OIB
do
  python3 -"$mode" python/theory_checks.py > "$OUT/dense-$mode"
  cmp "$OUT/dense-$mode" results/dense-december.txt
  python3 -"$mode" python/test_theory_checks.py > "$OUT/bad-$mode"
  cmp "$OUT/bad-$mode" results/dense-controls.txt
  python3 -"$mode" python/average.py "$DATA" > "$OUT/average-$mode"
  cmp "$OUT/average-$mode" results/average.json
  python3 -"$mode" python/fallback.py "$DATA" > "$OUT/fallback-$mode"
  cmp "$OUT/fallback-$mode" results/fallback.json
done
~~~

For the **older** byte comparison, use an export of the original
commit above, including the pinned dependencies for
[the Lean project](../../formal/lean). Use
`bash run.sh "$DATA" "$OUT/original" --with-lean`. Compare with
the [September receipt](results/reproduction-confirmation.txt).
The December reruns on both wheels returned **1**. The first and
third maxima were $1.554\times10^{-15}$ on the first wheel and
$1.110\times10^{-15}$ and $1.332\times10^{-15}$ on the second.
The September first and third were $1.110\times10^{-15}$ and
$1.776\times10^{-15}$ nats. The middle maximum stayed at
$6.661\times10^{-16}$. The change did not cross $10^{-12}$.
The cause of the last digits is unresolved. The experiments, threshold
check, reader controls and Lean output matched. Do not change the
historical reference to force a success. The earlier and current
predicates for the numerical comparison of theory values have the same
tolerance. The December checker also checks coverage and the inputs
of each comparison. See Section 12 for cost. These are offline checks.

### Questions used in the review

The project [review contract](../../../RESEARCH_READER_AND_VERIFICATION_CONTRACT.md)
applies. These questions record coverage and limits. They do not measure
the number of independent checks or reviewers.

| Group | Five separate questions | Disposition |
|---|---|---|
| Identity | Which measure? Which version? Which union? Which order? Which units? | Categorical MGW revision 5, match once, event inclusion reverses the order, natural logs in nats. |
| Domain | Which states? Which target? Which queries? Zero mass? Endpoints? | Ordered four-level reports, occupancy, true supported pair for the bound, explicit fallback, $0\le f<m$. |
| Physics | Which measurements? Which derived field? Can failure leave a value unchanged? Shared changes? Persistent failures? | Four primary sensors. The ratio is secondary. Stuck high may leave a value unchanged. Multiple changes are allowed. Persistent faults are untested. |
| Construction | Why this group? Why use PID? Why this PID? Which components? Which contribution is new here? | Surviving fields specify a union. It yields the clean MGW value with both components and the project cost identity. Direct counts give the forecast. |
| Alternatives | Mutual information? Conditional information? Marginal coverage? Another PID? Explicit task loss? | The first two help with clean subsets. They need a model for corrupted reports. Alternative atom definitions need another proof. Measured loss decides the comparison. |
| Decisions | Fixed predictor? Retrained removal? Bayesian update? Fisher design? No change? | The rules are trained once. No retrained deployment study or smooth parameter model. The channel model needs training weights. Keep the prior as a real comparator. |
| Sampling | Which recording? Time overlap? Label source? Independence? Block selection? | Use all three UCI files in their stated roles. Repeated minutes and repeated injections are dependent. Report all three block lengths from version 3. |
| Multiplicity | Number of comparisons? Reuse? Optional stopping? Rate selection? Confirmation? | Keep every condition and all variants. Counts describe visible data. No sequential inference, family-wide significance, new site or estimated fault rate. |
| Arithmetic | Integer weights? Rounding? Reverse count? Label symmetry? Tie handling? | Forward and reverse counts match. A label-specific contrast checks the fallback. Preserve the earlier level rounding. Compare exact products for all four-field signs. A tie is no win. |
| Integrity | Empty loop? Wrong identity? Missing report? Nonfinite value? Shared failure? | Intentional changes reproduced the old weakness. The new checker rejects the stated cases. Both implementations can share a wrong model or mislabeled data. |

**Publication inspection.** The visual review covered hierarchy, typography,
grid, vertical spacing and argument order. The earlier report supplies
the motifs, their placement, restraint and palette. Section 7.9 uses
numbers and labels independent of pattern and colour. Its table, worked
calculation and interpretation fit on physical page 14. Check grayscale,
search order, print size, A4 dimensions, embedded fonts, document actions,
repeat builds, source and rendered file identities, local inputs and normal
and enlarged views separately. In the 19-page preview a model reviewer
inspected all pages at 84 dpi, pages 9 and 10 at 180 dpi, page 14 at 210
dpi and its grayscale version at 160 dpi. It checked the 508 earlier
table values and 24 counts and 40 means in the added table. It identified
a resource correction. The second program retains 256 distributions at
once. The final render differed on pages 7, 14, 18 and 19. These four
pages were inspected again. Page 10 continues a table with one last row
under its repeated heading. Both publication checks saw 19 pages, one
form and 46 links. The exact rebuild matched. Ghostscript emitted no
diagnostic. This review concerns the stated edition and programs.

## Earlier review of 26 September 2026

The original findings and recorded checks below retain their earlier
scope. Read the corrections above before using G4, G6 or any count of
pages and checks. The file names refer to the earlier version.

**Sepehr Mahmoudian** · 26 September 2026

This record belongs to the research note
[Shared-exclusion redundancy as fault tolerance for multisensor systems](EXPOSITION.md). It lists every
review lens, finding and disposition. All reviews are **model review**: advisory output from
AI-assisted sessions. None is human, institutional or independent review.

## 1. Reviewed object and reviewers

Two sessions reviewed the first full draft (10 PDF pages), its Lean file, scripts and outputs, in
parallel and with separate lens sets:

| Session | Lens set | Outcome |
|---|---|---|
| F | Mathematics and formal proofs: 12 lenses | Completed; 2 major, 4 minor findings and nits |
| G | Experiment, statistics and claims: 8 lenses | Completed; 4 major, 5 minor findings and 2 nits |

Shared dependencies: both sessions used the same model family and read the same draft and
repository; their agreement is not independent confirmation. The author session re-checked every
accepted finding against the sources, the data or a script before changing the note.

## 2. Session F: mathematics and formal proofs

| Finding | Severity | Disposition |
|---|---|---|
| F1. Milzman (2024) already defines the erasure analogue of tolerance (his Definition 3), proves the order correspondence that contains the tolerance half of Lemma 2 (his Theorem 1) and uses the threshold antichain; the note credited none of this | Major | Confirmed from the paper. Section 11 now credits all three and states the differences: value faults instead of erasures, the MGW measure instead of $I_{\mathrm{ft}}$, and non-monotone threshold values. The Summary points to Section 11. |
| F2. MGW's own operational interpretation (Section V.B) already describes the bottom-node case: a channel emitting a disjunction whose substatements may be false, decoded by a Bayes-optimal receiver, averaged over uses with all substatements true | Major | Confirmed from the paper. Section 11 now cites it as the closest precursor and states what the note extends. |
| F3. No bound was computed on data, and the scored forecast (smoothed, fitted on another recording) lies outside Theorem 2 | Minor | Version 3 of the experiment computes the bound on every row with training support and reports where it does not apply. Section 7.3 states that smoothing can move the forecast below the bound, with the exact example $61/102<0.6$, and that the numbers show scale, not a test. |
| F4. Section 9 dropped the premise $p(s',t)>0$ and hid that the forecast knew the fault count | Minor | Both qualifiers added. |
| F5. The second row of the check table was a solver-consistency check only | Minor | `theory_checks.py` now computes $I(S;T)$ directly and compares it with the top-node cumulative; the table row is relabelled. |
| F6. The interpretation after Theorem 1 needs closure of tolerated fault sets under subsets, not symmetry | Nit | Sentence added. |
| F7. Wording: "larger event", the duplicated-noise explanation, the parity sentence, $O(R)$ memory, the conventions of the mixture bound | Nit | All corrected. |
| F8. Lean docstring label, the unstated positivity and logarithmic forms, missing manifest and review files, one opening quote | Nit | Label fixed; the note states that Lean checks the probability inequality and that the logarithmic form follows by monotonicity; this file and the manifest now exist; quotes fixed. |

Session F confirmed Theorem 1, Corollary 1 with its end cases, Lemma 2 and the chain, Propositions 3
and 4, the monotonicity claims, Theorem 2, the exact example values, the Dedekind counts and the
faithfulness of the Lean encoding. It reran the Lean receipt and the theory checks and reproduced
their outputs byte for byte.

## 3. Session G: experiment, statistics and claims

| Finding | Severity | Disposition |
|---|---|---|
| G1. Blocks of 60 rows are too short for these series; at data-driven lengths some intervals include zero | Major | Version 3 reports blocks of 60, 360 and 720 rows. The note now states that 4 of 40 intervals include zero at 60 rows and 8 at 360 or 720 rows, and it no longer claims that every interval excludes zero. |
| G2. Every condition gave the forecast the exact fault count, and every row was faulted | Major | Version 3 adds wrong budgets ($f\ne k$) and expected losses for partial fault rates. The negative results (too small a budget; few faulted rows) are reported in Sections 7.4 and 8, and the claims are qualified. |
| G3. The HLW evidence was weak: $\mathrm{FT}_1$ ranks HLW 8th of 10, the erasure measure ties, $\mathrm{FT}_2$ does not flag it, and negative correlations were unreported | Major | Section 7.6 now uses the loss $\mathrm{MI}-\mathrm{FT}_1$, reports that the erasure measure shows the same weakness and that $\mathrm{FT}_2$ does not, calls HLW one post hoc example, and reports the negative correlations in Section 8. |
| G4. Humidity ratio is derived from temperature and humidity, so independent faults on it are not physically consistent | Major | Confirmed (conditional entropy 0.170 of 1.144 nats). The primary analysis now uses the four physical sensors; the five-channel analysis is secondary and disclosed. |
| G5. Smoothing, unseen states and the shift between recordings were not quantified | Minor | Version 3 reports unseen clean states, clamped values and occupancy rates, and adds an oblivious forecast with back-off to the prior. |
| G6. The oracle's smoothing is worth many training rows | Minor | Disclosed, with a second oracle that adds the weighted mass of one average row; both are reported. |
| G7. Theorem 2 does not apply to rows whose state and label are unseen in training | Minor | Reported (8.3% and 34.9% of rows), with the losses on both kinds of rows. |
| G8. "Not significantly worse" overread the intervals | Minor | Replaced by the differences and their intervals. |
| G9. The changes from version 1 to version 2 were not described | Minor | Section 13 now describes all three versions. |
| G10. A value was mis-rounded ($\mathrm{FT}_3$) | Nit | The five-channel profile now reads 0.260. |
| G11. "Keeps 84%" read as information kept under a fault | Nit | Section 7.2 now says the profile values are clean, in-sample values. |

Session G reproduced both experiment versions byte for byte, found no implementation bug or test
leakage, and matched all 278 checked table values against the JSON.

## 4. Author language and layout pass

The author session read the revised note against the house style and inspected every rendered PDF
page. The PDF uses the repository's shared report design; all 14 pages were inspected. The pass
replaced subscript characters that the font lacks with mathematical subscripts, set table widths
for the new tables, and replaced straight quotes. This pass is advisory model review.

## 5. Checks

All checks ran on 26 September 2026 on macOS 26.5.1 arm64. Hosted CI is recorded separately after
the push.

| Check | Outcome |
|---|---|
| `run.sh` with `--with-lean`: theory checks, pid-rs down-set cross-check, all three experiment versions, Lean compile and axiom receipt | Passed; all six outputs matched the retained copies byte for byte ([record](results/reproduction-confirmation.txt)) |
| PDF checker, exact and cross-toolchain modes; one hostile corruption | Passed; the corruption was rejected |
| Formal-PDF set inventory and self-test | Passed; 186 typed-inventory controls |
| Publication links, normal and optimized; Markdown math; review evidence | Passed |
| Lean toolchain freeze and certified-claim checks, with self-test | Passed |
| The 106 single-line Python checker commands of the CI workflow outside the Lean, Z3 and KSG-preservation lanes | Passed |

The Lean, Z3 and KSG-preservation lanes and the Rust suite were not rerun for this commit, because no
file that they bind or build changed; they passed on the previous commit.
