# Mathematical results guide

**Sepehr Mahmoudian · Revised 28 December 2026**

If two sensors report different labels for the same cases, could a change of names fix the discrepancy? Suppose four cases have original labels A, A, B and C. Their codes are 7, 7, 9 and 9. A dictionary can send 7 to A. It cannot send 9 to both B and C. Even the best dictionary gets at least one of the four cases wrong.

**[Work through the definitions](MATHEMATICAL_FOUNDATIONS_2026_11.md)** · **[Current results and applications](MATHEMATICAL_RESULTS_GUIDE_CURRENT.md)** · [All figures](reading/figures.md)

A **one-to-one pairing** uses each label at most once on each side. A **prediction** gives one answer for each code. It can reuse an answer for different codes. For example, split A into 7 and 8 and give B and C their own codes. All original labels are then recoverable by prediction. No one-to-one pairing recovers both copies of A.

![A merge loses a distinction. A split allows recovery in one direction. A change of names alone loses none of the four cases.](assets/figures/renaming.png)

[![Zoom in](assets/zoom.svg)](https://raw.githubusercontent.com/sepahead/pid-rs/main/assets/figures/renaming.png) A merge loses a distinction. A split allows recovery in one direction. A change of names alone loses none of the four cases. [Original figure](audit/research/partition-agreement/figures/renaming.svg)

**What counts as evidence?** The example is constructed. The [robot comparison](reading/robot.md) counts 47 recorded transfers. The full table answers both questions by counting. The [new bound](reading/labels.md) addresses a different situation. Only two information summaries remain and we want an upper limit on the best pairing error. A limit above the tolerance cannot prove failure.

## 1. Reading conventions and semantic firewall

The earlier term **semantic firewall** means that every transfer of a result between methods needs an argument. Before asking which method is better, fix the observation, target, available inputs and cost of a wrong decision. Then ask which quantity each method measures.

**Partial information decomposition** (PID) divides information about a target into contributions from different groups of inputs. A **source** is one input. A **target** is the quantity to predict. The categorical shared exclusions of [Makkeh, Gutknecht and Wibral](https://arxiv.org/abs/2002.03356v5) apply a matching rule to one reference observation. Each group requires every input in it to match. The rule accepts at least one matching group. A row is counted once even if two groups match. Compare the chance of the reference target before and after the match.

For example, consider two independent fair switches. Each pair of settings has probability one quarter. Let the target give both settings in order. With reference 00, either switch matches in 00, 01 and 10. Only 00 has the required target. Its chance rises from one quarter to one third. The ratio is four thirds. The shared amount is the natural logarithm of this ratio, in nats. The joint probability makes the example exact. It says nothing about how many trials are needed to estimate the result.

The continuous density formula of Ehrlich and colleagues uses specified reference measures and scales. The minimum specific information of Williams and Beer and the optimization of Bertschinger, Rauh, Olbrich, Jost and Ay are distinct definitions. The nearest-neighbour method of Kraskov, Stögbauer and Grassberger estimates mutual information. The [comparison of five methods](MATHEMATICAL_FOUNDATIONS_2026_11.md#five-distinct-lanes) states their inputs, operations and assumptions. Use the [corrected diagram](reading/pictures-methods.md) for this comparison. The earlier picture could suggest that an equality is impossible. A particular equality requires its own proof.

### Lattice positions versus audit coordinates

A rule is weaker than a second rule if every match permitted by the second also satisfies the first. The rules form a **lattice**. Each pair has a greatest common lower rule and a least common upper rule. A **cumulative value** includes the contributions from all rules below it and its own contribution. An **atom** is the part that remains after subtracting the individual contributions strictly below the rule, once each.

For each rule, keep the cumulative value and the atom. Each has an informative part, a misinformative part and their signed difference. These are six related quantities per rule. The earlier term **audit coordinate** means one of those six quantities at a specified rule.

![Three inputs have 18 rules and six reported quantities per rule. Four inputs have 168 monotone rules before removing the two constant answers.](assets/figures/audit-coordinate-crosswalk.png)

[![Zoom in](assets/zoom.svg)](https://raw.githubusercontent.com/sepahead/pid-rs/main/assets/figures/audit-coordinate-crosswalk.png) Three inputs have 18 rules and six reported quantities per rule. Four inputs have 168 monotone rules before removing the two constant answers. [Original figure](audit/formal/latex/figures/sxpid3-source-marginal-and-bounded-audit/audit-coordinate-crosswalk.svg)

The [counting argument](MATHEMATICAL_FOUNDATIONS_2026_11.md#lattice-positions-versus-audit-coordinates) and [full example](reading/counts.md) explain why 108 is a report length and 166 is a number of rules. The [formal check](audit/formal/sxpid3-count-intervals/README.md) begins with count bytes and 108 mathematical items. A file containing those items still needs a correct reader. [What can fail](reading/precision.md)

## 2. Result map

For a decision with a physical consequence, start with the
[command that a simulator received](reading/recovery.md) or
[what happened when an imitation rule took control](reading/readout.md).
The first asks which records suffice to recover a command. The second
tests a training objective derived from the disagreement bound. Read
the [application comparisons](audit/research/result-map/APPLICATIONS.md)
for the assumptions and simpler rules.

The [complete foundations](MATHEMATICAL_FOUNDATIONS_2026_11.md#2-result-map) give the nine original questions, the six related studies, assumptions, calculations, sources and limitations. The [current statement guide](reading/scope.md) groups 103 selected statements by question. The project gives derivations for 99, including 12 also labelled as prior work. There is no verified total of distinct results across all reports. Use the [reading index](READING_INDEX.md) for the individual reports.

| What do you need to decide? | Start here |
|---|---|
| Which contribution can be negative? | [Matching and subtraction](reading/start.md) |
| Do observed proportions approach the intended value? | [Finite alphabets](MATHEMATICAL_FOUNDATIONS_2026_11.md#32-fixed-finite-alphabet-plug-in-convergence) and [a change of support](MATHEMATICAL_FOUNDATIONS_2026_11.md#33-support-change-tolerant-averaged-sx-continuity) |
| Can observations share input rows? | [Dependence groups](MATHEMATICAL_FOUNDATIONS_2026_11.md#41-dependency-color-concentration) |
| Is the sign exact for the supplied counts? | [Integer products, signs and error limits](reading/precision.md) |
| What if the inputs have three components? | [Which entries use the third component](reading/counts.md) |
| What does the program round? | [Arithmetic on stored values](MATHEMATICAL_FOUNDATIONS_2026_11.md#52-represented-binary64-and-quantizer-assurance) |
| What happens at a tied neighbour distance? | [Neighbour counts and the boundary of the proof](reading/methods.md) |
| Can we replace categories by shrinking regions? | [The conditions and a counterexample](#a-proved-population-level-transfer-and-why-it-stops-there) |
| What does a short sequence of rows measure? | [The two denominators in the row experiment](MATHEMATICAL_FOUNDATIONS_2026_11.md#71-a-row-experiment-whose-mean-approaches-an-mgw-atom) |

### A proved population-level transfer, and why it stops there

A ball is a neighbourhood of a point with a specified radius. For two continuous sources, compare the probabilities of falling in either source ball with and without a target restriction. A shared point belongs to the union once. To replace the union by a sum at leading order, the argument must control both overlaps.

A bound on the joint density of the three variables near the tested triple only controls the overlap near that target. The unrestricted source overlap integrates over **all** target values. In the [worked counterexample](MATHEMATICAL_FOUNDATIONS_2026_11.md#a-proved-population-level-transfer-and-why-it-stops-there), the full density is bounded near the tested triple and diverges elsewhere. The source overlap can have the same order as one source ball. The resulting limit is different. This corrects the ambiguous scope in the earlier text. It gives no accuracy guarantee for a fitted estimator.

## Which edition should I cite?

- For current calculations cite the [revised foundations](output/pdf/mathematical-foundations-reader.pdf) and [current results](output/pdf/mathematical-results-guide-current.pdf). Include the exact repository revision. Cite the defining authors of each method. [Software citation](CITATION.cff)
- For the earlier wording see the [September print](output/pdf/mathematical-results-guide.pdf), [September input](MATHEMATICAL_RESULTS_GUIDE_2026_09.md.in) and [November input](MATHEMATICAL_FOUNDATIONS_2026_11.md.in). These earlier versions do not include the corrections above or the later checks of the 108 values.
