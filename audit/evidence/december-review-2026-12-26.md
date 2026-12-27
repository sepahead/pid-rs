# Can we tell which results change a decision?

**Reading note.** Page numbers in this review refer to the
[240-page edition at 1b8faa3a](https://github.com/sepahead/pid-rs/blob/1b8faa3af089abda6bdfdc55502ba9afeda09a5c/output/pdf/mathematical-results-guide-current.pdf).
The [later review](web-and-print-2026-12-27.md) gives the current page numbers.

**Sepehr Mahmoudian · review of 26–27 December 2026.** Cite the containing
revision. [Software citation](../../CITATION.cff) · [Results and
calculations](../../MATHEMATICAL_RESULTS_GUIDE_CURRENT.md) ·
[Printed guide](../../output/pdf/mathematical-results-guide-current.pdf) ·
[Scope of each statement](../research/result-map/SCOPE.md)

A machine records how a transfer failed. Another file records where the
part ended up. Can a reader discard one of those columns? Even the best
one-to-one dictionary loses 16 of 47 paired transfers. A lookup that can
give the same position for two events still loses 11. Direct counting
settles both questions. The new bound G2 answers a different question.
It limits the best possible error if only two numbers about agreement
remain. It cannot restore the dictionary. This distinction governs the
other comparisons too. First identify what the reader still has.

## Evidence and its limits

We checked the changes against
[9ccb358](https://github.com/sepahead/pid-rs/tree/9ccb3580bcafa63f6982a08f8669efddb6b0585a).
The earlier examples, criticisms and many outputs were visible. These are
retrospective checks. They use the inputs named in each study. A plan fixed
before a particular calculation cannot make a known example a blind test.
A new proof of an explicit statement can be checked after discovery.
An empirical performance claim needs a suitable evaluation design.

The [method list](../../METHODS.md) and [authority records](assurance-registry.json)
still apply. No new public estimator or release is claimed. Categorical
partial information decomposition (PID) here uses the shared exclusions of
[Makkeh, Gutknecht and Wibral](https://arxiv.org/abs/2002.03356v5).
At a specified observation, keep a row once if it agrees on every input
of at least one group. Compare the observed target frequency in that union
with its frequency in the whole table. The natural logarithm of this ratio
is a local signed information in nats. Averages weight the original rows.
Subtraction removes the terms assigned to lower rules and gives atoms.
One cannot substitute a continuous estimator, change the target or take an
absolute value and keep the conclusions.

| Question | What the check changed | What the result does not give |
|---|---|---|
| Can two sensor names or two scan labels be exchanged? | [G2](../research/partition-agreement/REVIEW.md) bounds one-to-one mismatch. The [robot record](../research/partition-agreement/robot/RESULTS.md) separates pairing the observations, translating both ways and predicting in one direction. | A physical fault, a new classification record or a rule for unpaired data. |
| Is the value a real contribution or a rounding residue? | [C5](../research/categorical-decoded-inversion/checks/REVIEW.md) compares exact products, labels, signs and intervals. The [component review](../research/component-bounds/REVIEW.md) identifies four false nonzero readings in an earlier table. | A guarantee for the sign of a floating calculation or a population estimate. |
| Can a changed support attain the stated limit? | [D5](support-equality-2026-12-26.md) adds the two weights when the centre and leaf give the same one-source key. It checks the signed and component calculations separately. | A bound for the pointwise value of a disappearing event or validity after arbitrary refitting. |
| Do rounded ratios identify the best binary model? | [F4 and F5](../research/result-map/binary/REVIEW.md) reproduce eleven ratios, repair the constant-input entropy argument and distinguish preserving a mixture from increasing an objective. | Recovery of the old search output, optimality of the example or a solution for general alphabets. |
| Which fault rule improved the forecast? | The [office review](../research/fault-tolerant-shared-exclusions/REVIEW.md) compares all four fits. Three reversals follow from the added count and two from the fallback. Full conditional averages replace the 20-draw approximation. | An observed fault rate, intent or a general advantage for pooling matches. |
| Does the older calcium reading help? | On [one fish](../research/recorded-imaging/README.md) the pair beat the recent bit 42 times. Among those, pooling did not beat the recent bit 32 times. In all 32 the exact pooled probability still identified both input bits. | Evidence for 64 independent animals or information loss from each bad forecast. |
| Do two measurements improve a human forecast? | The [within-person check](../research/recorded-imaging/REVIEW.md#checking-the-printed-wins) corrects a sensitivity row from zero to one. In the main response window, the pair still beat both single readings for one of five people in one visit and none in the other. | A conclusion about another person, a clinical tool or a comparison between scanners. |
| Can we replace one map in a 7 tesla scan? | [Contrast reversal](../research/recorded-imaging/quantitative/README.md) was optimal on the measured rank tables but never exact. A [second acquisition](../research/recorded-imaging/quantitative/transfer/README.md) gave substantially larger errors on the same covered requests. The full table and a stronger entropy comparison can beat the guarantee from G2. | Equality of physical quantities or a new imaging sequence. |
| Can a program appear to check the wrong thing? | Read the [proof review](../research/statement-proofs/REVIEW.md), [workflow corrections](workflow-and-current-reports-2026-12-22.md) and [publication checks](pdf-reader-2026-12-22/README.md). Several earlier failures of acceptance checks were reproducible. | A blanket assurance about an implementation, earlier receipts, or all mathematical claims. |

## Three passes and separate objections

1. **Derive.** Read the defining event, proof, observation unit, source
   records, proposed calculation and printed claims. Each linked review
   gives the inputs, permitted changes, alternatives and failed attempts.
   The [selection record](../research/statement-proofs/SELECTION.md)
   distinguishes the groups of proofs from the titles in the guide.
   Earlier judgments apply to the versions they name.
2. **Challenge.** Separate written model reviews examined the matching
   inequality and prior results, the count example and its proof boundary,
   the binary entropy and finite mixture arguments, the fault analysis,
   imaging design, and the mathematical and executable workflow. The
   reviewers gave their objections before comparison with each other.
   The objections included the stronger use of entropy on ranks, uncertainty
   about a duplicate transfer, a changing fallback, a mistaken claim about
   entropy with a constant input, and accepting an invalid example under
   optimized execution. We retained the counterexamples, checked the
   competing arguments and kept the weaker method where it needs fewer
   inputs. The individual records give dispositions and reopen conditions.
3. **Compare the final version.** Recalculate from the named tables. Use an
   alternative derivation or calculation, check an adverse case and compare
   the source with the printed argument. The new checks include a wrong
   union with the same total, a changed event, a swapped label, a missing
   report and a changed digit in the sensitivity table. The [guide
   comparison](guide-extraction-2026-12-27.md) checks two exact text
   readings. A build alone had missed a wrong count.

These reviews share the research question, prior outputs, machine and
source repository. The reviewers are advisory. A second implementation may
still read the same incorrect table. The two solvers share the encoded
premises. Separate processes do not give independent data, independent
custody, independent institutions or a human disposition. No allocation
of model runs establishes matched computational effort or a probability of
truth. The records cover the stated calculations, input versions,
failures and decisions. They do not reconstruct private model training,
a complete transcript, unobserved search effort or an independent holdout.

## What was formally checked?

There are 98 **selected statements**. The first three lines in the
[reader guide](../../README.md#what-the-counts-mean) give the categories.
A formal label on 32 entries can refer to one step. The other 66 lack
this label in this register. They do not thereby become false. For an
example of how a written argument can need repair, read D5 above.
Read the exact hypotheses before relying on any entry.

The [three groups of Lean files](../research/statement-proofs/README.md)
supply parts of 23 titles. They contain 393 named theorems among 568
declarations. The [finite-alphabet list](../research/result-map/LEAN.md)
counts 246 named theorems among 339 declarations in its own scope.
The [interval proof](../formal/sxpid3-count-intervals/README.md) has
its own dependency count. Do not add these numbers or call them a count of
new mathematical discoveries.

The fresh local runs used Lean 4.34.1 with the specified library revision
and the two solver inputs in the [replay instructions](../research/statement-proofs/README.md).
Both ordinary and optimized drivers returned matching saved outputs for
the three Lean groups and two sets of solver cases. Check the 79 direct
uses and the 79 changed uses individually. A different proof can exist
even when an attempted use is rejected. Z3 4.16.0 and cvc5 1.4.2 each
checked the same 60 cases, including premise checks. The [stored
record reader](../research/statement-proofs/RUN-RECORDS.md) separately
checks five outputs and rejects 24 mutations. It launches no proof tool.
These checks do not replace the earlier Lean 4.33 receipts. They do
not establish that a parser, a floating-point program or an observation
satisfies a proof's hypotheses.

## Fifty challenges to the connected claims

The following pairs name separate failure modes. They share inputs with
the studies. The count measures the questions covered. It has no
statistical interpretation. Use the linked study records for the exact
objections, alternative routes and controls.

| Review questions | How to resolve them |
|---|---|
| 1 Need for PID, 2 choice of measure | Score the action directly first. Use the categorical union to study agreement with either observation. Replacing the union changes the forecast. |
| 3 Source identity, 4 source grouping | Fix the order before decoding a report. A group can store a tuple. Omitting a coordinate or coarsening its values is a separate operation. |
| 5 Target choice, 6 target copy | Compare sensors on one target. A target that contains the first input leaves a signed cancellation for an independent second input in the four-case example. |
| 7 Alphabet, 8 support | Keep unused possible labels distinct from observed labels. In the D5 construction add weights at coincident keys. |
| 9 Conditioning, 10 zero mass | Score a supported reference row. A positive empirical count for the reference event does not imply a positive fitted probability at a new input. |
| 11 Quantifiers, 12 endpoint cases | A positive result for every positive parameter need not be bounded away from zero. Test the one-source, constant-target and exact-tie cases separately. |
| 13 Cumulative value, 14 atom | In C5 the middle source alone gives equal means. Requiring it with the first source gives the same cumulative mean but a zero atom. |
| 15 Signed terms, 16 units | Check both nonnegative components before subtraction. Natural logarithms give nats. The change to bits divides by the natural logarithm of two. |
| 17 Exhaustion, 18 extension | The 20 by 20 table on page 9 of the [count report](../../output/pdf/categorical-decoded-inversion.pdf) checks all pairs of three-source rules including constants. It gives 168 monotone tables. It does not extend the 108-entry proof to four sources. |
| 19 Necessity, 20 sufficiency | A one-to-one naming preserves the groups on all paired rows. One-way recovery permits several names to give the same answer. The robot table distinguishes these tasks. |
| 21 Mutual information, 22 conditional mutual information | The first does not determine the best label dictionary. The second can equal the gain under ideal logarithmic scoring without improving a fitted model. |
| 23 Direct loss, 24 alternative PID | Choose the lower cost on the allowed actions. In the stimulus grid Williams and Beer allocate the gain differently. Both totals leave the change of class to a separate count. |
| 25 Fixed predictor, 26 retrained comparison | Freezing a report tests the decoder. Refitting on omitted input levels tests another procedure. At width 100 both mean losses improved but correct classifications fell from 465 to 464 and from 461 to 454. |
| 27 Coverage, 28 failure utility | For replacement, include missing requests in a separate denominator. For fault loss, weight every allowed report using the stated probability, including repeated assignments. |
| 29 Bayesian design, 30 Fisher information | Posterior decisions need a prior and a likelihood. Local parameter accuracy requires an identifiable model with suitable derivatives. The office report and robot labels supply neither design by themselves. |
| 31 Fit split, 32 input availability | Use identical scoring rows and information available at the time of action. A decoder fitted on the evaluation counts describes a table. It cannot serve as a forecast made earlier. |
| 33 Repeated observations, 34 independent unit | Repeated windows can share exposures. In imaging, a condition, an image position and a person are different units. Keep the participant counts. |
| 35 Selection, 36 stopping | Later checks on collisions alone and the chosen fault-rate example are exploratory. There was no new blind sample or sequential coverage claim. |
| 37 Ties, 38 missing classes | The light and motion input 010 was absent from training. Three later examples are class zero. The lowest tied label gives 5,738 correct, the highest gives 5,735. No later example tests class one. |
| 39 Calibration, 40 storage precision | Four distinct numbers can preserve the input while giving poor forecasts. A decimal bin can cross a decision boundary. Check the decoder on every allowed input. |
| 41 Floating precision, 42 exact products | A fixed small-number cutoff removes a genuine value in the [counterexample](../research/categorical-decoded-inversion/checks/SMALL.md). Compare integer products before logarithms. |
| 43 Premise consistency, 44 proof conclusion | Require satisfiable premises for each solver case. Recheck the target type and changed uses. A failed proof attempt is not a disproof. |
| 45 Dependency scope, 46 executable correspondence | Inspect named declarations, imports and axiom checks. Compare the Rust labels and values separately. A typed report does not verify its byte parser. |
| 47 Reproduction, 48 shared failure | Match tool and input identities. Use another counting route where possible. Retain the risk of a shared measurement or transcription error. |
| 49 Physical interpretation, 50 priority | A score on a frozen table gives no evidence that intervening on the sensor will improve a robot. A project derivation can reproduce earlier mathematics. Use the cited prior work. |

## Publication review

Physical page numbers below count the first PDF page as one. The review
covered source changes and the editions they affect. It does not extend
the scope of old reports that the [reading index](../../READING_INDEX.md)
identifies by date.

* **Hierarchy, typography, grid, spacing and narrative order.** The guide
  starts with a decision, then the four observations and calculation.
  The independent page readings covered ranges 1–50, 74–151, 152–202,
  the result register and the binary argument. The integrating review
  covered pages 51–73, the revised pages and the count examples. We
  compared the final text to the previously reviewed rendering. Rechecks
  after the first large edition covered pages 1, 2, 35, 43, 46, 114, 121,
  124, 132, 137, 140, 157, 166, 201, 203–205, 215–216, 234 and 237–238.
  The last two changes are on 46 and 137. The [placement
  report](../../output/pdf/pid-sensor-placement-and-galadriel-guide.pdf)
  was read as 49 physical pages. The 64 case example keeps the target
  fixed when it compares two and three readings. The reported worst
  outcome for greedy selection is conditional on its budget and law.
* **Motif origin, coherence, restraint, palette and separation of
  decoration from data.** The source styles, title bands and footer
  rules remain distinct from scales, bars and table rules. The two
  imaging studies use separate source data. The figures keep the unit
  beside the comparison. A probability forecast, a class and a table
  of paired labels are different objects.
* **Color redundancy, grayscale and print fidelity.** The counting grid
  gives both the cell groups and totals. The fish table repeats the
  outcomes with letters and digits. The per-person comparison prints
  both signs and the outcome. The grayscale and enlarged checks are
  bounded to the pages below and the checks in the linked reports.
  A software preview cannot establish the result on a particular
  physical printer.
* **Text search and order, A4 profile and embedded fonts, links and
  actions.** The [two readings](guide-extraction-2026-12-27.md) explain
  the three differences in extracted order. The guide checks A4 size,
  89 embedded font entries, the 321 distinct destinations and the page
  references. A link to an earlier study does not give that study
  current approval. The older source-marginal report retains a raster
  limitation on page 7 documented in the [workflow review](workflow-and-current-reports-2026-12-22.md).
* **Determinism, source versus generated assets, portable dependencies,
  normal size and enlarged reading.** Use the [commands](../../scripts/README.md#reader-guide)
  and source plots. Compare their input tables before checking any
  re-rendering. The 91-page workflow has its own rendering record. The
  count report was checked in grayscale on pages 2, 9–11 and 13–14,
  with enlarged readings of 9, 11 and 14. These distinguish a rounded
  error at zero from a negative mean smaller than that error. The
  three imaging plots on guide pages 121, 124 and 132 were enlarged
  after correcting their print sizes. They give 10 joint wins in the
  fish table, 51 recoveries only at whole-number precision for one
  action and one person with two positive gains, respectively.

The final grayscale sample included physical pages 2, 46, 94, 96,
121, 124, 132, 137, 152, 157 and 201 in the guide, and 4, 16, 17,
22 and 29 in the placement report. The diagram of a split and a
merge keeps its counts and arrows. In the rank table the four large
entries run from upper right to lower left. The time-map errors count
all remaining positive entries. On placement page 29 the conditional
information is the small positive difference between two larger
magnitudes. The decisions also depend on a tie. More information
does not by itself explain those four consecutive changed decisions.

## What remains open?

* Start with the [entry for the statement](../research/result-map/SCOPE.md).
  Specify a missing implication before adding a theorem. For C5 a proof
  about the typed object cannot stand in for correct parsing, resource
  limits or machine rounding. The four-source extension needs a separate
  proof and a cost analysis. The finite examples already test the signs.
* A better coefficient for the binary bound requires an argument on the
  admitted distributions. Repeated recovery of rounded values cannot
  supply it. The [binary review](../research/result-map/binary/REVIEW.md)
  preserves both successful and unsuccessful routes.
* Further tests of labelling need independent records with a known
  correspondence between cases. For the scan study compare registration,
  masks and reference uncertainty before attributing a physical cause.
  For an embodied controller test the actual decisions, then the
  trajectories under a changed sensor policy. A fixed recording cannot
  settle this intervention.
* Use the [handoff](../../SESSION_HANDOFF.md) for publication and source
  checks. Current review evidence applies to these revisions only.
  No result here changes an earlier failed release or qualifies a field
  deployment.

## Integration checks and earlier failures

The first staged link check found two stale section numbers after
the ranking changed. The office sign example now goes to item 5.
The backup-price example goes to the separate section with that
question. The printed arguments and inputs were unchanged.

The PDF reader uses CPython 3.15.0. With this interpreter the mutation
test for the earlier certified two-source checker stopped before one
test. Its bytecode test has registered formats only through Python 3.14.
The diagnostic was `unregistered Python bytecode magic: (3, 15)`.
This is a failed run. Use a registered interpreter such as CPython
3.13.7 for that suite. A positive result with one interpreter cannot
establish compatibility with an unregistered format. Do not edit the
archived outputs to remove whitespace. Twelve verbatim records in the
proof development directories retain trailing whitespace or a final
blank line. Check their digests separately from source formatting.
