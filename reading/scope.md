[Previous · Can we trust the sign of a very small value?](precision.md) · [Guide](../MATHEMATICAL_RESULTS_GUIDE_CURRENT.md) · [PDF pp. 209–237](../output/pdf/mathematical-results-guide-current.pdf) · [Next · What happens when an input stops varying?](binary.md)

# Which parts of 103 statements were checked?

Use each letter and number to find the argument, its evidence and its limits. A letter is a topic, not a proof rating.

[Definitions and a worked example](start.md)

---

## What did a proof or a test establish?

**Choose a question before counting results.** Can we trust the sign on this count table? Read C5 and C11. Does it carry over to new trials? Read D6 to D8 for the sampling assumptions. Does the sign decide whether to buy a sensor? Read G and J. The loss of a missed contact may matter more than average information. A proof for one question cannot settle the others by itself.

**Reading key.** The next pages cover all 103 selected statements. The letter and number identify a row in the [register](../audit/research/result-map/README.md). An entry names its type, evidence, argument and main limitation. Read the letters after its type together. The types describe how the results are stated. Evidence marks can overlap. They are selective. For example, B2 has an open question even though no entry has the letter O.

| Mark | Meaning in this register |
|:---|:---|
| P | An earlier source supplies a definition or result. |
| R | A project argument is available. It can rederive a known result. |
| T | The symmetric response has a supplementary derivation. |
| X | A counterexample rejects a proposed statement. |
| B | A finite check covers only the specified cases. |
| E | A program ran on specified inputs. |
| L | A formal tool checked a stated part of the argument. |
| O | An obligation remains open. |

**Check the correspondence.** The Lean proof assistant checks a statement under precise definitions. Compare the definitions with the source paper. A program that reads a sensor log may use different labels, ordering, arithmetic or units. A solver checks the formula sent to it. An omitted premise or a change of quantifier can change the answer.

**Is 103 the total?** It is the entire selection. The register includes 37 theorems, 50 propositions, 5 lemmas and 11 corollaries. Of its 99 entries with a project derivation, 87 carry R without P and 12 carry both. Three others carry P without R. The remaining entry D8 gives a counterexample to treating overlapping observations as independent.

The [dependence report](../output/pdf/dependency-colored-sxpid-concentration.pdf) also proves a separate bound for checking repeated sample sizes on page 11. D7 concerns a fixed sample size. Counting only the register misses other statements. Counting all appearances would repeat results. The total of distinct results across all reports is unknown.

Of the 103 statements, 37 carry L and 37 carry E. Sixteen carry both. The [79 direct uses of proofs](../audit/research/result-map/USES.md) concern 23 headings. Each use has a changed version with an expected diagnostic. Even a weaker conclusion can fail when one tries to use a proof with the wrong type. That failure does not show the conclusion is false.

Read the [individual limitations](../audit/research/result-map/SCOPE.md), [proof declarations](../audit/research/result-map/LEAN.md) and [input dependencies](../audit/formal/sxpid3-count-intervals/DEPENDENCIES.md) separately. One mathematical result may need many declarations. The counts give no total of original discoveries.

---

## A1–A4. Events and contributions

**A1. Gibbs inequality.** Lemma. P,L. [Source](../audit/research/statement-proofs/README.md)

This earlier result compares two distributions on a finite alphabet. Both must sum to one. Skip terms with zero weight. For a finite value, the reference must give positive probability to every outcome with positive weight under the first distribution.

**A2. What holds for every finite distribution.** Proposition. P,R,L. [Source](../audit/research/statement-proofs/README.md)

The formal steps include local component signs, subtraction, reconstruction and renaming. These are separate identities. Inspect the event and the support of the logarithms before combining them. A signed contribution may be negative.

**A3. Target chain rule.** Proposition. P,L. [Source](../audit/research/statement-proofs/README.md)

Apply the logarithm law on a supported observation and then average. The second term uses the conditional law. This does not justify splitting sources in the same way.

**A4. Order reverses implication.** Theorem. P,R,L. [Source](../audit/research/statement-proofs/README.md)

The order on collections reverses implication of their match events. Test all possible agreement patterns. Inclusion on one small recorded support is a weaker condition.

---

## A5–A8. Events and contributions

**A5. Antisymmetry on antichains.** Lemma. R,L. [Source](../audit/research/statement-proofs/README.md)

Each collection must be an antichain. Without that condition a redundant branch can leave the event unchanged and break recovery of the original collection.

**A6. Events shrink up the lattice.** Proposition. R,L. [Source](../audit/research/statement-proofs/README.md)

The set inclusion holds for the stated order. Strict reduction of probability needs mass on the difference. A pair of equal probabilities need not identify the events.

**A7. Recovering the order from events.** Theorem. R,L. [Source](../audit/research/statement-proofs/README.md)

Pattern witnesses give the converse on a sufficiently rich domain. A variable with only one possible state can remove a needed witness. See also B1 and B2 for test data.

**A8. Source-marginal factorisation.** Proposition. P,R,L. [Source](../audit/research/statement-proofs/README.md)

Group observations by their source tuple. The informative part depends on these source frequencies alone. The target still enters the other component and the signed result. This is the premise behind G2.

---

## A9–A12. Events and contributions

**A9. Localised inverse and box integral.** Theorem. P,R,L,E. [Source](../audit/research/component-bounds/README.md)

Local inversion leaves an alternating sum indexed by maximal failing patterns. Positive covered mass gives a regular integrand. Check the occurrence of each width, including repeated values. This result is for finite labels.

**A10. Positive misinformative atoms require positive informative atoms.** Corollary. R,L. [Source](../audit/research/component-bounds/README.md)

For a supported query a positive misinformative atom requires a positive informative one. Check the inclusion of patterns after conditioning. The converse fails if conditioning removes a required pattern.

**A11. Elementary bounds.** Corollary. R,L. [Source](../audit/research/component-bounds/README.md)

Bounds apply to each nonnegative component separately. For a signed difference subtract the opposite endpoints. Shared support alone cannot settle a near cancellation.

**A12. Choosing the upper endpoint.** Theorem. R,L,E. [Source](../audit/research/component-bounds/README.md)

Compare upper estimates under the specified width and order conditions. A higher order need not reduce the error. This proves an endpoint rule for the supplied estimates, with no speed claim.

---

## A13–A15. Events and contributions

**A13. Tighter bounds from two moments.** Theorem. R,L,E. [Source](../audit/research/component-bounds/README.md)

Use the actual widths and the second and fourth moments. The formal proof checks the weak bounds. The written strict improvement needs at least two widths and all must be positive. With a zero width use zero before dividing.

**A14. Exact ratios for up to three widths.** Proposition. R,L,E. [Source](../audit/research/component-bounds/README.md)

The rational logarithm argument can be recovered for one, two or three positive widths. Count widths, not sources. Recovery of the argument does not give a representable floating logarithm.

**A15. Relative error after range reduction.** Corollary. R,L,E. [Source](../audit/research/component-bounds/README.md)

Bound the series after dividing the argument by a power of two. Treat exact zero separately. A relative error for a positive component cannot be reused for a nearly cancelling signed difference.

---

## B1–B4. Tests of the rules

**B1. Testing all three-source rule comparisons on one table.** Proposition. R,L,E. [Source](../audit/research/categorical-count-order/README.md)

The single nine-row example tests the registered three-source rules and their order. The formal part checks finite comparisons in its own encoding. It does not qualify every file parser.

**B2. Least size of a joint-count test for source rules.** Theorem. R,E. [Source](../audit/research/categorical-agreement-and-test-size/README.md)

The minimum concerns a fixed source query, the specified joint counts and sources with at least two states. A complete formal link from the general minimum to every generated test remains open.

**B3. Signed information compared at every target.** Corollary. R,E. [Source](../audit/research/categorical-agreement-and-test-size/README.md)

Compare signed information for a fixed source query across every positive target label. Joint-count order alone need not determine the comparison after normalization. Check zero intersections before taking logs.

**B4. Replacing target labels in the nine-row distribution.** Proposition. R,E. [Source](../audit/research/categorical-target-replacement/README.md)

The population calculation replaces each target with the same probability and uses the prescribed fresh distribution. A realized nine-row sample need not retain the population comparison.

---

## B5–B8. Tests of the rules

**B5. Two sampling designs for the nine-row rule test.** Proposition. R,E. [Source](../audit/research/categorical-target-replacement/README.md)

Keeping the source rows and replacing only targets differs from drawing whole new rows. The two designs give different probabilities of seeing a witness. State which design was used.

**B6. Least number of independent product distributions for comparing source rules.** Proposition. R,E. [Source](../audit/research/independent-categorical-order/README.md)

This minimum counts product distributions tested together at one binary query. Independence is a premise on the input law. The minimum does not count observations in a table.

**B7. Independence detected at one source query.** Proposition. R,E. [Source](../audit/research/independent-categorical-order/README.md)

Independence here concerns the agreement pattern and the target. Equality is needed for all the specified match events and target outcomes. One matched marginal is insufficient.

**B8. Least number of observations with independent source coordinates.** Proposition. R,E. [Source](../audit/research/independent-categorical-order/README.md)

Check the allowed target alphabet before counting occupied keys and unit observations. Source independence differs from mutual independence of sources and target in B6.

---

## C1–C4. Exact arithmetic

**C1. A state reader preserves the remaining bytes.** Proposition. R,L,E. [Source](../audit/research/categorical-state-token/README.md)

The formal state reader consumes exactly the valid token and preserves its suffix. Acceptance of that prefix does not validate the rest of the file.

**C2. A count table and its exact bytes.** Proposition. R,L,E. [Source](../audit/research/categorical-whole-count-input/README.md)

This reader requires the complete canonical ordered count table. A valid state token cannot by itself rule out duplicate keys, trailing bytes or an invalid total.

**C3. Sharp byte limits for a fixed number of occupied rows.** Proposition. R,E. [Source](../audit/research/categorical-whole-count-input/README.md)

The extremal lengths use the specified token alphabet and at most 1,024 occupied rows. Reapply the overall byte limit after the length calculation. The C2 decoder proof alone does not establish sharpness.

**C4. Exact event counts on the decoded table.** Proposition. R,L,E. [Source](../audit/research/categorical-counted-events/README.md)

The formal model links counts to decoded input, event and query. Positivity follows at an occupied query. An absent key or target can invalidate a logarithm even if the file parses.

---

## C5–C8. Exact arithmetic

**C5. Exact products and real information means from a decoded count table.** Theorem. R,L,E. [Source](../audit/research/categorical-decoded-inversion/README.md)

The checked real means come from positive rational products in the formal three-source reader. Compare the 108 coordinates in their declared order. The code used on an office table is a separate implementation.

**C6. Largest scaled logarithm remainder.** Proposition. R,L. [Source](../audit/formal/sxpid3-count-intervals/Peak.lean)

Let $`b`$ count binary precision steps from zero and let $`x`$ be the series argument in $`[0,1/3]`$. The [earlier series attempts](../audit/formal/real-log-odd-tail/README.md) remain separate. The later proof gives a unique maximum $`\ln 2-2/3`$ at $`b=0`$, $`x=1/3`$ over the whole family. The actual precision schedule starts above zero. Integer rounding is a separate step.

**C7. Width on the admitted product range.** Proposition. R. [Source](../audit/research/signed-log-certificate-enclosure/EXPOSITION.md)

The product range limits the exponent used in range reduction. This is a premise on the admitted factors. An arbitrary rational need not obey it.

**C8. Exact width for independent scalar inputs.** Proposition. R. [Source](../audit/research/signed-log-certificate-enclosure/EXPOSITION.md)

The sharp width permits scalar inputs to vary independently. Count-derived inputs have arithmetic constraints. A scalar extremizer need not be a feasible table.

---

## C9–C12. Exact arithmetic

**C9. Sharp interval width for finite count tables.** Theorem. R. [Source](../audit/research/signed-log-certificate-enclosure/EXPOSITION.md)

Check the admissible count construction and scheduled precisions for the claimed width. The enclosure proof is distinct from attainment by an input.

**C10. One grid unit suffices on each side.** Corollary. R. [Source](../audit/research/signed-log-certificate-enclosure/EXPOSITION.md)

The unit is a step on the specified output grid. Compare each endpoint to the exact scaled value under the stated interval assumptions. A one-sided guarantee need not give correct rounding.

**C11. Exact sign reduction.** Theorem. R,L. [Source](../audit/formal/lean-exact-log-product/PidExactLogProduct.lean)

Compare the exact product with one. Monotonicity transfers this sign to its logarithm divided by a positive count. An approximation to the logarithm is unnecessary.

**C12. A cancellation-free relative enclosure.** Theorem. R. [Source](../audit/research/signed-log-certificate-enclosure/EXPOSITION.md)

The relative calculation uses a positive count and positive numerator and denominator. Equal integers give exact zero. A bound on absolute error alone cannot replace this step.

---

## D1–D4. Sampling error

**D1. Deterministic plug-in convergence.** Theorem. P,R. [Source](../FINITE_ALPHABET_PLUGIN_CONVERGENCE.md)

The finite-sum limit assumes appropriate convergence of cell probabilities and positivity at the limiting logarithms. A deterministic Lean limit does not give sampling assumptions.

**D2. Which sampling models deliver the premises.** Corollary. P,R,X. [Source](../FINITE_ALPHABET_PLUGIN_CONVERGENCE.md)

Check what the stated stochastic assumptions imply about frequencies. Marginal equality alone cannot supply almost-sure convergence. Retain the counterexample.

**D3. Local moduli on a common support.** Theorem. R. [Source](../SUPPORT_CHANGE_TOLERANT_AVERAGED_SXPID_CONTINUITY.md)

The common-support estimate needs lower bounds on positive arguments. A disappearing cell can defeat a single Lipschitz constant. The finite-alphabet register contains ingredients.

**D4. Residual-plus-load bound.** Theorem. R. [Source](../SUPPORT_CHANGE_TOLERANT_AVERAGED_SXPID_CONTINUITY.md)

Separate unmatched mass from contributions of common rows. Bound both before adding. This gives a deterministic error for two laws, with no coverage probability.

---

## D5–D8. Sampling error

**D5. Unions of equivalence classes.** Corollary. R. [Source](../SUPPORT_CHANGE_TOLERANT_AVERAGED_SXPID_CONTINUITY.md)

The same fixed equivalence relations act on both laws. Use the corrected common-mass estimate, then include the residual. A pointwise expansion at a zero mass would fail.

**D6. Averaged atom bounds.** Theorem. R. [Source](../SUPPORT_CHANGE_TOLERANT_AVERAGED_SXPID_CONTINUITY.md)

Apply the event bounds to averaged components and the signed inversion. Check the sum of absolute coefficients. A large bound can be valid while leaving the sign unsettled.

**D7. DC-1: concentration under an independence grouping.** Theorem. P,R. [Source](../DEPENDENCY_COLORED_SXPID_CONCENTRATION.md)

DC-1 is the identifier of this concentration bound. For the common-law bound fix the groups before sampling. The complete rows have the same distribution. They must be mutually independent within each group. Dependence across groups is allowed. A label in a file cannot prove independence.

**D8. Overlapping windows invalidate the independent-row bound.** Proposition. X,B. [Source](../DEPENDENCY_COLORED_SXPID_CONCENTRATION.md)

Overlapping windows can share an observation. One finite counterexample defeats the unrestricted independent-row guarantee. It does not invalidate every model with temporal dependence.

---

## E1–E4. A third source

**E1. Five positions.** Proposition. R,E. [Source](../audit/research/categorical-third-source-budget-sharpness/EXPOSITION.md)

The pair down-set contains the node for the first two readings together and all nodes below it. The five other nodes require the third reading in every group. These positions need not have positive contributions.

**E2. The budget of a third source.** Theorem. R,E. [Source](../audit/research/categorical-third-source-budget-sharpness/README.md)

Sum the five local components separately before subtracting. A small net conditional information can hide cancellation. The bound controls a sum of absolute contributions and depends on both component totals.

**E3. A determined source has zero atoms outside the pair downset.** Corollary. R,E. [Source](../audit/research/categorical-third-source-budget-sharpness/README.md)

A supported deterministic function of the pair leaves no component outside the pair down-set. A zero signed gain alone is weaker. Check support before calling the third input redundant.

**E4. Equality and the smallest positive gap.** Theorem. R,E. [Source](../audit/research/categorical-third-source-budget-sharpness/README.md)

The unused part of the upper bound depends on overlap of the two components at each node. A smallest positive gap needs the stated count restriction. Do not extrapolate it to all real probability laws.

---

## E5–E7. A third source

**E5. Cancellation when the target copies a source.** Proposition. R,E. [Source](../audit/research/categorical-third-source-budget-sharpness/README.md)

The second input is constant and the target copies the first. The explicit cancellation pattern needs this construction. The general target-copy identity G8 does not establish it.

**E6. The upper bound is sharp across alphabets.** Proposition. R,E. [Source](../audit/research/categorical-third-source-budget-sharpness/README.md)

The sequence of larger alphabets tests the best uniform bound. A limiting example need not attain equality at a prescribed finite alphabet size.

**E7. Near redundancy.** Corollary. R,E. [Source](../audit/research/categorical-third-source-budget-sharpness/README.md)

A stated decoder and a finite alphabet give an error bound on conditional entropy. Carry the remaining terms into the component budget. A low observed error alone gives no population guarantee.

---

## E8–E10. A third source

**E8. Atoms for three nested categorical readings.** Theorem. R. [Source](../audit/research/nested-categorical-sources/EXPOSITION.md)

The partitions must be nested on the stated support. The integer incidence and event checks are ingredients. A numerical correlation cannot replace exact nesting.

**E9. Least positive informative difference on a count table.** Proposition. R. [Source](../audit/research/nested-categorical-sources/EXPOSITION.md)

The gap counts repeated observations separately. A failure of the fine label to determine the coarse one has an integer cost. Arbitrary real weights would change the minimum.

**E10. Sharp limits for a specified number of fine categories.** Proposition. R. [Source](../audit/research/nested-categorical-sources/EXPOSITION.md)

Fix both the number of unit rows and the number of occupied fine categories. Check feasibility of a nonfunctional pair before applying the extremal construction.

---

## F1–F4. Grouping and changes of labels

**F1. After replacement at most one atom can be nonzero.** Lemma. R. [Source](../audit/research/source-coupling-compression/EXPOSITION.md)

Replace all specified inputs by constants and retain one source. Only its node can carry a nonzero atom. It need not carry one. The operation differs from grouping intact tuples.

**F2. The largest change is the entropy of the replaced inputs.** Theorem. P,R,E. [Source](../audit/research/source-coupling-compression/EXPOSITION.md)

The entropy cost refers to the replaced inputs jointly. Use the same target under both laws. A per-coordinate maximum does not bound the sum by the same number.

**F3. Total change of the signed atoms.** Theorem. P,R,E. [Source](../audit/research/source-coupling-compression/EXPOSITION.md)

Sum absolute changes of the signed atoms after subtraction. Compare the entropy upper bound with a direct calculation on the full law. The best constant remains a separate question.

**F4. An OR bound for two bits.** Lemma. R. [Source](../output/BINARY_SXPID_ALLOCATION_BOUND_2026_10_13.md)

OR allows either match or both. The union of the two bit matches determines the pooled report. An estimate for this one term needs the remaining terms before it bounds the total change.

---

## F5–F8. Grouping and changes of labels

**F5. Two binary sources.** Proposition. P,R. [Source](../output/BINARY_SXPID_ALLOCATION_BOUND_2026_10_13.md)

The two sources are binary. The target alphabet can vary. The reported bounds leave the sharp universal coefficient open. Read the alternatives alongside the retained estimate.

**F6. What the information changes fix.** Lemma. R. [Source](../audit/research/source-coupling-compression/EXPOSITION.md)

Each source subset gives a linear equation for signed atom changes. The two-source formal bridge and algebraic checks cover ingredients. In general these equations do not identify a unique vector.

**F7. The best lower bound from the information changes.** Proposition. R,E. [Source](../audit/research/source-coupling-compression/EXPOSITION.md)

The optimal lower bound uses all real vectors obeying F6. The constructive step uses a chain of level sets. Solver checks of selected cuts cannot prove every optimizer is realized by a probability distribution.

**F8. A bound from the recoding alone.** Proposition. R. [Source](../audit/research/source-coupling-compression/EXPOSITION.md)

Use the declared recoding and each subset weight. The sum of weighted changes is an upper bound. An equality-of-events check does not justify a lossy recoding.

---

## F9–F11. Grouping and changes of labels

**F9. Least signed atom change for a fixed measured marginal.** Proposition. R,E. [Source](../audit/research/signed-motion-marginal-envelopes/README.md)

Hold the measured marginal fixed and vary only the allowed completions. A minimum over that class is different from the loss measured on one recording.

**F10. Both grouping inequalities can fail.** Proposition. R,X. [Source](../audit/research/sensor-decisions/README.md)

The counterexamples concern two grouping inequalities for signed categorical atoms. Check the precise source version and both signs. A counterexample to an inequality does not refute the grouping identity.

**F11. Grouping bounds for signed atoms.** Theorem. R. [Source](../audit/research/sensor-decisions/README.md)

Keep every reading in each block and use a positive normalization. Account for negative weights when comparing sums. The argument does not apply to a block average or coarser bins.

---

## G1–G4. Prediction and matching

**G1. Sharp bounds for a symmetric response.** Theorem. R,T,L,E. [Source](../audit/research/symmetric-response/README.md)

The analytical Lean comparison covers the specified interior interval. The reduction from the symmetric response law, endpoint arguments and decision example require their own checks. Compare each PID using its own definition.

**G2. Sharp bound on disagreement after relabelling.** Theorem. R,B,L,E. [Source](../audit/research/partition-agreement/README.md)

The proof uses the sum of two mean informative unique contributions for finite labels. It bounds disagreement after a one-to-one partial matching. It cannot certify the prescribed names. Read the four-observation limit and the recorded tests separately.

**G3. Log-score decomposition.** Theorem. P,R,L. [Source](../audit/research/statement-proofs/README.md)

Separate log loss into conditional entropy and a nonnegative discrepancy. Check the forecast wherever a target has positive probability. The formal relative-entropy result does not train a calibrated predictor.

**G4. Information equals Bayes-risk reduction.** Theorem. P,R,L. [Source](../audit/research/statement-proofs/README.md)

Under log loss and unrestricted conditional probabilities, the ideal risk reduction is mutual information. The statement changes if an instrument restricts the allowed forecasts.

---

## G5–G8. Prediction and matching

**G5. Same synergy, different conditional information.** Proposition. R. [Source](../audit/formal/lean-mgw-fixed-world/PUBLICATION.md)

The fixed-law examples have equal synergy and different conditional information. The formal calculation verifies particular examples although this title has no L label. It cannot rank fitted predictors.

**G6. An independent label.** Theorem. R,E. [Source](../audit/research/independent-label-shared-exclusions/README.md)

An independently generated label can affect the exclusion event. Check independence of the variables actually required in the construction. An arbitrary identifier does not meet it by definition.

**G7. Bounds for an independent label of any size.** Corollary. R,E. [Source](../audit/research/independent-label-shared-exclusions/README.md)

The bound varies the independent label alphabet under the given law. A label selected using the target or fitted from the same observation needs a new argument.

**G8. Target-copy identity and bounds.** Theorem. R. [Source](../audit/formal/lean-mgw-target-copy/PUBLICATION.md)

The target copies the named input. The formal identities and bounds need the relevant positive probabilities. This special law does not model a noisy target.

---

## G9–G12. Prediction and matching

**G9. Ideal gain is conditional information.** Proposition. P,L. [Source](../audit/research/statement-proofs/README.md)

The formal steps include a deterministic extra observation and the conditional gain. The optimal action has access to the stated information. An experiment with a fixed fitted forecast need not show this gain.

**G10. Sign of the mean gain for a fixed family.** Theorem. R. [Source](../audit/research/sensor-decisions/README.md)

Fix the groups before scoring. Deleting any one input must leave all remaining inputs together independent of the target. The signed count of covers classifies the mean log gain over the prior. It does not rank fitted predictors.

**G11. Cost of using the reported probability.** Proposition. R. [Source](../audit/research/sensor-decisions/README.md)

A stored report can identify an input pair even if its numerical probability is a poor forecast. Compare literal use with the best lookup given that report. A lookup needs its own calibration data for future use.

**G12. Saving with imperfect readings and storage.** Proposition. R,X. [Source](../audit/research/sensor-decisions/README.md)

Check the set of allowable decisions, the cost of each error, precision, ties and the allowed readings. Extra precision can alter the action when the device applies a fixed threshold.

---

## G13–G15. Prediction and matching

**G13. Matching local information and different costs.** Proposition. R,X. [Source](../audit/research/sensor-decisions/README.md)

The two examples match on the specified information summaries when the target name is withheld. Their decision costs differ. A full labelled table resolves the question by ordinary counting.

**G14. A smaller disagreement bound can select a rule with more errors.** Proposition. R,X,L,E. [Source](../audit/research/spiking-readout/RESULTS.md)

G2 bounds errors after the best change of names. On ten constructed observations, constant labels give a limit of four and four errors. Distinct labels give a limit of five but only three errors. Lean checks the integer products, assignments and two classes of settings. Interpreting the products as logarithmic scores uses the written proof. On the simulated training data, minimizing the bound and minimizing the error count select the same setting.

**G15. Error prices, averaging and advance knowledge can reverse a choice.** Proposition. R,X,L,E. [Source](../audit/research/spiking-readout/RESULTS.md)

Compare three fixed rules on the same recorded inputs to a simulated teacher. For the stated prices, adding costs favors the small rule. Giving each condition equal weight favors a lookup. Knowing in advance whether a sensor will fail also changes the choice. Lean checks cost inequalities and examples. The prices and the recorded counts are inputs. They do not measure physical harm.

---

## H1–H4. Finite sequences

**H1. Join-coefficient identity.** Theorem. R. [Source](../audit/research/finite-prefix-mgw-gradient/EXPOSITION.md)

The coefficient identity concerns intersections indexed by joins. Keep all signs and the finite alphabet. It is not a claim that arbitrary events are independent.

**H2. Exact expectations.** Theorem. R. [Source](../audit/research/finite-prefix-mgw-gradient/EXPOSITION.md)

Compute the expectation of the specified finite sequence under the stated draws. Reuse of a row in dependent windows may change it. The finite-word proof does not qualify every simulator.

**H3. The mean converges to the atom.** Theorem. R. [Source](../audit/research/finite-prefix-mgw-gradient/EXPOSITION.md)

Passage to the categorical mean requires a limit in prefix length. Check the treatment of zero masses before taking it. This result is about expectations.

**H4. Finite-horizon bias bounds.** Theorem. R. [Source](../audit/research/finite-prefix-mgw-gradient/EXPOSITION.md)

The remainder controls finite-horizon bias under the given probabilities. A small bias cannot guarantee small scatter in a single realization. Formal bias inequalities do not calibrate resampling.

---

## H5–H7. Finite sequences

**H5. Derivative bias, score identity and second moment.** Theorem. R. [Source](../audit/research/finite-prefix-mgw-gradient/EXPOSITION.md)

The score calculation requires the stated differentiability and support assumptions. Bias and second moment have different bounds. A finite score identity is not a proof of learning or recall.

**H6. Complete-key cancellation.** Proposition. R. [Source](../audit/formal/lean-stopped-prefix-probability/EXPOSITION.md)

A previous complete match can cancel a later term in the declared finite expression. Keep the order and stopping event. The formal calculation does not allow arbitrary data-dependent truncation.

**H7. Finite first-hit distribution.** Proposition. R. [Source](../audit/formal/lean-stopped-prefix-probability/EXPOSITION.md)

Use independent rows and count the preceding misses. The endpoint with zero event probability gives no finite hit. Finite first-hit probabilities do not by themselves prove a general stopped estimator unbiased.

---

## I1–I3. Continuous measurements

**I1. A small-ball limit on hyperbolic space.** Proposition. R. [Source](../MATHEMATICAL_FOUNDATIONS_2026_11.md)

Both sources have the specified equal dimension and hyperbolic volume convention. Check local density regularity and the relative radii. This is a population limit. Changing the metric of an estimator alone supplies no transfer theorem.

**I2. An angular three-source top atom.** Proposition. R. [Source](../audit/research/angular-four-moment-radius/EXPOSITION.md)

The continuous functional uses the prescribed density and common source scale. Check the measure and top-atom convention. No nearest-neighbour estimation or mixed support is involved.

**I3. Two bounds on the range of the four-moment calculation.** Proposition. R. [Source](../audit/research/angular-four-moment-radius/EXPOSITION.md)

The sufficient and failing ranges refer to four even moments of this family. Distinguish an interval for a threshold from the proof of its exact characterization in I5.

---

## I4–I6. Continuous measurements

**I4. Worst direction at every order.** Proposition. R. [Source](../audit/research/angular-truncation-extremum/EXPOSITION.md)

Fix the order and the sum of absolute amplitudes strictly between zero and one. The extremal direction is a property of the specified relative error. A finite angular grid cannot prove extremality.

**I5. Sharp four-moment limit.** Proposition. R. [Source](../audit/research/angular-truncation-extremum/EXPOSITION.md)

The stated tolerance is one part per million at order four. A unique threshold can be defined implicitly. Its numerical enclosure and the analytical existence argument have different checks.

**I6. Population error up to unit amplitude.** Proposition. R. [Source](../audit/research/angular-unit-boundary/EXPOSITION.md)

Extend the population argument to amplitude one. A density can vanish there. Treat zero times its logarithm by continuity. The zero-amplitude relative error remains excluded.

---

## I7–I9. Continuous measurements

**I7. Least order for one part per million.** Proposition. R. [Source](../audit/research/angular-unit-boundary/EXPOSITION.md)

A minimum order needs both sufficiency and failure one order below. Use the specified strict tolerance over the full allowed amplitude range. Agreement of two quadrature grids is insufficient.

**I8. Strict increase along each direction.** Proposition. R. [Source](../audit/research/angular-ray-monotonicity/EXPOSITION.md)

Hold a nonzero direction fixed. The strict comparison is in the positive radial parameter. It does not give a comparison of arbitrary directions or an estimator error guarantee.

**I9. Attainable neighbour counts.** Theorem. R. [Source](../audit/research/strict-neighbour-count-geometry/README.md)

The formal integer feasibility step concerns attainable pairs of counts. The geometric construction, strict inequalities, dimensional assumptions and tie policy require separate checks. No bias bound follows.

---

## J1–J4. Sensor faults and availability

**J1. MGW events are fault-consistency sets.** Theorem. R,L. [Source](../audit/research/fault-tolerant-shared-exclusions/EXPOSITION.md)

MGW denotes Makkeh, Gutknecht and Wibral. A clean state is compatible with a report exactly when its disagreement set avoids one of the specified surviving groups. An actual failed field may still show its original value.

**J2. Threshold antichains give Hamming balls.** Corollary. R,L. [Source](../audit/research/fault-tolerant-shared-exclusions/EXPOSITION.md)

Requiring a surviving group of the given size gives a ball of at most the allowed number of differences. Selecting exactly that many fields and forcing each to change gives a shell instead.

**J3. Information value and its cost.** Proposition. R,L. [Source](../audit/research/fault-tolerant-shared-exclusions/EXPOSITION.md)

On the clean supported law the signed cumulative term equals a mean log-score gain. The cost uses the complementary atoms. A fitted, smoothed forecast under faults has a different loss.

**J4. Validity under tolerated faults.** Theorem. R,L. [Source](../audit/research/fault-tolerant-shared-exclusions/EXPOSITION.md)

The formal probability inequality uses a supported true state and label under the same law, with an allowed report. It prevents zero probability for the truth. It cannot certify minimax optimality.

---

## J5–J8. Sensor faults and availability

**J5. Availability-weighted gain.** Proposition. R,L. [Source](../audit/research/statement-proofs/README.md)

The expected gain uses the distribution of the observed availability mask. The independence assumption concerns the entire mask and data. The formula using products of delivery rates assumes mutually independent deliveries.

**J6. When intersections of surviving fields determine the target.** Theorem. R,L. [Source](../audit/research/wrist-command/RESULTS.md)

Mark the fields that remain exact for each possible fault. Allow arbitrary changes elsewhere, including no change. Recovery under a hidden fault is possible exactly when, for each pair of faults, agreement on their common exact fields forces the same target. Include each fault paired with itself. Lean proves this equivalence. Requiring a recorded donor can remove a conflict.

**J7. Minimum extra labels for recovering a requested acceleration.** Proposition. R,L,E. [Source](../audit/research/wrist-command/RESULTS.md)

Allow one of four groups to change. On the 186 possible input pairs the minimum is 31 labels. On the wider 561 pairs the minimum is 52 if the writer sees only the command and 51 if it sees both inputs. Lean checks the constructions and lower bounds. The earlier 52-label design is credited in the study. Which inputs occur depends on the simulator and the declared plans.

**J8. Which command reports can be resolved without an extra label.** Proposition. R,L,E. [Source](../audit/research/wrist-command/RESULTS.md)

List all possible clean inputs. Keep the command if exactly one value can explain the report. With the four allowed groups this needs two tests. Lean proves the list rule. Python checks the full received domain for two supports. Among the same 623,271 possible reports, 6,000 are ambiguous on the smaller support and 23,255 on the wider one. These counts give no fault probabilities.

---

[Previous · Can we trust the sign of a very small value?](precision.md) · [Guide](../MATHEMATICAL_RESULTS_GUIDE_CURRENT.md) · [PDF pp. 209–237](../output/pdf/mathematical-results-guide-current.pdf) · [Next · What happens when an input stops varying?](binary.md)
