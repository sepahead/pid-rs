# Which recording is useful?

Sepehr Mahmoudian · 29 December 2026. Cite the exact commit and
[software](../../CITATION.cff). The comparison starts at
[revision c03972a3](https://github.com/sepahead/pid-rs/tree/c03972a37d57e4793e75eb251c0c9c32673d981b).
The [application review](../research/result-map/APPLICATIONS.md) gives
the basis of the ranking. The [earlier print review](web-and-print-2026-12-27.md)
and [September edition](../../output/pdf/mathematical-results-guide.pdf)
keep their original scopes. For the later Galadriel guide, read
[the drone test](#the-drone-test) and use the new report digest below.

## What changes a decision?

In [two simulated worlds](../research/wrist-command/FEEDBACK.md) a controller
can carry an effect from one world to another. The bodies never have to
collide. Switching off one feedback link changed a request in the other
world on eight of ten inputs in one direction and five in the other.
That result concerns a change to the simulated controller. A second test
compared what could be inferred from its recorded commands. It did not
infer a cause from an information value.

If the question is which feedback links were active, save their two
settings directly. If only commands survive, keep the full destination
and timing. Among fixed subsets of five command fields, two preserve
all final distinctions available in these runs. Three preserve the
first step when each distinction is possible. The [field choices](../research/wrist-command/FEEDBACK.md#why-are-two-fields-enough-at-the-end-and-three-for-timing)
have a counterexample for each required field. A different encoding,
task, fault model or set of inputs requires another comparison.

The [light and motion example](../research/result-map/ROOM.md)
starts with a simpler question. How often is the room occupied? Light on
and no motion give two occupied cases out of three. A match on at least
one reading gives five out of fourteen. The two fractions can give
different decisions. Each exact fraction for the second rule identifies
the original pair in this constructed example. One bit preserves the
minimum cost under both sets of prices. It cannot preserve all four
probabilities. The [recorded study](../research/recorded-light-and-motion/README.md)
uses separate observations.

## First pass, identify the object

[Makkeh, Gutknecht and Wibral](https://arxiv.org/abs/2002.03356v5)
supply categorical shared exclusions. Equations 6–8, 15a–b and 17
give the local quantities and decomposition used here. Both inputs
are finite and a query always has positive probability. Natural
logarithms give nats. The events for single inputs overlap. A row may
agree twice and still count only once in the union. Neither example
uses a continuous estimator or an assumption of independent sources.

In the simulation the inputs to the decomposition are the east and west
command histories in that order. The target is the hidden switch pair.
The [design](../research/wrist-command/history-plan.md) adds the east
history to the target. For the [G8 identity](finite-target-copy-mgw-synergy.md)
we put the copy **first**. Reversing the order of the two target
coordinates would be a bijection. In the actual calculation the setting
alone labels each row. There is one east history for each setting in each
table, even if several settings give the same history. Thus requiring
the setting already requires the corresponding history. This verifies
the change of target before applying G8. The direct calculation in
the [article](../research/wrist-command/FEEDBACK.md#how-can-synergy-be-zero)
uses only the four counts and agrees. Both calculations share the same
data. The [recovery criterion J6](../research/result-map/SCOPE.md#j6)
answers a separate question about a possible substitution.

For the room, the target is whether the room is occupied. Light and
motion are the two binary inputs, in that order. The sixteen cases have
equal weight. Compare expected cost at a fixed pair with the cost of
using the fraction for the union. Score all rules on those same cases.
The 2021 definition specifies neither a price nor a prediction policy.
The project supplies a constructed example, an exact checker and a
comparison with all sixteen binary answer rules. No fitting, simulation
or sampling took place in this example. The choices were retrospective.
An artificial intelligence assistant developed both illustrations.
There is no independent human confirmation or claim of scientific priority.

## Second pass, challenge the premises

Use the [separate criticisms, disagreements and replay record](../research/wrist-command/REVIEW.md#two-worlds)
for the simulation. The switch experiment compares four distinct runs
under each of ten inputs on each of two releases. It was designed after
an earlier experiment on these inputs. Read each design record at the
stage it describes. A note that an experiment had yet to run describes
that earlier stage. The [replay instructions](../research/wrist-command/REPLAY.md#repeat-the-two-world-comparison)
now point to both sets of observations and the computed comparison.
Separate programs, builds and reviews share the same material. Agreement
does not establish independent samples or code free of errors.

In the room calculation there are two ways to get the union. Select each
row that matches at least one reading. Separately add the two marginal
counts and subtract the overlap. For the first query the incorrect sum
would give seven occupied out of seventeen, more matches than cases.
With the overlap removed the occupied probability falls from six in
sixteen to five in fourteen. Its ratio to the original probability is
20/21. For an empty room the corresponding ratio is 36/35. Neither ratio
is the predicted probability for the pair.

The room check considers the following alternatives and failure conditions.

| Choice | What it assumes and what could change the decision |
|---|---|
| Keep no reading | A constant needs only the base frequency. On these cases it costs six or ten. |
| Keep light only | It merges the two outcomes of motion with the light off. This can hide the tie at one price and a different action at the other. |
| Keep motion only | With no motion the light separates two occupied out of three from zero out of eight. |
| Store the exact pair | Four labels suffice. Counts determine its minimum expected cost here. Sparse new data could make those estimates unreliable. |
| Use the union fraction without adjustment | Two marginal counts and an overlap suffice per outcome. It costs three at each price. |
| Use a lookup | Four fraction labels identify the four pairs. Rounding can make two labels equal. |
| Change the cutoff | Two strict cutoffs recover both specified pair rules. Another order of probabilities could require a lookup. |
| Store the action only | One bit suffices for one specified decision. A new loss can require another action. |
| Store the light or motion bit | A single logical OR of the two positive readings costs two at both prices. It can change a tied answer. |
| Compare average information | This would address uncertainty under the chosen law. It would leave the costs and permitted actions unspecified. |
| Fit a new classifier | There are no independent training and test samples here. A prediction claim needs new observations. |

The forty switch cases per release and sixteen room cases are two
different finite comparisons. No new bound on an unseen error rate
follows. For the room, separate marginal reconstructions, exact rational
thresholds and exhaustive costs check the enumeration. They share the
chosen counts. Thirteen changes test row order, totals, double counting,
a tie, a denominator, price, loss, artwork, outcome text, origin, code
ambiguity, rank and the local factors.

## Third pass, check the published forms

**F1. Setting held fixed in the description. Corrected.** One draft
incorrectly said that a table fixed the input and setting. If the setting
were fixed there would be no uncertainty to resolve. Its preceding
calculation, the [design](../research/wrist-command/rust-history-plan.md),
[integer operations](../research/wrist-command/switches.py),
[compiled client](../research/wrist-command/histories.rs) and
[observations](../research/wrist-command/worlds.json) all use four
equally weighted settings. Keep the release, input and last step fixed.
Corrected the article, the [web chapter](../../reading/worlds.md) and
page 318. Added changes that must fail for this reason, including a change
to the equal weights. No probabilities, products, error counts or figures
changed. The earlier mistakes about the active brake cell and first
distinction appear in the [research review](../research/wrist-command/REVIEW.md#two-worlds).

**F2. Wrong test of the picture reader. Corrected.** An early test changed
the room drawing and button to the same unrelated name. Resolving the
missing file failed before testing the intended error. It gave no
evidence of rejecting the wrong drawing. The
[reader](../research/result-map/articles.py) now checks the specified
picture order before file resolution. Repeat in ordinary and optimized
Python. A wrong button still has its own diagnostic. The same test also
covers each new article. In a separate comparison the second render
was complete but a temporary script still expected 119 rows after
installation and stopped. The replacement compares all 119 earlier
rows and rasters with the old revision. Separately it compares every
one of the 123 rows and rasters between the two new renders and the
installed images. All agreed byte for byte.

**F3. Reading order. Corrected.** The opening example of a robot can
give the impression that it is the leading use. The demonstrated change
to a reader for simulation records ranks first. Training and evaluating
a rule in control comes next. A storage test on one brain recording
comes third. Ranking is a judgement. The robot still supplies a
worked calculation. The [earlier address](../../MATHEMATICAL_RESULTS_GUIDE.md)
now points to the one [current results guide](../../MATHEMATICAL_RESULTS_GUIDE_CURRENT.md)
and preserves its older links and corrections. The
[foundations](../../MATHEMATICAL_FOUNDATIONS_2026_11.md)
supply longer arguments. The dated inputs remain separate.

### Repeat the tests

Use [the preparation and command list](../../scripts/README.md#reader-guide),
[the simulation review](../research/wrist-command/REVIEW.md#pass-three-integrate-and-replay)
and [drawing instructions](../../reading/reproduction.md).
The [application register](../research/result-map/applications.json)
binds the order and wording of the ten highlighted cases and their supporting statements.
It also covers eleven other comparisons in the later tables. A digest makes an edit
visible. It cannot certify meaning. The [statement register](../research/result-map/SCOPE.md)
still contains 103 selected statements. A new use of G8 and J6 does not
create two more theorems.

The 330-page [current print](../../output/pdf/mathematical-results-guide-current.pdf)
has SHA-256 `34f2f9f0ab613b7091f954a5edb6c61e1bc31e137303e0262a7178146329b818`.
Compared with the preceding 305 pages, extracted text and rendered pixels
changed on pages 1, 167, 246, 248 and 269. Pages 306–325 and 326–330
are additions. The [article reader](../research/result-map/articles.py)
compares all 85 pages from 246 through 330 with four complete articles.
It checks fourteen figures and rejects fourteen changes. The guide
contains 698 inline links and figures with 438 different destinations.
The two checked Poppler readings still differ only in the documented
order on pages 51, 123 and 175. Additional rejection cases change the
refusal count, denominator, copied coordinate, weights, step 54,
number of comparisons, probability ratio and cost order.
The [input and page records](../formal/latex/mathematical-results-guide-current/edition.json)
give the scope of the print check.

### Visual review

The following checks cover the altered guide, articles and web entries.

| Checks | What was examined |
|---|---|
| Hierarchy, typography, grid, spacing and narrative | Read the questions, figures and answers in order. Inspected physical pages 1, 167, 246, 248, 269 and 306–330 as images. Compared unchanged page renders between drafts. |
| Motif origin, coherence, restraint, palette and meaning | Kept the shared figure and print styles. Data marks give values, repeated labels and counts. Decorative marks never encode a result. |
| Labels independent of colour, grayscale, searchable text and extraction order | Inspected the switch histories, feedback paths, first differences and room matches in colour and grayscale. Checked equal letters, minus signs, totals, units, ties and the order of the four settings. Compared the extracted text. |
| Print fidelity, page format, fonts and links | Checked A4, embedded fonts, links, enlarged views of pages 308, 315, 320 and 326 and the formulas on pages 317–318 and 327–329. The tested viewers cannot establish every printer's behaviour. |
| Reproduction, originals, local inputs and scale | Compared both raster runs. Checked vector originals, both README themes, full-size targets, normal views and enlarged details. The [image records](../../reading/rendered.tsv) bind the raster bytes to their sources. A hosting service can still change its display. |

## The drone test

**Finding G29.1.** A radar range measures distance along a ray. It
equals distance east in this test because the origin is fixed, the
ray points east and range is positive. Both angles are zero. The
[placement guide](../../PID_SENSOR_PLACEMENT_AND_GALADRIEL_GUIDE.md)
now gives this condition before the formulas. It also distinguishes
Galadriel's earlier, offline inspection from the later CREBAIN command
export and feedback studies. Neither of the latter is a test of where
to install a microphone.

The [producer](https://github.com/sepahead/crebain/blob/6ef60fabbf8c8a8008e7a77304d3e095b6b9e91d/src-tauri/src/sensor_fusion.rs#L7573-L7656)
selects an east, north and up position in metres. The choices are
49 or 51, 0 or 2 and 0 or 2, respectively. It forms the three
measurement objects, the source bits and then the targets. It uses
the latent position for the targets before it combines the observations.
The target calculation does not read the bits. The common position
makes the bits and targets dependent.

The [consumer](https://github.com/sepahead/galadriel/blob/466986416a711d2868b94dc26710e03e1761a57b/crates/galadriel-justify/src/crebain_mgw.rs#L1997-L2059)
checks the angles, reconstruction and coordinates. The two
[fixture copies](placement-and-editions-2026-12-21.md) agree in all
64,218 bytes. The study directory `crates/galadriel-justify` has
Git tree `ce6ab189d1dbc1a9bb12e0a4a4ba92172d935757`
in `4669864`, `054d3be`, `20ddc41` and `8cf510d`. The August inspection
and the 1 October integration on the main branch refer to different
commits. They carry the same study files. All four declare `pid-core`
from `bc3aa80`. This check compares source files. It does not rerun
Galadriel or use a new simulation as a substitute for its fixture.

**Finding G29.2.** A check can reproduce the right total and still
miss the wrong atom. At `c03972a3` the placement subset check accepted
each of these changes separately in ordinary and optimized Python.
I passed each changed source to the statement, table, target and
negative checks. All 19 previous negative checks still reported
rejection of their own cases. None tested the altered value.

| Change to the input of the reader | Why it matters | Check added |
|---|---|---|
| First mean redundancy from 0.084949518 to 9.084949518 nats | The source table was correct but the displayed allocation was wrong. | Recompute the four means and both components. Compare the tables in the source and the PDF. |
| First digit of the reported sum from 0 to 9 | The total was printed outside the count table. The last digit also depended on how the logs were evaluated. | Replace the unsupported claim about the final decimal digit with entropy from the exact probabilities. Check its leading digits and rounded result. |
| Visual threshold from 1 to 2 metres | The code tested the truth threshold but did not check this formula or read the visual coordinate. | Compare the three written tests with the readings, separately from both targets. Check the printed formulas too. |

These failures concern the coverage of the earlier reader. The
displayed means at that revision survived the recount. The old
[review](placement-and-editions-2026-12-21.md) keeps its original
scope. A separate exact PDF comparison could also detect a file
change. Byte identity alone would not have justified the numbers.

### Repeat the calculation

Use the [commands](../../scripts/README.md#galadriel-placement-checks).
Start by counting rows where both visual and radar bits are one.
There are 16. The horizontal target is one
on those 16 rows. The third input removes no uncertainty about it.
For volume entry the 16 split evenly. At equal loss, calling a tie
zero misses eight entries. Calling it one produces eight false
alarms. Always calling zero misses eight volume entries. Including
the third bit removes all eight errors on these rows. There is no
training and test split. The eight copies per cell give weights.
They supply no independent estimate of field performance.

For the categorical shared exclusions of Makkeh, Gutknecht and Wibral,
a query is one observed input tuple and its target. At each query,
list the input indices with the same value in a candidate row.
A group matches if this list contains every member. A family matches
if any group matches. Count each matching row once. Remove repeated
groups and groups that contain a smaller group in the same family.
For two or three inputs this leaves four or eighteen families.

Use one copy of each equally weighted case. If the total count is
$n$, the count of matches is $m$, the count with the query target
is $t$ and the count with both is $b$, the two local magnitudes
are $\ln(n/m)$ and $\ln(t/b)$ nats. The query belongs to the table,
so the denominators are positive. Subtract the second from the first.
For example, for visual zero and radar one the horizontal target is
zero. For the union of single inputs, $(n,m,t,b)=(4,3,3,2)$.
The difference is $\ln(8/9)$, which is negative. The corresponding
mean is positive. The formulas and all four queries appear in
[Appendix A of the report](../../output/pdf/pid-sensor-placement-and-galadriel-guide.pdf).

To recover the atoms, order the families by the sets of match
patterns they accept. Process strict supersets first. Divide the
two rational arguments by the products for earlier atoms whose
events contain this event. This implements subtraction of logarithms.
For each event the reader multiplies the contributions back together.
Products over the queries give the arguments for sums of logarithms.
Divide each sum by the number of cases. Match the names as well as
the values. Swapping visual and radar would preserve the two targets
but change the ordered inputs in 32 of 64 rows.

To check the decimal values, take the reciprocal of an argument
below one and reverse the sign. Remove powers of two to leave
a rational number $x$ from one to two. Use the same rule for
the logarithm of two. Put $z=(x-1)/(x+1)$, so $0\le z\le1/3$.
Integrating the geometric series for $2/(1-z^2)$ from zero to
$z$ gives $\ln x$. Use each odd power through 49 with a coefficient of
two divided by its exponent. Each remaining exponent is at least 51.
Thus the omitted sum is between zero and
$2z^{51}/[51(1-z^2)]$. The reader adds these bounds as rational
numbers. Both endpoints must lie strictly inside the same rounding
interval. An uncertain digit stops the check.

The [Galadriel tables](https://github.com/sepahead/galadriel/blob/466986416a711d2868b94dc26710e03e1761a57b/docs/CREBAIN-DRONE-MGW-STUDY.md)
matched at nine decimal places for all 66 mean entries, three
components for each of four and eighteen atoms. The five atoms
unavailable from the visual and radar pair have product four for
their net arguments over the eight volume cases. Their sum is
$\ln(4)/8=\ln(2)/4$ nats. Only about 0.031583942 of the 0.173286795
nats is unique to the acoustic input. The [fixed-target argument](placement-and-editions-2026-12-21.md)
also obtains the whole increase without PID. The project added an
audit of the allocation. It did not discover a field improvement.

### Review and limits

Two separate read-only reviews of the earlier guide preceded the
joint disposition. The first compared the producer, consumer, dates
and adverse source order. The second reconstructed the atoms and
tested the three false acceptances. Both used the same public fixture.
I checked the source objects, reproduced all three failures and
repeated the count by the event calculation above. The reviews and
this implementation share the problem, definitions, system and
access to the expected results. There is no claim of independent
data, human review, new formal proof or blind confirmation.

Ten options considered for this extension follow. They supplement
the [earlier alternatives and review](placement-and-editions-2026-12-21.md).

| Option | Decision and reason |
|---|---|
| Keep the earlier check | Rejected after three false acceptances. |
| Compare file hashes only | Keep for identity. They cannot explain a wrong formula. |
| Count errors directly | Use for the decision with the stated costs. Recalculate for other costs. |
| Recompute only the total information | Cheap but unchanged by many wrong allocations. |
| Use the unique atom as the gain | Rejected because four other terms contribute. |
| Read back the source coordinates | Use for these aligned axes. Revisit for rotated or noisy readings. |
| Compare only the rounded atom sum | Rejected because rounding separately changes the ninth place. |
| Check rational products and bound the logarithms | Use for this small table. A large alphabet needs a separate cost assessment. |
| Rerun a different simulator revision | Could test a new question. It would not check these 64 rows. |
| Test the printed tables after layout | Use alongside the arithmetic. Text extraction can still miss a missing glyph. |

The first link draft ran to 50 pages and did not resolve two local
paths in the PDF. The next draft restored 49 pages. The filter
check then refused the change to its source. I checked the two
added destinations and kept the refusal for every unapproved filter
change. A later draft still used equality for rounded logarithms.
The current one marks the approximations. The comparison with the
external study initially failed because it used the wrong punctuation
for the shared event and a different order for one family. The reader
now uses the exact printed names and checks the full list and values.

### What the checks cover

The [earlier scientific review](placement-and-editions-2026-12-21.md#scientific-review-questions)
also applies. These questions address the additional correspondence
between the input, computation and report. Counts of questions do
not increase the evidence.

| Five checks per row | Finding or remaining limit |
|---|---|
| Input order, coordinate frame, angles, units, threshold equality | Visual north, radar range and acoustic height are read in this order. A rotation breaks the range interpretation. The code includes equality. No row lies on a tested boundary, so the data alone cannot identify strictness. |
| Source order, camera position, radar direction, acoustic height, truth position | The fixed geometry and numerical values agree. Reversing the source order can preserve both totals. Test intermediate labels. |
| Horizontal target, volume target, label construction, measurement time, dependence | The targets use latent position after the measurements exist. They do not use the labels. Both depend on the constructed position. |
| Observation, weight, duplication, split, precision | The 64 equally weighted rows repeat eight triples. This calculation describes one fixed distribution. Repetition and numerical precision provide no sampling precision. |
| Loss, constant action, tie to zero, tie to one, full input | Equal costs and the four comparisons decide the stated error counts. A different price or input set can change the best action. |
| Union, intersection, overlap, anchor, support | The shared event counts a matching row once. The joint input needs both readings. Every evaluated query has positive mass. |
| Family order, sign, local value, mean, reconstruction | Net atoms can be negative locally. Check both components, their difference, ordered names and all cumulative products before checking the total. |
| Direct counting, conditional information, unique information, sensor removal, retraining | Counting determines the best action here. Conditional information gives the gain. Removing the input removes several terms. There is no trained detector or retraining experiment. |
| Decimal places, rational bounds, binary64, external table, PDF extraction | Bounds cover the displayed logarithms. A floating-point last digit and exact human interpretation are separate questions. The external comparison uses the same law. |
| Data source, consumer version, release, field utility, priority | Neither package version nor a passing test identifies all dependency bytes. The arithmetic checks this example. Sensor selection, causal effects, priority and field performance remain outside it. |

**Visual review of the placement guide.** I inspected all 49 physical
pages and checked the extracted text. Apart from the date, changes
to that text from the earlier guide were confined to pages 3, 5–7
and 45. I checked the hierarchy, type, grid, spacing and reading
order there. I compared the diagrams on pages 4, 17 and 22 with
the surrounding steps. The motifs, palette and restrained use of
ornament follow the existing design. No decorative mark encodes a
measurement. Labels remain visible without colour. I inspected the
changed text, the diagrams and the second atom table on page 46
in grayscale and enlarged colour views. The guide keeps searchable
text, A4 print geometry and embedded fonts. Checks covered the link
destinations and actions, the fixed local inputs, separate figure
sources and rendered pages and the repeat build. As with the earlier
review, other renderers or printers may differ.

The [49-page guide](../../output/pdf/pid-sensor-placement-and-galadriel-guide.pdf)
rebuilt byte for byte with `--exact`. Its SHA-256 digest is
`840d28ba68ba5c01ca24dcab0ff7efa9c6a7d90c3571677dc9239675ae17e0ed`.
The [earlier entry](https://github.com/sepahead/pid-rs/blob/c03972a37d57e4793e75eb251c0c9c32673d981b/output/pdf/pid-sensor-placement-and-galadriel-guide.pdf)
remains at its own revision. The two imported figure checks each ran
39 cases. Each check of the diagrams matched 110 labels and 17
passages. The new comparison read the 14 specified passages and
tables on the installed and rebuilt pages. I also ran the documented
replay with both external inputs, separately compared each fixture
copy and tested the route that needs neither file. Both ordinary
and optimized Python rejected each required alteration. This is a
bounded check of the printed work and inputs, separate from a
formal proof or a measurement on real sensors.
