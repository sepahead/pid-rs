# How to choose a calculation

Sepehr Mahmoudian · December 2026

Choose a target, a set of sources, a population and a decision. A target
is the variable to explain. A source is an input. An atom is the part of
the information assigned to a source combination after removing lower
contributions. Its meaning depends on the measure.

The [proof map](DEPENDENCIES.md) follows the ten ranked results in
both directions and gives the limits of each application check.
See also the [room forecast check](ROOM-FORECAST.md).

**Two starting examples.** Can we tell which of two feedback paths were
active in a simulation? [A calculation from command histories](../wrist-command/FEEDBACK.md)
explains why using both records can reduce errors even when the shared-exclusions
atom for information available only from both is zero. See [pages 306–325](../../../output/pdf/mathematical-results-guide-current.pdf#page=306).
For a smaller example, [start with light and motion](ROOM.md) on
[pages 326–330](../../../output/pdf/mathematical-results-guide-current.pdf#page=326).
Compute two different fractions from the same sixteen cases and compare
the costs of a missed occupant and a false alarm.

For categorical observations, [Makkeh, Gutknecht and Wibral](https://doi.org/10.1103/PhysRevE.103.032149)
use a union of match events. [Schick-Poland and colleagues](https://arxiv.org/abs/2106.12393)
extend the formulation with measure theory. [Ehrlich and colleagues](https://doi.org/10.1103/PhysRevE.110.014115)
define the continuous functional and a separate estimator. Their density
calculation requires declared reference measures and scales. Binning
continuous observations produces a new finite-alphabet question.

![Starting objects and ten groups of mathematical questions](research-routes.svg)

<a href="https://raw.githubusercontent.com/sepahead/pid-rs/main/assets/figures/research-routes.png"><img src="../../../assets/zoom.svg" alt="Zoom in" width="100" height="28"></a>

The [topic register](topics.json) assigns each of 103 selected statements
to one topic. It includes results from the literature and project work.
This is a reading order. An arrow does not claim a logical implication.
For formal dependencies use the [graph of 41 checked statements](../../formal/sxpid3-count-intervals/DEPENDENCIES.md).
Those statements are proof components. Keep them separate from the 103. The [first 94 titles](../statement-proofs/development/first-94.json) already included the relabelling bound. A12 to A15 extend group A. The [next five entries](decisions/REPLAY.md) are G14 and G15 on choosing a control rule, and J6 to J8 on recovering a command. J6 was already proved in writing in [the earlier guide](https://github.com/sepahead/pid-rs/blob/ffb2168bca9fc6683349d9621639403dee51800f/reading/decisions.md#when-can-the-target-survive-a-false-reading). It has a separate identifier because a test of all explanations is stronger than describing the explanations of one report. The first 98 identifiers have the same titles and evidence labels.

| Group | Start with | What else to check |
|---|---|---|
| A | [Match events, groups and the order](../categorical-studies-index.md) | Rules can agree on one distribution and disagree on other states. |
| B | [Testing implications](../categorical-count-order/README.md) | [Target replacement](../categorical-target-replacement/README.md) can hide a counterexample. [Independent test tables](../independent-categorical-order/README.md) separate the minimum number of tables from their size. |
| C | [Count products, signs and intervals](../../formal/sxpid3-count-intervals/README.md) | Test the report format and compiled arithmetic separately. |
| D | [Convergence on finite alphabets](../../../FINITE_ALPHABET_PLUGIN_CONVERGENCE.md) | [Shared observations](../../../DEPENDENCY_COLORED_SXPID_CONCENTRATION.md) can invalidate an independent-row argument. |
| E | [Three nested readings](../nested-categorical-sources/EXPOSITION.md) | The total gain can hide large contributions with opposite signs. |
| F | [Light and motion](../recorded-light-and-motion/README.md) · [Grouping bounds](../../../MATHEMATICAL_RESULTS_GUIDE_CURRENT.md#how-many-neural-readings-must-be-kept-together) | Keeping a tuple preserves its components. Holding a reading constant differs from selecting rows with that reading. |
| G | [Matching two sets of labels](../partition-agreement/README.md) · [Symmetric responses](../symmetric-response/README.md) · [Conditional gain and synergy](../../formal/lean-mgw-fixed-world/PUBLICATION.md) · [Matching, costs and ties](../sensor-decisions/EXTENSION.md) | [Recorded images and signals](../recorded-imaging/README.md) test prediction. [Equal optimal risks](../sensor-decisions/README.md) can hide opposite changes in loss under pooling. |
| H | [A finite sequence and its gradient](../finite-prefix-mgw-gradient/EXPOSITION.md) | The bias bound needs a sampling model. Check training on new trials. |
| I | [Angular approximation](../angular-unit-boundary/EXPOSITION.md) | [Strict neighbour counts](../strict-neighbour-count-geometry/README.md) have separate assumptions. Neither test establishes general calibration. |
| J | [Compatible reports](../fault-tolerant-shared-exclusions/EXPOSITION.md) | [A replacement can hide a target](../sensor-decisions/README.md) even though a known erasure cannot. |

The evidence column in each register entry uses P for a published result,
R for a project derivation, X for a counterexample, B for a bounded check,
E for execution, O for an open obligation and L for a verified formal part.
T marks the supplementary derivation of the symmetric-response result. Its R label covers the proof in this project. L covers its real-variable argument. E covers the finite checks. The [sharp bound on disagreement after relabelling](../partition-agreement/README.md) in G carries R, B, L and E. The proof covers finite tables. The exact enumeration has a size limit. The compiled tests also check individual source contributions. Four further entries A12–A15 compare [component bounds](../component-bounds/README.md). Six earlier December additions are the two grouping statements in F and the four statements on the sign, cost, storage error and tied reports in G. The [worked checks](../sensor-decisions/EXTENSION.md) give the assumptions and open questions.
These attributes can overlap. A statement can have more evidence than
the selected attributes shown. They give no count of new discoveries
or release qualifications. Use the linked source for the hypotheses,
proof or remaining obligations.

![From a scientific observation to a decision and a validation test](research-decisions.svg)

<a href="https://raw.githubusercontent.com/sepahead/pid-rs/main/assets/figures/research-decisions.png"><img src="../../../assets/zoom.svg" alt="Zoom in" width="100" height="28"></a>

**Project boundaries.** The application map includes proposed tests.
For neural data, recording only spikes would remove the variation of
a binary spike target. For embodied control, a sensor change can change
subsequent actions and readings. For fault attribution, a discrepancy
alone cannot distinguish a bad calibration from intentional tampering.
The worked examples provide no deployment advantage guarantee.

**Figure check.** The [first](research-routes-source.svg) and
[second](research-decisions-source.svg) text sources use Source Sans Pro.
The displayed versions use the same content with outlined text on white.
Inspect both the small view and a full-size rendering. Run
`python3 -I -S -B audit/research/result-map/check.py` from the repository
root and repeat with `-O`. Add `--self-test` for eleven adverse cases.
The script requires five named digests and rejects duplicate keys. It checks
unique membership by title, ten counts, the total, the kinds, the evidence codes,
six application rows, titles, descriptions and the presence of outlines. Check
the printed words visually. A list of hashes alone cannot detect an incorrect
figure if the list changed at the same time.
It does not prove a statement or verify the source interpretation.

**Recreate the maps.** Run the following in this directory with
[the drawing program](draw_maps.py). Supply the named bold font from
TeX Live 2024. The program checks the fonts and compares four files.
To save them elsewhere, add `--out` followed by a new directory name.

```sh
bold=/usr/local/texlive/2024/texmf-dist/fonts/opentype/adobe/sourcesanspro/SourceSansPro-Bold.otf
python3 -IBS draw_maps.py "$bold"
python3 -OIBS draw_maps.py "$bold"
```

The comparison used Python 3.11.15 on macOS 26.5.1, librsvg 2.62.3,
Cairo 1.18.4, Pango 1.57.1, Fontconfig 2.18.1 and HarfBuzz 14.2.1.
Rendering versions can change the outlines. In the first drawing the
count for G changed from 13 to 15 and the count for J from five to
eight. The total rose from 98 to 103. Use [the review](APPLICATIONS.md)
for the five additions and the separate order of applications.

## How to count the results

Use the [table in the reader guide](../../../README.md#what-the-counts-mean) for the selection in this revision. Count each title once per row. The second row requires R and excludes P. The last two rows count L and E separately. No label establishes scientific priority. The register is selective.

**All 103 entries fall into four groups.** Label R means that the project gives a derivation. P identifies an earlier result or definition. With these two labels we can count each entry once.

| Label combination | Theorems | Propositions | Lemmas | Corollaries | Total |
|---|---:|---:|---:|---:|---:|
| R without P | 29 | 44 | 4 | 10 | 87 |
| R and P | 8 | 3 | 0 | 1 | 12 |
| P without R | 0 | 2 | 1 | 0 | 3 |
| Neither | 0 | 1 | 0 | 0 | 1 |
| Total | 37 | 50 | 5 | 11 | 103 |

Thus 99 entries have project derivations. Fifteen cite prior work in this table. The two sets share 12 entries. The remaining entry, [D8](SCOPE.md#d8), gives a bounded counterexample. Overlapping windows can violate a calculation that treats observations as independent. The label R alone does not establish that nobody proved the result before.

**Why no grand total?** The [order study](../../formal/lean-sx-dnf-order/EXPOSITION.md) and entries A4–A7 cover related questions. A theorem used under different names can occur in more than one report. The reports also give results without a separate title here. For example, [D7](SCOPE.md#d7) bounds the error for one sample size under a common law. The [dependence report](../../../output/pdf/dependency-colored-sxpid-concentration.pdf) also controls repeated checks as the sample grows (Theorem 4.2, page 11). The [implementation study](../../../output/pdf/cross-implementation-reverification.pdf) gives a separate bound for omitting regions during a neighbour search (Lemma 2, page 8). Summing every occurrence would repeat results. Counting only the register would miss others. A complete total needs a comparison of the hypotheses and conclusions, including variants and special cases.

**Which bounds?** 16 project derivations without P have “bound” or “bounds” as a word in their title. They cover elementary inequalities, two moments, changes in support, a third input, replacing or grouping inputs, independent labels, copied targets, finite training histories, symmetric responses, matching error after relabelling, a counterexample to training by that bound and an angular approximation. One further title with that word gives a counterexample to an independent-row argument. One statement can contain several inequalities. Other titles, such as “Sharp interval width for finite count tables”, also give bounds. Run the [count check](counts.py) to list the titles. This rule counts titles only.

**Why are there more proof steps than results?** The [complete finite-alphabet register](LEAN.md) links each declaration to the line that defines it. For instance, limits, signs and sums require separate proofs. Several steps can support one statement. The [new replay](../symmetric-response/README.md) checks those modules and a separate real-variable comparison. It does not certify the choice of a statistical model.

**Which statements carry L?** The [statement review](SCOPE.md) gives the precise scope. The [79 direct uses](USES.md) link the new checks to the positive example, altered input and diagnostic. Group A has 15, with checks of events, components and error bounds. The three entries G3, G4 and G9 concern optimal forecasts under logarithmic loss. The five entries J1 to J5 concern faulty readings and availability. See the [direct uses](../statement-proofs/README.md) and [component proofs](../component-bounds/README.md). In group B the test of all three-source rule comparisons has a formal component. In group C the six entries concern a state reader, a count table, event counts, real means, a remainder and an exact sign. In group G the [symmetric-response study](../symmetric-response/REVIEW.md) checks four statements about a real function. The probability interpretation and the purchase decision require separate arguments. The second entry in G concerns relabelling. The [Lean proof](../partition-agreement/PartitionProof.lean) gives a matching with a guaranteed mass. Identifying its cost with the informative part of a particular decomposition requires the calculation in the guide. The [two new studies](decisions/REPLAY.md) give the remaining five entries with L. Lean checks the constructed disagreement example and price inequalities for [G14 and G15](../spiking-readout/RESULTS.md). For [J6 to J8](../wrist-command/RESULTS.md) it checks the intersection criterion, minimum alphabet sizes and acceptance on a list of possible inputs. The L label neither counts theorem names nor lists all the proofs in the repository.

**Which formal checks?** Lean is a proof assistant. These records describe different tasks. A declaration gives a name and a type to a mathematical statement. The recorded proof must establish that type under its assumptions. The integer series and signed rounding studies also supply material to the count and interval proof. Keep each count with its study.

| Study and record | Named statements in the record | Scope |
|---|---:|---|
| [Finite alphabets](../../formal/LEAN_4_33_FREEZE_AND_REPLAY.md#replay-and-nonclaims) | 246 | Named theorems among 339 declarations in eight modules on convergence, continuity, dependence, events and two-source calculations |
| [Count and interval graph](../../formal/sxpid3-count-intervals/DEPENDENCIES.md) | 41 | Selected proof components and their dependencies in the three-source count calculation |
| [Three source alphabets](../three-source-alphabet-counts/README.md) | 22 | Theorem types for weighted events and integer counts checked against a separate statement of each type |
| [Relabelling](../partition-agreement/README.md) | 15 | Thirteen steps in a bound for finite probability tables and two results on its limits. Six definitions and three unnamed checks are separate. |
| [Integer series](../signed-log-certificate-enclosure/formal/README.md) | 13 | Lower and upper bounds on finite rational sums |
| [Signed rounding](../signed-log-certificate-enclosure/grid/README.md) | 9 | Division and outward rounding on an integer grid |
| [Events and decisions](../statement-proofs/README.md) | 98 | Includes 12 earlier fault theorems. There are 165 named declarations. |
| [Components and availability](../statement-proofs/extensions/Checks.lean) | 68 | New modules only. There are 102 named declarations. |
| [Box integrals and bounds](../component-bounds/README.md) | 227 | New modules only. There are 301 named declarations. |

The last three groups contain 393 theorem declarations among 568 distinct names. Their 19, 17 and 43 unnamed uses compile separately. The changed uses give 79 intended type diagnostics. Some changed conclusions are true but cannot follow by the stated direct application. The register keeps this distinction. No inference about the proportion of all mathematics verified follows from the totals.

A second kind of check uses a satisfiability modulo theories (SMT) solver. It can search for a counterexample to a specified algebraic formula. The Z3 solver checks 5 [PID algebra obligations](../../../scripts/check-z3-pid2-algebra.py) and 4 [conditional arithmetic obligations](../../../scripts/check-z3-ksg-integer-harmonic.py) in the two suites shown here. Each asks if the assumptions can hold while the conclusion fails. The answer was no for each formula. These checks cover exact arithmetic. They give no guarantee for sampled data or compiled floating-point code. Neither the number of declarations nor the number of solver calls measures the number of discoveries.

Two further suites use **both Z3 and cvc5**. The [finite comparisons](../statement-proofs/BRIDGE-PLAN.md) have 16 contradictions and 12 examples. The [component comparisons](../component-bounds/smt/PLAN.md) have 20 contradictions and 12 examples. These give 60 cases per solver. Each contradiction asks if the assumptions allow the specified violation. Check the assumptions for feasibility first. A feasible example supplies no proof of a universal implication. Both solvers receive the same formulas. Neither checks the translation from a paper.

The [two new applications and their supplementary checks](APPLICATIONS.md#which-checks-support-the-two-new-studies)
give 59 named Lean statements, 65 pairs of example tests and 111 main
questions per solver. These totals have a different scope from the three
earlier groups above. They cover steps in five additional entries. They
are not counts of new scientific results.

**Which documents?** The [report index](../../../READING_INDEX.md) pairs each of 70 top-level PDF files with its source. That list includes historical reports. The two PDF files in subdirectories are an [eight-page angular error supplement](../../../output/pdf/angular-relative-bound-20261005/relative-error.pdf) and a [failed draft](../../../output/pdf/research-reader-contract-v2-draft/STATUS.md). They bring the file count to 72. A document can contain several results or revisit an earlier one.

Run `python3 -IBS audit/research/result-map/counts.py --self-test` and repeat with `-O`. The program compares both guides with the register, source names and recorded declarations. For the report list, run the [guide check](../../../scripts/README.md#reader-guide) after staging the files. A recount runs neither Lean nor Z3. Use the linked study instructions to rebuild the proofs.

Cite Sepehr Mahmoudian (2026), *How to choose a calculation*, with the
specific revision and the relevant primary publications.
[Software citation](../../../CITATION.cff)
