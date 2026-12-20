# Can a reader find and reproduce the calculation?

Sepehr Mahmoudian · 20 December 2026

A controller receives a stored number. Does that number preserve the best
decision? The answer depends on the allowed actions and their cost. A
reader also needs the right edition of the example, the input counts and
a way to check a number before using it. This review concerns the
[reader guide](../../README.md), [report index](../../READING_INDEX.md)
and [maps](../research/result-map/README.md).

The input is [revision 516ccb8](https://github.com/sepahead/pid-rs/tree/516ccb8ed99df1211d5949c400ce528314df50bf).
The local Git archive had SHA-256
`42aa2790c1b7ff75392a851ba4b304d53fbb2f9c9e0ebf68a85204a690d8c35c`.
The tree and the commands below identify the reproducible inputs even
when a different Git installation produces different archive metadata.
Cite this review by title, author, year and containing commit, with the
[software citation](../../CITATION.cff) and the original method papers.

## Corrections and their consequences

**G1. Which source?** The previous Python instructions requested the tag
while the guide used later interfaces. The [July commit](https://github.com/sepahead/pid-rs/tree/a9a275157237999c8da6ab813130d74f6113dec9)
has no office example or Python `software_identity()`. On that tag
the two calls to `net_nats()` in the exclusive-or example both give
Rust error E0599. The continuous example succeeds on both versions.
An unchanged version number cannot resolve the conflict. The release
itself and its checksums stay unchanged. Current source instructions now
precede the examples. The earlier binning snippet required unbound
variables and rustdoc ignored it. It now fits two bins on each training
column, transforms four other rows and checks the signed result.

**G2. Which cost?** A stored fraction refers to the union of matching
rows in the categorical definition of Makkeh, Gutknecht and Wibral (MGW).
In a group with one report, count the contacts and the noncontacts. Multiply
the contact count by the cost of a miss, and the other count by the cost of
a false alarm. Take the smaller product. This calculation allows a separate
decision for each report and assumes correct actions cost zero. It needs no
partial information decomposition (PID).

In the two 24-case models the old guide moved directly from costs of three
and two to a two-unit loss. At those costs full pairs and report lookups
each cost nine in **both** models. Only the second schedule, one and four,
gives the claimed comparison in this example. In A, six contacts and two
noncontacts share a report. A lookup pays six. Separate decisions would
cost zero plus four. In B, ties join equal conditional probabilities.
The [full derivation](../../MATHEMATICAL_RESULTS_GUIDE_CURRENT.md#six-report-values-can-preserve-less-than-five)
already used the right loss. No estimator, guide PDF, underlying counts or
claim decision changes. Both schedules and both totals now appear in the
opening example. The 102-case comparison now includes all raw counts.

**G3. What question does the new argument answer?** The
[object descriptions and source hashes](../research/sensor-decisions/EXTENSION.md#source-comparisons)
distinguish the published match event, the older coefficient for a cover,
comparison by conversion of reports, and the project's matching identity,
cost bounds, examples and grouping analysis. The smallest support claim
holds for the stated equalities of pairwise laws and full-input risks with
a binary target. The coefficient is odd covers minus even covers. Three
and higher do not fix a universal sign. The grouping examples preserve all
coordinates and have positive total information. They concern weighted
**signed** categorical atoms. The critique of the specified 2023 text
has no recorded confirmation from the authors or publisher. No conclusion
about measured networks or continuous estimation follows.

Barà and colleagues use the Williams–Beer minimum in their separate
mixed-variable construction. See [the preprint, page 2](https://arxiv.org/pdf/2409.13506v1#page=2),
SHA-256 `2352517dd90b34b6961814d7c2143426235f9e7ceabb6297cbcff6e5133a7f58`.
The project supplies no such estimator. The ratios in the
[arithmetic study](../research/normalized-shannon-arithmetic/README.md)
require the full tuple as target and positive entropy to obtain the stated
agreement with target-based degrees.

**G4. Which recording?** The [room data](../research/recorded-light-and-motion/data/README.md)
have nominal 30-second transmissions, variable intervals, seven dates
and four possible counts. The map said to compare minutes. Use the same
labelled rows instead. The [office study](real-occupancy-sensors-example-2026-09-08.md)
uses a binary label and different sensors. The two motion studies use the
same room archive. Neither two studies nor two fits on that archive supply
independent trials.

In the room recording, start each class at one half and add training
counts within each observed input. Divide by the total, including the two
added cases. In a previously empty group the four probabilities are one
quarter. Break ties in favour of the lower count. The first 4,241 rows
fit these tables. On the other 5,888 rows the light-only fit gives 5,594
correct and mean log loss 0.367417582 nats. Adding motion gives 5,738 and
0.222496396. No later row tests class one. These are simultaneous labels.
The general lower bound on reallocation addresses a different question.
Direct evaluation can compare these fitted decisions without that bound.

**G5. Which denominator?** One review read the recoding result as exactly
21 improvements out of 30. The [published statement](../research/source-coupling-compression/EXPOSITION.md#7-results-and-limitations)
holds on all 21 laws with positive change. Checking both columns in the
[retained table](../research/source-coupling-compression/summary.csv)
also gives a smaller range bound for the office laws dated 7, 8, 14 and
15 February 2015, each with zero recorded change. The comparison is
therefore 25 of 30 overall. It compares two bounds at the stored precision.
It is neither a fresh optimization nor an estimate across 30 independent
studies. The README links the [outward rounding correction](source-partition-bounds-correction-2026-11-18.md)
and [sign analysis](source-partition-sign-margin-2026-11-19.md).

**G6. What could the old checks miss?** The 516ccb8 guide linked
33 of 70 standalone reports directly. Of 72 PDFs under `output/pdf`,
39 lacked a direct Markdown link. The extra two are an earlier supplement
and a rejected draft. Some omitted documents had other paths. A correct
link to another valid report, an omitted example and a missing dark logo
all escaped a check of the old rendered target list. In a copy of the old
root document, change `logo-dark.svg` to `bogus.svg`, replace the categorical
example path by the continuous one, or replace `recorded-office-sensors.pdf`
by `recorded-light-and-motion.pdf`. Each edit separately still yielded 243
targets. The old parser emitted no `srcset` target. This is a staged-link
coverage observation, with no external reachability test.

The [new index](../../READING_INDEX.md) gives one input and one report per
registered row, with the older KSG procedures labelled as history and the
failed draft reachable through its status. A report once described as six
pages now has seven. Its seventh page discusses the six exact means. Use
the [later proof evidence](../formal/sxpid3-decoded-real-means/README.md)
and [current decisions](../../claims/SX-CERTIFIED-AVERAGED-PID3-001/evidence-adjudication-index.md)
for the remaining distance to a complete certificate.

**G7. What did a map check mean?** In a copy of the earlier map directory,
empty `figures.sha256`. Run `check.py` with ordinary and optimized Python.
Both report 86 statements and exit zero. With the empty manifest, insert
`"A": "other",` after the first opening brace of `topics.json`. Both also
accept the second value of the duplicate key. The checks had read no
digest and the JSON parser discarded one value. There was no corresponding
failure in the installed source data. The old outcome remains reproducible
at the input revision. The correction requires all five digests, unique
keys, typed entries and correspondence of the six application rows. Tests
of changed semantics recompute the affected digest first.

The register retains the earlier 86 entries and adds two under grouping
and four under prediction. Its 92 entries comprise 32 theorems, 45
propositions, five lemmas and ten corollaries. They include prior work
and overlap other proof inventories. These numbers measure navigation
coverage. They cannot establish novelty or validity.

## What was rerun

Use `git archive` separately for each input revision. Use a fresh
`CARGO_TARGET_DIR` for each build. With Rust 1.99.1 on Apple silicon,
`cargo build --offline --locked -p pid-core --lib` built both libraries.
For the original examples, extract each complete Rust block into a file.
Pass `--edition=2021`, `-L dependency=TARGET/debug/deps` and
`--extern pid_core=TARGET/debug/libpid_core.rlib` to `rustc`, with
`TARGET` replaced by that revision's build directory. Run each successful
executable. The current categorical example printed −0.4055 and 0.2877 nats.
The continuous call printed 0.760 nats. The revised three examples
ran together with [the rustdoc command](../../scripts/README.md#reader-guide).

At 516ccb8, the three [Rust examples](../../crates/pid-core/examples)
ran in release mode using the locked dependencies. The office example
used the three files specified in the recording report. It refused the
continuous call on all three atomic targets. The 500-row continuous example
gave a sum minus joint estimate of about 2.22 times ten to the power −16.
No runtime comparison is intended.

Python 3.13.7, maturin 1.14.1, NumPy 2.5.1 and pytest 9.1.1 were used
in separate environments for the default and `python-experimental` builds.
The first invocation stopped because Conda and a virtual environment were
both active. Deactivating Conda resolved the ambiguity. The stable build
passed 26 tests. Its 40 experimental cases ran in the other build, where
all 66 passed. The stable type stub check covered two modules with the
existing allowlist. The [nine finite and six binding comparisons](../research/sensor-decisions/README.md#repeat-the-comparisons)
ran in ordinary and optimized Python. Each pair of output streams agreed.
This includes the 37 grouping cases and the seven compiled comparisons
in the complexity calculation.

The [direct example check](../../scripts/check-reader-examples.py)
expands both models into labelled rows. It enumerates the actions, then
compares reported and fitted probabilities at the same observations.
It reads the original room archive and the earlier recoding table.
Rational counts and integer costs are exact. Logarithms and the last
display digits use floating point. Eight changes to costs, counts, signs
and scope must fail. The [index check](../../scripts/check-reader-guide.py)
tests 22 changes, including omitted studies, a removed example, a source
swap, a repeated row and false historical status. The [map check](../research/result-map/check.py)
tests eleven changes. The [publication link suite](../../scripts/check-publication-links-self-test.py)
tests four controls and 116 changes including missing, empty and ambiguous
image alternatives. The first repair added the missing image path but still
accepted a directory. With a staged `docs` directory, `<source srcset="docs">`
was treated as an ordinary link in both Python modes. The additional test
now requires the image-specific rejection. Run each in both modes. The [workflow](../../.github/workflows/reader-guide.yml)
and [commands](../../scripts/README.md#reader-guide) define the repeatable checks.
No claim is made here about a subsequent hosted run.

## Review and selection

This is retrospective documentation and verification work with known
examples. Two separate first reviews examined the input before discussion.
One reviewer examined links, editions, coverage and release state. The
other checked formulas, attribution, counts and compilation on the two
commits. They agreed about source identity. The denominator disagreement
is resolved in G5. Both were advisory model reviews. The integrator repeated
the compilations, calculations and source checks. The reviewers shared
the host, repository and some tools. The direct calculation takes a
different programming route on the same inputs. Semantic interpretation,
data, custody, institutional review and toolchain integrity have no claim
of independence. No human disposition, new holdout, timing competition,
inaccessible judge or prospective scientific credit is claimed.

| Choice considered | Cost, failure and decision |
|---|---|
| Leave the guide unchanged | No work. A copied example fails at the recommended tag. Reject while both editions exist. |
| Use the tag for all examples | Easy to name, but drops newer methods. Keep only for historical reproduction. |
| Depend on a version string | Short. Both trees have the same number. Use a commit until publication uniquely identifies a tree. |
| Check only present links | Already available. A missing route gives no error. Retain for target validation. |
| Put every document in the opening page | Easy to index but mixes historical work and applications. Keep a second page organised by question. |
| Generate headings from file names | Cheap but obscures which question each report answers. Use the build list to check pairs and edit explanations separately. |
| Check only checksums | Fast but an empty list passed. Require the exact list, then test the meanings independently. |
| Copy existing computed values | Low cost but shares the same possible error. Recount labelled cases without calling a PID implementation. |
| Compare only information measures | Describes one allocation but cannot price the errors. Include constant, single-input, threshold and optimal lookup rules. |
| Run examples without outcome checks | Catches API drift but allows a missing test. Require three executions and test both known values and finite output. |
| Use a network crawl | Adds variability and access constraints. Check the staged local graph and inspect external sources separately. |

Reconsider the selection if the publishing system, generated report inventory
or distribution channels change. No new method or estimator was introduced.

### Specific review questions

The following pairs of questions cover the review. Their number supplies
no additional evidence.

| Area | Five checks and disposition |
|---|---|
| Quantity | Target identity, source order, alphabet, support, event union. G2 and G4 keep contact, occupant counts and binary occupancy distinct. |
| Construction | Prior, double match, coefficient sign, grouping, zero mass. G2 and G3 keep exact cases separate from the sample. |
| Alternatives | Mutual information, conditional mutual information, Williams–Beer, optimization with fixed margins, no PID. Use direct loss for the action and the matching rule for its own score. |
| Decision | Cost schedule, threshold equality, ties, allowed actions, precision. G2 prices each report with both costs. The original study treats rounding. |
| Applications | Fixed fit, retraining, physical utility, coverage design, Bayesian or Fisher design. G4 compares fitted inputs and establishes no placement optimum or prior over faults. |
| Sampling | Dependence, shared archive, gaps, test classes, selection. G4 and G5 preclude an independent-replicate interpretation. |
| Computation | Input counts, row order, exact decisions, rounded logarithms, data identity. Recount and compiled comparisons share inputs. |
| Execution | Tag identity, source API, feature selection, environment, skipped tests. G1 and the binding runs establish the listed executions. |
| Evidence | Claim revision, proof type, binary arithmetic, certificate scope, historical refusals. G6 keeps open decisions open. |
| Publication | Missing link, wrong pairing, repeated key, empty inventory, stale caption. G6 and G7 have causal tests. A checked link cannot establish a scientific claim. |

### Visual review

For the two maps, inspect hierarchy, typography, grid, spacing and narrative
order from the question to the check. The original design supplies motif
provenance, motif coherence, ornamental restraint and palette identity.
Pattern and data remain separate. Letters and labels preserve meaning
without colour. Both maps were inspected at 790 and 1,600 pixels wide
and in grayscale. The row wording, counts, arrow ends and right margins
were legible. The outlined images lack searchable body text. The linked
text sources, titles, descriptions and table supply the reading order.
The original and derived assets stay separate. Both public images use
local outlines and require no downloaded font. Digests test byte identity,
with no guarantee of identical rendering on another platform. Check links
and actions using the publication tests. Print fidelity, paper profile and
embedded PDF fonts do not apply to the changed Markdown and SVG files.
This review makes no change to the installed PDF editions.
