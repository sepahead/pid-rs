# Which applications changed a decision?

Sepehr Mahmoudian · 1 January 2027. Cite the exact commit and the
[software](../../../CITATION.cff). The [ten applications](../../../README.md#ten-applications-in-order-of-practical-importance)
rank uses. The [ten mathematical results](../../../README.md#ten-mathematical-results-and-the-decisions-they-support)
rank explanations. A result can contribute to several applications. A
decision can need several results. The [21 questions](applications.json)
are a reading list. They do not measure the number of independent studies.

For the mathematical premises and the tests of each decision, read
[what each application uses](DEPENDENCIES.md#what-supports-each-application).
The [machine-readable list](steps-for-applications.tsv) keeps uses and comparisons separate.

**How to use this list.** If the whole table survives, start by counting
errors on that table. If only a summary survives, first ask which tables
could have given that summary. If those tables require different actions,
a better explanation of the same summary cannot fix the problem. Keep another
field or accept that some answers are unknown.

<a name="what-came-from-the-method"></a>

## What did partial information decomposition contribute?

[Williams and Beer](https://arxiv.org/abs/1004.2515v1) gave a framework for
sharing out the mutual information between inputs and a target. The target
is the quantity to explain. Two inputs can share information. Each can
also give some information of its own. The remaining part, called synergy,
belongs to their joint use. The framework needs a definition of sharing
to give these parts numbers. The [opening example](../../../README.md#what-did-pid-contribute)
uses a room with two sensors.

## What did Makkeh, Gutknecht and Wibral contribute?

For finite labels, [Makkeh, Gutknecht and Wibral (MGW), equations
6–8, 13 and 15](https://arxiv.org/abs/2002.03356v5) define the following
method of partial information decomposition (PID). At a given observation,
a group matches if all of its inputs match. Pool rows that match at least
one group. Count a row once even when several groups match. Compare the probability this pool assigns to the observed target
with its frequency in the whole table. The natural logarithm of their
ratio gives the local shared information in nats. Its mean gives the
improvement in average log loss over that constant forecast on this law.
A log loss is minus the natural logarithm of the probability of the answer.
A lower value is better.

The shared term compares probabilities under one law. A forecast fitted
on earlier rows can give a different probability. The law also gives
another quantity. The surprise of a match is minus the logarithm of its
probability. The informative part uses this surprise on all rows, with
no target required. The misinformative part uses only the rows with the
observed target. Their difference gives the signed term above.

## What did pid-rs add?

The [ten ranked applications](../../../README.md#ten-applications-in-order-of-practical-importance)
and eleven further examples name each contribution. See the [questions and checks](../../evidence/application-contributions-2027-01-01.md).
The [register](applications.json) gives the same three answers for each
question under `answers`. The [recount](attribution.py) checks numerical
examples for the first ten. A [second calculation](../../evidence/workflow-reference-checks-2027-01-01.md)
checks every group name and 930 exact products. Both calculations
use the same tables. The corrected group check changed no value.
The continuous functional and estimator have
[separate assumptions](../../../reading/methods.md).

The MGW calculation alone can settle a question about a probability forecast.
It does not tell a reader when to act, which recorded fields could be wrong,
or how the action changes the next input. Each link below identifies the
extra reasoning, the plain comparison and what the evidence leaves open.
Letters and numbers identify [statements](SCOPE.md). “New” here records
work in this project. A dated calculation cannot establish priority over
all previous work.

## What determined the order?

The review started with 18 questions in the earlier selection at
`ffb2168bca9fc6683349d9621639403dee51800f`. The new list adds three.
They concern a requested acceleration, a rule trained on neural spikes
and a translation of robot labels. The list retains the original questions,
including negative results. The evidence was available before ranking.
The order is a retrospective judgement. It does not estimate an effect
across fields. The [old selection](RANKING.md) explains the separate
mathematical choices.

1. **Recover a command.** The [change to a working reader](../wrist-command/RESULTS.md)
   comes first. If one group in an exported row can be wrong, list all
   possible original rows. Accept a request only when they give one
   answer. [J6](SCOPE.md#j6) explains how two different answers can
   produce one report. [J7](SCOPE.md#j7) gives the least number of labels
   for the stated 186 inputs. [J8](SCOPE.md#j8) covers the decision to
   refuse. A different encoding fits in five bits. Keeping the last five
   bits fails. With no added label, compare 1,062, 749 and 728 refusals on
   the same 2,520 attempted substitutions per release. Of these, 1,073
   changed values and 369 changed requests. There were 120 distinct
   reports. The full test corrected 21 wrong requests that the count
   test refused. A further restriction to the recorded histories and
   preceding steps left 564 refusals. Direct enumeration suffices. Use the
   intact recordings when possible. The simulator logs showed no such
   substitution. There is no estimate of the field failure rate.

   **Which fields are worth saving?** In a [second experiment](../wrist-command/FEEDBACK.md)
   the commands reach two simulated worlds. The question concerns which
   of two feedback links were on. With the input known, a reader using one fixed side
   misses 12 or 14 of 40 cases. A reader using both misses ten. Of 1,024
   tables that select one side from the input, 128 also miss ten.
   Recording the two switches directly would remove the uncertainty.
   [G8](SCOPE.md#g8) explains why the shared-exclusions contribution for
   information available only together is zero in every case. The more
   informative side depends on the input. Counting also gives that result.
   Of five command fields, two suffice for the final distinction.
   A third avoids six delays. These are results on the tested histories.
   Neither a learned world model nor a change to the protocol was required.
2. **Choose a readout.** A readout turns spike counts into a command.
   [Testing each rule in control](../spiking-readout/RESULTS.md) gave a
   practical reason to change the test for selecting a rule. The
   [G2](SCOPE.md#g2) bound and counting imitation errors selected the
   same rule here. Maximising mutual information also gave that rule.
   [G14](SCOPE.md#g14) gives a case where they disagree.
   With gaps, the rule that imitated better on the same recorded inputs
   tracked position less well when it drove the simulation. A sign rule
   did better on position. [G15](SCOPE.md#g15) shows why the prices and
   the choice of average matter. The simulation tests the controller.
   The proof alone cannot do so.
3. **Choose a storage format.** In [the fish study](../recorded-imaging/README.md#one-larval-zebrafish)
   27/58 rounds to zero and 104/201 to one at whole precision. Both round
   to one half at tenths. A lookup can no longer separate them. Across 64
   comparisons whole precision alone worked in 51, tenths alone in three,
   both in four and neither in six. One animal supplied all the windows.
   [G13](SCOPE.md#g13) motivates testing the stored value. It does not
   predict those frequencies. Transmit the action bit if the costs and
   action never change.
4. **Allow an unknown error.** On [office rows with imposed faults](../fault-tolerant-shared-exclusions/EXPOSITION.md),
   [J2](SCOPE.md#j2) gives the possible originals under a limit on
   the number of fields that can change. Matching rows enter once each.
   Counting differences gives the same set. A particular fault mechanism
   can exclude some of those originals or give them different weights. The
   reader knew how many fields were selected, even if a selected value
   stayed unchanged. Gains in 39 of 40 comparisons with simple rules
   coexist with losses in nine of 16 comparisons against rules that use
   more of the failure mechanism. All four worst cases favoured the
   constant forecast. These comparisons reuse rows. The win counts use
   the complete average. The published block intervals use the earlier
   20 draws per row.
5. **Check a spike delivery.** A [four-thread exchange](../partition-agreement/README.md)
   left 250 distinct trains from 1,000 different inputs. Giving each
   received name one original name can recover at most 250. Totals alone
   hide the scale of the loss. G2 adds a bound on disagreement for
   activity bits. G2 uses only informative terms, as in ranks 2 and 6.
   Counting groups is stronger for the whole trains here.
   The result concerns the tested run.
6. **Translate robot labels.** A [robot transfer](../partition-agreement/robot/RESULTS.md)
   has both an event label and a location label. On the 47 retained
   transfers a one-to-one translation missed 16. Letting several event
   labels give one location reduced this to 11. G2 limits the first
   number to 21 using means alone. The table gives the exact answer.
   Two identical records stay in the data. Neither rule was tested on
   new transfers.
7. **Resolve a tiny displayed value.** The [sign identity](SCOPE.md#c11)
   and [small-width ratios](SCOPE.md#a14) check the reported signs.
   The [interval proof](../component-bounds/README.md) supplies a
   second check. The separate [file proof](SCOPE.md#c5) starts with
   encoded counts. The room comparison starts with tables.
   All four residues were exact zeros. Only one was a signed mean.
   The other three were components of atoms. The fourteen tables consist of two
   office tables and twelve room tables. They overlap. All four residues
   came from the room. Certifying a sign and estimating the size of a
   component to a specified tolerance are different tasks.
8. **Store a stimulus detail.** In the [neuron simulation](../dendritic-stimulus-resolution/README.md)
   [Kay, Schulz and Phillips](https://doi.org/10.3390/e24081021) had already
   applied five two-input methods to the simulation. The project tested
   an extra comparison bit at three resolutions. At width 100 the best
   action on the whole table of 651 settings still got 486 right.
   Log loss improved in the two tests that left out entire input levels
   while the number correct fell with ties called low. At width 50 both
   log losses rose. [E2](SCOPE.md#e2) explains a cancellation. A comparison of scores
   already tests prediction. The settings describe one model.
9. **Add a reading.** In the [office](../../../README.md#occupancy-in-an-office) carbon dioxide added
   to light improved an earlier log loss and worsened a later one. Four
   extra correct calls later required the tie rule. [G3](SCOPE.md#g3) separates information
   from the error in a fitted forecast. A later period in the same building
   gives no general purchase rule. The office rule added one count per
   outcome. The separate [room calculation](ROOM-FORECAST.md) added
   half a count. Using one in the room would change all three mean
   log losses while preserving every predicted class.
10. **Store fewer values.** The [change of coding](../source-coupling-compression/EXPOSITION.md) can
    change the terms in the explanation. The project found a lower mean
    log loss in the office and a higher one in the room after refitting.
    In the office even the lower overall loss hid a higher loss on occupied
    rows. Counting by outcome reveals that cost. [F7](SCOPE.md#f7) concerns the change
    of the terms. On the office test days a simpler bound gave the same
    limit of 0.291415 nats. The actual change was 0.582280 nats. Keeping
    both original pairs cost only three more bytes than merging the
    mixed pairs in the tested format. A bound on changes in the atoms
    gives no guarantee for a fitted predictor.

## What the shorter list would hide

Read the [eleven other questions](../../../README.md#other-recorded-data-and-simulations).
One advantage may disappear when the target, costs, encoding, acquisition
or the information supplied to the comparator changes.

- **Brain recordings and images.** The [paired recordings](../recorded-imaging/README.md)
  test forecasts in five people. In the main task the full pair beat
  both single measurements in just one person with electrical and magnetic
  readings and in none with functional magnetic resonance imaging.
  [Rank labels in images from the same scan](../recorded-imaging/quantitative/README.md)
  can translate well. In [a change of acquisition](../recorded-imaging/quantitative/transfer/README.md)
  the error rose above half on the covered positions. The two people
  who supplied the scans limit generalization. A later calculation from entropies
  was tighter than G2 in all 150 original tables. These measurements do
  not justify a change of scanner or clinical procedure.
- **Other classifications.** On the [fish windows](../recorded-imaging/README.md#one-larval-zebrafish)
  better probabilities accompanied four more errors. In the
  [robot force trials](../robot-wrist-slope-signs/EXPOSITION.md)
  three tasks gained correct classifications and two tied. Exact
  probability changes need not move a decision boundary.
- **Sample size.** In [the repeated-row example](../sensor-decisions/README.md#can-30000-observations-settle-the-sign)
  two sampling plans leave identical counts and give different guarantees.
  The data cannot supply a missing independence assumption. D6 and D7
  address different steps in that calculation.
- **Sensor choice.** In a [symmetric example](../symmetric-response/README.md)
  equal costs leave the better single input tied with the pair.
  [Greedy purchase](../../../PID_SENSOR_PLACEMENT_AND_GALADRIEL_GUIDE.md#42-when-can-greedy-selection-miss-the-best-sensors)
  can miss the best triple. In the [audio comparison](../../../PID_SENSOR_PLACEMENT_AND_GALADRIEL_GUIDE.md)
  a gain for one target disappeared for another. These are three
  different decisions. Direct loss calculations suffice.
- **Failure and pooling.** A [third copy](../sensor-decisions/README.md#which-third-sensor-can-resolve-an-error)
  repairs one replacement even though it adds no clean information.
  [Parity](SCOPE.md#g10) with two or three inputs gives opposite signs
  for a specified pooled forecast. [A camera and sound example](../embodied-sensor-utility/OVERVIEW.md)
  needs just the information values for the received subsets when delivery
  is independent of the full data. An observation-dependent loss of a
  reading can invalidate this shortcut.

## Which checks support the two new studies?

| Study | Named statements checked in Lean | Pairs of example tests | Main questions per solver |
|---|---:|---:|---:|
| [Command](../wrist-command/REPLAY.md) | 17 + 7 | 15 + 7 | 17 + 9 + 7 |
| [Readout](../spiking-readout/REPLAY.md) | 6 + 4 + 11 | 8 + 7 + 11 | 19 + 19 + 25 |
| [Additional steps](decisions/REPLAY.md) | 14 | 17 | 15 |
| Across these checks | 59 | 65 | 111 |

Lean checks precise mathematical statements. Each example pair has an
accepted use and a change that must fail for the specified reason. Z3
and cvc5 are two solvers for logical formulas. Each ran the same 111
main questions. The nine graph decisions in the first row include
deliberate mergers of conflicting labels. Separate changed runs of the
other problems test the checkers. These numbers do not add to the
[103 selected statements](README.md#how-to-count-the-results).
No count measures the fraction of all possible mistakes excluded.
Read the exact hypotheses before using any conclusion.

The [two-world calculation](../wrist-command/REPLAY.md#repeat-the-two-world-comparison)
uses G8 and J6 and the original definition of categorical shared
exclusions. It adds finite tests on simulated records. The
[room calculation](ROOM.md) uses sixteen constructed cases. Neither adds
a formal declaration to these totals. There is no new sampling guarantee
for the switch comparisons or the room decisions.

The five entries below group several checks by the question they answer.

- [G14](SCOPE.md#g14) is a counterexample to treating a smaller bound as
  a better classifier. Direct errors, a bound on errors and variation of
  information are different criteria. [G15](SCOPE.md#g15) holds the three
  rules fixed and changes how to price their errors. Their total costs
  are 9,812, 9,832 and 9,828. Equal weighting of the three condition
  means gives 96,232, 97,694 and 95,628 after multiplying by 97,200.
  The first rule wins the first comparison and the third wins the
  second. Those are two distinct reversals. Neither is a theorem about
  future controllers.
- [J6](SCOPE.md#j6) was already in the
  [earlier guide](https://github.com/sepahead/pid-rs/blob/ffb2168bca9fc6683349d9621639403dee51800f/reading/decisions.md#when-can-the-target-survive-a-false-reading).
  The selection and the formal checks are new. J1 identifies all possible
  inputs for one report. J6 tests whether two different answers could
  give the same report. Compare every pair of allowed faults, including
  a pair of the same kind. If two inputs agree on all fields that must
  survive both faults, one can fill the other fields to give one common
  report. This uses arbitrary filling. A restricted pattern of replacements
  needs a new check.
- [J7](SCOPE.md#j7) uses the possible inputs of one controller. The
  minimum of 31 labels on 186 inputs differs from the wider example
  with 561 inputs. On the latter, a writer that sees only the command
  needs 52 labels. Access to both inputs lowers this to 51. The new
  [supplement](decisions/REPLAY.md) tests the lower and upper arguments
  for the restricted case. [J8](SCOPE.md#j8) tests which individual
  reports admit one answer without any extra bits. Having the true
  answer on a list is weaker than being able to recover it. The list
  can contain other answers.

The register classifies J6 as a theorem about all models with the stated freedom
to fill missing fields. It uses propositions for the four narrower
results, including the sharp minimum in J7. Calling that minimum a
theorem instead would change the table of names without changing the
proof. These five additions to the map have different subjects. They
are not five claims of historical priority.

<a name="how-we-challenged-the-selection"></a>

## Which alternatives did the review consider?

Two separate advisory reviews examined the five additions. Both kept
them. One considered the sharp J7 result a possible theorem. The
classification above uses the specificity of its model. A separate pair
of reviews of the applications agreed on the first two choices. One
ranked the fish storage result third and the other preferred the fault
study. Storage ranks first of those two because its practical failure
needs no assumed fault frequency. One reviewer favoured the sampling
and greedy-selection examples and the other favoured the imaging case.
The shorter list keeps the recording studies with a direct coding or
forecast comparison and a concrete effect of the project calculation.
The other examples remain above, including the case where an earlier
bound was stronger. These reviews used artificial intelligence assistants
and shared the supplied evidence. Each pair wrote its critiques before
seeing the other conclusions. There was no independent data collection,
human review or concealed test of the ranking.

**Alternatives.** Keeping the previous five places costs no review but
omits the new decisions. Time order favours the newest test. Ordering
by the number of declarations favours small proof steps. Ranking by
sample size rewards repeated measurements. Ordering by an unscaled
gain compares incompatible costs. Taking only positive results hides
the failed learner. A list of only formal results cannot show a
controller acting. A list of only deployments would lose the exact
counterexamples. Ordering by the apparent need for PID can hide a
simpler count. An unranked catalogue retains breadth but gives little
guidance about where to start. The guide keeps that catalogue with a shorter
decision list. Matched trials of actual decisions, new counterexamples
or evidence that a simpler rule answers the same question can change
this order.

Use these checks for every row. The [command](../wrist-command/REVIEW.md)
and [readout](../spiking-readout/REVIEW.md) reviews record the detailed
tests, routes, errors and remaining dependencies. This list names
questions asked in the review. Counting questions supplies no evidence.

| Check | Five questions and the limit they impose |
|---|---|
| Object | Purpose of PID, named definition, source grouping, target, units. Use only a result for that object. |
| Domain | Input alphabet, observed support, zero counts, ties, equalities. Keep refusals and exact zeros. |
| Decisions | Admissible inputs, action set, timing, costs, fallback. No extra field for one comparator without disclosure. |
| Baselines | Direct count, constant action, mutual information, conditional mutual information, another PID. Distinguish a missing summary from missing data. |
| Design | Fixed model removal, refitting, failure cost, coverage, design by prior risk or Fisher information. A shorter decision rule needs its own test. |
| Statistics | Sampling unit, dependence, overlapping windows, selection, repeated testing. Do not infer population rates. |
| Computation | Input revision, reference calculation, rounding, overflow, resource failure. A stopped check earns no credit. |
| Proof | Quantifiers, missing cases, consistency of premises, exact statement checked, deliberately wrong version. Reject failure for the wrong reason. |
| Interpretation | Estimation, prediction, mechanism, physical identifiability, transfer. Separate simulation from observation. |
| Publication | Source location, figures, print, executable examples, earlier failures. Retain the version and limits of each claim. |

<a name="which-errors-did-we-find"></a>

## Which errors did the review find?

**A wrong claim could pass a link check.** At
`51b6029b5db0611a3a50f72113d496141ba24ceb` the reader check linked
each question with a statement. Replacing rank 1 by 7, exchanging
the first two rows and changing 39 wins in 40 comparisons to 40 in 40
all passed separately. Deleting a row failed. Both Python modes gave
these results. The list of required files could also miss a nested
results page. The [new reader](../../../scripts/check-reader-guide.py)
checks the full ordered rows, the questions, their destinations, the
statement links and the nested results. All three changes now fail.
An altered number and an altered reference could agree. Check the
calculation itself when changing either file.

**A proof can outlive a programming mistake.** An early program read a list
twice. An iterator that supplied the same rows only once changed a refusal
to a command. A separate sweep failed to exercise the final answer. See
[the original wrong answer, tests and repairs](../wrist-command/REVIEW.md).
The [spike study](../spiking-readout/REVIEW.md) also records earlier
mistakes, including a cost comparison. The input errors and negative
runs remain evidence about those versions.

**Two checks of earlier mathematics needed work.** A program treated
a zero change of probability as a strict improvement or deterioration
in a balanced cell. A second check did not test all possible changes
of slope of the cost. The [correction](../sensor-decisions/EXTENSION.md#equal-counts-and-price-changes)
adds the equality cases, all changes of the best action and all
intersections of competing cutoffs. The examples already published
still give the same numbers. The [sign and precision comparison](../component-bounds/README.md)
now gives the correct origin of the fourteen tables.

## How to check what a reader sees

Use the [reproduction commands](../../../reading/reproduction.md) and
the [guide checks](../../../scripts/README.md#reader-guide). The
[previous review](../../evidence/web-and-print-2026-12-27.md)
covers the 245-page edition. The present results guide has 330 pages.
Pages 246–268 explain the recovery calculation. Pages 269–305 explain
the control test. Pages 306–325 trace the feedback links. Pages 326–330
compare the two probabilities in the room example. See the [later review](../../evidence/feedback-and-room-2026-12-29.md).
The [foundations guide](../../../MATHEMATICAL_FOUNDATIONS_2026_11.md)
retains its own 33 pages. Compare the [registered inputs](../../formal/latex/mathematical-results-guide-current/edition.json)
and printed pages after rebuilding. The visible revision dates differ
from the fixed times used for reproducible rendering.

| Publication check | Inspection and limit |
|---|---|
| Hierarchy, typography, grid, spacing and narrative | Compare each new page with its question and next calculation. Inspect the result pages 1, 167, 184, 201–202, 207, 209, 228–230, 236–237 and 246–305 and foundations pages 1 and 7. Check the 10 new diagrams in place. |
| Motif origin, coherence, restraint, palette and patterns | Preserve the common document design. Bar lengths and numbers carry the evidence. The revised heading on page 202 now names both data sources. |
| Color redundancy, grayscale, search, print and fonts | Read the numbers and labels without using color to identify the winner. Compare text extraction, the page size and embedded fonts to the rendering. Two tested versions of Poppler gave the known extraction differences on pages 51, 123 and 175. No other page differed between those readers. |
| Link safety, reproducible output, source separation, portable inputs and scale | Check the source links, full-size destinations, generated drawings, ordinary page views and enlarged details. Compare the two renders of the opaque web images. Use the same image on light and dark backgrounds. A local check cannot establish a hosted service's current display. |

[Read the results guide](../../../MATHEMATICAL_RESULTS_GUIDE_CURRENT.md)
· [Find the executable evidence](../wrist-command/REPLAY.md)
· [Repeat the controller study](../spiking-readout/REPLAY.md)
· [Repeat the supplementary proof checks](decisions/REPLAY.md)
