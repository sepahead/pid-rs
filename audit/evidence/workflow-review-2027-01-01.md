# Which checks can establish a calculation?

Sepehr Mahmoudian · 1 January 2027. Cite the revision containing
this review and [the software](../../CITATION.cff). The
[mathematical workflow](../../MATHEMATICAL_PROBLEM_SOLVING_WORKFLOW.md)
is a project procedure. Its worked examples distinguish a correct
answer on one input from a proof for all permitted inputs.

## What was at risk?

A researcher may want to use an information calculation to select a
controller. First check whether the calculation asks the intended
question. A program can find the best answer to the wrong question
with exact arithmetic. For example, a comparison on recorded teaching
steps does not measure what happens when the new decisions change
the next steps.

A *test oracle* is a reference for the expected answer. A *complete
separation oracle* in this project answers an existence question on
a stated domain. It must terminate. It must supply a valid example
if one exists and establish its absence otherwise. The
[reference review](workflow-reference-checks-2027-01-01.md) gives
an example of each. The [uses by rank](../research/result-map/DEPENDENCIES.md)
give the assumptions and limits of each answer. No complete search
over simulator programs, future records or proofs is claimed.

The starting revision was `4cc41ba448087d42b5a2aedee8f3096d5673a043`.
The files and the old outputs were available before this review.
The work is a retrospective challenge. It provides no independent
sample, human review or claim of scientific priority.

## Three checks of the calculation

1. **Identify the definition.** Compare the observed query and the
   events that match it with [Makkeh, Gutknecht and Wibral, equations
   1–3 and 6–8](https://arxiv.org/pdf/2002.03356v5). Their categorical
   definition of shared exclusions is one way to define partial
   information decomposition (PID). Check group inclusion against
   [Gutknecht, Wibral and Makkeh, equation 4.1 and Theorem 1](https://arxiv.org/pdf/2008.09535v2).
   A logical implication ranges over agreement patterns. A frequency
   may use only the patterns present in the observations.
2. **Challenge the translation.** Construct group names independently.
   Check the source order, pattern, target and multiplier at each
   term. The earlier helper admitted invalid names. Both lists gave
   the same 930 values on valid study inputs. A second check compared
   every permitted group on small tables. It found no change to the
   earlier values. A pair of deliberately changed terms can still
   give the right product. Check each term too.
3. **Check the use of the result.** For a change of decision, check
   the inputs available at the time, the rule, the tie and the
   error cost on each case. Try the simplest useful alternative.
   The [room study](../research/result-map/ROOM-FORECAST.md) permits
   an exact recount. Increasing every class count by the same amount
   preserves each most likely label but changes several probabilities.
   The motion readings changed 240 decisions compared with light
   alone. The gains and losses of 149 and five explain the net
   gain of 144. There were also 86 changes between two wrong answers.
   These conclusions use ordinary counts.

The [script instructions](../../scripts/README.md#reader-guide) specify
which checks read stored measurements and which reconstruct the finite
examples. A stronger reference check does not transport a proof
from a law to an estimator or from a mathematical procedure to Rust.

## What failed when the publication changed?

The 26 December [printing](mathematical-workflow-visual-receipt-2026-12-26.md)
had 91 pages. Its check was designed to reject extra spaces at the
end of a sentence. That check searched for a phrase that no longer
appeared in the new paragraph. In the first January test the
replacement left the input untouched. The reader accepted the
unchanged receipt. The surrounding test failed because it required
rejection. This was an inactive change in the test. It gives no
evidence that the reader accepted actual extra spaces.

The revised [test](../../scripts/check-mathematical-workflow-pdf-self-test.sh)
adds two spaces to the first observation paragraph. It checks the
paragraph structure, requires a difference from the original and
reads the changed file back. Each altered observation record now
keeps the original indentation. A whitespace change alone can no
longer disguise an inactive change of a value. The tests use exact
rejection reasons. The [checker](../../scripts/check-mathematical-workflow-pdf.sh)
also requires the new observation on unchanged pages, identifies
the sitting for each image, preserves the times of earlier sittings
and keeps superseded observations separate.

The [new printing](mathematical-workflow-visual-receipt-2027-01-01.md)
has 96 pages, 91 headings in the outline and 243 named destinations.
Each of two local builds produced the same PDF. An early revision
changed the vertical position of a table heading on page 34.
Another moved the start of section 3.7 on page 84. The existing
navigation check refused both layouts until the exact changes
had been examined and recorded. The positions of the other named
destinations did not change in those two steps. The [actual observations](mathematical-workflow-visual-review-2027-01-01/actual-views.json)
cover 192 page images and twelve high resolution views. Only
pages 4 and 7 kept the same normal images as in December.

The December receipt and its observations were checked through the
workflow and the publication record. They did not appear in the
separate list of files checked by the Lean toolchain freeze program.
The current list includes both the December and January files.
The historical replay inputs are unchanged. This check compares
bytes and provides no Lean execution evidence.

## Why use these checks?

Separate model critiques examined the logic, numerical controls,
publication, required proof steps and applications before comparison.
Several reviews of the uses ended early. The following record includes
their written concerns. They share the code, the sources and the
computing environment. They do not give independent experimental
confirmation. One direct question changed the interpretation of a
count. Does an entry establish the decision or only explain some of
its inputs? The sensor example G13 helps explain a distinction.
The study can still try all four input combinations without G13.
Conversely, using the five extra terms of E2 requires a proof of
which terms remain. A list of citations alone obscures this difference.

The review considered the following choices. Further changes to the
domain, input groups or costs require a new comparison.

| Route | What it can establish and what it costs |
|---|---|
| Keep the old examples | No extra work. They miss the invalid labels and shared assumptions. |
| Count decisions directly | Use one pass per fixed rule. This answers a question about the observed loss. Use it even when a decomposition is available. |
| Compare only final totals | Cheap. Two errors can cancel. Keep the totals and check individual terms. |
| Use a second formula with the same group parser | Tests the arithmetic but can accept the same wrong inputs. Check the names separately. |
| Compute a truth table | Enumerate every set of agreements. Practical with two or three inputs. Cost doubles for each extra input. |
| Search group inclusion directly | Supply a short reason for an implication or a pattern that refutes it. Check the reason without imposing an arbitrary preference among valid ones. |
| Check every small count table | Includes ties and repeated rows. The number of cases limits this to small alphabets and totals. |
| Replay a formal proof | Use for quantified implications. Check the actual statement and its assumptions. The proof does not read the recorded input by itself. |
| Alter one input, instruction or stated result | Detect specific acceptance errors. Check the altered bytes and require the intended failure. |
| Repeat a full simulation | Required to measure new feedback behaviour. Replaying a table does not supply it. |
| Use new observations | Needed to test generalisation. A different sample cannot check the arithmetic on the original records. |
| Check the delivered documents | Review the source, printed result and all routes from one to the other. A file can be intact and still contain a mistake. |

Use the cheap direct decision as a baseline. Use both the inclusion
proof and the table over every possible agreement pattern. Test the
arithmetic on the observations separately. Keep the earlier evidence
when a check changes. Report an incomplete procedure separately
from a negative answer to the scientific question.

### Questions used to challenge the result

Each row names five distinct checks. A question outside the stated
calculation remains open. The list records scope and cannot establish
correctness by its length.

| Subject | Five checks | Disposition |
|---|---|---|
| Definition | PID purpose, named functional, group membership, source order, target | The decomposition explains allocation. Count decisions directly. |
| Data | Alphabet, positive support, zero mass, empirical weight, denominator | Keep logical possibility separate from observed frequency. |
| Translation | Group limits, repeated label, subset order, overlap, missing case | Independently construct groups and enumerate all agreement patterns. |
| Logic | Implication direction, strict inequality, feasible premise, alternate witness, counterexample | Check both answers and accept any correct reason in the named format. |
| Arithmetic | Rational product, logarithm base, zero multiplier, exact cancellation, rounding | Compare unrounded terms and their domains. |
| Sampling | Trial unit, repeated time, shared starts, held-out exposure, selection | Use descriptive counts on the stated inputs. No sampling interval follows. |
| Decisions | Cost, ties, forecast, class coverage, failure action | Compare each outcome including changes between two wrong answers. |
| Alternatives | Mutual information, conditional mutual information, direct loss, fixed-rule removal, refitting | Compare only defined choices on the same information. Refitting answers a separate question. |
| Design | Other decompositions, Bayesian choice, Fisher information, explicit fault cost, uncertainty coverage | These require a different definition, model or loss. None can certify a group name. |
| Evidence | Source revision, reference shared with candidate, adverse change, proof boundary, printed agreement | Preserve old failures. Verify actual inputs and results as well as file identity. |

The arrowheads in earlier renderings of the diagrams on pages 10
and 12 met at a common point. The current drawings give each route
its own endpoint. They preserve the same dependencies. The
[visual record](mathematical-workflow-visual-receipt-2027-01-01.md)
distinguishes visual observations from checks made by programs.

The first local web check of this change stopped at the old preview
for the five sets of tests. A full comparison found two old previews,
entries 95 and 97 in the [image record](../../reading/rendered.tsv).
Two runs of the [recorded renderer](../../reading/reproduction.md#recreate-the-large-images)
gave identical files for all 123 drawings. The other 121 previews kept
their previous bytes. The two revised [large images and captions](../../reading/pictures-checks.md)
show five paths to C and three separate paths back to the open question.
Agreement with the same wrong answer can hide a failure. It need not
do so. Both images were inspected at 2,304 pixels across. The status
labels and arrowheads were visible against the opaque background.
