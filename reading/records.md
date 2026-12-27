[Previous · Start with one observation](start.md) · [Guide](../MATHEMATICAL_RESULTS_GUIDE_CURRENT.md) · [PDF pp. 7–18](../output/pdf/mathematical-results-guide-current.pdf) · [Next · Definitions, earlier work and project additions](methods.md)

# Neurons, robot records and numerical checks

Compare correct answers and probability forecasts. See why a count and a real probability need different checks.

[Definitions and a worked example](start.md)

---

## A stored bit on 651 neuron simulation settings

Shai and colleagues stimulated two parts of one simulated neuron. The lower branches (basal) received 0 to 300 requested inputs in steps of ten. The upper branches (tuft) received 0 to 200 in steps of ten. Give all $`31\times21=651`$ settings equal weight. Each setting describes the same simulated neuron. There are no independent repeats here. A spike is an output pulse. Class 0 contains settings with no spikes. Class 1 has one or two spikes and class 2 has three or four. Width 100 means to keep only the integer part of each input count divided by 100. Keep a third reading, a bit labelled “flag” in the figure. It is one if the original basal count exceeds the original tuft count and zero otherwise. [Original control data and study](../audit/research/dendritic-stimulus-resolution/EVIDENCE.md)

**Keep the bit?** Choose a most frequent class for each stored pair. Adding the bit leaves **486 of 651** correct. For example, consider the settings with both counts between 100 and 190 inclusive. Of these 100 settings, 70 give three or four spikes. Splitting on the bit gives 31 of 55 for zero and 39 of 45 for one. That class still wins both times. The bit adds **0.011554 nats** of conditional mutual information across the grid. The figure gives the five terms from page 5 with the bit as input three. “Basal with flag” requires both to match. For “Shared by the two input–flag pairs”, either the basal and flag pair or the tuft and flag pair must match. Each value is rounded separately.

![Mean signed contributions and Williams–Beer values for the five positions at input width 100.](../assets/figures/five-contributions.png)

[![Zoom in](../assets/zoom.svg)](https://raw.githubusercontent.com/sepahead/pid-rs/main/assets/figures/five-contributions.png) Mean signed contributions and Williams–Beer values for the five positions at input width 100. [Original figure](../audit/research/dendritic-stimulus-resolution/figures/five-contributions.svg)

MGW give **−0.059624 nats** to the bit alone. Four positive terms offset it. Williams and Beer give all the gain to matching all three and zero to the other four. For a separate prediction test, leave out one basal level at a time. In a second test leave out one tuft level at a time. Train on all other levels and score only the omitted settings. Add one training count per class in each group. Predict the most probable class and break ties in favour of the lowest label. At width 100 the bit reduced both mean log losses, yet correct counts fell from 465 to 464 and from 461 to 454 out of 651. At width 50 both losses rose. [All five values and prediction results](../audit/research/dendritic-stimulus-resolution/README.md) · [Report](../output/pdf/dendritic-stimulus-resolution.pdf)

---

## Force and torque in the robot failure records

The instrument records force and torque along its own $`z`$ axis. For one episode use the 15 equally spaced readings of each quantity. Write $`x_i`$ for reading $`i`$ of one quantity, in time order. The fitted straight line with an intercept has slope $`\sum_{i=1}^{15}(i-8)x_i/280`$ per sample step. The mean index is 8 and the sum of squared index differences from 8 is 280. Use the two signs (negative, zero or positive) as the sources. The target is the outcome label in that task. Divide each joint count by the task total. [Donor records and construction](../audit/research/robot-wrist-slope-signs/EXPOSITION.md)

Learning problem 4 (LP4) describes the approach to releasing the part. Learning problem 5 (LP5) describes motion with a part. All 117 LP4 measurement records also occur in LP5 when compared across all six channels. These are two questions about overlapping measurements. They cannot provide independent replications.

In **LP4**, four ways to predict the most frequent class give **72 correct out of 117**. These use the overall class counts, force alone, torque alone and both signs. Conditional mutual information measures the **0.017518 nats per episode** that force adds given torque. How much of that total is unique to force depends on the decomposition. Williams and Beer's minimum uses force in each of the three target classes. Its force-unique contribution is exactly **zero**. MGW assigns **−0.000415 nats** to force alone and **+0.017934 nats** to the joint-only position. Before display rounding, their sum is about 0.017518341 nats. The printed terms sum to 0.017519.

In **LP5**, the overall class counts give 47 correct out of 164, force gives 49, torque gives 47 and both signs give 52. Here torque is the class-specific Williams–Beer minimum for each of the five classes. Its torque-unique contribution is exactly **zero**. MGW assigns **−0.000804 nats** to this position. The comparison uses the same episode labels and source grouping. To evaluate a future failure classifier, specify its training and test episodes and score its predictions. [Five task tables and exact class-specific comparisons](../audit/research/robot-wrist-slope-signs/imin-comparison.json) · [Report](../output/pdf/robot-wrist-slope-signs.pdf)

---

## Two perfectly predicted targets with identical subset entropies

In an example with random errors (called RndErr by Makkeh, Gutknecht and Wibral), a noisy source has negative unique information balanced by positive synergy. The other source gives the target exactly. The two matching cells in Finn and Lizier’s original table have probability 3/8 each, and the mismatches have probability 1/8 each. [MGW §VI.C, Table III](https://arxiv.org/pdf/2002.03356v5#page=11) · [Finn–Lizier §5.4](https://doi.org/10.3390/e20040297)

In the project’s two tables below, the target copies the first source, the second is constant and the third labels the columns. Each table has four equiprobable occupied cells. Either target can be predicted perfectly from its first source. The third adds zero conditional information.

![Four observations in each of two counted tables with identical Shannon subset entropies.](../assets/figures/copy-target-counts.png)

[![Zoom in](../assets/zoom.svg)](https://raw.githubusercontent.com/sepahead/pid-rs/main/assets/figures/copy-target-counts.png) Four observations in each of two counted tables with identical Shannon subset entropies. [Original figure](../audit/research/categorical-third-source-budget-sharpness/figures/copy-target-counts.svg)

Both tables have row and column totals $`(1,2,1)`$. Delete the constant and identify the copied labels. Each subset then contains neither variable, the first alone, the third alone or both. Thus **all 16** subset entropies agree.

Five positions require the third source in every alternative group. Adding their signed means gives zero. In the September pid-rs report, equation (19) gives nonnegative synergy per cell in the two-source case. Equations (28)–(29) use the example with random errors. For our three sources, the sum of absolute values of the five signed means is **one-half ln(4/3)** nats in the first table and **zero** in the second. For any finite table under these assumptions, all five vanish exactly when every occupied cell is alone in its row or alone in its column. The same entropies can therefore give different sums. For a mismatch in the earlier example, the informative joint-only factor is $`(1/2)^2/[(1/8)(7/8)]=16/7`$. The MGW caption for Table III in version 5 prints $`16/17`$. This is a [project reading of the source](../audit/research/categorical-third-source-budget-sharpness/independent/copy-target/PRIOR-EXAMPLE.md). Confirmation by the authors remains open. [Earlier two-source factorization and example](../audit/evidence/finite-target-copy-mgw-synergy.md) · [Proof for finite tables](../audit/research/categorical-third-source-budget-sharpness/independent/copy-target/COPY-TARGET.md) · [Worked signs and alternatives](../audit/research/categorical-third-source-budget-sharpness/independent/copy-target/SIGNIFICANCE.md) · [Report](../output/pdf/categorical-third-source-budget-sharpness.pdf)

---

## A software check on measured force and torque

Return to the **same 117 LP4 episodes**. Change the question. Set the first source to the force-trend sign, the second source to a constant and the third to the torque-trend sign. Make the target a software copy of the first source. Force alone then predicts this target in **117 of 117** episodes. The added conditional mutual information from torque is exactly zero. These numbers concern the copied force sign. The preceding LP4 failure-label result uses the donor's recorded diagnoses.

The project takes the sign of the least-squares slope fitted to all 15 axial readings in an episode. The donor's published trend rule compares the averages of the first five and last five readings. Using the project's rule, the force-by-torque counts are 52, 25, 23 and 17, in row order down then up and column order down then up. Each of the four occupied cells shares its row and its column. The preceding support test therefore requires nonzero contributions even though their signed sum is zero. [Original feature, Eq. 23.3](https://doi.org/10.1007/978-1-4615-5725-8_23) · [Data and two count calculations](../audit/research/robot-wrist-copied-target/README.md)

![Signed contributions for a target that copies the force-trend sign in the 117 records.](../assets/figures/force-copy-atoms.png)

[![Zoom in](../assets/zoom.svg)](https://raw.githubusercontent.com/sepahead/pid-rs/main/assets/figures/force-copy-atoms.png) Signed contributions for a target that copies the force-trend sign in the 117 records. [Original figure](../audit/research/robot-wrist-copied-target/figures/force-copy-atoms.svg)

The torque-only mean is **−0.244337 nats per episode**. The force-with-torque mean is **+0.244337**, and the other three relevant means are exactly zero. Their signed sum is zero and the sum of their absolute values is **0.488674 nats**. A program that sets every torque-dependent mean to zero when conditional mutual information vanishes would pass the prediction check and fail this measured count-table check. Two separately implemented calculations read the raw observations. The Rust comparison checks all ten values returned by the two decompositions. [Recorded evidence and numerical limits](../audit/research/robot-wrist-copied-target/EVIDENCE.md) · [Report](../output/pdf/robot-wrist-copied-target.pdf)

---

## What a fitted quantizer fixes

The direct categorical functions accept finite state labels. A fixed physical rule can supply them, such as the sign of a sensor change. [Eight observations with fixed labels](../audit/evidence/fixed-categorical-coding/README.md)

A **quantizer** assigns each raw observation a categorical label. A fitted quantizer depends on the training data. The map must be measurable using only the training information and its current raw input. After conditioning on training, this fixes the map. The evaluation rows must then be conditionally independent and identically distributed for the stated convergence result. Independent held-out rows are one way to meet the premise. Pooling outputs from different fitted maps leads to a different question. [Convergence theorem and conditional counterexamples](../FINITE_ALPHABET_PLUGIN_CONVERGENCE.md)

Let $`Q`$ be the fitted map, $`W`$ one raw evaluation row and $`P_Q`$ the conditional law of $`Q(W)`$ given training. The categorical estimate targets the chosen quantity of $`P_Q`$. Nonlinearity matters. For example, if separate training outcomes select opposite constant labels for every variable, each conditional law has zero entropy. An equally weighted mixture of the two point masses has entropy $`\ln 2`$ nats.

The policy for out-of-range rows matters too. Write $`\eta`$ for the conditional probability of rejection on one row. Conditional independence gives $`(1-\eta)^n`$ for success on all $`n`$ rows. When $`\eta>0`$, that probability tends to zero. A declared rejection-sampling rule can target the conditional law of successful rows. Clamping is a different specified map. At identical fitted edges both policies give exactly the same labels whenever the evaluation row lies in range, including the endpoints. [Fitted-map and policy assumptions](../FINITE_ALPHABET_PLUGIN_CONVERGENCE.md)

## When an absolute-value optimization clips its answer

Before and after a change of source labels, the study compares the information assigned to each node. Let $`d`$ be its signed change in nats. The optimizer maximizes a sum of modeled magnitudes $`t\geq0`$. A binary variable chooses a sign. For $`|d|\leq M`$, the two bounds at that sign give $`t\leq|d|`$ and $`t\leq M-|d|`$. Here $`M`$ is a nonnegative constant in nats. The true magnitude fits exactly when $`M\geq 2|d|`$.

Let source two copy a target uniform on four symbols. Sources one and three are constant. Before recoding, the only nonzero atom is $`\ln4`$ nats at the node whose only group is source two. Five cumulative values contain this atom. In each of their nodes, every group includes source two. A group of constant sources would match all four rows.

Recode all sources to constants. All cumulatives and atoms are then zero. Thus the only nonzero magnitude is $`|d|=\ln4`$. The old rule used $`M=\ln4+1`$ nats, so its second bound forces $`t\leq1`$ nat. This explains how the modeled maximum falls below $`\ln4`$.

In general, let $`B`$ be the sum of four entropies: the joint source entropy and its conditional entropy given the target, both before and after recoding. Let $`L`$ be the original joint source–target mutual information minus its recoded value. Then $`M=B+|L|`$ suffices throughout the optimization. On the 30 archived distributions $`|L|<0.106`$ nat, so their choice $`M=B+1`$ nat suffices. Exact certificates for the reported numerical maxima remain open. [Sign constraints, example and proof](../audit/evidence/source-partition-sign-margin-2026-11-19.md) · [Source-partition study](../audit/research/source-coupling-compression/EXPOSITION.md)

---

## Reconstructing integer counts from one byte string

A **key** contains three labeled source states and one target state. A state is an ordered array of tokens. A **canonical** encoding assigns one spelling to each admitted table. The input rows have positive integer counts, distinct keys and the specified increasing order. An encoder $`E`$ writes the table $`T`$. A reader $`D`$ parses a byte string $`b`$ that obeys the grammar. [Original input specification](../claims/SX-CERTIFIED-AVERAGED-PID3-001/bindings.md)

Each state has one to 64 tokens from the specified American Standard Code for Information Interchange (ASCII) character set. The grammar admits one to 1,024 occupied rows. A count has at most 4,096 decimal digits and the total count has at most 8,192 binary digits. The complete input, including its terminal line feed, has at most four mebibytes, or 4,194,304 bytes. These are mathematical domain restrictions and file limits.

The project proof gives both identities

```math
D(E(T))=T,\qquad E(D(b))=b.
```

Each token excludes quote and backslash, so the closing quote marks its end. A decimal count has a nonzero leading digit and a unique expansion in base ten. The remaining punctuation and fixed member order locate every array, field and row. Finally the reader verifies distinct increasing keys, the declared bounds, and the single terminating line feed. Reading equal encoded words therefore returns equal labeled integer tables. These facts concern this particular grammar. JavaScript Object Notation (JSON) allows multiple spellings for equivalent data. [Proof and reference reader](../audit/research/categorical-count-table-encoding/README.md) · [JSON standard](https://www.rfc-editor.org/rfc/rfc8259)

A proper prefix precedes its longer state. For example, `["A"]` comes before `["A","A"]` in the required table order. Comparing these arrays after encoding instead compares a closing bracket with a comma. The comma has the smaller ASCII value, so this byte comparison reverses the intended order.

For the separate finite check, each of the four state positions takes one of three values: `["A"]`, `["A","A"]` or `["AA"]`. This gives $`3^4=81`$ keys. A table uses one or two distinct keys, and each count is 1, 9 or 10. The number of labeled tables is

```math
81\cdot 3+\binom{81}{2}\cdot 3^2=29{,}403.
```

All 29,403 emitted words were distinct and the tested readers recovered the corresponding tables. Prefixes and the transition from one decimal digit to two are both exercised. The written two-sided argument applies to the specified positive-input language. The examples cover neither all input bytes nor all field values. The full three-source certificate additionally requires an output schema and its scientific correspondence. [Certificate obligations](../claims/SX-CERTIFIED-AVERAGED-PID3-001/obligations.md)

---

## What the 22 checked count statements establish

There are three named sources. The source and target labels can have arbitrary types with decidable equality. The counts sum over a finite set of row indices. Each index has a natural-number weight, three source labels and a target label. Choose any reference index (the key) and a family of source collections. The **source event** holds at a row when all sources in at least one collection match their labels at the key. A Boolean disjunction of these conjunctions tests the same event. [Formal definitions, declarations and replay](../audit/research/three-source-alphabet-counts/README.md)

Write $`N`$ for the total weight, $`U`$ for the source-event weight, $`T`$ for the target-match weight and $`V`$ for the weight of their intersection. These symbols denote counts on this page. Nonnegative weights and event inclusion give

```math
V\le U\le N,\qquad V\le T\le N.
```

If the family is nonempty and the key belongs to the summed index set, its row contributes its own weight to $`V`$. A positive weight at that key therefore makes all four counts positive. Lean is a system for checking formal proofs. Stock Lean 4.34.1 compiled and replayed 22 theorem types about counts, order and the Boolean representation. The replay loaded compiled imports. Loading them did not repeat every inference in each imported proof. The definition comparison covered nine pairs and one auxiliary definition. Paper correspondence, Rust and floating-point refinement, the original Lean 4.33 protocol and human review remain open. [Exact checked scope](../audit/research/three-source-alphabet-counts/README.md)

A separate proof checks both assertions in the archived count test W02. The first is the literal true. The second denies that exactly 18 of the 128 families of the seven possible branches are valid **and** that 18 listed codes are distinct. Both conditions hold, so the second assertion is false on every assignment. The test omits the separate check that every listed code represents a valid family. [Count, source and checked proof](../audit/research/three-source-w02/README.md)

## Rust implementation and computational cost

The bootstrap entry point is `experimental::pipelines::block_bootstrap`. The study enabled the Cargo feature `experimental-pipelines` and disabled default features. Each replicate calls the stable categorical function `discrete_sxpid2_averaged`. The driver evaluated the statistic on 3,200 four-row replicates across 16 ordered samples. Fitted-quantizer cost includes fitting and applying the map before computing the categorical functional. The reference byte reader is written in Python, and the arbitrary-alphabet statements are Lean proofs. The source-partition optimizer is an exploratory offline Python calculation. These proofs and finite observations provide no production latency or sampling-calibration guarantee. The reports give exact inputs, limits and source routes. [Copy-study cost](../FINITE_COPY_BOOTSTRAP_COVERAGE.md) · [Engineering cost reference](../RUST_IMPLEMENTATION_AND_COST.md)

---

## When rounding changes a normalized degree

Mutual information measures how much observing sources reduces uncertainty about a target on average. Let $`m`$ be the number of sources and $`J>0`$ their joint mutual information with the target, in nats. The average degree of redundancy sums the mutual information from each source alone and divides by $`J`$. The average degree of vulnerability sums the losses in joint information when each source is removed and divides by $`J`$. For one common finite distribution, including an empirical one, both degrees lie in $`[0,m]`$. Using the whole source tuple as target gives the two source-only entropy ratios when the joint entropy is positive. Binary64 is the 64-bit floating-point format in the IEEE 754 standard. It stores one sign bit and 11 exponent bits. A normal value has 53 bits of precision. Rounding each exact mutual information once to its nearest binary64 value, with ties to even, preserves order and nonnegativity, though $`J`$ can round to zero. A limit above the numerical floor can still round to it. Separately fitted estimates can violate the bounds. [Defining equations](https://arxiv.org/abs/2504.15779v1)

Three individual mutual information values of $`1/16`$ nat each and $`J=10/16`$ nats give the exact redundancy degree $`3/10`$. Earlier Rust code returned the next binary64 value above its nearest representation. The corrected functions round the ratio and its original-unit numerator independently. On a 64-bit target, each fixed accumulator array has 34 words and work grows linearly with $`m`$. Across 184 fixed calls, the earlier code differed on 41 reports. The corrected code matched all seven fields on every call. These calls test supplied numbers. A population law realizes the worked inputs. Page 6 shows why integer counts cannot give these exact inputs. They can reproduce the rounded inputs. [Arithmetic, examples and Rust cost](../audit/research/normalized-shannon-arithmetic/README.md) · [Hosted observations](../audit/evidence/normalized-shannon-reports-2026-11-20/receipt.json) · [Integer-exponential proof](https://doi.org/10.3931/e-rara-101019)

## What six three-source certificates establish

The six tables are the negative, unit and weighted cases, the negative case after relabeling or source permutation, and the unit case after doubling its counts. Each table has two to five occupied rows. Dividing their counts by the total gives its empirical distribution. The decomposition uses the 18 nonempty families of pairwise incomparable nonempty source subsets. One family asks whether source two or source three matches the row. A family’s cumulative value includes contributions from all families below it in the shared-exclusions order. Subtracting those contributions gives its atom. Each cumulative value and atom has informative, misinformative and signed net components. For all 648 named coordinates (108 per table), a second calculation recovered the exact rational product $`Q`$ and enclosed its value $`\ln(Q)/N`$ in the reported interval, where $`N`$ is the total count. Every nonzero such coordinate is irrational in nats. Each interval was at most $`2^{-160}`$ nats wide.

In the negative case, the atom for a match on source two or three has $`Q=9/16`$ and signed value $`\ln(9/16)/3`$ nats. The weighted table has a constant target and all 36 net values are zero. The transformation and constant-target checks covered 360 relations. Direct event comparisons grow quadratically in the occupied row count. Product and logarithm costs also depend on bit length and precision. The producer declared heap plans of 42,212,880 to 42,611,592 bytes for these six tables. These checks start from six cases. Later proofs cover the mathematical count reader, the 108 real means and the intervals in a correctly typed report. See pages 31–37. One input can have several valid interval reports. A single prescribed encoding for each report does not imply a single report per input. The output reader, writer, independent check, file identities and correspondence with compiled Rust still need separate evidence. [Tables, exact values, resource bounds and scope](../audit/research/three-source-six-certificate-observations/README.md)

---

## What four field lemmas and 65 fixed solver queries establish

A categorical state table lists occupied rows and their positive integer counts. To obtain the empirical law, divide each count by the total count. An average weights each occupied row by this fraction. The input has three named source states and one target state. A state contains a sequence of text tokens. A token contains 1 to 128 bytes from a 66-character alphabet. The file places a quotation mark before and after each token.

For this field, the project defined a reader and writer in Lean. The stock checker verified four statements about the token. The reader consumes the exact written token and leaves every following byte in place. A successful read returns only an admitted token and its exact following bytes. The read therefore has an exact inverse on these words, and its split is unique. For the bytes spelling a quoted letter A followed by a comma, the reader returns A and leaves the comma. The enclosing row grammar still has to read that comma. A separate check tested all 256 individual byte values. Ten complete input and certificate pairs passed their finite checks. The general claim that the full certificate program accepts exactly the right files remains open. [Four statements and complete examples](../audit/research/categorical-state-token/README.md) · [Illustrated token report](../output/pdf/categorical-state-token.pdf)

A second study asks whether the premises of 22 earlier logical checks actually have examples. A **premise** is an assumption put into a logical statement before its conclusion. A **solver** tests whether given conditions can hold together. The 65 fixed assignments made the recorded premises true in 44 cases and false in 21. Three premises were the constant true and could not fail. In one four-cell example the total count is 10. Six observations match the source event, five match both the event and the target, nine match the target, and the chosen cell has count two. A stock solver reproduced all 65 original responses. Four additional inputs check a second example and three changes to it. This tests the assumptions on listed inputs. The original statements and their proof records have their own scope. [Source assumptions, false inputs and complete solver record](../audit/formal/three-source-original-premises/README.md)

---

## What three nested sensor readings can tell us

Suppose each fine reading determines its middle reading, and each middle reading determines its coarse reading. Use only the joint category tuples with positive probability. The target may have any distribution on these tuples. For example, a three-bit sensor can report its first bit, its first two bits and all three bits. Check this relation in recorded data by grouping rows by the fine label and looking for conflicting middle labels. Repeat the check for middle and coarse labels. A conflict disproves the map on those rows. A device specification or an assumption on population support is needed to extend an observed map to new readings.

Under these assumptions, each match event in the finite shared-exclusions method equals a match at one of the three resolutions. An **atom** is the part left at a node after removing the contributions from all lower nodes. Only three of the 18 nodes can carry nonzero atoms. With the labels ordered from coarse to fine, these nodes match at least one of all three labels, at least one of the middle and fine labels, or the fine label alone. At each level, the mean informative atom measures the uncertainty in the new label given the previous one. The mean misinformative atom measures the uncertainty left given both the previous label and the target. Their difference gives the extra mutual information about the target. Start with a constant previous label. For counted data, weight each occupied row by its count divided by the total.

For two readings, subtract the mean informative value for matching either label from that for matching the coarse label alone. For a table of $`N`$ observations, this difference is $`(\ln G)/N`$, where $`G`$ is a positive rational product of count ratios. A valid map has $`G=1`$. In the figure, keys `01`, `02` and `04` name the coarse, middle and fine source, respectively. A plus sign joins alternative matches. For example, `02+04` requires a match of the middle or the fine label.

![Three resolutions of one reading and the least product for a failed map](../assets/figures/partitions-and-margin.png)

[![Zoom in](../assets/zoom.svg)](https://raw.githubusercontent.com/sepahead/pid-rs/main/assets/figures/partitions-and-margin.png) Three resolutions of one reading and the least product for a failed map [Original figure](../audit/research/nested-categorical-sources/figures/partitions-and-margin.svg)

For four observations, the least product for a failed map is $`256/27`$, $`8/3`$ or $`9/4`$ with exactly one, two or three occupied fine labels, respectively. With four occupied fine labels, a failure is impossible. Direct grouping tests the map. The products also test an implementation and identify its nonzero information components. [Proof, assumptions and worked examples](../audit/research/nested-categorical-sources/EXPOSITION.md) · [Illustrated report](../output/pdf/nested-categorical-sources.pdf)

---

## How wide can a certified logarithm interval be?

For one information coordinate, multiply its positive rational row factors. Raise each factor to its row count before multiplying. Call this product $`Q`$ and the total count $`N>0`$. Its exact mean is $`(\ln Q)/N`$ nats. Comparing $`Q`$ with one gives the sign. To bound the magnitude, the verifier returns two multiples of $`2^{-p}`$ that contain the mean. One **output grid unit** is $`2^{-p}`$ nats. The seven allowed values of $`p`$ are 256, 384, 512, 768, 1024, 1536 and 2048.

The calculation uses 24 extra internal bits. It reduces the logarithm to an odd-power series at an argument between zero and one third. It rounds the lower terms down and the upper terms up. For a positive argument, it adds one internal unit to the upper sum for the omitted terms. At four internal bits and argument $`1/3`$, the upper endpoint increases from 15 to 16 in units of $`1/16`$. The left panel shows the three retained terms. The right panel uses a scalar product $`Q=1+2^{-2048}`$ with $`N=1`$. Both displayed intervals contain the exact value. Only the wider interval contains both endpoints computed by the verifier.

![Rounded partial sums and two intervals for the same scalar logarithm](../assets/figures/intervals.png)

[![Zoom in](../assets/zoom.svg)](https://raw.githubusercontent.com/sepahead/pid-rs/main/assets/figures/intervals.png) Rounded partial sums and two intervals for the same scalar logarithm [Original figure](../audit/research/signed-log-certificate-enclosure/figures/intervals.svg)

For all 108 coordinates of an admitted three-source categorical table with up to 1,024 occupied rows, the verifier's width is at most **two output grid units** at every allowed precision. One occupied row gives zero width. Two rows suffice to attain the bound at each precision. For example, copy a binary label to all three sources and the target. At 256 bits, use counts 833 and 907. For the first source alone $`Q=1740^{1740}/(833^{833}\cdot907^{907})`$. Its mean has an interval two grid units wide. These are bounds on arithmetic for a specified table. Sampling uncertainty needs its own model. Thirteen stock Lean proofs cover the finite sum. Nine further declarations check the final signed rounding under stated integer assumptions. [Interval proof and assumptions](../audit/research/signed-log-certificate-enclosure/EXPOSITION.md) · [Worked examples and source files](../audit/research/signed-log-certificate-enclosure/EVIDENCE.md) · [Illustrated report](../output/pdf/signed-log-certificate-enclosure.pdf)

---

## How does rounding change a signed interval?

A verifier can store its two raw endpoints as integers, including negative integers. Let $`l`$ be the lower numerator and $`u`$ the upper numerator, with $`l\leq u`$. Let $`d>0`$ be the integer number of numerator units in one output unit. A floor rounds down to an integer. A ceiling rounds up. The returned endpoints are $`\lfloor l/d\rfloor`$ and $`\lceil u/d\rceil`$.

Write $`s=l-d\lfloor l/d\rfloor`$. This remainder satisfies $`0\leq s<d`$, even for a negative lower endpoint. Subtract the lower endpoint from the upper one. The width, in output units, is

```math
W=\left\lceil\frac{s+u-l}{d}\right\rceil .
```

For an integer gap limit $`h\geq0`$, the greatest width among pairs with $`u-l\leq h`$ is $`\lceil(d-1+h)/d\rceil`$. Take $`l=d-1`$ and $`u=l+h`$ to reach it. Thus a raw gap of at most $`d+1`$ guarantees $`W\leq2`$. The next integer gap can give width three. For $`d=4`$, the raw numerators $`[3,9]`$ give endpoints $`0`$ and $`3`$.

Suppose a producer submits an ordered pair of output-grid integers $`a\leq b`$. If the raw interval $`[l,u]`$ intersects $`[ad,bd]`$ and $`u-l\leq d`$, the enlarged pair $`[a-1,b+1]`$ contains both returned endpoints. With $`d=4`$, the raw pair $`[-5,0]`$ intersects the producer pair $`[0,0]`$. Its gap is five. Its lower endpoint rounds to $`-2`$, outside the enlarged interval $`[-1,1]`$.

For the count-table verifier, $`d=N2^{24}`$ for total count $`N\geq1`$. A separate argument about the counted data supplies $`u-l\leq1385(1+80N)`$ when the input has up to 1,024 occupied rows. Nine stock Lean declarations include the deduction from this integer bound to $`u-l<d`$ and $`W\leq2`$. The real logarithm identity, the input bound and the relation to the program each need their own evidence. [Exact statements and stock replay](../audit/research/signed-log-certificate-enclosure/grid/README.md) · [Proof, worked inputs and scope](../audit/research/signed-log-certificate-enclosure/EXPOSITION.md)

Mathlib, the Lean mathematics library, supplies two inequalities for the sum of odd powers at $`0\leq x<1`$. On Linux the stock compiler and a fresh checker accepted both declarations. The project derives a sharper bound from two successive sums. For $`\ln 2-2/3`$, one more term reduces the interval width from $`1/324`$ to $`1/4860`$ before rounding. [Exact statements, worked interval and all three runs](../audit/formal/real-log-library-read/HOSTED-RESULTS.md)

---

[Previous · Start with one observation](start.md) · [Guide](../MATHEMATICAL_RESULTS_GUIDE_CURRENT.md) · [PDF pp. 7–18](../output/pdf/mathematical-results-guide-current.pdf) · [Next · Definitions, earlier work and project additions](methods.md)
