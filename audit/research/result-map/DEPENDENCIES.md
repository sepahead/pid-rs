# Which results support the ten decisions?

Sepehr Mahmoudian · January 2027. Cite the revision containing
this file and the [software](../../../CITATION.cff). The
[103 entries](SCOPE.md) form a selection of mathematical statements.
This page tracks two questions. What does each of the
[ten ranked results](../../../README.md#ten-mathematical-results-and-the-decisions-they-support)
use? Which of the other statements use its conclusion?

## The short answer

**Four other main arguments use a result in the ten.** The ten
and those four give **14 of 103** in this direction. All four use
the result about adding a third input. A description of an example
can depend on a theorem even where the main proof does not.
See the [cases below](#where-could-the-count-change).

**The ten results draw on twelve other entries** in the derivations
listed below. That gives **22 of 103** in the other direction
at this level of detail. The “Explain first” paragraphs also point
to seven more entries for context or comparison. That gives a
reading list of 29. A reading list cannot tell a reviewer what
breaks if a theorem is wrong.

**The ten application rows link to 17 different statements.**
Seven of those are also ranked mathematical results. The two
rankings therefore name 20 different statements. Other proofs and
checks can be important even when they do not have a link in the
opening table. For example, a check of signed information used
exact ratios for three widths.

Start with these 20 entries and include all the links in “Explain
first”. This gives 38 distinct entries. The steps and comparisons
below bring in four more. A14 and A15 give other ways to compute
components. E3 deals with a determined extra input. G9 gives the ideal
gain under logarithmic loss when another input is available. These **42 entries** give a
starting list for review. They include alternative calculations.
They do not exhaust the assumptions and intermediate steps.

The numbers describe the [particular arguments](uses-of-ten.tsv) and
the chapter order at this revision. A proof can have another route.
The register selects statements about the science. It omits many
intermediate lemmas, including facts about logarithms and finite sums.
A count of the entries is neither the number of such lemmas nor the
number of complete formal proofs.

## What counts as a use?

Count a later result when the main derivation uses a conclusion of
a ranked result. Include the use of an intermediate identity stated
as part of that result. Follow further uses of that conclusion.
Exclude a link for background, an example, a common definition or
a separate derivation. For each of the 103 entries, the
[review by topic](uses-of-ten.tsv) records this decision.
The word “later” concerns the order of the argument. A label with
a higher number need not be a consequence.

The common definition for the categorical applications is **partial
information decomposition** (PID) by the **shared exclusions** of
[Makkeh, Gutknecht and Wibral](https://arxiv.org/abs/2002.03356v5)
(MGW, equations 6–8, 13 and 15). An observation matches a group
when it agrees with the query on every input in the group. It matches
the rule when at least one group matches. Count each row once. The
informative part is minus the logarithm of the match probability.
For the misinformative part first condition on the query target.
Each atom is the remainder after subtracting the contributions
from lower rules in the specified order. A signed atom is the
informative atom minus the misinformative one. The [definitions](../../../reading/labels.md#which-part-of-shared-exclusions-is-useful-here)
and the choice of target matter before any comparison.

## What does each ranked argument need?

Each letter and number names one entry in the [register](SCOPE.md).
Read the [steps as data](steps-for-ten.tsv) to follow the same order in code.
The table lists the steps from the register used at the first level.
It separately identifies other ingredients outside that count.

| Rank and question | Steps from the register | What still has to be proved or checked? |
|---|---|---|
| 1 · [G2. Can the names be translated?](../../../reading/labels.md#sharp-bound-on-disagreement-after-relabelling) | A8 lets the two informative means depend on the joint label frequencies alone. | Fit nonnegative weights in each row and column. Show that a one-to-one pairing keeps at least the weighted total. Check the equality cases. A lookup that can reuse a name solves a different problem. |
| 2 · [G13. What survives storage?](../../../reading/thresholds.md#what-is-missing-when-we-keep-all-four-atoms) | A2 supplies the two-source identities. Direct subtraction suffices. | Match the four contributions at the realised outcomes. Omit the outcome name only where specified. Count both kinds of error for each allowed decision. G11 compares actions that take the reported probability literally. |
| 3 · [G10. Which way does log gain go?](../../../reading/thresholds.md#the-exact-sign-rule) | A1 bounds the loss from using a different distribution. | Check independence of the target and the remaining inputs together after each deletion. Count signed covers by inclusion and exclusion. The case with coefficient two needs a separate convexity proof. The larger coefficients need both examples. |
| 4 · [C5. Can a sign be checked?](../categorical-decoded-inversion/README.md) | C1 reads a label, C2 reads the table and C4 counts matches. | The three-source proof checks the order, inversion and logarithm of each positive product. It proves the [sign directly](../../formal/sxpid3-decoded-real-means/CoordinateProof.lean#L117). C11 gives a separate general sign argument. |
| 5 · [A13. Which interval is tighter?](../component-bounds/README.md#a13-tighter-bounds-from-two-moments) | A9 gives a box integral for a component. | Handle zero widths first. Use the basic interval for a single positive width. The [strict inclusion proof](../component-bounds/Nested.lean#L59) requires a positive component and more than one width. A11, A12, A14 and A15 offer checks or alternative computations. |
| 6 · [E2. What can another input add?](../categorical-third-source-budget-sharpness/EXPOSITION.md#from-source-agreement-to-the-five-atoms) | A2 gives reconstruction. E1 identifies the five positions that remain after subtraction. | Apply MGW component nonnegativity on the full lattice. A9 offers another way to check component signs. The signed sum and the sum of absolute values can differ. |
| 7 · [J2. Which readings could be genuine?](../fault-tolerant-shared-exclusions/EXPOSITION.md) | J1 identifies matching states with choices of unchanged fields. | A surviving subset of the required size exists precisely when the number of different fields is within the limit. No probability of a fault follows. J3 and J4 address different consequences. |
| 8 · [G1. How much does symmetry matter?](../symmetric-response/README.md) | A2 gives the two-input sums for MGW. | Use the stated symmetric response law. For the comparison by Bertschinger, Rauh, Olbrich, Jost and Ay, preserve each input and target marginal in the optimisation. Solve for each definition separately. |
| 9 · [F7. Did a change of code move information?](../source-coupling-compression/EXPOSITION.md#the-best-lower-bound-from-the-seven-changes) | F6 expresses each subset change as a sum. | Apply the triangle inequality along nested subsets. Construct an attaining vector of real numbers. These equations alone do not ensure that a probability law gives that vector. |
| 10 · [D6. What if a rare case disappears?](../../../SUPPORT_CHANGE_TOLERANT_AVERAGED_SXPID_CONTINUITY.md) | D4 bounds changes on shared and remaining cases. D5 treats unions of matches. A2 supplies the component identities. | Track absolute inversion coefficients and the missing mass. For a sampling statement add a justified sampling model, for example the one in D7. |

## Where could the count change?

For E2, let $A$ be the conditional entropy of the third input given
the first two. Let $B$ be the same conditional entropy with the
target also known. For the five positions of E1, indexed by $i$,
write $p_i$ and $q_i$ for the informative and misinformative means.
All quantities use natural logarithms and nats. E2 gives
$\sum_i p_i=A$ and $\sum_i q_i=B$. Both component means are
nonnegative. Put $M=\sum_i|p_i-q_i|$. Each absolute difference is at
most the corresponding sum. Thus $M\le A+B$.

| Main result that uses E2 | Exact step |
|---|---|
| [E3. Determined third input](../../../output/RESEARCH_NOTES_2026_10_10.md#repeated-inputs-which-categorical-positions-can-change) | On each supported row, determination makes the two local sums zero. Nonnegative terms with zero sum must each vanish. |
| [E4. When is the bound attained?](../categorical-third-source-budget-sharpness/EXPOSITION.md#exact-equality-on-a-finite-distribution) | Subtract $M$ from $A+B$. Each difference $p_i+q_i-\lvert p_i-q_i\rvert$ equals $2\min(p_i,q_i)$. A separate support argument and an integer construction are needed for the sharp gap. |
| [E6. How close can the example get?](../../../output/RESEARCH_NOTES_2026_10_10.md#the-entropy-ceiling-can-be-approached-not-always-attained) | A sequence of finite laws approaches $A+B$ from below. E2 supplies the other inequality for every member. A supremum over alphabets need not be attained at a fixed size. |
| [E7. How well can a decoder predict the input?](../../../output/RESEARCH_NOTES_2026_10_10.md#near-repeats-require-a-valid-decoder-bound) | The decoder error bounds $A$ under the stated alphabet restriction. Then $B\le A$ gives $M\le 2A$. Without E2 only the entropy estimate follows from this step. |

Keep the following cases separate. A change to a ranked result
requires a review of the linked examples as well.

* **C9.** The [width proof](../signed-log-certificate-enclosure/EXPOSITION.md#a-sharper-width-bound-for-the-actual-categorical-coordinates)
  works from the count factors and the inverse matrix. C5 relates
  the resulting coordinates to a file. C9 does not need to decode
  a file to prove the width under its count assumptions.
* **D7.** [The sampling theorem](../../../DEPENDENCY_COLORED_SXPID_CONCENTRATION.md)
  concerns frequencies. The use of D6 to interpret those frequencies
  is a further step.
* **E5.** The [copied-target proof](../categorical-third-source-budget-sharpness/EXPOSITION.md#a-support-test-when-the-target-copies-the-first-source)
  embeds two-source values and subtracts directly. E2 explains
  how the resulting opposite signs fit the general bound.
* **G11.** The [cost identity](../../../reading/thresholds.md#when-is-it-safe-to-act-on-the-pooled-probability)
  and G10 share an identity for a pooled probability. The illustration
  with 84 cases uses G10 for positive log gain. The cost comparison
  itself follows by counting.
* **G14.** The [reversal](../spiking-readout/RESULTS.md#why-a-smaller-upper-limit-can-give-a-worse-optimum)
  follows by comparing products and assignment errors. G2 explains
  why the quantity being minimised is an upper bound for every
  admissible table. Without that proof the numerical reversal remains.
* **J3.** [The log-score identity](../fault-tolerant-shared-exclusions/EXPOSITION.md)
  follows by conditioning on the event. J2 identifies the threshold
  event as all states within a given number of changed fields. The
  identity also applies to other events containing the query.

This is a manual review of written arguments. The
[recount](reliance.py) checks membership and direction against this
review. It cannot infer a proof from a link. A missing use should
change the review and the checks together.

## What supports each application?

A **test oracle** is a rule or calculation that supplies an expected
answer. A **complete separation oracle** in the [project workflow](../../../MATHEMATICAL_PROBLEM_SOLVING_WORKFLOW.md)
must settle the stated question on every input in its domain. It must
return a checkable failure or a justified answer that there is no
failure. A test on named inputs need not meet that requirement. This
use of “separation” concerns a possible disproof of a fixed claim.
An optimisation method may instead ask for a hyperplane separating
a point from a convex set. No such geometry is assumed here.

For example, consider the question “Can **any** input pattern match the
first rule and fail the second?” Connect the rules to the order in
[A4](SCOPE.md#a4). Each group of the first rule must contain a group
of the second for implication to hold. If one group fails this test,
let exactly its members match. That pattern is a counterexample.
Otherwise any pattern passing the first rule contains a whole group
of the second and passes it too. Both cases take finitely many subset
comparisons. The [complete check](../../evidence/workflow-reference-checks-2027-01-01.md#which-answer-can-be-proved-by-a-complete-search)
tested all 340 ordered pairs for two and three inputs. Its answer
concerns every binary agreement pattern. On a restricted support a
counterexample pattern may have zero probability. Test that support
separately before claiming an experimental difference.

The following entries accompany the [ten application rows](../../../README.md#ten-applications-in-order-of-practical-importance).
“Complete” always has a stated domain. The [record for programs](steps-for-applications.tsv)
separates the interpretation from the numerical comparison. A
non-PID rule can often make the decision directly.

| Rank and question | Basis of the interpretation | Expected answer and limit |
|---|---|---|
| 1 · [Can a saved command be recovered?](../wrist-command/RESULTS.md) | J1 and J6–J8 connect matching and the intersections of surviving fields to recovery. For feedback, A2 and G8 apply because the switch pair determines a history in each fixed table. | List every request allowed by the selected stale fields. Two different requests for the same report disprove recovery. Compare complete recordings separately. The [feedback lookup](../wrist-command/FEEDBACK.md) counts distinct histories. Neither test certifies the simulator. |
| 2 · [Does better copying mean better steering?](../spiking-readout/RESULTS.md) | A8 and G2 motivate the loss. G14 separates a smaller bound from fewer errors. G15 checks the effect of error prices. | [The grid check](training_grid.py) evaluates every one of 224 settings on the same 3,600 teaching steps. Its six permutations and 27 arbitrary maps settle the finite fitting comparisons. The steering result requires separate feedback paths. A complete grid search says nothing about a new path. |
| 3 · [Can a stored forecast preserve the decision?](../recorded-imaging/README.md#which-distinctions-survive-storage) | G13 motivates checking storage. It was unnecessary for the fish calculation. | Group the four input pairs by the number actually stored. A group with two required actions proves failure of any deterministic lookup. Otherwise one action per group proves success. Complete for the fitted actions and tested codes. No biological generalisation follows. |
| 4 · [How should a controller handle faulty readings?](../fault-tolerant-shared-exclusions/EXPOSITION.md) | J1–J3 identify the permitted rows and the score under the clean law. J4 uses the true law. | The office calculation weights all allowed substitutions under each stated mechanism. This removes simulation error in that average. It does not infer a mechanism, a prior, the physical fault frequency or the uncertainty from using one building. |
| 5 · [Did every spike train arrive?](../partition-agreement/README.md#application-to-spike-delivery) | A8 and G2 apply to activity bits. A different count decides the question about whole trains. | If each original train is distinct, at most one original can match each distinct received train. Choose one paired channel from each received group. The chosen originals are all distinct, so the bound is attained. [The test](sequence_check.py) checks this optimum and counts literal channel changes separately. |
| 6 · [Can one robot label replace another?](../partition-agreement/robot/RESULTS.md) | A8 and G2 limit errors using only the two informative means. | Count agreements for each allowed assignment on the 47 transfers. Allowing repeated names changes the question. An optimum on these transfers need not hold on the next transfer. |
| 7 · [Did rounding hide zero?](../component-bounds/README.md#recorded-tables-and-results) | A9 gives the integral. A13 bounds it. A14 gives small-width ratios. C11 explains the exact sign. C5 also proves a separate file-specific version. | Compare each product with one. Compare the labelled rows and groups as well as the numbers. All 252 signed means in fourteen tables have an exact sign. The [check of 930 products](../../evidence/workflow-reference-checks-2027-01-01.md) also includes other tables and components. |
| 8 · [Is one more stimulus bit useful?](../dendritic-stimulus-resolution/README.md) | A2 and E1–E3 identify the five terms, their sums and the zero case for a determined extra bit. | Count the best decisions at each input. Hold out entire levels to score the fitted rules. The 651 model settings are a fixed list. Repeated settings cannot supply independent neurons. |
| 9 · [Does another sensor help?](ROOM-FORECAST.md) | A2 explains cancellation. G3 distinguishes fitting error from information. G4, G5 and G9 give background on optimal actions and comparisons. | Score the same rows under each fit. Check the different added counts in the office and room. Complete table arithmetic does not settle a new building or a class absent from evaluation. |
| 10 · [Can the sensor code be shortened?](../source-coupling-compression/EXPOSITION.md) | A2, F6 and F7 concern allocation. G3 concerns the score after fitting. | Test all six nested orders for three inputs. This gives the best lower bound implied by the seven subset equations alone. Refit and count losses separately. The bound is not a forecast of the loss. |

## Which formal checks count?

At the start of this review, five of the ten ranked entries had the
formal-check label in the register. They were G2, C5, A13, J2 and G1.
Across the wider list, 28 of the 42 entries carried that label.
The [recount](reliance.py) lists the other fourteen. These counts
refer to the [register at the start of the review](https://github.com/sepahead/pid-rs/blob/4cc41ba448087d42b5a2aedee8f3096d5673a043/audit/research/result-map/topics.json).
A label can cover one step. See [the scope of each entry](SCOPE.md)
and [the direct uses](USES.md). For example, the
[proof for A13](../component-bounds/Nested.lean#L59) establishes
strict nesting under the two hypotheses above. In particular,
the older summary that mentions only weak bounds understates
the result. The theorem `smaller_range` proves three strict
inequalities. The old lower endpoint lies below the new lower
endpoint. The new lower endpoint lies below the new upper
endpoint. The new upper endpoint lies below the old upper
endpoint. This does not certify
that a particular drawing or program used the correct inputs.

For a simulation, a proof of a recovery rule starts with a set of
admitted records. Further checks have to connect the simulator state,
the exported bytes, the parser, the chosen fields and the command.
The comparison of two saved histories cannot verify every execution
of a scheduler, numerical integrator or transport. The simulation
reports identify the versions actually tested. A new release needs a
new comparison. A mathematical proof cannot establish how a real
sensor, animal or vehicle will behave.

## How to recount

Run these commands from the repository root.

```sh
python3 -I -S -B audit/research/result-map/reliance.py --self-test
python3 -O -I -S -B audit/research/result-map/reliance.py --self-test
```

The three tables cover the first-level uses, the uses in the
opposite direction and the applications. Each row has an explicit
subject. A dash means no listed use under that column's rule.
The checker compares the names with [the list of statements](topics.json)
and [the application links](applications.json). It also checks
the coverage of every topic and rejects altered roles and duplicate
or missing entries. The check is retrospective. The author and
model reviewers shared sources. No human sign-off or independent
data collection is implied.

## Rust implementation and computational cost

These tables are a reading aid. No Rust interface or feature switch
is needed. The Python check reads the small text tables and follows
the listed relations. It needs space proportional to their length.
It performs no estimation or simulation. A damaged or incomplete
table stops the check. Individual calculation costs and the limits
of the Rust library are given with each linked application and in the
[cost reference](../../../RUST_IMPLEMENTATION_AND_COST.md). No timing
is reported here.
