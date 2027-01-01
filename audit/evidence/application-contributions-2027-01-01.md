# Which contribution changed the answer?

1 January 2027, Sepehr Mahmoudian. This is a retrospective reading of
the 21 [applications](../research/result-map/APPLICATIONS.md), at
revision `7f698533fe66ae8cdc8f44bd8db9a2e0f2ad168c`. The opening table
ranks ten. The rank, the study design and the outcomes were known.
Earlier numerical work and records keep their own revisions.
No new model or experiment enters the comparison.

## What to check before editing the reader guide

For each question, identify three different contributions.

1. State the question about shared, unique or joint information.
   Partial information decomposition (PID) supplies the framework.
   It leaves a choice of how to measure the parts.
2. Identify exactly which definition or intermediate quantity the
   study uses. Use the categorical shared exclusions of
   [Makkeh, Gutknecht and Wibral](https://arxiv.org/pdf/2002.03356v5)
   for the relevant terms here. A group matches if every reading
   in it matches the observation. The shared event is a union of
   these matches. Every matching row enters once. Preserve three
   distinct uses of this definition. The event can supply the rows
   for a new forecast. The surprise of a match can be used without a
   target. A signed contribution uses differences between two parts,
   one of which conditions on a target value. Check the actual use
   in each case.
3. Identify the proof, comparison, statistical design or software
   from pid-rs. A proof can justify a limit with only summary data.
   It need not improve the decision with a full table. Report a tie,
   a worse result or an adequate simpler rule where applicable.
   Credit the source of the model, recording and prior result.

Keep the [review of the 21 uses](../research/result-map/APPLICATIONS.md)
and [mathematical workflow](../../MATHEMATICAL_PROBLEM_SOLVING_WORKFLOW.md).
The source, plan and earlier results were visible to the reviewers.
Three separate written reviews covered applications 1 to 5, applications
6 to 10 and the attribution across all ten. They share public evidence
and model family. This is an advisory review. It gives no independent
sample, custody guarantee or human sign-off.

| Approach | Decision and reason for changing it |
|---|---|
| Retain one credit per row | The reader can mistake a project rule for a published definition. |
| Credit everything to PID | Reject. Counting alone answers several decisions. |
| Credit everything to the library | Reject. The authors of the definition and the data providers have different roles. |
| Credit the whole Wibral research programme | Reject. Continuous estimates have separate inputs and assumptions. |
| Compute a full decomposition for every comparison | Reject. The actual forecasts and some bounds need just one intermediate quantity. |
| Report only direct errors | Use for a decision on known data. This omits what follows with only a summary. |
| Use five columns | Keep the three separate questions visible. Limit the width for a small screen. |
| Put the differences only in a separate report | Reject. A short answer belongs next to the outcome. |
| Give the three answers within each row | Select. Test the order, labels and text after rendering. Retain the worked examples. |
| Give every question one theorem number | Reject. Some require several arguments and some rely on simpler calculations. |
| Change the ranking | Reconsider if new comparative evidence changes a decision. No new outcome is assumed here. |
| Recheck both the cited result and the numerical example | Select. Reject any stronger reading than the proof, data and allowed comparison support. |

Use the [application checks](../research/result-map/APPLICATIONS.md)
for coverage and their stated limits. Challenge a changed label,
a missing part, a change in the comparator, the wrong target, a
reversed sign, inappropriate independence and a lost limitation.
Read numbers back from the same study inputs. Check the intact and
altered reader guide in ordinary and optimised Python. An unchanged
digest by itself would miss a wrong attribution in the original.

## Results of the review

**AC1. The source of a number matters.** The previous table assigned
one role to each example. A matching event, a signed part and a
predictor based on counts from earlier data can all produce different
answers. The new [reader guide](../../README.md#what-did-pid-contribute)
separates them for each decision. No outcome changed.

**Definition.** [Nonnegative decomposition of multivariate information,
Williams and Beer](https://arxiv.org/abs/1004.2515v1) supplies the framework.
[Introducing a differentiable measure of pointwise shared information,
Makkeh, Gutknecht and Wibral (MGW)](https://arxiv.org/pdf/2002.03356v5)
supplies the categorical match and the local parts used here. Equations
6 to 8, 13 and 15 and the subtraction on the order of groups distinguish
those operations. [Varley and colleagues](https://doi.org/10.1073/pnas.2300888120)
also use the shared event to decompose entropy. Taking such a match or
its surprise is earlier work. A claim about the project needs the
additional calculation in the third answer. The [method catalog](../../METHODS.md)
also distinguishes a published definition from an estimator or software
interface. No result here uses a continuous density estimate.

**One check by hand.** In the [room illustration](../research/result-map/ROOM.md)
each of sixteen cases has the same weight. Six match the light.
Eleven match the quiet motion sensor. Three match both. The union
contains fourteen. Of the six occupied cases, five match the light, two
match the motion sensor and two match both. So five occupied cases
remain in the union. For an occupied observation the assigned probability
falls from six in sixteen to five in fourteen. Its log ratio is negative.
Using the exact pair instead gives two in three. The definition of
the union settles neither the cost of a miss nor a choice to activate
ventilation. This is a constructed comparison.

**AC2. A fixed side and a choice by input are different restrictions.**
The earlier opening suggested a need for both histories.
Its own later caption gave a counterexample to this reading of the
tested decision. With the input known, a table can select a side before
recording. The best table matches both histories on the final error
count. The [full history study](../research/wrist-command/FEEDBACK.md)
already gave the table. The correction concerns the summary, including
the assumed information available to the reader. A known input does
not by itself distinguish the four link settings. Keeping two trusted
bits for the settings does. The result on zero synergy is unchanged.

**AC3. Counting possible explanations depends on the fault model.**
The [command test](../research/wrist-command/RESULTS.md) and
[office test](../research/fault-tolerant-shared-exclusions/EXPOSITION.md)
each need two different sets. Arbitrary replacement on a group can
permit more explanations than copying a preceding step on ten known
trajectories. A rule that admits at most one level change includes the
unchanged report. A channel that always replaces one level by a
different level excludes it. A match gives no probability of a fault.
The old short descriptions could obscure these differences. The
experiments used their own stated mechanisms. The numerical results
stand. Neither test reports naturally occurring faults.

**AC4. Previous work and performance.** The
[stimulus study](../research/dendritic-stimulus-resolution/README.md)
uses the model of [Shai and colleagues](https://doi.org/10.1371/journal.pcbi.1004090).
[Kay, Schulz and Phillips](https://doi.org/10.3390/e24081021) already
applied two-input decompositions to the responses. The project asked
what happens after storing input ranges and one comparison bit.
Similarly, the [spike transmission study](../research/partition-agreement/README.md)
started with a known pattern of copies. Counting distinct sequences
already detected that pattern. The project bounds disagreement after
the best change of names. For whole sequences at four threads, the general upper limit is
100%. The distinct count gives the stronger answer here. For one bit per cell per
millisecond it improved on the stated bound from conditional entropies.
These comparisons do not establish priority, reliable spike delivery
or an improvement in the simulator.

## How to repeat the numerical comparisons

**Later check of the labels.** The [separate group review](workflow-reference-checks-2027-01-01.md)
gives the first failure at `4cc41ba44808`, both controls and the new
test results. The earlier helper could accept an invalid group. The
calculation used valid groups on all 18 tables. The check now
constructs the complete list before reading the offered labels.
All 930 products agree. The earlier comparisons below retain their
original scope.

Run from the root of the same revision. The calculation uses the Python
standard library. Run the positive cases with the adverse inputs in
each mode. Use the [study instructions](../research/result-map/APPLICATIONS.md)
to repeat the experiments or proofs separately.

```sh
python3 -I -S -B audit/research/result-map/attribution.py --self-test
python3 -O -I -S -B audit/research/result-map/attribution.py --self-test
python3 -I -S -B audit/research/result-map/attribution.py --products
python3 -O -I -S -B audit/research/result-map/attribution.py --products
```

The [calculation](../research/result-map/attribution.py) lists the sixteen
paths and their SHA-256 digests in `PINNED`. Paths are relative to
`audit/research`. These file identities support a repeat on the same
inputs. They do not establish that the instruments or simulators were
correct. The [register](../research/result-map/applications.json) gives
the 21 questions in `table_order`. For each question, `answers` gives the
text for `PID`, `MGW` and `pid-rs`. The short category in `contribution`
remains available to earlier readers. `applications` lists the statement
codes, `links` locates them and `decisions` locates the study and table.
Use [the scope of each statement](../research/result-map/SCOPE.md) to
interpret its checks.

The following results come from reanalysis of archived inputs. Versions
3.10 and 3.11 refer to the Neural Simulation Tool (NEST). Identical
results at two versions do not give independent samples. Log losses
and information values below use natural logarithms and nats. A limit
on errors is an upper bound after one-to-one pairing unless specified
otherwise.

| Case and input | Calculation repeated | Limit of that calculation |
|---|---|---|
| 1. Command, both versions | Check 186 pairs. Test the five-bit code on 3,255 conflicts. Keeping the last five bits leaves 48. A rank modulo 31 leaves none. Test 2,520 substitutions on the ten long runs per version. Of these, 1,073 change values and 369 change requests. They give 120 distinct reports. Refusals fall from 1,062 to 749 to 728. Each of the 21 additional answers corrects a wrong request. Restricting the possible histories gives 564 refusals. Applying only the final limit changes 256 requests in 640 steps. | The original rows are the reference. The data do not establish which fault model holds outside these tests. |
| 1. Feedback, both versions | For each of ten inputs, group four settings by the 64 successive history lengths. Check zero local synergy by exact products. At the end, sum the forced errors for each side and for both. The counts are 12, 14 and 10. Of 1,024 tables choosing one side by input, 128 attain ten. | A forced answer gives one setting per history. Refusal and time to first distinction have different costs. |
| 2. Steering | Use the saved training table and action differences. The selected rule has 536 errors and a limit of 1,371. Check distinct training and evaluation starts. With gaps, two rules and a lookup make 552, 580 and 530 errors in 3,240 cases. On separate flights the first two rules give position scores of 2.561 and 2.472 metres. A sign rule gives 2.257. | The position averages use saved distances per start on separate flights. The check does not repeat the search or the flights. |
| 3. Fish | Count exact and either matches in each training table. Add one count per outcome. Round the pooled fractions directly at each precision, breaking ties to even. Require a single action for each code. Whole numbers alone work in 51 cases, tenths alone in 3, both in 4 and neither in 6. | A test on four possible inputs per table is a storage test. It gives no future error rate. |
| 4. Faults | Read the saved averages over all choices. Compare mean loss with five simple and two mechanism-based forecasts under each of eight conditions. There are 39 wins in 40 and nine losses in 16, respectively. | Reuses the saved averages. Intervals with blocks of 720 rows belong to the earlier 20 draws per row. |
| 5. Spike delivery | Check the 64 run identifiers and all activity tables. The informative bound from G2 is tighter in 48 comparisons with errors. Four-thread averages give 8.20% errors and 70.23% misses among active intervals. | Eight starting values occur under both connection modes. The local recorder is the reference. The test reuses the event summaries. |
| 6. Robot | Try the 120 ways to assign distinct event rows to four positions. Check both row and column maxima separately. Errors are 16 for pairing, 11 for position, 16 for event. Check the limits of 21 and 37 with integer products. | The rule is chosen and scored on the same 47 transfers. |
| 7. Exact signs | Use 14 count tables. Of 252 signed means, 89 are positive, 15 negative and 148 zero. Read the stored decimal strings too. The four tiny residues are one informative part, two misinformative parts and one signed mean. All four exact answers are zero. | The calculation starts from stored counts. It does not derive them from raw sensor files. |
| 8. Stimulus | Read the 651 settings. Recompute the signed terms at width 100. The one-bit term is −0.059624 and all five sum to +0.011554. Fit after excluding each entire input level in turn. Recompute all twelve loss and decision totals. | These are settings on a published grid, with common model assumptions. |
| 9. Occupancy | From the office counts, the two extra terms on the later file are −0.178691 and +0.180249. Check both tie rules and the fitted losses. From room counts, verify 149 new correct answers, five new errors and no later row with one person. | Two different targets, recordings and training rules. Adjacent times can be dependent. |
| 10. Storage | Recode the training and test rows separately. Refit and check overall losses and loss when occupied. Test seven subset changes and all six nested orders. F7 and the simpler bound both give 0.291415 here. The sum of absolute changes is 0.582280. Read the byte totals and check header plus payload. | The three-byte difference uses these stored formats. No new encoder or timing test ran. |

**How the arithmetic works.** For a count table, the calculation forms
each family of groups in which no group contains another. For an
observation it finds the rows that agree on all fields of at least one
group. Count matches first among all rows. Then count among rows with
the observed target. Each negative log probability is the logarithm of
a ratio of integer counts. Multiplying by the number of occurrences of
an observation amounts to raising the ratio to that integer power.
Subtraction of lower terms becomes division. An atom product equal to
one gives a zero mean. This works because the natural logarithm is
strictly increasing and the total count is positive.

The program collects integer powers before forming large fractions.
In development, direct multiplication using rational numbers gave
the same products for 930 quantities across eighteen two-input and
three-input tables. This is a second calculation on the same inputs.
Both use the same order of the groups. The separate `--products` route checks the cumulative quantities
before subtraction. It lists every pattern of equal and unequal inputs,
including those that the data do not contain. If the patterns of one
rule include those of a second, every match of the second is a match of
the first. This gives another way to order the rules. Compute the
cumulative products directly from rows. Compare each with the product
of its constituent atoms. The two calculations agreed for all 930
products for components and signed values in both modes of Python 3.13.7.

In the control, two equally likely observations have the same two
input labels as their target, either all zero or all one. The informative
product for the shared atom is four. The product for the atom unique to
the first input is one. Replace both by two and adjust both signed
products to follow. Their total product remains four. Both components
still have nonnegative logarithms. Checking the shared match alone
exposes the change. The control failed at the intended comparison in
both modes. Only the integer comparisons give exact signs. Logarithms in printed scores and the position averages
are floating-point checks. The code checks the stated rounding or
tolerance. No error interval for a future measurement follows.

**What else was checked?** The remaining eleven rows retain the source
studies and the [earlier review](../research/result-map/APPLICATIONS.md#what-the-shorter-list-would-hide).
They include the [negative result for rank labels in brain images](../research/recorded-imaging/quantitative/transfer/README.md).
The small error within one acquisition concerns two products of the
same underlying observations. The change to another acquisition also
changes the map and its coordinates. This comparison cannot decide
which scanner or measurement is better. The new ten-case command
does not rerun these eleven studies.

## Checks of the interpretation and publication

The review used the [fifty questions](../research/result-map/APPLICATIONS.md#which-alternatives-did-the-review-consider)
about the object, domain, decision, alternatives, design, statistics,
computation, proof, interpretation and publication. Three advisory
reviews used artificial intelligence assistants. One checked the
recovery and training examples through spike delivery. One checked
the robot, sign, stimulus and sensor examples. The third examined
the attribution across all ten. They supplied separate critiques.
The calculations above tested their numerical suggestions where
listed. The same observations, the same method definitions and some
shared study code leave common sources of error. No review supplies
human approval or independent experimental replication.

- One concern was that the opening could imply a need for both
  histories. The ten-input enumeration establishes the narrower result
  in AC2. Another was that the fault model could confer an undeserved
  advantage on the correct mechanism. The guide now states the extra
  knowledge and the losses against those rules. The 39 wins in 40
  comparisons do not settle the comparison with those rules.
- The robot example supports the usefulness of a limit when the
  original table is lost. The scan comparison shows that another limit
  can win. The steering result keeps the direct-count tie and both
  stronger task-specific comparisons. A change to a reader, a
  mathematical distinction and a performance improvement require
  separate evidence.
- The chronology in the [earlier discussion of rank labels](../research/recorded-imaging/quantitative/README.md)
  distinguishes an older entropy argument from its later application
  to the 150 tables. The calculation that beat G2 came after the
  original comparison. Its required small-error condition failed on
  the other acquisition. G2 added no pass at a planned tolerance.
- The formal scope of the [103 selected statements](../research/result-map/SCOPE.md)
  stays fixed. These checks do not run a proof assistant, establish
  a Rust refinement or verify the source of a measurement.

At `4cc41ba44808` the positive calculation and sixteen changes ran under Python
3.11.6, 3.12.16, 3.13.7, 3.14.9 and 3.15.0, with and without `-O`.
A byte change and a duplicate key have separate tests. Fourteen
other tests change individual values in memory after the correct
bytes have been read. The altered object must reach the intended
comparison and fail for the specified reason. For example, exchanging
the start inputs in only one set of flights would make averaging by
row unsafe. The control alters one start and requires a pairing error.

The [reader check](../../scripts/check-reader-guide.py) reads the parsed
tables as well as each source line. A visible bold label, a nonempty
answer and a line break between answers must survive parsing. The 97
controls include an exchanged method, hidden credit, changed signs
and an error about the intervals. The [study client check](../../scripts/check-study-clients.py)
checks the [workflow](../../.github/workflows/reader-guide.yml) and 27
adverse changes, including deletion, duplication and commenting out of
the new command. These checks of the instructions are separate from
the result of a hosted run.

**Presentation review.** The hierarchy, type, grid, spacing and reading
order keep three columns. Each role has a text label and its own line.
The existing motif, palette and figures stay fixed. No new ornament,
pattern, colour or grey value carries data. Labels work in grey and
remain searchable in reading order. An initial phone preview needed
17 extra pixels for the first table. Shorter phrases removed this
overflow at the tested width.

The local preview used `cmarkgfm` 2025.10.22, `github-markdown-css` 5.9.0,
Playwright 1.66.1 and Chrome 159.0.8154.113. The light and dark previews
at 395 and 940 pixels checked all 63 labels and the two breaks per row.
The preview used the repository images and displayed the full-size links.
It is an approximation to the host. Check the [link destinations](../../scripts/README.md#reader-guide)
and source bytes separately. The source text remains portable. The
preview software adds no reader dependency. Compare ordinary and enlarged views. Print fidelity, paper size, font embedding and printed figure
changes do not apply to these web tables. The print source and figures
have no change in this revision.
