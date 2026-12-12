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

## What pid-rs adds to shared exclusions

A **source** is an input. A **target** is the quantity to explain. Given two sensor readings, select every observation that matches either one. Does the target become more or less likely? [Makkeh, Gutknecht and Wibral (MGW)](https://arxiv.org/pdf/2002.03356v5) define the signed information of this event. They also show how to subtract shared parts to obtain separate contributions, called atoms. This repository builds on that definition. [Schick-Poland and colleagues](https://arxiv.org/abs/2106.12393) give a measure-theoretic extension. [Ehrlich and colleagues](https://doi.org/10.1103/PhysRevE.110.014115) give a distinct continuous quantity and an estimator. The categorical guarantees below apply to labels.

| Question | What the project adds | Why it matters |
|---|---|---|
| Can a controller pool trials matching either input? | [Two exact populations and a proof of the minimum of five occupied input pairs](audit/research/sensor-decisions/README.md) | The Williams–Beer minimum and the optimization of Bertschinger, Rauh, Olbrich, Jost and Ay agree across populations. Signed MGW redundancy shows that pooling reduces mean logarithmic loss in one and increases it in the other. Direct scoring also decides this question. |
| Is the sign reliable beyond the observed table? | [A worked finite-sample bound](audit/research/sensor-decisions/README.md#can-30000-observations-settle-the-sign) that allows empty cells and specified dependence | A positive MGW synergy passes the fixed 95% sign check for 30,000 independent binary trials. Storing 10,000 trials three times gives the same table and leaves the sign unresolved under this bound. |
| Can a rare event or rounding hide a contribution? | [Exact products and a proof for every entry of a three-source report](audit/formal/sxpid3-count-intervals/README.md) | Check the sign on the supplied counts, even when terms nearly cancel. The proof does not certify the compiled program or settle sampling error. |
| Where should another sensor go? | [A recovery test using intersections of surviving sensor groups](audit/research/sensor-decisions/README.md) | A third copy can correct a hidden error while adding zero clean information. The conclusion needs a justified set of possible readings and faults. |

These are project derivations, implementations and examples. Scientific priority and performance on a new task require separate evidence. Use the [research guide](MATHEMATICAL_RESULTS_GUIDE_CURRENT.md) for the assumptions, computations, earlier sources and negative results.

Stable categorical calculations accept instrument states or a fixed physical coding. The experimental logistic fit reports a numerical stopping result. The experimental neighbour-count heuristic can grow with sample size even when its inputs are independent. [Fixed categorical coding](audit/evidence/fixed-categorical-coding/README.md) · [Logistic solver](crates/pid-core/src/logistic.rs) · [Heuristic bounds](audit/evidence/heuristic-sketch-sample-size.md)

The geometry diagnostic now retains the spread of adjacent binary64 distances. Three specified points have pairwise standard deviation about $5.234\times10^{-17}$. The original result depended on their row order. [Worked example and original Rust output](audit/evidence/geometry-distance-spread/README.md)

## How the mathematical results fit together

Start with the quantity to explain, the observations and the decision. The first map groups 86 selected mathematical statements, including prior results. The letters carry over to the applications. Each arrow gives a reading direction. The [topic register and sources](audit/research/result-map/README.md) explain the scope. The [formal dependency graph](audit/formal/sxpid3-count-intervals/DEPENDENCIES.md) gives proof dependencies for the count and interval work.

![From categorical matches or continuous reference measures to ten groups of mathematical results](audit/research/result-map/research-routes.svg)

![How neural trials, robot measurements, sensor placement, control and continuous signals use the results](audit/research/result-map/research-decisions.svg)

## What the signed categorical results add

Can two sensor systems give the same best possible prediction loss for every finite decision problem, yet give opposite gains when the controller pools rows matching either sensor? Yes. [Two count tables and the minimum support](MATHEMATICAL_RESULTS_GUIDE_CURRENT.md#when-optimal-prediction-cannot-rank-two-pooling-rules) show why. For a different question, recovery after a hidden replacement, [compare the possible reports](audit/research/sensor-decisions/README.md). An extra copy can make recovery possible even when it adds zero clean information.

The [new interval proof](audit/formal/sxpid3-count-intervals/README.md) connects an order-based calculation to all 108 positions of a typed three-source report. The [dependency diagram](audit/formal/sxpid3-count-intervals/DEPENDENCIES.md) links 41 statements. The proof assumes decoded fields. Verifying the report parser and the compiled estimator remains separate. [Worked derivations, pages 42–51](output/pdf/mathematical-results-guide-current.pdf)

For three categorical sources, a checked proof now links all 108 returned products to real information values. It gives the same answer when one first computes a local value at each occupied outcome and then averages with its count. In a three-observation example, a signed atom has product $9/16$ and mean $\ln(9/16)/3<0$ nats. The proof fixes the sign even when a floating-point calculation is close to zero. [Exact statements and worked examples](audit/formal/sxpid3-decoded-real-means/README.md) · [Printed proof and input limits](output/pdf/categorical-decoded-inversion.pdf)

Four examples compare Makkeh, Gutknecht and Wibral's categorical shared exclusions (MGW) with simpler calculations on the **same counts**. An information contribution, also called an *atom*, is the part assigned to one combination of sources. Its signed mean can be negative. Natural logarithms give units of nats.

- **A neuron simulation, 651 stimulus settings.** Round basal and tuft input counts down to multiples of 100. Also retain one bit recording whether the original basal count exceeded the original tuft count. Predicting the most frequent spike class gives **486/651 correct** with or without that bit. Conditional mutual information gives its added information, **0.011554 nats per setting**. MGW assigns **−0.059624** to the bit alone and positive amounts to four other positions. Williams and Beer's minimum-specific-information method assigns exactly zero to the bit-alone position and three others and the entire gain to all three sources together. Predicting a withheld input level is a separate test. Adding the bit improved mean log loss for both ways of withholding levels at width 100 and worsened both at width 50. [Worked comparison and five signed values](audit/research/dendritic-stimulus-resolution/README.md) · [11-page report](output/pdf/dendritic-stimulus-resolution.pdf)
- **Robot wrist signals, two recorded failure tasks.** On LP4, predicting the most frequent recorded class gives **72/117 correct** from the overall class counts, the force trend, the torque trend or both. Given torque, force adds **0.017518 nats per episode**. Williams–Beer assigns exactly zero to information unique to force. MGW assigns **−0.000415** there and a larger positive joint contribution. On LP5 the torque-unique values are exactly zero and **−0.000804**. Using both signs gives **52/164** correct versus **47/164** from the overall class counts. These are descriptions of the recorded episodes. [Five-task comparison and exact products](audit/research/robot-wrist-slope-signs/EXPOSITION.md) · [Nine-page report](output/pdf/robot-wrist-slope-signs.pdf)
- **A test for an invalid entropy shortcut.** Makkeh, Gutknecht and Wibral already showed that, for a target copied from one source, a noisy second source can have negative unique information balanced by positive synergy. Their RndErr example uses Finn and Lizier’s binary table. The repository’s earlier two-source formula also gives this example and shows that each cell contributes a nonnegative synergy. With a constant middle source, the finite three-source calculation identifies which five contributions depend on the third source. Five signed means whose alternative source groups all contain the third source always sum to zero. They are all zero exactly when every occupied cell is alone in its row or in its column. In two four-observation tables, prediction is perfect and **all 16 Shannon subset entropies** agree. Yet the sum of the absolute values of the five means is **one-half ln(4/3) nats** in one table and **zero** in the other. Any nonnegative decomposition of that same zero sum gives five zeros. [MGW §VI.C, Table III](https://arxiv.org/pdf/2002.03356v5#page=11) · [Finn–Lizier §5.4](https://doi.org/10.3390/e20040297) · [Earlier two-source factorization and example](audit/evidence/finite-target-copy-mgw-synergy.md) · [Project proof and cell condition](audit/research/categorical-third-source-budget-sharpness/independent/copy-target/COPY-TARGET.md) · [Matrices and 11-page report](output/pdf/categorical-third-source-budget-sharpness.pdf)
- **A software test on the same 117 LP4 episodes.** Use the force-trend sign as the first source and as the target. The middle source is constant. Force predicts it in **117/117** episodes. Torque adds exactly zero conditional information. The force-by-torque counts, in down then up order on each axis, are **52, 25, 23 and 17**. The support test above gives a positive sum of absolute signed means. MGW gives **−0.244337 nats** to torque alone and **+0.244337** to force with torque. The other three means are exactly zero. Their signed sum is zero and their absolute values sum to **0.488674 nats**. These counts expose an incorrect program that treats zero added information as five zero contributions. The project uses a least-squares slope from all 15 axial readings. The donor's trend rule compares the first five with the last five. [Measured count table and exact test](audit/research/robot-wrist-copied-target/README.md) · [Six-page report](output/pdf/robot-wrist-copied-target.pdf)

Use conditional mutual information for added information, or score predictions under the loss and sampling scheme for the intended decision. The signed calculation identifies source combinations whose contributions offset one another under the named decomposition. [Quantified results guide](MATHEMATICAL_RESULTS_GUIDE_CURRENT.md) · [MGW defining paper](https://doi.org/10.1103/PhysRevE.103.032149) · [Williams–Beer defining paper](https://arxiv.org/abs/1004.2515v1)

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

Partial information decomposition (PID) describes which information about a target is shared by
several sources, is unique to one source, or is available only from sources together. This project exposes two shared-exclusions constructions. Each has its own input domain.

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

It also supplies diagnostics and statistics needed to assess a result: geometry checks, Shannon
invariants, explicitly declared resampling distributions, typed permutation/surrogate nulls,
multiple-testing correction, preprocessing, and structured run-logs. Generic resampling summaries
are descriptive unless a statistic-specific calibration theorem is supplied. The estimator core is
safe Rust (`#![forbid(unsafe_code)]`) and uses natural logarithms to report information in nats.

The estimator and run-log runtime code is implemented in Rust. The optional Python bindings call
the Rust core; Python scripts support verification, reference calculations, proof orchestration,
and publication tooling.

## Read, use, or continue the project

Two four-observation tables have the same 16 Shannon subset entropies and perfect target prediction. The absolute masses of their five signed categorical atoms differ after averaging. For a copied target and constant middle source, the occupied cells give an exact test for zero mass. For the separate four-angle population, the amplitude range determines whether four, seven or 7,278 even joint moments give the required accuracy. At zero amplitude the absolute error is zero and the relative error is undefined. At the first four-moment threshold, the error on the first harmonic axis equals the tolerance and fails the strict test. Above unit amplitude the proposed weight cannot define a probability density. [Count tables and applications](audit/research/categorical-third-source-budget-sharpness/EXPOSITION.md) · [Angular order choice](audit/research/angular-ray-monotonicity/MODEL-SELECTION.md) · [Public corrections and counterexamples](audit/evidence/corrections-and-counterexamples.md)

Choose the entry point for your task. Read the input assumptions and scientific cautions before
you interpret an estimate.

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
| Design independent categorical test tables | [Construct the independent tables](audit/research/independent-categorical-order/README.md) · [Illustrated paper](output/pdf/independent-categorical-order.pdf) | At a common source query, three tables are necessary and sufficient when the three binary sources and the target are mutually independent within each table. The test compares all 324 ordered rule pairs. The worked tables have 256 observations each. Removing any one of them makes the test accept 15 false inclusions. |
| Decide whether to record which stimulus setting is larger | [Shai simulation data](https://modeldb.science/180373) · [Study and simpler comparisons](audit/research/dendritic-stimulus-resolution/README.md) · [Illustrated report](output/pdf/dendritic-stimulus-resolution.pdf) | With settings recorded in ranges of 100 inputs, the bit leaves 486 of 651 class decisions correct and changes their probabilities. The signed shared-exclusions and Williams–Beer definitions allocate the same 0.01155 nats differently. |
| Compare recorded robot wrist trends | [Donor experiment](https://doi.org/10.1007/978-1-4615-5725-8_23) · [UCI data](https://doi.org/10.24432/C5M89N) · [Study](audit/research/robot-wrist-slope-signs/EXPOSITION.md) · [PDF](output/pdf/robot-wrist-slope-signs.pdf) · [Trace comparison](audit/research/robot-wrist-slope-signs/trace-provenance.json) | Five task tables use 463 records. LP2 and LP3 assign different targets to the same 47 transfer cases. An extra trend can reduce same-table log loss even when the most frequent class stays the same. |
| Trace corrections and counterexamples | [Public findings index](audit/evidence/corrections-and-counterexamples.md) · [Changelog](CHANGELOG.md) | Exact assumptions, adverse examples, source revisions and current results |
| Study the mathematics | [November results guide](MATHEMATICAL_RESULTS_GUIDE_CURRENT.md) · [PDF](output/pdf/mathematical-results-guide-current.pdf) · [Foundation guide](MATHEMATICAL_FOUNDATIONS_2026_11.md) | Finite categorical results, continuous angular accuracy, neighbour counts, worked examples and the source and limits of each check |
| Recompute the November 2026 finite results | [Dependent-window counterexample](DEPENDENCY_COLORED_SXPID_CONCENTRATION.md), [registry controls](audit/research/finite-three-source-controls/README.md) and [three-source weighted counts](audit/research/three-source-alphabet-counts/README.md) ([PDF](output/pdf/three-source-alphabet-counts.pdf)) | Exact counting for 300 overlapping triples, twelve finite-registry controls and 22 Lean theorems for heterogeneous labels and finite row weights. A [separate stock proof](audit/research/three-source-w02/README.md) checks both assertions of the original eighteen-family test. |
| Find the supported states of three categorical sources and a target | [Proof and examples](audit/research/three-source-supported-states/README.md), [PDF](output/pdf/three-source-supported-states.pdf) and [22 weighted-count statements](audit/research/three-source-supported-states/LEDGER.md) | The weight of a complete state determines where all 18 local shared-exclusion calculations are finite. An eight-row parity example tests what happens at an absent state. |
| Recompute two target-conditioned information ratios | [Definitions and numerical examples](audit/research/normalized-shannon-arithmetic/README.md) · [PDF](output/pdf/normalized-shannon-arithmetic.pdf) | Exact rounding from supplied binary64 inputs, including the comparison of 184 Rust reports with two reference calculations |
| Analyze coarse, middle and fine categorical readings | [Structural proof and count examples](audit/research/nested-categorical-sources/EXPOSITION.md) · [PDF](output/pdf/nested-categorical-sources.pdf) | When every finer label determines the next coarser label on the support, only three of 18 atom nodes can carry information about the chosen target. A separate count product tests this relation. Its smallest failing value depends on the total count and the number of occupied fine labels. |
| Check what Lean verified about real logarithms | [Two library bounds](audit/formal/real-log-library-read/HOSTED-RESULTS.md) · [Four proof attempts](audit/formal/real-log-odd-tail/HOSTED-RESULTS.md) · [Two import runs](audit/formal/decoded-real-log-import/HOSTED-RESULTS.md) | Two existing inequalities and a joint library import passed. Four registered attempts at the sharper bound failed. A [later proof](audit/formal/sxpid3-count-intervals/README.md) passed separately. |
| Bound rounding in finite categorical information | [Signed logarithm proof](audit/research/signed-log-certificate-enclosure/EXPOSITION.md) · [PDF](output/pdf/signed-log-certificate-enclosure.pdf) | For a returned coordinate from an admitted three-source table with up to 1,024 occupied rows, the interval is at most two output grid units wide. Two occupied rows attain the bound at each scheduled precision. A worked example gives a narrower real bound after one more term. |
| Decide what a zero source-match value can tell you | [Agreement patterns and minimum test sizes](audit/research/categorical-agreement-and-test-size/README.md) · [Illustrated report](output/pdf/categorical-agreement-and-test-size.pdf) | Four observations give zero at all 18 rules and both targets, while the original labels carry half a bit of mutual information. A complete count-order test for three independent, nonconstant source bits needs ten occupied keys and sixteen observations when all three target labels occur at one reference. |
| Check all three-source information products | [Proof for every admitted mathematical input](audit/research/categorical-decoded-inversion/README.md) · [Six-page report](output/pdf/categorical-decoded-inversion.pdf) · [Two calculations on 20 inputs](audit/research/categorical-decoded-product-checks/README.md) | Each file gives 108 positive rational products. The product of the appropriate lower atoms recovers each cumulative value. Two exact calculations agreed on 2,160 entries, including the 648 from six earlier certificates. |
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
| Compare source representations | [Source-partition report](audit/research/source-coupling-compression/EXPOSITION.md), [PDF](output/pdf/source-coupling-compression.pdf) | Bounds on the total change of the MGW atoms when sources are recoded: a coupling bound with exact three-source weights, lower bounds from mutual information with a closed-form best bound, a recoverable-tuple counterexample and exact checks on two public occupancy recordings; the published range bound is tighter on every distribution with a change; development evidence only, revised 31 October 2026 |
| Plan an embodied sensor study | [Sensor overview](audit/research/embodied-sensor-utility/OVERVIEW.md), [overview PDF](output/pdf/embodied-sensor-overview.pdf), [full derivation](audit/research/embodied-sensor-utility/EXPOSITION.md) | Availability, signed MGW allocations and predictive loss; proposed offline evaluation against task loss, MI/CMI and masking baselines |
| Develop or review a result | [Mathematical workflow](MATHEMATICAL_PROBLEM_SOLVING_WORKFLOW.md), [discovery and durability blueprint](PID_DISCOVERY_VERIFICATION_AND_DURABILITY_BLUEPRINT.md) | Proof routes, counterexamples, failed attempts, formal checks, councils, and evidence preservation |
| Understand the AI-assisted process | [Reader contract](RESEARCH_READER_AND_VERIFICATION_CONTRACT.md), [evidence report](RESEARCH_PROCESS_EVIDENCE_2026_10_10.md), [10 October map](RESEARCH_RESULTS_2026_10_10.md) | Actual strategy, selection, review dependencies, checked examples, diagrams and open gaps; no measured workflow-superiority claim |
| Resume unfinished work | [Session handoff](SESSION_HANDOFF.md), [agent instructions](AGENTS.md) | Current integration checkout, reading order, unfinished milestones, checks, and branch/worktree procedure |

For project work, compare at least ten materially distinct routes before an important decision.
Include no action and the simplest applicable non-PID route. Obtain independent-first written
council critiques, inspect the exact evidence, and retain dissent and shared dependencies. The
agent instructions define the required review lenses and claim-packet rules.

Finish small coherent milestones with applicable checks and unsigned commits. Verify pushed
objects and required hosted evidence, then integrate accepted work into main under the documented
procedure. Assess each useful fragment of an older branch or worktree. Preserve proofs,
counterexamples, corrections, and failed routes with their evidence and disposition before
retirement. Update the handoff so the next session can recover both the work and its limits.

The [PDF directory](output/pdf/) contains the publication companions. The blueprint's PDF is
[alongside its source](PID_DISCOVERY_VERIFICATION_AND_DURABILITY_BLUEPRINT.pdf). Use the current
claim decision and its exact evidence, including negative results, to assess a mathematical claim.
A PDF's appearance, successful build, or file hash does not establish that claim. A handoff is a
dated navigation aid. Check current source, Git state, and decision records again when you resume.

## Method provenance and claim boundary

**“New in pid-rs” means an implementation, API, composition, diagnostic, or engineering contribution
new to this repository; it is not a claim of scientific novelty.** The exhaustive, versioned map
from methods to papers, external reference code, Rust/Python entry points, feature gates, repository
contributions, and unsupported requests is [`METHODS.md`](METHODS.md). Its machine-readable source
is [`method-catalog.json`](method-catalog.json).

The [November mathematical results guide](MATHEMATICAL_RESULTS_GUIDE_CURRENT.md) and its
[PDF](output/pdf/mathematical-results-guide-current.pdf) cover the exact bootstrap example,
fitted quantizers, source-partition optimization, count-table encoding and 22 checked count statements. It also covers the original eighteen-family formula, two normalized Shannon ratios and six three-source categorical certificates. The 23 November edition pairs ten project results with the published methods they use. Each entry gives the assumptions, evidence and scope.

Three further archived formulas reached the same proof step in a second stock Lean attempt. Each passed 22 module replays and stopped before the original assertion values were checked. [Inputs, diagnostics and recorded limits](audit/evidence/three-original-reachable-attempt-2026-11-21/README.md)

A separate test of one artificial example with 83 table positions recovered 167 declaration records. The 85th term reader exceeded its 4 GiB memory limit before it returned a record. The two remaining term readers and the numerical checks did not run. [Inputs, measured limit and partial results](audit/evidence/index-family-observer-v4-attempt-2026-11-21/README.md)

The [foundation guide](MATHEMATICAL_FOUNDATIONS_2026_11.md) and its
[28-page PDF](output/pdf/mathematical-foundations-reader.pdf) map nine foundational result families and six
companion packages to their exact objects, assumptions, formulas, evidence, costs, uses, nonclaims,
and governing sources. The guide
keeps categorical MGW shared exclusions, continuous Ehrlich shared exclusions, Williams–Beer
$I_{\min}$, BROJA, and KSG in separate semantic lanes. It is a navigation layer, not a replacement
for the method catalog, claim packets, or detailed proofs. Two local builds of the November source reproduced its 28-page PDF byte for byte. The current check reads the committed PDF, its metadata and the byline on page one. A strict check of a fresh November build on Ubuntu remains open. The September edition has its own v5 checks for PDF structure and navigation. [Edition evidence](audit/evidence/categorical-proofs-and-print-editions-2026-12-01.md#two-editions-of-the-foundation-guide) · [September PDF check](scripts/check-mathematical-results-guide-pdf.sh)

The separate [categorical MGW mean bridge](audit/formal/lean-prefix-mgw-mean/PUBLICATION.md) and
[nine-page PDF](output/pdf/prefix-mgw-mean.pdf) give exact mean identities for a finite categorical distribution and
convergence for a specified prefix statistic. A worked independent-binary example shows why a
positive short-prefix mean need not indicate dependence. Its three locally accepted exports use a
separate replay package; they add no Rust/Python estimator or confidence guarantee and do not
change the frozen aggregate Lean baseline. The [worked finite-order example](MATHEMATICAL_RESULTS_GUIDE_CURRENT.md#which-positions-get-positive-weight-after-taking-a-logarithm) explains which positions can acquire positive weight and gives the exact error after a finite number of terms.

The prefix score and the mutual information of the observed frequency table can have different means on the same data. Take two independent observations of an independent fair binary source and target. If both coordinates change between the rows, the horizon-one prefix score is one nat and empirical mutual information is $\ln 2$ nats. Otherwise both values are zero. The event has probability $1/4$, so the means are $1/4$ and $(\ln 2)/4$ nats. The population mutual information is zero. [Finite-prefix definition and example](audit/formal/lean-prefix-mgw-mean/EXPOSITION.current.md) · [Empirical mutual information example](audit/research/source-coupling-compression/EXPOSITION.md)

The [finite-prefix bias companion](audit/formal/lean-prefix-mgw-bias/PUBLICATION.md) bounds the
difference between a population MGW atom and the expectation of that prefix statistic. The
bounds show how a finite horizon can distort an atom before sampling error is considered. Their
support and probability-floor premises concern the population; observed sample occupancy does
not establish them. The [five-result theorem map](audit/formal/lean-prefix-mgw-bias/THEOREM_MAP.md)
links each bound to its quantified statement and complete proof. This separate package supplies
no confidence interval, continuous-PID transfer, or Rust estimator implementation.

The [finite-prefix gradient paper](audit/research/finite-prefix-mgw-gradient/EXPOSITION.md) and
[PDF](output/pdf/finite-prefix-mgw-gradient.pdf) derive the difference between a categorical MGW
atom derivative and a sampled prefix derivative. Its [eleven-target proof map](audit/formal/lean-prefix-mgw-gradient/THEOREM_MAP.md)
separates the full-row score identity, derivative-bias bound, finite encoder mapping and IID second
moments. The intended use is a finite stochastic encoder with an evaluable score; practical value
still needs comparison with direct differentiation and task-based evaluation.

The [first-hit and cancellation companion](audit/formal/lean-stopped-prefix-probability/PUBLICATION.md)
proves finite first-hit measure factorization and mass, including zero-probability endpoints.
Its deterministic complete-anchor return rule makes both defined prefix contributions zero.
The [standalone PDF](output/pdf/stopped-prefix-probability.pdf) explains all three results and
why zero future increments alone do not prove a stopped-gradient method. Exact local proof
sources and failed approaches are retained; portable theorem replay and a Rust sampler remain open.
The motivation is to omit provably zero arithmetic updates without changing a finite prefix sum.
A worked camera–acoustic example shows the categorical inputs, offline target label and each
increment. It explains when direct table evaluation is simpler and why no sensor or training
improvement follows from cancellation alone.

The separate [support-change note](audit/research/support-change-mi-cusp/EXPOSITION.md) and
[PDF](output/pdf/support-change-mi-cusp.pdf) explain a negative result: every cell probability can
have zero derivative while mutual information has opposing one-sided derivatives. The complete
hand calculation retains the failed quadratic attempt. Its formalization is open. It shows why
support assumptions cannot be omitted from derivative-based learning arguments.

The [publication checker guide](scripts/README.md) records the exact profile, commands and
historical replay boundaries. Earlier v1, v2 and Pandoc 3.1.3 observations remain available there;
they do not certify the current document. PDF checks establish bounded artifact properties, not
mathematical truth, estimator validity or application readiness.

The [comparison with alternative and complementary methods](PID_ALTERNATIVES_AND_INCREMENTAL_VALUE.md)
names recent fusion and interaction models alongside MI/CMI, ablation, Shapley–Taylor, Bayesian
information gain and other PID definitions. It states what added value must be demonstrated and
when a simpler method should be preferred. No comparative performance advantage is claimed.
It also derives the limits of synergy-only objectives and documents a count-based occupancy
example where positive added information coexists with worse fitted-predictor log loss, with
steps for analysis, learning and acquisition under explicit assumptions.

The separate [Galadriel and sensor-placement guide](PID_SENSOR_PLACEMENT_AND_GALADRIEL_GUIDE.md)
and its [rendered PDF](output/pdf/pid-sensor-placement-and-galadriel-guide.pdf) distinguish three
offline synthetic PID studies across two binaries: the frozen CREBAIN categorical conformance
study, a generated categorical XOR MGW PID2 study, and a separate continuous Ehrlich PID2
sign-parity study. It keeps all three separate from a proposed, unimplemented placement research
program. The guide gives a self-contained finite-categorical MGW definition and worked atom, explicit
physical-to-categorical examples with multiple cameras and microphones and optional thermal input,
empirical-versus-population obligations, resource and retained latency boundaries, ten application
designs, direct non-PID comparators, and a 140-lens hostile checklist. It claims no current map
optimizer, transfer between the categorical and continuous functionals, field validity, causal
result, real-time qualification, or evidence that PID should replace coverage, task loss, MI/CMI,
ablation, failure testing, Gaussian-process placement, Fisher design, or Bayesian experimental
design.

The [embodied-sensor report](audit/research/embodied-sensor-utility/EXPOSITION.md) and its
[full PDF](output/pdf/embodied-sensor-utility.pdf) derive how exogenous availability weights signed
categorical MGW atoms in Bayes log-loss gain. Both predictors observe the same mask under a fixed
complete-data law; data-dependent missingness needs the stated conditional-law alternative.
Subset MI already determines this oracle objective. The report gives a locally checked classical
conditional Bayes/MI bridge, handwritten availability/MGW derivations, exact controls,
source-derived Rust costs and a proposed offline two-camera study with optional
audio. It separates information availability, attained predictive loss and physical control.
Its [finite-PMF foundation](audit/formal/lean-finite-logscore/PUBLICATION.md) has four locally
checked Lean targets: probability mass, actual finite expectation, supported Gibbs inequality,
and log-score decomposition, lower bound and attainment. A separate [13-target classical
conditional continuation](audit/formal/lean-finite-logscore/conditional/EXPOSITION.md) locally checks
fixed-law posterior, supported expected loss, Bayes risk, MI/CMI gains and a supplied-forecast
loss-gap identity. The availability-mask and signed-MGW application derivations remain handwritten.
There is no new sensor benchmark, implemented learner or completed consumer integration; portable
and hosted replay of these local formal results remain open.

The source-pinned [research blueprint](PID_DISCOVERY_VERIFICATION_AND_DURABILITY_BLUEPRINT.md) and
its [derived human PDF](PID_DISCOVERY_VERIFICATION_AND_DURABILITY_BLUEPRINT.pdf) document the
PrimeGaps proof-engineering review, semantic nontransfer firewall, exact categorical SxPID3
proposal, autoresearch protocol, formal-tool limits, and durable branch/worktree promotion process.
Its [machine-readable transfer ledger](audit/evidence/primegaps-to-pid-transfer-ledger-v1.json)
binds the dated historical 20-lens review and exact anchors. A separately identified 1 September
2026 closure applies 20 mandatory core lenses plus 50 additional artifact-specific lenses and
compares ten materially distinct routes without rewriting that ledger. The SxPID3 Programs A--E
remain open; these artifacts are a research design
and audit record, not an accepted higher-source certificate or evidence for KSG, continuous PID,
population inference, or scientific novelty.

The [ecosystem capability and gap matrix](ECOSYSTEM_CAPABILITIES.md) projects this catalog and the
assurance registry onto four exact historical consumer snapshots. Its
[machine-readable contract](ecosystem-capabilities.json) records retained boundaries and missing
evidence. Every consumer integration remains `not_claimed`. The matrix does not establish current
compatibility, integration, qualification, operational validation, or application validity.
It also classifies pid-rs as a standalone, protocol-neutral library and tooling project: pid-rs is
not an NCP peer, provider, or consumer and receives no NCP role receipt.

The catalog uses these distinctions consistently:

| Label | Meaning |
|---|---|
| Paper-defined | The mathematical quantity or estimator is defined in a cited publication. |
| Paper-derived | pid-rs composes published quantities or algorithms; the composition itself may have no dedicated paper or theorem. |
| Project-defined | The diagnostic, contract, report, or workflow is specified by this repository and is not presented as a published mathematical method. |
| External reference code | A cited authors' or independent implementation is used for bounded comparison; it is not vendored or silently treated as proof. |
| No implementation | The request is explicitly unsupported; no feature flag or status label implies hidden code. |

Selected boundaries that are easy to confuse:

| Surface | Provenance and code/paper status |
|---|---|
| Categorical SxPID | Paper-defined shared-exclusions functional; stable direct empirical-PMF implementation. Abzinger/SxPID is external reference code. |
| Typed SxPID interpretation | Project-defined API and serialization contract: pointwise and empirical-PMF-averaged atoms have distinct types and carry an explicit claim boundary. It changes no paper-defined atom or numerical estimator. |
| Fitted quantized categorical PID | Project-defined compositions of fitted equal-width transforms with categorical SxPID or $I_{\min}$; stable code for declared quantized estimands, with no dedicated estimator paper claimed. |
| Certified categorical SxPID2 reference | Project-defined, source-only audit tool for canonical exact count tables. It reconstructs all 24 averaged two-source informative, misinformative, and signed-net cumulative/atom expressions and returns directed MPFR dyadic enclosures under an explicit trust boundary. It does not certify `pid-core` binary64 output, population inference, higher-source or continuous PID, or downstream validity. See the [tool contract](audit/tools/certified-sxpid/README.md), [conditional-assurance paper](audit/formal/latex/certified-sxpid2-executable-assurance.tex), and [rendered PDF](output/pdf/certified-sxpid2-executable-assurance.pdf). |
| Two-source categorical SxPID count-to-atom formal bridge | Project-defined Lean assurance over paper-defined categorical quantities. From supplied exact positive-total counts it covers all 24 fixed informative, misinformative, and signed-net cumulative and concrete Möbius-atom coordinates, exact products, and sign/zero equivalences. It does not prove publication-to-Lean correspondence, component-atom nonnegativity, rows-to-counts, Rust/binary64/parser/certifier refinement, support-change transfer, a higher-source result, or population validity. See the [formal audit](audit/formal/TWO_SOURCE_SXPID_COUNT_ATOM_BRIDGE.md). |
| Finite-alphabet plug-in convergence | New project-defined theoretical-validation note for existing paper-defined PID functionals and selected Shannon quantities. It defines no new estimator and makes no scientific-novelty claim. See the [proof and evidence boundary](FINITE_ALPHABET_PLUGIN_CONVERGENCE.md). |
| Support-change-tolerant averaged categorical SxPID continuity | Project-defined exact-real validation of the paper-defined categorical functional. On one fixed complete finite Cartesian-product alphabet and fixed full redundancy lattice, joint-law-averaged informative, misinformative, and signed net cumulatives and atoms admit explicit total-variation moduli across support creation and deletion without a positive population cell-mass floor. Pointwise disappearing-key values, changing alphabets or quantizers, binary64 refinement, estimator calibration, scientific priority, and consumer validity remain outside the claim. |
| SxPID concentration under a dependency coloring | New project-defined validation for the paper-defined categorical SxPID functional. “Coloring” qualifies the sampling theorem, not PID: there is no measure called “colored PID,” and the label is not attributed to Makkeh, Gutknecht, or Wibral. It adds no estimator or public API. It includes one-$\Lambda$ cumulative bounds, general-source Möbius-row bounds, and complete two-source bounds. Exact diamond analysis sharpens only the synergy modulus to $\Lambda-\eta$. The [derivation](DEPENDENCY_COLORED_SXPID_CONCENTRATION.md), [LaTeX source](audit/formal/latex/dependency-colored-sxpid-concentration.tex), [PDF](output/pdf/dependency-colored-sxpid-concentration.pdf), [Lean local-continuity core](audit/formal/lean/PidFiniteConvergence/LocalContinuity.lean), [fraction-exact and high-precision generator](scripts/generate-dependency-colored-sxpid-oracle.py), and [bounded Rust implementation comparison](crates/pid-core/tests/dependency_colored_sxpid_oracle.rs) state separate evidence boundaries. |
| Continuous shared exclusions / PID2 | Ehrlich et al. define the redundancy estimator and two-source atom reconstruction. pid-rs implements that paper-defined core experimentally and adds project-defined report, split-sample, cross-fit, exact-reduction, and represented-coordinate compatibility contracts. The [revision-4 arithmetic assurance](PID2_REPRESENTED_COORDINATE_ASSURANCE.md) and its [checked PDF](output/pdf/pid2-represented-coordinate-assurance.pdf) derive the represented-coordinate policy, exact witnesses, counterexamples, checker boundary, costs, and nonclaims. They check bounded binary64 fixtures, hostile mutations, and binding parity; they do not validate estimator consistency, population support, calibration, external replication, or all possible input tuples. |
| Incomplete / full continuous PID3 | The incomplete result is a project-defined availability diagnostic, not a complete PID. The full lattice is research-only reference reproduction whose mixed-dimensional branches lack a general consistency result. |
| General mixed-variable shared exclusions | Schick-Poland et al.'s arXiv v2 proposes an auxiliary-indicator/RCP/Radon–Nikodým construction for a finite source family under stated Radon/Borel premises, intended to cover discrete, continuous, and mixed variables. pid-rs neither implements it nor adjudicates pointwise existence or version-independence at null conditioning events or for target-local Radon–Nikodým representatives. Barà et al.'s narrower discrete-target/continuous-source estimator is not implemented here. |
| Heuristics / Lorentz KSG | The project-defined `heuristic_sketch` score has a lower bound that grows with sample size even under independence. Use it only as a formula diagnostic. The other heuristics and the paper-derived Lorentz KSG adaptation have no pid-rs consistency result for their target settings. [Proof and finite checks](audit/evidence/heuristic-sketch-sample-size.md) |
| Shannon redundancy/vulnerability | Target-based $\bar r$ and $\bar v$ use mutual information about a specified target. The project-defined $\mathrm{Red}^{\circ}$ and $\mathrm{Vul}^{\circ}$ use only the source entropies. The complete source tuple as target gives the special case below. [Definitions and arithmetic](audit/research/normalized-shannon-arithmetic/README.md) |
| Resampling and testing | Moving-block bootstrap, permutation schemes, and BH/BY use cited or standard procedures; pid-rs adds typed assumptions, failure retention, and provenance, not a generic calibration theorem. |
| Run logs and Python bindings | Project engineering around the estimator code; no statistical-method paper is claimed for the schema, replay tooling, wrappers, or result classes. |
| Software identity | Project-defined software infrastructure with stable local Rust and Python code; it has no defining method paper and makes no scientific-novelty claim. |

For two sources, the four averaged atoms reconstruct the joint mutual information:

$$
I(S_1,S_2;T)
=\mathrm{Red}+\mathrm{Unq}(S_1)+\mathrm{Unq}(S_2)
+\mathrm{Syn}.
$$

A screening statistic can give the same value for two different decompositions. Take independent fair source bits $S_1,S_2$. Compare a fair target independent of both with a target that copies $S_1$. In each case the co-information $I(S_1;T)+I(S_2;T)-I(S_1,S_2;T)$ is zero, and every source-only statistic sees the same law. The sum of the four atoms is zero in the first case and $\ln 2$ nats in the second. [Co-information definition and sign convention](METHODS.md#co-informationdiscrete--discrete-co-information)

There is also an exact relation between the target-based and source-only degrees in the table. Let $S$ be the complete tuple of finite categorical sources and suppose its entropy $H(S)$ is positive. Choosing $T=S$ gives $I(T;S)=H(S)$, $I(T;S_i)=H(S_i)$ and $I(T;S_i\mid S_{-i})=H(S_i\mid S_{-i})$, where $S_{-i}$ omits source $i$. Substitution into the two published ratios yields the two source-only entropy ratios in exact arithmetic for this target. The source-only Rust functions take rows and the target-based reports take mutual information values, with different numerical checks. [Target-based formulas](https://arxiv.org/abs/2504.15779v1) · [Source-only definitions and code](crates/pid-core/src/invariants.rs)

Pointwise and averaged SxPID atoms are deliberately different public types. A
`SxPointwiseAtom` belongs to one distinct positive-mass joint realization under the complete
supplied PMF; repeated input rows contribute to that realization's empirical probability rather
than creating different pointwise values. Its containing record retains `empirical_count` and
`empirical_probability`. An `SxAveragedAtom` is the empirical-PMF plug-in expectation

$$
\Pi^\pm(\alpha)
=\sum_r\widehat p(r)\pi^\pm(r,\alpha),
\qquad
\Pi(\alpha)=\Pi^+(\alpha)-\Pi^-(\alpha).
$$

It is not, in general, a mutual information, a population expectation, or an unbiased population
estimate; unobserved states are absent and no finite-sample bias correction is applied. Both types
retain the paper-defined informative and misinformative Möbius components, while `net_nats()` is
derived from them. Exact-real components are non-negative, but Möbius subtraction can leave a tiny
negative binary64 residual at zero, and the sign of a much smaller net can be unresolved when its
components nearly cancel. Use a scale-aware tolerance; values are never clamped.

Their serialized `SxAtomInterpretation` is a **project-defined** contract that names the
shared-exclusions SxPID measure and records aggregation scope, antichain-coordinate semantics,
statistical-information domain, and the need to retain the containing coordinate/realization
record. It also states that an atom alone establishes none of intentional deception, causal
effect, fault attribution, per-source responsibility, measure-independent decomposition, or an
unbiased population estimate. Those exclusions are software interpretation guards, not a new
theorem or a claim attributed to the defining paper. A bare atom omits its concrete coordinate and,
for pointwise output, its realization; extracting a bare `f64` discards the remaining contract.
Source/target names, complete matrix shapes, and input hashes must be supplied by the caller or a
run log rather than inferred from this categorical result.
Persisted consumers must require the exact supported interpretation-contract revision; treating a
higher unknown revision as compatible would defeat the fail-closed vocabulary.

Categorical three- and four-source decompositions use the full redundancy lattice: 18 and 166
atoms, respectively. The continuous 18-atom extension is retained only behind the explicit
mixed-dimensional research gate described below.
[Lyu, Clark & Raviv (2026)](https://doi.org/10.1103/8rzp-w5z1) show why this computability claim
must remain separate from satisfying every desired cross-subsystem consistency property of a
multivariate lattice PID. Their result is not, by itself, evidence of a code defect or a direct
refutation of categorical SxPID.

## Finite-alphabet plug-in convergence (new project analysis)

The [finite-alphabet plug-in convergence note](FINITE_ALPHABET_PLUGIN_CONVERGENCE.md) proves an
exact-real result for fixed finite alphabets and fixed lattices. It covers categorical SxPID for
2–4 sources, Williams--Beer $I_{\min}$ for 2–3 sources, and finite-alphabet Shannon entropy, mutual
information, co-information, and O-information. Under i.i.d. or strictly stationary and ergodic
sampling, the quantities evaluated on the empirical frequencies of the first $n$ rows converge almost surely as $n$ grows. Normalized ratios also need a
strictly positive population denominator. The paper-defined PID and Shannon quantities keep the
origins listed in [METHODS.md](METHODS.md); only this validation analysis is new in pid-rs. The
note retains the derivations, counterexamples, and rejected stronger claims for later audit.
The same result has a standalone [LaTeX paper](audit/formal/latex/finite-alphabet-plugin-convergence.tex)
and a checked [PDF rendering](output/pdf/finite-alphabet-plugin-convergence.pdf).

For i.i.d. data, the note also gives a conservative time-uniform envelope from Hoeffding's
inequality and union bounds. A usable support-stabilization time needs a known positive lower bound
on the smallest supported cell mass, $p_{\min}$. The stable fitted-wrapper design requires independent training. The general theorem conditions on training. The frozen map must be measurable with respect to the training sigma-field
and raw input. It must return a valid finite output with conditional probability one. Evaluation
rows must be conditionally i.i.d. given the training sigma-field.

The pinned Lean project checks the deterministic exact-real continuity core, heterogeneous keyed
categorical events, a finite equivalence-union load theorem, and supplied-count bridges for
categorical SxPID. For every natural-valued count function with positive total on a complete finite
two-source key space, the first bridge derives the four signed-net averaged cumulatives from exact
event counts. A separate
[count-to-atom bridge](audit/formal/TWO_SOURCE_SXPID_COUNT_ATOM_BRIDGE.md) fixes all 24
informative, misinformative, and signed-net cumulative and concrete Möbius-atom coordinates, proves
the concrete two-source inversion and averaging algebra, constructs exact rational and real
products, and reduces every coordinate's sign and zero to comparison of its product with one.
Event and paper-facing semantics are a reviewed repository transcription, not an independently
derived publication-correspondence theorem. Component-atom nonnegativity, rows or bytes to counts,
Rust, binary64, support-change transfer between laws, more than two sources, and population
validity remain out of scope. The checker inventories all 339 source declarations across eight
imported modules, audits all 246 named source theorem axiom bases, SHA-256-binds both supplied-count
bridges, and separately compiles digest-pinned semantic contracts. Contract examples are not
counted as named-theorem axiom audits. A separate 100-digit Decimal generator and
companion Rust test
compare a bounded set of 2-, 3-, and 4-source SxPID tables, 2- and 3-source $I_{\min}$ tables, tie
crossings, realization-key changes, and pointwise omission of an absent realization on the listed
support face. The Rust test separately checks fitted-quantizer wrappers against direct categorical
calls. This evidence is not a general proof or a global floating-point error bound.

This base result does not establish binary64 asymptotic convergence, dependence or drift
guarantees, validity for sliding windows, same-row or changing-transform fitting, arbitrary fold
pooling, or statistical calibration. It is not a scientific-novelty claim.

### Support-change-tolerant averaged SxPID continuity (new project analysis)

The
[support-change-tolerant theorem](SUPPORT_CHANGE_TOLERANT_AVERAGED_SXPID_CONTINUITY.md)
keeps one complete finite Cartesian-product alphabet, source count, keyed event map, and full
redundancy lattice fixed while probability cells enter or leave support. It applies to
joint-law-averaged informative, misinformative, and signed net cumulatives and atoms. It does not
apply to pointwise values at disappearing realization keys, changing alphabets, or changing
quantizers. It removes the positive support-mass-floor premise only from this exact-real averaged
deterministic transfer.

Write $\eta=d_{\mathrm{TV}}(p,q)$. For each fixed finite system, the component envelopes have
leading order $\eta\log(1/\eta)$ and the signed-net envelopes have leading order
$2\eta\log(1/\eta)$; the fixed branch and Möbius terms are
$O_{\mathcal F}(\eta)$. Fixed-system, fixed-atom witnesses show that any family covering the
displayed systems with a common leading coefficient needs at least one for components and at
least two for signed net atoms. This is worst-case leading-order optimality only. It does not say
that every atom attains these coefficients, make lower-order or complete moduli sharp, or produce
an alphabet-independent bound. The coefficients change if distance is restated using
$\lVert p-q\rVert_1=2\eta$.

Two probability tables show how the support size affects a bound on signed synergy. The tables have four occupied cells and differ by 49 of 200 counts. A bound that uses the exact support size can be smaller than the local bound. A larger upper bound on the support size can reverse their order. [Worked example, assumptions and exact counts](audit/research/two-source-synergy-bound-example/README.md) · [Illustrated PDF](output/pdf/two-source-synergy-bound-example.pdf)

The [revision-3 claim](claims/SX-SUPPORT-FREE-CONTINUITY-001/claim-v3.md) and retained
[counterexamples](claims/SX-SUPPORT-FREE-CONTINUITY-001/failures/exact-counterexamples.md)
record why there is no global linear modulus, pointwise support-boundary theorem, active-face
entropy substitution, signed-residual maximum shortcut, arbitrary truncated-lattice transfer, or
alphabet-independent modulus. The historical packet identifier contains `SUPPORT-FREE`, but
user-facing claims use **support-change-tolerant** because the alphabet, event map, and lattice
remain fixed.

The result has a standalone
[LaTeX paper](audit/formal/latex/support-change-tolerant-averaged-sxpid-continuity.tex) and
[reproducible PDF](output/pdf/support-change-tolerant-averaged-sxpid-continuity.pdf).
Lean checks [finite-vector algebra](audit/formal/lean/PidFiniteConvergence/SupportChangeContinuity.lean),
the exact [heterogeneous keyed event map](audit/formal/lean/PidFiniteConvergence/SxEventBridge.lean),
and the [finite equivalence-union load bound](audit/formal/lean/PidFiniteConvergence/FractionalCover.lean)
with source, target-restricted, and target-event corollaries. The separate
[two-source count/event bridge](audit/formal/lean/PidFiniteConvergence/TwoSourceCountEventBridge.lean)
starts from supplied exact natural counts with positive total and checks the four fixed two-source
signed-net cumulative logarithms and positive-support averages. The further
[count-to-atom bridge](audit/formal/lean/PidFiniteConvergence/TwoSourceMobiusAtomBridge.lean)
checks all 24 informative, misinformative, and signed-net cumulative and concrete Möbius-atom
coordinates, their exact rational and real products, and uniform scaled-log sign and zero
equivalences. Neither bridge proves the support-change logarithmic transfer between laws, the
published component-atom nonnegativity theorem, rows or bytes to counts, Rust or floating-point
refinement, certifier/parser execution, higher-source lattices, or statistical and population
validity.

An implementation-separated
[generator](scripts/generate-support-change-tolerant-sxpid-oracle.py) uses exact rational structure
and high-precision Decimal logarithms. Its digest-bound corpus contains 18 law pairs and replays 36
count tables through the stable two- through four-source categorical route. It retains equality
witnesses, support creation and deletion, endpoint records, falsifiers, and every returned
coordinate. The
[Rust replay](crates/pid-core/tests/support_change_tolerant_sxpid_oracle.rs) is bounded conformance
evidence, not the analytic proof, an executable refinement theorem, an interval-certified
binary64 result, or independent review.

The deterministic modulus can consume a separately justified law-distance radius. For the
result under a dependency coloring below, total variation is at most $D_n/2$ only on the declared
law-distance event. This composition does not validate the coloring, remove an explicit drift
bias, remove the exponential alphabet factor, or calibrate repeated alerts.

### Categorical SxPID under a dependency coloring (new project analysis)

The separate
[SxPID concentration analysis under a dependency coloring](DEPENDENCY_COLORED_SXPID_CONCENTRATION.md)
applies to a declared deterministic grouping of observations. Each complete source–target
observation has the same probability distribution on a finite set of joint states.
The observations in each nonempty color class must be mutually independent.
Dependence across colors can be arbitrary. For class sizes $n_j$, it uses the exact proof proxy

$$
V_n=\left(\sum_j\sqrt{n_j}\right)^2
$$

and gives a finite-sample empirical-law tail, a telescoping all-prefix envelope, an explicit
average-law drift term, and local common-support SxPID atom bounds. The local result gives one
$\Lambda$ bound for each cumulative informative, misinformative, or net term. It transfers this
bound through the exact Möbius row norm for a general source count. For two sources, redundancy
and unique information retain the $\Lambda$ bound. Exact ordinary- and conditioned-diamond
analysis gives the smaller synergy modulus $\Lambda_{\mathrm{syn}}=\Lambda-\eta$ and sharper
averaged synergy caps. This pointwise-key route still requires support containment and a positive
population support floor. The separate averaged support-change-tolerant theorem above removes
that floor only from its deterministic averaged transfer on a fixed complete alphabet. These are
new project-defined validation results for the published functional. They are not new PID
definitions, estimators, or scientific-priority claims. In particular, “dependency coloring”
describes the sampling assumption and concentration proof; it does not name a “colored PID”
measure and is not terminology attributed to the SxPID authors. A fixed-width finite-output map of i.i.d.
innovations is one valid corollary when residue classes use disjoint innovation blocks.
The displayed envelope proves almost-sure exact-real plug-in consistency under the sufficient
condition
$V_n\log(n)/n^2\to0$; a fixed color count is sufficient. The displayed drift envelope proves
convergence to a fixed reference law when that sufficient condition holds and the explicit bias
term tends to zero. These are not necessary conditions under a stronger sampling theorem.

The result does not cover pairwise-only independence, data-adaptive colors, circular windows,
an unspecified mixing premise, continuous SxPID, or a support floor estimated from the same rows.
Its Lean modules check deterministic exact-real subclaims only. They do not formalize probability,
path integration, SxPID identification, the published component-nonnegativity theorem, or the
analytic identification of the conditioned-diamond coordinates with net SxPID synergy. Lean proves
the exact ordinary-diamond diameter; the exact candidate-extrema form, sharp union-reciprocal
bound, and normalized corollaries for the eight conditioned-diamond coordinates; the exact
five-coordinate conditioned-nested diameter; and the refined logarithmic linearization chain.
The conditioned-nested zero-side-mass witness is algebraic only. It is not a supported
common-law perturbation or an SxPID-realizability claim. The
standard-library generator uses exact rational arithmetic for finite identities and 400-digit
Decimal arithmetic for logarithms. It audits all 64 ordered conditioned-diamond coordinate pairs
in each of seven rational cases, plus the ordinary-diamond and conditioned-nested exact identities
on the same inputs. The cases include zero-lift and unnormalized algebra-only boundaries. It
reconstructs three counterexamples where the endpoints are valid but one componentwise lift is
negative. Nine cases with six positive displayed masses that sum to one realize all exact
minimum/maximum regimes.
Two cases attain the refined gradient bound exactly; their ratio to the older reciprocal bound is
$999/1000$. It also enumerates other falsifying constructions, six full two-source pointwise and
averaged local-modulus challenges, including one bounded near-tightness case for the
$\Lambda-\eta$ synergy modulus, six two-cell cases that reject applying that modulus to other
atoms, and one fixed overlapping-window population law. The Rust test uses a scale-aware
$32\,\mathtt{f64::EPSILON}$ tolerance for reconstructed logarithmic constants and bounds. It uses
an absolute $32\,\mathtt{f64::EPSILON}$-nat ceiling for categorical estimator outputs. These
bounded checks are not a global binary64 certificate or external review. A separate bounded
numerical suite checks ten adaptive refined-modulus cases and six endpoint-ceiling cases against
400-digit references for the exact real values represented by the parsed binary64 inputs. Stored
hexadecimal payloads bind each parsed operand and subtraction result. The cases include adjacent
branch-seam inputs, the exact lower endpoint of the upper-branch floor ratio, and strict-support
boundaries with normal or subnormal positive floors. Its upper modulus branch uses the normal ratio
$q_{\mathrm{floor}}/p_{\min}$ and rejects selected unstable inverse-quotient and cancellation
routes.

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

## Capabilities

| Area | Implemented surface |
|---|---|
| Continuous MI | KSG mutual information with exact Chebyshev neighbour queries and strict-radius marginal counts. |
| Continuous shared exclusions | Default-off experimental $I_\cap^{\mathrm{sx}}$ redundancy and PID2; partial/full continuous PID3 are separately labelled research surfaces. |
| Empirical categorical SxPID | `discrete_sxpid2`, `discrete_sxpid3`, and `discrete_sxpid_n` (2–4 sources), with direct empirical-PMF pointwise and averaged signed atoms. |
| Explicit quantization | Reusable fitted equal-width quantization followed by categorical SxPID or $I_{\min}$ for a declared quantized estimand. |
| Alternative discrete PID | Williams–Beer $I_{\min}$ via explicit empirical-PMF APIs. This is a different measure; do not pool its atoms with $I_\cap^{\mathrm{sx}}$. |
| Screening and diagnostics | Shannon invariants with typed defined/undefined normalized-ratio states, intrinsic dimension, distance concentration, sampled four-point delta summaries, and the `exp0` diagnostic program. |
| Preprocessing | Explicit constant-column policies, fitted-state/training hashes, standardization, PCA, CountSketch projection, seeded observation-noise sensitivity, and supervised PLS. |
| Observation-noise provenance | Experimental typed Rust declarations and application reports for added Gaussian noise. No Python or run-log schema 2 exposure exists. |
| Resampling/inference | Declared moving-block resampling distributions, random-origin kNN subsample diagnostics, typed permutation/surrogate nulls, complete failure outcomes, and BH/BY adjustment provenance. |
| Reproducibility | Seeded RNG, serial/parallel identity tests, structured estimator reports, typed package-safe software identity, and bounded `pid-runlog` replay/consistency checks. |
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
    println!("Red={:.4} Syn={:.4}", pid.red.net_nats(), pid.syn.net_nats());
    Ok(())
}
```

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

To learn equal-width bins from training rows, fit the transform once and reuse its edges on the
evaluation rows.

```rust,ignore
use pid_core::stable::quantized::{
    fitted_quantized_sxpid2, EqualWidthQuantizer, QuantizerConfig,
};

// Fit on training rows, then reuse exactly those edges on evaluation rows.
let s1_quantizer = EqualWidthQuantizer::fit(s1_train, 8, QuantizerConfig::default())?;
let s2_quantizer = EqualWidthQuantizer::fit(s2_train, 8, QuantizerConfig::default())?;
let target_quantizer = EqualWidthQuantizer::fit(target_train, 8, QuantizerConfig::default())?;
let s1 = s1_quantizer.transform_with_report(s1_eval)?;
let s2 = s2_quantizer.transform_with_report(s2_eval)?;
let target = target_quantizer.transform_with_report(target_eval)?;
let result = fitted_quantized_sxpid2(&s1, &s2, &target)?;
let pid = result.pid;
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

Categorical SxPID final empirical-PMF component averaging and selected two-source PID synergy
formulas now sum their already represented binary64 operands exactly and round once, ties-to-even;
pointwise SxPID Möbius inversion remains compensated. This removes incidental operand-order
effects only for those named final multisets, not estimator, logarithm, probability, or sampling
error. The complete bit-width and rounding derivations, scoped counterexamples, rejected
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
    println!("MI={:.3} nats", report.estimate_nats);
    Ok(())
}
```

Runnable examples provide better-sized synthetic systems:

```bash
cargo run --release -p pid-core --features experimental-continuous --example ksg_and_pid
cargo run --release --example discrete_sxpid
```

The [recorded office-sensor example](audit/evidence/real-occupancy-sensors-example-2026-09-08.md)
([standalone PDF](output/pdf/recorded-office-sensors.pdf))
uses 20,560 UCI measurements. It fits light and CO₂ bins on training data, calculates categorical
MGW atoms, and compares MI, CMI and fixed prediction scores. Its worked count calculation shows
why signed contributions matter and why positive synergy alone cannot justify another sensor.
The binary occupancy target produces an explicit refusal from the continuous estimator. On the later 9,752 minutes, adding CO₂ to light increased mean log loss. The gain rounded from the counts is **−0.003318968 nats per minute**. Adding the three rounded terms printed in the original display gives −0.003318969. A different calculation sets every carbon dioxide label to a constant. The sum of the four absolute changes in the signed contributions rounds to 0.911417033 nats from the counts and 0.911417034 from the previously printed contributions. [Count calculation and prediction rules](audit/evidence/occupancy-fixed-predictor-loss-decomposition-2026-09-10.md)
A reproduced follow-up uses MGW's source-matching union as a forecast. It has worse log loss
and Brier score than light alone and joint matching on all three inspected recordings.
The report retains the five-rule comparison and portable calculator; no predictive advantage
from PID is established.

Download the three files from [UCI Occupancy Detection](https://doi.org/10.24432/C5X01N), then run:

```bash
cargo run --locked --release -p pid-core --features experimental-continuous \
  --example occupancy_sensors -- DATA_DIRECTORY
```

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
  narrower nearest-neighbour PID method for a discrete target with continuous sources; pid-rs does
  not implement that method, and its restricted orientation does not close the general gap.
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
- `pid2_isx` combines KSG MI terms with an independently estimated $I_\cap^{\mathrm{sx}}$
  redundancy term. Their
  finite-sample biases differ, so a small near-zero atom may be estimator error.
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
  matrices stay fixed. IID aligned observations alone do not ensure this property. Fixed blocks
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

The suite triangulates analytic, external, and standalone reference paths with internal identities:

- KSG MI against the closed-form Gaussian-channel value
  $-\tfrac12\ln(1-\rho^2)$.
- The integer KSG local-count arithmetic against a standard-library-only 80-digit Decimal
  harmonic-number oracle: 6,920 exhaustive rectangular-arithmetic outer-box tuples through 16
  samples plus 1,278 fixed stress tuples through one million samples. The outer box is not
  asserted to equal the runtime unique-shell image. Two reference metrics are kept separate on this
  selected finite corpus: the maximum difference from `binary64(stored Decimal prefix text)` is
  `8 * f64::EPSILON` nats with 40 ties. Under the checker's stated 160-digit Python `Decimal`
  directed-rounding semantics, a separate enclosure of the exact harmonic rational certifies a
  unique maximum below `9.761311 * f64::EPSILON` nats, including the fixed stress rows. Both remain
  below the reviewed `32 * f64::EPSILON`-nat ceiling. Exact-rounded 80-digit references differ
  textually on 6,509 rows and numerically on 5,934 rows, but all 8,198 pairs convert to the same
  binary64 value. After canonical finite-Decimal validation, an exact `Fraction(Decimal)`
  comparator subtracts and orders all 8,198 stored/exact-rounded pairs without ambient Decimal
  precision. The selected association's compiled Rust test directly classifies the complete
  corpus as 354 positive zeros, no negative zeros, and 7,844 nonzeros, with finiteness and
  source-swap checks before classification.
  These are not ULP, universal, or portable results and do not validate neighbor search or counts,
  an estimator, population support, or PID. The active
  [revision-4 claim](claims/KSG-INTEGER-HARMONIC-001/claim-v4.md) and retained
  [Decimal](claims/KSG-INTEGER-HARMONIC-001/failures/decimal-reference-metric-conflation-v4.md),
  [modular](claims/KSG-INTEGER-HARMONIC-001/failures/modular-zero-residue-collisions-v4.md), and
  [SMT-LIB](claims/KSG-INTEGER-HARMONIC-001/failures/smtlib-shape-and-snapshot-v4.md) failures
  separate scientific mutations from representation/checker controls and record the remaining
  human and implementation cuts. The bounded arithmetic core is scoped green; repository and
  publication integration remain a 13-gate **NO-GO**. The
  [current revision index](claims/KSG-INTEGER-HARMONIC-001/revision-index.md) records that exact
  composite-v12 qualification is terminal at C12 `01466e88b0550333c2718f1716289e9642e30dc6`,
  with `Q12 = false`, `R12 = permanently_unissued`, and `L12 = not_adjudicated`. That operational
  outcome neither refutes the scoped arithmetic result nor supplies integration credit; any future
  lifecycle needs a separately specified evidence contract.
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
- The fixed finite-alphabet plug-in path against an implementation-separated,
  standard-library-only, 100-digit
  Decimal oracle. Its digest-bound corpus covers all coordinates in listed 2-, 3-, and 4-source
  SxPID tables, 2- and 3-source $I_{\min}$ tables, minimizer-tie crossings, realization-key changes,
  and pointwise omission of an absent realization on the listed support face. The Rust test
  separately checks fitted-quantizer wrappers against direct categorical calls. This is bounded
  implementation evidence, not the convergence proof,
  external review, population validation, or a global binary64 bound.
- The support-change-tolerant averaged categorical theorem against an implementation-separated
  standard-library generator using exact rational structure and high-precision Decimal logarithms.
  Its digest-bound corpus contains 18 law pairs and replays 36 count tables through the stable
  two- through four-source categorical route, including equality witnesses, support creation and
  deletion, endpoint records, retained falsifiers, and every returned coordinate. This is bounded
  conformance evidence, not the analytic proof, a refinement theorem, an interval-certified
  binary64 result, or independent review.
- The SxPID result under a dependency coloring against a fraction-exact and 400-digit Decimal
  standard-library challenge generator. The
  corpus enumerates pairwise-only, copied-color, singleton-color, adaptive-color,
  unspecified-mixing, net-weight half-factor, support-boundary, marginal-only, and new-support
  failures. It also checks the class-size proxy that is optimal within the declared
  Hölder–Hoeffding proof scheme,
  telescoping allocation, all displayed bounds on six committed two-source law pairs, and one
  fixed-width overlapping-window population law. The Rust test compares the fixed-window law and
  all six local perturbation pairs with the categorical implementation under an absolute
  $32\,\mathtt{f64::EPSILON}$-nat ceiling. It uses a scale-aware tolerance with the same multiplier
  when it reconstructs stored logarithmic constants and bounds. Ten adaptive-modulus cases and
  six endpoint-ceiling cases separately challenge branch seams, cancellation, ratio rounding,
  exact payload identity, and overflow with normal and subnormal positive floors. This is bounded internal evidence, not
  a proof of the stochastic theorem or a general binary64 certificate.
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

`pid_core::software_identity()` and Python `pid_core_rs.software_identity()` expose the same typed,
format-1 envelope. This is **new project-defined software infrastructure**, implemented locally in
Rust and bound directly into Python; it is not an estimator, has no defining paper, and claims no
new mathematics or statistical result. Python also exposes the identical function under
`pid_core_rs.stable.software_identity`.

The envelope deliberately separates five interpretation domains:

| Domain | What it identifies | What it does not establish |
|---|---|---|
| Public Rust declaration signature | Epoch/revision/status for the exact proposed release-scope feature profiles, backed by pinned-tool declaration snapshots. | A cryptographic signature, Python API/ABI, numerical behavior, estimand definitions, package-version compatibility, authenticity, or a 1.x promise. |
| Source | A layout-matched workspace Git commit, Cargo package metadata, or a typed unavailable reason, with route-scoped clean/dirty/unknown state. | Authorship, authenticity, archive equality, or whole-repository cleanliness. |
| Build context | Compiler version when available, target, Cargo profile, optimization level, debug-information flag (not debug assertions), and exact enabled `pid-core` features. | Dependencies, linker inputs, arbitrary compiler flags, environment, or executable identity. |
| Reference artifacts | Manifest-declared SHA-256 of the exact raw canonical repository-file bytes; layout-matched workspace builds verify the current files. | A guarantee that packaged builds contain or re-verify those files, API compatibility, estimator validity, application suitability, data quality, or cross-platform numerical identity. |
| Attestation | Explicitly `none` in format 1. | Any executable, dependency-graph, source, or supply-chain attestation. |

The workspace observation is a build-time snapshot, not a live repository monitor. Its Git probes
discard ambient repository, worktree, object-overlay, replacement, graft, configuration,
pathspec, and global/system-attribute overrides. Cargo invalidation covers the package tree,
workspace markers and attribute locations, linked-worktree routing, index/shared-index files,
effective repository config, bounded `objects/info` metadata, and the active files/reftable
reference state without recursively watching the complete `.git` or object database. Unsupported
ref-storage payloads, config includes, incomplete probes, and recovery states retain a deliberately
absent watch path so the next Cargo invocation rechecks them. The final typed source result also
controls that recovery watch, so a transient failure cannot be cached behind a separately healthy
route probe. Git older than 2.45 cannot establish workspace cleanliness and therefore reports
`unknown` with the recovery watch retained. Re-running the build script does not rewrite unchanged
generated identity bytes. The clean/dirty observation assumes repository metadata and package
files are not concurrently mutated during the bounded probe; repeated status/input checks and a
final HEAD check catch ordinary mid-probe changes but do not make the observation atomic. Under
that assumption, any effective `filter` attribute on a tracked package path (including unset or
unconfigured values), `attr.tree`, a tracked symbolic link, or a tracked gitlink makes the package
working-tree state `unknown`, and no external clean-filter command is executed. These broader
invalidation watches do not broaden the serialized clean/dirty scope beyond `crates/pid-core`. The
build aborts if an end-of-run recheck finds that the typed source, layout route, or exact bound
reference bytes changed after their initial observation.

Declaration snapshots live at immutable revision-scoped paths and retain their generation tool,
toolchain, original host, explicit rustdoc target, and format. The evidence update is intentionally two-phase: a source commit first
contains the code whose declarations are captured, and the following evidence commit adds the
snapshots and registry entry. The source commit therefore need not contain those snapshot bytes at
their recorded paths. Append preservation is checked against every HEAD-reachable commit that
touched the registry, the direct tip parents, and monotone source ancestry. After a committed
binding, each snapshot path's exact bytes are also checked throughout its reachable full history.
Git evidence queries discard ambient routing/configuration, disable replacement/graft overlays,
and require the canonical worktree root to match the files being checked. This still cannot cover
an unreachable never-merged branch or history absent from the presented repository and is not a
cryptographic signature, transparency log, or timestamp.

`exp0` now places this same envelope under its existing `build_provenance` configuration key rather
than maintaining a second ad hoc representation. Digest equality is useful for exact forensic
comparison only; interpret the referenced catalog and scope instead of treating a hash match as a
validity certificate.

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

## Source use and registry status

The 0.9 review prerelease is distributed only through GitHub as source, scope records, provenance,
and checksum manifests. Version 0.9.0 is not published to crates.io or PyPI, and docs.rs does not
host 0.9.0 documentation. Do not treat registry installation commands for 0.9.0 as
available.

Use its checksum-verified source archive or pin the exact peeled commit corresponding to the source
offered for review. A Git dependency can be recorded as follows:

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

## Python

The Python extension supports CPython 3.11 or newer. Its distribution name is `pid-core-rs`; the
import name is `pid_core_rs`. No 0.9.0 wheel or source distribution is
published to PyPI. Build and test the exact tagged source tree locally instead:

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

The workspace MSRV is Rust 1.89 and is checked in CI. The optional `parallel` feature must remain
bit-identical to the serial estimator path.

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
| $\bar r$ and $\bar v$ | Gutknecht et al. called the degrees *Shannon invariants* in 2025. The November 2026 revision calls them *Shannon observables*. [2025 definitions, v1](https://arxiv.org/abs/2504.15779v1) · [2026 revision, v2](https://arxiv.org/abs/2504.15779v2) |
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

The recovery record lists the 38 categorical checks and 20 application checks. A separate [count-table supplement](audit/research/categorical-agreement-and-test-size/noisy-parity/README.md) works through 42 false implications on each of two tables. [Recovered proofs, recorded sensor examples and original print editions](audit/evidence/categorical-proofs-and-print-editions-2026-12-01.md)

The November foundation guide defines data rows, count-table rows, rule indices and inverse-matrix rows separately. It includes a revised diagram that connects each result to its evidence. The September edition keeps its original print and checks. [November foundation guide](MATHEMATICAL_FOUNDATIONS_2026_11.md) · [November PDF](output/pdf/mathematical-foundations-reader.pdf) · [Original November print inputs](https://github.com/sepahead/pid-rs/tree/7d129069df6e649a04a1c81770061526c01d0f40) · [September edition](MATHEMATICAL_RESULTS_GUIDE.md)
