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

The [topic register](topics.json) assigns each of 92 selected statements
to one topic. It includes results from the literature and project work.
This is a reading order. An arrow does not claim a logical implication.
For formal dependencies use the [graph of 41 checked statements](../../formal/sxpid3-count-intervals/DEPENDENCIES.md).
Those statements are proof components. Do not add them to the 92.

| Group | Start with | What else to check |
|---|---|---|
| A | [Match events, groups and the order](../categorical-studies-index.md) | Rules can agree on one distribution and disagree on other states. |
| B | [Testing implications](../categorical-count-order/README.md) | [Target replacement](../categorical-target-replacement/README.md) can hide a counterexample. |
| C | [Count products, signs and intervals](../../formal/sxpid3-count-intervals/README.md) | Test the report format and compiled arithmetic separately. |
| D | [Convergence on finite alphabets](../../../FINITE_ALPHABET_PLUGIN_CONVERGENCE.md) | [Shared observations](../../../DEPENDENCY_COLORED_SXPID_CONCENTRATION.md) can invalidate an independent-row argument. |
| E | [Three nested readings](../nested-categorical-sources/EXPOSITION.md) | The total gain can hide large contributions with opposite signs. |
| F | [Light and motion](../recorded-light-and-motion/README.md) · [Grouping bounds](../../../MATHEMATICAL_RESULTS_GUIDE_CURRENT.md#how-many-neural-readings-must-be-kept-together) | Keeping a tuple preserves its components. Holding a reading constant differs from selecting rows with that reading. |
| G | [Conditional gain and synergy](../../formal/lean-mgw-fixed-world/PUBLICATION.md) · [Matching, costs and ties](../sensor-decisions/EXTENSION.md) | [Equal optimal risks](../sensor-decisions/README.md) can hide opposite changes in loss under pooling. |
| H | [A finite sequence and its gradient](../finite-prefix-mgw-gradient/EXPOSITION.md) | The bias bound needs a sampling model. Check training on new trials. |
| I | [Angular approximation](../angular-unit-boundary/EXPOSITION.md) | [Strict neighbour counts](../strict-neighbour-count-geometry/README.md) have separate assumptions. Neither test establishes general calibration. |
| J | [Compatible reports](../fault-tolerant-shared-exclusions/EXPOSITION.md) | [A replacement can hide a target](../sensor-decisions/README.md) even though a known erasure cannot. |

The evidence column in each register entry uses P for a published result,
R for a project derivation, X for a counterexample, B for a bounded check,
E for execution, O for an open obligation and L for a verified formal part.
The six additions are the two grouping statements in F and the four statements on the sign, cost, storage error and tied reports in G. The [worked checks](../sensor-decisions/EXTENSION.md) give the assumptions and open questions.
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

Cite Sepehr Mahmoudian (2026), *How to choose a calculation*, with the
specific revision and the relevant primary publications.
[Software citation](../../../CITATION.cff)
