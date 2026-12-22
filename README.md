<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="assets/logo-dark.svg">
    <img alt="pid-rs logo" src="assets/logo-light.svg" width="200">
  </picture>
</p>

<h1 align="center">pid-rs</h1>

Author: **Sepehr Mahmoudian**. See [authorship and citation](AUTHORSHIP.md).

<p align="center">
  <strong>Shared-exclusions partial information decomposition and mutual-information estimators in Rust.</strong>
</p>

**[Mathematical results and proof records](#what-the-counts-mean)**

- **93 selected statements** include 33 theorems, 45 propositions, 5 lemmas and 10 corollaries.
- **77 have a project derivation without a prior-result label**. They include 25 theorems, 39 propositions, 4 lemmas and 9 corollaries. This count does not establish priority.
- **8 have a formal part checked, 28 have an execution record and 6 have both**. The finite-alphabet Lean project separately contains 246 named theorems among 339 declarations, including intermediate steps.

**What information does a sensor add, and when does it change a decision?**
pid-rs is a safe Rust library with Python bindings for partial information decomposition (PID) and mutual information. A **source** is an input, such as a touch reading. A **target** is the quantity to explain, such as contact with an object. Mutual information measures how much the observations tell us about the target on average. For two sources, PID separates what the sources share, what each contributes alone and what they contribute together.

The [Mathematical Results Guide](MATHEMATICAL_RESULTS_GUIDE_CURRENT.md) ([PDF](output/pdf/mathematical-results-guide-current.pdf)) and [technical reports](READING_INDEX.md) connect proofs to [simulated neural responses](#simulated-neural-responses-and-recorded-movement), [recorded sensor data](#how-many-people-are-in-a-room) and [proposed tests for embodied agents](audit/research/embodied-sensor-utility/OVERVIEW.md).

In two [gripper models](#why-the-new-mathematics-and-statistics-matter) built in pid-rs, all four average contributions under the definition of [Makkeh, Gutknecht and Wibral](https://doi.org/10.1103/PhysRevE.103.032149) agree. Suppose the controller stores only the contact rate among cases that match either sensor reading. At the stated costs, only one model still permits the best decision for every input pair.

In the [placement example](PID_SENSOR_PLACEMENT_AND_GALADRIEL_GUIDE.md#42-when-can-greedy-selection-miss-the-best-sensors), buying the most informative sensor first leaves 24 errors in 64 cases. Three other sensors together make no errors. Direct counts show why. The [replay and limits](audit/evidence/placement-and-editions-2026-12-21.md) distinguish this example from the three offline Galadriel studies. No field deployment follows from these counts.

[Proof register](audit/research/result-map/LEAN.md) · [Limits of the evidence](KNOWN_LIMITATIONS.md)

[Start from source](#run-the-examples-from-this-revision) · [Run the categorical example](#categorical-data-is-not-numeric-data) · [Use Python](#python) · [Choose an estimator](#capabilities) · [Check assumptions](#scientific-cautions) · [Find a proof or data set](#read-use-or-continue-the-project) · [All reports by question](READING_INDEX.md) · [Resume work](SESSION_HANDOFF.md)

## What pid-rs adds to shared exclusions

**A gripper stores one number. What can its controller do with it?** For each pair of touch and motor current readings, select all cases that match either reading. Count each case once. The stored number is the fraction of these cases with contact. This is the probability used by the categorical shared exclusions of [Makkeh, Gutknecht and Wibral (MGW)](https://arxiv.org/abs/2002.03356v5).

The project constructed two populations, P and Q. In each, 102 cases have equal probability. Touch has two states and current has three levels. Each of six input pairs occurs 17 times. List all three current levels for the first touch state, then repeat for the second state. The contact counts are `9, 8, 1, 16, 1, 10` in P and `16, 1, 1, 9, 8, 10` in Q. Each matching pool has 51 cases with the same touch plus 34 with the same current, less 17 counted twice. For example, the first report in P is `(9 + 8 + 1 + 16) / 68 = 1/2`.

The numbers of contacts per pair are the same up to a change of order. A controller that sees the pair can therefore attain the same minimum cost in both populations for any common finite set of actions and any finite cost that depends only on action and contact.

**Once the controller keeps only the number, the choice of rule matters.** Charge three units for missing contact, two for a false alarm and zero for a correct decision. Each controller knows its own population. The table gives total cost over 102 cases. Lower is better.

| Information available | Rule | P | Q |
|---|---|---:|---:|
| No reading | Always report contact | 114 | 114 |
| Touch alone | Best action for each touch value | 102 | 102 |
| Motor current alone | Best action at each current level | 78 | 78 |
| Both readings | Best action for each pair | 56 | 56 |
| Stored number | Act as if it were the true probability. Report contact at or above 2/5 | 120 | 131 |
| Stored number | Choose the best single increasing threshold | 89 | **85** |
| Stored number | Choose the best action for each distinct number | **72** | 78 |

A simple comparison matters here. Current alone costs 78. That beats both increasing thresholds and ties the lookup for Q. If the interface permits any number, the full probability of contact has only five possible values in either model and attains 56. The cost of the restriction comes from **which** number is stored.

Why does the ranking change? In P, the smaller report 19/68 has contact rate 8/17. The larger report 35/68 has contact rate only 1/17. A lookup can report contact for the smaller number alone. An increasing threshold cannot. Let $p$ be the probability of contact given the information used. Reporting contact costs $2(1-p)$ in expectation. Silence costs $3p$. Thus the cutoff is $2/5$, with a tie resolved in favour of reporting contact.

**The distinction also matters for information.** Log loss is the negative natural logarithm of the probability assigned to the actual outcome. The average saving over the overall contact rate is signed MGW redundancy when the controller uses the stored probability directly. It is mutual information when the controller uses the actual contact rate at each stored number. Values below are in nats per case.

| Mean saving relative to the prior | P | Q |
|---|---:|---:|
| Use the stored probability | −0.000650 | +0.000680 |
| Use the contact rate for each number | 0.171332 | 0.166253 |
| Loss due to the discrepancy between these two probabilities | 0.171982 | 0.165573 |

P gives a worse probability forecast but retains more information. In fact, a conversion of P's numbers reproduces Q's joint distribution of reports and contact without seeing the contact label. The conversion changes the order of the numbers. This explains why a free choice of action can do at least as well in P, even when a threshold does worse.

Blackwell's comparison of experiments, as given by [Rauh and colleagues, Theorem 1](https://arxiv.org/pdf/1701.07602v3#page=2), and [Bröcker's decomposition of forecast scores](https://arxiv.org/abs/0806.0813v2) supply the general principles. **The project adds the conversion, the exact cost ranges and a test of rounding** for these pooled forecasts. The [calculation](audit/research/sensor-decisions/decoding.py) tries all 32 and 16 lookup rules and all six and five increasing thresholds. The [Rust comparison](audit/research/sensor-decisions/compiled.py) checks the information values. The [direct calculation](scripts/check-reader-examples.py) recalculates both tables from labelled cases. Direct scoring also answers the cost question. These are models. Test a fitted controller on new episodes at the precision of the device.

[Counts and derivation](audit/research/sensor-decisions/README.md#which-number-should-the-controller-keep) · [Illustrated guide, pages 42–48 and 52–55](output/pdf/mathematical-results-guide-current.pdf) · [Checks and adverse examples](audit/research/sensor-decisions/REVIEW.md#decision-rules-on-13-december)

### Why the new mathematics and statistics matter

A labelled table tells us which actions cost least **on that table**. It leaves three questions open. Can we tell which details of a table matter? Does a rule work for an entire class of systems? Does an observed difference hold for the population?

**Which details matter?** The two models above have the same entropies for every subset of variables and the same two-source results under both Williams–Beer and the optimization of Bertschinger and colleagues. The project examples prove that these summaries cannot determine the sign of the log saving for this particular matching rule. The MGW definition gives that saving directly.

A second pair of [24-case models](audit/research/sensor-decisions/README.md#which-decision-survives-storage) shows the limit. Even all four mean MGW atoms agree. Now charge **one unit for a miss and four for a false alarm**. The new threshold is $4/5$. The full pair costs 8 in each model. The best lookup costs 10 in A and 8 in B. In A, one report mixes two contacts in two cases with four contacts in six. Separate decisions cost 0 plus 4. A common decision costs at least 6. With the earlier costs of three and two, the pair and the lookup each cost 9 in both models. Check the loss and the contact rate at each stored value.

**When does matching help?** The [project proof](MATHEMATICAL_RESULTS_GUIDE_CURRENT.md#how-many-readings-must-match) uses a known coefficient. Select groups of inputs so that together they cover all inputs. Count the selections with an odd number of groups and subtract the count with an even number. Suppose that the target is independent of each vector obtained by deleting one input. A negative coefficient gives a negative average log saving if the full input is informative. Zero gives zero. One and two give positive savings for an informative full input. At three or above either sign is possible. This is the cumulative MGW value at the matching rule. For two inputs and a binary target, an increasing threshold on the probability from either match then cannot beat the best constant. With four independent fair bits and their parity as target, requiring at least one, two, three or four matches makes majority prediction wrong, right, wrong and right. The proof also explains how a better logarithmic score can increase decision cost.

**Can a smaller decomposition bound a larger one?** [Ehrlich and colleagues (2023)](https://arxiv.org/abs/2209.10438v2) weight each atom by the smallest number of inputs in one of its groups. This gives a measure called representational complexity after division by the total information. In the [new examples and proof](MATHEMATICAL_RESULTS_GUIDE_CURRENT.md#how-many-neural-readings-must-be-kept-together), the inputs are grouped into tuples without losing a value. Total mutual information is positive. Both published comparisons can fail with signed categorical MGW atoms. Four equiprobable cases give 0.939614 against a proposed lower bound of 1. Fourteen give 2.155317 against an upper bound of 2. The replacement uses the informative and misinformative parts separately. It can settle a question or leave it open. This [version-specific analysis](audit/research/sensor-decisions/EXTENSION.md) has no recorded confirmation from the authors or publisher. It does not reassess their network measurements.

**What can a sample establish?** The [statistical argument](#categorical-sxpid-under-a-dependency-coloring-new-project-analysis) combines a frequency bound for dependent observations with the project's estimate of how the atoms change when probabilities move. In the same 30,000-row example it distinguishes independent trials from repeated copies. The sign guarantee depends on the sampling plan. The exact table alone cannot supply it.

The proofs and [replay](audit/research/sensor-decisions/EXTENSION.md) use the stable two- through four-source Rust calculation as a check. The new rules and bounds are offline derivations. They add no estimator or public interface. [What pid-rs enabled and what still needs measurement](MATHEMATICAL_RESULTS_GUIDE_CURRENT.md#what-did-the-additional-mathematics-change)

### Other decisions that need different tests

| Question | What the project adds | Why it matters |
|---|---|---|
| Does a higher synergy value mean better prediction? | [Sharp bounds for a symmetric response](audit/research/symmetric-response/README.md) with an exact proof of how the difference changes | The two definitions can differ by about 0.415 bits while the best single input predicts as accurately as the pair. Even identical averaged decompositions can hide different costs. |
| Can a controller pool trials matching either input? | [A sign reversal with as few as five occupied pairs](audit/research/sensor-decisions/README.md). The minimum assumes a binary target, equal pairwise distributions and equal optimal full-input risks for every finite loss on actions and target labels. | The Williams–Beer minimum and the optimization of Bertschinger, Rauh, Olbrich, Jost and Ay agree across populations. Signed MGW redundancy shows that pooling reduces mean logarithmic loss in one and increases it in the other. Direct scoring also decides this question. |
| Is the sign reliable beyond the observed table? | [A worked finite-sample bound](audit/research/sensor-decisions/README.md#can-30000-observations-settle-the-sign) that allows empty cells and specified dependence | A positive MGW synergy passes the fixed 95% sign check for 30,000 independent binary trials. Storing 10,000 trials three times gives the same table and leaves the sign unresolved under this bound. |
| Can a rare event or rounding hide a contribution? | [Exact products and a proof for every entry of a three-source report](audit/formal/sxpid3-count-intervals/README.md) | Check the sign on the supplied counts, even when terms nearly cancel. The proof does not certify the compiled program or settle sampling error. |
| Where should another sensor go? | [A recovery test using intersections of surviving sensor groups](audit/research/sensor-decisions/README.md) | A third copy can correct a hidden error while adding zero clean information. The conclusion needs a justified set of possible readings and faults. |

## How the mathematical results fit together

Start with the quantity to explain, the observations and the decision. The first map groups 93 selected mathematical statements, including prior results. The letters carry over to the applications. Each arrow gives a reading direction. The [topic register and sources](audit/research/result-map/README.md) explain the scope. The [formal dependency graph](audit/formal/sxpid3-count-intervals/DEPENDENCIES.md) gives proof dependencies for the count and interval work.

![From categorical matches or continuous reference measures to ten groups of mathematical results](audit/research/result-map/research-routes.svg)

![How neural trials, robot measurements, sensor placement, control and continuous signals use the results](audit/research/result-map/research-decisions.svg)

### What the counts mean

The [register](audit/research/result-map/topics.json) selects one title for each statement. A theorem states a main result. A proposition states another result. A lemma is a step used in a proof. A corollary follows from another result. A title can have several [evidence labels](audit/research/result-map/README.md).

| Selection in this revision | Theorems | Propositions | Lemmas | Corollaries | Total |
|---|---:|---:|---:|---:|---:|
| All selected statements, including prior work | 33 | 45 | 5 | 10 | 93 |
| Project derivation without a prior-result label | 25 | 39 | 4 | 9 | 77 |
| With a formally verified part | 3 | 5 | 0 | 0 | 8 |
| With an execution record | 9 | 15 | 0 | 4 | 28 |

Read each row separately. The last two rows share 6 statements. Of the 15 entries marked as prior results, the project also derives 12. One further entry records a bounded counterexample. Five entries in all carry the counterexample label. A project derivation can prove a known fact again. A proof in Lean covers the stated mathematical model. Tests of a program and checks with a logical solver have their own scope.

One [Lean project on finite alphabets](audit/formal/LEAN_4_33_FREEZE_AND_REPLAY.md#replay-and-nonclaims) has **246 named theorems** in eight modules. They are part of [339 declarations](audit/research/result-map/LEAN.md), which also include 84 definitions, 7 inductive types, a structure and an abbreviation. They include steps in longer proofs. The [detailed count](audit/research/result-map/README.md#how-to-count-the-results) separates these steps, named bounds, counterexamples and solver checks.

**What do these results let us check?**

- [Matching rules](audit/formal/lean-sx-dnf-order/EXPOSITION.md) tell us when one pattern of sensor matches implies another. [Forecasts and decisions](audit/research/sensor-decisions/README.md) separate a gain in logarithmic score from a reduction in the least expected cost.
- [Bounds for categorical data](READING_INDEX.md#which-conclusions-survive-sampling) allow a previously empty cell to acquire probability. A separate sampling bound allows dependence when the rows can be divided into specified groups of independent observations.
- [Exact integer products](audit/formal/EXACT_LOG_PRODUCT_SXPID2_ASSURANCE.md) can settle a sign on an observed count table. For [selected sums](MATHEMATICAL_FOUNDATIONS_2026_11.md#52-represented-binary64-and-quantizer-assurance), the code adds the stored 64-bit floating-point inputs exactly in any order, then rounds once. The inputs can already contain error.
- [Continuous examples](READING_INDEX.md#when-the-inputs-are-continuous) require a choice of scale and reference measure. The [hyperbolic result](MATHEMATICAL_FOUNDATIONS_2026_11.md#a-proved-population-level-transfer-and-why-it-stops-there) gives a limit as neighbourhoods shrink under stated density assumptions. The experimental hyperbolic estimator measures pairwise mutual information only.

## Method provenance and claim boundary

**New in pid-rs** identifies a derivation, example, test, implementation or measurement made here. Establishing scientific priority requires a separate study of earlier work. The [method catalog](METHODS.md) and [machine-readable version](method-catalog.json) distinguish published definitions, combinations of methods, project tools, external comparisons and unsupported requests.

The Rust core uses natural logarithms. A unit of information is a nat. Python calls the same core. Choose the model from the measurement process.

- **Categorical shared exclusions (SxPID).** One observation records all source states and the target
  together. A distinct joint tuple is a key. Its count divided by the number of observations
  gives its empirical probability mass. These masses form the probability mass function (PMF).
  Choose a query and a collection of source groups. An observation matches if it agrees with the query
  on every source in at least one group. At an observed complete state, the informative term is
  minus the natural logarithm of the fraction of matching rows. For the misinformative term, use
  the matching fraction among rows with the observed target. Subtract the second term from the
  first to obtain the signed shared information. [Four observations worked by hand](TERMINOLOGY.md#from-four-observations-to-one-information-value) · [Shared exclusions, Williams–Beer and direct class choices on the same robot records](audit/research/robot-wrist-slope-signs/EXPOSITION.md#what-changes-with-a-different-definition-of-shared-information) · [Makkeh, Gutknecht and Wibral (2021)](https://doi.org/10.1103/PhysRevE.103.032149)
- **Continuous shared exclusions.** The experimental estimator counts nearby rows in the union of
  source neighbourhoods. The relative source scales affect the quantity. State those scales and
  the population support assumptions before use. The feature is off by default.
  [Ehrlich et al. (2024)](https://doi.org/10.1103/PhysRevE.110.014115)

Mutual information (MI) measures dependence between two variables. The separate estimator of
Kraskov, Stögbauer and Grassberger (KSG) selects nearby rows by distance. The stable report uses
Chebyshev distance, the largest absolute coordinate difference. In the two-source continuous
decomposition (PID2), three KSG estimates pair the target with source 1, source 2 and the two
sources together. The redundancy estimate comes from the continuous shared-exclusions estimator.
[Kraskov et al. (2004)](https://doi.org/10.1103/PhysRevE.69.066138) ·
[Method definitions](METHODS.md)

[Schick-Poland and colleagues](https://arxiv.org/abs/2106.12393) give a more general formulation using measures. This library supplies no general estimator for arbitrary mixtures of labels, real values and singular distributions. Williams and Beer's minimum specific information and the [optimization of Bertschinger, Rauh, Olbrich, Jost and Ay (BROJA)](https://doi.org/10.3390/e16042161) answer different questions. Do not mix their contributions with MGW values.

For two sources $S_1,S_2$ and target $T$, write $I$ for mutual information. The four signed contributions, or **atoms**, are redundancy $\mathrm{Red}$, two unique contributions $\mathrm{Unq}$ and synergy $\mathrm{Syn}$. For a fixed categorical distribution they satisfy

$$
I(S_1,S_2;T)=\mathrm{Red}+\mathrm{Unq}(S_1)+\mathrm{Unq}(S_2)+\mathrm{Syn}.
$$

A `SxPointwiseAtom` belongs to one occupied complete state and one position in the decomposition. A position specifies a collection of alternative source groups. An `SxAveragedAtom` weights each pointwise value by that state's relative frequency. Repeated rows affect the weights. Unseen states have weight zero. This calculation applies no correction for sampling bias.

Both types store the informative and misinformative parts. Each is nonnegative in exact arithmetic. The method `net_nats()` subtracts the second from the first. A negative mean says which part is larger in magnitude. It does not count misleading events or identify a fault. Keep the signs. For near cancellation, check numerical error before interpreting the sign.

Keep the position, the complete state for a pointwise value and the exact supported `SxAtomInterpretation` revision. Record source order, target, units, array sizes and input hashes. A lone number cannot supply these details. The categorical calculations use 4, 18 and 166 positions for two, three and four sources. [Lyu, Clark and Raviv (2026)](https://doi.org/10.1103/8rzp-w5z1) discuss separate limits on consistency across subsystems.

## Run the examples from this revision

Use one checkout for the examples, library and Python bindings. Record the commit and any local changes before running them. The workspace requires Rust 1.89 or later.

```bash
git rev-parse HEAD
git status --short
cargo run --locked --release -p pid-core --example discrete_sxpid
```

To use the Rust snippets in another project, set the dependency revision to that full commit ID as shown in [source use](#source-use-and-registry-status). An ID alone cannot reproduce uncommitted changes. The [July review tag](https://github.com/sepahead/pid-rs/blob/a9a275157237999c8da6ab813130d74f6113dec9/README.md) has its own instructions. It predates the `net_nats()` method, the office example and Python's `software_identity()`.

## What the signed categorical results add

The two grippers have equal source–target tables for each sensor. Williams–Beer and BROJA therefore tie across these populations. The MGW value distinguishes the log losses of the specified pooling rule. This application explains **which probability** the signed quantity scores. It gives no general ranking of decompositions.

### Simulated neural responses and recorded movement

- **Simulated neuron.** In 651 stimulus settings, record basal and tuft input counts in groups of 100. Add one bit to say whether the original basal count was larger. The most frequent spike class in each group gives 486 correct labels with or without the bit. The bit adds 0.011554 nats per setting. MGW assigns −0.059624 nats to the bit alone. Four positive terms offset this value. Williams–Beer assigns the gain to all three inputs together. On withheld levels the bit improved log loss for both splits at width 100 and worsened it at width 50. [Counts and predictions](audit/research/dendritic-stimulus-resolution/README.md)
- **Recorded robot wrist motion.** For task LP4, the most frequent label gives 72 correct out of 117 with neither, either or both trend signs. Given torque, force adds 0.017518 nats per episode. The unique contribution of force is zero under Williams–Beer and −0.000415 nats under MGW. A larger joint contribution offsets the negative value. These are counts from the same episodes. [All five tasks](audit/research/robot-wrist-slope-signs/EXPOSITION.md)
- **A test with a known answer.** Use the force trend itself as target and first source. Keep a constant middle source and torque trend last. Force now predicts all 117 labels. Torque adds zero conditional mutual information. Yet two MGW terms are −0.244337 and +0.244337 nats. A program that replaces every term by zero fails this test. [Exact count check](audit/research/robot-wrist-copied-target/README.md) · [Earlier noisy-copy example, section VI.C](https://arxiv.org/pdf/2002.03356v5#page=11) · [When all five terms vanish](audit/research/categorical-third-source-budget-sharpness/independent/copy-target/COPY-TARGET.md)

### How many people are in a room?

The [room study](audit/research/recorded-light-and-motion/README.md) uses 10,129 timestamped rows from [Singh and Chaudhari](https://doi.org/10.24432/C5P605). The light bit is one above zero lux. Keep both passive infrared readings as separate bits. The target has four possible occupant counts, from zero to three. Each model starts with half a count per class at each input. Fit on the first two dates. Compare the most likely class on each of the 5,888 later rows, with ties going to the smaller count. Light alone gets 5,594 right. Light and two motion bits get 5,738 right. Mean log loss falls by 0.144921 nats per row. No later row has exactly one occupant. These are simultaneous classifications, with no test of that class on the later dates.

Direct scoring measures this change. The [companion calculation](audit/research/signed-motion-marginal-envelopes/README.md) asks what can be proved **without** the third reading. The two motion bits and the target alone bound how much the signed allocation must change if both bits are replaced by constants. The bound is sharp if any third reading is allowed. The two studies reuse one recording.

### Occupancy in an office

The [recorded office-sensor example](audit/evidence/real-occupancy-sensors-example-2026-09-08.md)
([standalone PDF](output/pdf/recorded-office-sensors.pdf))
uses 20,560 measurements from the University of California, Irvine repository. It fits light and CO₂ bins on training data, calculates categorical
MGW atoms, and compares MI, conditional mutual information (CMI) and fixed prediction scores. Its worked count calculation shows
why signed contributions matter and why positive synergy alone cannot justify another sensor.
The binary occupancy target produces an explicit refusal from the continuous estimator. On the later 9,752 minutes, adding CO₂ to light increased mean log loss. The gain rounded from the counts is **−0.003318968 nats per minute**. Adding the three rounded terms printed in the original display gives −0.003318969. A different calculation sets every carbon dioxide label to a constant. The sum of the four absolute changes in the signed contributions rounds to 0.911417033 nats from the counts and 0.911417034 from the previously printed contributions. [Count calculation and prediction rules](audit/evidence/occupancy-fixed-predictor-loss-decomposition-2026-09-10.md)
A reproduced follow-up uses MGW's source-matching union as a forecast. It has worse log loss
and Brier score than light alone and joint matching on all three inspected recordings.
The report retains the five-rule comparison and portable calculator; no predictive advantage
from PID is established.

For the [Rust office example](crates/pid-core/examples/occupancy_sensors.rs), follow the [source instructions](#run-the-examples-from-this-revision). Download the three files from [UCI Occupancy Detection](https://doi.org/10.24432/C5X01N), then run:

```bash
cargo run --locked --release -p pid-core --features experimental-continuous \
  --example occupancy_sensors -- DATA_DIRECTORY
```

## Capabilities

| Area | Implemented surface |
|---|---|
| Continuous MI | KSG mutual information with exact Chebyshev neighbour queries and strict-radius marginal counts. |
| Continuous shared exclusions | Default-off experimental $I_\cap^{\mathrm{sx}}$ redundancy and PID2; partial/full continuous PID3 are separately labelled research surfaces. |
| Empirical categorical SxPID | `discrete_sxpid2`, `discrete_sxpid3`, and `discrete_sxpid_n` (2–4 sources), with direct empirical-PMF pointwise and averaged signed atoms. |
| Explicit quantization | Reusable fitted equal-width quantization followed by categorical SxPID or $I_{\min}$ for a declared quantized estimand. |
| Alternative discrete PID | Williams–Beer $I_{\min}$ via explicit empirical-PMF APIs. This is a different measure; do not pool its atoms with $I_\cap^{\mathrm{sx}}$. |
| Screening and diagnostics | Shannon invariants with typed defined/undefined normalized-ratio states, intrinsic dimension, distance concentration, sampled four-point delta summaries, and the `exp0` diagnostic program. |
| Preprocessing | Explicit constant-column policies, fitted-state/training hashes, standardization, principal component analysis (PCA), CountSketch projection, seeded observation-noise sensitivity, and supervised partial least squares (PLS). |
| Observation-noise provenance | Experimental typed Rust declarations and application reports for added Gaussian noise. No Python or run-log schema 2 exposure exists. |
| Resampling/inference | Declared moving-block resampling distributions, random-origin nearest-neighbour (kNN) subsample diagnostics, typed permutation/surrogate nulls, complete failure outcomes, and records of the Benjamini–Hochberg and Benjamini–Yekutieli adjustments. |
| Reproducibility | Seeded random number generation, serial/parallel identity tests, structured estimator reports, typed package-safe software identity, and bounded `pid-runlog` replay/consistency checks. |
| Python | A maturin/PyO3 module with a stable default namespace and an explicit experimental build feature. |

## Categorical data is not numeric data

The categorical SxPID entry points take `DiscreteMatRef` labels. They evaluate the empirical PMF
directly in binary64; this is not a claim of population-exact atoms. Only equality of complete
rows matters;
`0`, `1`, and `100` are three categories, not points on a number line. Sparse, negative (after
Python-side dense encoding), and non-monotone labels therefore do not change the mathematical
result under a bijective relabeling.

```rust
use pid_core::stable::categorical::discrete_sxpid2;
use pid_core::DiscreteMatRef;

fn main() -> Result<(), pid_core::PidError> {
    let s1_data = [0, 0, 1, 1];
    let s2_data = [0, 1, 0, 1];
    let t_data  = [0, 1, 1, 0]; // XOR
    let s1 = DiscreteMatRef::new(&s1_data, 4, 1)?;
    let s2 = DiscreteMatRef::new(&s2_data, 4, 1)?;
    let t = DiscreteMatRef::new(&t_data, 4, 1)?;
    let pid = discrete_sxpid2(s1, s2, t)?;
    assert!((pid.red.net_nats() - (2.0_f64 / 3.0).ln()).abs() < 1e-14);
    assert!((pid.syn.net_nats() - (4.0_f64 / 3.0).ln()).abs() < 1e-14);
    println!("Red={:.4} Syn={:.4}", pid.red.net_nats(), pid.syn.net_nats());
    Ok(())
}
```

On this exclusive-or (XOR) table the target is one exactly when the bits differ. At each query three rows match at least one bit. Only one of those rows has the observed target, whose prior probability is one half. Thus the mean redundancy is $\ln(2/3)$ nats. Neither input alone tells us anything about the target. Each unique term cancels the redundancy. The pair tells us $\ln 2$ nats, so synergy is $\ln 2+\ln(2/3)=\ln(4/3)$ nats. The example prints `Red=-0.4055 Syn=0.2877`.

The distinction from $I_{\min}$ is concrete on the two-bit COPY of independent fair sources,
$T=(S_1,S_2)$: categorical SxPID assigns redundancy $\ln(4/3)$ nats, while $I_{\min}$ assigns
$\ln 2$
nats. The identity axiom of
[Harder, Salge & Polani (2013)](https://doi.org/10.1103/PhysRevE.87.012130) instead requires
redundancy equal to $I(S_1;S_2)$, which is zero for these independent sources. This tests that named
axiom, not every PID axiom; properties established for a functional in its defining paper and
broader PID desiderata should be stated separately.

A physical rule can turn a measured quantity into categorical states. For example, the sign of
a force trend gives the three states negative, zero and positive. The direct categorical function
takes those labels. Its atoms describe the encoded readings. Record the rule, its boundary
cases and any data used to choose it. [Worked sensor example](audit/research/robot-wrist-slope-signs/EXPOSITION.md)

If the readings are numerical, fitting a binning rule changes the question. Here
each column has separate training endpoints 0 and 1. Two equal bins put values
below 0.5 in the first bin and above 0.5 in the second. None of the four new
rows meets the boundary. Their **labels** give the same XOR table. The calculation
therefore recovers the categorical redundancy. It gives no continuous PID estimate.

```rust
use pid_core::stable::quantized::{
    fitted_quantized_sxpid2, EqualWidthQuantizer, QuantizerConfig,
};
use pid_core::MatRef;

fn main() -> Result<(), pid_core::PidError> {
    let endpoints = [0.0, 1.0];
    let fit = || EqualWidthQuantizer::fit(
        MatRef::new(&endpoints, 2, 1)?, 2, QuantizerConfig::default(),
    );
    let (a, b, t) = (fit()?, fit()?, fit()?);
    let s1 = a.transform_with_report(MatRef::new(&[0.1, 0.2, 0.8, 0.9], 4, 1)?)?;
    let s2 = b.transform_with_report(MatRef::new(&[0.2, 0.7, 0.3, 0.8], 4, 1)?)?;
    let target = t.transform_with_report(MatRef::new(&[0.3, 0.9, 0.6, 0.1], 4, 1)?)?;
    let result = fitted_quantized_sxpid2(&s1, &s2, &target)?;
    assert!((result.pid.red.net_nats() - (2.0_f64 / 3.0).ln()).abs() < 1e-14);
    Ok(())
}
```

Quantized results depend on the bin count and numeric scaling. The composed result embeds all three
quantization reports—including exact edges, separate domain-tagged training-input,
transform-input, and categorical-output hashes, out-of-range policy, and occupancy—alongside the
PID and observed cardinalities.

Each report separates requested nominal labels, labels with at least one finite-binary64 preimage
under the fitted map, and labels actually observed in this transform call. Structural collapse and
reachable-but-unobserved cells are reported separately; map reachability is not population support,
positive probability, or evidence that the bin count is scientifically adequate. Interior edges
are overflow-safe, finite, in range, and nondecreasing, but adjacent representable endpoints can
still collapse nominal bins.

For categorical shared exclusions the program rounds each weighted product.
It adds the represented products exactly within each component. It rounds
each sum to binary64, nearest with ties to even. It then subtracts the two
rounded sums. Pointwise Möbius inversion still uses compensated summation.
The separate two-source Williams–Beer and continuous PID2 synergy calculations
each reduce four represented operands in one sum. The order guarantee
requires the same operands. The [three-row test](audit/research/sensor-decisions/EXTENSION.md#what-does-exact-mean-for-a-signed-average)
gives zero synergy in the empirical law and a small negative software result.
Use an exact sign calculation before interpreting such a residual.

The complete bit-width and rounding derivations, scoped counterexamples, rejected
pointwise/$I_{\min}$ PID3 transfers, cost model, oracle boundary, practical examples, and migration
guidance are documented in the [numerical-assurance note](NUMERICAL_ASSURANCE.md) and its checked
[PDF projection](output/pdf/numerical-assurance.pdf).

Those SHA-256 preimages are reproducible outside Rust. Their NUL-terminated domains are
`pid-rs/quantizer/training-input/f64-bits-le/v1\0`,
`pid-rs/quantizer/transform-input/f64-bits-le/v1\0`, and
`pid-rs/quantizer/categorical-output/u128-le/v1\0`. Append `nrows` then `ncols` as little-endian
`u128`; append input matrices as row-major `f64` bit patterns in little-endian `u64`, or categorical
labels as row-major little-endian `u128`. The final `\0` denotes one zero byte, and no other
separator or text encoding is present. The canonical contract and fixed vectors are in the
[`pid-core` README](crates/pid-core/README.md).

## Continuous quickstart

Suppose that an input has a density and the target adds independent noise
with a density. For example, take independent uniform variables on the
intervals from zero to one and from −0.05 to 0.05. Add the second to the
first to get the target. The pair has a two-dimensional density. The eight
fixed rows below illustrate the call with values in those ranges. They
are not a random draw or a calibration check.

```rust
use pid_core::stable::continuous::{ksg_mi_report, KsgConfig, KsgProvenance};
use pid_core::MatRef;

fn main() -> Result<(), pid_core::PidError> {
    // This is a tiny API example, not enough data for a scientific estimate.
    let s1_data = [0.03, 0.97, 0.14, 0.86, 0.22, 0.78, 0.35, 0.65];
    // This example adds fixed values and records a caller-declared observation model.
    // It does not prove finite mutual information.
    let noise = [0.03, -0.02, 0.01, -0.04, 0.02, -0.01, 0.04, -0.03];
    let t_data: Vec<f64> = (0..8).map(|i| s1_data[i] + noise[i]).collect();
    let s1 = MatRef::new(&s1_data, 8, 1)?;
    let t = MatRef::new(&t_data, 8, 1)?;

    // This is a population-law assertion, not something a finite sample can prove.
    let config = KsgConfig::assume_regular_full_dimensional();
    let provenance = KsgProvenance::new(
        "raw scalar measurements; no fitted preprocessing",
        "additive continuous observation noise",
        None,
    )?;
    let report = ksg_mi_report(s1, t, &config, &provenance)?;
    assert!(report.estimate_nats.is_finite());
    println!("MI={:.3} nats", report.estimate_nats);
    Ok(())
}
```

The [continuous example](crates/pid-core/examples/ksg_and_pid.rs) uses 500
synthetic rows. It prints the estimated joint information and the sum of
the four atom estimates separately. Both can display as 1.8695 nats even
when they differ in binary64. Adding the four displayed decimals gives
1.8696 nats. The [categorical example](crates/pid-core/examples/discrete_sxpid.rs)
does the same comparison on three finite laws. See the [rounding analysis](audit/research/sensor-decisions/EXTENSION.md#what-do-the-examples-print).

```bash
cargo run --locked --release -p pid-core --features experimental-continuous --example ksg_and_pid
cargo run --locked --release -p pid-core --example discrete_sxpid
```

## Python

The Python extension supports CPython 3.11 or newer. Its distribution name is `pid-core-rs`; the
import name is `pid_core_rs`. No 0.9.0 wheel or source distribution is
published to PyPI. Use a single active Python environment. If you use a virtual environment, deactivate Conda first. From the [same checkout](#run-the-examples-from-this-revision), build and test the default extension locally.

```bash
python -m pip install maturin numpy pytest
maturin develop --release --locked -m crates/pid-python/Cargo.toml
pytest crates/pid-python/tests -q
```

`compute_mi_report` and continuous diagnostics accept finite two-dimensional `float64` arrays.
`compute_categorical_sxpid2/3` and `compute_categorical_sxpid` accept two-dimensional `int64`
arrays and dense-encode complete signed-label rows without treating their magnitude as meaningful.
`EqualWidthQuantizer.fit(...)` and `compute_fitted_quantized_sxpid2(...)` preserve fitted edges and
occupancy in typed result objects. These stable functions accept read-only arrays and views that
skip memory locations. They copy values in logical row and column order before a long calculation
releases Python’s global interpreter lock. A default wheel built locally from this source contains no continuous-PID, hyperbolic,
heuristic, hierarchy, or same-sample PLS entry points; pre-1.0 compatibility functions exist only
in an explicitly experimental source build under `pid_core_rs.experimental.migration`.

In that migration namespace, both `compute_mi` and `compute_mi_report` require C-contiguous
`float64` inputs. A C-contiguous matrix stores each row in consecutive memory locations, followed
by the next row. Use `numpy.ascontiguousarray(x)` to convert a sliced or transposed view.

That migration namespace also contains same-sample quantization adapters with a deliberately weaker
contract. `compute_discrete_pid2/3` apply Williams–Beer `I_min`, whereas
`compute_quantized_sxpid2/3/n` apply categorical Makkeh–Gutknecht–Wibral shared exclusions; these
are different functionals with no mapping theorem here. Both families compute per-column ranges on
the rows they evaluate and select bins with an exact binary64-significand rule, thereby changing the
variables and estimand. They materialize no fitted edge vector and are not binary64-equivalent to
the stable fitted-edge `EqualWidthQuantizer` at every rounded boundary. Their flat dictionaries
discard the Rust same-sample wrapper's bin-count provenance and, for SxPID, typed atom
interpretation. Three-source `I_min` and MGW dictionaries even share the same antichain-key shape;
output shape cannot identify the functional, so callers must retain the function/method identity.
Both Rust routes enforce the same aggregate estimator resource preflight as their categorical
counterparts before quantization. Deprecated Python additionally retains a conservative legacy
preflight proportional to `columns * (num_bins + 1)` before it enters Rust, so it can reject very
large bin counts accepted by the Rust transform; admitted calls share the Rust bin semantics, but
the accepted input domains are not identical. They are exploratory migration aids, not automatic
fallbacks when a continuous estimator fails.

## Finite-alphabet plug-in convergence (new project analysis)

Fix the possible labels, source groups and order on these groups. Estimate their probabilities by relative frequencies. For independent identically distributed rows, or for a strictly stationary ergodic sequence, the estimates converge almost surely. The [proof](FINITE_ALPHABET_PLUGIN_CONVERGENCE.md) covers categorical MGW with two to four sources, Williams–Beer with two or three, and the specified Shannon quantities in exact arithmetic. A normalized ratio also needs a positive population denominator.

For a fitted coding, fix the map after training. Each evaluation row must give a valid label with probability one. The conditional result requires independent and identically distributed evaluation rows given training. It does not allow fitting on the evaluation data. Convergence alone gives no error bound at a chosen sample size.

### Support-change-tolerant averaged SxPID continuity (new project analysis)

A possible state can be absent from a sample. The [continuity proof](SUPPORT_CHANGE_TOLERANT_AVERAGED_SXPID_CONTINUITY.md) bounds how far the **averaged** terms can move when cells gain or lose probability. It keeps the complete finite alphabet, events and order fixed. It needs no positive minimum cell probability. It gives no value for an absent pointwise observation.

For probability tables $p,q$, let $\eta$ be half the sum of the absolute cell differences. As $\eta$ tends to zero, the leading term of the bound is $\eta\ln(1/\eta)$ for each component and twice this for signed atoms. The remaining terms are at most a fixed system-dependent multiple of $\eta$ for small $\eta$. The leading constants are needed in the worst case across the systems studied. [Counterexamples to stronger bounds](claims/SX-SUPPORT-FREE-CONTINUITY-001/failures/exact-counterexamples.md) · [Worked comparison of two bounds](audit/research/two-source-synergy-bound-example/README.md)

### Categorical SxPID under a dependency coloring (new project analysis)

Can 30,000 observations settle the sign of a synergy? In the [binary example](audit/research/sensor-decisions/README.md#can-30000-observations-settle-the-sign) the answer depends on how the rows were acquired. Both tables give the same MGW value. Under the specified fixed-sample bound at 95% confidence, the interval rounded outwards is 0.0058 to 0.5695 nats for 30,000 independent trials. With 10,000 independent trials each stored three times it is −0.1778 to 0.7531 nats. The second interval includes zero.

The [sampling proof](DEPENDENCY_COLORED_SXPID_CONCENTRATION.md) groups complete observations in advance. Each row has the same distribution. Inside each group the rows are mutually independent. Across groups they can depend on one another. Put one copy of each trial in each of three groups. Let $n$ be the row count and $n_j$ the number of rows in group $j$. The quantity used in the bound is $V_n=(\sum_j\sqrt{n_j})^2$. One independent group gives 30,000. Three equal groups give 90,000. This explains the wider interval.

Use the averaged bound above if cells can disappear. The local bound needs a known positive lower bound on supported probabilities and the specified support containment. Repeated looks, a changing distribution and selection after inspection need their own error analysis. [Exact calculations and numerical checks](scripts/generate-dependency-colored-sxpid-oracle.py) · [Rust comparisons](crates/pid-core/tests/dependency_colored_sxpid_oracle.rs)

### Which statements were checked in Lean?

The [two-source proof](audit/formal/TWO_SOURCE_SXPID_COUNT_ATOM_BRIDGE.md) starts with exact counts of positive total. It checks all 24 cumulative and atom coordinates. For three sources the [product proof](audit/formal/sxpid3-decoded-real-means/README.md) connects exact products to mean information. A product of $9/16$ from three observations gives $\ln(9/16)/3<0$ nats. Comparing the product with one fixes the sign before numerical rounding.

[Checking the proof evidence](audit/formal/sxpid3-decoded-real-means/README.md#which-evidence-establishes-a-replay)
requires all six declarations and the complete failed sign comparison. Two empty summaries
could satisfy the earlier comparison. Both original archives contain the six proofs.
The [December verification record](audit/evidence/verification-readers-2026-12-18.md)
also describes how to distinguish an actual report build from a simulated check.

The [interval proof](audit/formal/sxpid3-count-intervals/README.md) covers 18 positions, three components and two forms. This gives 108 entries in a typed report. See the [dependencies of the 41 statements](audit/formal/sxpid3-count-intervals/DEPENDENCIES.md) and [critical assumptions of the two-source numerical reference](audit/tools/certified-sxpid/README.md). The mathematical input reader decodes the count bytes. The proof assumes that the 108 report items already have their declared types. Parsing submitted report files, agreement with Rust and statistical validity need separate checks. The [corrected evidence readers](audit/formal/sxpid3-count-intervals/README.md#checking-the-evidence-readers) test the stored proof records. The sensor decision comparison has a written proof and finite tests.

## Scientific cautions

These estimators are not interchangeable with ground truth.

- Continuous estimators fail closed when their support contract is `Unspecified`. The ordinary
  ambient-coordinate Chebyshev/L∞ path requires an explicit
  `AssumeRegularFullDimensional` assertion covering every
  marginal and joint law used by the call—not merely numeric input types. Exact per-coordinate
  ties are incompatible with ideal i.i.d., unrounded continuous-sample conditions and are rejected,
  but they do not identify their cause or population support. Their absence does not prove
  continuity, full-dimensional support, finite MI, or compatible reference measures. Use
  `continuous_input_diagnostics` to inspect exact multiplicities and marginal k-th-shell/radius
  summaries before choosing an estimator. Prefer `ksg_mi_report` (Python: `compute_mi_report`) when
  a result leaves local scope: it carries these diagnostics together with support, preprocessing,
  observation-model, and geometry provenance.
- Two-source shared-exclusions and the PID2 atom reconstruction implement the cited Ehrlich-et-al.
  construction in its restricted domain. pid-rs adds report, split-sample, and cross-fit wrappers;
  neither paper provenance nor those wrappers supply a crate-level general consistency theorem. The
  default-off `pid2_isx_report` (Python
  experimental migration namespace: `compute_pid2_report`) retains all three signed KSG reports,
  the complete ISX source-union/radius/count/scaling/overlap report, atom/term values, provenance,
  warnings, and aligned local-contribution covariance/conditioning diagnostics. The covariance is
  descriptive local-contribution covariance—not calibrated sampling covariance. Split-sample and
  cross-fit helpers require explicit split identities and never pool independently fitted fold
  coordinates.
- The supported population-estimation interpretation of standard KSG and the Ehrlich continuous
  estimator requires i.i.d. rows from one fixed joint law under the declared density and geometry
  premises. Subsampling and dependence-aware uncertainty methods may be reported as diagnostics or
  inference procedures; neither proves estimator consistency for dependent rows without a separate
  theorem naming the dependence conditions and rates.
- Continuous kNN formulas require an unambiguous k-th-neighbor shell. Zero radii and positive
  boundary ties are rejected with structured errors; quantized data needs a scientifically
  justified discrete model, not a silent tie convention. Jitter changes the estimated distribution:
  use it only under an explicit observation-noise model or in a seeded, reported noise-scale
  sensitivity analysis; otherwise select a scientifically suitable support-matched method outside
  pid-rs or a declared discrete/quantized estimand. pid-rs provides no general arbitrary
  mixed-support estimator.
- `GaussianNoiseTransform` is experimental project-defined software that is new in pid-rs. It is
  not a new estimator or a claim of scientific novelty. It has no defining method paper.
- The typed contract separates the ideal kernel, scientific declaration, stream, input binding,
  and generated report. It requires $\sigma>0$. A declared resampling context does not prove that
  the declared indices produced the input matrix.
- Under the ideal model, Gaussian convolution gives a smooth positive density with full support in
  the ambient Euclidean space. For a fixed seed, the generated binary64 matrix is deterministic.
  It is not a population law. The contract does not establish finite MI, i.i.d. rows, KSG
  validity, calibrated uncertainty, or PID-atom monotonicity. Separate matrix reports do not
  establish one joint noise model for all sources and the target. `Jitter` remains an unreported
  migration primitive.
- KSG returns signed finite-sample estimates by default. `NegativeHandling::ClampToZero` is an
  opt-in presentation transform. Keep it out of inferential calculations. PID2 uses the raw
  estimates. Clamping a negative marginal
  redistributes its unique and synergy atoms. Their exact-real total with the other two atoms still
  equals the supplied joint coordinate. [Signed-coordinate example](audit/evidence/pid2-signed-input-reconstruction-2026-11-18.md).
- High intrinsic dimension and distance concentration can invalidate nearest-neighbour geometry.
- For real random vectors $X,Y$ of positive dimensions with $Y=f(X)$ almost surely and
  measurable $f$, a non-atomic target law (no point masses) gives infinite mutual information: the
  joint law is concentrated on the graph of $f$, which has zero mass under the product of the
  marginals. This follows from the relative-entropy definition of MI
  ([Gray, Sections 5.2 and 5.5](https://ee.stanford.edu/~gray/it.pdf)).
  Determinism alone is insufficient: a finite-valued deterministic target has $I(X;Y)=H(Y)$,
  including zero for a constant target. These joint laws still fail this continuous path's
  full-dimensional density premise. These are population quantities in nats; the identities need
  no moment assumptions and provide no finite-sample accuracy bound. An explicit observation-noise
  model changes the population law; finite MI remains a separate assumption. Near-deterministic
  dependence can still require prohibitive sample sizes even in low dimension.
- A practical general estimator for arbitrary combinations of discrete, continuous, singular, and
  mixed support remains absent. [Barà et al. (2025)](https://doi.org/10.1103/58bg-5n9s) provide a
  nearest-neighbour method for a discrete target with continuous sources. It uses the
  [Williams–Beer minimum of specific information](https://arxiv.org/pdf/2409.13506#page=2).
  This is a separate definition of redundancy. The method is unavailable here.
- For continuous $I_\cap^{\mathrm{sx}}$, the relative units and preprocessing of the separate source
  variables
  determine how source neighborhoods are compared and are therefore part of the estimand, not an
  innocuous implementation detail. Record the full scaling/projection scheme and do not compare or
  pool atoms obtained under different schemes.
- Two-source continuous $I_\cap^{\mathrm{sx}}$ requires equal ambient source column counts because
  its
  small-ball disjunction compares raw source-neighborhood radii. Equality is necessary but does not
  prove equal intrinsic dimensions, compatible reference measures, or comparable neighborhood
  geometry.
- The full continuous PID3 lattice necessarily contains singleton-vs-pair branches, so it compares
  source neighborhoods with different ambient dimensions. It is absent from default builds and
  requires the `research-mixed-dimension-pid3` Cargo feature (or an explicitly experimental Python
  build). That compile-time opt-in is for reference reproduction and labelled diagnostics; it does
  not validate the atoms as mixed-dimensional scientific estimates. Full results carry
  support/dimension/experimental status and deterministic warnings alongside the values.
  `pid3_isx_report` and the experimental Python migration surface
  additionally require and return caller-declared per-variable preprocessing and observation-model
  provenance, structurally checked only for nonemptiness.
  Prefer `incomplete_pid3_report` (experimental Python migration namespace:
  `compute_pid3_partial`), which requires the same provenance and reports every node/atom's
  dynamic availability instead of returning suspect numbers. For equal-dimensional sources
  specifically, 15 redundancy nodes and 8 atoms are available.
  A finite-union small-ball bound now makes the obstruction precise. If branch masses scale as
  $c_jr^{d_j}+o(r^{d_j})$ in one raw radius, the union has the smallest exponent. Branches with
  larger exponents have vanishing relative mass. This is a standard mathematical consequence and
  a new pid-rs limitation analysis, not a new estimator or scientific-novelty claim. It establishes
  branch-weight collapse, not estimator inconsistency. See [Known
  limitations](KNOWN_LIMITATIONS.md#finite-union-small-ball-bound) for the proof, counterexample,
  and missing estimator-specific obligations.
- Hyperbolic/Lorentz KSG remains standalone pairwise-MI-only and experimental, and is available
  only through the structured report that requires embedding-training provenance. Its
  smooth-manifold support assertion, fixed curvature `-1`, and use of Lorentz geodesic distance do
  not constitute a manifold-KSG consistency theorem; scalar/local APIs, concatenated invariants, and
  shared exclusions reject it. Lorentz KSG and geometry diagnostics use typed entry points under
  `experimental::hyperbolic`; enabling that feature does not add variants or fields to stable
  types. The [mathematical results guide](MATHEMATICAL_FOUNDATIONS_2026_11.md#a-proved-population-level-transfer-and-why-it-stops-there)
  proves only a conditional common-radius population representation of Ehrlich's local formula.
  It does not provide the missing estimator, product-manifold kernel, or PID implementation.
- `sampled_four_point_delta_summary` reports a distribution over sampled quadruples. Its mean and
  quantiles are descriptive, and even its sampled maximum is only a lower bound on the
  sup-over-all-quadruples Gromov constant.
- `pid2_isx` combines three KSG estimates with an estimate of the continuous
  redundancy $I_\cap^{\mathrm{sx}}$. These estimates use the same rows.
  Their errors can be dependent and their biases can differ. A small
  near-zero atom may be estimator error.
- The default-off `pls_project_then_*` research wrappers fit supervised PLS and evaluate PID on the
  same rows, so they are exploratory and require an explicit acknowledgement. For inference, fit the
  variable-specific projectors and select every hyperparameter on training data, then keep each
  fitted transform fixed while evaluating held-out rows; do not mix independently rotated foldwise
  coordinates in one kNN sample. Fitted standardizers, PCA, and PLS projectors expose deterministic
  training and parameter hashes. The standardizer records a column origin and a mean offset so a
  center between adjacent binary64 values can be used on held-out rows. Its parameter hash uses
  the v2 domain. Choose a constant-column policy at fit time. [Numerical example](audit/evidence/centered-binary64-moments-2026-11-18.md).
- For finite-PMF MGW categorical SxPID, the exact-real informative and misinformative Möbius-
  component atoms are separately non-negative, while their signed-net atoms may be negative and are
  never clamped (Makkeh et al. 2021, Theorem IV.3). Binary64 output needs its own error bound or
  tolerance; the exact-real theorem does not make represented values exact. The same semantic
  statement applies to fitted-quantized MGW output only conditional on its realized frozen finite
  transform. The theorem is not evidence about Ehrlich continuous estimates, KSG mutual
  information, Williams--Beer $I_{\min}$, heuristics, or PID2 wrappers. A negative MGW net atom
  states only that its misinformative component exceeds its informative component at that lattice
  coordinate; it is not an intent, causal, fault, or responsibility finding.
- A row or fixed-block permutation moves only the selected matrix. The null must preserve the
  joint distribution of the transformed statistics under every allowed rearrangement, while the other
  matrices stay fixed. Independent and identically distributed aligned observations alone do not ensure this property. Fixed blocks
  preserve internal order and must divide the row count exactly. The reference Monte Carlo test
  includes the identity and draws independent uniform group elements independently of the data.
  SplitMix64 produces a reproducible schedule for the recorded seed.
- Choose the signed tail before inspection. Upper and lower counts include ties. Every requested
  transform must succeed and be finite for a tail fraction to be reported. The tail fraction tests
  alignment under the declared null. Testing that a PID atom equals zero requires additional
  justification. Restricted circular shifts return stationary-surrogate scores.
  [Null, source and seeded-execution limits](audit/evidence/selected-matrix-permutation-null-2026-11-18.md).
- Generic resampling calls require a typed dependence and block-length-selection declaration,
  preserve every requested replicate/fold failure, and return raw empirical spread/percentiles only
  when the complete predeclared set succeeds. With-replacement block bootstrap can duplicate rows
  and collapse kNN radii. Adding jitter changes
  the resampled distribution and still distorts local-density statistics; use it only under the
  explicit noise-model/sensitivity-analysis contract above. Prefer `RowResampleScheme::Subsample`
  for KSG-based diagnostics and report the smaller subsample size; its raw m-sample quantiles are
  not calibrated confidence intervals for the full n-row estimate.
  In a four-row categorical copy study, the nominal 95% raw bootstrap range covered the
  population redundancy with exact probability 64/81 at Seed 7. All sixteen samples returned
  complete ranges. [Finite coverage study](FINITE_COPY_BOOTSTRAP_COVERAGE.md).
- Atom × source × window searches are multiple-testing problems. Use Benjamini–Hochberg only under
  its independence/positive-dependence assumptions; `benjamini_yekutieli` is the more conservative
  option when dependence within the predeclared family is unknown.

The exact Chebyshev kd-tree is an acceleration, not a complexity guarantee. Queries are typically
sublinear in low dimension but can degrade to a scan; the full estimator is worst-case quadratic.
Other metrics, small samples, and high-dimensional joints use the brute-force path directly.

## Validation

Start with the [independent formulas and implementation comparisons](audit/evidence/cross-implementation-reverification-2026-09-26.md). The checks below refer to specific examples and software versions.

- For a nonsingular scalar Gaussian pair with correlation $\rho$, the reference mutual information is $-\tfrac12\ln(1-\rho^2)$ nats.
- For the integer KSG calculation, the 80-digit decimal comparison uses
  6,920 exhaustive rectangular-arithmetic outer-box tuples through 16
  samples plus 1,278 fixed stress tuples through one million samples. The outer box is not
  asserted to equal the runtime unique-shell image. The test includes combinations of counts that the estimator need not produce. The greatest difference from the stored reference after conversion to binary64 is eight times machine epsilon in nats. The bound against the exact rational value is below 9.761311 times machine epsilon in nats. These comparisons test the arithmetic only. [Revision 4](claims/KSG-INTEGER-HARMONIC-001/claim-v4.md) · [Why the two references differ](claims/KSG-INTEGER-HARMONIC-001/failures/decimal-reference-metric-conflation-v4.md) · [Integration and publication remain NO-GO](claims/KSG-INTEGER-HARMONIC-001/revision-index.md)
- Two-source continuous $I_\cap^{\mathrm{sx}}$, plus the explicitly research-gated three-source
  reproduction, against the authors' public
  [`csxpid`](https://gitlab.gwdg.de/wibral/continuouspidestimator) implementation at pinned commit
  `7bb984611a422cf7944ece68993fe3a27e2eadec`; all redundancy/atom values on the committed fixture
  agree within `1e-12` nats after the recorded bit-to-nat conversion. The
  [generator](scripts/generate-csxpid-reference.py) records the backend and environment, and the
  [SHA-256 sidecar](crates/pid-core/tests/fixtures/csxpid_reference.json.sha256) covers its output.
- Continuous $I_\cap^{\mathrm{sx}}$ against a fixed-sample semi-analytic comparison: pointwise
  Gaussian terms
  are closed form, while the expectation and its ordinary Monte Carlo standard error are evaluated
  on the same seeded finite sample. This is a bounded estimator check, not population ground truth.
- Discrete SxPID against separate hard-coded fixtures from pinned Abzinger/SxPID and IDTxl
  `pid_goettingen` paths, after converting bits to nats; all compared values agree within `1e-12`.
  Those fixtures have no checked-in generator or environment lock and are not complete external
  reproduction bundles.
- Two-source categorical SxPID against a standard-library-only, 80-digit Decimal oracle that
  directly evaluates the published event-probability definition. The committed corpus exhausts
  all 494 nonempty binary count tables with at most four samples; every Rust atom component and MI
  term agrees within four binary64 epsilons. This finite implementation-path cross-check is not an
  external review, a proof for larger alphabets/lattices, or a population-validity claim.

- MGW Theorems IV.2 and IV.3, categorical relabeling invariance, all source-subset
  self-redundancy identities, and reconstruction on the 4-, 18-, and 166-node lattices.
- Williams–Beer $I_{\min}$, co-information, O-information, bootstrap/permutation semantics, and
  serial/parallel equality against hand-derived or deterministic fixtures.

`exp0` is a diagnostic, not a conventional pass/fail benchmark. Its default sweep deliberately
enters high-dimensional regimes where kNN estimates fail and may report a `NO-GO` MI/coherence
verdict or a separate non-gating `PIVOT` geometry disposition while exiting successfully.
Atom-measure validation remains `not_adjudicated`, and atom-estimator validation remains `blocked`.
Unavailable optional estimates and diagnostics carry machine-readable produced/abstained/
not-requested states and reason codes without numeric placeholders. `--strict-gate` enforces `GO`
only on a separately scoped curated one-dimensional Gaussian band with analytic MI values.

```bash
cargo run -p pid-core --all-features --bin exp0 -- --seeds 4 --summary-json summary.json --runlog run.jsonl
cargo run -p pid-runlog --bin pid-runlog-replay -- --validate run.jsonl
```

## Software identity

Rust `pid_core::software_identity()` and Python `pid_core_rs.software_identity()` return the same format-1 record. It identifies the public Rust declarations, available source revision, build settings and reference file hashes. The Rust declaration signature identifies an interface version. It supplies no cryptographic signature. Format 1 supplies no attestation.

A Git status in this record refers to `crates/pid-core` at build time. Keep the files stable during the check. Unsupported repository settings or a Git version before 2.45 can give `unknown`. A matching digest helps identify the same bytes. It cannot certify mathematical validity, origin or the executing binary. See the [core documentation](crates/pid-core/README.md).

## Run-log guarantees

`pid-runlog` schema 2 records versioned JSONL events, typed scientific PID provenance, explicit
hash-algorithm/revision identities, order-sensitive trace hashes, and optional manifests/anchors.
Readers stream under `RunLogLimits` rather than loading unbounded files, and schema-2 canonical JSON
hashes preserve integer identity instead of silently converting arbitrary integers through
binary64. Schema 1 remains deliberately readable and has a golden migration into schema 2.
Validation checks schema, ordering, lifecycle, causality, finite/lossless values, paths, and internal
hash consistency. Replay makes recorded state inspectable and comparable; it does not recompute an
estimator without the original inputs and build.

The experimental `pid_runlog::experimental::schema3` module contains project-defined Rust types
for a possible future scientific-outcome contract. The types record analysis plans, request
ledgers, data lineage, split declarations, separate gates, named values, and content identities.
An experimental typed validator checks exact terminal-outcome coverage for request ledgers with at
most 1,024 entries. It keeps support, preflight, and computation counts separate. This coverage is
not statistical interval coverage. Public encoders implement the supported matrix and split hash
contracts. This module adds no PID measure or estimator. The active event and sidecar schema
remains version 2. No schema 3 event, reader, replay path, sidecar, CLI path, or migration exists.

These hashes are not authentication on their own. A log and colocated sidecar can be replaced
together. Tamper evidence requires storing the digest in a trusted external or signed anchor.

## Proposed 1.0 scientific status (0.9 review surface)

A future 1.0 version would promise API and software compatibility for the approved default stable
surface. The 0.9 review release makes no such 1.x promise, and no version number turns an estimator
into a theorem or makes it valid outside its declared assumptions. Default builds exclude the
research families; opt-in features do not change their scientific status.

| Family | 1.0 status | Meaning |
|---|---|---|
| Empirical categorical SxPID (2–4 sources) | Stable | Direct binary64 evaluation on the empirical categorical PMF. |
| Fitted quantized categorical PID | Stable quantized estimands | SxPID or $I_{\min}$ of variables transformed by declared, reusable bin edges; neither path is continuous PID. |
| Williams–Beer $I_{\min}$ | Stable legacy comparator | A different redundancy definition; never pool these atoms with SxPID atoms. |
| Pairwise KSG MI report | Stable | Uses Chebyshev distance on real coordinates. The caller must declare a regular, full-dimensional continuous law with finite mutual information. |
| Continuous two-source shared exclusions and PID2 | Experimental | Paper-defined Ehrlich-et-al. redundancy and PID2 atom construction; algebraic reconstruction does not remove finite-sample error in separately estimated terms. |
| Partial continuous PID3 | Experimental incomplete diagnostic | Dynamically available coordinates are not a complete PID. |
| Full continuous PID3 | Research-only | Mixed-dimensional branches lack a general consistency result. |
| Hyperbolic pairwise KSG | Research-only | Correct geodesic distance code does not establish estimator consistency. |
| Hyperbolic shared exclusions/PID | Unsupported | No product/disjunction estimator is provided. A conditional population small-ball bridge does not change implementation status. |
| Generic kNN bootstrap confidence intervals | Unsupported | Subsample percentiles are diagnostics, not calibrated confidence intervals. |
| Train-split supervised PLS→held-out PID | Exploratory | Fit/select on training data and estimate on held-out evaluation data. |
| Added Gaussian-noise provenance | Experimental project-defined software | Local Rust code exists. Python and run-log schema 2 do not expose it. It has no defining method paper. |

See [Known limitations](KNOWN_LIMITATIONS.md) before using a result in publication or a
consequential decision. The feature boundary and 0.4→1.0 source changes are listed in the
[migration guide](MIGRATION.md).

> **Release status: GITHUB-ONLY SOURCE-REVIEW PRERELEASE.** Version `0.9.0` is the first public
> source-review prerelease. It provides the exact source offered for review, proposed-1.0 scope
> records, release provenance, and checksums for reviewer feedback. `Source review` names the
> prerelease's purpose, not a completed review. The later 186-row tag-file inventory records every
> file as `UNASSIGNED` and `INVENTORIED_NOT_REVIEWED`. It is identity/coverage metadata only, not
> evidence of completed line, model, human, formal, or scientific review. Model review is advisory
> and is not independent human or institutional review. The immutable `v0.9.0` tag preserves its
> original wording; this correction does not rewrite tag history. The prerelease contains no
> registry packages, wheels, binaries, software bills of materials (SBOMs), or docs.rs publication.

Distribution is GitHub-only: crates.io and PyPI are not published for this 0.9.0 review prerelease.
This 0.9.0 review prerelease makes no 1.x compatibility promise.

Author and maintainer: **Sepehr Mahmoudian**. The 0.9 review release has no software DOI or Zenodo
record; those identifiers are intentionally deferred until after review.

Earlier pre-review tag refs were retired during repository cleanup. Their peeled commits remain in
Git history and the changelog links to immutable commit IDs; no earlier GitHub Releases existed.

<p align="center">
  <a href="https://github.com/sepahead/pid-rs/actions/workflows/ci.yml"><img src="https://github.com/sepahead/pid-rs/actions/workflows/ci.yml/badge.svg" alt="CI"></a>
  <a href="#license"><img src="https://img.shields.io/badge/license-MIT%20OR%20Apache--2.0-blue.svg" alt="License: MIT OR Apache-2.0"></a>
  <img src="https://img.shields.io/badge/rustc-1.89%2B-orange.svg" alt="MSRV 1.89">
  <img src="https://img.shields.io/badge/pid--core-unsafe%20forbidden-success.svg" alt="pid-core: unsafe forbidden">
</p>

## Source use and registry status

The 0.9 review prerelease is distributed only through GitHub as source, scope records, provenance,
and checksum manifests. Version 0.9.0 is not published to crates.io or PyPI, and docs.rs does not
host 0.9.0 documentation. Do not treat registry installation commands for 0.9.0 as
available.

To reproduce the prerelease, use the checksum-verified source archive or its peeled commit.
For the examples on this page, replace the placeholder below with the full commit ID of
[the checkout being read](#run-the-examples-from-this-revision). These can be different revisions.

```toml
[dependencies]
pid-core = { git = "https://github.com/sepahead/pid-rs", rev = "<40-character commit SHA>" }
```

The `v0.9.0` review tag is annotated but deliberately unsigned under repository policy.
The attached source, scope, and provenance files are covered by SHA-256 and SHA-512 manifests; see
[release reproduction](RELEASE_REPRODUCTION.md). Checksums establish byte integrity, not signer
identity, and neither a tag nor a checksum substitutes for reviewing the estimator's scientific
assumptions. GitHub release immutability locks this prerelease's tag and six attached files and
automatically generates a cryptographically verifiable GitHub release attestation for the
tag, commit, and assets. The prerelease is not marked as the latest production release. Separate
build-provenance attestations, signed human review, SBOMs, and registry publication are reserved for
a later qualified release.

## Ecosystem use

The published `v0.9.0` GitHub-only source-review prerelease and the proposed core `pid-rs` 1.0
boundary are standalone. pid-rs is a protocol-neutral library and tooling project, not an NCP
peer, provider, or consumer. It receives no NCP role receipt. Any NCP-facing integration belongs
to a downstream, consumer-owned optional adapter; no downstream service is a build or runtime
dependency of pid-rs, and no PID result or run log grants identity, capability, permission, or
authority.

Compatibility with Prisoma, Galadriel, Crebain, Haldir, external-authority adapters, and full-stack
deployment profiles is **not claimed** by this published `v0.9.0` review prerelease. An NCP
candidate or release has its own authorization and qualification boundary: it neither changes
pid-rs release status nor turns pid-rs into an NCP role subject.

## Workspace

| Crate | Purpose |
|---|---|
| [`pid-core`](crates/pid-core) | Estimators, PID lattices, invariants, diagnostics, preprocessing, and `exp0`. |
| [`pid-runlog`](crates/pid-runlog) | Versioned run-log schema plus replay/validate/compare CLI. |
| [`pid-python`](crates/pid-python) | PyO3/maturin bindings exposed as `pid_core_rs`. |

The minimum supported Rust version (MSRV) is 1.89. Continuous integration (CI)
checks it. The [core](crates/pid-core/src/lib.rs) forbids unsafe Rust in its own code.
This keeps the count and estimation code within Rust's checked memory rules.
It does not cover all dependencies, the Python boundary, numerical errors or
scientific assumptions. The optional `parallel` feature must remain
bit-identical to the serial estimator path.

## Read, use, or continue the project

The [complete reading index](READING_INDEX.md) pairs each installed standalone report with its source. For each edition check which PDF the readers inspected. A [bias paper example](audit/evidence/reader-guide-2026-12-20.md#which-pdf-did-the-readers-see) shows why the PDF and both reader records must agree. The [report checks](audit/evidence/reader-guide-2026-12-20.md#what-changed-in-the-installed-files) explain how to verify the sources, the installed files and the observations separately. The index also links the current decisions, failed attempts, executable tools and earlier editions. The [categorical study list](audit/research/categorical-studies-index.md) follows the argument from a reading to an exact count.

The [results guide](MATHEMATICAL_RESULTS_GUIDE_CURRENT.md) connects the results to the questions they answer. The [foundation guide](MATHEMATICAL_FOUNDATIONS_2026_11.md) gives the underlying mathematics. Use the [prior methods and baselines](PID_ALTERNATIVES_AND_INCREMENTAL_VALUE.md) to decide when a simpler calculation suffices. The [correction record](audit/evidence/corrections-and-counterexamples.md) preserves negative results.

### Research index

| Task | Start here | What you will find |
|---|---|---|
| Run a categorical example | [Categorical quickstart](#categorical-data-is-not-numeric-data), [pid-core guide](crates/pid-core/README.md) | Empirical-PMF inputs, typed atoms, and explicit fitted quantization |
| Assess continuous data | [Continuous quickstart](#continuous-quickstart), [scientific cautions](#scientific-cautions) | Support declarations, reports, geometry limits, and experimental PID boundaries |
| Choose a method or API | [Methods summary](METHODS_SUMMARY.md), [full catalog](METHODS.md) | Defining sources, repository compositions, input domains, feature gates, and limitations |
| Assess implementation and compute cost | [Rust implementation and cost](RUST_IMPLEMENTATION_AND_COST.md) | Current APIs, source-derived time and memory costs, resource limits, and unimplemented research routes |
| Decide when four moments give the requested accuracy | [Two threshold proofs](audit/research/angular-ray-monotonicity/EXPOSITION.md) · [PDF](output/pdf/angular-ray-monotonicity.pdf) · [Earlier extremum](audit/research/angular-truncation-extremum/EXPOSITION.md) · [Unit-amplitude result](audit/research/angular-unit-boundary/EXPOSITION.md) · [Finite grid](audit/research/angular-quadrature-grid/EXPOSITION.md) | For one four-angle population law in a fixed radian scale, keep the three lower-order terms exact. At radius 0.29 every direction passes the strict one-part-per-million test. At 0.33 some pass. At 0.35 none pass. A total of 7,278 even joint moments is necessary and sufficient to pass at every positive radius through one. The model uses the continuous shared exclusions of Ehrlich and coauthors. |
| Calculate which neighbours enter an estimate | [Count and distance geometry](audit/research/strict-neighbour-count-geometry/README.md) · [Illustrated PDF](output/pdf/strict-neighbour-count-geometry.pdf) | A strict-count triangle applies separately to scalar KSG mutual information and two-source continuous shared exclusions. With three rows and rank one, the lowest local value is −1/2 nat and the lowest three-row mean is −1/3 nat. The five-row example also checks the actual two-source Rust report. |
| Read a complete categorical count table | [Token](audit/research/categorical-state-token/README.md) · [State array](audit/research/categorical-state-arrays/README.md) · [Complete input and worked example](audit/research/categorical-whole-count-input/README.md) · [PDF](output/pdf/categorical-whole-count-input.pdf) | For up to 1,024 occupied keys and four mebibytes, two admissible files are equal exactly when their integer counts agree at every key. The stock proofs distinguish a prefix from a complete file. A separate size proof reaches the four-mebibyte limit first at 117 rows, or 125 with counts fixed at one. The output certificate has a separate specification. |
| Count source and target events in a decoded three-source table | [Worked question and proof](audit/research/categorical-counted-events/README.md) · [Paper](output/pdf/categorical-counted-events.pdf) · [Evidence and failed controls](audit/research/categorical-counted-events/EVIDENCE.md) | Stock Lean checked 21 statements connecting the decoded table to four weighted totals at each of its 18 registered rules. Write $V$ for the count in both the source event and the target event. Both local logarithms are finite exactly when $V>0$. Even an unoccupied full query can meet this condition. The empirical mean uses occupied keys and their positive relative counts. |
| Recover the order of the 18 categorical source rules | [Nine-row example and proof](audit/research/categorical-count-order/README.md) · [Illustrated paper](output/pdf/categorical-count-order.pdf) · [Exact checks](audit/research/categorical-count-order/EVIDENCE.md) | Three target counts at one occupied source query recover all 324 ordered comparisons on the designed table. The signed scores of any unequal pair can change order between two target labels. |
| Test the effect of a wrong target label | [Worked nine-record example](audit/research/categorical-target-replacement/README.md) · [Illustrated paper](output/pdf/categorical-target-replacement.pdf) | Keep each source row. With probability $e$, independently redraw its outcome from the original label distribution. In the exact law of this example the count test first accepts six false inclusions at $e=3/5$. A single set of randomly relabelled records has a separate success probability. |
| Design independent categorical test tables | [Construct the independent tables](audit/research/independent-categorical-order/README.md) · [Illustrated paper](output/pdf/independent-categorical-order.pdf) | At a common source query, three tables are necessary and sufficient when the three binary sources and the target are mutually independent within each table. The test compares all 324 ordered rule pairs. With all 16 keys occupied, 48 observations per table suffice and are necessary for three tables. Reducing the original 256 to 48 cuts the smallest decisive count difference from 40 to one. Each omission admits 15 false inclusions. Only 14 coincide across designs. |
| Decide whether to record which stimulus setting is larger | [Shai simulation data](https://modeldb.science/180373) · [Study and simpler comparisons](audit/research/dendritic-stimulus-resolution/README.md) · [Illustrated report](output/pdf/dendritic-stimulus-resolution.pdf) | With settings recorded in ranges of 100 inputs, the bit leaves 486 of 651 class decisions correct and changes their probabilities. The signed shared-exclusions and Williams–Beer definitions allocate the same 0.01155 nats differently. |
| Compare recorded robot wrist trends | [Donor experiment](https://doi.org/10.1007/978-1-4615-5725-8_23) · [UCI data](https://doi.org/10.24432/C5M89N) · [Study](audit/research/robot-wrist-slope-signs/EXPOSITION.md) · [PDF](output/pdf/robot-wrist-slope-signs.pdf) · [Trace comparison](audit/research/robot-wrist-slope-signs/trace-provenance.json) | Five task tables use 463 records. LP2 and LP3 assign different targets to the same 47 transfer cases. An extra trend can reduce same-table log loss even when the most frequent class stays the same. |
| Trace corrections and counterexamples | [Public findings index](audit/evidence/corrections-and-counterexamples.md) · [Changelog](CHANGELOG.md) | Exact assumptions, adverse examples, source revisions and current results |
| Study the mathematics | [Current results guide](MATHEMATICAL_RESULTS_GUIDE_CURRENT.md) · [PDF](output/pdf/mathematical-results-guide-current.pdf) · [Foundation guide](MATHEMATICAL_FOUNDATIONS_2026_11.md) | Finite categorical results, continuous angular accuracy, neighbour counts, worked examples and the source and limits of each check |
| Recompute the November 2026 finite results | [Dependent-window counterexample](DEPENDENCY_COLORED_SXPID_CONCENTRATION.md), [registry controls](audit/research/finite-three-source-controls/README.md) and [three-source weighted counts](audit/research/three-source-alphabet-counts/README.md) ([PDF](output/pdf/three-source-alphabet-counts.pdf)) | Exact counting for 300 overlapping triples, twelve finite-registry controls and 22 Lean theorems for heterogeneous labels and finite row weights. A [separate stock proof](audit/research/three-source-w02/README.md) checks both assertions of the original eighteen-family test. |
| Find the supported states of three categorical sources and a target | [Proof and examples](audit/research/three-source-supported-states/README.md), [PDF](output/pdf/three-source-supported-states.pdf) and [22 weighted-count statements](audit/research/three-source-supported-states/LEDGER.md) | The weight of a complete state determines where all 18 local shared-exclusion calculations are finite. An eight-row parity example tests what happens at an absent state. |
| Recompute two target-conditioned information ratios | [Definitions and numerical examples](audit/research/normalized-shannon-arithmetic/README.md) · [PDF](output/pdf/normalized-shannon-arithmetic.pdf) | Exact rounding from supplied binary64 inputs, including the comparison of 184 Rust reports with two reference calculations |
| Analyze coarse, middle and fine categorical readings | [Structural proof and count examples](audit/research/nested-categorical-sources/EXPOSITION.md) · [PDF](output/pdf/nested-categorical-sources.pdf) | When every finer label determines the next coarser label on the support, only three of 18 atom nodes can carry information about the chosen target. A separate count product tests this relation. Its smallest failing value depends on the total count and the number of occupied fine labels. |
| Check what Lean verified about real logarithms | [Two library bounds](audit/formal/real-log-library-read/HOSTED-RESULTS.md) · [Four proof attempts](audit/formal/real-log-odd-tail/HOSTED-RESULTS.md) · [Two import runs](audit/formal/decoded-real-log-import/HOSTED-RESULTS.md) | Two existing inequalities and a joint library import passed. Four registered attempts at the sharper bound failed. A [later proof](audit/formal/sxpid3-count-intervals/README.md) passed separately. |
| Bound rounding in finite categorical information | [Signed logarithm proof](audit/research/signed-log-certificate-enclosure/EXPOSITION.md) · [PDF](output/pdf/signed-log-certificate-enclosure.pdf) | For a returned coordinate from an admitted three-source table with up to 1,024 occupied rows, the interval is at most two output grid units wide. Two occupied rows attain the bound at each scheduled precision. A worked example gives a narrower real bound after one more term. |
| Decide what a zero source-match value can tell you | [Agreement patterns and minimum test sizes](audit/research/categorical-agreement-and-test-size/README.md) · [Illustrated report](output/pdf/categorical-agreement-and-test-size.pdf) | Four observations give zero at all 18 rules and both targets, while the original labels carry half a bit of mutual information. A complete count-order test for three independent, nonconstant source bits needs ten occupied keys and sixteen observations when all three target labels occur at one reference. |
| Check all three-source information products | [Proof for every admitted mathematical input](audit/research/categorical-decoded-inversion/README.md) · [Products and empirical means](output/pdf/categorical-decoded-inversion.pdf) · [Later proof about typed reports](audit/formal/sxpid3-count-intervals/README.md) · [Open obligations for the complete certificate](claims/SX-CERTIFIED-AVERAGED-PID3-001/evidence-adjudication-index.md) · [Two calculations on 20 inputs](audit/research/categorical-decoded-product-checks/README.md) | Each file gives 108 positive rational products. The product of the appropriate lower atoms recovers each cumulative value. Two exact calculations agreed on 2,160 entries, including the 648 from six earlier certificates. |
| Read six three-source categorical certificates | [Count tables, outputs and worked examples](audit/research/three-source-six-certificate-observations/README.md) · [PDF](output/pdf/three-source-six-certificate-observations.pdf) | The six tables supply 648 coordinate values and 360 checked relations, including a negative signed atom. |
| Recover useful archived findings | [Current research notes in output](output/RESEARCH_NOTES_2026_10_10.md), [10 October map](RESEARCH_RESULTS_2026_10_10.md) | Categorical entropy bounds, signed-cancellation and predictor examples, stopped-gradient cost and uncertainty, fault-game controls, event logic, useful failures and unrun application plans; current qualified PDF remains open |
| Study finite-prefix MGW means | [Standalone mean bridge](audit/formal/lean-prefix-mgw-mean/PUBLICATION.md), [PDF](output/pdf/prefix-mgw-mean.pdf) | Three separately verified formal results for a project-defined categorical statistic; no new estimator API or finite-sample coverage claim |
| Bound finite-prefix MGW approximation error | [Bias overview](audit/formal/lean-prefix-mgw-bias/SUMMARY.md), [summary PDF](output/pdf/prefix-mgw-bias-summary.pdf), [full proof guide](audit/formal/lean-prefix-mgw-bias/EXPOSITION.md) | Five locally verified bias/support result families for finite categorical laws and IID complete rows; sampling uncertainty remains separate |
| Differentiate finite-prefix MGW means | [Gradient overview](audit/formal/lean-prefix-mgw-gradient/PUBLICATION.md), [complete paper](audit/research/finite-prefix-mgw-gradient/EXPOSITION.md), [PDF](output/pdf/finite-prefix-mgw-gradient.pdf) | Eleven locally verified families for the full-row score, derivative bias, finite encoders and IID second moments; useful training remains to test |
| Study finite first-hit laws and prefix cancellation | [Overview](audit/formal/lean-stopped-prefix-probability/PUBLICATION.md), [complete proof guide](audit/formal/lean-stopped-prefix-probability/EXPOSITION.md), [PDF](output/pdf/stopped-prefix-probability.pdf) | Three locally accepted finite results; a complete-anchor return makes both defined prefix terms zero. Stopped-gradient and implementation results remain open |
| Check a derivative argument at changing support | [MI cusp derivation](audit/research/support-change-mi-cusp/EXPOSITION.md), [PDF](output/pdf/support-change-mi-cusp.pdf) | A handwritten counterexample: zero cell tangents do not imply a zero information derivative; explicit-path formal verification remains open |
| Study finite MGW comparisons | [Finite comparison and derivation](audit/formal/lean-mgw-fixed-world/PUBLICATION.md), [PDF](output/pdf/mgw-fixed-world-added-information.pdf) | Equal synergy with different added information under a fixed target and baseline; corrected citation and preserved 21-target evidence, with public replay qualification open |
| Understand target-copy models | [Standalone note](audit/evidence/finite-target-copy-mgw-synergy.md), [PDF](output/pdf/finite-target-copy-mgw-synergy.pdf) | Exact categorical MGW identities, named-PID comparisons and signed cancellation; eleven local Lean targets, with complete replay qualification open |
| Read a three-source categorical count table | [Encoding, inverse and finite check](audit/research/categorical-count-table-encoding/README.md), [PDF](output/pdf/canonical-count-tables.pdf) | The written proof gives a two-sided inverse for the original grammar. The Python reference reproduces the bytes of 29,403 tables. Compiled-parser refinement and resource admission remain open. |
| Check a claim | [Assurance registry](audit/evidence/assurance-registry.json), [known limitations](KNOWN_LIMITATIONS.md) | Scoped evidence and open obligations; follow each claim's current decision |
| Re-check the estimators | [Cross-implementation re-verification](audit/evidence/cross-implementation-reverification-2026-09-26.md), [PDF](output/pdf/cross-implementation-reverification.pdf) | Finite estimator comparisons, the expected reason for each of 17 rejected inputs, a four-noise-level Gaussian comparison and a review of the formal statements |
| Assess an application | [Ecosystem capabilities](ECOSYSTEM_CAPABILITIES.md), [sensor and Galadriel guide](PID_SENSOR_PLACEMENT_AND_GALADRIEL_GUIDE.md) | Physical inputs, alphabets, targets, simpler comparators, resource limits, and qualification gaps |
| Tolerate faulty sensors | [Fault-tolerance note](audit/research/fault-tolerant-shared-exclusions/EXPOSITION.md), [PDF](output/pdf/fault-tolerant-shared-exclusions.pdf) | MGW events as fault-consistency sets, a Lean-checked validity bound, exact non-monotone examples and a fault-injection test with negative worst-case and wrong-budget results; development evidence only |
| Compare source representations | [Source-partition report](audit/research/source-coupling-compression/EXPOSITION.md), [PDF](output/pdf/source-coupling-compression.pdf) | Bounds on the total change of the MGW atoms when sources are recoded: a coupling bound with exact three-source weights, lower bounds from mutual information with a closed-form best bound, a recoverable-tuple counterexample and exact checks on two public occupancy recordings; in the [30 retained comparisons](audit/research/source-coupling-compression/summary.csv) the range bound is smaller on all 21 distributions with a nonzero change and on four of the other nine. See the [outward rounding correction](audit/evidence/source-partition-bounds-correction-2026-11-18.md) and [sign constraints](audit/evidence/source-partition-sign-margin-2026-11-19.md). The records include pooled rows from the same recordings |
| Plan an embodied sensor study | [Sensor overview](audit/research/embodied-sensor-utility/OVERVIEW.md), [overview PDF](output/pdf/embodied-sensor-overview.pdf), [full derivation](audit/research/embodied-sensor-utility/EXPOSITION.md) | Availability, signed MGW allocations and predictive loss; proposed offline evaluation against task loss, MI/CMI and masking baselines |
| Develop or review a result | [Mathematical workflow](MATHEMATICAL_PROBLEM_SOLVING_WORKFLOW.md), [discovery and durability blueprint](PID_DISCOVERY_VERIFICATION_AND_DURABILITY_BLUEPRINT.md) | Proof routes, counterexamples, failed attempts, formal checks, councils, and evidence preservation |
| Understand the AI-assisted process | [Reader contract](RESEARCH_READER_AND_VERIFICATION_CONTRACT.md), [evidence report](RESEARCH_PROCESS_EVIDENCE_2026_10_10.md), [10 October map](RESEARCH_RESULTS_2026_10_10.md) | Actual strategy, selection, review dependencies, checked examples, diagrams and open gaps; no measured workflow-superiority claim |
| Resume unfinished work | [Session handoff](SESSION_HANDOFF.md), [agent instructions](AGENTS.md) | Current evidence, remaining work and replay commands |

The recovery record lists the 38 categorical checks and 20 application checks. A separate [count-table supplement](audit/research/categorical-agreement-and-test-size/noisy-parity/README.md) works through 42 false implications on each of two tables. [Recovered proofs, recorded sensor examples and original print editions](audit/evidence/categorical-proofs-and-print-editions-2026-12-01.md)

The November PDF names the source as it stood in the linked original commit. Its present name is `MATHEMATICAL_FOUNDATIONS_2026_11.md`. The September file now uses the old name. See the [print comparison](audit/evidence/placement-and-editions-2026-12-21.md). The November foundation guide defines data rows, count-table rows, rule indices and inverse-matrix rows separately. It includes a revised diagram that connects each result to its evidence. The September edition keeps its original print and checks. [November foundation guide](MATHEMATICAL_FOUNDATIONS_2026_11.md) · [November PDF](output/pdf/mathematical-foundations-reader.pdf) · [Original November print inputs](https://github.com/sepahead/pid-rs/tree/7d129069df6e649a04a1c81770061526c01d0f40) · [September edition](MATHEMATICAL_RESULTS_GUIDE.md)

## References

This short list covers the principal PID/MI lineage. The exhaustive method-by-method bibliography,
including diagnostics, preprocessing, geometry, resampling, multiple testing, external code, and
entries with no dedicated paper, is in [`METHODS.md`](METHODS.md).

| Component | Reference |
|---|---|
| KSG mutual information | Kraskov, Stögbauer & Grassberger (2004), *Physical Review E* 69, 066138 |
| Discrete shared exclusions | Makkeh, Gutknecht & Wibral (2021). [Defining paper](https://doi.org/10.1103/PhysRevE.103.032149) · [Reference implementation](https://github.com/Abzinger/SxPID) |
| PID parthood foundation | Gutknecht, Wibral & Makkeh (2021). [Published paper](https://doi.org/10.1098/rspa.2021.0110) · [Preprint v2](https://arxiv.org/abs/2008.09535v2) |
| Continuous shared exclusions | Ehrlich et al. (2024), [Physical Review E 110, 014115](https://doi.org/10.1103/PhysRevE.110.014115) · [Authors’ estimator code](https://gitlab.gwdg.de/wibral/continuouspidestimator) |
| $I_{\min}$ PID | Williams & Beer (2010). [Defining preprint, v1](https://arxiv.org/abs/1004.2515v1) |
| $\bar r$ and $\bar v$ | Gutknecht et al. called the degrees *Shannon invariants* in 2025. The November 2026 revision calls them *Shannon observables*. [2025 definitions, v1](https://arxiv.org/abs/2504.15779v1) · [2026 revision, v2](https://arxiv.org/abs/2504.15779v2). The [source-only ratios](audit/research/normalized-shannon-arithmetic/README.md) agree in exact arithmetic when the target is the complete source tuple with positive entropy. |
| O-information | Rosas et al. (2019), [Physical Review E 100, 032305](https://doi.org/10.1103/PhysRevE.100.032305) |
| kNN sample complexity | Gao, Ver Steeg & Galstyan (2015). [Published paper](https://proceedings.mlr.press/v38/gao15.html) |

If you use this software in academic work, cite the specific method papers identified in
[`METHODS.md`](METHODS.md) and the software metadata in [`CITATION.cff`](CITATION.cff).

## Contributing and security

See [CONTRIBUTING.md](CONTRIBUTING.md), the new project-defined
[mathematical claim and blind-benchmark workflow](MATHEMATICAL_PROBLEM_SOLVING_WORKFLOW.md), and
[CODE_OF_CONDUCT.md](CODE_OF_CONDUCT.md). The workflow is process guidance, not scientific
evidence. Report security issues through the process in [SECURITY.md](SECURITY.md), not a public
issue.

## License

Project-authored material is licensed under either [MIT](LICENSE-MIT) or
[Apache-2.0](LICENSE-APACHE), at your option. The three renamed compatibility Works in
`audit/formal/latex/mathematical-results-guide/` are separate: `tagpdf-openaction-compat.tex`,
`hgeneric-uri-contents-compat.tex`, and `l3pdffile-filespec-f-compat.tex`. Each Work is licensed
under [LPPL 1.3c or later](LICENSE-LPPL-1.3c), as its SPDX and exact upstream-provenance header
records. These compatibility Works are not part of a published Cargo package.

Third-party font material retains its applicable terms and notices. Seven tracked static figure
PDFs are used across the mathematical results guide, the separate SxPID3 source-marginal audit,
and the numerical-assurance note. The guide uses four, the SxPID3 paper uses two, the numerical
note uses two, and the crosswalk is shared by the first two documents. They contain embedded
subsets of Source Sans Pro, Latin Modern Sans, or both; see
[THIRD_PARTY_NOTICES.md](THIRD_PARTY_NOTICES.md). The five complete input font files are
digest-selected during bounded regeneration and are not stored in this repository.
Exact local copies of the observed Source Sans OFL file, GUST Font License, and Latin Modern v2.004
manifest are retained and digest-bound. They are provenance records, not authentication or legal
determinations.

The source-specific mathematical-results-guide Pandoc TeX normalizer is distributed under the BSD
3-Clause license. It embeds exact Pandoc 3.1.3 and 3.10.2 template fragments. The retained upstream
notice, exact tag and commit locators, and transfer boundaries are in
[THIRD_PARTY_NOTICES.md](THIRD_PARTY_NOTICES.md). The normalizer is repository tooling and is not
part of a published Cargo package.
