# Which part of each result was checked?

**Sepehr Mahmoudian · December 2026** · [Software citation](../../../CITATION.cff)

A reader can check an argument without having to trust the title.
Start with the decision. For example, G2 can bound how often two sets
of labels must disagree after the best change of names. A reader who
must keep the names needs a different calculation. The examples below
identify such changes of question. Use the [results guide](../../../MATHEMATICAL_RESULTS_GUIDE_CURRENT.md)
for worked calculations, the [opening guide](../../../README.md#ten-mathematical-results-and-the-decisions-they-support)
for the ten longer introductions and the [research map](README.md)
for the counting rule.

The 103 headings correspond one to one to the [topic register](topics.json).
A heading records a selected mathematical statement. It does not assert
that the project first discovered it. The letters have the same meaning
as in the [research map](README.md). P marks prior work, R a derivation
in this project, X a counterexample, B a bounded check, E execution, O an
open obligation and T the supplementary symmetric-response derivation.
The labels can overlap.

**How to read L.** In 37 entries a formal check supports a specified part.
Inspect the actual hypotheses, definitions, proof terms and import
assumptions. No entry claims that a tool verified every sentence, source
attribution, rounding operation and application. A blank in that category
does not rule out a related formal calculation. The 79 [direct applications](USES.md)
connect specific declarations to 23 headings. For G14, G15 and J6 to J8,
[the decision proofs](decisions/REPLAY.md) identify each additional check and
its limits. In G14 the two rules are fitted by minimizing either the limit
in G2 or the actual number of errors. The experiment selects the same
weights. The constructed example separates the two choices.
The [finite-alphabet register](LEAN.md)
serves another purpose. It counts definitions and proof steps. The
[dependency graph](../../formal/sxpid3-count-intervals/DEPENDENCIES.md)
does the same for selected count and interval steps.
Do not add those inventories to the number of headings.

For categorical partial information decomposition (PID), [Makkeh, Gutknecht and Wibral](https://arxiv.org/abs/2002.03356v5)
use a union of events in which all readings in at least one group match.
Count an overlapping row once. The informative and misinformative parts
are nonnegative. Subtract the second from the first to get the signed
result. A node is a collection of groups, with none containing another.
This is an antichain. A cumulative value at a node includes the atoms
below it. An atom is the remainder after removing the lower contributions.
The down-set includes the node and every node below it. The next steps
do not identify this finite calculation with the continuous [functional
and estimator of Ehrlich and colleagues](https://doi.org/10.1103/PhysRevE.110.014115).

**Which steps does the proof actually cover?** In A13, the
[proof of strict containment](../component-bounds/Nested.lean#L59)
checks both endpoints for a positive component with two or more
widths. The older summary of the weak bounds omitted this step.
In C5 the [file-specific sign rule](../../formal/sxpid3-decoded-real-means/CoordinateProof.lean#L117)
compares a positive product with one. C11 gives the general argument.
A separate count of the office and room tables uses that argument.
It does not run the formal file reader. The [map of uses](DEPENDENCIES.md)
distinguishes steps in a proof from applications and comparisons.

**Other checks.** See the [earlier derivations](../statement-proofs/README.md)
and [component bounds](../component-bounds/README.md) for what the solver
inputs, altered examples and proof replays test. The logic solvers check
the specified formulas. A finite test or an incorrect application rejected
by Lean cannot prove an unencoded implication. Read each remaining limit
below as an obligation for anyone who needs the stronger conclusion.

## A. Events and contributions

### A1

**Gibbs inequality.** Lemma. P,L. [Argument and scope](../statement-proofs/README.md) · [Direct Lean uses](USES.md#a1-gibbs-inequality)

This earlier result compares two distributions on a finite alphabet. Both must sum to one. Skip terms with zero weight. For a finite value, the reference must give positive probability to every outcome with positive weight under the first distribution.

### A2

**What holds for every finite distribution.** Proposition. P,R,L. [Argument and scope](../statement-proofs/README.md) · [Direct Lean uses](USES.md#a2-what-holds-for-every-finite-distribution)

The formal steps include local component signs, subtraction, reconstruction and renaming. These are separate identities. Inspect the event and the support of the logarithms before combining them. A signed contribution may be negative.

### A3

**Target chain rule.** Proposition. P,L. [Argument and scope](../statement-proofs/README.md) · [Direct Lean uses](USES.md#a3-target-chain-rule)

Apply the logarithm law on a supported observation and then average. The second term uses the conditional law. This does not justify splitting sources in the same way.

### A4

**Order reverses implication.** Theorem. P,R,L. [Argument and scope](../statement-proofs/README.md) · [Direct Lean uses](USES.md#a4-order-reverses-implication)

The order on collections reverses implication of their match events. Test all possible agreement patterns. Inclusion on one small recorded support is a weaker condition.

### A5

**Antisymmetry on antichains.** Lemma. R,L. [Argument and scope](../statement-proofs/README.md) · [Direct Lean uses](USES.md#a5-antisymmetry-on-antichains)

Each collection must be an antichain. Without that condition a redundant branch can leave the event unchanged and break recovery of the original collection.

### A6

**Events shrink up the lattice.** Proposition. R,L. [Argument and scope](../statement-proofs/README.md) · [Direct Lean uses](USES.md#a6-events-shrink-up-the-lattice)

The set inclusion holds for the stated order. Strict reduction of probability needs mass on the difference. A pair of equal probabilities need not identify the events.

### A7

**Recovering the order from events.** Theorem. R,L. [Argument and scope](../statement-proofs/README.md) · [Direct Lean uses](USES.md#a7-recovering-the-order-from-events)

Pattern witnesses give the converse on a sufficiently rich domain. A variable with only one possible state can remove a needed witness. See also B1 and B2 for test data.

### A8

**Source-marginal factorisation.** Proposition. P,R,L. [Argument and scope](../statement-proofs/README.md) · [Direct Lean uses](USES.md#a8-source-marginal-factorisation)

Group observations by their source tuple. The informative part depends on these source frequencies alone. The target still enters the other component and the signed result. This is the premise behind G2.

### A9

**Localised inverse and box integral.** Theorem. P,R,L,E. [Argument and scope](../component-bounds/README.md) · [Direct Lean uses](USES.md#a9-localised-inverse-and-box-integral)

Local inversion leaves an alternating sum indexed by maximal failing patterns. Positive covered mass gives a regular integrand. Check the occurrence of each width, including repeated values. This result is for finite labels.

### A10

**Positive misinformative atoms require positive informative atoms.** Corollary. R,L. [Argument and scope](../component-bounds/README.md) · [Direct Lean uses](USES.md#a10-positive-misinformative-atoms-require-positive-informative-atoms)

For a supported query a positive misinformative atom requires a positive informative one. Check the inclusion of patterns after conditioning. The converse fails if conditioning removes a required pattern.

### A11

**Elementary bounds.** Corollary. R,L. [Argument and scope](../component-bounds/README.md) · [Direct Lean uses](USES.md#a11-elementary-bounds)

Bounds apply to each nonnegative component separately. For a signed difference subtract the opposite endpoints. Shared support alone cannot settle a near cancellation.

### A12

**Choosing the upper endpoint.** Theorem. R,L,E. [Argument and scope](../component-bounds/README.md) · [Direct Lean uses](USES.md#a12-choosing-the-upper-endpoint)

Compare upper estimates under the specified width and order conditions. A higher order need not reduce the error. This proves an endpoint rule for the supplied estimates, with no speed claim.

### A13

**Tighter bounds from two moments.** Theorem. R,L,E. [Argument and scope](../component-bounds/README.md) · [Direct Lean uses](USES.md#a13-tighter-bounds-from-two-moments)

Use the actual widths and the second and fourth moments. The formal proof checks the weak bounds. The written strict improvement needs at least two widths and all must be positive. With a zero width use zero before dividing.

### A14

**Exact ratios for up to three widths.** Proposition. R,L,E. [Argument and scope](../component-bounds/README.md) · [Direct Lean uses](USES.md#a14-exact-ratios-for-up-to-three-widths)

The rational logarithm argument can be recovered for one, two or three positive widths. Count widths, not sources. Recovery of the argument does not give a representable floating logarithm.

### A15

**Relative error after range reduction.** Corollary. R,L,E. [Argument and scope](../component-bounds/README.md) · [Direct Lean uses](USES.md#a15-relative-error-after-range-reduction)

Bound the series after dividing the argument by a power of two. Treat exact zero separately. A relative error for a positive component cannot be reused for a nearly cancelling signed difference.

## B. Tests of the rules

### B1

**Testing all three-source rule comparisons on one table.** Proposition. R,L,E. [Argument and scope](../categorical-count-order/README.md)

The single nine-row example tests the registered three-source rules and their order. The formal part checks finite comparisons in its own encoding. It does not qualify every file parser.

### B2

**Least size of a joint-count test for source rules.** Theorem. R,E. [Argument and scope](../categorical-agreement-and-test-size/README.md)

The minimum concerns a fixed source query, the specified joint counts and sources with at least two states. A complete formal link from the general minimum to every generated test remains open.

### B3

**Signed information compared at every target.** Corollary. R,E. [Argument and scope](../categorical-agreement-and-test-size/README.md)

Compare signed information for a fixed source query across every positive target label. Joint-count order alone need not determine the comparison after normalization. Check zero intersections before taking logs.

### B4

**Replacing target labels in the nine-row distribution.** Proposition. R,E. [Argument and scope](../categorical-target-replacement/README.md)

The population calculation replaces each target with the same probability and uses the prescribed fresh distribution. A realized nine-row sample need not retain the population comparison.

### B5

**Two sampling designs for the nine-row rule test.** Proposition. R,E. [Argument and scope](../categorical-target-replacement/README.md)

Keeping the source rows and replacing only targets differs from drawing whole new rows. The two designs give different probabilities of seeing a witness. State which design was used.

### B6

**Least number of independent product distributions for comparing source rules.** Proposition. R,E. [Argument and scope](../independent-categorical-order/README.md)

This minimum counts product distributions tested together at one binary query. Independence is a premise on the input law. The minimum does not count observations in a table.

### B7

**Independence detected at one source query.** Proposition. R,E. [Argument and scope](../independent-categorical-order/README.md)

Independence here concerns the agreement pattern and the target. Equality is needed for all the specified match events and target outcomes. One matched marginal is insufficient.

### B8

**Least number of observations with independent source coordinates.** Proposition. R,E. [Argument and scope](../independent-categorical-order/README.md)

Check the allowed target alphabet before counting occupied keys and unit observations. Source independence differs from mutual independence of sources and target in B6.

## C. Exact arithmetic

### C1

**A state reader preserves the remaining bytes.** Proposition. R,L,E. [Argument and scope](../categorical-state-token/README.md)

The formal state reader consumes exactly the valid token and preserves its suffix. Acceptance of that prefix does not validate the rest of the file.

### C2

**A count table and its exact bytes.** Proposition. R,L,E. [Argument and scope](../categorical-whole-count-input/README.md)

This reader requires the complete canonical ordered count table. A valid state token cannot by itself rule out duplicate keys, trailing bytes or an invalid total.

### C3

**Sharp byte limits for a fixed number of occupied rows.** Proposition. R,E. [Argument and scope](../categorical-whole-count-input/README.md)

The extremal lengths use the specified token alphabet and at most 1,024 occupied rows. Reapply the overall byte limit after the length calculation. The C2 decoder proof alone does not establish sharpness.

### C4

**Exact event counts on the decoded table.** Proposition. R,L,E. [Argument and scope](../categorical-counted-events/README.md)

The formal model links counts to decoded input, event and query. Positivity follows at an occupied query. An absent key or target can invalidate a logarithm even if the file parses.

### C5

**Exact products and real information means from a decoded count table.** Theorem. R,L,E. [Argument and scope](../categorical-decoded-inversion/README.md)

The checked real means come from positive rational products in the formal three-source reader. Compare the 108 coordinates in their declared order. The code used on an office table is a separate implementation.

### C6

**Largest scaled logarithm remainder.** Proposition. R,L. [Argument and scope](../../formal/sxpid3-count-intervals/Peak.lean)

The [earlier series attempts](../../formal/real-log-odd-tail/README.md) remain separate. The later proof gives a unique maximum $\ln 2-2/3$ at $b=0$, $x=1/3$ over the whole family. The actual precision schedule starts above zero. Integer rounding is a separate step.

### C7

**Width on the admitted product range.** Proposition. R. [Argument and scope](../signed-log-certificate-enclosure/EXPOSITION.md)

The product range limits the exponent used in range reduction. This is a premise on the admitted factors. An arbitrary rational need not obey it.

### C8

**Exact width for independent scalar inputs.** Proposition. R. [Argument and scope](../signed-log-certificate-enclosure/EXPOSITION.md)

The sharp width permits scalar inputs to vary independently. Count-derived inputs have arithmetic constraints. A scalar extremizer need not be a feasible table.

### C9

**Sharp interval width for finite count tables.** Theorem. R. [Argument and scope](../signed-log-certificate-enclosure/EXPOSITION.md)

Check the admissible count construction and scheduled precisions for the claimed width. The enclosure proof is distinct from attainment by an input.

### C10

**One grid unit suffices on each side.** Corollary. R. [Argument and scope](../signed-log-certificate-enclosure/EXPOSITION.md)

The unit is a step on the specified output grid. Compare each endpoint to the exact scaled value under the stated interval assumptions. A one-sided guarantee need not give correct rounding.

### C11

**Exact sign reduction.** Theorem. R,L. [Argument and scope](../../formal/lean-exact-log-product/PidExactLogProduct.lean)

Compare the exact product with one. Monotonicity transfers this sign to its logarithm divided by a positive count. An approximation to the logarithm is unnecessary.

### C12

**A cancellation-free relative enclosure.** Theorem. R. [Argument and scope](../signed-log-certificate-enclosure/EXPOSITION.md)

The relative calculation uses a positive count and positive numerator and denominator. Equal integers give exact zero. A bound on absolute error alone cannot replace this step.

## D. Sampling error

### D1

**Deterministic plug-in convergence.** Theorem. P,R. [Argument and scope](../../../FINITE_ALPHABET_PLUGIN_CONVERGENCE.md)

The finite-sum limit assumes appropriate convergence of cell probabilities and positivity at the limiting logarithms. A deterministic Lean limit does not give sampling assumptions.

### D2

**Which sampling models deliver the premises.** Corollary. P,R,X. [Argument and scope](../../../FINITE_ALPHABET_PLUGIN_CONVERGENCE.md)

Check what the stated stochastic assumptions imply about frequencies. Marginal equality alone cannot supply almost-sure convergence. Retain the counterexample.

### D3

**Local moduli on a common support.** Theorem. R. [Argument and scope](../../../SUPPORT_CHANGE_TOLERANT_AVERAGED_SXPID_CONTINUITY.md)

The common-support estimate needs lower bounds on positive arguments. A disappearing cell can defeat a single Lipschitz constant. The finite-alphabet register contains ingredients.

### D4

**Residual-plus-load bound.** Theorem. R. [Argument and scope](../../../SUPPORT_CHANGE_TOLERANT_AVERAGED_SXPID_CONTINUITY.md)

Separate unmatched mass from contributions of common rows. Bound both before adding. This gives a deterministic error for two laws, with no coverage probability.

### D5

**Unions of equivalence classes.** Corollary. R. [Argument and scope](../../../SUPPORT_CHANGE_TOLERANT_AVERAGED_SXPID_CONTINUITY.md)

The same fixed equivalence relations act on both laws. Use the corrected common-mass estimate, then include the residual. A pointwise expansion at a zero mass would fail.

### D6

**Averaged atom bounds.** Theorem. R. [Argument and scope](../../../SUPPORT_CHANGE_TOLERANT_AVERAGED_SXPID_CONTINUITY.md)

Apply the event bounds to averaged components and the signed inversion. Check the sum of absolute coefficients. A large bound can be valid while leaving the sign unsettled.

### D7

**DC-1: concentration under an independence grouping.** Theorem. P,R. [Argument and scope](../../../DEPENDENCY_COLORED_SXPID_CONCENTRATION.md)

For the common-law bound fix the groups before sampling. The complete rows have the same distribution. They must be mutually independent within each group. Dependence across groups is allowed. A label in a file cannot prove independence.

### D8

**Overlapping windows invalidate the independent-row bound.** Proposition. X,B. [Argument and scope](../../../DEPENDENCY_COLORED_SXPID_CONCENTRATION.md)

Overlapping windows can share an observation. One finite counterexample defeats the unrestricted independent-row guarantee. It does not invalidate every model with temporal dependence.

## E. A third source

### E1

**Five positions.** Proposition. R,E. [Argument and scope](../categorical-third-source-budget-sharpness/EXPOSITION.md)

The pair down-set contains the node for the first two readings together and all nodes below it. The five other nodes require the third reading in every group. These positions need not have positive contributions.

### E2

**The budget of a third source.** Theorem. R,E. [Argument and scope](../categorical-third-source-budget-sharpness/README.md)

Sum the five local components separately before subtracting. A small net conditional information can hide cancellation. The bound controls a sum of absolute contributions and depends on both component totals.

### E3

**A determined source has zero atoms outside the pair downset.** Corollary. R,E. [Argument and scope](../categorical-third-source-budget-sharpness/README.md)

A supported deterministic function of the pair leaves no component outside the pair down-set. A zero signed gain alone is weaker. Check support before calling the third input redundant.

### E4

**Equality and the smallest positive gap.** Theorem. R,E. [Argument and scope](../categorical-third-source-budget-sharpness/README.md)

The unused part of the upper bound depends on overlap of the two components at each node. A smallest positive gap needs the stated count restriction. Do not extrapolate it to all real probability laws.

### E5

**Cancellation when the target copies a source.** Proposition. R,E. [Argument and scope](../categorical-third-source-budget-sharpness/README.md)

The second input is constant and the target copies the first. The explicit cancellation pattern needs this construction. The general target-copy identity G8 does not establish it.

### E6

**The upper bound is sharp across alphabets.** Proposition. R,E. [Argument and scope](../categorical-third-source-budget-sharpness/README.md)

The sequence of larger alphabets tests the best uniform bound. A limiting example need not attain equality at a prescribed finite alphabet size.

### E7

**Near redundancy.** Corollary. R,E. [Argument and scope](../categorical-third-source-budget-sharpness/README.md)

A stated decoder and a finite alphabet give an error bound on conditional entropy. Carry the remaining terms into the component budget. A low observed error alone gives no population guarantee.

### E8

**Atoms for three nested categorical readings.** Theorem. R. [Argument and scope](../nested-categorical-sources/EXPOSITION.md)

The partitions must be nested on the stated support. The integer incidence and event checks are ingredients. A numerical correlation cannot replace exact nesting.

### E9

**Least positive informative difference on a count table.** Proposition. R. [Argument and scope](../nested-categorical-sources/EXPOSITION.md)

The gap counts repeated observations separately. A failure of the fine label to determine the coarse one has an integer cost. Arbitrary real weights would change the minimum.

### E10

**Sharp limits for a specified number of fine categories.** Proposition. R. [Argument and scope](../nested-categorical-sources/EXPOSITION.md)

Fix both the number of unit rows and the number of occupied fine categories. Check feasibility of a nonfunctional pair before applying the extremal construction.

## F. Grouping and changes of labels

### F1

**After replacement at most one atom can be nonzero.** Lemma. R. [Argument and scope](../source-coupling-compression/EXPOSITION.md)

Replace all specified inputs by constants and retain one source. Only its node can carry a nonzero atom. It need not carry one. The operation differs from grouping intact tuples.

### F2

**The largest change is the entropy of the replaced inputs.** Theorem. P,R,E. [Argument and scope](../source-coupling-compression/EXPOSITION.md)

The entropy cost refers to the replaced inputs jointly. Use the same target under both laws. A per-coordinate maximum does not bound the sum by the same number.

### F3

**Total change of the signed atoms.** Theorem. P,R,E. [Argument and scope](../source-coupling-compression/EXPOSITION.md)

Sum absolute changes of the signed atoms after subtraction. Compare the entropy upper bound with a direct calculation on the full law. The best constant remains a separate question.

### F4

**An OR bound for two bits.** Lemma. R. [Argument and scope](../../../output/BINARY_SXPID_ALLOCATION_BOUND_2026_10_13.md)

The union of the two bit matches determines the pooled report. An estimate for this one term needs the remaining terms before it bounds the total change.

### F5

**Two binary sources.** Proposition. P,R. [Argument and scope](../../../output/BINARY_SXPID_ALLOCATION_BOUND_2026_10_13.md)

The two sources are binary. The target alphabet can vary. The reported bounds leave the sharp universal coefficient open. Read the alternatives alongside the retained estimate.

### F6

**What the information changes fix.** Lemma. R. [Argument and scope](../source-coupling-compression/EXPOSITION.md)

Each source subset gives a linear equation for signed atom changes. The two-source formal bridge and algebraic checks cover ingredients. In general these equations do not identify a unique vector.

### F7

**The best lower bound from the information changes.** Proposition. R,E. [Argument and scope](../source-coupling-compression/EXPOSITION.md)

The optimal lower bound uses all real vectors obeying F6. The constructive step uses a chain of level sets. Solver checks of selected cuts cannot prove every optimizer is realized by a probability distribution.

### F8

**A bound from the recoding alone.** Proposition. R. [Argument and scope](../source-coupling-compression/EXPOSITION.md)

Use the declared recoding and each subset weight. The sum of weighted changes is an upper bound. An equality-of-events check does not justify a lossy recoding.

### F9

**Least signed atom change for a fixed measured marginal.** Proposition. R,E. [Argument and scope](../signed-motion-marginal-envelopes/README.md)

Hold the measured marginal fixed and vary only the allowed completions. A minimum over that class is different from the loss measured on one recording.

### F10

**Both grouping inequalities can fail.** Proposition. R,X. [Argument and scope](../sensor-decisions/README.md)

The counterexamples concern two grouping inequalities for signed categorical atoms. Check the precise source version and both signs. A counterexample to an inequality does not refute the grouping identity.

### F11

**Grouping bounds for signed atoms.** Theorem. R. [Argument and scope](../sensor-decisions/README.md)

Keep every reading in each block and use a positive normalization. Account for negative weights when comparing sums. The argument does not apply to a block average or coarser bins.

## G. Prediction and matching

### G1

**Sharp bounds for a symmetric response.** Theorem. R,T,L,E. [Argument and scope](../symmetric-response/README.md)

The analytical Lean comparison covers the specified interior interval. The reduction from the symmetric response law, endpoint arguments and decision example require their own checks. Compare each PID using its own definition.

### G2

**Sharp bound on disagreement after relabelling.** Theorem. R,B,L,E. [Argument and scope](../partition-agreement/README.md)

The proof uses the sum of two mean informative unique contributions for finite labels. It bounds disagreement after a one-to-one partial matching. It cannot certify the prescribed names. Read the four-observation limit and the recorded tests separately.

### G3

**Log-score decomposition.** Theorem. P,R,L. [Argument and scope](../statement-proofs/README.md) · [Direct Lean uses](USES.md#g3-log-score-decomposition)

Separate log loss into conditional entropy and a nonnegative discrepancy. Check the forecast wherever a target has positive probability. The formal relative-entropy result does not train a calibrated predictor.

### G4

**Information equals Bayes-risk reduction.** Theorem. P,R,L. [Argument and scope](../statement-proofs/README.md) · [Direct Lean uses](USES.md#g4-information-equals-bayes-risk-reduction)

Under log loss and unrestricted conditional probabilities, the ideal risk reduction is mutual information. The statement changes if an instrument restricts the allowed forecasts.

### G5

**Same synergy, different conditional information.** Proposition. R. [Argument and scope](../../formal/lean-mgw-fixed-world/PUBLICATION.md)

The fixed-law examples have equal synergy and different conditional information. The formal calculation verifies particular examples although this title has no L label. It cannot rank fitted predictors.

### G6

**An independent label.** Theorem. R,E. [Argument and scope](../independent-label-shared-exclusions/README.md)

An independently generated label can affect the exclusion event. Check independence of the variables actually required in the construction. An arbitrary identifier does not meet it by definition.

### G7

**Bounds for an independent label of any size.** Corollary. R,E. [Argument and scope](../independent-label-shared-exclusions/README.md)

The bound varies the independent label alphabet under the given law. A label selected using the target or fitted from the same observation needs a new argument.

### G8

**Target-copy identity and bounds.** Theorem. R. [Argument and scope](../../formal/lean-mgw-target-copy/PUBLICATION.md)

The target copies the named input. The formal identities and bounds need the relevant positive probabilities. This special law does not model a noisy target.

### G9

**Ideal gain is conditional information.** Proposition. P,L. [Argument and scope](../statement-proofs/README.md) · [Direct Lean uses](USES.md#g9-ideal-gain-is-conditional-information)

The formal steps include a deterministic extra observation and the conditional gain. The optimal action has access to the stated information. An experiment with a fixed fitted forecast need not show this gain.

### G10

**Sign of the mean gain for a fixed family.** Theorem. R. [Argument and scope](../sensor-decisions/README.md)

Fix the groups before scoring. Deleting any one input must leave all remaining inputs together independent of the target. The signed count of covers classifies the mean log gain over the prior. It does not rank fitted predictors.

### G11

**Cost of using the reported probability.** Proposition. R. [Argument and scope](../sensor-decisions/README.md)

A stored report can identify an input pair even if its numerical probability is a poor forecast. Compare literal use with the best lookup given that report. A lookup needs its own calibration data for future use.

### G12

**Saving with imperfect readings and storage.** Proposition. R,X. [Argument and scope](../sensor-decisions/README.md)

Check the set of allowable decisions, the cost of each error, precision, ties and the allowed readings. Extra precision can alter the action when the device applies a fixed threshold.

### G13

**Matching local information and different costs.** Proposition. R,X. [Argument and scope](../sensor-decisions/README.md)

The two examples match on the specified information summaries when the target name is withheld. Their decision costs differ. A full labelled table resolves the question by ordinary counting.

### G14

**A smaller disagreement bound can select a rule with more errors.** Proposition. R,X,L,E. [Argument and scope](../spiking-readout/RESULTS.md) · [Formal checks](decisions/REPLAY.md)

G2 bounds errors after the best change of names. On ten constructed observations, constant labels give a limit of four and four errors. Distinct labels give a limit of five but only three errors. Lean checks the integer products, assignments and two classes of settings. Interpreting the products as logarithmic scores uses the written proof. On the simulated training data, minimizing the bound and minimizing the error count select the same setting.

### G15

**Error prices, averaging and advance knowledge can reverse a choice.** Proposition. R,X,L,E. [Argument and scope](../spiking-readout/RESULTS.md) · [Formal checks](decisions/REPLAY.md)

Compare three fixed rules on the same recorded inputs to a simulated teacher. For the stated prices, adding costs favors the small rule. Giving each condition equal weight favors a lookup. Knowing in advance whether a sensor will fail also changes the choice. Lean checks cost inequalities and examples. The prices and the recorded counts are inputs. They do not measure physical harm.

## H. Finite sequences

### H1

**Join-coefficient identity.** Theorem. R. [Argument and scope](../finite-prefix-mgw-gradient/EXPOSITION.md)

The coefficient identity concerns intersections indexed by joins. Keep all signs and the finite alphabet. It is not a claim that arbitrary events are independent.

### H2

**Exact expectations.** Theorem. R. [Argument and scope](../finite-prefix-mgw-gradient/EXPOSITION.md)

Compute the expectation of the specified finite sequence under the stated draws. Reuse of a row in dependent windows may change it. The finite-word proof does not qualify every simulator.

### H3

**The mean converges to the atom.** Theorem. R. [Argument and scope](../finite-prefix-mgw-gradient/EXPOSITION.md)

Passage to the categorical mean requires a limit in prefix length. Check the treatment of zero masses before taking it. This result is about expectations.

### H4

**Finite-horizon bias bounds.** Theorem. R. [Argument and scope](../finite-prefix-mgw-gradient/EXPOSITION.md)

The remainder controls finite-horizon bias under the given probabilities. A small bias cannot guarantee small scatter in a single realization. Formal bias inequalities do not calibrate resampling.

### H5

**Derivative bias, score identity and second moment.** Theorem. R. [Argument and scope](../finite-prefix-mgw-gradient/EXPOSITION.md)

The score calculation requires the stated differentiability and support assumptions. Bias and second moment have different bounds. A finite score identity is not a proof of learning or recall.

### H6

**Complete-key cancellation.** Proposition. R. [Argument and scope](../../formal/lean-stopped-prefix-probability/EXPOSITION.md)

A previous complete match can cancel a later term in the declared finite expression. Keep the order and stopping event. The formal calculation does not allow arbitrary data-dependent truncation.

### H7

**Finite first-hit distribution.** Proposition. R. [Argument and scope](../../formal/lean-stopped-prefix-probability/EXPOSITION.md)

Use independent rows and count the preceding misses. The endpoint with zero event probability gives no finite hit. Finite first-hit probabilities do not by themselves prove a general stopped estimator unbiased.

## I. Continuous measurements

### I1

**A small-ball limit on hyperbolic space.** Proposition. R. [Argument and scope](../../../MATHEMATICAL_FOUNDATIONS_2026_11.md)

Both sources have the specified equal dimension and hyperbolic volume convention. Check local density regularity and the relative radii. This is a population limit. Changing the metric of an estimator alone supplies no transfer theorem.

### I2

**An angular three-source top atom.** Proposition. R. [Argument and scope](../angular-four-moment-radius/EXPOSITION.md)

The continuous functional uses the prescribed density and common source scale. Check the measure and top-atom convention. No nearest-neighbour estimation or mixed support is involved.

### I3

**Two bounds on the range of the four-moment calculation.** Proposition. R. [Argument and scope](../angular-four-moment-radius/EXPOSITION.md)

The sufficient and failing ranges refer to four even moments of this family. Distinguish an interval for a threshold from the proof of its exact characterization in I5.

### I4

**Worst direction at every order.** Proposition. R. [Argument and scope](../angular-truncation-extremum/EXPOSITION.md)

Fix the order and the sum of absolute amplitudes strictly between zero and one. The extremal direction is a property of the specified relative error. A finite angular grid cannot prove extremality.

### I5

**Sharp four-moment limit.** Proposition. R. [Argument and scope](../angular-truncation-extremum/EXPOSITION.md)

The stated tolerance is one part per million at order four. A unique threshold can be defined implicitly. Its numerical enclosure and the analytical existence argument have different checks.

### I6

**Population error up to unit amplitude.** Proposition. R. [Argument and scope](../angular-unit-boundary/EXPOSITION.md)

Extend the population argument to amplitude one. A density can vanish there. Treat zero times its logarithm by continuity. The zero-amplitude relative error remains excluded.

### I7

**Least order for one part per million.** Proposition. R. [Argument and scope](../angular-unit-boundary/EXPOSITION.md)

A minimum order needs both sufficiency and failure one order below. Use the specified strict tolerance over the full allowed amplitude range. Agreement of two quadrature grids is insufficient.

### I8

**Strict increase along each direction.** Proposition. R. [Argument and scope](../angular-ray-monotonicity/EXPOSITION.md)

Hold a nonzero direction fixed. The strict comparison is in the positive radial parameter. It does not give a comparison of arbitrary directions or an estimator error guarantee.

### I9

**Attainable neighbour counts.** Theorem. R. [Argument and scope](../strict-neighbour-count-geometry/README.md)

The formal integer feasibility step concerns attainable pairs of counts. The geometric construction, strict inequalities, dimensional assumptions and tie policy require separate checks. No bias bound follows.

## J. Sensor faults and availability

### J1

**MGW events are fault-consistency sets.** Theorem. R,L. [Argument and scope](../fault-tolerant-shared-exclusions/EXPOSITION.md) · [Direct Lean uses](USES.md#j1-mgw-events-are-fault-consistency-sets)

A clean state is compatible with a report exactly when its disagreement set avoids one of the specified surviving groups. An actual failed field may still show its original value.

### J2

**Threshold antichains give Hamming balls.** Corollary. R,L. [Argument and scope](../fault-tolerant-shared-exclusions/EXPOSITION.md) · [Direct Lean uses](USES.md#j2-threshold-antichains-give-hamming-balls)

Requiring a surviving group of the given size gives a ball of at most the allowed number of differences. Selecting exactly that many fields and forcing each to change gives a shell instead.

### J3

**Information value and its cost.** Proposition. R,L. [Argument and scope](../fault-tolerant-shared-exclusions/EXPOSITION.md) · [Direct Lean uses](USES.md#j3-information-value-and-its-cost)

On the clean supported law the signed cumulative term equals a mean log-score gain. The cost uses the complementary atoms. A fitted, smoothed forecast under faults has a different loss.

### J4

**Validity under tolerated faults.** Theorem. R,L. [Argument and scope](../fault-tolerant-shared-exclusions/EXPOSITION.md) · [Direct Lean uses](USES.md#j4-validity-under-tolerated-faults)

The formal probability inequality uses a supported true state and label under the same law, with an allowed report. It prevents zero probability for the truth. It cannot certify minimax optimality.

### J5

**Availability-weighted gain.** Proposition. R,L. [Argument and scope](../statement-proofs/README.md) · [Direct Lean uses](USES.md#j5-availability-weighted-gain)

The expected gain uses the distribution of the observed availability mask. The independence assumption concerns the entire mask and data. The formula using products of delivery rates assumes mutually independent deliveries.

### J6

**When intersections of surviving fields determine the target.** Theorem. R,L. [Argument and scope](../wrist-command/RESULTS.md) · [Formal checks](decisions/REPLAY.md)

Mark the fields that remain exact for each possible fault. Allow arbitrary changes elsewhere, including no change. Recovery under a hidden fault is possible exactly when, for each pair of faults, agreement on their common exact fields forces the same target. Include each fault paired with itself. Lean proves this equivalence. Requiring a recorded donor can remove a conflict.

### J7

**Minimum extra labels for recovering a requested acceleration.** Proposition. R,L,E. [Argument and scope](../wrist-command/RESULTS.md) · [Formal checks](decisions/REPLAY.md)

Allow one of four groups to change. On the 186 possible input pairs the minimum is 31 labels. On the wider 561 pairs the minimum is 52 if the writer sees only the command and 51 if it sees both inputs. Lean checks the constructions and lower bounds. The earlier 52-label design is credited in the study. Which inputs occur depends on the simulator and the declared plans.

### J8

**Which command reports can be resolved without an extra label.** Proposition. R,L,E. [Argument and scope](../wrist-command/RESULTS.md) · [Formal checks](decisions/REPLAY.md)

List all possible clean inputs. Keep the command if exactly one value can explain the report. With the four allowed groups this needs two tests. Lean proves the list rule. Python checks the full received domain for two supports. Among the same 623,271 possible reports, 6,000 are ambiguous on the smaller support and 23,255 on the wider one. These counts give no fault probabilities.
