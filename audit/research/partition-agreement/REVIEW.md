# Review of the sharp bound on disagreement after relabelling

**Execution record of 30 December 2026.** From `1b8faa3a` through `8f1f9b6c`,
the combined study check stopped before running the calculations.
The [reproduction and correction](../../evidence/verification-and-packages-2026-12-30.md#study-results-and-the-missing-workflow-check)
separate the failed jobs from the archived-library and current-source repeats.
Use the combined command in the corrected checkout.

22 December 2026 · Sepehr Mahmoudian

The [study](README.md) asks what can be guaranteed from two informative parts of a categorical decomposition. It also checks two ways of describing the same archived simulation. [Complete derivation and worked cases](../../../MATHEMATICAL_RESULTS_GUIDE_CURRENT.md#can-two-records-agree-after-relabelling).

## Origins and the question left open

For one positive cell let $c$ be its probability, $a$ and $b$ the row and column probabilities, and $u=a+b-c$ the probability of either match. Use natural logarithms. Write $D$ for the mean of $\ln(u/a)+\ln(u/b)$, $V$ for the sum of conditional entropies, $e$ for the minimum unmatched mass of a one-to-one pairing and $K=\ln4$.

| Earlier work checked | What it supplies | What needs a separate argument |
|---|---|---|
| [Makkeh, Gutknecht and Wibral, Introducing a differentiable measure of pointwise shared information, v5](https://arxiv.org/abs/2002.03356v5), equations 6–8, 13 and 15 | The cumulative event, its two parts and the inversion for categorical partial information decomposition (PID). Use the informative component of each unique atom, rescaled from bits to nats. | An error bound on a one-to-one map of the source labels. |
| [Varley and colleagues, Partial entropy decomposition reveals higher-order information structures in human brain activity](https://doi.org/10.1073/pnas.2300888120), published equations 3, 4 and 20 | The union construction for shared entropy and the single-source identities. [Earlier preprint](https://arxiv.org/abs/2301.05307v1) has different numbering. | No claim here to have introduced the source entropy or to have reproduced their imaging study. |
| [Meilă, Comparing clusterings](https://www.cs.columbia.edu/~verma/classes/uml/ref/clustering_comparing_axiomatic_view_meila.pdf), equations 5 and 13, and [the misclassification distance](https://sites.stat.washington.edu/mmp/Papers/equivalence.pdf), Definition 2 | Two partitions of the same observations. A matching maximizes retained counts. We allow probability weights. | The stronger bound using $D$ and its equality cases. |
| [Hellman and Raviv, Probability of error, equivocation, and the Chernoff bound](https://www-ee.stanford.edu/~hellman/publications/07.pdf), finite hypothesis case | In bits, minimum one-way error is at most half the conditional entropy. Use both directions and the union bound to get $e\le V/K$. | That argument alone cannot delete the nonnegative contribution $V-D$. |
| [Orum and Joslyn, Valuations and metrics on partially ordered sets](https://arxiv.org/abs/0903.2679v1), Table 1 and Propositions 1 and 7 | A related local expression. The two events for a positive cell intersect. Their join is their union, and $2\ln u-\ln a-\ln b$ has the form in the table for the increasing upper valuation $\ln P$. On nonempty events in a finite positive support, the needed overlapping-event inequality is $uc\le ab$. | We do not infer a partition error inequality from a triangle inequality, or claim a new metric. |
| [Deng and Lin, Convex set of doubly substochastic matrices](https://arxiv.org/abs/1711.06818v1), Theorem 1 with unit line budgets, and [Mirsky, 1959](https://doi.org/10.1007/BF01240767) | Fractional assignments with nonnegative entries and line sums at most one are mixtures of partial matchings. The guide proves the needed case. | Find feasible weights from the cell costs. A generic assignment theorem supplies no such weights. |

The contribution here is the weight construction and its consequences. No universal priority is inferred. The literature check covered the defining methods, related entropy and distance formulas, conditional classification error and fractional assignments. It cannot exclude a differently named inequality.

For exact version identification the SHA-256 digests of the inspected inputs were as follows. Hashes identify bytes under the usual collision-resistance assumption. They do not authenticate authors or validate a mathematical conclusion.

| Source | SHA-256 |
|---|---|
| MGW v5 PDF | `5939ce0f4c727f1998040421c07a1689af1b8d9a35a0ee3c83fe25cd85263dc6` |
| Varley v1 PDF | `34f4d51e879c8a25d8246307fc713dbb105bd7441283047ae4058d035cabfa3f` |
| Varley journal XML | `ebc00c35129b6cd25a7ce984d186ae4fb525f1495190a1e0f6d82812e36040cb` |
| Meilă 2005 PDF | `037cd0faca594fe6aa10da63e1f5e8c81f6b2226c2e9c01f4d1fb76e521a3d3e` |
| Meilă 2006 PDF | `b6a0e14fb437ea0a48ddae18b4d8a44db3495a75a15817bbb269fa2b4c10fbf9` |
| Hellman and Raviv PDF | `31aa7d443f7e40af085ba9988e4b5adc33839ee6595cf7abd0dc42e12a566b46` |
| Orum and Joslyn v1 PDF | `5a8ce6ab72eeeb6a9bf8c21d6ee9491e27de628642f7870e2caaed38da901f80` |
| Deng and Lin v1 PDF | `6b83987ff926f9b591638d9cd4181b73adfd5d6d8ac5d7f3d3d6ab55c50cb063` |

## How the evidence was produced

This is open, model-assisted development. The [first plan](plan.md) recorded an exposed idea. The separate [general theorem](formal-plan.md), [limit](limit-plan.md) and [application](application-plan.md) plans specify later attempts. They do not reconstruct an inaccessible judge. The model family had potential training exposure to the literature. Earlier NEST outcomes and the proposed constant were visible. No new biological observations were collected. There is no statistical significance or confirmation sample.

In the first pass two separate written model critiques considered the argument before exchanging conclusions. The inequality review checked the two ranges of row shares, equality, rectangular completion and a four-case separation. The prior-work review challenged priority, distinguished source entropy from signed information and proposed the two one-way decoder comparison. Both used the problem specification. A later pair of application critiques used the same recorder evidence. The first proposed testing rotations on an intact list and checking activity-bin boundaries. The second stressed the stronger equal-group result and comparison with both constant actions. These objections changed the interpretation. The general upper limit cannot improve on direct matching and is uninformative on the four- and eight-thread whole-train examples.

The project review rederived the signs from the published events, compared a product test with two exact matching algorithms, and read the fully expanded Lean type and proof dependencies. This is separate reasoning with shared definitions. Implementations share inputs and ownership. No custody, institutional, model-training, data or human-review independence is claimed. Tool outputs are retained where they decide a check. Model deliberations, an external timestamp, blind judge, full system transcripts, resource telemetry for every interactive edit and deterministic model replay are unavailable. This rules out strict selection or independently adjudicated credit.

## Choices tested against the same question

| Candidate | Assumptions and cost | Decision and reason to reconsider |
|---|---|---|
| Keep the existing count report | No added work. It checks literal delivery. | Keep for that task. It cannot tell whether renaming suffices. |
| Compare total events | Linear scan. Ignores names and times. | Reject as an identity test. Use if only load matters. |
| Compare complete labelled trains | Preserve time and multiplicity. Sort and compare. | Use first for physical delivery. Names must be trusted. |
| Solve the assignment | Keep the table. Use any exact optimizer or enumerate small permutations. | Best error if the table survives. A single information summary cannot supply all assignments. |
| Decode one way | Use the largest cell in each column. | Useful when merges on the output side are allowed. Can choose a row more than once. |
| Use both one-way errors | Count errors under two modal decoders with fixed ties. | Their sum bounds $e$. Requires the conditional distributions. |
| Compare variation of information | Two marginal entropies and one joint entropy suffice. | Works as a limit. It misses the four-row separation. |
| Use signed unique PID atoms | Requires a specified target. | Constant-target counterexample. Reconsider only under additional target restrictions. |
| Use another PID | Requires its own definition and a mapping to the same decision. | No transfer from shared exclusions. Test new mappings separately. |
| Keep two informative means | Union counts on the finite support, then two stored numbers. | Gives a uniform upper limit with no reconstruction of the assignment. Selected for the question about summaries. |
| Use the smaller of the two line bounds | Requires row and column shares for each occupied cell. | At least as strong as the fractional weights from $D$. Compute the optimum too if those cells survive. |
| Exploit unique inputs | Count sizes of receiver groups. | Stronger bound when one local label identifies each case. Check this premise in every run. |
| Predict on the two-bit table | Four possible deterministic rules from the received bit. | Use explicit costs for actions. Requires an external cost model for deployment. |
| Test selective identity recovery or a probabilistic fault diagnosis | Requires surviving fields, corruption model, costs and possibly a prior. | A different question. Reopen if fault information becomes available. |

## Three passes over the proof and its checks

**1. Formal correspondence.** [PartitionModel](PartitionModel.lean) fixes finite types, sum, cost and retained mass. It permits empty rows and columns. A table of total one excludes an empty positive support. The sum type keeps row and column labels distinct even when both use the same numbers. A permutation's upper right block is a partial matching. Conversely, complete its selected edges by any bijection of the unused domain and range indices, which have equal finite cardinality. Extra row-to-column edges can only increase mass. Only the forward direction is needed for the upper limit.

[PartitionCell](PartitionCell.lean) proves bounds on the **unnormalized** credit $Kw$ for the guide's weight $w$. [PartitionLine](PartitionLine.lean) divides the proof into all shares at most one half and one large share. The former uses log concavity and the latter a finite sum of logs. [PartitionMatching](PartitionMatching.lean) fills the two diagonal blocks, then uses Mathlib's doubly stochastic matrix theorem. [PartitionProof](PartitionProof.lean) divides credits by the positive $K$, uses both line bounds and converts weighted mass to the displayed inequality. [PartitionLimit](PartitionLimit.lean) formalizes the two counterexamples. [PartitionChecks](PartitionChecks.lean) includes three expanded type checks. The matching statement is existential, not an algorithm for computing a permutation.

**2. Attacks.** The substitutions `log 5` and omission of the sum-one premise fail with the [larger-coefficient](controls/Larger.out) and [omitted-premise](controls/Omitted.out) type errors. Failure of a proof is not evidence that a different proof cannot work. The separate theorem `limit` constructs a single distribution that rules out every larger coefficient for every permutation. The theorem `unnormalised` shows the zero table fails the displayed inequality. If using unnormalized counts instead, the left side must contain the total count in place of one and all masses must use consistent units.

The isolated [axiom control](controls/Axiom.lean.txt) proves a declaration from a new contradiction. Lean accepts it by design. Its [transitive axiom report](controls/Axiom.out) fails the checker. It is never imported into the proof. [Proof.sha256](Proof.sha256) binds the seven proof/check modules, complete printed terms and axioms, three negative inputs and outputs, and the reused metadata reader and reference file. The reader separately tests its own handling of seven corruptions. A self-test or reading the stored hashes alone earns no execution credit.

**3. Recheck.** The two [replays](replay.py) with and without Python optimization produced the same [12 launches](development/kernel.txt). Each used a new directory, seven compilations with warnings treated as errors, one print of all terms, three negative fixtures and the stock fresh checker. The 15 names count 13 steps for the inequality and two for the limits. They exclude helper definitions and unnamed examples. Each listed theorem used only `propext`, `Classical.choice` and `Quot.sound`. The [stock loader](https://github.com/leanprover/lean4/blob/5045d0056413266e57c625dcd7c365b10e377c52/src/LeanChecker.lean#L36-L38) passes the imported constant map to an empty kernel environment. [Lean replay](https://github.com/leanprover/lean4/blob/5045d0056413266e57c625dcd7c365b10e377c52/src/Lean/Replay.lean#L176-L188) skips unsafe and partial constants. It adds [axiom declarations](https://github.com/leanprover/lean4/blob/5045d0056413266e57c625dcd7c365b10e377c52/src/Lean/Replay.lean#L98-L99) as axioms, hence the separate lists.

The executable, loaded release and Mathlib objects, elaborator, tactic execution, proof printer, operating system, observer and trust in the build environment are shared. The checker verifies revisions, the dependency manifest, local proof inputs, outputs and diagnostics. It does not authenticate every imported binary, compare memory against disk or replay the paper in Lean. In particular no proof here identifies every software term with MGW, checks the complete equality classification or certifies any floating-point bound. The [older 4.33 receipts](../../formal/LEAN_4_33_FREEZE_AND_REPLAY.md) have a different scope.

## Development record

Compiler attempts below used stock 4.34.1 with the Mathlib revision in the [instructions](README.md#repeat-the-checks). Use the first successful version of each module. Times are local wall seconds for the individual development invocation. Later verification compiled the entire accepted set again.

| Attempt | Unit and outcome | Seconds | Disposition |
|---|---|---:|---|
| 001 | [Cell](development/001.lean.txt) failed [type and goal checks](development/001.out) | 8.24 | Fix the domain of log concavity and deprecated rules. |
| 002 | [Matching](PartitionMatching.lean) accepted | 8.72 | Keep. |
| 003 | [Cell](development/003.lean.txt) failed [set membership check](development/003.out) | 8.21 | Supply the typed membership explicitly. |
| 004 | [Cell](PartitionCell.lean) accepted | 8.44 | Keep. |
| 005 | [Line](PartitionLine.lean) accepted | 7.70 | Keep. |
| 006 | [Bound](development/006.lean.txt) failed [after the goal closed](development/006.out) | 11.23 | Remove the redundant tactic. |
| 007 | [Bound](PartitionProof.lean) accepted | 14.95 | Keep. |
| 008 | [Limit](development/008.lean.txt) failed [the scalar identity](development/008.out) | 12.40 | Complete the algebra by ring normalization. |
| 009 | [Limit](PartitionLimit.lean) accepted | 2.16 | Keep. |

The proof idea was already exposed. The first full development replay and the two scripted replays share the same sources. Neither these executions nor later publication checks constitute new mathematical candidates. No empirical model was selected by these timings.

**Computational failures.** [N1](application-plan.md) and [N2](application-plan-2.md) defined a retrospective comparison. The first [client](development/N2.rs.txt) failed with a [byte limit](development/N2.out) on [two million rows](development/N2.in). [N3](application-plan-3.md) changed the byte ceiling in a [second client](development/N3.rs.txt). Both builds then hit the [operation ceiling](development/N3.out). No activity comparison passed in either attempt. [N4](application-plan-4.md) requires both refusals, restricts the larger estimates to exactly two binary inputs, two million cases and one constant target and checks one seed group per subprocess. The successful result includes every planned case. An early diagnostic input pipe stopped with its failed consumer and has no completeness credit.

On the grid, both builds agreed with the separately evaluated informative means within $2.50\cdot10^{-16}$ nats. For the network comparisons the largest absolute mean difference was below $2.23\cdot10^{-16}$ nats. These are observed differences in the four informative means. The separate pointwise and other component checks use the stated $10^{-11}$ tolerance. With counts 5, 4 and 3 at source pairs $(0,0),(1,1),(2,0)$ and otherwise zero, each row has a single column. Every informative synergy is exactly zero. The computed mean was $-1.38777878078144568\cdot10^{-17}$ nats. Report it as rounding error, with no clipping or proof of nonnegativity in binary64.

## Does a name change describe a real measurement problem?

A [new test on transfers](robot/RESULTS.md) starts with two records of
the same task. The source paper identifies the two labellings. The
force and torque values check the pairing. An identical measurement
occurred twice. Both assignments were tested. The best common translation
still lost 16 transfers out of 47. Allowing several event types to give the same
position as an answer lost 11. Restricting attention later to the 27 collisions removes
20 easy successes and leaves those same numbers of errors. This is
evidence of different groupings. It is not evidence that the underlying
machine changed its label names or that an error in a live process
went undetected. The [first plan](robot/PLAN.md) and [subgroup plan](robot/APPLICATION.md)
specify what the programs saw. A separate recount checked the original
counts and alternatives. It used the same recordings.

There are three distinct questions. Are the rows about the same
objects? Do two labelings give the same partition after renaming?
Does the receiver have to translate in one direction only? Counts of
labels cannot answer the first. A matching answers the second and row
maxima answer the third. G2 gives a worst allowed mismatch for a best
translation when only the two informative means survive. It cannot
recover that translation. The [image comparison](../recorded-imaging/quantitative/REVIEW.md)
found a case where an alternative entropy calculation gave a much tighter
limit and a second case where that calculation had to refuse. Both
comparisons are retrospective. See the [common challenges](../../evidence/december-review-2026-12-26.md).
