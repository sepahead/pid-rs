# How to find a result and check it

Sepehr Mahmoudian · January 2027

**Start with the decision.** A partial information decomposition (PID) assigns information about a target to combinations of inputs. Its contributions depend on the definition. For categorical shared exclusions, Makkeh, Gutknecht and Wibral (MGW) use matches to an observed input. The [worked example](README.md#what-pid-rs-adds-to-shared-exclusions) separates a probability, the information in a report and the cost of an action. The [two maps](audit/research/result-map/README.md) connect the examples to the mathematics.

[Recorded data](#recorded-data-and-decisions) · [Grouping](#what-can-another-input-change) · [Counts](#from-a-row-to-an-exact-count) · [Arithmetic](#what-does-the-program-compute) · [Sampling](#which-conclusions-survive-sampling) · [Continuous data](#when-the-inputs-are-continuous) · [Proof status](#which-claim-is-open) · [Software](#software-and-reproduction) · [Earlier work](#earlier-work-and-failed-attempts)

Each table pairs an installed report with the input listed by the [publication check](scripts/check-formal-pdf-set.sh). A source can be Markdown or TeX. Installation means a copy is in this repository. Read the limitations, later corrections and current claim decision before using a result. For the authors of an original definition, use the [method catalog](METHODS.md). Cite Sepehr Mahmoudian (2026), *How to find a result and check it*, with the exact revision and [software citation](CITATION.cff).

## Where to start

[Results by question](MATHEMATICAL_RESULTS_GUIDE_CURRENT.md) · [Foundations](MATHEMATICAL_FOUNDATIONS_2026_11.md) · [Earlier editions and corrections](MATHEMATICAL_RESULTS_GUIDE.md) · [Figures by topic](reading/figures.md) · [Reproduce the views](reading/reproduction.md)

Select **Zoom in** below a diagram to open a large image. For drawings in a preserved publication input use the figure collection. A number in the results guide refers to the current printed page.

Choose an [application](README.md#what-worked-in-applications) or one of
[ten results](README.md#ten-mathematical-results-and-the-decisions-they-support).
The [ranking criteria](audit/research/result-map/RANKING.md) explain the order.
The [contribution review](audit/evidence/application-contributions-2027-01-01.md)
distinguishes the question about shared information, the published method
and the project result. [All 21 answers for readers](README.md#what-worked-in-applications)
· [Register for programs](audit/research/result-map/applications.json)
· [How to check the expected answer](audit/evidence/workflow-reference-checks-2027-01-01.md)
· [Repeat the ten numerical comparisons](audit/research/result-map/attribution.py)
· [What depends on the ten results?](audit/research/result-map/DEPENDENCIES.md)
· [Which count changes a room forecast?](audit/research/result-map/ROOM-FORECAST.md)

The [evidence by statement](audit/research/result-map/SCOPE.md) gives the limits
of each check. Use the [worked formal examples](audit/research/result-map/USES.md)
to compare the statements that passed with the changes that failed.

- [Which commands reveal whether feedback was active?](reading/worlds.md) · [Study and limitations](audit/research/wrist-command/FEEDBACK.md) · [Repeat the 80 runs](audit/research/wrist-command/REPLAY.md#repeat-the-two-world-comparison)
- [How can a wrong probability still give a useful answer?](reading/room.md) · [Check the sixteen constructed cases](audit/research/result-map/ROOM.md)
- [Can a reader recover the spike labels?](audit/research/partition-agreement/README.md)
- [Which forecasts helped on recordings of brain activity?](audit/research/recorded-imaging/README.md)
- [Can a contrast label replace a relaxation-time label in 7 tesla brain scans?](audit/research/recorded-imaging/quantitative/README.md) · [What if the acquisition changes?](audit/research/recorded-imaging/quantitative/transfer/README.md)
- [Which calculation certifies the sign of a very small number?](audit/research/component-bounds/README.md)
- [Which assumptions did the formal proofs use?](audit/research/statement-proofs/README.md)
- [Did the PDF reader change the mathematical text?](audit/evidence/pdf-reader-2026-12-22/README.md)

| Question or record | Input | Report |
|---|---|---|
| Current mathematical results guide | [Source](audit/formal/latex/mathematical-results-guide-current/print.md.in) | [PDF](output/pdf/mathematical-results-guide-current.pdf) |
| Which events are matched and which values are averaged? | [Source](audit/formal/latex/mathematical-foundations/print.md.in) | [PDF](output/pdf/mathematical-foundations-reader.pdf) |
| Which definitions and assumptions underlie categorical shared exclusions? | [TeX](audit/formal/latex/foundational-shared-exclusions-pid-audit.tex) | [PDF](output/pdf/foundational-shared-exclusions-pid-audit.pdf) |
| Which estimator outputs and input refusals have a second calculation? | [Source](audit/evidence/cross-implementation-reverification-2026-09-26.md) | [PDF](output/pdf/cross-implementation-reverification.pdf) |
| How are candidate proofs tested and failed attempts preserved? | [TeX](audit/formal/latex/mathematical-problem-solving-workflow.tex) | [PDF](output/pdf/mathematical-problem-solving-workflow.pdf) |

**Other formats.** [Categorical studies in order](audit/research/categorical-studies-index.md) · [Foundations audit in Markdown](FOUNDATIONAL_SHARED_EXCLUSIONS_PID_AUDIT.md) · [Mathematical audit protocol](PID_MATHEMATICAL_AUDIT_PROTOCOL.md) · [Discovery and preservation proposals](PID_DISCOVERY_VERIFICATION_AND_DURABILITY_BLUEPRINT.md) · [Blueprint PDF](PID_DISCOVERY_VERIFICATION_AND_DURABILITY_BLUEPRINT.pdf)

## Recorded data and decisions

[Ten applications, alternatives and limits](audit/research/result-map/APPLICATIONS.md) · [Which robot labels survive?](audit/research/partition-agreement/robot/RESULTS.md) · [Recovering a command](audit/research/wrist-command/RESULTS.md) · [Imitating a teacher and steering](audit/research/spiking-readout/RESULTS.md) · [Proofs for control and recovery](audit/research/result-map/decisions/REPLAY.md)

| Question or record | Input | Report |
|---|---|---|
| Does carbon dioxide improve the fitted probability of binary office occupancy? | [Source](audit/evidence/real-occupancy-sensors-example-2026-09-08.md) | [PDF](output/pdf/recorded-office-sensors.pdf) |
| Do motion indicators help classify the number of people in a room? | [Source](audit/research/recorded-light-and-motion/README.md) | [PDF](output/pdf/recorded-light-and-motion.pdf) |
| What change in information allocation is forced by the two motion readings? | [Source](audit/research/signed-motion-marginal-envelopes/README.md) | [PDF](output/pdf/signed-motion-marginal-envelopes.pdf) |
| Can log loss change when the most frequent robot failure label stays the same? | [Source](audit/research/robot-wrist-slope-signs/EXPOSITION.md) | [PDF](output/pdf/robot-wrist-slope-signs.pdf) |
| What must cancel when the target is copied from the wrist reading? | [Source](audit/research/robot-wrist-copied-target/README.md) | [PDF](output/pdf/robot-wrist-copied-target.pdf) |
| Does an extra stimulus bit help in a neuron model? | [Source](audit/research/dendritic-stimulus-resolution/README.md) | [PDF](output/pdf/dendritic-stimulus-resolution.pdf) |
| What must be measured to compare sensors on an embodied agent? | [Source](audit/research/embodied-sensor-utility/OVERVIEW.md) | [PDF](output/pdf/embodied-sensor-overview.pdf) |
| How would the proposed sensor comparison work? | [Source](audit/research/embodied-sensor-utility/EXPOSITION.md) | [PDF](output/pdf/embodied-sensor-utility.pdf) |
| Why can buying the most informative sensor first cost 24 errors in 64 cases? | [Source](PID_SENSOR_PLACEMENT_AND_GALADRIEL_GUIDE.md) | [PDF](output/pdf/pid-sensor-placement-and-galadriel-guide.pdf) |
| Which possible states survive a lost or corrupted reading? | [Source](audit/research/fault-tolerant-shared-exclusions/EXPOSITION.md) | [PDF](output/pdf/fault-tolerant-shared-exclusions.pdf) |
| Which software boundaries must an application check? | [TeX](audit/formal/latex/ecosystem-compatibility-audit.tex) | [PDF](output/pdf/ecosystem-compatibility-audit.pdf) |

Read the [two controller calculations](audit/research/sensor-decisions/README.md) and [extension](audit/research/sensor-decisions/EXTENSION.md) before treating a probability as a control signal. Check [proposed tests for embodied systems](audit/research/embodied-sensor-utility/PUBLICATION.md), the [ecosystem audit](ECOSYSTEM_COMPATIBILITY_AUDIT.md) and [simpler alternatives](PID_ALTERNATIVES_AND_INCREMENTAL_VALUE.md). The room studies share one recording. The office study uses different data and labels.

## What can another input change?

| Question or record | Input | Report |
|---|---|---|
| What does a new reading add when the underlying observations stay fixed? | [Source](audit/evidence/mgw-fixed-world-added-information-2026-09-09.md) | [PDF](output/pdf/mgw-fixed-world-added-information.pdf) |
| How can synergy survive a perfect target copy? | [Source](audit/evidence/finite-target-copy-mgw-synergy.md) | [PDF](output/pdf/finite-target-copy-mgw-synergy.pdf) |
| What happens when one input contains another? | [Source](audit/research/nested-categorical-sources/EXPOSITION.md) | [PDF](output/pdf/nested-categorical-sources.pdf) |
| When is the bound for a third input attained? | [Source](audit/research/categorical-third-source-budget-sharpness/EXPOSITION.md) | [PDF](output/pdf/categorical-third-source-budget-sharpness.pdf) |
| Can an independent label change the allocation without improving a forecast? | [Source](audit/research/independent-label-shared-exclusions/README.md) | [PDF](output/pdf/independent-label-shared-exclusions.pdf) |
| How much can the allocation change when source labels are merged? | [Source](audit/research/source-coupling-compression/EXPOSITION.md) | [PDF](output/pdf/source-coupling-compression.pdf) |
| How does the number of possible states enter a synergy bound? | [Source](audit/research/two-source-synergy-bound-example/README.md) | [PDF](output/pdf/two-source-synergy-bound-example.pdf) |
| How can rounding change a normalized information ratio? | [Source](audit/research/normalized-shannon-arithmetic/README.md) | [PDF](output/pdf/normalized-shannon-arithmetic.pdf) |

For the [third-input check](audit/research/categorical-third-source-budget-sharpness/README.md), separate equality in a bound from an observed gain. See the [ratio tests](audit/research/normalized-shannon-ratios/README.md), [target-copy proof record](audit/formal/lean-mgw-target-copy/PUBLICATION.md) and [log-score proof record](audit/formal/lean-finite-logscore/PUBLICATION.md). For the recoding report use the [rounding correction](audit/evidence/source-partition-bounds-correction-2026-11-18.md) and [sign supplement](audit/evidence/source-partition-sign-margin-2026-11-19.md).

## From a row to an exact count

| Question or record | Input | Report |
|---|---|---|
| Which quoted strings encode a label? | [Source](audit/research/categorical-state-token/README.md) | [PDF](output/pdf/categorical-state-token.pdf) |
| Which entries belong to one categorical state? | [Source](audit/research/categorical-state-arrays/README.md) | [PDF](output/pdf/categorical-state-arrays.pdf) |
| When are two input files identical? | [Source](audit/research/categorical-whole-count-input/README.md) | [PDF](output/pdf/categorical-whole-count-input.pdf) |
| What makes a count table canonical? | [TeX](audit/formal/latex/canonical-count-tables.tex) | [PDF](output/pdf/canonical-count-tables.pdf) |
| Which rows belong to a union of matching events? | [Source](audit/research/categorical-counted-events/README.md) | [PDF](output/pdf/categorical-counted-events.pdf) |
| Which of the 18 three-source rules imply one another on a table? | [Source](audit/research/categorical-count-order/README.md) | [PDF](output/pdf/categorical-count-order.pdf) |
| Can replacement of a target change the comparison? | [Source](audit/research/categorical-target-replacement/README.md) | [PDF](output/pdf/categorical-target-replacement.pdf) |
| How few independent product tables and observations suffice to test event inclusion? | [Source](audit/research/independent-categorical-order/README.md) | [PDF](output/pdf/independent-categorical-order.pdf) |
| Which observations suffice to distinguish two source rules? | [Source](audit/research/categorical-agreement-and-test-size/README.md) | [PDF](output/pdf/categorical-agreement-and-test-size.pdf) |
| Which implications fail on noisy parity tables? | [Source](audit/research/categorical-agreement-and-test-size/noisy-parity/README.md) | [PDF](output/pdf/categorical-agreement-noisy-parity.pdf) |
| How do alphabet sizes enter weighted event counts? | [Source](audit/research/three-source-alphabet-counts/README.md) | [PDF](output/pdf/three-source-alphabet-counts.pdf) |
| Which 18 families occur in the original three-source test? | [Source](audit/research/three-source-w02/README.md) | [PDF](output/pdf/three-source-w02.pdf) |
| When are all local values finite? | [Source](audit/research/three-source-supported-states/README.md) | [PDF](output/pdf/three-source-supported-states.pdf) |

Follow the [logical order](audit/formal/lean-sx-dnf-order/EXPOSITION.md) and [its formal checks](audit/formal/lean-sx-dnf-order/README.md). For the original calculations see the [premises](audit/formal/three-source-original-premises/README.md), [first three formulas](audit/research/three-source-original-first-three/README.md), [finite proof obligations](audit/research/three-source-original-reachable-v3/README.md) and [host checks](audit/research/three-source-w03-compositional-host/README.md).

## What does the program compute?

| Question or record | Input | Report |
|---|---|---|
| When do two-source counts give the corresponding atoms? | [TeX](audit/formal/latex/two-source-sxpid-count-atom-bridge.tex) | [PDF](output/pdf/two-source-sxpid-count-atom-bridge.pdf) |
| How are products of positive ratios related to sums of logarithms? | [TeX](audit/formal/latex/exact-log-product-sxpid2-assurance.tex) | [PDF](output/pdf/exact-log-product-sxpid2-assurance.pdf) |
| Which two-source statements reach the executable calculation? | [TeX](audit/formal/latex/certified-sxpid2-executable-assurance.tex) | [PDF](output/pdf/certified-sxpid2-executable-assurance.pdf) |
| What can be checked about three-source marginals? | [Source](SXPID3_SOURCE_MARGINAL_AND_BOUNDED_AUDIT.md) | [PDF](output/pdf/sxpid3-source-marginal-and-bounded-audit.pdf) |
| How are six three-source records read? | [Source](audit/research/three-source-six-certificate-observations/README.md) | [PDF](output/pdf/three-source-six-certificate-observations.pdf) |
| How do two product calculations compare? | [Source](audit/research/categorical-decoded-product-checks/README.md) | [PDF](output/pdf/categorical-decoded-product-checks.pdf) |
| What do inversion and exact real means establish? | [Source](audit/research/categorical-decoded-inversion/README.md) | [PDF](output/pdf/categorical-decoded-inversion.pdf) |
| How do interval endpoints bound signed logarithms? | [Source](audit/research/signed-log-certificate-enclosure/EXPOSITION.md) | [PDF](output/pdf/signed-log-certificate-enclosure.pdf) |
| What follows from four already rounded two-source inputs? | [Source](PID2_REPRESENTED_COORDINATE_ASSURANCE.md) | [PDF](output/pdf/pid2-represented-coordinate-assurance.pdf) |
| Which numerical identities and failure conditions are checked? | [Source](NUMERICAL_ASSURANCE.md) | [PDF](output/pdf/numerical-assurance.pdf) |

The [two-source argument](audit/formal/EXACT_LOG_PRODUCT_SXPID2_ASSURANCE.md), [108-position typed report](audit/formal/sxpid3-count-intervals/README.md) and [six exact real statements](audit/formal/sxpid3-decoded-real-means/README.md) have different conclusions. See also the [real logarithm library](audit/formal/real-log-library-read/README.md), [imports](audit/formal/decoded-real-log-import/README.md) and [series remainder](audit/formal/real-log-odd-tail/README.md). A theorem about real logarithms leaves the floating-point implementation to be checked.

## Which conclusions survive sampling?

| Question or record | Input | Report |
|---|---|---|
| What converges for a fixed finite alphabet? | [TeX](audit/formal/latex/finite-alphabet-plugin-convergence.tex) | [PDF](output/pdf/finite-alphabet-plugin-convergence.pdf) |
| What if a zero count becomes positive? | [TeX](audit/formal/latex/support-change-tolerant-averaged-sxpid-continuity.tex) | [PDF](output/pdf/support-change-tolerant-averaged-sxpid-continuity.pdf) |
| How does known dependence affect the error bound? | [TeX](audit/formal/latex/dependency-colored-sxpid-concentration.tex) | [PDF](output/pdf/dependency-colored-sxpid-concentration.pdf) |
| Does resampling repeated copies give the claimed coverage? | [Source](FINITE_COPY_BOOTSTRAP_COVERAGE.md) | [PDF](output/pdf/finite-copy-bootstrap-coverage.pdf) |
| How does a stopping rule enter the probability calculation? | [Source](audit/formal/lean-stopped-prefix-probability/EXPOSITION.md) | [PDF](output/pdf/stopped-prefix-probability.pdf) |
| What error can a finite history introduce? | [Source](audit/formal/lean-prefix-mgw-bias/SUMMARY.md) | [PDF](output/pdf/prefix-mgw-bias-summary.pdf) |
| Where is the bias bound proved? | [Source](audit/formal/lean-prefix-mgw-bias/EXPOSITION.md) | [PDF](output/pdf/prefix-mgw-bias.pdf) |
| What is the mean over finite histories? | [Source](audit/formal/lean-prefix-mgw-mean/EXPOSITION.current.md) | [PDF](output/pdf/prefix-mgw-mean.pdf) |
| What does the derivative of a finite training objective measure? | [Source](audit/research/finite-prefix-mgw-gradient/EXPOSITION.md) | [PDF](output/pdf/finite-prefix-mgw-gradient.pdf) |
| What happens to mutual information at a support change? | [Source](audit/research/support-change-mi-cusp/EXPOSITION.md) | [PDF](output/pdf/support-change-mi-cusp.pdf) |

Use the [mean calculation](audit/formal/lean-prefix-mgw-mean/EXPOSITION.md), [its checks](audit/formal/lean-prefix-mgw-mean/README.md) and [bias report notes](audit/formal/lean-prefix-mgw-bias/PUBLICATION.md) with their original assumptions. An empirical distribution alone gives no sampling model.

## When the inputs are continuous

| Question or record | Input | Report |
|---|---|---|
| When can the neighbour counts be combined? | [Source](audit/research/strict-neighbour-count-geometry/README.md) | [PDF](output/pdf/strict-neighbour-count-geometry.pdf) |
| Which radii admit a four-moment approximation? | [Source](audit/research/angular-four-moment-radius/EXPOSITION.md) | [PDF](output/pdf/angular-four-moment-radius.pdf) |
| Which directions give the largest truncation error? | [Source](audit/research/angular-truncation-extremum/EXPOSITION.md) | [PDF](output/pdf/angular-truncation-extremum.pdf) |
| What happens at the unit boundary? | [Source](audit/research/angular-unit-boundary/EXPOSITION.md) | [PDF](output/pdf/angular-unit-boundary.pdf) |
| Which finite quadrature grid was checked? | [Source](audit/research/angular-quadrature-grid/EXPOSITION.md) | [PDF](output/pdf/angular-quadrature-grid.pdf) |
| Where does a prescribed error tolerance hold along a ray? | [Source](audit/research/angular-ray-monotonicity/EXPOSITION.md) | [PDF](output/pdf/angular-ray-monotonicity.pdf) |

Read the [geometry report notes](audit/research/strict-neighbour-count-geometry/PUBLICATION.md). The angular examples concern a specified population model, with source scales fixed. They give no calibration guarantee for a nearest-neighbour estimator.

## Which claim is open?

Use the [assurance registry](audit/evidence/assurance-registry.json) and [limits](KNOWN_LIMITATIONS.md). A proof about a mathematical object does not identify a released estimator. Follow each claim separately.

- [Count to event](claims/SX-COUNT-EVENT-BRIDGE-001/revision-index.md) and [count to atom](claims/SX-COUNT-ATOM-BRIDGE-001/revision-index.md).
- [Two-source certification](claims/SX-CERTIFIED-AVERAGED-PID2-001/revision-index.md) and [three-source certification](claims/SX-CERTIFIED-AVERAGED-PID3-001/revision-index.md). Use the [later three-source decisions](claims/SX-CERTIFIED-AVERAGED-PID3-001/evidence-adjudication-index.md) for the complete target.
- [Continuity evidence](claims/SX-SUPPORT-FREE-CONTINUITY-001/evidence-matrix.md) and [remaining obligations](claims/SX-SUPPORT-FREE-CONTINUITY-001/obligations.md).
- [Kraskov, Stögbauer and Grassberger (KSG) integer harmonic claim](claims/KSG-INTEGER-HARMONIC-001/revision-index.md). The closed failure of the verification process leaves scientific questions separate.

[Formal tool selection](FORMAL_TOOL_ADOPTION_AUDIT.md) · [Lean version and replay limits](audit/formal/LEAN_4_33_FREEZE_AND_REPLAY.md) · [Finite solver checks](audit/formal/finite-smt39-qualification-v1/README.md) · [Evidence reader corrections](audit/evidence/verification-readers-2026-12-18.md)

**Artificial tests of the checking process.** Follow the [finite index example](audit/research/index-family-control/README.md), [observer](audit/research/index-family-observer-v4/README.md) and [attribution check](audit/research/index-family-native-attribution-v1/README.md). Separate [finite reduction](audit/research/three-source-synthetic-projection/README.md), [assertion projection](audit/research/synthetic-assertion-reachable-v2/README.md) and [equality of outputs](audit/research/synthetic-assertion-reachable-v3/README.md). Artificial inputs cannot certify a scientific application.

## Software and reproduction

- [Start a review](AGENTS.md) · [Required checks and maintainer reference](MAINTAINER_REFERENCE.md)

- [Workspace](Cargo.toml) · [Rust estimators](crates/pid-core/README.md) · [Public modules](crates/pid-core/src/lib.rs) · [Python](crates/pid-python/README.md) · [Run log](crates/pid-runlog/README.md)
- [Categorical example](crates/pid-core/examples/discrete_sxpid.rs) · [Continuous example](crates/pid-core/examples/ksg_and_pid.rs) · [Office example](crates/pid-core/examples/occupancy_sensors.rs)
- [Diagnostic sweep](crates/pid-core/src/bin/exp0.rs) · [Replay program](crates/pid-runlog/src/bin/replay.rs) · [Timing workloads](crates/pid-core/benches/estimators.rs) · [Sample-size note](audit/evidence/heuristic-sketch-sample-size.md) · [Fitted centres](crates/pid-core/tests/centered_moments.rs)
- [Commands](justfile) · [Checkers and build instructions](scripts/README.md) · [Foundations tool](audit/tools/foundational_sxpid/README.md) · [Certificate tool](audit/tools/certified-sxpid/README.md) · [Guide checks](scripts/check-reader-guide.py) · [Decision and data checks](scripts/check-reader-examples.py)
- [Release notes](RELEASE_NOTES.md) · [Release audit](RELEASE_AUDIT.md) · [Proposed scope](RELEASE_SCOPE_1_0.md) · [Change record](CHANGELOG.md). Use the [current source instructions](README.md#run-the-examples-from-this-revision) for this revision.

### Repeat one part of a study

| Question | Inputs and checks |
|---|---|
| Did two studies use the same recording? | [Room data for classification](audit/research/recorded-light-and-motion/data/README.md) · [Room data for the motion bound](audit/research/signed-motion-marginal-envelopes/data/README.md) |
| What did the Rust program return? | [Copied wrist label](audit/research/robot-wrist-copied-target/rust/README.md) · [Stimulus resolution](audit/research/dendritic-stimulus-resolution/rust-comparison/README.md) · [Earlier ratios](audit/evidence/normalized-shannon-reports-2026-11-20/README.md) |
| Were the variables or distances changed? | [Fixed codes and fitted bins](audit/evidence/fixed-categorical-coding/README.md) · [Nearby distances](audit/evidence/geometry-distance-spread/README.md) · [Four-row resampling example](audit/evidence/finite-copy-bootstrap-coverage/README.md) |
| How do the file checks connect to a number? | [Whole input](audit/research/categorical-whole-count-input/stock/README.md) · [Events](audit/research/categorical-counted-events/stock/README.md) · [Cumulative products](audit/research/categorical-decoded-cumulative-products/stock/README.md) · [Logarithm proof](audit/research/signed-log-certificate-enclosure/formal/README.md) · [Finite grid](audit/research/signed-log-certificate-enclosure/grid/README.md) |
| Which source rules agree? | [One table](audit/research/categorical-count-order/single-table/README.md) · [Proof checks](audit/research/categorical-count-order/stock/README.md) · [Figure inputs](audit/research/categorical-count-order/figures/independent-source-check/README.md) · [Test size](audit/research/categorical-agreement-and-test-size/independent/README.md) |
| When is an extra source useful? | [A symmetric response and two alarm decisions](audit/research/symmetric-response/README.md) · [Nested inputs](audit/research/nested-categorical-sources/stock/README.md) · [Sets and cells](audit/research/nested-categorical-sources/finite-alphabets/set-and-cell/README.md) · [Third-input equality cases](audit/research/categorical-third-source-budget-sharpness/independent/README.md) |
| Which declarations or files were checked? | [Finite-alphabet register](audit/research/result-map/LEAN.md) · [Lean declarations](audit/evidence/lean-stock-axioms-2026-11-19/README.md) · [Two Linux runs](audit/formal/decoded-real-log-import/history/two-linux-runs/README.md) · [Verification failures and corrections](audit/evidence/verification-and-packages-2026-12-30.md) · [Earlier guide checksums](audit/evidence/guide-artifact-checksum-scan-2026-11-25/README.md) · [Working directory for the order check](audit/research/three-source-w03-compositional-host/working-directory/README.md) |
| Why could a successful job miss a changed interface or a file added at a merge? | [Worked cases and corrected checks](audit/evidence/interface-and-merge-checks-2026-12-31.md) · [Attempt data](audit/evidence/interface-and-merge-checks-2026-12-31.tsv) |

## Earlier work and failed attempts

| Question or record | Input | Report |
|---|---|---|
| Earlier mathematical results guide | [Source](MATHEMATICAL_RESULTS_GUIDE_2026_09.md.in) | [PDF](output/pdf/mathematical-results-guide.pdf) |
| Which files do the September and December checks cover? | [Source](audit/evidence/post-publication-custody-2026-09-02.md) | [PDF](output/pdf/post-publication-custody-2026-09-02.pdf) |
| Which formal tools were considered in the earlier assessment? | [TeX](audit/formal/latex/formal-tool-adoption-audit.tex) | [PDF](output/pdf/formal-tool-adoption-audit.pdf) |
| Historical KSG process, version 4 | [TeX](audit/formal/latex/ksg-m1a-composite-v4-process.tex) | [PDF](output/pdf/ksg-m1a-composite-v4-process.pdf) |
| Historical KSG boundary, version 5 | [TeX](audit/formal/latex/ksg-m1a-composite-v5-boundary.tex) | [PDF](output/pdf/ksg-m1a-composite-v5-boundary.pdf) |
| Historical KSG boundary, version 6 | [TeX](audit/formal/latex/ksg-m1a-composite-v6-boundary.tex) | [PDF](output/pdf/ksg-m1a-composite-v6-boundary.pdf) |
| Historical KSG boundary, version 7 | [TeX](audit/formal/latex/ksg-m1a-composite-v7-boundary.tex) | [PDF](output/pdf/ksg-m1a-composite-v7-boundary.pdf) |

**October work.** Read the [research notes](output/RESEARCH_NOTES_2026_10_10.md)
for small examples and rejected approaches. The [binary allocation problem](output/BINARY_SXPID_ALLOCATION_BOUND_2026_10_13.md)
and [competing bounds](output/BINARY_SXPID_BOUND_ALTERNATIVES_2026_10_13.md)
give more detail on the open best coefficient. See the current guide for the
difference between keeping all four changes and keeping or increasing their sum of absolute values. The [eleven examples](audit/research/result-map/binary/REVIEW.md) attain the reported decimals. The displayed search results cannot establish exact optimality.

**Review history.** The [July inventory](audit/review-packets/2026-07-25/README.md) and later records describe the evidence available at specific revisions. Distinguish a [memory limit](audit/evidence/three-source-original-proof-attempt-2026-11-20/README.md), [call agreement](audit/evidence/three-original-reachable-attempt-2026-11-21/README.md) and the [first Linux host result](audit/evidence/w03-host-origin-2026-11-25/README.md). For artificial tests see the [failed assertion test](audit/evidence/synthetic-assertion-route-attempt-2026-11-20/README.md), [output comparison](audit/evidence/synthetic-assertion-transport-2026-11-20/README.md), [first index test](audit/evidence/index-family-control-attempt-2026-11-21/README.md) and [later memory failure](audit/evidence/index-family-observer-v4-attempt-2026-11-21/README.md).

Read the [source and edition comparison](audit/evidence/placement-and-editions-2026-12-21.md) for the placement example, September receipt, November foundations and October angular supplement. The angular note records its status at the time of writing. Its later deposit preserves the calculation. It has no new formal or estimator verification.

The earlier KSG procedures are closed. Use the [current decision](claims/KSG-INTEGER-HARMONIC-001/revision-index.md). Read the [5 October record](RESEARCH_RESULTS_2026_10_05.md) and [archived angular note](audit/archive/angular-relative-bound-20261005/ARCHIVE.md) with the [earlier print, later rebuilt](output/pdf/angular-relative-bound-20261005/relative-error.pdf). See the [failed draft and reasons for rejection](output/pdf/research-reader-contract-v2-draft/STATUS.md). The [current reader contract](RESEARCH_READER_AND_VERIFICATION_CONTRACT.md) governs new work.
