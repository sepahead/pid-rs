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
For the original examples I extracted each complete Rust block into a file.
That run passed `--edition=2021`, `-L dependency=TARGET/debug/deps` and
`--extern pid_core=TARGET/debug/libpid_core.rlib` to `rustc`, with
`TARGET` replaced by that revision's build directory. I ran each successful
executable. That layout assumption failed on a newer build tool. The current categorical example printed −0.4055 and 0.2877 nats.
The continuous call printed 0.760 nats. The revised three examples
ran together under rustdoc with the same paths. Use the
[current command](../../scripts/README.md#reader-guide) for subsequent checks.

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

## Recovery after the first hosted check

**G8. Did the examples run?** On commit
`b2d7396d1855095327b647823c32607d2b039f25`, the
[first guide job](https://github.com/sepahead/pid-rs/actions/runs/50599983214)
found the three root examples. It built the library with Rust 1.100.1 on
Linux. All three imports then failed with E0463. No example ran. The
retrieved full log had SHA-256
`a171923bf397d94bc6be2eb75347d2f257d94b95c6b1a11278d53b131ed113b8`.
GitHub can expire logs. The commit preserves the command.

In a local export, Rust 1.99.1 ran the three examples with relative and
absolute dependency paths. Rust 1.100.1 rejected both. On that host,
the previous path omitted directories containing the new build's
dependencies. Keeping the compiler, source and library fixed and adding
the directories from the same build let all three run. The hosted failure
log alone cannot identify the missing file. Cargo treats the
[intermediate layout](https://doc.rust-lang.org/cargo/reference/build-cache.html)
as internal. Read its
[artifact messages](https://doc.rust-lang.org/cargo/reference/external-tools.html)
for the current build.

Two separate advisory reviews examined the source and failure log before
discussion. Both requested evidence for each example, stale artifact
controls, a fresh build and a hostile runtime test. One review preferred
adding temporary Cargo examples in a separate export. This would test
ordinary programs but would omit the Markdown test procedure. The other
review replaced a program by an empty function in memory. The old fence
count accepted the change. The new [reader](../../scripts/check-reader-rust.py)
checks the three complete program bodies, the staged and working text,
the line of each successful test and the total. These are automated
reviews with shared inputs, without independent human review.

I considered leaving the command unchanged, skipping the step, using an
older compiler, using absolute paths alone, guessing a new directory,
scanning the whole target, maintaining copies, adding a new workspace
member, including the root guide in crate documentation, using a private
export, running only the crate's own tests and using the emitted paths.
The first and fourth failed here. Skipping and crate-only testing omit
the root guide. Pinning the compiler leaves current users without a
check. Guessing and scanning can miss files or admit stale ones. Copies
can drift. A workspace member or a new crate document changes another
interface. I kept rustdoc and used the locked build's own messages.
The extra work is a fresh compilation, a successful run and four
deliberate failures. Revisit the export option if Cargo no longer
identifies the necessary files.

At the three example lines, a changed assertion must panic in the
corresponding program alone. A separate missing import must fail at
compilation in the first program. Each control requires two other
successes. Five source changes and twelve build-message changes test
omission, substitution and ambiguous or stale inputs. A separate
export with workspace version 0.9.1 and the unchanged 0.9.0 lockfile
failed at the locked build in both Python modes. The [commands](../../scripts/README.md#reader-guide)
also ran with an ambient Cargo target containing unrelated artifacts.
The selected build used a fresh path with spaces. These checks assume
a trusted local toolchain and a stable checkout. They cannot establish
the truth of a new example that a future editor approves by digest.

**G9. Other clients.** On Rust 1.100.1, the previous
[geometry replay](geometry-distance-spread/README.md) and sensor
command failed to import the library. The [heuristic replay](heuristic-sketch-sample-size.md)
found zero libraries in its assumed directory. All three now use
[one build procedure](../../scripts/pid_core_build.py). The feature sets
are empty, default and experimental heuristics with its continuous
prerequisite, respectively. The [sensor replay](../research/sensor-decisions/replay_exchange.py)
retains separate debug and release builds and checks all 257 records
in each. The robot study's [original client](../research/robot-wrist-copied-target/rust/original/run.py)
reads an earlier build with specific file hashes. It is a historical
input. Use its [published replay](../research/robot-wrist-copied-target/rust/README.md)
for the retained measurements.

A one-bit control exposes a second issue. In an isolated export, replace
the first `s.to_bits()` in the [probe](heuristic-sketch-check/probe.rs)
by `s.to_bits() ^ u64::from(n == 4 && k == 1 && !wide && !swapped)`.
With Rust 1.99.1 the first endpoint changes from `3fe5b990b1cb3fb4` to
`3fe5b990b1cb3fb5`. The numerical tolerance still holds. The earlier
`--build` reported a byte mismatch but returned zero. The revised command
reports the same mismatch and exits with an error. Both Python modes
gave the same result. This additional check distinguishes a replay of
the exact record from a result within tolerance. The six other stream
controls, tolerances and original result files are unchanged.

**G10. Which documents were checked?** The same
[hosted CI](https://github.com/sepahead/pid-rs/actions/runs/50599984526)
refused the changed `AGENTS.md` at the
[guide check](https://github.com/sepahead/pid-rs/actions/runs/50599984526/job/156132484583)
and the changed `scripts/README.md` at the
[certified two-source check](https://github.com/sepahead/pid-rs/actions/runs/50599984526/job/156132484929).
The local aggregate stopped at the same guide input. The first
commit changed six registered files. Its own source manifest passed.
That manifest does not replace either document check.

The scripts guide adds the image-source rule and the reader checks,
updates the mutation count and identifies the current edition. Its
two-source definitions, scope and commands are unchanged. Only the
current scripts-guide entry changes in the corresponding claim reader.
The operational checks bind this reader, the contributor guide, scripts
guide and changelog. The historical Lean records remain fixed. Review
the current mathematical guide inputs after those changes and before
generating the source manifest. Keep every earlier input and the PDF,
text, font and link requirements. The new build clients also belong in
the input list. None of these operations grants a new scientific or
formal result.

### Scope of the local recheck

On Apple silicon, I repeated the three root programs, the 102 geometry
inputs, the heuristic sample-size study and both sensor builds on Rust
1.89.0, 1.99.1 and 1.100.1, with ordinary and optimized Python. All three
root lines passed and every named control gave its expected failure.
All 990 geometry fields on admitted inputs met the criterion, and the 12
other inputs were refused. The heuristic results, including the 48 endpoint
calls and four stream prefixes, matched the retained bytes. All debug and
release sensor comparisons matched all 257 records. The certified
two-source reader rejected 126 mutations per Python mode. The Lean
toolchain check rejected 147 per mode. Those are tests of the checks.

The review questions above apply again to this correction. The inputs,
losses and sampling designs did not change. No new drawing, PDF text,
statistical test, fit or population estimate enters G8 to G10. This
recheck has no experimental independence from the source fixtures. The
failures concern linkage, the meaning of an exit status and the identity
of the reviewed text. A future different binary output needs a new
numerical comparison even if the build and documentation checks pass.

**G11. Can a shorter review file evade the checks?** In a private
copy of the earlier guide builder I replaced the inputs by an empty
object, repeated the inputs key, cleared the metadata and the lists
of phrases on all 74 pages, changed the edition name and supplied 52.0
in place of 52. I then changed the opening question of the Markdown
source. With the original PDF present, `--check-committed` still
succeeded in each Python mode. In a separate example, the individual
report reader accepted a file containing just two occurrences of the
inputs key. The last gave only the digest for
`strict-neighbour-count-geometry.pdf`. These are weaknesses of the
standalone checks. They do not show that the official files were changed.

Both callers now use the [complete publication record reader](../../scripts/current_guide.py).
The current record retains 1,887 input paths. Fourteen have updated
contents. It adds 18 paths for the reading guide, the maps, build
and publication checks and this report. The Markdown text and the
74-page PDF of the mathematical results guide are unchanged. The reader
requires the named fields, all 1,905 paths, eight metadata fields, 52
font entries as an integer, 544 phrases across 74 pages and 188 distinct
destinations. It rejects duplicate keys before using a field. Checking
counts alone would miss a substitution. It therefore checks the digest
of the complete reviewed record. The enclosing source manifest covers
this reader separately to avoid hashing the reader through its own
input. Changing both trust points can defeat this comparison. Review
their diffs together and check the actual publication.

Run `python3 -I -S -B scripts/current_guide.py` and repeat with `-O`.
The positive case reads the full record. Twelve negative cases require
their individual diagnostics. Then repeat the guide checks and the
individual report checks. A successful individual report check covers
its own PDF, metadata and byline. Only the guide builder reads each
input file and compares the rebuilt guide.

**G12. Which scientific statement and which report?** Two separate
advisory reviews challenged the publication checks. Both found that
removing the required source checks could make an incomplete review
pass. One changed the first probability of a constant sample in the
guide. The other substituted a different report and its digest in memory.
I tested the changed probability in a copy. For four independent binary
observations with probability 1/3 of one, the two constant sequences have
total probability $(1/3)^4+(2/3)^4=17/81$. The previous reader accepted
18/81 in the Markdown while the PDF still gave 17/81 when the input map
was empty. The corrected test also rejects a reissued digest of this
incorrect source. The reviewed PDF and the original source both give
the correct number. No result or interval changes. These are development
tests on exposed examples. Neither review is independent human evidence.

The individual report check accepted a name in an acknowledgement
after a different writer and dimensions of one by one followed by the
letters A4. I reproduced both weaknesses in a synthetic page in memory.
The [new check](../../scripts/check-research-report-publication.py)
uses each report's title, page count, first-page dimensions, series
heading layout and complete byline with its position. It checks the
first page's extracted text. This cannot establish visual legibility,
authorship or geometry on other pages. The guide's link comparison
checks the set of destinations. It cannot detect every change in a
label or in a repeated link. The exact PDF hash is a separate check.

Run `python3 -I -S -B scripts/check-research-report-publication.py --all`
and repeat with `--self-test` in place of `--all`. Run both again with
`-O`. All 27 selected reports and 16 field controls ran in each mode.
The [reader workflow](../../.github/workflows/reader-guide.yml) also
checks the installed guide in both modes. Keep these checks separate
from typesetting. A future report with a different byline or format
requires explicit review before changing the expected text.

## Statement and proof counts

This section continues the review above. Earlier observations describe their named revisions. The [reader table](../../README.md#what-the-counts-mean) and [line register](../research/result-map/LEAN.md) give the current selection. The counts come from different sources. Do not divide one by another to estimate the chance of an error or the proportion of correct mathematics.

**G13. Two selections differed by one theorem.** At `516ccb8` the map selected 86 statements. Six later additions brought it to 92 by `5d3b1be`. The [symmetric-response analysis](../research/symmetric-response/README.md) now gives the derivation, figures, executable checks and formal part for the seventh addition. The current [map](../research/result-map/topics.json) selects 93 titles, comprising 33 theorems, 45 propositions, five lemmas and ten corollaries. Of these, 77 carry the project derivation label without the prior-result label. They include 25 theorems, 39 propositions, four lemmas and nine corollaries. Twelve carry both labels, three carry the prior label without the project label and one carries neither. Thirteen of the 77 have “bound” or “bounds” as a word in their title. This is a search rule, not a count of inequalities. Five selected entries are counterexamples. Eight mark a formal component, 28 an execution and six both. The labels are selective. Another study may supply more evidence. None is a priority claim.

**G14. A name match missed a changed dependency.** In an [early reader](../research/symmetric-response/development/rejected-counts.py.txt), replace only the first occurrence of `PIDRealTail.sharp` with `Unrelated` inside the [term record](../formal/sxpid3-count-intervals/terms.json) in a private copy. That occurrence names a prerequisite. It is not the object key that introduces the theorem. The top-level names still matched. Both Python modes accepted the wrong dependency, so the intended rejection test failed. The [current reader](../research/result-map/counts.py) also uses the full typed dependency check. It distinguishes changing that reference, changing the key, replacing the integer node count 852 by 852.0 and altering the source or observation. The positive case and 35 rejections pass separately in each mode. The map check also requires all five inputs and rejects repeated keys. The reader does not establish any theorem.

**G15. What the proof counts mean.** The finite-alphabet inventory contains 246 named theorems, 84 definitions, seven inductive types, a structure and an abbreviation. The 339 entries cover eight modules. They exclude the import file and two comparison files. On `5d3b1be3a9cffdd1db432c74f5cf1435ca1ea138` I repeated the 4.33.0 [finite check](../../scripts/check-lean-finite-convergence.py) and [controls](../../scripts/check-lean-finite-convergence-self-test.py), including the exact declarations, semantic contracts and negative comparisons. A native evaluator axiom appeared in a deliberate mutation. It is absent from the accepted theorem basis.

The [supplementary 4.34.1 replay](../research/symmetric-response/REVIEW.md#attempts-and-adverse-cases) rebuilt the unchanged eleven files and checked each of the 246 theorem names. The [axiom replies](../research/symmetric-response/FiniteAxioms.txt) report 231 with all three allowed axioms, seven with propositional extensionality alone and eight with none. The 4.34.1 route separately checks the four analytic statements. They do not enter the 246. This replay confers no new credit on the historical 4.33.0 receipts.

The following checks also ran from the exported revision in normal and optimized Python. Each entry has its own source, proposition and trust assumptions.

* For [three-source count intervals](../formal/sxpid3-count-intervals/README.md), compare the generated dependency map, run `self_test.py`, launch `replay.py` and read the generated source with `basis.py`. Both replays completed 97 commands, with all 41 selected types, the same term record and the required negative outcomes. The reader checks rejected 14, 21 and 32 changes to the basis, graph and execution records. These are counts of controls.
* For [integer series](../research/signed-log-certificate-enclosure/formal/README.md) and [outward rounding](../research/signed-log-certificate-enclosure/grid/README.md), run each `replay.py` with `--history` and a fresh output directory. Both accepted records and earlier rejected attempts retained their outcomes. The 13 and nine theorem inventories provide ingredients for a longer argument. Repeated dependencies do not count as additional discoveries.
* For the [22 three-source type comparisons](../research/three-source-alphabet-counts/README.md), both first attempts stopped before completion. The local Mathlib installation lacked `Mathlib.Algebra.Order.BigOperators.Group.Finset.olean`. The same pinned revision in a populated checkout, a local build of the missing dependency tree and the corresponding Mathlib cache gave three separate reruns per mode. All reproduced the declarations, two executables, four owned products and dependency query. The [recorded comparisons](reader-guide-alphabet-2026-12-20.json) explicitly preserve a false value for equality of the complete provider file inventory in every rerun. The smaller restored checkouts differ in 124 files across 31 modules. Reproducing the outputs does not establish identical imported binaries. The earlier portable receipt remains evidence for its own environment.
* The [algebra](../../scripts/check-z3-pid2-algebra.py) and [harmonic](../../scripts/check-z3-ksg-integer-harmonic.py) scripts, and both self-tests, used Z3 4.16.0. All five algebra obligations and four conditional arithmetic obligations had unsatisfiable negations. The negative controls include eight and twelve satisfiable cases respectively. The 52 additional harmonic infrastructure tests are separate from mathematical countermodels.

**G16. The reviewed source and PDF could differ in age.** At `76cbad720c959c5e90e1740f6274e205f353845c` the changed [operational checker](../../scripts/check-lean-toolchain-freeze.py) disagreed with its recorded input in the edition profile. The main [CI run](https://github.com/sepahead/pid-rs/actions/runs/50661239775) and [reader run](https://github.com/sepahead/pid-rs/actions/runs/50661239821) failed. A local build on the preceding revision could not cover that change. Keep that failure. Recheck the documentation pin and current operational wiring before recording the [new edition](../formal/latex/mathematical-results-guide-current/edition.json). Leave the historical wiring and receipts untouched.

The [current guide](../../MATHEMATICAL_RESULTS_GUIDE_CURRENT.md) and [installed PDF](../../output/pdf/mathematical-results-guide-current.pdf) now use the December title and date. The new comparison occupies pages 75–86. The review covered the title, citation, running headers and the full new section. The remaining page bodies on pages 2–74 matched the previous edition after accounting for the page 21 citation. Page 14 keeps the date of the earlier results. Figure 19 compares 25 values with 25 independent count calculations. Figure 20 checks rational endpoints, outward rounding, threshold and marks. Figure 21 checks all 128 outcomes and both purchases. [Methods, adverse cases and limits](../research/symmetric-response/REVIEW.md) · [Rebuild instructions](../../scripts/README.md#reader-guide).

For the compiled comparison I used a clean source export from `76cbad7`, Rust 1.99.1, the committed Cargo lockfile, Python 3.13.7, maturin 1.14.1 and NumPy 2.5.1 on macOS arm64. The three crates did not change from `516ccb8`. The 1,837 tables gave 14,696 comparisons per mode. The maximum absolute difference was about 1.263 times ten to the power −15 nats, within the threshold of two times ten to the power −14. This is a finite test. The [procedure](../research/symmetric-response/README.md#repeat-the-checks) builds the binding in a fresh directory. It does not rely on a separately installed distribution.

## Which PDF did the readers see?

**G17. Two observations agreed about an older file.** The change from
`5d3b1be` to `76cbad7` replaced the installed bias paper. The profile named
the new file. Its [navigation](../formal/latex/prefix-mgw-bias/navigation-v2.json)
and [reader record](../formal/latex/prefix-mgw-bias/controls/full-reader-v2.json)
still named the old one. At `caf08d9` both sets of files matched their
individual pins. The former preliminary check passed all 62 entries and
six reports. The first registered bias control stopped with
`reader input identity differs`. It earned no reproduction credit.

To repeat the mismatch, export `caf08d9` with `git archive`. Run
`python3 -IBS scripts/check-native-report-inputs.py` in the export and repeat
with `-OIBS`. Compare `outputs.full.sha256` in the bias publication profile
with `pdf_sha256` in each old record. The old digest begins `bd422ffd`.
The installed [paper](../../output/pdf/prefix-mgw-bias.pdf) gives `7345f147`.
The [new preliminary check](../../scripts/check-native-report-inputs.py) reads
the installed file itself. In both modes it rejects the old pair, each
obsolete member separately and eight malformed or inconsistent readings.
It compares the two retained heading lists. It cannot replace extraction.

For the new records I read the installed file with the 58 checked source
files of pypdf 6.16.1 and with Poppler. I checked the named destinations
against the outline and matched the actual headings to the retained
[coordinates](../formal/latex/prefix-mgw-bias/navigation-v3.json). All 30
locations and all eight protected identifiers still pass the original
checks. Poppler raw and layout text agree with the predecessor on each of
the 14 pages after removing whitespace. The pypdf text differs in spacing
on pages 8, 11 and 12. Keep the new word boxes, layout and pypdf text.
The [builder](../../scripts/build-prefix-mgw-bias-pdf.py) still requires
both actual extractions from each new full PDF.

I inspected pages 1–14 and the one-page summary, including page 8 at
higher resolution. At page 8 the signed error subtracts the two omitted
nonnegative means. Its lower limit is minus the upper bound on the second
mean. At page 11 the two queries include three of four cells but exclude
different cells. At page 12 the four equally likely increments give a mean
of one quarter under independence. This is a check of the figures and their
interpretation. It gives no new theorem, confidence interval or proof replay.
The [original control critique and alternatives](verification-readers-2026-12-18.md)
still apply. Updating just the PDF digest would have left earlier text and
word boxes. Relaxing the tolerance would have tested the wrong condition.

**Scope of the design comparison.** Between `5d3b1be` and `76cbad7`, I
compared page lists from `pdftotext -layout` and `-raw` plus URL lists from
`pdfinfo -url` for all 55 changed top-level reports, covering 733 pages.
URL lists matched. In 51 reports both page comparisons agreed after
whitespace removal. In the other four I inspected the raw-text differences.
The foundations chart now reads “Foundations and finite distributions”.
The three-source audit adds the cover labels for 18 positions and 108
expressions. Other changes concern a hyphen, heading case and movement
of paragraphs or contents entries between pages of the foundations,
sensor and workflow reports. This comparison checks changes in extracted
text. It cannot detect every missing glyph or test an older mathematical
claim against a later decision. Check the [source pairs](../../READING_INDEX.md)
before carrying an older result into a new analysis.

**G18. The first native build still failed.** At `4e8f898` the two
168-case checks passed. The full producer then reported
`pinned bytes changed: reviewed PDF`. The [intermediate reading](../formal/latex/prefix-mgw-bias/navigation-v3.json)
identified the file correctly, but that file did not meet the publication
contract. Running `pdffonts` on the PDF at that revision gives 63 entries,
including 18 Type 3 and 33 Helvetica entries. The registered build used
the five pinned font files and the existing design. It produced 24
entries, all embedded and subset with Unicode maps. Its SHA-256 is
`96a056c12a7914cb8b94d4bd924d4e9d69c8a8d518060b266f95eb2e80e27e14`.
Use the [current navigation](../formal/latex/prefix-mgw-bias/navigation-v4.json)
and [new observations](../formal/latex/prefix-mgw-bias/controls/full-reader-v4.json)
for this file. Keep both rejected pairs. The preliminary reader now tests
14 changes including the six cases with either old pair or one of its members.

I compared the font inventories for all 70 top-level reports with those
at `5d3b1be`. Only the new 86-page guide and this paper changed counts
of entries, Type 3 entries, Helvetica entries or missing embedding,
subsetting or Unicode marks. Some other publications have different
font contracts. This test grants them no new status.

At 105 dots per inch the two bias renderings differ on pages 8, 11 and
12 alone. I inspected each corrected figure at page scale and at higher
resolution. The two extracted text comparisons and the 30 destinations
still agree. The shapes, row labels and plus and minus signs distinguish
the data without colour. The design, byline, titles, hyperlinks and
equations stay in place. The ten routes and publication review questions
from the [native review](verification-readers-2026-12-18.md) apply here.
The replacement is the output of the declared production process. It
keeps the original font checks and tolerances. Only another full run
from the committed inputs can establish a repeat.

**G19. Keep the opening counts reproducible.** The [count check](../research/result-map/counts.py)
now reconstitutes the three opening lines from the same register, overlap
and finite-alphabet inventory as the longer tables. Ten more controls
change a count, redistribute entries between kinds, or move the summary
below the introduction. They raise the count test to 45 negative cases.
The 35 earlier cases remain. Review the labels and antecedents as well
as the totals before changing an interpretation.

## What changed in the installed files?

Follow-up on 21 December 2026. Can a reader reproduce the installed reports
from the declared sources? This review compares the files before the update
at `5d3b1be3a9cffdd1db432c74f5cf1435ca1ea138` with the files after it
at `da6233359083c6d41a0f7db3a9097debc79bc07c`. The faults below concern
the identity of publications. None changes an equation, a task outcome,
a statistical estimate or a proof. No design source changed in this repair.

**G20. Three installed reports had stale identifiers.** The formal PDF job
in [run 50672358979](https://github.com/sepahead/pid-rs/actions/runs/50672358979)
stopped at the cross-implementation report. For each of the three builders
below, list the ordered sources in its `source_digest_record`. For each file
write its lowercase SHA-256, two spaces, its repository path and a newline.
Take the first 32 hexadecimal digits of the SHA-256 of those lines. Convert
these to the 16 bytes required in **each** of the two trailer fields.
The common publication package had changed at `76cbad7`. The installed
identifiers disagreed with the resulting values.

| Report | Pages | ID from the final inputs |
|---|---:|---|
| [Cross-implementation](../../output/pdf/cross-implementation-reverification.pdf) | 25 | `F3426A45035D583F68D2E3B2484A6D1C` |
| [Stopped prefix](../../output/pdf/stopped-prefix-probability.pdf) | 9 | `6541B77AD227D094BF2750B101745B5E` |
| [Fault tolerance](../../output/pdf/fault-tolerant-shared-exclusions.pdf) | 15 | `9EB500A5EFAF29477B600811C9EF3857` |

For each file stem `NAME` I ran `scripts/build-NAME-pdf.sh --output FILE`.
I compared the former bytes with the actual new output. Substitution of
both old hexadecimal fields in memory accounted for **every** difference.
I installed the builder outputs. All 49 pages matched in an 88 dpi Poppler
render and in raw text, layout text and word coordinates. The separate
review inspected all 49 pages at 84 dpi and details on pages 10, 2 and
10 respectively at 144 dpi. There is no changed visible page. Both
`scripts/check-NAME-pdf.sh --exact` and `--cross-toolchain` passed locally.
The stopped-prefix suite gave two positive and 18 negative cases per
Python mode. An independent comparison rejected the old pair, a single
changed field and an unrelated extra byte. A local alternate-mode check
does not establish the result on a Linux host.

**G21. Two records described older word positions.** At `292c6fd` the
registered bias and derivative builds passed after G17 and G18. The first
sensor PDF matched its reference bytes. The exact check still stopped at
`reference bytes or typed observation differ`. Repeating `pdftotext -bbox`
on both files at `5d3b1be` reproduced the two old hashes. On the installed
[paper](../../output/pdf/embodied-sensor-utility.pdf) and
[overview](../../output/pdf/embodied-sensor-overview.pdf), all 14,798 and
1,715 words retained their order and page. Only word coordinates changed.
On page 9 the maximum vertical coordinate of each word in “Add candidate
2 to baseline 1” increased by 0.000001 PDF point. The same change affects
six tokens in the two candidate labels on overview page 2. I inspected both
figures. For example, with independent observed availability indicators,
independent of the readings and target, a duplicate of the first fair bit
adds information only when the first sensor is absent and the second is
present. Its expected gain is `(1 − 0.8) × 0.9 × ln 2` nats. The unrelated
bit adds zero. The completing bit adds `0.9 × ln 2` nats. No ranking changes.

The [profile](../formal/latex/embodied-sensor-utility/publication-inputs-v2.json)
changes just the two word-position digests. Both derivative records already
agreed. Keep the executable checks for Poppler 26.06.0 and pypdf 6.16.1.
An exploratory coordinate check that required positive width for every
token rejected a combining tilde on page 22. A combining mark can have
zero advance. The subsequent inspection found two such tildes, two dots
and a combining slash across the four documents. No production rule
changed. The first additional reader invocation omitted the output argument
for piped input to `pdftotext` and stopped with status 99. The current call
specifies both streams. No failing call supplies positive evidence.

**G22. The old object totals described the old file.** The source-coupling
reader visits an indirect object once per object number and generation.
It visits direct values on each traversal. These totals describe the
reader's traversal, not the number of mathematical statements. On the old
[report](../../output/pdf/source-coupling-compression.pdf), the original and
its writer copy gave 3,759 and 3,751 visits. On the new one the totals
were 3,610 and 3,602. A separate iterative traversal found 17 fewer page
group dictionaries with four values each and 32 fewer dictionaries with
one opacity value each. Thus both totals fall by `17 × 5 + 32 × 2 = 149`.
Both editions retained 17 pages, 20 counted fonts, 46 actions, the colour
profile and the text digest. The [case file](native-report-checks-v1.json)
changes only these two totals. The original controller ran all 86 cases in
both Python modes. Testing each output in each reader mode rejected seven
alterations, including the complete old pair and either old value alone.
The full aggregate had stopped earlier at G21. This was a separate test.

**G23. Distinguish current tables from dated records.** The names v3, v6
and v18 persisted through changes of file contents. The
[bias](../formal/latex/prefix-mgw-bias/PUBLICATION.md),
[target-copy](../formal/lean-mgw-target-copy/PUBLICATION.md) and
[fixed-law](../formal/lean-mgw-fixed-world/PUBLICATION.md) notes now separate
the former files from the current ones. The [input check](../../scripts/check-native-report-inputs.py)
reads all eight rows and rejects 30 changes in the table, file targets,
sizes and hashes. The 13 December workflow receipt is historical. The
20 December receipt explicitly names its predecessor. Neither needs a
change for this repair.

Run the [new comparison](../../scripts/check-native-report-observations.py)
before registration with the [recorded tools](../../scripts/README.md).
It compares all four installed reader observations and checks the original
source-coupling file and its writer copy. It rejects 22 changes per Python
mode. It shares the production readers. This is a check of the records,
separate from the two fresh production builds and their command logs.

**Review scope.** Two advisory reviews recorded their findings separately
before comparison. One reconstructed the source lists of six trailer
checks. The other inspected the sensor observations and source-coupling
records. They shared the repository, model family and reader dependencies.
Both called for retaining the strict checks. There was no human or separate
institutional review. The evidence was already visible. This retrospective
comparison gives no selection or independent-replication credit.

I applied the [review questions](#specific-review-questions) and
[visual checks](#visual-review) above. The only visible differences under
review were in documentation. No page, graphical, statistical or decision
rule changed. The previous visual inspection cannot certify a later edition.
Leaving the files, rerunning the failed check, comparing only sizes,
accepting matching text alone, checking one trailer field or ignoring
coordinate changes each miss a demonstrated fault. Editing the PDFs by
hand would bypass the builder. Dropping traversal totals or increasing
tolerances would lose a check. Reverting the publications would lose
the selected edition. Regenerating all reports before the shared sources
were final would risk another mismatch. The selected route rebuilds the
three affected files, checks the unchanged ones against the actual reader
and keeps the older evidence available by commit. Reopen this conclusion
on any other byte difference or changed meaning. The full registered run,
the exact hosted revision and a scientific review remain separate checks.
