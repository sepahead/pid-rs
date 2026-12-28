# Can a reader recover the decision, the equations and the figures?

The [application review](../research/result-map/APPLICATIONS.md) covers
the next edition. The counts, file identities and timings below concern
the 245-page edition.

**Sepehr Mahmoudian · 27 December 2026.** Refer to the commit that
contains this note. Cite the original methods separately. The starting
edition is [1b8faa3a](https://github.com/sepahead/pid-rs/tree/1b8faa3af089abda6bdfdc55502ba9afeda09a5c).
The [earlier reading](guide-extraction-2026-12-27.md) applies to that
edition. This review concerns publication and the meaning of the claims.
The observations, proofs and open research questions retain the limits in
the [scientific review](december-review-2026-12-26.md).

## Start with the choice

A log names the event during a transfer. Another field names the final
position of the part. Can either field replace the other? An unrestricted
prediction takes the most frequent position for each event. A change of
names must also work in reverse. Each position can then pair with at most
one event. An unused label gives no correct answers. We charge one error
for each wrong or absent answer.

The [two records](../../reading/robot.md) cover the **same 47 transfers**.
Each row of the event-by-position table can contribute its largest count
to a prediction. This gives 20 + 4 + 4 + 3 + 5 = 36 correct. The largest
counts in the four columns give an upper limit of 20 + 5 + 4 + 2 = 31 for
a change of names. The normal, left, back and front rows attain the four
maxima in distinct columns. Thus the best pairing misses 16 cases. The
best prediction of position misses 11. No tie can close that gap.
Prediction in the other direction keeps 31.

This is evidence that the two questions differ on a recorded table.
It does not establish that an operator confused the files. Both rules
were selected and scored on these transfers. No test on future transfers
was made. Direct counting settles the comparison. The [project bound
G2](../../reading/labels.md) addresses a different question. What can
we still conclude about the smallest number of mismatches if we retain
only specified information measurements? The [first five pages](../../output/pdf/mathematical-results-guide-current.pdf)
now introduce the decision, matching events, the calculation of one
contribution and the five contributions for an added source.

## What went wrong and what changed?

1. **The results were present in the file but absent from the web view.**
   The 455,425-byte results file did not supply the rendered body in
   the inspected GitHub responses on the branch or its commit.
   A successful request or a link into that file would miss this failure.
   The [results](../../MATHEMATICAL_RESULTS_GUIDE_CURRENT.md) and
   [foundations](../../MATHEMATICAL_FOUNDATIONS_2026_11.md) now link
   to 19 and 7 short chapters. Each follows its own print input.
   The [earlier title](../../MATHEMATICAL_RESULTS_GUIDE.md) remains a
   route to the current work and the September comparison. Earlier
   publication checks use the exact earlier inputs.
2. **The permitted actions changed the result.** A short figure label
   used the words “a free rule”. This meant allowing an answer to be reused.
   It did not mean zero error cost or permission to observe the answer.
   The short guides now explain both rules and show the difference
   between a split and a merge before drawing conclusions. A global
   one-to-one name change preserves equality. Shuffling a column can
   change which records agree.
3. **Some equations had no reliable web check.** The earlier reader could
   miss math between paired dollar and backtick delimiters or in a fenced
   math block. It also rejected a display on one line that the inspected
   host rendered. We retained the adverse cases and checked balanced
   delimiters in those forms. The [math tests](../../scripts/check-markdown-math-self-test.py)
   accept 26 examples and reject 62 alterations. This tests syntax.
   It does not prove that the rendered expression is true.
4. **A published example needed a warning.** The [source comparison](../research/categorical-third-source-budget-sharpness/independent/copy-target/PRIOR-EXAMPLE.md)
   distinguishes the earlier example with random errors from the
   three-source statement. For one mismatch the two marginal probabilities
   are each 1/2. Their intersection has probability 1/8. Their union has
   probability 7/8. The informative factor is the product of the two
   marginals divided by the product of the intersection and union.
   This gives (1/4)/(7/64) = 16/7. The caption of Table III in the cited
   fifth preprint version gives 16/17. The reading is by pid-rs.
   Author confirmation is open. The project calculation uses the counts.
5. **The model matters.** A rational product argument uses integer
   counts. An arbitrary law on a finite set can have irrational weights.
   The continuous example requires small overlaps both before and after
   restricting the target. Smooth individual densities alone do not
   suffice. See [the print treatment](../../output/pdf/mathematical-foundations-reader.pdf),
   including the change of scale and the counterexample on pages 21–23.
   The different constructions are also compared in [the method table](../../METHODS.md).
6. **A test rejected a correct publication for a stale input.** At
   1b8faa3a the complete native print run stopped at the discovery
   report. The [wrapper](../../scripts/check-pid-discovery-verification-blueprint-pdf.sh)
   still expected an earlier [decision index](../../claims/SX-CERTIFIED-AVERAGED-PID3-001/evidence-adjudication-index.md).
   We compared the index, changed the current input hash and kept the
   historical receipts. Its 81 adverse and positive checks passed and the
   exact report bytes reproduced. This repairs the check on that report.
   The failed aggregate remains failed.
7. **A page number survived a change of edition.** The older publication
   record named page 31 for the comparison of designed tables. In the
   current print, page 31 introduces a different question. Page 43
   compares three tables of 48 observations each with three of 256 each.
   The sources and the target are mutually independent within each
   constructed law. These numbers serve an exact test of a count reader.
   They give no sample size recommendation for measurements.
8. **A count of labels has a limited meaning.** All 98 entries appear
   in [the topic list](../research/result-map/README.md#how-to-count-the-results).
   Of 94 project derivations, 12 also credit an earlier result.
   Three other entries credit earlier work and one records a counterexample.
   Adding references, code declarations or proof steps to 98 would count
   different units together. The formal label can cover only one implication.
   See the [limits of each entry](../research/result-map/SCOPE.md).

## How to repeat the checks

Use the [web and figure recipe](../../reading/reproduction.md) and the
[print commands](../../scripts/README.md#reader-guide) in a clean checkout.
Record the commit before running them. Compare the printed words and the
figures with the scientific inputs. An image hash only checks the bytes.

| Installed publication | Physical pages | SHA-256 digest of the PDF |
|---|---:|---|
| Results | 245 | `4a9d15d617b6503606489c394f755aae22b939b681236033e904ff342adf481a` |
| Foundations | 33 | `d1567542e8426cf2f4d6a394b8eec9f9132a9c653d977da49595f53eb77bc446` |

- The [results reader](../../scripts/build-current-mathematical-results-guide.py)
  checks the order of the physical pages and their text. Spaces within
  each page are normalized. Of 591 earlier short checks, 583 phrases are
  retained. Eight were replaced after revision. Five were added for
  the opening pages. With the full text of every page this gives
  591 + 5 + 245 = 841 comparisons. The full pages remain mandatory.
  A previous local check still expected 509 links and images. A traversal
  of the Pandoc document gives the same 510 as the source reader, in order.
  The PDF and source supply the same set of 322 destinations. The
  publication record also checks 89 embedded font entries.
- Poppler 26.06.0 on macOS and 24.02.0 on Ubuntu read the same PDF.
  The 242 equal pages need no alternate order. The only differences
  are the order of text at the two panels on page 51, the bar over the
  grouped fraction on page 123 and the negated order relation on page
  175. The reader accepts either complete reading. Mixing the orders
  fails. Check these three pages at larger scale. The table for the
  imaging comparison moved from page 137 to page 142.
- The [web check](../../scripts/reader_pages.py) compared 109 opaque
  images, 211 buttons, 19 results chapters, 13 galleries and 39 articles.
  The seven foundations chapters also have to match their own input.
  Fourteen altered examples failed for the expected reasons.
  The checks used ordinary and optimized Python. A local reconstruction
  cannot establish what the host actually served.
- The [tests of the count reader](../research/three-source-supported-states/replay.py),
  [robot comparison](../research/robot-wrist-copied-target/audit_results.py),
  [register](../research/result-map/counts.py) and
  [imaging tables](../research/recorded-imaging/printed.py) ran again
  in both modes. These are checks on retained evidence. No new
  observations, kernel replay, solver run or test of a deployed robot
  follows from them.

## How the decision was challenged

This was a retrospective repair with known outputs. Separate written
reviews preceded the comparison of their conclusions. The web reviewer
found the missing rendered text and a broken split between sections.
That reviewer also identified a repeated heading, missing gallery
items and a risk of comparing the same robot records as if independent.
The subject reviewer recomputed 31, 36 and 31, challenged the earlier
method diagram, distinguished an integer certificate from an arbitrary
law and questioned the source caption. Two earlier review launches could
not supply a review. They receive no credit. The completed reviews used
the same system, existing records and available examples. No independent
institution, new data, human review or blinded selection is claimed.

We considered keeping the file, relying on the PDF, linking raw text,
adding an index to the large file, using pictures for equations, writing
two versions by hand, using an external renderer and splitting by file
size. These choices leave the missing text, remove searchable equations,
require separate corrections in two places, introduce a service dependency
or separate definitions from their use. A gallery alone misses the
point where a decision needs the figure. We chose chapters by question
from the print inputs. We kept both the gallery and the captions in the
current articles. Earlier evidence keeps its own inputs. Direct counting
is the simpler alternative for the example. Reopen this decision if a
chapter is still too long, a definition is detached or a wrong destination
can pass the check.

We repeated the [fifty scientific questions](december-review-2026-12-26.md#fifty-challenges-to-the-connected-claims)
where the text or the interpretation changed. The following ten groups
state the checks specific to this publication. Each group gives five
separate ways a correct number could mislead a reader.

| Topic | What could invalidate the reading? | Check and limit |
|---|---|---|
| Object | Wrong method, author, source version, sign or component | Check the version and the informative factor above. Keep the two-source example separate from the third input. |
| Domain | Unknown alphabet, missing support, zero denominator, irrational mass or repeated source | Require the stated counts and supported queries before using products. |
| Labels | Changed unit, altered target, wrong direction, repeated answer or unused name | Compare the rows, columns and one-to-one pairing on the same transfers. |
| Decisions | Loss scale, event costs, ties, varying baseline or fitted rule | Charge one unit per miss. The most frequent fixed guess keeps 20. No forecast performance follows. |
| Dependence | Shared recordings, repeated rows, trial overlap, post hoc restriction or fitted split | Keep both logs paired. Their 4,230 matching integers count measurements. They do not give 4,230 independent transfers. |
| Comparisons | Mutual information, conditional mutual information, direct task loss, another decomposition or no decomposition | Check the direct table. Summaries have different inputs. No fitted model comparison was run. |
| Design | Fixed-model removal, retraining, failure costs, coverage or Bayesian design | None can be inferred from this pairing. Estimating a physical parameter by Fisher information would require a likelihood. |
| Analysis | Reference measure, scale, intersection order, limit or estimator | Keep the small-ball conditions and the counterexample together. No new estimator accuracy follows. |
| Computation | Parsed row, exact product, signed mean, rounded output or compiled execution | Check each transition separately. A printed formula does not verify a program. |
| Evidence | Selected title, proof declaration, solver input, local report or hosted response | Count in the specified unit. Failure at one step remains visible even when the next edition passes. |

## Visual inspection

The same twenty checks apply to the two guides, the figure collection
and the revised individual reports. For the plain text records only
structure, search, reading order, link targets and reproducibility apply.

- **Hierarchy, typography, grid, spacing and narrative order.**
  Inspect the question before the calculation and each caption beside
  its drawing. The first five results pages now give the definitions.
  Earlier trials split a page across a definition. They were rejected.
- **Motif source, consistency, restraint, palette and separation of
  decoration from data.** Keep the existing design. The guide headings,
  rule lines and print borders carry no measured value.
- **Redundant labels, grayscale, search, extraction order and print.**
  Read the labels and counts without using colour as a key. The robot
  counts are also in the prose. Text in a raster image cannot be found
  by searching the document. Use the linked original and the text.
  Compare the two extraction orders and the rendered page.
- **A4 geometry and fonts, link safety, reproducibility, separation of
  inputs from outputs and local dependencies.** Check the embedded
  fonts of the guides, the relative links and the actual image served
  by each button. The offline rendering step follows a package comparison.
  A moving branch link is for current reading. Retain the checked commit
  for verification.
- **Scale.** The review compared page images with the prior edition,
  including the shifted page numbers. It examined the results opening,
  the changed pages, the 33 foundations pages and the affected report
  pages. It enlarged the dense examples and inspected previews on light
  and dark backgrounds. This does not certify every device or every
  print process. Check the hosted display separately.

## A PDF can look correct after its source changes

The complete local print check on commit
[747e606f](https://github.com/sepahead/pid-rs/tree/747e606f4e3ec79d933b9b99bb3b660fb181808e)
failed. A zoom link is web content. The numerical report does not print
that link. But it records an identifier computed from its sources,
including the Markdown file. That identifier occurs twice at the end of
the PDF. The numerical report still contained the two old values.
The placement guide used the same convention. Rebuilding both reports
changed **only** the two copies of that identifier in each file.
We compared all other bytes, the text on every page, links and fonts.
The three-source audit rebuilt byte for byte. Preserve the earlier copies
at their original commit.

| Source-dependent report | Pages | SHA-256 after rebuilding |
|---|---:|---|
| [Numerical assurance](../../output/pdf/numerical-assurance.pdf) | 23 | `69ab2b5578d9cbdf15cd4bdbb713273000ccd2b942895105dfe52ad3322ed16a` |
| [Placement](../../output/pdf/pid-sensor-placement-and-galadriel-guide.pdf) | 49 | `14db81d73343f095dfe26eac77f889caa18a17ccee40d6204f86db4d529f55b8` |
| [Three-source audit](../../output/pdf/sxpid3-source-marginal-and-bounded-audit.pdf) | 24 | `a7bf165726c68fad3a3cd64c0a8a1703ac73e475b9abc217ce2e3a6f07b3cc86` |

**The next failure involved the test itself.** After rebuilding, control
26 of the [numerical report tests](../../scripts/check-numerical-assurance-pdf-self-test.sh)
tried to write two false identifiers. It assigned a private writer field
called `_ID`. With pypdf 7.4.2 that assignment left both saved identifiers
unchanged. The file passed the identifier comparison, so the test suite
stopped with an error. It had supplied no evidence that the reader would
accept a false identifier. The observed failed test remains a failure.
A useful minimal check is to clone the reviewed file, assign the old
field to two 16-byte zero strings, write it, reopen it and read the
original bytes of both identifiers. They still match the two source
values. The observed output digest in both Python modes was
`86f46c0117d163b5ee90056055443cbae4dfe51fe39b90272dd4a189ce8de018`.

The repair changes one bit in each identifier directly. It requires a
unique pair at the expected width. It reads the saved file back before
starting the production check. In ordinary and optimized Python,
two hexadecimal digits changed at byte offsets 749047 and 749082,
counting from zero. No other byte changed. Substituting an unchanged
file now fails before the reader is tested. With the altered file the
reader rejects the exact pair because the identifier differs from the
source value. The other mutations must preserve the identifiers. The
[stopped-prefix tests](../../scripts/check-stopped-prefix-probability-pdf-self-test.py)
also used the old field to preserve the identifiers. They now read the
saved values back instead. Both suites passed, with 48 checks for the
numerical report and 2 positive and 18 adverse checks for the stopped
prefix in each of its two modes. Earlier receipts apply to their earlier
versions. This evidence concerns the publication tests only.
