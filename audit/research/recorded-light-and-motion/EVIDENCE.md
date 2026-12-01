# Evidence for the recorded light and motion comparison

The empirical objects are two frequency tables of the same room, one for all timestamps and one for the five later recorded dates. We use three observed bits and a four-valued observed target. The two-source marginal treats the motion flags separately. The three-source computation inserts the recorded light bit as the first named source, and replaces both motion bits by zero at the same source positions. This is the measurable special case of the [sharp marginal result](../signed-motion-marginal-envelopes/README.md). The separate classification exercise predicts the recorded count using three group-frequency tables fitted only on the two earlier dates.

## Reproduce the numerical result

The following commands run from this directory with Python’s standard library. None requests a network connection. Each of the two computations reads the unchanged donor ZIP. The first uses the exact event source previously checked for the unknown-retained-reading theorem. The second reads the original table positions and derives the probability products itself. The saved scientific files, program identities, resource measures and output identities are bound by the [original returns](ORIGINAL-RETURN.json).

~~~
python3 -I -S -B recorded.py data/uci864-original.zip --details observed-details.json > observed-result.json
cmp observed-result.json RESULT.json
cmp observed-details.json DETAILS.json
python3 -I -S -B audit.py --self-test --powers observed-products.json
cmp observed-products.json EXACT-PRODUCTS.json
python3 -O -I -S -B audit.py --self-test --powers optimized-products.json
cmp optimized-products.json EXACT-PRODUCTS.json
python3 -I -S -B class_scores.py > observed-classes.json
cmp observed-classes.json LATER-CLASSES.json
~~~

* [RESULT.json](RESULT.json) holds every observed count, the 13 count and information fields for each of the two periods, all three forecast count arrays and paired loss. The source CSV digest binds to the recording. Each nonzero real quantity is enclosed between its numerators divided by one trillion, in nats. A pair of integer zeros denotes exact zero.
* [DETAILS.json](DETAILS.json) gives every before, after and old-minus-new mean at the 18 source rules in each table, their four marginal means, the recorded counts on every occupied joint key, the dates and class margins, fitted probabilities and hard-decision confusion tables. The plus sign in the named data field means disjunction of branches, while adjacent letters mean conjunction in one branch.
* [EXACT-PRODUCTS.json](EXACT-PRODUCTS.json) represents a positive rational by its prime exponents. A positive exponent contributes a numerator factor, a negative exponent a denominator factor, and an empty object is one. For an atom the rational is the exponential of its mean times the corresponding empirical row count. For a fitted score the rational is the product of the reciprocals of the fitted probabilities at the observed later classes. The paired product uses the quotient of the two whole products before taking a logarithm.
* [LATER-CLASSES.json](LATER-CLASSES.json) independently groups the fixed forecast scores by each observed target class. When a class has no later examples its mean is undefined and is stored as `null`. The file records 12 and 137 improvements at the two- and three-person targets, and five new mistakes at the empty target. These counts refer to paired labels on the exact same rows.

For each occupancy class with later observations, the table gives mean negative log loss in nats per row. Values are rounded to six decimal places. The linked class record gives the outward limits and all three hard-prediction counts. The one-person class has no later loss to average.

| Recorded people | Later rows | No sensor | Light | Light and motion |
|---:|---:|---:|---:|---:|
| 0 | 5,594 | 0.476577 | 0.307737 | 0.175015 |
| 1 | 0 | Undefined | Undefined | Undefined |
| 2 | 93 | 1.867628 | 1.306125 | 1.036861 |
| 3 | 201 | 2.151503 | 1.594061 | 1.167135 |

The original direct reference forms positive source-event products from arbitrary-precision numerator and denominator counts, reconstructs every signed atom on the finite lattice and bounds the natural logarithm by a positive odd-power series. The independently coded audit represents a rule by its set of accepted binary agreement patterns and orders two rules by inclusion of those sets. It accumulates small prime powers and performs inversion by adding or subtracting their signed exponents. Its individual logarithm enclosures use 45 odd powers after reducing each prime to the interval from one through two. For a reduced value $v$ and $z=(v-1)/(v+1)$, the remaining tail is bounded by $2z^{91}/(91(1-z^2))$. Each log-prime enclosure rounds outward onto the $10^{-30}$ grid before multiplication by its signed integer exponent. The final bounds must identify the same pair of endpoints on the $10^{-12}$ grid. Equality of the two independent numerical constructions is checked for 18 old, new and changed atoms in both periods. The three probability tables are also scored afresh row by row. Each prime-based replay lasted about 1.04 seconds and yielded only one memory sample. Its 245,760-byte observation does not establish the actual peak. The report gives the longer main program’s separately sampled resources.

The numerical checks preserve two split failures, the signed direction of the paired log-loss difference, two distinct nonempty ties, a uniform forecast on an empty group and the difference between a unit-count and an unsmoothed or incorrectly smoothed group. Changing the strictly positive light test to a nonnegative test changes the returned probabilities. This is a second implementation on shared data and published mathematics. It is model-assisted and shares machine and custody with the first. It supplies neither outside institutional review nor a new time-period confirmation.

## Source, calibration and decisions

The defining finite event and signed Möbius inversion are from Makkeh, Gutknecht and Wibral. Earlier project work gives the original 16 motion–count cells, its simple presence rule and the signed-atom ceiling, even without recorded light. The companion study determines the sharp minimum under all compatible retained readings, including a constant. Those are prior results. Here light is specified, the two atom changes are computed and tied to two explicit periods, and a decision with the same recording has a paired four-class evaluation. No earlier software or publication is relabelled as validation for this design. [MGW v5](https://arxiv.org/abs/2002.03356v5) · [Information order](https://arxiv.org/abs/2008.09535v2) · [Donor identity](data/README.md)

The training data and raw recordings were already available and the companion marginal had been inspected. This one-candidate protocol fixed the light threshold, fit dates, source order, smoothing, tie rule and two comparison goals before the current author received its outcomes. All three fitted models had to be reported regardless of score. Independent-first design readers shared the recording, published source and questions. Their initial issues included concurrent rather than future classification, imbalanced class counts, episode weighting, previously unseen groups, four positive forecast probabilities and dependence across rows. The design compared no new calculation, the old marginal, constant and target-copy completions, a single fixed binary light reading, full-valued light, fitted quantiles, learned classifiers, smoothed fixed tables, ordered or shuffled splits, Shannon measures, a binary presence target and independent-row uncertainty. Only the fixed measured completion and chronological four-class comparison were executed. The separate operator obtained a third identical complete result from the original recording. Its source and the two implementations here share the fixed scientific definitions and the same data.

A recorded light value is a covariate. A zero can have multiple physical causes and supplies no calibration of the sensor. No later data were used in the fitting rule, but this already public single room and the preceding use of its records do not supply candidate-inaccessible evaluation. The 294 later rows with nonzero occupancy are all on the same date. Timing, missing independent rooms, stable labels, repeated episodes and future availability constrain interpretation. The chosen models compare light with no sensor and both motion bits plus light with light alone. The reverse forecasting question, adding light to a motion-only model, requires a different fit. A decision maker interested only in the given classification loss can use the forecast counts directly.

## Two-sided tolerance at the retained light atom

The first six-page edition already contained all 18 before, after and change values for each period. A subsequent reading selected the singleton light atom to demonstrate why testing two shared positions leaves the other positions open. This is a retrospective illustration from the same recording. At the illustrated tolerance an atom passes precisely when its change in nats lies in the closed interval $[-1/20,1/20]$.

For an occupied row let $E_X$ mean that the other row matches on light, and let $E_g$ mean that it matches on light or matches on **both** motion bits. Every rule strictly below singleton light lies at or below the rule for $E_g$. Subtracting that rule’s mean signed redundancy from the one for $E_X$ gives the original light-only atom. After recoding, $E_g$ is certain and its signed redundancy is zero. The joint distribution of light and target stays the same, so the change before minus after is minus the original mean signed redundancy of $E_g$. This is the retained-singleton argument from the [October allocation report, Step 2](https://github.com/sepahead/pid-rs/blob/287a2857269102eac6b17b0a7d752d7b2b67b4cd/audit/archive/retained-worktree-fragments-20261113/payload/shared-pending-v1/output/SXPID_ALLOCATION_L1_BOUND_2026_10_12.md.txt#L120-L133).

For a hand calculation, use the 4,017 later observations with three zero sensor bits and zero people. In the lower-rule event 5,649 of 5,888 later observations match, including 5,590 empty-room observations. The target occurs 5,594 times. The signed probability ratio for this anchor is $5888\times5590/(5649\times5594)=16456960/15800253$. It enters the signed mean with weight $4017/5888$. Each of the other 13 occupied keys contributes its own count and ratio.

Run the direct check from the study directory. Its input is the 64 reported training and later counts. All rows come from their cellwise sum. For each period the program counts both events against each occupied anchor, weights their log ratios by the observed multiplicities, and compares the exact prime exponents with the original full inversion. It reuses the original prime factor and log-enclosure code. Its tests include the wrong conjunction, reversed difference, an upper-only tolerance test and equality at each tolerance endpoint. Both original scored studies retain their results and their reported costs. [Direct event-sum code](check_tolerance.py) · [Exact output](TOLERANCE-RETURN.json)

~~~
python3 -I -S -B check_tolerance.py > observed-tolerance.json
cmp observed-tolerance.json TOLERANCE-RETURN.json
python3 -O -I -S -B check_tolerance.py > optimized-tolerance.json
cmp optimized-tolerance.json TOLERANCE-RETURN.json
~~~

## Render and check the report

~~~
python3 -I -S -B draw.py figures
python3 -I -S -B check_figure.py
python3 -I -S -B build.py --write-body
python3 -I -S -B build.py --output ../../../output/pdf/recorded-light-and-motion.pdf
~~~

The first adverse figure check tried to reverse the old, new and change triplet for the second whole-record shared atom. Its old and change values coincide because its recoded value is exactly zero. Reversal made no change, and that checker correctly refused to count the attempted mutation as successful. The selected version replaces the change by the other rule’s value and requires the bytes to differ before testing. Both modes reject that actual alteration, a changed tally, a changed scale and a mistyped printed decimal.

The vector graphic names both shared atoms and the scale and unit of every number. It shows observed quantities using approximate decimal labels and contains a textual description. The native source uses the repository’s shared TeX styles and fonts, the included searchable vector, Pandoc and LuaLaTeX. When the study is stored separately, add `--assets-root` followed by the original repository path to the last command. The builder requires matching final passes, rejects missing glyphs, overflow and incompatible PDF inclusion, and keeps the extracted code and source distinct. Numerical replay has no PDF-tool requirement. [Actual report](../../../output/pdf/recorded-light-and-motion.pdf) · [Chart source](draw.py) · [First six-page publication and physical reading](PUBLICATION-RETURN.json) · [Revised six-page physical reading](TOLERANCE-PRINT.json)

**Citation.** Sepehr Mahmoudian (2026), *What a recorded light level adds to a motion comparison*. Include the exact repository commit or release, the defining method paper and the original UCI dataset. [CITATION.cff](../../../CITATION.cff)
