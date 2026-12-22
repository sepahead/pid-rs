# Can we choose a sensor from the information it adds alone?

Sepehr Mahmoudian, 21 December 2026. Cite the exact containing revision, the
[placement guide](../../PID_SENSOR_PLACEMENT_AND_GALADRIEL_GUIDE.md)
([PDF](../../output/pdf/pid-sensor-placement-and-galadriel-guide.pdf))
and the [software](../../CITATION.cff). This is a retrospective correction and
a set of finite examples. There was no field test.

## P1. Keep the question fixed

Can a drone entering a protected area be detected without the acoustic
sensor? Decide which entry counts first. In the 64 constructed rows of
the CREBAIN simulation, horizontal entry depends on the visual and radar
bits. Volumetric entry also requires passing the height test. Only on one
quarter of the rows can the acoustic bit settle that test after both other
bits are known. With equal penalties, a rule that guesses no entry at a
tie misses eight volumetric entries. Supplying the acoustic bit removes
all eight misses. It removes no horizontal error. The simulated clearance
of a plane is not measured accuracy on aircraft.

The numbers below are mutual information in nats. The logarithm is natural.
For a fraction `p` strictly between zero and one, binary entropy is
$h(p)=-p\ln p-(1-p)\ln(1-p)$. Use the eight equiprobable cells in
Section 2.2. The order is visual, radar, acoustic. The two targets have
positive fractions $1/4$ and $1/8$. The first two inputs suffice for
horizontal entry. For volumetric entry they leave one fair bit uncertain
in two of the eight cells. All three inputs determine both targets.

| Fixed event | First two readings | All three | Gain |
|---|---:|---:|---:|
| Horizontal | $h(1/4)$ | $h(1/4)$ | 0 |
| Volumetric | $h(1/8)-(\ln 2)/4$ | $h(1/8)$ | $(\ln 2)/4$ |

Subtracting the full volumetric value from the horizontal value or vice
versa is a change of question. Neither difference measures the acoustic
gain. The horizontal radar gain after seeing the visual bit is
$(\ln 2)/2$, above the single radar value $h(1/4)-(\ln 2)/2$. The
conditional independence required for one common greedy proof fails
here. Given no horizontal entry, the first two bits have the three equally
likely outcomes 00, 01 and 10. Either bit is one with probability $1/3$
but they cannot both be one.

**Source check.** I compared the pinned
[CREBAIN file](https://github.com/sepahead/crebain/blob/6ef60fabbf8c8a8008e7a77304d3e095b6b9e91d/src-tauri/tests/fixtures/crebain_drone_mgw_v1.json)
with the fixture under `crates/galadriel-justify/fixtures` at Galadriel
`20ddc4123356b5b5e296d7072fb976af35866a98`. Both have 64,218 bytes and
SHA-256 `82a837415b56c3646386a5c3e6fe28a492906c164edc461249bab7844aa4ebda`.
The original Galadriel inspection used `466986416a711d2868b94dc26710e03e1761a57b`.
I compared the justification crate and the dependence engine at the two
revisions. These paths agreed. Both lockfiles refer to pid-rs
`bc3aa80fb6025e709c2906a08bce25a4fac40578`.
The two binary entry points supply three offline studies. Two use
categorical shared exclusions on a fixture or generated bits. A different
study uses the continuous estimator of Ehrlich and colleagues on generated
continuous readings. The separate Kraskov, Stögbauer and Grassberger
mutual information route is not a fourth decomposition. I found no
placement or actuation call in these studies. This comparison does not
repeat the ecosystem review or the original simulations.

## P2. Distinguish diminishing returns from a failed decision

[Krause and Guestrin, Example 1 and Corollary 4](https://arxiv.org/abs/1207.1394v1)
give the two-bit exclusive OR example and the sufficient conditional
independence criterion. The two-bit example defeats diminishing returns.
Greedy selection still obtains both bits at budget two. Section 4.2
previously overstated the need for the sufficient condition. A direct
proof can work when conditional independence fails. For instance, let
two sensors both copy a pair comprising the target and an independent fair
bit. They remain dependent given the target. Each nonempty selection
gives the target entropy. The first gain is the entropy and the second
is zero. This also covers a positive optimum.

The [Gaussian process theorem](https://www.jmlr.org/papers/v9/krause08a.html)
uses a different objective. Read pages 243–247, Lemma 5 and Theorem 7.
Unselected sites can include locations ineligible for placement. Moving a
site from the prediction set to the observed set changes both arguments
of mutual information. The cited discretization and measurement error
conditions matter. With two identical fair readings and no extra sites,
information between selected and remaining sites goes from zero to
$\ln 2$ and back to zero. This illustrates the objective only. The two
bits are not an instance of the Gaussian process theorem.

**What the project example adds.** It tests three distinct requirements
at once. It has pairwise conditional independence, an actual bad greedy
choice under every tie order and a measurable loss in decisions. The
first three bits are independent and fair. Their parity is the target.
A fourth bit copies the target except for independent flips with
probability $3/8$. Specify eight trials for each three-bit pattern, with
three flips. This specifies exact masses. It is not a random sample.

- Every pair is independent given the target. Once two of the first
  three bits and the target are known, the last bit is determined.
- An unseen fair bit hides the target. With at most two of the three
  parity bits, observing those bits adds nothing even after reading the
  noisy sensor. They are jointly independent of the target and flip
  whenever at least one of the first three is missing.
- The [exact check](../../scripts/check-placement-subsets.py) multiplies
  likelihood ratios over the 64 rows. This gives the exponential of
  64 times the mutual information. Comparing these positive fractions
  avoids logarithm rounding. The noisy sensor alone has product
  $(5/4)^{40}(3/4)^{24}$. Raising it to power 20 still gives less than
  $2^{64}$, the product for the full parity. The greedy score is below
  5 percent of the optimal score. No conversion of that fraction to an
  error rate is valid.

| Subsets among all 16 | Count | False alarms | Misses |
|---|---:|---:|---:|
| All three parity bits, with or without the noisy sensor | 2 | 0 | 0 |
| Noisy sensor, with zero to two parity bits | 7 | 12 | 12 |
| Neither the noisy sensor nor a complete parity triple | 7 | 0 | 32 |

The table uses one unit per error and predicts zero on ties. The six
greedy orders under budget three all occupy the middle row. Direct
counting solves this problem. Neither a decomposition nor an estimator
is required. This is a worked application of known information
identities, with no claim of priority. The guarantee for normalized,
monotone, submodular set functions with a size budget remains that of
[Nemhauser, Wolsey and Fisher](https://doi.org/10.1007/BF01588971).

## P3. Keep the score, explanatory question and policy separate

[Wollstadt, Schmitt and Wibral](https://www.jmlr.org/papers/v24/21-0482.html)
discuss minimizing redundancy. Equations 7–10 and Figure 2 give a precise
inclusion score. Conditional mutual information adds the unique and
synergistic terms. Exclusion of the shared term does not minimize it as a
second optimization. Section 8.2 now gives a counterexample. Adding a
perfect copy of the two-bit target to its first bit raises both conditional
information and [Makkeh, Gutknecht and Wibral (MGW)](https://arxiv.org/abs/2002.03356v5)
redundancy compared with a constant. This is a separate MGW calculation.
The source article does not specify MGW as a required measure.

In Section 4.1 the signed redundancy coefficient can be nonzero even
when two functionals agree on the law. Even if a score changes, a ranking
can survive. The symmetric [O-information](https://doi.org/10.1103/PhysRevE.100.032305)
remains symmetric when a variable called a target is added. An
observational comparison requires joint readings or a justified model
for them. Randomizing which single sensor is recorded cannot recover the
pair in general. The exclusive OR and independent-target laws have the
same two single-sensor tables. If installing a sensor changes the old
readings, the gain at a fixed law need not equal the actual change. A
minimum over failure scenarios needs a nonempty set and attainment.
The minimum of two separate presence indicators rewards the pair alone.

Section 8.4 also distinguishes buying a reading for all histories from
choosing after seeing the current history. If a fair target is revealed
only at a history of probability $1/4$, buying for everyone yields
$(\ln 2)/4$ before cost. The cost is $(\ln 2)/2$ on each purchase.
Selective purchase at that history has expected net gain
$(\ln 2)/8$ over all histories. This example assumes a known passive
law, independent history and target, unrestricted correct predictors
and log loss. It proves no advantage for a fitted policy.

These corrections affect the explanations, three diagrams and two
captions, the printed counterexamples, citations, checkers and reading
routes. They do not change the PID library, 93 selected statements,
formal declarations, recorded timings or field qualification. See the
[study boundaries](../../audit/research/result-map/README.md).

## P4. Could the old checks pass a wrong report?

Yes, in two limited tests. The original bundle and the original rows
were correct in the comparisons below. A successful old test supplied
less evidence than its description suggested.

- The asset reader from `d5dfc1ed5ccb652be8586ad4279bd6e167889ef1`,
  SHA-256 `17f006ab45bd7dbe02521a9ebe1cc4d4684f461fa3d7964947a564d37f3b0dfc`
  for the extracted Python body, accepted 11 of 13 altered inputs. For
  example `true` or `1.0` worked as an integer page count, a second key
  replaced the first, and a changed PDF passed after replacing its digest
  in the same manifest. A changed PDF alone and a wrong digest failed.
  The shell already blocked the two symbolic links. This probe exercised
  the Python body alone. It does not show that the full print test would
  have accepted the changed edition.
- In the timing reader from `620ecac498b50d552c74fae4f7f88f5878abe9ab`
  the archive hash and stdout comparison passed even with an interval
  replaced by one to two seconds. A Boolean exit status, duplicate key,
  floating-point file count and wrong call name also passed. Dropping
  a result failed. See the [earlier result](placement-and-editions/old-timing-result.txt).
  Run the [bounded probe](placement-and-editions/old-timing-probe.py.txt)
  with the earlier source root as its argument to test that body only.

To repeat the [asset probe](placement-and-editions/probe.py.txt), copy it
as `probe.py` to an empty directory containing `old` and `new` source
exports from the first revision above and this revision respectively.
Run `python3 -IB probe.py before run1` and
`python3 -IB probe.py after run2` from that directory. Repeat with
`-OIB` and fresh names. Compare the [old](placement-and-editions/before.txt)
and [new](placement-and-editions/after.txt) outcomes. The saved lines
record each status and a prefix of each diagnostic with local paths
removed. The tool needs the environment of the PDF check. A past probe
is not an acceptance test for future changes.

The new asset reader requires typed fields, order, known digests and
direct files. All 13 altered inputs failed with the relevant diagnostics.
The leaf test exercises 37 asset and two Pandoc filter cases per mode.
The [timing check](../../scripts/check-placement-timings.py) reads
the archived samples, batch sizes, means, intervals, outlier limits and
stdout. It also checks the receipt and displayed units. Each of the four
calls supplied 100 batches. For each batch divide elapsed nanoseconds by
its iteration count. Average the 100 quotients with equal weights. This
reproduced the four means to the nearest nanosecond. The numbers of
observations outside the inner Tukey limits were 8, 6, 8 and 3. We kept
them in the means.

The console prints five significant digits. The stored JSON permits a
finer display for the third interval. Its endpoints in nanoseconds are
175488.24835431555 and 176788.9151035134. They give 175.49 and 176.79
microseconds on the console and 175.488 and 176.789 in the guide.
The line labelled `time` need not equal the line labelled `mean`.
This distinction explains a rejected first comparison that assumed
identical precision. All eight endpoints in the four rows
agree at the displayed precision. There was no new bootstrap, time
measurement or confidence coverage test.

For the input sizes and support I used `make_categorical_system` from
[the original benchmark](https://github.com/sepahead/pid-rs/blob/718447aa2acc6600a3bdce1d81cda0dba4f4ab3b/crates/pid-core/benches/estimators.rs).
The locked driver used Criterion 0.8.2. The separate integer translation
restarts the generator at the same state for each shape. It finds 31,
15 and 17 occupied joint cells for the two-, three- and four-source
shared-exclusion calls. These are deterministic workloads. Reusing an
input generator does not give independent trials. No ranking across
different functions or workloads follows.

## P5. The diagram and the page that uses it

A development edit removed the placement diagram. Its ordinary builder
still returned 49 pages. This was detected by the new text comparison.
The [rejected source difference](placement-and-editions/omitted-diagram.diff.txt)
goes **from this edition to the failed draft**. In an isolated export only,
`git apply --unidiff-zero audit/evidence/placement-and-editions/omitted-diagram.diff.txt`
recreates the earlier Markdown and builder with SHA-256
`36454d95c8d44f59e7b1e767759b47e63225b87d0895ae708c58013fdf3fdde7`
and `68e7d2c88782a402241b3a7ddf6ac4ba6e5486cec70897465a84ba7a0569bce4`.
The failed PDF had SHA-256
`d916394e0f7e97e71e41e63a5e5077037290197603987ac7446009b5c96944b4`.
Both isolated interpreter modes rejected the missing diagram. This
builder-only result gave no credit for the complete prior leaf check.
A later development check compared page 7 first and rejected the same
draft for different text. The final gate checks the diagram first so
that the diagnostic identifies the omission.

A third typesetting pass still requested another reference pass.
The earlier release script did not reject this diagnostic. Running
the fourth and fifth passes on the development input produced identical
PDF, table of contents and auxiliary files. The final builder requires
those three equalities and rejects a pending reference rerun. The earlier
print date in the footer and epoch has been updated. It does not change
when the original data were collected. The remaining font messages
concern substitution of unavailable bold Latin Modern Math shapes.
The tagger also reports parent and child relationships and the caption
package reports unused table setup. Tagged output does not imply PDF/UA
conformance or correct assistive reading order.

The graphic changes from `d5dfc1e` remain. Five masks in the diagram
bodies had left part of the text in images. Two labels crossed their
cards. I shortened the text, clarified the fixed-law condition and
separated the foreground words from the background during export.
The three diagrams now match the printed labels in order, 30 on physical
page 4, 43 on 17 and 37 on 22. The text test uses Unicode NFKC
normalization and drops whitespace, soft hyphens and zero-width spaces.
It cannot detect a visual collision or certify an equation. The separate
PDF object check rejects a reachable soft mask. It checks all 71 fonts
including 23 nonpainting, single-space Type 3 fonts. Both local leaf
modes rebuilt the same bytes,
`6eff233a3e46668a687345359bda7df5ada13d23fadb2c5e03e2a85ab74e7a5d`,
with 149 links and 46 distinct HTTPS destinations. A local invocation
of cross-toolchain mode is not evidence that a different operating
system reproduced the file.

## P6. What each earlier record covers

- The [September observation](post-publication-custody-2026-09-02.json)
  and its 14-line list refer to the original event. Its visual review
  does not apply to a new PDF. The machine comparison reads the preserved
  files and checks selected current files. An earlier description said
  that it read only JSON and a tabular file. See the [corrected report](post-publication-custody-2026-09-02.md).
- The authorship record in `41ba5f9f447d8ea8f94dca5efe0d92c1ed801b08`
  named its own September 23 file. A later update kept the date and
  changed the subject. I restored the original record and subject and
  added a [December edition record](post-publication-custody-edition-2026-12-21.json)
  for the new file and both intermediate versions. The current report
  reproduced in two builds. The PDF test exercised two successful controls
  and 39 refusals, including 21 checks of source changes. The snapshot
  tests remain separate. This cannot authorize deletion today.
- In `5f2922021eb6f160f707cab9edfbed8f61022562`, the November
  [foundations PDF](../../output/pdf/mathematical-foundations-reader.pdf)
  uses its original source name on the first page. The corresponding
  [original Markdown](https://github.com/sepahead/pid-rs/blob/7d129069df6e649a04a1c81770061526c01d0f40/MATHEMATICAL_RESULTS_GUIDE.md)
  is byte-identical to [the November file](../../MATHEMATICAL_FOUNDATIONS_2026_11.md),
  SHA-256 `bcfb14b2332df6b4fdb5b2406f3df35aa95fca006264f024946b6aaae0543c87`.
  The present September source has different bytes. The new banner
  adds a subtitle. Two blocks moved across pages 23 to 25.
- The [October angular PDF](../../output/pdf/angular-relative-bound-20261005/relative-error.pdf)
  retains the status at the time of writing. The [archive](../archive/angular-relative-bound-20261005/ARCHIVE.md)
  explains its subsequent deposit. All eight pages have the same normalized
  extracted text as the archived edition. The October truncation bound
  concerns a specified continuous population law. Later
  [four-moment results](../research/angular-four-moment-radius/EXPOSITION.md)
  do not retroactively formalize the eight-moment proof. The two
  supplied December PDFs have no new byte reproduction claim here.

## P7. How the alternatives were tested

The review started on 21 December. The last checks continued on
22 December. The printed date identifies the edition. The starting
revision was `620ecac498b50d552c74fae4f7f88f5878abe9ab`.
The review incorporated the published files up to `5f29220`. The
initial review plan had SHA-256
`6739026dabbb53d7542031d9c79a5b3319f35427d10fea13b12e8f77ef48c634`.
The two specific plans for the [examples](placement-and-editions/selection-scope.txt)
and [additional checks](placement-and-editions/selection-scope-2.txt)
record prior exposure. There was no held-out judge, fixed comparison
budget or inference about the success rate of research strategies.
The exploratory calculations and tests share an operator. Their value
comes from the displayed derivations and repeatable observations.

Four advisory reviews began with separate written critiques. Two
concerned placement, one the record of the earlier editions and one
the rendered pages and file checks. All used the same system and
overlapping sources. They provide no independent human, institutional
or data confirmation. A second implementation of an equation can
share its interpretation. The two copies of the fixture share their
origin. Exact formulas, Python calculations, file identity, Rust
behavior and an observation in a deployment are separate questions.

One placement review left the crossover design in place. The other
identified the need for the joint law. A crossover can help if it
recreates a common scenario with all the relevant measurements.
The two laws in section 4.1 disprove the unrestricted reading. After
the first revision, the text had changed but two checklist entries
still prescribed crossover data. The final review corrected entries
32 and 128 as well. A previous text check then correctly refused the
new wording. Its successor checks both entries, the example and the
printed report. It also rejects both earlier recommendations.

One suggestion used two parity bits with an extra reading that
reveals the target only on a small fraction of trials. Another used a
noisy reading and noted the distinction between pairwise and mutual
independence. The three-bit construction in P2 combines a strict first
choice with a check of every pair. The simpler examples remain useful
for other questions. The visual review found a dated record with a
changed subject, the incomplete description of the reader, five
masks, two label collisions, a missing time input and a type check
that accepted incorrect fields. P4 to P6 give the resulting changes.
The separate record review confirmed the original snapshot and the
24 labels in the custody diagram. None of the new checks updates the
date or scope of a historical observation.

### Alternatives and reasons for the choices

| Route | What it costs and assumes | Decisive check or reason to reconsider |
|---|---|---|
| Keep the original | No new work, depends on the earlier checks | P4 gives accepted errors. Reuse only as a historical record. |
| Count errors directly | One count per observed key and target, with ties and losses fixed | P1 and P2 decide the two tasks. Recount if a loss or target changes. |
| Enumerate all subsets | Up to two to the number of devices, with one common passive table | Exact reference on four devices. Larger designs can exhaust the budget. |
| Add one sensor at a time | At most one scan of remaining options per step, with exact gains | Fast for this example. P2 rejects an unconditional approximation. Reconsider under the proved conditions. |
| Use a Gaussian process | Requires geometry and a fitted covariance model | The moving complement in section 4.2 is a different target. Use that result for that problem and grid. |
| Compare the signed allocation | Enumerate events and invert the lattice for each named grouping | Explains cancellation. P3 rules out minimizing the shared term by maximizing the increment. |
| Compare a trained system with and without a reading | One fixed-model test and a refit on each training split | Necessary for a prediction claim. No new labeled episodes here. |
| Measure loss under failure | Repeat each task with a declared set or distribution of faults | Needed for robustness. Independent omission misses a common failure. |
| Test coverage, Fisher information or expected utility | Specify geometry, a differentiable likelihood or a prior and utility, respectively | Each can answer its own design question. The binary table supplies none of those premises by itself. |
| Record a common scenario | Joint acquisition costs extra channels and synchronization | Preferred when passive. Use a separate deployment model if the measurements interfere. |
| Preserve just a digest | One short record per file | Cannot recover the earlier subject. Keep the actual edition and check the new one separately. |
| Flatten a diagram to one image | One rendering step | Loses searchable text. Use a separate opaque background with the reviewed foreground and test each printed label. |
| Rebuild from source and compare | Several typesetting runs and page checks | Selected for the two maintained builders. For supplied historical editions, compare the pages and distinguish a missing build route. |
| Increase the time available for the print job | More possible runner minutes on a slow run | P8 gives two observed overruns. Keep every rejection and monitor elapsed time. |

### Scientific review questions

The numbers identify questions, not separate reviewers. The corresponding
sections of the report give the checks for each group.

| Questions examined | Finding and boundary |
|---|---|
| 1 decision, 2 error type, 3 available inputs, 4 loss, 5 ties | P1 uses the two readings before purchase and silence at equality. P2 has strict posterior choices. |
| 6 method, 7 definition, 8 source order, 9 units, 10 attribution | The event union defines categorical MGW. Section 2 distinguishes bits from nats and the separate continuous study. |
| 11 target, 12 alphabet, 13 support, 14 empty cells, 15 repeated rows | The truth rules give the complete finite table. Empty target cells contribute zero mass. Multiplicity supplies weight. |
| 16 joint law, 17 conditional independence, 18 interference, 19 label error, 20 deployment change | The two single-device tables can agree while joint information differs. Pairwise tests cannot justify the greedy proof. |
| 21 estimator, 22 sampling unit, 23 dependence, 24 selection, 25 calibration | Exact counts suffice here. The field proposal needs independent evaluation units or a dependence model and a separate calibration study. |
| 26 direct loss, 27 ordinary information, 28 conditional information, 29 fixed ablation, 30 refit | P1 to P3 compare the first three. Ablation and refitting need a specified learner. |
| 31 dropout, 32 coverage, 33 Fisher design, 34 Bayesian design, 35 alternative PID | Sections 4 and 8 compare their inputs. None follows from a signed MGW atom. |
| 36 optimum, 37 feasible sets, 38 monotonicity, 39 diminishing returns, 40 approximation | P2 tests all 16 subsets and all greedy ties. The two-bit example alone would miss the decision error. |
| 41 exact products, 42 rounded display, 43 arithmetic cost, 44 resource limits, 45 timing selection | P2 and P4 distinguish exact comparisons, displayed means and the time of a particular run. |
| 46 publication revision, 47 dependency changes, 48 missing inputs, 49 negative controls, 50 open obligations | P4 to P8 separate earlier records from new checks. A failure to reconstruct a page has no implication for a mathematical theorem. |

### What is visible on the pages

I inspected color pages and grayscale overviews for the sensor guide
(physical pages 1–49), custody record (1–6), November foundations
(1–28) and October angular bound (1–8). I used Poppler at 84 dots
per inch for the normal pages. The final sensor correction affected
pages 2, 14, 15, 23, 38 and 40. I compared the earlier 49-page build
with the final rendering. These were the only different color and
grayscale pages and also the only different pages of raw extracted
text. I inspected the six new pages. A longer draft had displaced the
diagram and left a few lines alone on a new page. The final version
states the same joint observation requirement in fewer words. I also
examined larger views, including the sensor diagrams, text and
formulas on 4, 7, 14, 16, 17, 22, 26, 29 and 46, custody 1, 2 and 5,
foundations 1 and 24, and angular 4. The diagram labels are dense.
Read them at page width or enlarge them. A grayscale overview can
detect lost structure. It cannot certify every small glyph.

| Visual questions | Disposition for these four surfaces |
|---|---|
| Hierarchy, typography, grid, spacing, narrative order | The guide separates observation, choice and evidence. The three diagrams retain their cards. The custody diagram states the original order of events. Foundations has a landscape chart. The angular proof keeps its equation sequence. |
| Motif origin, coherence, restraint, palette identity, separation of pattern and data | The design comes from the two supplied changes and local assets. I retained the banners and patterns. A pattern carries no probability, error type or proof status. No color calibration was performed. |
| Labels independent of color, grayscale, search and order, print fidelity, A4 and fonts | Labels and signs remain explicit. P5 tests the label order. Physical pages 7 and 46 separate rounded net values from the reconstruction. The files report A4 and 71, 20, 28 and 10 embedded font entries respectively. Ghostscript rendered the files without a diagnostic. No physical press or screen-reader trial was made. |
| Link and action safety, repeatability, source separation, portable dependencies, normal and enlarged inspection | The publication reader checks the staged links. The guide and custody builders have exact local checks. The two other PDFs are supplied editions. P5 records rendering limits. Local font availability and version matter. Neither links nor an edition date establish archive permanence. |

Use the [scripts guide](../../scripts/README.md) for the tools.
The two commands below are separate. Give `--fixture` and the path
to either original JSON file to check the source observations too.

```sh
for mode in -IBS -OIBS
do
  python3 "$mode" scripts/check-placement-subsets.py --self-test || exit 1
  python3 "$mode" scripts/check-sensor-diagram-labels.py \
    output/pdf/pid-sensor-placement-and-galadriel-guide.pdf --self-test || exit 1
done
scripts/check-pid-sensor-placement-and-galadriel-guide-pdf.sh --exact
scripts/check-pid-sensor-placement-and-galadriel-guide-pdf.sh --cross-toolchain
scripts/check-post-publication-custody-pdf-self-test.sh
scripts/check-post-publication-custody-pdf.sh --exact
```

Both interpreter modes checked the two original files. The first
test rejects 19 changes. The second requires all 110 labels and 17
passages on the specified pages and exercises 45 refusals. The guide
check also tests the 39 import and substitution cases per mode and
the timing archive. A match after text normalization cannot catch
a wrong input shared by the report and its reader.

## P8. Why the hosted print job needs more time

The [first execution](https://github.com/sepahead/pid-rs/actions/runs/50822546226/job/156848604616)
on `620ecac` reported the last profile at 16:00:04 UTC on 21 December.
The 90-minute job limit interrupted cache handling seconds later.
The [second execution](https://github.com/sepahead/pid-rs/actions/runs/50822546226/job/157052247267)
started at 19:29:56 UTC. It hit the same limit without completing the
checks. A separate macOS job did not acquire a runner. Neither attempt
passed. Other print jobs took
[86 minutes 35 seconds](https://github.com/sepahead/pid-rs/actions/runs/50825921984/job/156860510367)
and [65 minutes 13 seconds](https://github.com/sepahead/pid-rs/actions/runs/50853886917/job/157109024378)
on earlier versions of these inputs. The first of those workflows was
cancelled elsewhere. The second finished successfully on its retry.
These observations include setup and cleanup. They are unsuitable for
estimating an algorithm's speed.

Only the [formal PDF job](../../.github/workflows/ci.yml) now allows
120 minutes. This leaves extra time for the five-pass sensor build and
a cold cache. It does not ensure a runner or a successful job. No
profile, timeout on an individual check, failure, coverage requirement
or diagnostic has been waived. The combined revision requires its own
complete hosted run.
