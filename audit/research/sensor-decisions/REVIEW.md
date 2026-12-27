# Selection and review of the categorical count and sensor results

Sepehr Mahmoudian · 12 December 2026

This record covers the new results in this directory and the
[proof for 108 positions](../../formal/sxpid3-count-intervals/README.md).
The source revision for the comparison is
`90e25145a09c570e85f72cd138bd8bb8fe074010`. No change to a released
method, estimator, claim decision or public Rust signature is proposed.

## Object and exposure

The question is which aspects of a joint distribution affect a specified
decision, and how to check the numbers. Makkeh, Gutknecht and Wibral (MGW)
define categorical shared exclusions in
[Introducing a differentiable measure of pointwise shared information, revision 5, equations 6, 13–15 and 17](https://arxiv.org/pdf/2002.03356v5).
Use a finite joint distribution, one target and ordered sources. Work only
at outcomes with positive mass. Use the natural logarithm for nats.
A synthetic count table specifies the complete distribution. A table of
recordings specifies relative frequencies in that file. Neither use requires
independent rows. Future-task claims require separate evidence.

The two-input comparison uses a binary target and a two-level and a
three-level source. It compares an event-conditioned forecast with the
prior and with an unrestricted decision. The fault calculation concerns
a finite product alphabet, feasible reports and worst-case errors.
No estimate of tamper frequency or intent enters it. The three-source
proof covers a different object, the registry of 18 source families, each
with three cumulative and three atom values. A rational array indexed by
position is already in memory. Parsing report bytes is outside this model.

The comparison uses `stable::categorical` in
[the Rust implementation](../../../crates/pid-core/src/sxpid.rs) and
`stable::imin` for Williams and Beer's separate measure. These routes
need no experimental feature. Input rows carry categorical labels. There
is no fit, noise addition or metric. The proof uses a separate integer
model of the [offline verifier arithmetic](../three-source-six-certificate-observations/arithmetic.py).
All three calculations use the same source definitions. A comparison of
two calculations can detect a mistake that occurs in only one of them.

The project supplied the count models, integer loop, prior proofs,
failure records and finite examples. An artificial intelligence (AI)
assistant searched for a separating table, drafted the arguments, wrote
the extension and ran checks. It had access to the definitions, earlier
attempts, checking code and test results. Training exposure is unknown.
The pool of search steps was adaptive, with no fixed stopping time, hidden
test set, resource-matched comparator or selection guarantee. Repeated
compiler feedback formed part of development. Save the frozen candidates
as **retrospective** evidence. Only mathematical derivations, exact finite
tests and the statements checked by the kernel receive their respective
evidence. The four earlier registered submissions keep their original
outcomes. No fifth entry has been added to that series.

## Review before publication

The coordinator gave three same-system reviewers separate tasks. Each
wrote before seeing the others' findings. They shared a model family,
source repository, local tools and custody. Their computation, source
inspection and criticism are advisory. There is no independent
institutional, human or data replication. No unexposed evaluation of the
principal candidate is claimed.

The following are faithful summaries of their reports. The first reviewer
saw the question and two tables only, plus public sources. The second saw
the frozen Lean files, their earlier inputs and primary sources. The
third saw the original application reports, scripts and data. For the
formal proposal the sorted SHA-256 file list of 24 Lean inputs itself
had SHA-256 `2a8e7c01d706b7a90a9bd65b6c7af7c8842c6a4285737ad9e3598966ddf4b757`.
The [initial table question](question.json), decoded as a JSON string and encoded in UTF-8 including the final space and newline, had SHA-256
`090dc74ba971411646745787365086491e4dd887b51e78f638263f7b13439e9c`.

### Reviewer R, decisions

R recovered the matching row and column sums and all four distributions
of conditional probabilities. The joint classification error is 26 in 102.
A stochastic map from the three-level source to the first label has
entries 3, 9 and 12 divided by 16. It gives the same source-target
marginals. This accounts for both comparator results. R independently used
a balanced directed graph to classify possible changes on a two by two
table. The fourth edge of an unpaired triangle must repeat the long edge.
The resulting gains are both negative. The magnitudes can differ. The
binary example does not survive the removal of either main hypothesis.

R opposed generalizing the comparison to a fixed numerical table,
arbitrary scores or all other methods. Reuse of the second forecast table
changes the conclusion. Both squared-error gains are 5/13872. The
Finn–Lizier pointwise method can distinguish these systems. R also
suggested checking minimal occupied support, and reducing a finite
target to a separating scalar projection. These extensions require their
own proof. R's examples supply checks against unjustified stronger claims.

### Reviewer F, formal statements

F compared the registry and both inverse products. There are 129 incidence
entries equal to one, 65 nonzero coefficients in the inverse, and at most
eight per row. Six passes miss one entry. Seven recover the inverse.
On the binary copy example, six passes give a top informative atom of
minus 48 times the natural logarithm of two, in place of zero. F suggested
retaining this test and a reversed sign at index 100. Product positivity
alone does not prove component atoms nonnegative.

F supported the implication about the typed array, subject to kernel
replay. F opposed a claim about all wire reports. A single supported state
gives products of one. A rational interval from zero to one third of the
maximum allowed width passes the typed test but lacks a dyadic upper
endpoint. Two counts of 524,289 can pass input checks and exceed the
separate exponent limit. The two earlier four-row examples require
opposite sides of a true cell to be enlarged. The new solver shares
events and the registry with the old one. F inspected sources and ran
finite challenges without compiling Lean.

### Reviewer A, applications

A opposed interpreting clean redundancy as recovery after a fault.
Two true copies plus an independent bit and three true copies pass the
same single-erasure test. A flip in one unknown field distinguishes the
recovery problems. A also supplied two different fault locations with
the same joint distribution even when targets are available. A derived
the test using intersections of survivor groups and checked 43,716
binary state pairs. The argument assumes that all replacements in the
alphabet are possible. Other physical restrictions can change the test.

A found a fitted-channel discrepancy of 0.0804241428031798 nats per row,
above the printed bound of 0.08. The affected field can change from row
to row. In the 40 comparisons, 39 point estimates favor the proposed
rule. At block lengths 60, 360 and 720, respectively 4, 8 and 8 intervals
span zero. The prior wins all four worst-case comparisons. Equal numbers
of sampled windows per episode need not reproduce the episode-weighted
distribution. A separate motion table has all 294 occupied observations
on one later day. A mask can be independent of each variable while
depending on their pair. The 651 simulation settings do not identify
a physiological mechanism. The rounded terms in the robot example
differ from the rounded total by one unit in the last place.
A checked retained data without rerunning the collection.

## Choice of methods

For each question use the least demanding calculation that can decide
it. A change to a premise requires a new comparison.

| Route | Premise, limitation and decision |
|---|---|
| Preserve the original material only | Keeps the history. Does not correct the two numerical statements or test the new implications. Retain the originals in history. |
| Evaluate the task loss directly | With known targets and a fixed rule it is the first comparator. Without a trusted target, an observed change cannot establish calibration. |
| Use marginal frequencies or pairwise mutual information | Cheap checks for dependence. Matching tables force a tie here. Use them if only a marginal question matters. |
| Use entropy and conditional mutual information for every subset | These decide many deletion questions. Equal subset entropies cannot rank the two union forecasts. |
| Use an optimal decision for each observation | Appropriate when the decision can change. Equal optimal risks do not determine the cost of the constrained rule. |
| Remove an input or retrain | These ask two different operational questions. They need a model, missing-input policy, held-out rows and loss. Keep both tests for deployment. |
| Use Williams–Beer or BROJA | Target-specific minima and optimization over couplings have their own meaning. A common coupling gives a tie here. Test the chosen functional directly. |
| Use a different pointwise decomposition | Some detect a difference. A sign under another definition need not be the gain of this forecast. Reconsider if that definition gives the required utility. |
| Use geometric coverage or Fisher information | Useful with a visibility model or differentiable likelihood. Neither is supplied by a categorical table alone. |
| Use a Bayesian fault model | Gives a posterior if its prior and channel are specified. Different channels can give the same reports. Request calibration data for a probabilistic decision. |
| Use distance or report overlap | Directly solves the stated zero-error problem. Use this test before computing information. Restrict the report sets if the physical model rules out replacements. |
| Use the MGW event and its signed loss | Gives the value of the specified pooled forecast. Compare the exact product with one. Do not select hardware on this score alone. |
| Use numerical logarithms only | Fast for ordinary values. A cancellation or a value near zero needs an exact product or a checked enclosure. |
| Use the published coefficient rows twice | Checks an algebraic identity but can repeat a wrong coefficient. Add the separate seven-pass calculation. |
| Use the original four proof attempts | They stopped before checking the sharp theorem. Keep them. Check the derivative argument separately with an unchanged statement. |
| Use exhaustive small tables or a separate solver | Good at finding counterexamples. A finite list does not quantify over input bytes or all counts. A separately implemented solver remains desirable. |
| Use the typed proof and separate execution tests | Select for the exact implication and finite comparisons. Reconsider any stronger use after binding the schema, limits, solver, compiled paths and independent review. |
| Publish only one condensed diagram | A diagram can hide hypotheses and rejected cases. Include figures with derivations, controls, source keys and a reproducible printed version. |

## Resolution and challenges

Review pass one compared the original definitions, source tables and the
candidate derivations at the revision above. The source definitions of
[Williams and Beer](https://arxiv.org/abs/1004.2515) and
[Bertschinger and colleagues](https://doi.org/10.3390/e16042161)
fix the comparators. Pass two used the three critiques above, separate
calculations and the following counterexamples. Pass three checked the
revised statements, the six-cell and five-cell matrices, the order
recurrence and the printed pages together. The later finite-class argument
is a written extension after review. Projecting on powers of a scalar is
valid only after excluding every root of every nonzero vector difference
polynomial. A projection fixed before seeing the vector set can merge two
classes. A constant target gives zero and is excluded from attainment.

Each row below records five challenges and their dispositions.

| Scope | Five checks |
|---|---|
| Definitions | Score the actual pair. Pool either match. Count overlap once. Compare to the same prior. Keep the forecast rule fixed and recompute its entries. |
| Population | Give each of 102 states equal mass. Check each of three pairwise margins. Weight the posteriors by pair mass. Omit the zero cell of the smaller example. Restrict logarithms to outcomes with positive mass. |
| Optimality | Average after minimizing. Allow arbitrary finite actions. Keep the loss independent of the reading. Test classification ties separately. Confirm the squared-loss tie. |
| Minimality | Remove unchanged edges. Test the alternating square. Cancel reversals with equal weights. Exclude a four-cycle with equal steps. Retain the unequal-weight triangle with two negative signs. |
| Boundaries | Drop the all-loss assumption and obtain opposite signs in four cells. Drop the common input marginal and repeat. Include endpoints zero and one. Remove zero-prior classes. Split a class with constant proportions. |
| Faults | Include the same group twice. Treat an empty intersection separately. Allow unchanged replacements. Enumerate intersections of legal reports. Challenge the independent failure assumption with a shared path. |
| Transfer | Compare deletion with hidden corruption. Condition on the target in the two indistinguishable models. Keep diagnosis separate from intent. Require a channel for a posterior. Retest a changed controller on new episodes. |
| Statistics | Recompute all 40 mean differences. Compare 60, 360 and 720 row blocks. Check all 16 fitted gaps. Retain all four worst-case defeats. Reject simultaneous or population coverage claims. |
| Algebra | Recompute the matrix on all basis vectors. Fail at six rounds. Test exponent reversal. Reject a reversed remainder inequality. Compare an exact sign with a wrong sign. |
| Assurance | Bind the 24 candidate sources. Require all 41 type and axiom checks. Compare complete proof records across two interpreter modes. Instantiate two accepted tables. Keep non-dyadic fields and resource refusals outside the guarantee. |

The [commands](README.md) passed in normal and optimized modes locally.
The recorded maximum absolute oracle difference is 0.08042414280317983
nats per row. The count check used 189 families and 43,716 ordered pairs.
The Rust comparison used a release build from the stated original revision.
The absolute tolerance was one hundred-trillionth of a nat. Both signs
reversed as predicted in their respective pairs. The Williams–Beer values
agreed within each pair. The [proof commands](../../formal/sxpid3-count-intervals/README.md)
passed on arm64 macOS in both modes. The order control recovered 129 order
terms and 65 inverse terms. The two calculations share literal source
groups. See the [dependency map](../../formal/sxpid3-count-intervals/DEPENDENCIES.md).
The wrong-sign comparison is a finite control. No completeness of the
software verifier, calibration, priority or expert review follows.

## Visual and publication review

The changed physical pages were 1, 3, 24, 25 and 42–51 in the results
guide, 20 in the placement guide and 1, 2, 4 and 7–11 in the fault study.
Review used rendered pages and extracted text. The following checks apply
to the new material and the changed pages.

| Object | Five visual checks |
|---|---|
| Sensor chart | Eight columns in binary order, two placements, contact labels separate from readings, text as well as color for ambiguity, two valid origins of 010. |
| Proof diagram | Distinct names, source modules, prerequisite direction, removal of transitive arrows, full types linked. Layout depends on the Mermaid renderer. |
| Printed examples | Matching source order, readable matrices, zero cell visible, correct signs and denominators, proof boundary carried across pages. |
| Publication | Title and date, page breaks, table margins, footer separation, negative results visible alongside the positive comparisons. |

The previous versions remain in the original revision. The first local
PDF object check found an unapproved version of the PDF reader. The
repeat used the prescribed version 6.21.4. No change was made to the
reader policy. Reproduction of the printed pages and arithmetic is
separate from fresh recording, fault injection and training.

## Follow-up checks on 12 December

The hosted 4.34.1 [proof check](https://github.com/sepahead/pid-rs/actions/runs/48976935581)
on 7e520d1 passed. A separate [4.33 custody check](https://github.com/sepahead/pid-rs/actions/runs/48976888057)
on the same revision rejected the changelog digest. The local check
reproduced the exact mismatch. The previous current value matched
90e2514. The only required change there is the digest of the updated
current changelog. No change to a historical hash, Lean source, axiom
list, proof receipt or pass condition follows from this mismatch.

The additional sampling example is a substitution in existing results.
For the binary table the observed response occurs once in each union
of three supported triples. In row order the counts of ones in those
unions are 2, 1, 1 and 2. A draft control mistakenly expected 1, 2, 2
and 1, the counts of zeros. The event check rejected that draft.
Counting the full joint triples also gives a signed ratio of two thirds
at each observation. The groups of exact copies give the radius of
10,000 independent observations by direct substitution. Reversing the
copy assumption changes the lower endpoint's sign. No sampling run or
new coverage theorem is claimed.

The stock source separates the trust level observed during term collection
from fresh kernel replay. A first experiment tried to prove acceptance of
four bad items by direct reduction. Two reductions stalled. A stalled
reduction cannot establish rejection. The retained controls prove rejection
first and then require precisely the error from using that proof to claim
acceptance. The original 41 types, proof records, 24 source hashes,
positive table examples and false remainder control stay fixed.
These extra implementation checks were added after the independent
reviews above. They do not constitute a further independent review.

## Decision rules on 13 December

**Question and exposure.** The [frozen questions](decoding-question.txt) have SHA-256 digest `d39e44b80eab85b62824596bb3e8611401f20de8e97487dcd55e7b3baf42a0f0`. Both count tables and their prior comparisons at `6544393c3704a4c83462ec9051c5d1aadcbac659` were known. This is an exploratory extension. The phrase “alarms at two” means **false** alarms only. Correct decisions cost zero. Costs are examples, without a claim about a real gripper.

**First pass.** Apply [MGW equations 6 and 13–15](https://arxiv.org/abs/2002.03356v5) to the inclusive union. Check the match predicate, the target restriction, both negative logarithms and their order of subtraction in [the Rust implementation](../../../crates/pid-core/src/sxpid.rs). With two singleton groups the averaged redundancy is the mean log saving from the reported fraction. [Blackwell's order](https://arxiv.org/abs/1701.07602) and the [decomposition of forecast scores](https://arxiv.org/abs/0806.0813) supply the two classical arguments. The conversion and cost intervals for this pair of tables are the project result. No new measure or priority claim follows.

**Second pass.** Two advisory reviewers received the questions separately before comparing results. Both recovered the report counts, the map, the strict lookup interval and the ordered costs. The decision review derived the switch points and identified the condition for strict improvement. With finite actions, the two combined reports must have no common best action. Without attained minima the equality test would need revision. The score review separated false alarms from all alarms and highlighted the two uncalibrated forecasts. These are distinct calculations with common input, model dependencies and possible prior exposure. They supply no external human review or independent replication.

**Third pass.** Compare the [guide](../../../MATHEMATICAL_RESULTS_GUIDE_CURRENT.md#a-worse-forecast-can-retain-more-information), the [summary](README.md), the [reader guide](../../../README.md) and the printed guide on pages 59–62 (formerly 52–55). Run `decoding.py`, `check.py`, `compiled.py` and `recordings.py` as specified in the summary, in ordinary and optimized Python. The Rust sources, workspace manifest and lock matched the earlier compiled comparison at `90e25145a09c570e85f72cd138bd8bb8fe074010`. The calculations agreed in both modes. The guide keeps the November series title and gives the revision date on page 1. The two maps and the report diagram have unchanged content.

### What corroborates each step?

The method comparison and review questions above apply to this extension. Retain the same alternatives and limits on source custody, mathematical scope, rendering and novelty. The following checks concern the new decision rules.

| Check | Result and limit |
|---|---|
| Event and attribution | Summing an entire row and column and subtracting the overlap gives the same reports as testing every case for either match. The alphabet is two by three, the target is binary and the prior is 45/102. This is categorical MGW only. |
| Proof and attempted refutation | Combining reports 19 and 28 gives 19 contacts and 32 noncontacts. The remaining three groups match separately. Swapping the outputs of 34 and 35 passes the report frequency test but fails the target counts. Only the joint check suffices. |
| Information and calibration | Exponentiating 102 times the log saving gives exact rational products between 0.935 and 0.936 for P and between 1.071 and 1.072 for Q. After replacing the forecasts by actual contact rates, the product order reverses. A separate Rust call with the report as a source gives 0.171332 and 0.166253 nats to six places. The extra losses are 0.171982 and 0.165573. |
| Other scores | The mean squared probability error ties at 3415/13872. Williams–Beer and BROJA tie between populations for their own reasons. Direct scoring suffices when only the cost is needed. Changing the score changes the question. |
| Permitted rules | Enumerate 32 and 16 lookups and six and five increasing cuts. The minima are 72, 78 and 89, 85. Literal probabilities cost 120 and 131, both worse than always reporting contact at 114. The pair costs 56 in either population. |
| Boundaries | Check all pairwise intersections of cost lines inside the unit interval, the named endpoints and the intervening midpoints. There are 48 distinct test endpoints when each report can have its own action and 22 for thresholds. The two rankings oppose each other strictly between 11/34 and 7/17. Endpoints exclude one strict inequality. |
| Precision | Distinct perturbations of the six weights split the original ties. Exact reports then recover the pair. Rounding restores the groups but changes neither the new weights nor the need to recompute costs. |
| Sampling and multiplicity | These are full distributions. No independent sampling, exchangeability, stratification, confidence level or stopping rule is used. Trying all rules is a calculation of the population minimum. Choosing the best fitted rule on its test set would answer a different question. |
| Physical interpretation | A real controller needs its own resolution, decision constraints and held-out episodes. The office calculation is separate evidence that the extra information and the fitted loss can move in opposite directions. It does not corroborate a specific physical effect, cost ratio or fault cause. |
| Verification and failures | The project supplies a written argument and finite checks. No Lean theorem, release decision, benchmark advantage or continuous-estimator result is added. The reverse conversion is impossible at these costs. The successful conversion fails to preserve order. |
