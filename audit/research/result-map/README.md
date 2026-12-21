# How to choose a calculation

Sepehr Mahmoudian · December 2026

Choose a target, a set of sources, a population and a decision. A target
is the variable to explain. A source is an input. An atom is the part of
the information assigned to a source combination after removing lower
contributions. Its meaning depends on the measure.

For categorical observations, [Makkeh, Gutknecht and Wibral](https://doi.org/10.1103/PhysRevE.103.032149)
use a union of match events. [Schick-Poland and colleagues](https://arxiv.org/abs/2106.12393)
extend the formulation with measure theory. [Ehrlich and colleagues](https://doi.org/10.1103/PhysRevE.110.014115)
define the continuous functional and a separate estimator. Their density
calculation requires declared reference measures and scales. Binning
continuous observations produces a new finite-alphabet question.

![Starting objects and ten groups of mathematical questions](research-routes.svg)

The [topic register](topics.json) assigns each of 93 selected statements
to one topic. It includes results from the literature and project work.
This is a reading order. An arrow does not claim a logical implication.
For formal dependencies use the [graph of 41 checked statements](../../formal/sxpid3-count-intervals/DEPENDENCIES.md).
Those statements are proof components. Do not add them to the 93.

| Group | Start with | What else to check |
|---|---|---|
| A | [Match events, groups and the order](../categorical-studies-index.md) | Rules can agree on one distribution and disagree on other states. |
| B | [Testing implications](../categorical-count-order/README.md) | [Target replacement](../categorical-target-replacement/README.md) can hide a counterexample. [Independent test tables](../independent-categorical-order/README.md) separate the minimum number of tables from their size. |
| C | [Count products, signs and intervals](../../formal/sxpid3-count-intervals/README.md) | Test the report format and compiled arithmetic separately. |
| D | [Convergence on finite alphabets](../../../FINITE_ALPHABET_PLUGIN_CONVERGENCE.md) | [Shared observations](../../../DEPENDENCY_COLORED_SXPID_CONCENTRATION.md) can invalidate an independent-row argument. |
| E | [Three nested readings](../nested-categorical-sources/EXPOSITION.md) | The total gain can hide large contributions with opposite signs. |
| F | [Light and motion](../recorded-light-and-motion/README.md) · [Grouping bounds](../../../MATHEMATICAL_RESULTS_GUIDE_CURRENT.md#how-many-neural-readings-must-be-kept-together) | Keeping a tuple preserves its components. Holding a reading constant differs from selecting rows with that reading. |
| G | [Symmetric responses](../symmetric-response/README.md) · [Conditional gain and synergy](../../formal/lean-mgw-fixed-world/PUBLICATION.md) · [Matching, costs and ties](../sensor-decisions/EXTENSION.md) | [Equal optimal risks](../sensor-decisions/README.md) can hide opposite changes in loss under pooling. |
| H | [A finite sequence and its gradient](../finite-prefix-mgw-gradient/EXPOSITION.md) | The bias bound needs a sampling model. Check training on new trials. |
| I | [Angular approximation](../angular-unit-boundary/EXPOSITION.md) | [Strict neighbour counts](../strict-neighbour-count-geometry/README.md) have separate assumptions. Neither test establishes general calibration. |
| J | [Compatible reports](../fault-tolerant-shared-exclusions/EXPOSITION.md) | [A replacement can hide a target](../sensor-decisions/README.md) even though a known erasure cannot. |

The evidence column in each register entry uses P for a published result,
R for a project derivation, X for a counterexample, B for a bounded check,
E for execution, O for an open obligation and L for a verified formal part.
T marks the supplementary derivation of the symmetric-response result. Its R label covers the proof in this project. L covers its real-variable argument. E covers the finite checks. The six other December additions are the two grouping statements in F and the four statements on the sign, cost, storage error and tied reports in G. The [worked checks](../sensor-decisions/EXTENSION.md) give the assumptions and open questions.
These attributes can overlap. A statement can have more evidence than
the selected attributes shown. They give no count of new discoveries
or release qualifications. Use the linked source for the hypotheses,
proof or remaining obligations.

![From a scientific observation to a decision and a validation test](research-decisions.svg)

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

## How to count the results

Use the [table in the reader guide](../../../README.md#what-the-counts-mean) for the selection in this revision. Count each title once per row. The second row requires R and excludes P. The last two rows count L and E separately. No label establishes scientific priority. The register is selective. For instance, [the order study](../../formal/lean-sx-dnf-order/EXPOSITION.md) has its own formal record.

**Which bounds?** 13 project derivations without P have “bound” or “bounds” as a word in their title. They cover elementary inequalities, changes in support, a third input, replacing or grouping inputs, independent labels, copied targets, finite training histories, symmetric responses and an angular approximation. One further title with that word gives a counterexample to an independent-row argument. One statement can contain several inequalities. Other titles, such as “Sharp interval width for finite count tables”, also give bounds. Run the [count check](counts.py) to list the titles. This rule counts titles only.

**Why are there more proof steps than results?** The [complete finite-alphabet register](LEAN.md) links each declaration to the line that defines it. For instance, limits, signs and sums require separate proofs. Several steps can support one statement. The [new replay](../symmetric-response/README.md) checks those modules and a separate real-variable comparison. It does not certify the choice of a statistical model.

**Which statements carry L?** In group B the test of all three-source rule comparisons has a formal component. In group C the six entries concern a state reader, a count table, event counts, real means, a remainder and an exact sign. In group G the [symmetric-response study](../symmetric-response/REVIEW.md) checks four statements about a real function. The probability interpretation and the purchase decision require separate arguments. The L label neither counts theorem names nor lists all the proofs in the repository.

**Which formal checks?** Lean is a proof assistant. These records describe different tasks. A declaration gives a name and a type to a mathematical statement. The recorded proof must establish that type under its assumptions. The last two studies also supply material to the count and interval proof. Keep each count with its study.

| Study and record | Named statements in the record | Scope |
|---|---:|---|
| [Finite alphabets](../../formal/LEAN_4_33_FREEZE_AND_REPLAY.md#replay-and-nonclaims) | 246 | Named theorems among 339 declarations in eight modules on convergence, continuity, dependence, events and two-source calculations |
| [Count and interval graph](../../formal/sxpid3-count-intervals/DEPENDENCIES.md) | 41 | Selected proof components and their dependencies in the three-source count calculation |
| [Three source alphabets](../three-source-alphabet-counts/README.md) | 22 | Theorem types for weighted events and integer counts checked against a separate statement of each type |
| [Integer series](../signed-log-certificate-enclosure/formal/README.md) | 13 | Lower and upper bounds on finite rational sums |
| [Signed rounding](../signed-log-certificate-enclosure/grid/README.md) | 9 | Division and outward rounding on an integer grid |

A second kind of check uses a satisfiability modulo theories (SMT) solver. It can search for a counterexample to a specified algebraic formula. The Z3 solver checks 5 [PID algebra obligations](../../../scripts/check-z3-pid2-algebra.py) and 4 [conditional arithmetic obligations](../../../scripts/check-z3-ksg-integer-harmonic.py) in the two suites shown here. Each asks if the assumptions can hold while the conclusion fails. The answer was no for each formula. These checks cover exact arithmetic. They give no guarantee for sampled data or compiled floating-point code. Neither the number of declarations nor the number of solver calls measures the number of discoveries.

**Which documents?** The [report index](../../../READING_INDEX.md) pairs each of 70 top-level PDF files with its source. That list includes historical reports. The two PDF files in subdirectories are a separate figure and a [failed draft](../../../output/pdf/research-reader-contract-v2-draft/STATUS.md). They bring the file count to 72. A document can contain several results or revisit an earlier one.

Run `python3 -IBS audit/research/result-map/counts.py --self-test` and repeat with `-O`. The program compares both guides with the register, source names and recorded declarations. For the report list, run the [guide check](../../../scripts/README.md#reader-guide) after staging the files. A recount runs neither Lean nor Z3. Use the linked study instructions to rebuild the proofs.

Cite Sepehr Mahmoudian (2026), *How to choose a calculation*, with the
specific revision and the relevant primary publications.
[Software citation](../../../CITATION.cff)
