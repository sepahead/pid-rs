# Mathematical results guide for December 2026

**Sepehr Mahmoudian · 26 December 2026**

Can a robot use a collision label to recover the position of a part? Two records of the same 47 transfers disagree even after the best change of names. Start with the calculation on pages 105–107. Page 162 ranks five applications. Pages 2–5 compare neural responses and robot records. Read pages 26–32 for exact signs, 49–73 for matching and decisions, 74–81 for neural bounds, 82–93 for synergy and cost, 94–113 for labels and spike delivery, and 114–161 for brain recordings. Pages 163–178 test sensor choices and proofs. Pages 179–202 explain exact zeros and tiny values. Page 203 explains coverage. Pages 204–232 give the limits of 98 statements. Pages 233–240 bound a sensor change. The [revised foundation guide](MATHEMATICAL_FOUNDATIONS_2026_11.md) and its [28-page PDF](output/pdf/mathematical-foundations-reader.pdf) define the types of rows used in these calculations.

## Reading the results

A **source** is an input. A **target** is the quantity to predict. A **law** assigns probabilities to outcomes. An **empirical law** uses relative counts. With true probabilities, mutual information is the average saving in log loss from using the readings. Log loss is minus the natural logarithm of the probability of the true label. Partial information decomposition (PID) splits the saving into contributions called **atoms**.

**Try a target copy.** Let two independent switches $X,Y$ take 0 and 1 with equal probability. Put $T=X$ for the target. Each row has probability $1/4$. Can the second switch have an atom of its own?

| First $X$ | Second $Y$ | Target $T$ | Matches the first row |
|---:|---:|---:|:---|
| 0 | 0 | 0 | Both, counted once |
| 0 | 1 | 0 | First only |
| 1 | 0 | 1 | Second only |
| 1 | 1 | 1 | Neither |

[Makkeh, Gutknecht and Wibral](https://doi.org/10.1103/PhysRevE.103.032149) use categorical shared exclusions. Keep rows matching all labels in at least one group. For two single-switch groups keep a match on **either** switch. In the first row the chance of the observed target rises from $1/2$ to $2/3$. Its **local** shared value is the natural logarithm of this ratio. Every row gives the same result. The average shared atom is $R=\ln(4/3)$ nats.

Subtract $R$ from each switch's information. The second alone gives zero, so its unique atom is $-R$. The pair and the first switch each give $\ln 2$ nats. The joint-only atom is therefore $R$. It cancels the second switch's unique atom. The **sign** of $-R=\tfrac14\ln(81/256)$ is exactly negative because $81<256$. The definition suffices here. [General formula](audit/formal/lean-mgw-target-copy/PUBLICATION.md) · [Methods](METHODS.md)

---

## A stored bit on 651 neuron simulation settings

Shai and colleagues simulated a neuron at 31 basal input levels and 21 tuft input levels. Give each of the 651 settings equal weight. The target groups the spike counts into three classes. They contain zero, one or two, and three or four spikes, respectively. The two recorded sources are the basal and tuft counts rounded down to multiples of 100. A third source stores a bit equal to one when the original basal count exceeds the original tuft count. [Original control data and study](audit/research/dendritic-stimulus-resolution/EVIDENCE.md)

Predict the most frequent class at each pair of recorded input ranges. Adding the bit leaves **486 of 651** predictions correct. It still changes probabilities. In one pair of ranges the high-spike class occurs at 70 of 100 settings. Splitting by the bit gives 31 of 55 and 39 of 45. It remains the most frequent class in both groups. Over the whole grid the bit adds **0.011554 nats** of conditional mutual information, the reduction in mean log loss when the empirical class probabilities are known.

![Mean signed contributions and Williams–Beer values for the five positions at input width 100.](audit/research/dendritic-stimulus-resolution/figures/five-contributions.svg)

The Makkeh–Gutknecht–Wibral (MGW) mean contribution at the bit-alone position is **−0.059624 nats**. Four other positions have positive values. Williams and Beer's minimum-specific-information decomposition assigns the whole gain to the position for all three sources together, and exactly zero to each of the other four. In a separate test, omit one basal or tuft level at a time and add one training count per class in each group. Predict the most probable class and take the lowest label in a tie. At width 100, adding the bit reduced both mean log losses, but correct classifications fell from 465 to 464 and from 461 to 454 out of 651. At width 50, both losses rose. A choice about storing the bit can use that test and a cost for storage. The signed values explain how this empirical decomposition assigns the gain. [All five values and prediction results](audit/research/dendritic-stimulus-resolution/README.md) · [Report](output/pdf/dendritic-stimulus-resolution.pdf)

---

## Force and torque in the robot failure records

One observation is one recorded robot episode. The two sources are the signs of its axial force and torque trends. The target is the recorded task-specific outcome class. Count the episodes with the same signs and class, then divide by the number of episodes to obtain their empirical probabilities. Each task has its own table. [Donor records and construction](audit/research/robot-wrist-slope-signs/EXPOSITION.md)

In task **LP4**, four ways to predict the most frequent class give **72 correct out of 117**. These use the overall class counts, force alone, torque alone and both signs. Conditional mutual information measures the **0.017518 nats per episode** that force adds given torque. How much of that total is unique to force depends on the decomposition. Williams and Beer's minimum uses force in each of the three target classes. Its force-unique contribution is exactly **zero**. MGW assigns **−0.000415 nats** to force alone and **+0.017934 nats** to the joint-only position. Before display rounding, their sum is about 0.017518341 nats. The printed terms sum to 0.017519.

In **LP5**, the overall class counts give 47 correct out of 164, force gives 49, torque gives 47 and both signs give 52. Here torque is the class-specific Williams–Beer minimum for each of the five classes. Its torque-unique contribution is exactly **zero**. MGW assigns **−0.000804 nats** to this position. The comparison uses the same episode labels and source grouping. To evaluate a future failure classifier, specify its training and test episodes and score its predictions. [Five task tables and exact class-specific comparisons](audit/research/robot-wrist-slope-signs/imin-comparison.json) · [Report](output/pdf/robot-wrist-slope-signs.pdf)

---

## Two perfectly predicted targets with identical subset entropies

In the RndErr example of Makkeh, Gutknecht and Wibral, a noisy source has negative unique information balanced by positive synergy. The other source gives the target exactly. The two matching cells in Finn and Lizier’s original table have probability 3/8 each, and the mismatches have probability 1/8 each. [MGW §VI.C, Table III](https://arxiv.org/pdf/2002.03356v5#page=11) · [Finn–Lizier §5.4](https://doi.org/10.3390/e20040297)

In the project’s two tables below, the target copies the first source, the second is constant and the third labels the columns. Each table has four equiprobable occupied cells. Either target can be predicted perfectly from its first source. The third adds zero conditional information.

![Four observations in each of two counted tables with identical Shannon subset entropies.](audit/research/categorical-third-source-budget-sharpness/figures/copy-target-counts.svg)

Both tables have row and column totals $(1,2,1)$. Delete the constant and identify the copied labels. Each subset then contains neither variable, the first alone, the third alone or both. Thus **all 16** subset entropies agree.

Five positions require the third source in every alternative group. Adding their signed means gives zero. The earlier two-source formula, Eq. (19), shows that each occupied cell contributes nonnegative synergy. Its Eqs. (28)–(29) give the RndErr example. The sum of their absolute values is **one-half ln(4/3)** nats in the first table and **zero** in the second. For any finite table under these assumptions, all five vanish exactly when every occupied cell is alone in its row or alone in its column. The same entropies can therefore give different sums. [Earlier two-source factorization and example](audit/evidence/finite-target-copy-mgw-synergy.md) · [Proof for finite tables](audit/research/categorical-third-source-budget-sharpness/independent/copy-target/COPY-TARGET.md) · [Worked signs and alternatives](audit/research/categorical-third-source-budget-sharpness/independent/copy-target/SIGNIFICANCE.md) · [Report](output/pdf/categorical-third-source-budget-sharpness.pdf)

---

## A software check on measured force and torque

Return to the **same 117 LP4 episodes**. Change the question. Set the first source to the force-trend sign, the second source to a constant and the third to the torque-trend sign. Make the target a software copy of the first source. Force alone then predicts this target in **117 of 117** episodes. The added conditional mutual information from torque is exactly zero. These numbers concern the copied force sign. The preceding LP4 failure-label result uses the donor's recorded diagnoses.

The project takes the sign of the least-squares slope fitted to all 15 axial readings in an episode. The donor's published trend rule compares the averages of the first five and last five readings. Using the project's rule, the force-by-torque counts are 52, 25, 23 and 17, in row order down then up and column order down then up. Each of the four occupied cells shares its row and its column. The preceding support test therefore requires nonzero contributions even though their signed sum is zero. [Original feature, Eq. 23.3](https://doi.org/10.1007/978-1-4615-5725-8_23) · [Data and two count calculations](audit/research/robot-wrist-copied-target/README.md)

![Signed contributions for a target that copies the force-trend sign in the 117 records.](audit/research/robot-wrist-copied-target/figures/force-copy-atoms.svg)

The torque-only mean is **−0.244337 nats per episode**. The force-with-torque mean is **+0.244337**, and the other three relevant means are exactly zero. Their signed sum is zero and the sum of their absolute values is **0.488674 nats**. A program that sets every torque-dependent mean to zero when conditional mutual information vanishes would pass the prediction check and fail this measured count-table check. Two separately implemented calculations read the raw observations. The Rust comparison checks all ten values returned by the two decompositions. [Recorded evidence and numerical limits](audit/research/robot-wrist-copied-target/EVIDENCE.md) · [Report](output/pdf/robot-wrist-copied-target.pdf)

---

## What a fitted quantizer fixes

The direct categorical functions accept finite state labels. A fixed physical rule can supply them, such as the sign of a sensor change. [Eight observations with fixed labels](audit/evidence/fixed-categorical-coding/README.md)

A **quantizer** assigns each raw observation a categorical label. A fitted quantizer depends on the training data. The map must be measurable using only the training information and its current raw input. After conditioning on training, this fixes the map. The evaluation rows must then be conditionally independent and identically distributed for the stated convergence result. Independent held-out rows are one way to meet the premise. Pooling outputs from different fitted maps leads to a different question. [Convergence theorem and conditional counterexamples](FINITE_ALPHABET_PLUGIN_CONVERGENCE.md)

Let $Q$ be the fitted map, $W$ one raw evaluation row and $P_Q$ the conditional law of $Q(W)$ given training. The categorical estimate targets the chosen quantity of $P_Q$. Nonlinearity matters. For example, if separate training outcomes select opposite constant labels for every variable, each conditional law has zero entropy. An equally weighted mixture of the two point masses has entropy $\ln 2$ nats.

The policy for out-of-range rows matters too. Write $\eta$ for the conditional probability of rejection on one row. Conditional independence gives $(1-\eta)^n$ for success on all $n$ rows. When $\eta>0$, that probability tends to zero. A declared rejection-sampling rule can target the conditional law of successful rows. Clamping is a different specified map. At identical fitted edges both policies give exactly the same labels whenever the evaluation row lies in range, including the endpoints. [Fitted-map and policy assumptions](FINITE_ALPHABET_PLUGIN_CONVERGENCE.md)

## When an absolute-value optimization clips its answer

Before and after a change of source labels, the study compares the information assigned to each node. Let $d$ be its signed change in nats. The optimizer maximizes a sum of modeled magnitudes $t\geq0$. A binary variable chooses a sign. For $|d|\leq M$, the two bounds at that sign give $t\leq|d|$ and $t\leq M-|d|$. Here $M$ is a nonnegative constant in nats. The true magnitude fits exactly when $M\geq 2|d|$.

Let source two copy a target uniform on four symbols. Sources one and three are constant. Before recoding, the only nonzero atom is $\ln4$ nats at the node whose only group is source two. Five cumulative values contain this atom. In each of their nodes, every group includes source two. A group of constant sources would match all four rows.

Recode all sources to constants. All cumulatives and atoms are then zero. Thus the only nonzero magnitude is $|d|=\ln4$. The old rule used $M=\ln4+1$ nats, so its second bound forces $t\leq1$ nat. This explains how the modeled maximum falls below $\ln4$.

In general, let $B$ be the sum of four entropies: the joint source entropy and its conditional entropy given the target, both before and after recoding. Let $L$ be the original joint source–target mutual information minus its recoded value. Then $M=B+|L|$ suffices throughout the optimization. On the 30 archived distributions $|L|<0.106$ nat, so their choice $M=B+1$ nat suffices. Exact certificates for the reported numerical maxima remain open. [Sign constraints, example and proof](audit/evidence/source-partition-sign-margin-2026-11-19.md) · [Source-partition study](audit/research/source-coupling-compression/EXPOSITION.md)

---

## Reconstructing integer counts from one byte string

A **key** contains three labeled source states and one target state. A state is an ordered array of tokens. A **canonical** encoding assigns one spelling to each admitted table. The input rows have positive integer counts, distinct keys and the specified increasing order. An encoder $E$ writes the table $T$. A reader $D$ parses a byte string $b$ that obeys the grammar. [Original input specification](claims/SX-CERTIFIED-AVERAGED-PID3-001/bindings.md)

Each state has one to 64 tokens from the specified American Standard Code for Information Interchange (ASCII) character set. The grammar admits one to 1,024 occupied rows. A count has at most 4,096 decimal digits and the total count has at most 8,192 binary digits. The complete input, including its terminal line feed, has at most four mebibytes, or 4,194,304 bytes. These are mathematical domain restrictions and file limits.

The project proof gives both identities

$$
D(E(T))=T,\qquad E(D(b))=b.
$$

Each token excludes quote and backslash, so the closing quote marks its end. A decimal count has a nonzero leading digit and a unique expansion in base ten. The remaining punctuation and fixed member order locate every array, field and row. Finally the reader verifies distinct increasing keys, the declared bounds, and the single terminating line feed. Reading equal encoded words therefore returns equal labeled integer tables. These facts concern this particular grammar. JavaScript Object Notation (JSON) allows multiple spellings for equivalent data. [Proof and reference reader](audit/research/categorical-count-table-encoding/README.md) · [JSON standard](https://www.rfc-editor.org/rfc/rfc8259)

A proper prefix precedes its longer state. For example, `["A"]` comes before `["A","A"]` in the required table order. Comparing these arrays after encoding instead compares a closing bracket with a comma. The comma has the smaller ASCII value, so this byte comparison reverses the intended order.

For the separate finite check, each of the four state positions takes one of three values: `["A"]`, `["A","A"]` or `["AA"]`. This gives $3^4=81$ keys. A table uses one or two distinct keys, and each count is 1, 9 or 10. The number of labeled tables is

$$
81\cdot 3+\binom{81}{2}\cdot 3^2=29{,}403.
$$

All 29,403 emitted words were distinct and the tested readers recovered the corresponding tables. Prefixes and the transition from one decimal digit to two are both exercised. The written two-sided argument applies to the specified positive-input language. The examples cover neither all input bytes nor all field values. The full three-source certificate additionally requires an output schema and its scientific correspondence. [Certificate obligations](claims/SX-CERTIFIED-AVERAGED-PID3-001/obligations.md)

---

## What the 22 checked count statements establish

There are three named sources. The source and target labels can have arbitrary types with decidable equality. The counts sum over a finite set of row indices. Each index has a natural-number weight, three source labels and a target label. Choose any reference index (the key) and a family of source collections. The **source event** holds at a row when all sources in at least one collection match their labels at the key. A Boolean disjunction of these conjunctions tests the same event. [Formal definitions, declarations and replay](audit/research/three-source-alphabet-counts/README.md)

Write $N$ for the total weight, $U$ for the source-event weight, $T$ for the target-match weight and $V$ for the weight of their intersection. These symbols denote counts on this page. Nonnegative weights and event inclusion give

$$
V\le U\le N,\qquad V\le T\le N.
$$

If the family is nonempty and the key belongs to the summed index set, its row contributes its own weight to $V$. A positive weight at that key therefore makes all four counts positive. Lean is a system for checking formal proofs. Stock Lean 4.34.1 compiled and replayed 22 theorem types about counts, order and the Boolean representation. The replay loaded compiled imports. Loading them did not repeat every inference in each imported proof. The definition comparison covered nine pairs and one auxiliary definition. Paper correspondence, Rust and floating-point refinement, the original Lean 4.33 protocol and human review remain open. [Exact checked scope](audit/research/three-source-alphabet-counts/README.md)

A separate proof checks both assertions in the archived count test W02. The first is the literal true. The second denies that exactly 18 of the 128 families of the seven possible branches are valid **and** that 18 listed codes are distinct. Both conditions hold, so the second assertion is false on every assignment. The test omits the separate check that every listed code represents a valid family. [Count, source and checked proof](audit/research/three-source-w02/README.md)

## Rust implementation and computational cost

The bootstrap entry point is `experimental::pipelines::block_bootstrap`. The study enabled the Cargo feature `experimental-pipelines` and disabled default features. Each replicate calls the stable categorical function `discrete_sxpid2_averaged`. The driver evaluated the statistic on 3,200 four-row replicates across 16 ordered samples. Fitted-quantizer cost includes fitting and applying the map before computing the categorical functional. The reference byte reader is written in Python, and the arbitrary-alphabet statements are Lean proofs. The source-partition optimizer is an exploratory offline Python calculation. These proofs and finite observations provide no production latency or sampling-calibration guarantee. The reports give exact inputs, limits and source routes. [Copy-study cost](FINITE_COPY_BOOTSTRAP_COVERAGE.md) · [Engineering cost reference](RUST_IMPLEMENTATION_AND_COST.md)

---

## When rounding changes a normalized degree

Mutual information measures how much observing sources reduces uncertainty about a target on average. Let $m$ be the number of sources and $J>0$ their joint mutual information with the target, in nats. The average degree of redundancy sums the mutual information from each source alone and divides by $J$. The average degree of vulnerability sums the losses in joint information when each source is removed and divides by $J$. For one common finite distribution, including an empirical one, both degrees lie in $[0,m]$. Using the whole source tuple as target gives the two source-only entropy ratios when the joint entropy is positive. Binary64 is the 64-bit floating-point format in the IEEE 754 standard. It stores one sign bit and 11 exponent bits. A normal value has 53 bits of precision. Rounding each exact mutual information once to its nearest binary64 value, with ties to even, preserves order and nonnegativity, though $J$ can round to zero. A limit above the numerical floor can still round to it. Separately fitted estimates can violate the bounds. [Defining equations](https://arxiv.org/abs/2504.15779v1)

Three marginal inputs of $1/16$ nat and $J=10/16$ nats give the exact redundancy degree $3/10$. Earlier Rust code returned the next binary64 value above its nearest representation. The corrected functions round the ratio and its original-unit numerator independently. On a 64-bit target, each fixed accumulator array has 34 words and work grows linearly with $m$. Across 184 fixed calls, the earlier code differed on 41 reports. The corrected code matched all seven fields on every call. These calls test supplied numbers. A population law realizes the worked inputs. Exact finite-table mutual information in nats is zero or irrational, although one table can reproduce all the once-rounded inputs. [Arithmetic, examples and Rust cost](audit/research/normalized-shannon-arithmetic/README.md) · [Hosted observations](audit/evidence/normalized-shannon-reports-2026-11-20/receipt.json) · [Integer-exponential proof](https://doi.org/10.3931/e-rara-101019)

## What six three-source certificates establish

The six tables are the negative, unit and weighted cases, the negative case after relabeling or source permutation, and the unit case after doubling its counts. Each table has two to five occupied rows. Dividing their counts by the total gives its empirical distribution. The decomposition uses the 18 nonempty families of pairwise incomparable nonempty source subsets. One family asks whether source two or source three matches the row. A family’s cumulative value includes contributions from all families below it in the shared-exclusions order. Subtracting those contributions gives its atom. Each cumulative value and atom has informative, misinformative and signed net components. For all 648 named coordinates (108 per table), a second calculation recovered the exact rational product $Q$ and enclosed its value $\ln(Q)/N$ in the reported interval, where $N$ is the total count. Every nonzero such coordinate is irrational in nats. Each interval was at most $2^{-160}$ nats wide.

In the negative case, the atom for a match on source two or three has $Q=9/16$ and signed value $\ln(9/16)/3$ nats. The weighted table has a constant target and all 36 net values are zero. The transformation and constant-target checks covered 360 relations. Direct event comparisons grow quadratically in the occupied row count. Product and logarithm costs also depend on bit length and precision. The producer declared heap plans of 42,212,880 to 42,611,592 bytes for these six tables. The general construction and verification obligation (D1) and complete source custody (P1) remain open. [Tables, exact values, resource bounds and scope](audit/research/three-source-six-certificate-observations/README.md)

---

## What four field lemmas and 65 fixed solver queries establish

A categorical state table lists occupied rows and their positive integer counts. To obtain the empirical law, divide each count by the total count. An average weights each occupied row by this fraction. The input has three named source states and one target state. A state contains a sequence of text tokens. A token contains 1 to 128 bytes from a 66-character alphabet. The file places a quotation mark before and after each token.

For this field, the project defined a reader and writer in Lean. The stock checker verified four statements about the token. The reader consumes the exact written token and leaves every following byte in place. A successful read returns only an admitted token and its exact following bytes. The read therefore has an exact inverse on these words, and its split is unique. For the bytes spelling a quoted letter A followed by a comma, the reader returns A and leaves the comma. The enclosing row grammar still has to read that comma. A separate check tested all 256 individual byte values. Ten complete input and certificate pairs passed their finite checks. The general claim that the full certificate program accepts exactly the right files remains open. [Four statements and complete examples](audit/research/categorical-state-token/README.md) · [Illustrated token report](output/pdf/categorical-state-token.pdf)

A second study asks whether the premises of 22 earlier logical checks actually have examples. A **premise** is an assumption put into a logical statement before its conclusion. A **solver** tests whether given conditions can hold together. The 65 fixed assignments made the recorded premises true in 44 cases and false in 21. Three premises were the constant true and could not fail. In one four-cell example the total count is 10. Six observations match the source event, five match both the event and the target, nine match the target, and the chosen cell has count two. A stock solver reproduced all 65 original responses. Four additional inputs check a second example and three changes to it. This tests the assumptions on listed inputs. The original statements and their proof records have their own scope. [Source assumptions, false inputs and complete solver record](audit/formal/three-source-original-premises/README.md)

---

## What three nested sensor readings can tell us

Suppose each fine reading determines its middle reading, and each middle reading determines its coarse reading. Use only the joint category tuples with positive probability. The target may have any distribution on these tuples. For example, a three-bit sensor can report its first bit, its first two bits and all three bits. Check this relation in recorded data by grouping rows by the fine label and looking for conflicting middle labels. Repeat the check for middle and coarse labels. A conflict disproves the map on those rows. A device specification or an assumption on population support is needed to extend an observed map to new readings.

Under these assumptions, each match event in the finite shared-exclusions method equals a match at one of the three resolutions. An **atom** is the part left at a node after removing the contributions from all lower nodes. Only three of the 18 nodes can carry nonzero atoms. With the labels ordered from coarse to fine, these nodes match at least one of all three labels, at least one of the middle and fine labels, or the fine label alone. At each level, the mean informative atom measures the uncertainty in the new label given the previous one. The mean misinformative atom measures the uncertainty left given both the previous label and the target. Their difference gives the extra mutual information about the target. Start with a constant previous label. For counted data, weight each occupied row by its count divided by the total.

For two readings, subtract the mean informative value for matching either label from that for matching the coarse label alone. For a table of $N$ observations, this difference is $(\ln G)/N$, where $G$ is a positive rational product of count ratios. A valid map has $G=1$. In the figure, keys `01`, `02` and `04` name the coarse, middle and fine source, respectively. A plus sign joins alternative matches. For example, `02+04` requires a match of the middle or the fine label.

![Three resolutions of one reading and the least product for a failed map](audit/research/nested-categorical-sources/figures/partitions-and-margin.svg)

For four observations, the least product for a failed map is $256/27$, $8/3$ or $9/4$ with exactly one, two or three occupied fine labels, respectively. With four occupied fine labels, a failure is impossible. Direct grouping tests the map. The products also test an implementation and identify its nonzero information components. [Proof, assumptions and worked examples](audit/research/nested-categorical-sources/EXPOSITION.md) · [Illustrated report](output/pdf/nested-categorical-sources.pdf)

---

## How wide can a certified logarithm interval be?

For one information coordinate, multiply its positive rational row factors. Raise each factor to its row count before multiplying. Call this product $Q$ and the total count $N>0$. Its exact mean is $(\ln Q)/N$ nats. Comparing $Q$ with one gives the sign. To bound the magnitude, the verifier returns two multiples of $2^{-p}$ that contain the mean. One **output grid unit** is $2^{-p}$ nats. The seven allowed values of $p$ are 256, 384, 512, 768, 1024, 1536 and 2048.

The calculation uses 24 extra internal bits. It reduces the logarithm to an odd-power series at an argument between zero and one third. It rounds the lower terms down and the upper terms up. For a positive argument, it adds one internal unit to the upper sum for the omitted terms. At four internal bits and argument $1/3$, the upper endpoint increases from 15 to 16 in units of $1/16$. The left panel shows the three retained terms. The right panel uses a scalar product $Q=1+2^{-2048}$ with $N=1$. Both displayed intervals contain the exact value. Only the wider interval contains both endpoints computed by the verifier.

![Rounded partial sums and two intervals for the same scalar logarithm](audit/research/signed-log-certificate-enclosure/figures/intervals.svg)

For all 108 coordinates of an admitted three-source categorical table with up to 1,024 occupied rows, the verifier's width is at most **two output grid units** at every allowed precision. One occupied row gives zero width. Two rows suffice to attain the bound at each precision. For example, copy a binary label to all three sources and the target. At 256 bits, use counts 833 and 907. For the first source alone $Q=1740^{1740}/(833^{833}\cdot907^{907})$. Its mean has an interval two grid units wide. These are bounds on arithmetic for a specified table. Sampling uncertainty needs its own model. Thirteen stock Lean proofs cover the finite sum. Nine further declarations check the final signed rounding under stated integer assumptions. [Interval proof and assumptions](audit/research/signed-log-certificate-enclosure/EXPOSITION.md) · [Worked examples and source files](audit/research/signed-log-certificate-enclosure/EVIDENCE.md) · [Illustrated report](output/pdf/signed-log-certificate-enclosure.pdf)

---

## How does rounding change a signed interval?

A verifier can store its two raw endpoints as integers, including negative integers. Let $l$ be the lower numerator and $u$ the upper numerator, with $l\leq u$. Let $d>0$ be the integer number of numerator units in one output unit. A floor rounds down to an integer. A ceiling rounds up. The returned endpoints are $\lfloor l/d\rfloor$ and $\lceil u/d\rceil$.

Write $s=l-d\lfloor l/d\rfloor$. This remainder satisfies $0\leq s<d$, even for a negative lower endpoint. Subtract the lower endpoint from the upper one. The width, in output units, is

$$
W=\left\lceil\frac{s+u-l}{d}\right\rceil .
$$

For an integer gap limit $h\geq0$, the greatest width among pairs with $u-l\leq h$ is $\lceil(d-1+h)/d\rceil$. Take $l=d-1$ and $u=l+h$ to reach it. Thus a raw gap of at most $d+1$ guarantees $W\leq2$. The next integer gap can give width three. For $d=4$, the raw numerators $[3,9]$ give endpoints $0$ and $3$.

Suppose a producer submits an ordered pair of output-grid integers $a\leq b$. If the raw interval $[l,u]$ intersects $[ad,bd]$ and $u-l\leq d$, the enlarged pair $[a-1,b+1]$ contains both returned endpoints. With $d=4$, the raw pair $[-5,0]$ intersects the producer pair $[0,0]$. Its gap is five. Its lower endpoint rounds to $-2$, outside the enlarged interval $[-1,1]$.

For the count-table verifier, $d=N2^{24}$ for total count $N\geq1$. A separate argument about the counted data supplies $u-l\leq1385(1+80N)$ when the input has up to 1,024 occupied rows. Nine stock Lean declarations include the deduction from this integer bound to $u-l<d$ and $W\leq2$. The real logarithm identity, the input bound and the relation to the program each need their own evidence. [Exact statements and stock replay](audit/research/signed-log-certificate-enclosure/grid/README.md) · [Proof, worked inputs and scope](audit/research/signed-log-certificate-enclosure/EXPOSITION.md)

Mathlib, the Lean mathematics library, supplies two inequalities for the sum of odd powers at $0\leq x<1$. On Linux the stock compiler and a fresh checker accepted both declarations. The project derives a sharper bound from two successive sums. For $\ln 2-2/3$, one more term reduces the interval width from $1/324$ to $1/4860$ before rounding. [Exact statements, worked interval and all three runs](audit/formal/real-log-library-read/HOSTED-RESULTS.md)

---

## Published methods and the results established in pid-rs

**25 November 2026.** Sepehr Mahmoudian describes the following results for their stated probability laws. Makkeh, Gutknecht and Wibral (MGW) defined the finite categorical shared-exclusions measure. An informative value measures how surprising a source match is. Its misinformative counterpart uses the probability of that match given the target. Their difference is signed. A **cumulative value** includes all contributions at and below a node. Its **atom** is what remains after subtracting the atoms strictly below it. Averaging weights each supported complete row by its probability. A supported row has positive joint probability. [MGW, version 5](https://arxiv.org/abs/2002.03356v5)

### Continuity when a category appears or disappears

MGW supplied the source events, the ordered nodes and the signs of the two component atoms. The pid-rs proof compares any two laws on one fixed finite alphabet, even when a cell has positive mass in only one law. It bounds changes in every averaged cumulative and atom, for all three components.

The proof separates probability that appears or disappears from changes on the shared support. At small total variation distance $d$, half the sum of absolute cell-probability differences, the worst change can have order $d\ln(1/d)$. A constructed signed atom attains leading coefficient two. The bound concerns averages. A local logarithm can diverge at a disappearing state. Selected supporting inequalities have Lean proofs. The complete bound is a written derivation. [Assumptions, proof and sharp examples](SUPPORT_CHANGE_TOLERANT_AVERAGED_SXPID_CONTINUITY.md)

### Exact signs from a supplied two-source count table

MGW supplied the information coordinates. Logarithm rules turn products into sums, and the finite lattice gives integer coefficients. The project connects an actual two-source count function to all 24 averaged coordinates. They cover four nodes, two kinds of value and three components.

For total count $N>0$, each value is $\ln(Q)/N$ for a specified positive rational $Q$. Comparing $Q$ with one decides the sign, including exact cancellation. A Lean proof starts with supplied counts. A finite enumeration found 16 nontrivial exact zeros among 308,856 tested coordinates with at most eight rows on a binary alphabet. Reading raw bytes, Rust rounding and population inference need separate evidence. [Count-to-atom proof](audit/formal/TWO_SOURCE_SXPID_COUNT_ATOM_BRIDGE.md) · [Exact-product search](audit/formal/EXACT_LOG_PRODUCT_SXPID2_ASSURANCE.md)

---

### Approaching an atom with a finite row experiment

MGW defined the population atom. The project designed a statistic that takes one fresh categorical reference row followed by $h$ independent rows from the same law. Each complete row contains every source and the target. Its increments use source matches, target matches and their arrival ranks. The **prefix** consists of the rows seen so far. For a fixed node on a finite alphabet, the statistic's expectation approaches the signed atom as $h$ grows. For example, let $q_z$ be the probability that a new row matches the source event and target of a supported reference $z$. If all $q_z$ have a justified lower bound $0<\eta\le1$, the error in the mean is at most $(1-\eta)^{h+1}/[(h+1)\eta]$. Observed frequencies alone do not establish that floor.

The derivative of the finite expectation uses the classical probability-score rule and includes the score of the reference row as well as the comparison rows. Here a row's score is its probability derivative divided by its probability. The derivative assumptions include locally fixed positive support. Three local Lean targets address the mean, five the finite-horizon error and eleven the derivative study. A short-prefix mean can have the wrong sign. These bounds give neither the sampling error of an observed block nor the performance of a learner. [Mean experiment](audit/formal/lean-prefix-mgw-mean/EXPOSITION.current.md) · [Finite-horizon bounds](audit/formal/lean-prefix-mgw-bias/EXPOSITION.md) · [Derivative and sources](audit/research/finite-prefix-mgw-gradient/EXPOSITION.md)

### Equal synergy and unequal gains in prediction

MGW defined the signed synergy atom. Shannon conditional mutual information (CMI) measures the information about a target added by a second observation given the first. For an ideal probability forecast, it equals the reduction in expected logarithmic loss, the negative log probability assigned to the label that occurs. The project compares the two quantities in one law. Let $A,B,U$ be independent fair bits, take the target $(A,B)$ and keep $A$ as the first source. Adding either $U$ or $B$ gives signed MGW synergy $\ln(4/3)$ nats. The respective CMIs are zero and $\ln 2$.

For a target that includes a copy of source one, the project derives the local synergy from the source law alone. If $a$ and $c$ are the two observed marginal probabilities and $j>0$ is their joint probability, it equals $\ln(ac/[j(a+c-j)])$. The fixed-world and target-copy packages have 21 and 11 local formal targets. On a later office recording, adding carbon dioxide to a fitted light predictor worsened mean log loss from 0.047443 to 0.050762 nats. That recording illustrates the need to evaluate the actual predictor. [Matched finite laws](audit/evidence/mgw-fixed-world-added-information-2026-09-09.md) · [Target-copy identity](audit/evidence/finite-target-copy-mgw-synergy.md) · [Office comparison](audit/evidence/real-occupancy-sensors-example-2026-09-08.md)

---

### How recoding sources redistributes signed atoms

MGW supplies the atoms. Meilă's **variation of information** is the sum of the two conditional entropies of one labeling given the other. The project couples two equally indexed finite source tuples and their common target in one joint law. It bounds the sum of absolute changes in signed averaged atoms by a weighted sum of these entropy distances over source subsets. With three sources the weights are 22 for each singleton or pair and one for the full triple. Matching only the two source histograms does not supply the required coupling with the target.

For a direct check, let $L$ be the old joint mutual information minus the new one. Let $R$ be the total magnitude of the negative old-minus-new atom differences. The sum of absolute changes is $L+2R$, so a small change in total information can accompany redistribution. A separate lower bound uses the seven changes in subset mutual information. Its proof includes 48 exact dual certificates showing the bound obtainable from these linear data. The 30 archived numerical maxima still lack individual exact certificates. A bound on redistribution does not measure forecasting performance. [Meilă's distance](https://doi.org/10.1145/1102351.1102424) · [Project bounds and exact certificates](audit/research/source-coupling-compression/EXPOSITION.md)

### From dependent observations to a bound on averaged atoms

Janson's concentration proof supplies a factor determined by the sizes of groups of independent observations. The project applies it first to frequencies of complete categorical rows and then to the MGW continuity bounds. Fix the groups before observing outcomes. Every row must have the same joint law, and complete rows within each group must be mutually independent. Dependence across groups is allowed. If group $a$ has $n_a$ rows, set $V=(\sum_a\sqrt{n_a})^2$. For $n$ rows, an alphabet of $K\ge2$ cells and a positive threshold $e$, the probability that the sum of absolute cell-frequency errors reaches $e$ is at most

$$
\min\{1,(2^K-2)\exp[-n^2e^2/(2V)]\}.
$$

Ten independent fair bits give eight overlapping windows of length three. Starting the windows in three residue classes gives independent rows within groups of sizes 3, 3 and 2. Exact enumeration covers all 1,024 bit strings. A serial sensor recording needs its own justification for such a grouping. The finite-alphabet bound can exceed one before applying the trivial probability cap. [Janson's concentration result](https://doi.org/10.1002/rsa.20008) · [Project transfer and window calculation](DEPENDENCY_COLORED_SXPID_CONCENTRATION.md)

---

### Five positions account for a third categorical source

MGW provided the lattice inversion and proved that informative and misinformative atoms are separately nonnegative. The project identifies the five positions in the full 18-node lattice outside the lower set of the first-pair node. Four use a single source group. The possibilities are $\{3\}$, $\{1,3\}$, $\{2,3\}$ or $\{1,2,3\}$. The fifth accepts a match on either $\{1,3\}$ or $\{2,3\}$. Subtracting the first-pair cumulative from the full cumulative cancels the other thirteen positions. Let $A=H(S_3\mid S_1,S_2)$ be the remaining uncertainty in source three after observing the first pair, and let $B=H(S_3\mid S_1,S_2,T)$ also condition on the target. The informative and misinformative averages on those five positions sum to $A$ and $B$.

Their signed sum is $A-B$, the added CMI. The sum of absolute averaged signed values lies between $A-B$ and $A+B$. If the first pair determines source three on positive support, all five local component pairs vanish. Zero added CMI alone does not give that conclusion. The project proof is an exact finite argument about one law. [Five positions, proof and counterexample](output/RESEARCH_NOTES_2026_10_10.md)

### A continuous angular reference with a relative error bound

Ehrlich and coauthors defined continuous shared exclusions from sums of densities. The project chose a four-angle population law and bounded its averaged three-source top atom. In radians, let $L=2\pi$ and use product Lebesgue measure. For angles $s_1,s_2,s_3,t$ on the circle, the joint density is

$$
p(s_1,s_2,s_3,t)=L^{-4}[1+a\cos(t-s_1)+b\cos(t-s_1-s_2-s_3)].
$$

For real $a,b$ with $r=|a|+|b|<1$ it is positive and normalized. The sources are independent and uniform, and the target is uniform. When source two is integrated out, the joint density of the retained sources and target keeps the first cosine. At $b=0$ and $a\ne0$ the extra sources give zero conditional information beyond source one, although the top atom is positive. The project proves that the top atom is at least $a^2/8+b^2/4$. For $0<r\le1/2$, eight even moments of the joint term give relative truncation error at most $1/1{,}253{,}376$. At the origin the absolute truncation error is zero and relative error is undefined. The hand derivation and exact rational checks concern this law and gauge. Parameter fits, estimator error and a general continuous implementation require other evidence. [Ehrlich et al., version 3](https://arxiv.org/abs/2311.06373v3) · [Derivation and rational checks](audit/archive/angular-relative-bound-20261005/ARCHIVE.md)

The project also asks how large the radius can be when only **four even moments** are used. Let $J$ be the mutual information between all sources and the target. Seven proper nodes enter the top-atom formula. Each has only pair branches. If a fraction $w$ of its branches contain source one, write $R(w)$ for its averaged value. The top atom is $J-R(1)-R(2/3)+2R(1/2)$. The approximation keeps these three proper terms exact and replaces only $J$.

For every direction through $r=583/2048$, with $r>0$, the four-moment error is below one part per million. The point $a=1197/4096$, $b=0$ exceeds it. An exact scan of 2,048 radii gave these two bounds, separated by $31/4096$. [First four-moment study](audit/research/angular-four-moment-radius/EXPOSITION.md) · [Report PDF](output/pdf/angular-four-moment-radius.pdf) · [Exact certificate](audit/research/angular-four-moment-radius/certificate.json)

Let $M$ be a positive integer. Keep the first $M$ even moments of the joint term. The proof shows that only the two first-harmonic directions $(a,b)=(r,0),(-r,0)$ give the largest relative error at each $0<r<1$. This largest error increases strictly with radius. With four moments it reaches one part per million at one radius, about 0.29203860877613. Below it every direction passes the strict test. At the threshold only the two first-harmonic directions reach equality. Above it those two directions fail. The population proof uses exact proper terms and no sampled angles. [Extremum proof](audit/research/angular-truncation-extremum/EXPOSITION.md) · [Report PDF](output/pdf/angular-truncation-extremum.pdf) · [Root certificate](audit/research/angular-truncation-extremum/certificate.json)

---

### How many terms suffice when the density can reach zero?

In the four-angle law above, the radius is $r=|a|+|b|$. At $r=1$ the density can reach zero. A zero requires each cosine to equal $-1$ for a positive coefficient and $+1$ for a negative coefficient. A uniform phase reaches each specified extreme with probability zero. The population average weights a logarithm by its density. For a density factor $z$ between zero and two, $z\log z$ tends to zero as $z$ decreases to zero. The proper terms also have integrable weighted logarithms. The proof therefore gives the averaged top atom on the whole boundary. Its value at the origin is zero, where a relative error has no denominator.

For $0<r\le1$, only $(a,b)=(\pm r,0)$ give the largest relative error at fixed $r$. That error increases with $r$. Thus testing the first axis at $r=1$ decides whether a chosen number of moments is enough at every radius and direction. Let $H$ be its exact top atom there and $T_M$ the omitted joint tail in nats after $M$ even moments. The signed excess $T_M-10^{-6}H$ is negative exactly when the strict test passes. At $M=7{,}277$ it is strictly positive. At $M=7{,}278$ it is strictly negative. All tails decrease with $M$. Hence **7,278 is the least order** that gives relative truncation error below one part per million throughout the nonzero diamond. This result assumes exact proper terms. It gives a mathematical reference for an implementation. Sampling error and rounding need separate bounds. [Unit-amplitude proof](audit/research/angular-unit-boundary/EXPOSITION.md) · [Numerical certificate](audit/research/angular-unit-boundary/certificate.json) · [Illustrated report](output/pdf/angular-unit-boundary.pdf)

Four moments also give a useful pair of test inputs. At $(0.30,0)$ the error exceeds one part per million. At $(0,0.30)$ it falls below that limit. The earlier sufficient bound showed that from $0.39$ through $1$ all directions fail. The next page gives the smaller threshold where this failure first holds in all directions. These cases concern known population laws in a common radian scale. [Recompute both directions](audit/research/angular-unit-boundary/replay.py)

---

### Where four even moments pass and fail

Keep all three proper-source integrals exact in the four-angle law. For amplitudes $a,b$ put $r=|a|+|b|$. A direction fixes $|a|/r$ for $r>0$. The test is strict. The omitted joint tail divided by the exact top atom must be below one part per million. For every positive finite number of even moments this error increases on each fixed direction. The minimum over all directions increases as well. The proof bounds the radial growth of the positive atom and compares it with the growth of the omitted tail.

![Two angular thresholds and the three strict decisions](audit/research/angular-ray-monotonicity/figures/angular-ray-thresholds.svg)

The first threshold lies between $0.292038608776134$ and $0.292038608776135$. Up to this threshold, excluding both zero and the threshold, every direction passes. From the first threshold up to the second threshold, including the first and excluding the second, some directions pass and some fail. The second threshold lies between $0.340315168725$ and $0.340315168726$. From the second threshold through one, all directions fail. At zero the relative error is undefined. Above one the proposed density can be negative. Exact rational interval calculations and a separate polynomial root count certify the second bracket. Thus a simulated system at radius 0.33 can change the decision by changing the two amplitudes. At 0.35 no direction meets the tolerance. [Derivation and three exact checks](audit/research/angular-ray-monotonicity/EXPOSITION.md) · [Nine-page report](output/pdf/angular-ray-monotonicity.pdf)

A separate numerical check selected integer amplitude indices before converting their values to the 64-bit floating-point format. It covered 2,244 pairs for an atom lower bound and 1,860 for an eight-moment remainder bound. The earlier floating-point filter omitted eight pairs on the boundary of radius 0.90. The finite sums do not certify quadrature accuracy between tested points. [Selection rule, signed margins and worked inputs](audit/research/angular-quadrature-grid/EXPOSITION.md) · [Grid figure and report](output/pdf/angular-quadrature-grid.pdf)

---

### Plug-in convergence for categorical data and a frozen transform

A **plug-in estimate** replaces a probability in the formula by its empirical frequency. MGW supplied one categorical decomposition and Williams and Beer defined the distinct minimum-information decomposition. Classical large-sample laws supply frequency convergence for independent identically distributed rows or for strictly stationary ergodic rows. The project establishes a common finite-alphabet contract. If every approximating law stays within the population support and its cell probabilities converge, the supported pointwise coordinates and their averages converge simultaneously. Eventually every positive population cell appears.

For a fitted quantizer, condition on training and keep the map fixed during evaluation. The target is the resulting categorical law. Repeating one random fair bit indefinitely gives a stationary process whose empirical table is always a point mass. This limit result does not supply finite-sample interval coverage. [Williams and Beer, version 1](https://arxiv.org/abs/1004.2515v1) · [Project convergence theorem and frozen-map premises](FINITE_ALPHABET_PLUGIN_CONVERGENCE.md)

### A report that keeps one true sensor reading

MGW described the event that at least one source statement is true. It identifies the set of states compatible with such a report. A forecast also needs a rule for how the report arose. In the project's exact binary game the target equals source one and a report preserves at least one true field. Each of the two matching source pairs has probability $9/20$ and each differing pair $1/20$. The fair constant forecast minimizes the worst permitted expected log loss, attaining $\ln 2$ nats. The forecast conditioned on the compatible set has worst-case loss $0.9\ln(19/9)+0.1\ln 11$, which exceeds $\ln 2$. With a known channel uniform among each state's three allowed reports, the same conditional forecast instead minimizes ordinary expected loss.

A separate simulation injected faults into two office recordings. Given the number of fields selected, the forecast based on compatible states won 39 of 40 point comparisons against five baselines under random or stuck faults. Eight intervals from 720-row blocks included zero. Two fitted forecasts using the mechanism won 9 of 16 comparisons. The count added per label decided three reversals. The fallback for unsupported reports decided two. In all four worst-case conditions the constant prior had lower loss. These were injected faults on previously examined recordings. [Finite game and reporting channel](output/RESEARCH_NOTES_2026_10_10.md) · [Office simulation, baselines and limits](audit/research/fault-tolerant-shared-exclusions/EXPOSITION.md)

---

### Fixed occupancy forecasts on 9,752 later rows

**Decision.** Is the probability forecast better when the controller also receives carbon dioxide? For one row use the negative natural logarithm of the probability given to its recorded occupancy bit. This is log loss in nats. Compare the same rows. Define gain as mean loss with light alone minus mean loss with both readings. Positive gain favours the pair.

**Training.** The [UCI office recordings](https://doi.org/10.24432/C5X01N) have rows about one minute apart. The target is occupancy from photographs. Fit four equal-width bins to each sensor on 8,143 training rows. Number them 0 to 3. An interior edge goes into the higher bin. Values outside the training range go in the nearest end bin. This choice retains one light and three carbon dioxide readings above the training maxima in the later file.

For an input $x$ (one bin or a pair), let $m$ count its training rows and $r$ its occupied rows. Assign occupancy probability $(r+1)/(m+2)$. Give the complement to absence. Six of 16 pairs have $m=0$. Both evaluation files contain two of these unseen pairs, $(2,1)$ and $(3,1)$. For the two later rows with pair $(2,1)$, both occupied, the probabilities are $1/3$ with light alone and $1/2$ with both readings. They contribute $(2/9752)\ln(3/2)$ nats to mean gain.

**Why can the total gain be negative?** Let $p$ be the recorded proportion of the observed outcome among later rows with the same input. Let $q$ be the probability from training. Both are positive at each scored observation. Split its loss into $-\ln q=-\ln p+\ln(p/q)$. Average with equal row weights. The first term gives empirical conditional entropy. The second measures the discrepancy of the forecast from the later frequencies.

The extra sensor reduces empirical conditional entropy by 0.001558012 nats. That is its conditional mutual information given light. But the discrepancy grows from 0.014359564 to 0.019236545 nats. The gain from unrounded counts is **−0.003318968** nats per row to nine decimal places. The three previously rounded terms add to −0.003318969. All files were already examined. This comparison uses no independence assumption and no new test sample. [Fixed predictors and original counts](audit/evidence/occupancy-fixed-predictor-loss-decomposition-2026-09-10.md) · [Interval from integer counts](audit/evidence/occupancy-fixed-predictor-loss-decomposition-2026-09-10/rounding-by-count.json)

A separate calculation replaces every carbon dioxide label by one constant. The sum of the four absolute changes in the mean signed MGW contributions is 0.911417033 nats to nine decimal places. Using the rounded published contributions gives 0.911417034 nats. [Measured contributions](audit/evidence/real-occupancy-sensors-example-2026-09-08.md)

---

### Force and torque signs in five recorded robot tasks

The donors call the five learning problems LP1 to LP5. The instrument measures force and torque along three axes. Here axial means along its $z$ axis. Each task maps 15 axial force and torque samples to two least-squares slope signs. The target is its recorded class. There are 463 task records and 251 distinct complete sensor traces. LP2 and LP3 reuse the same 47 transfer cases. Their empirical source pairs give the same informative MGW redundancy. The two targets give different signed redundancies. In LP4, torque adds 0.038614 nat given force. Force adds 0.017518 nat given torque. Collision is the most frequent class at each occupied sign pair. The class prior, force alone, torque alone and both signs each give 72 correct labels in 117 records. Both conditional gains are positive in all five tasks. The signed force-unique atom in LP4 and torque-unique atom in LP5 are negative. In LP5, two labels occur on identical measurements. Performance on new trials needs a separate test. [Original experiment, p. 386](https://doi.org/10.1007/978-1-4615-5725-8_23) · [Trace comparison](audit/research/robot-wrist-slope-signs/trace-provenance.json) · [UCI dataset](https://doi.org/10.24432/C5M89N) · [Robot study](audit/research/robot-wrist-slope-signs/EXPOSITION.md) · [Report PDF](output/pdf/robot-wrist-slope-signs.pdf) · [Exact certificate](audit/research/robot-wrist-slope-signs/certificate.json)

**One pair of source signs.** In the 47 transfer records, 24 have a negative force slope, 18 have a negative torque slope, and nine have both. Thus $24+18-9=33$ records match at least one negative sign. This pair contributes $(9/47)\ln(47/33)$ nats to the informative redundancy. All five occupied sign pairs together give 0.284314 nat in either task. Subtracting the mean misinformative part uses each task's target. The resulting signed redundancies are 0.063624 nat for robot behaviour in LP2 and 0.014394 nat for part position in LP3. [Source-marginal factorization](SXPID3_SOURCE_MARGINAL_AND_BOUNDED_AUDIT.md)

**What repeat measurements permit.** Joining the LP2 and LP4 files in order reproduces 163 of the 164 LP5 traces. Position 37 differs in 24 of its 90 integers. Within LP5, one group of identical traces has two different labels. Even a rule that memorises every complete trace and chooses its most frequent class can give at most 163 correct labels on this table. An estimate for new physical trials needs a test set where records from a common trial stay together. [Donor task comparison and limits](audit/research/robot-wrist-slope-signs/EXPOSITION.md)

**Computation.** The default categorical Rust routes evaluate empirical MGW for two to four sources with machine counts and binary64 logarithms. The exact-count proofs, prefix experiments and angular bound have their own inputs and evidence. The angular endpoint checks run offline with exact bounds. The public Rust API has no continuous three-source evaluator for it. These studies give no measured Rust speed or floating-point guarantee. [Rust APIs and cost](RUST_IMPLEMENTATION_AND_COST.md)

Model assistance supported source comparison, drafting and checking. Cite Sepehr Mahmoudian (2026), *Mathematical results guide for December 2026*, with the exact repository commit or release. [Software citation](CITATION.cff)

---

### Which neighbours enter a local information estimate?

Consider $n$ real sample rows and an integer rank $1\le k<n$. Measure all differences from one row, the anchor. The scalar mutual information estimator of Kraskov and coauthors uses the absolute source and target differences. The continuous shared-exclusions estimator of Ehrlich and coauthors uses the smaller of two absolute source differences and a separate target difference. Each construction uses the larger of its source and target distances to find the joint radius. Assume that the $k$th joint distance is positive and belongs to exactly one neighbour.

Write $x$ and $y$ for one plus the numbers of other rows with source or target distance strictly below the radius. In either construction the possible pairs are exactly the integers with $k\le x,y\le n$ and $x+y\le n+k$. Every admitted pair except $(k,k)$ occurs on an open set, which means it persists under sufficiently small changes to all coordinates. At the exceptional pair, two absolute coordinate differences are equal. For signed differences that are distinct up to sign, each such equality gives at most two proper hyperplanes. Their finite union has zero probability when all sample coordinates have a joint density. Independent rows from any common density give positive probability to each open pair.

![Ten possible count pairs and the source and target distances of four neighbours from one row](audit/research/strict-neighbour-count-geometry/figures/counts-and-distances.svg)

For three rows at rank one, the smallest local contribution is $-1/2$ nat. Its smallest possible mean over all three anchors is $-1/3$ nat. For one fixed five-row two-source example the exact mean is $1/4$ nat. The Rust report gave 0.25000000000000017 nat. The five Lean declarations cover integer distance triples. The real-coordinate and sample-mean proofs are separate written arguments. A count test alone does not identify the two population functionals. [Construction, open sets, sample means and exact examples](audit/research/strict-neighbour-count-geometry/README.md) · [Illustrated report](output/pdf/strict-neighbour-count-geometry.pdf) · [KSG estimator](https://doi.org/10.1103/PhysRevE.69.066138) · [Continuous shared exclusions](https://doi.org/10.1103/PhysRevE.110.014115)

---

### Which numerical result has a finite interpretation?

**Fitting a probability.** Binary logistic regression fits a probability to an outcome with two possible labels. When a feature separates the two labels, an unpenalized fit can keep increasing its coefficients. A small gradient alone can then give a misleading signal that the fit is complete. The unpenalized solver checks how its fitted scores order the two classes. Its stopping rule checks the largest change in fitted log odds. It also checks a gradient and curvature measure called the Newton decrement. In the test panel it returned errors for six separated or weakly separated designs. It also fitted three finite cases with a ridge penalty and a distant observation. The checks describe those designs. They give no general test for the existence of an unpenalized optimum. [Solver and regression tests](crates/pid-core/src/logistic.rs) · [Method and limits](METHODS.md)

**A score that grows with sample size.** The experimental neighbour-count heuristic uses target counts inside two source-dependent radii. With the neighbour rank fixed, its lowest possible score grows as half the natural logarithm of the number of observations, up to a bounded term. Independent sources and target can attain positive scores. On four specified observations at rank two, the lower and upper endpoints are about 1.262 and 1.679 nats. The exact count bounds and the floating-point tests concern this project-defined heuristic. [Derivation and Rust comparison](audit/evidence/heuristic-sketch-sample-size.md)

**What the recorded configuration means.** The uncertainty experiment chooses circular blocks of observations from a random starting position and samples blocks without replacement. Its run log now records that procedure. A separate exact binary64 sum keeps 34 unsigned 64-bit words for each sign on supported 32- and 64-bit systems, or 68 words in total. The normalized invariant report uses it for both a sum and a quotient. [Experiment and run-log test](crates/pid-core/src/bin/exp0.rs) · [Arithmetic and storage](NUMERICAL_ASSURANCE.md)

**When different distances have a small spread.** Chebyshev distance is the largest absolute coordinate difference. Let $p=1-2^{-53}$, the binary64 value immediately below one. The points $(0,0),(p,0),(0,1)$ have pairwise distances $p,1,1$. Their nearest-neighbour distances are $p,p,1$. For each list of three distances, divide the sum of the squared deviations from its mean by three and take the square root. Both standard deviations equal $2^{-53}\sqrt{2}/3$, about $5.234\times10^{-17}$. The original calculation reported zero for the pairwise spread in one row order. Exchanging the last two rows gave about $6.410\times10^{-17}$. Subtracting a common offset retains the difference between adjacent represented distances. On 102 specified inputs, the revised code passed all 990 numerical comparisons and returned the expected errors on 12 inputs. [Original readings, correction and Rust tests](audit/evidence/geometry-distance-spread/README.md)

---

### What did the Linux logarithm checks establish?

**Two existing inequalities.** Lean is a proof checker. Mathlib is its mathematics library. Let $x$ be a series parameter with $0 \leq x < 1$. Two Mathlib statements use a finite sum of odd powers of $x$ to bound one half of the natural logarithm of $(1+x)/(1-x)$. A Linux run checked both statements and repeated the check in a fresh process. [Statements and original runs](audit/formal/real-log-library-read/HOSTED-RESULTS.md)

**A sharper bound.** The remainder is this half-logarithm minus the finite sum. With $n$ terms, the sharper upper bound divides the existing bound on the remainder by the next odd exponent, $2n+1$. Four registered attempts failed. The later proof on page 57 is separate. The first text used a forbidden expression. On each of the next three attempts, Lean compiled the model and rejected the proposed proof. The records retain the original expressions and compiler messages. [Four proof attempts and their outcomes](audit/formal/real-log-odd-tail/HOSTED-RESULTS.md)

**A type check for a count-table function.** Given a categorical count table, a rule and a component, Lean checked the expression that converts a rational factor to a real number and takes its natural logarithm. The first Linux run stopped at the joint import. After a source-header correction, the three fresh checks passed. Lean also rejected the deliberately incorrect request for a natural-number result at the intended line. The run checked 53 commands. That run left equality with an empirical information average open. The next page gives the later proof for the model that uses the same inverse matrix. [Original and corrected imports](audit/formal/decoded-real-log-import/HOSTED-RESULTS.md) · [Recorded commands and compiler outputs](audit/formal/decoded-real-log-import/history/two-linux-runs/README.md)

---

### From a count file to 108 real information values

A row records one distinct combination of three source labels and a target label. Its positive count says how many observations have that combination. The accepted file defines the entire empirical distribution. A match on any one of the source groups in a rule is sufficient. All labels in that group must agree. Makkeh, Gutknecht and Wibral define the categorical shared-exclusions measure used here. [Defining paper](https://doi.org/10.1103/PhysRevE.103.032149)

**What the proof adds.** At each occupied row, count the observations that match the source rule, the target, and both. These counts give the informative, misinformative and signed factors. First multiply the factors over observations, or first take the logarithm at each row and average with its count. Six new Lean declarations prove that the two calculations agree at each of the 108 returned positions. These positions cover 18 rules, three components, and values before and after the lower contributions are removed. Both calculations use the same inverse matrix to remove those contributions. [Exact definitions and proof](audit/formal/sxpid3-decoded-real-means/README.md)

**A negative contribution.** The three equally frequent outcomes are 1011, 1101 and 1110. The final bit is the target. For a match on source 2 or source 3 the informative product is $(3/2)(3/2)(3/3)=9/4$. The target counts are $2,2,1$. Each match contains just one row with the query target. The misinformative product is $2\cdot2\cdot1=4$. The only lower rule also accepts a match on source 1. That source is constant, so both lower products are one. Removing them leaves the two products unchanged. Their quotient is $9/16$. The exact signed mean is $\ln(9/16)/3<0$ nats. Comparing the positive product with one gives all three possibilities, including exact cancellation. This comparison supplies a reference when rounded software values are near zero. [Worked counts and printed proof](output/pdf/categorical-decoded-inversion.pdf)

**Why 108, 166 and 168 differ.** Record a 1 for each input that matches the query and 0 otherwise. A rule is monotone if changing a 0 to a 1 cannot turn acceptance into rejection. To count the rules for three sources, list the 256 possible tables of answers on the eight input patterns. Discard a table if a single such change violates monotonicity. This leaves 20 tables. Exclude the two constant answers. Each of the remaining 18 rules accepts the full match and rejects the pattern with no matches. Keep each accepted set for which no proper subset is accepted. These are the groups in the rule. They can have different sizes. Four sources give 65,536 tables on 16 patterns. The same test leaves 168 monotone tables and 166 nonconstant ones.

There are only **18 signed atoms** for three sources. At each rule, two cumulative components determine the signed difference. Compute each component’s atom by subtracting each strictly lower atom once, starting at the bottom. This determines all 108 entries from 36 cumulative inputs. The inputs come from one table and can obey further constraints. Repeating the count at four sources gives $166\times3\times2=996$ entries if we use the same format. The three-source proof does not cover that larger report.

The new order recursion and the interval proof appear below. A separate solver and compiled software remain open. Ten recovered studies give the original definitions, finite tests and recorded failures. [Study index](audit/research/categorical-studies-index.md)

---

## Why 168 is a different count

Give each source one bit. It is 1 if that source agrees with the query. A rule is **monotone** when adding a matching source cannot change yes to no. For three sources there are eight patterns of matches, hence $2^8=256$ possible tables of answers. Test each change of a single 0 to a 1. Successive changes cover all inclusions. Exactly 20 tables pass. With four sources, 168 of $2^{16}$ tables pass.

![The 20 by 20 grid counts four-source rules. Compare this with the 108 entries for three sources.](audit/research/categorical-decoded-inversion/figures/count-rules.svg)

**Count a second way.** Fix the fourth bit first at zero, then at one. The two remaining tables must each be monotone. Each yes in the first must also be a yes in the second. These conditions suffice because every single-bit change is now covered. There are 129 such ordered pairs of nonconstant three-source rules. Add 20 pairs with first table always no and 20 with second table always yes. One pair occurs twice. Thus $129+20+20-1=168$. Exclude the two constant answers to get 166 rules. [Gutknecht, Wibral and Makkeh, definition 1 and page 7](https://arxiv.org/abs/2008.09535v2)

---

## How to read one of the 108 positions

An admissible rule accepts the pattern in which all sources match. It rejects the pattern in which none match. Every accepted pattern contains a **minimal** accepted set of matches. To find one, remove sources as long as acceptance survives. Conversely, every pattern containing such a set passes by monotonicity. This gives exactly one family of alternative groups per rule. No group contains another. Minimal means that removing any member fails within that group. The groups need not have the same size. For example, accept source 1 alone or the pair 2 and 3 together.

**Position key.** For three sources there are $20-2=18$ rules. Give sources 1, 2 and 3 the numbers 1, 2 and 4. Add within a group. Thus group 3 needs sources 1 and 2, whereas group 4 needs only source 3. Semicolons separate rules below. A comma within parentheses means that either group suffices. Read left to right, then top to bottom. Start the rule index $i$ at zero.

$$
\begin{gathered}
 1\,;\ 2\,;\ 3\,;\ 4\,;\ 5\,;\ 6\,;\ 7\\
 (1,2)\,;\ (1,4)\,;\ (1,6)\,;\ (2,4)\,;\ (2,5)\,;\ (3,4)\\
 (3,5)\,;\ (3,6)\,;\ (5,6)\,;\ (1,2,4)\,;\ (3,5,6)
\end{gathered}
$$

**Check 129 by hand.** For each rule count the rules that accept all its minimal patterns. Acceptance then extends to every larger pattern. For rule 1 the permitted choices are $1,(1,2),(1,4),(1,6),(1,2,4)$. Applying the test in the order above gives

$$
 \begin{aligned}
 &(5+5+13+5+13+13+18)\\
 &\quad +(2+2+4+2+4+4)+(10+10+10+1+8)=129 .
 \end{aligned}
$$

Choose a stage $s$, zero for cumulative and one for atom. Choose a component $b$, zero for informative, one for misinformative and two for signed. The position is $54s+18b+i$, from 0 to 107. For source 2 alone the signed positions are 37 and 91. For sources 1 and 2 together they are 38 and 92. [Exact order](audit/research/categorical-decoded-inversion/stock/prerequisite/RegistryData.lean) · [Position calculation](audit/research/categorical-decoded-inversion/stock/prerequisite/A2Model.lean)

**How many values must we supply?** The 36 cumulative component values determine the remaining entries. They too come from a single table and may satisfy further constraints. Only 18 entries are signed atoms. Four sources would give $166\times3\times2=996$ entries in the same format. The three-source proof does not cover that larger report.

---

## When does the cumulative value equal the atom?

Take the ordered triples 000 twice and 010 once. The middle source gives the target. For every rule in the figure all alternative groups contain source 2. Thus each selects the two copies together or the single remaining row. The cumulative signed product is $(3/2)^2\,3=27/4$. The other 13 rules each allow at least one group of constant sources. They always match, so their cumulative products are one.

![Five rules give the same total. Subtraction leaves the full mean at source 2 alone.](audit/research/categorical-decoded-inversion/figures/middle-source.svg)

**Start with the least restrictive rules.** A rule below another accepts every pattern it accepts. Below any always-matching rule the products are again one. Their atom products therefore stay one by successive division. Each of the five displayed rules includes the contribution from source 2 alone. This is the lowest displayed rule. Its product stays $27/4$. For each of the other four, dividing once by that product leaves one. The two routes to the top do not count source 2 twice.

**Correction.** At source 2 alone the two signed means coincide. An earlier guide implied otherwise. For sources 1 and 2 together the cumulative mean is about 0.6365 nats and the atom is zero. [Exact input](audit/research/categorical-decoded-inversion/examples/revealing.json) · [Test of the labels and products](audit/research/categorical-decoded-inversion/checks/FILES.md)

---

## Why seven passes are sufficient for three sources

For $n$ sources, a nonconstant monotone rule accepts from 1 through $2^n-1$ patterns. Moving to a strictly lower rule adds at least one pattern. Let $h$ be $2^n$ minus the number accepted. A strictly lower rule has smaller $h$. This order uses all possible patterns. Looking only at the patterns present in a file can merge the five rules of the example.

Let $v_i$ be a cumulative mean at rule $i$. Use the same component throughout. Let $k$ count completed passes. Set all starting atom values $a_i^{(0)}$ to zero. At each pass $k+1$, read only the results of pass $k$.

$$
 a_i^{(k+1)}=v_i-\sum_{j\prec i}a_j^{(k)} .
$$

Here $j\prec i$ denotes a strictly lower rule. The first pass is correct when $h=1$ because there is no such rule. If all entries through height $k$ are correct, every term subtracted at height $k+1$ is correct. Previously correct entries stay correct. Thus $2^n-1$ passes suffice. To work with products start at one and divide by every strictly lower atom product. Taking a logarithm and dividing by the positive total count gives the same recursion.

**Can the last pass matter?** For each rule in turn, set just its cumulative input to one and the others to zero. This tests each column of the linear map. It need not describe a physical distribution. The exact integer comparison gives the following differences at the top rule when only the bottom input is one. The sign is the earlier answer minus the final answer.

| Sources | Final pass | Difference | Nonzero entries in the inverse |
|---:|---:|---:|---:|
| 2 | 3 | $-2$ | 9 |
| 3 | 7 | $-48$ | 65 |
| 4 | 15 | $-1{,}680{,}384$ | 1,417 |

This tests simultaneous updates. A calculation that finishes lower rules first can use them immediately. [Both inverse identities and finite checks](audit/research/categorical-decoded-inversion/checks/reference.py)

---

## Does the software return the correct label and sign?

**First check exact values.** One wrong label can leave a numerical comparison unchanged. On the file where source 2 gives the target, swap the labels at positions 37 and 38. Both products are $27/4$. The full entries differ. Lean checked the four literal input files against all $4\times108=432$ labelled products. It confirmed the inequality after the swap and rejected the attempted use of the original equality. Adding one newline to any of the four accepted files gives a rejected input. These are finite checks in addition to the general result for the mathematical reader.

**Then test finite precision.** For one, two or three observations there are 1, 2 or 5 ways to group equal labels in one ordered column. For three observations, all can match, all can differ or one of three pairs can match. With $n$ source columns and one target, this gives $1+2^{n+1}+5^{n+1}$ tables up to renaming within columns.

| Sources | Tables | Signed mean atoms exactly zero | Returned as nonzero |
|---:|---:|---:|---:|
| 2 | 134 | 347 | 48 |
| 3 | 642 plus 4 examples | 10,243 | 1,172 |
| 4 | 3,158 | 515,627 | 13,164 |

Use the general Rust calculation once per table. For four sources, 8,202 of the 13,164 residuals were negative and 4,962 were positive. The largest magnitude was below $8.33\times10^{-17}$ nats. No mathematically nonzero signed atom had the wrong sign on these inputs. Atoms with very small true magnitudes can occur on larger tables. Do not force small numbers to zero. Compare exact products when the sign matters.

**Size of the test.** Count one term per occupied row and one per table for the mean. This gives 502, 2,515 and 12,502 terms for two, three and four sources. At each rule, test three components for the atom and for the cumulative value rebuilt by addition. Repeat the first two cases with the specialised routines. Each build gives

$$
6[2(4\cdot502+18\cdot2515)+166\cdot12502]=13{,}019{,}328
$$

comparisons, including repeated data. The largest absolute difference from the rounded reference was below $2.23\times10^{-16}$ nats.

**Limits.** The tolerance of $10^{-12}$ nats tests numerical agreement. It cannot certify exact zeros. These computations use categorical observations and do not test sampling accuracy or a continuous estimator. [Plan](audit/research/categorical-decoded-inversion/checks/PLAN.md) · [Results and replay](audit/research/categorical-decoded-inversion/checks/REVIEW.md)

---

## Can one small-number cutoff preserve the right sign?

Take a signed mean atom in nats. A simple rule would set it to zero if its magnitude is below a common cutoff. Compare these two different count tables. Both use categorical shared exclusions.

**A. A true zero.** Take source triples 000, 001 and 010 once each. The target is always zero. The informative and misinformative factors coincide for every match. Subtracting lower terms preserves that equality. Require sources 2 and 3 both to match. The [Rust calculation](audit/research/categorical-decoded-inversion/checks/residue.json) subtracted two rounded values near 0.095894 and returned about $-4.16\times10^{-17}$ nats.

**B. A negative mean.** Start with triples 101, 110 and 111 once each, with targets 1, 1 and 0. Put $m=10^{17}$. Add triple 122 with target 0 on $m$ observations and target 1 on $2m$ observations. Now $N=3(1+m)$. Match source 2 **or** 3. The only lower rule also accepts source 1. It always matches and gives signed product one.

For each query divide its target fraction among matches by its fraction overall. For the first two queries this is $(1/2)/(2/3)=3/4$ each. For the third and the two new queries the fractions coincide. The atom product is $(3/4)^2=9/16$. The exact mean is $\ln(9/16)/N$. Its magnitude is less than $3\times10^{-18}$ nats. To check this, integrate $1/t$ from $t=1$ to $16/9$. The integrand stays strictly below one after the first endpoint. Thus $\ln(16/9)<7/9$. Divide by $N$.

![A rounding error at a true zero is larger than a genuine negative mean on another table.](audit/research/categorical-decoded-inversion/figures/small-sign.svg)

The second value comes from counts. We did not run Rust on the expanded table. Check the product against one before rounding. A negative mean alone says nothing about statistical significance. [Calculation and adverse cases](audit/research/categorical-decoded-inversion/checks/SMALL.md) · [Replay](audit/research/categorical-decoded-inversion/checks/small.py)

---

## From four observations to one information value

One observation records three source labels and one target label together. Write the target after the semicolon. Suppose four observations are (0,0,0;0), (0,0,0;0), (1,0,0;0) and (1,1,0;1). A **joint key** is a distinct tuple of all four labels. The three keys have **multiplicities** 2, 1 and 1. These counts give empirical probabilities 2/4, 1/4 and 1/4. Repeating a measurement increases its key's count.

In the categorical method of Makkeh, Gutknecht and Wibral, each rule lists one or more nonempty source sets. None contains another. The **matching event** $A$ occurs if all labels in at least one set match the query. At an observed outcome with target label $t$, local redundancy is $\ln[P(T=t\mid A)/P(T=t)]$. Redundancy is its probability-weighted mean. [Defining categorical paper](https://doi.org/10.1103/PhysRevE.103.032149)

Use the first observation as the query. Select the rule “source one has the query value”. Two of all four observations match. Of the three observations with target zero, two match. The informative component is the surprise of the match, $-\ln(2/4)=\ln 2$ nats. The misinformative component is its surprise conditional on that target, $-\ln(2/3)=\ln(3/2)$ nats. Subtracting gives the signed local redundancy $\ln(4/3)$ nats at this query. To get a mean, calculate the local value at each key and weight it by that key's share of observations. [Defining components in the categorical paper](https://arxiv.org/abs/2002.03356v5)

The three-source certificate reports 18 rules. At each rule it gives a cumulative value and an atom. The cumulative includes the atom at that rule and the atoms at all strictly lower rules. Subtract the strictly lower atoms to obtain the atom at the chosen rule. For each of these two quantities it reports informative, misinformative and signed values. One **output coordinate** therefore identifies a rule, quantity and component. These choices give 108 coordinates for the entire counted table. A physical sensor coordinate, such as the vertical force component, is an input measurement. [Six complete certificate examples](audit/research/three-source-six-certificate-observations/README.md)

---

## When two complete count files represent the same counts

The table has three source states and one target state at each occupied key. Give each key its positive integer count. Assign zero to every absent key. The **suffix** is the sequence of bytes after the table. A state reader consumes one bracketed list of one to 64 quoted tokens and leaves the suffix intact. The shortest state uses five bytes. The longest uses 8,385 bytes. [State proof and examples](audit/research/categorical-state-arrays/README.md) · [State report](output/pdf/categorical-state-arrays.pdf)

Let $E(T)$ be the canonical bytes for an admitted table $T$. The prefix reader returns $T$ and suffix $s$ exactly when its input is $E(T)$ followed by $s$. Here $s$ can be any sequence of bytes. The complete-file reader also requires an empty suffix. The table must obey the byte, count and ordering limits in the section on reconstructing integer counts. Two such files are equal exactly when their integer counts agree at every key. [Whole-input proof](audit/research/categorical-whole-count-input/README.md) · [Illustrated report](output/pdf/categorical-whole-count-input.pdf)

![Byte lengths in the shortest complete input. Using counts one and nine at its only key gives the same empirical law and different file bytes.](audit/research/categorical-whole-count-input/figures/count-input-boundaries.svg)

For one row with count one and four one-character tokens, the row needs 70 bytes. The complete file needs $86+1+70+1+81=239$ bytes. Changing the digit to nine leaves the empirical probability at one and changes the file. This matters when two programs need the original number of observations.

Stock Lean 4.34.1 checked nine state-array statements and, in a separate field, 28 complete-input statements. The original Python file reader accepted 14 examples and rejected 43. They include files at four mebibytes and one byte above. The Rust categorical estimator takes observations. A separate proof gives the first row count that can reach four mebibytes. It is 117 if counts may vary and 125 if all counts equal one. With 116 rows the sharp maximum is 4,182,540 bytes. The 28 Lean statements do not prove these new extrema. [Capacity proof and original file checks](audit/research/categorical-whole-count-input/row-capacity/MINIMUM-OCCUPIED-ROWS.md)

The output certificate and universal agreement with an executable reader require further proof. [Formal scope and costs](audit/research/categorical-whole-count-input/EVIDENCE.md)

---

## Which observations enter a shared source event?

Take a finite table with three categorical sources, one target and a positive integer count for each occupied four-state key. A **query** specifies all four states. A **branch** lists source positions that must all match the query. A row belongs to the **source event** if it matches at least one branch. Count a matching row once, with its stored weight. Let $N$ be the total weight, $U$ the source-event weight, $T$ the weight with the query target and $V$ the weight in both events. [Count definitions and proof](audit/research/categorical-counted-events/README.md)

![Three rows with counts 2, 5 and 7. Requiring matches in both source positions gives source and joint counts 7 and 2. Allowing either position gives counts 14 and 9.](audit/research/categorical-counted-events/figures/counted-event-example.svg)

Give the keys $(0,0,0,0)$, $(0,0,0,1)$ and $(0,1,0,0)$ counts 2, 5 and 7. Query the first key. Requiring both of the first two sources selects the first two rows. Only the first also matches the target. Thus $(N,U,T,V)=(14,7,9,2)$. Allowing either source selects all three rows and gives $(14,14,9,9)$.

The local informative term is $\ln(N/U)$ and the misinformative term is $\ln(T/V)$ in nats. Both are finite exactly when $V>0$. The joint count is at most the source count and at most the target count. Both counts are at most $N$. Change the query to $(0,0,1,0)$ and require both sources 1 and 2 to match. The target stays zero. The logarithm arguments remain 2 and $9/2$. For the rule that accepts either match, both arguments are 1. This full key has weight zero. The empirical mean weights each occupied full key by its count divided by $N$. [Absent-query cases](audit/research/categorical-counted-events/MISSING-QUERY.json)

For every table accepted by the specified mathematical reader and every one of its 18 registered source rules, the four computed totals equal these weighted event counts. The 21 checked statements use the decoder’s returned table. The earlier 22 statements apply to general labeled indices with natural weights. [Exact checks and limits](audit/research/categorical-counted-events/EVIDENCE.md) · [Illustrated study](output/pdf/categorical-counted-events.pdf)

---

## When do three target counts recover a rule comparison?

For three named categorical sources, a **rule** accepts a row if it matches the query on every position of at least one branch. Each of the 18 rules is written without redundant branches. A more permissive rule accepts every pattern accepted by a more restrictive rule. The source count and the source-and-target count of the restrictive rule are then at most the corresponding counts of the permissive rule. The converse holds when the inequality must hold for all admitted tables and occupied queries. [Rule definitions, proof and its order convention](audit/research/categorical-count-order/README.md)

![The three target counts for a match on both sources 1 and 2 are 2, 1 and 1. For source 1 alone they are 3, 1 and 2. All six proper, nonempty patterns of agreement on the three source positions occur in this table.](audit/research/categorical-count-order/figures/count-order-chains.svg)

One artificial table tests all 324 ordered comparisons. Keep the same source query at each of three distinct targets. At each target the corresponding full query key occurs in the table. For each rule, read its three joint counts and compare them coordinate by coordinate. The figure compares two of the 18 rules. Requiring both sources 1 and 2 gives counts $(2,1,1)$. Requiring source 1 alone gives $(3,1,2)$.

Under this measurement procedure, three target queries and nine distinct occupied joint keys are necessary. Nine unit counts attain both bounds in an 807-byte input. The 16 kernel-checked declarations concern the specified decoded count model. The finite test also checks the original 18-rule register. [Input and complete count matrix](audit/research/categorical-count-order/single-table/README.md) · [Formal and finite scope](audit/research/categorical-count-order/EVIDENCE.md)

---

## When can a wrong outcome label hide a false implication?

Keep the nine equally weighted records in the preceding example. Fix the source query at 000. Independently of the original pair, keep its target with probability $1-e$. With probability $e$ draw a fresh target from the three equally likely labels. The parameter $e$ ranges from zero to one. The new label can equal the old one. A **false inclusion** is a pair of rules for which the first accepts a pattern that the second refuses, although their measured joint counts suggest inclusion.

![There are 0, 6, 24 and 60 false inclusions in the four specified ranges. Filled and open dots mark which endpoint is included.](audit/research/categorical-target-replacement/figures/replacement-thresholds.svg)

The exact joint law gives zero false inclusions below $3/5$, six from $3/5$ up to $3/4$, 24 from $3/4$ up to one, and 60 at one. Each lower endpoint is included. All 129 genuine inclusions survive. The signed local information values keep their original order at each fixed target while $e<1$. At complete replacement they are all zero. These are different comparisons of the same categorical events. [Complete derivation and known-rate inverse](audit/research/categorical-target-replacement/README.md) · [Illustrated study](output/pdf/categorical-target-replacement.pdf)

Random finite tables give other results. Relabel the nine fixed records independently at $e=1$. Only 72 of the 19,683 equally likely assignments retain all three occupied queries and all 324 correct comparisons. If instead each complete record is drawn independently from the original nine equally likely keys, success requires all nine keys to appear. The first sample size for a 95 percent chance is 44. These numbers can guide a test of a sensor log reader under the specified artificial designs. [All finite assignments and independent sampling checks](audit/research/categorical-target-replacement/EVIDENCE.md)

---

## How many independent test tables do we need?

Each record has three binary source states and a fair binary target. Choose one common source query. Within each designed distribution the three sources and the target are mutually independent. Thus the joint probability of a rule and a target label is the rule's source probability times the label probability. All labels in one table give the same ordering. Across tables we can choose different source match probabilities.

![Target-zero counts for the three one-source rules. The four variables are mutually independent within each table.](audit/research/independent-categorical-order/figures/product-source-counts.svg)

Three tables are necessary and sufficient to test all 324 logical comparisons by these counts. Give the three source match probabilities the values $7/8$, $1/2$ and $1/8$, and rotate their positions across tables. Give every joint cell its exact positive integer count out of 256. Requiring source 1 alone has target-zero counts $(112,16,64)$. Requiring source 3 alone gives $(16,64,112)$. Only the first table rejects the false comparison by its target-zero counts, because 112 exceeds 16. Removing any one of the three tables loses 15 correct refusals. [Construction, proof and native count checks](audit/research/independent-categorical-order/README.md)

For $n\ge2$ named binary sources the exact minimum number of such distributions is $\binom{n}{\lfloor n/2\rfloor}$, the number of subsets of size $\lfloor n/2\rfloor$. This counts tables. For three sources the smallest such three tables have 48 observations each. Rotate $3/4,1/2,1/3$ with a fair target. At target zero, $18>12+8-4$ and $9>8$ separate the first source from the union of the others and the first pair from the third. The weakest decisive difference falls from 40 to one. Omitting corresponding tables loses 15 refusals with 14 in common. These counts give no sample size for recordings. A direct Boolean calculation gives the logical answer. The tables test whether a count reader reproduces it for these independent inputs. [Illustrated study](output/pdf/independent-categorical-order.pdf)

---

## Why the same rule can give a higher and a lower signed score

An event count and a signed pointwise score answer different questions. At an occupied query, let $q$ be the probability of the query target among rows accepted by the rule. Let $p$ be the probability of that target in the whole table. Both probabilities are positive. The signed score is $\ln(q/p)$ nats. Both rules use the same $p$.

Any two unequal rules disagree on a source agreement pattern. Choose one source vector for the query and a second vector with that pattern of matches. Record three unit observations. Place the query vector at both target labels a and b. Place the second vector only at a. The rule that accepts the second vector gives target probabilities $(2/3,1/3)$. The rule that rejects it gives $(1/2,1/2)$. Subtracting the accepting rule's score from the rejecting rule's score gives $\ln(3/4)$ at a and $\ln(3/2)$ at b.

Both full query keys are occupied. For a selected pair, three occupied keys and three observations are necessary and sufficient. A different construction covers all 153 unordered rule pairs in one table. It uses eight occupied keys and 65 observations. Eight keys are necessary for this full comparison under the specified common query. The minimum observation count across all such tables remains open. These scores are local cumulative shared-exclusions values before inversion into atoms. [Signed computations and positive-query conditions](audit/research/categorical-count-order/README.md) · [Illustrated study](output/pdf/categorical-count-order.pdf)

---

## How do exact products give the 108 categorical values?

A count file lists the distinct combinations of three source labels and one target label. Each entry gives the number of observations with that combination. For an observation, a **source rule** selects the observations that match specified source labels. The informative factor is the total count divided by the matching count. The misinformative factor is the number in the observation's target class divided by the number in that class that also match the rule. All denominators are positive at an observed combination. [Source events and counts](audit/research/categorical-counted-events/README.md)

![Two distinct source triples have counts two and one. The diagram compares two target assignments for the same three observations.](audit/research/categorical-decoded-inversion/figures/count-products.svg)

Take two observations with source values $(0,0,0)$ and one with $(0,1,0)$. Require the first two sources to match. Multiplying the three informative factors gives $(3/2)^2(3/1)=27/4$. With a constant target the misinformative product is also $27/4$, so their quotient is one. When the target equals the second source the misinformative product is one. The signed cumulative mean becomes $\ln(27/4)/3$ nats. The atom at this rule remains zero. Source 2 alone already supplies that mean. [Illustrated proof](output/pdf/categorical-decoded-inversion.pdf)

For every file the mathematical reader accepts, seven checked statements recover all 108 positive rational products. Each position specifies one of 18 rules, one of three information components, and either the cumulative value or the atom assigned to that rule alone. Multiply the atom product at each rule below the chosen rule, then multiply by the atom product at the chosen rule. This recovers its cumulative product with each rule counted once. In a separate comparison, two calculations agreed on 2,160 products across 20 files, including the 648 entries of six earlier certificates. One signed atom product was $9/16$, giving a negative average. The universal proof concerns rational arithmetic. Logarithm evaluation, certificate rounding and the numerical Rust functions have separate checks. [Original 54 cumulative products](audit/research/categorical-decoded-cumulative-products/stock/README.md) · [Joined result](audit/research/categorical-decoded-inversion/README.md) · [20 files and adverse tests](audit/research/categorical-decoded-product-checks/README.md) · [Four-page report](output/pdf/categorical-decoded-product-checks.pdf)

---

### Choosing a series order for a known amplitude range

Keep the same three source angles, target angle, radian scales and population density. Only the joint term is truncated. Let $R_*$ be the first four-moment threshold in the section on four even moments. The error target is strictly below one part per million for the positive average top atom.

| Total amplitude $r$ | Choice with a stated guarantee |
|---|---|
| $r=0$ | Return the exact atom zero. The absolute error is zero and the relative error is undefined. |
| $0<r<R_*$ | Four even joint moments suffice in every direction. |
| $R_*\le r\le1/2$ | Seven suffice in every direction. At $R_*$ four moments reach equality on the first harmonic axis. |
| $1/2<r\le1$ | Use 7,278 for a guarantee that includes radius one. A specified smaller range can require fewer terms. |
| $r>1$ | The assigned weight is negative on an open set. It cannot define this density. |

For $0<r\le1/2$, the seven-moment error is at most $143/268435456$, below $10^{-6}$. On the second harmonic axis at $r=1/2$, the six-moment error is at least $297/278921216$, above $10^{-6}$. Thus seven is the least order for a guarantee over the whole half-amplitude range. An uncertain input needs a method valid throughout its interval. Use seven if that interval stays in $(0,1/2]$ but a comparison with $R_*$ remains unresolved. Rounding, parameter fitting and nearest-neighbour estimation require separate accuracy bounds. [Proof and rational endpoint calculations](audit/research/angular-ray-monotonicity/EXPOSITION.md) · [Range conditions and a mixture example](audit/research/angular-ray-monotonicity/MODEL-SELECTION.md)

As an example of a different input assumption, take a fair bit $X$ and an independent fair operating condition $C$. Let $T=X$ when $C=0$ and $T=1-X$ when $C=1$. For each known condition, $X$ gives the target, so $I(X;T\mid C)=\ln2$ nats. In the pooled table all four pairs are equiprobable, so $I(X;T)=0$. This last calculation concerns a finite categorical law. The angular truncation guarantee still requires the four-angle population above. [Categorical definition](https://doi.org/10.1103/PhysRevE.103.032149)

---

## What does a zero at one sensor setting tell us?

Fix a reference reading for each sensor. The **agreement pattern** lists the sensors that match their reference readings. A shared-exclusion rule accepts a pattern when it satisfies any of the rule's specified sets of matches. In the example, the reference is 000. The first sensor can read 0, 1 or 2. The other two always read 0.

![Four observations before and after comparing the source labels with the reference 000.](audit/research/categorical-agreement-and-test-size/figures/query-agreement.svg)

Readings 100 and 200 predict different target labels. They give the same agreement pattern, since both differ from 000 only at the first sensor. After grouping by pattern, each group gives each target with probability one half. All 18 rules have zero signed local shared information at both targets. The original readings still give $\ln(2)/2$ nats of mutual information about the target.

At the fixed reference, compare the probability that a rule matches and the target has label $t$ with the product of the two separate probabilities. Equality for all rules and every target label with positive probability holds exactly when the **agreement pattern** and the target are independent. All the corresponding signed information values are finite exactly when the complete source reference occurs with each such label. When the pattern determines the original readings, independence also holds for those readings. Otherwise the original contingency table directly tests what grouping can hide.

A separate result gives the smallest complete test of the rule-count ordering for three mutually independent, nonconstant binary sources when all three target labels occur at the same reference. One test table needs just **ten distinct joint keys and sixteen observations**. If all three source bits must be fair, it needs twenty-four observations. The target can depend on the sources. These are exact test-table sizes. A probability of seeing those keys in random data requires a sampling model. [Proofs and original cases](audit/research/categorical-agreement-and-test-size/README.md) · [Sampling checks](audit/research/categorical-agreement-and-test-size/EVIDENCE.md) · [Seven-page report](output/pdf/categorical-agreement-and-test-size.pdf)

---

## How a newly generated label changes shared information

Suppose a forecaster knows a sensor reading $R$ and wants to predict a target $T$. Draw a label $C$ independently of the pair $(R,T)$. The label cannot improve the ideal forecast given $R$. It can still change the shared term of the categorical measure defined by Makkeh, Gutknecht and Wibral. That measure uses the event that a reading or a label matches the observed value. [Defining paper, Sections II–III](https://arxiv.org/pdf/2002.03356v5)

![The difference between the mutual information and the signed shared mean for different independent-label probabilities. With one label held at probability one half, the gap stays above zero.](audit/research/independent-label-shared-exclusions/figures/label-gap.svg)

Fix a finite distribution in which the reading and target are dependent. As the label design varies, the signed shared mean approaches the mutual information of $R$ and $T$ exactly when the **largest label probability approaches zero**. For example, let $R=T$ be a fair bit. Keep one label of probability one half. At each integer stage $j\ge1$, divide the other half into $2^j$ equal parts. The limiting shared mean is $\ln 2-\tfrac12\ln(3/2)$, about 0.490415 nat. The original reading still carries $\ln 2$ nats. A constant label gives zero shared mean. When $R$ and $T$ are independent, the shared mean is zero for every independent label design.

For $m$ equally likely labels, the gap has order $1/m$ if a target of positive probability is absent at some observed reading. With dependent variables and all those targets possible at every observed reading, the order is $1/m^2$. These are bounds for a fixed distribution. The program also checks 426 finite designs and five refinements. [Proof, assumptions and costs](audit/research/independent-label-shared-exclusions/README.md) · [Exact and numerical checks](audit/research/independent-label-shared-exclusions/EVIDENCE.md) · [Seven-page study](output/pdf/independent-label-shared-exclusions.pdf)

---

## Replacing a sensor label and selecting observations

One observation records a retained reading $R$, a target $T$ and a label $C$. **Replacing** every label by one constant keeps every original observation. The frequency of each pair $(R,T)$ stays the same. **Selecting** observations with a particular label $c$ keeps only the original matches. When the label occurs, the resulting frequencies give the conditional distribution of $(R,T)$ given $C=c$. If the label never occurs, the selected sample is empty.

Give each triple in this example one observation, in reading, target and label order. With $(0,0,0),(0,0,1),(1,1,0),(1,1,1)$, select label 0. Two observations remain. The pairs $(0,0)$ and $(1,1)$ still have probability one half each. With just $(0,0,0),(1,1,1)$, selecting label 0 leaves only $(0,0)$. Replacing both labels instead would keep both pairs equally frequent. Selecting label 2 in either example gives no conditional frequency.

The October room-occupancy screen reports 8,204 observations with zero occupants among the 8,931 with motion label 00. Across all 10,129 observations, 8,228 have zero occupants. The fractions $8204/8931$ and $8228/10129$ differ. For this recording, selecting label 00 changes target frequencies, so it also changes the joint frequencies of any retained reading and the target. The archive calls the retained reading $X$. [Original screen, lines 71–72 and Section 2](audit/archive/retained-worktree-fragments-20261113/payload/shared-pending-v1/output/CONSTANT_CHANNEL_OCCUPANCY_SCREEN_2026_10_12.md.txt) · [Two examples, original digest and exact check](audit/research/independent-label-shared-exclusions/CONSTANT-RECODING.md)

---

## What can two sensors tell us about the change before we see a third?

One observation in the UCI room recording gives two motion bits and a manually recorded number of people, from zero to three. Suppose we keep a third reading on each observation but replace both motion bits by zero. Define the *movement* as the sum of the absolute changes in all 18 mean signed contributions of the finite categorical shared-exclusions measure. Each contribution is measured in nats.

The measured table alone gives a sharp minimum. Compute the four signed contributions for the two motion bits and add their absolute values. The result on the 10,129 observations is about **0.248003 nats**. A constant third reading attains this value. A hypothetical third reading equal to the recorded count gives **1.133266 nats** on the same observations. The two motion bits then add zero conditional mutual information given the third reading. The exact maximum over admissible third readings remains open.

![Two motion bits and the occupant count fix four group sums. The right panel shows two attained totals and an upper bound for one retained reading.](audit/research/signed-motion-marginal-envelopes/figures/motion-groups.svg)

Two of the 18 contributions share a total drop of about 0.107273 nats, measured before minus after replacement. At least one drops by more than 0.05363 nats, although either one can be the larger. Lyu, Clark and Raviv give the underlying two- and three-member sums in Corollary 1, Eqs. (8)–(9). The present calculation applies finite shared-exclusions events to a specified replacement and proves when the lower bound is attained. [Primary source](https://arxiv.org/pdf/2508.05530v2#page=9) · [Proof, assumptions and computational cost](audit/research/signed-motion-marginal-envelopes/README.md) · [Eight-page report](output/pdf/signed-motion-marginal-envelopes.pdf)

---

## What do the recorded light level and the later decisions add?

For the same room observations, add a light reading to the two motion readings. Set it to one above zero lux and to zero otherwise. Replacing both motion bits by zero moves the 18 mean signed contributions by **0.486127 nats** on all 10,129 timestamps. The two shared contributions drop by about 0.034349 and 0.072923 nats.

On the later 5,888 timestamps those drops are 0.041887 and 0.044941 nats. Both pass a tolerance of 0.05 nats in either direction. A separate check of the saved results found that the light-only contribution rises from about −0.013296 to +0.060268 nats. Its change exceeds the same tolerance. Checking just the two shared contributions would miss this change.

![Changes in signed contributions on all and later observations, with decisions from probability tables fitted on the first two dates.](audit/research/recorded-light-and-motion/figures/measured-light-and-motion.svg)

For the four-class task, fit counts on the first 4,241 timestamps, adding one half to each class count in each input group. Choose the most probable class and the smallest label in a tie. On the later timestamps, light alone classifies 5,594 correctly. Light plus motion classifies 5,738 correctly, with 149 improvements and five newly incorrect decisions. In the order light, first motion, second motion, training has no row 010. All three later rows with this input have class zero. Choosing the largest tied label gives 5,735 correct. No later row has class one. Repeated readings in one episode need not be independent. Adding motion to light reduces mean log loss by **0.144921 nats per observation**. These decisions use readings taken at the time of each recorded count. The classification and log-loss scores answer the prediction question directly. The signed calculation identifies which information contributions cross a software tolerance. [Measurements, code and costs](audit/research/recorded-light-and-motion/README.md) · [Saved tolerance calculation](audit/research/recorded-light-and-motion/TOLERANCE-RETURN.json) · [Six-page report](output/pdf/recorded-light-and-motion.pdf)

---

## Why target counts can accept a false implication

At a fixed source triple, a rule selects observations that match its specified coordinates. Rule $F$ implies rule $G$ when every source triple selected by $F$ is also selected by $G$. Within each target class, implication therefore makes the count for $F$ less than or equal to the count for $G$. The project checks whether the converse holds. The source events come from the categorical shared-exclusions measure of Makkeh, Gutknecht and Wibral. [Defining measure](https://doi.org/10.1103/PhysRevE.103.032149) · [Logical order](https://doi.org/10.1098/rspa.2021.0110)

Use all eight binary source triples four times each. Set the target to the parity of the first two bits in three copies and the opposite value in the fourth. Parity is one when the bits differ. The third bit does not affect the target probabilities. All 16 possible source–target combinations occur. Compare each triple with 000.

![The source triples 011 and 100 each satisfy only one of the two rules, although the first rule has smaller counts in both target classes.](audit/research/categorical-agreement-and-test-size/noisy-parity/figures/counts-and-implications.svg)

Let $F$ require a match on source 1. Let $G$ require a match on source 2 or a joint match on sources 1 and 3. Their counts for targets 0 and 1 are $(8,8)$ and $(9,11)$. Triple 011 satisfies only $F$. Across the 18 rules, the count test accepts all 129 valid implications and **42 of the 195 false implications**. Doubling each observation and splitting the copies of target 1 between labels 1 and 2 sends every count pair $(a,b)$ to $(2a,b,b)$. The same 42 errors occur with three target labels. For these test inputs, use the actual accepted source sets to check an order implementation. [Original counts and comparisons](audit/research/categorical-agreement-and-test-size/noisy-parity/README.md) · [Four-page report](output/pdf/categorical-agreement-noisy-parity.pdf)

---

## Which positions get positive weight after taking a logarithm?

A finite ordered set has a *join* if each pair of positions has a least common upper position. For positions $x,y$ write this join as $x\vee y$. Give each position $x$ a nonnegative real weight $w(x)$. Their total $\rho$ must be strictly less than one. The lower cumulative sum $Cw(a)$ adds the weights at and below $a$. We seek weights $g$ whose lower sums are $Cg(a)=-\ln(1-Cw(a))$. The logarithm is natural. This is a question about exact weights. No observations or sampling assumptions are required.

For integer $j\geq1$, let $P_j(a)$ be the sum of products $w(x_1)\cdots w(x_j)$ over ordered lists with join $a$. Then $P_1=w$. A join lies below or at $a$ precisely when every member does. Thus $CP_j(a)=(Cw(a))^j$ and $\sum_aP_j(a)=\rho^j$. The classical logarithm series now gives $g(a)=\sum_{j\geq1}P_j(a)/j$. Its lower sums determine $g$ uniquely by subtraction from the lowest positions upwards. All terms are nonnegative. Hence $g(a)>0$ exactly when some **nonempty** set of positive input positions has join $a$. [Logarithm series](https://dlmf.nist.gov/4.6.E1) · [Eight formal statements](audit/formal/lean-prefix-mgw-mean/sources/MgwBridgeDepsV1/JoinLog/Contract.lean) · [Proofs](audit/formal/lean-prefix-mgw-mean/sources/MgwBridgeDepsV1/JoinLog/Proofs.lean)

Keep the first $K$ degrees, where $K\geq0$ is an integer, and write $g_K(a)$ for their sum. Each omitted term is nonnegative. Summing by degree gives the exact total error. Replacing each omitted divisor by $K+1$ bounds it by a geometric series:

$$
\sum_a |g(a)-g_K(a)|=-\ln(1-\rho)-\sum_{j=1}^{K}\frac{\rho^j}{j}
\ \leq\ \frac{\rho^{K+1}}{(K+1)(1-\rho)}.
$$

Put weight $1/4$ at each of two incomparable positions and zero at their common bottom and top. Their join is the top. Each middle position gets $\ln(4/3)$ and the bottom gets zero. The top gets $\ln 2-2\ln(4/3)=\ln(9/8)>0$. At degree two the two possible orders of the middle positions each supply $1/16$ to $P_2$ at the top. The sum over all positions through degree two is $5/8$. The total error is $\ln 2-5/8\leq1/12$. At total mass one a single positive position gives the divergent harmonic series.

The project formalised these eight statements. Four local checks succeeded. One full attempt failed. For categorical shared exclusions, possible source tuples supply weights at positions determined by the source indices that differ from a reference source-and-target outcome of positive probability. Tuples that match every source are omitted. Use unconditional probabilities for the informative part and probabilities given the reference target for the misinformative part. Both omitted masses are positive. In a sampled prefix, only rows with the reference target count towards the conditional degree. Subtracting the parts can give a negative signed value. [Original verification](audit/evidence/prefix-mgw-mean-formal-verification-2026-09-08/dependencies/generic-acceptance.json) · [Categorical correspondence](audit/formal/lean-prefix-mgw-mean/SOURCE_CORRESPONDENCE.md) · [Defining categorical paper](https://doi.org/10.1103/PhysRevE.103.032149)

**Rust implementation and computational cost.** The eight statements have no general Rust API. Given a stored table of joins for $m$ positions, start with $P_1=w$. For each pair $(x,y)$, add $P_j(x)w(y)$ to $P_{j+1}(x\vee y)$. For $K\geq1$ this uses $O(Km^2)$ exact-real operations and $O(m)$ further storage. No timing or floating-point error bound is reported.

---

## When optimal prediction cannot rank two pooling rules

A controller receives two categorical readings. It stores a table of counts with a verified binary outcome. For each new pair it pools all rows that match **either** reading. Does that rule reduce expected logarithmic loss relative to ignoring the readings? This is a question about a specified rule. An unrestricted predictor can use a separate probability for every pair.

**Definitions.** Call the readings $X,Y$, in that order, and the outcome $T$. A forecast assigns a probability to each outcome. Its loss is minus the natural logarithm of the probability it gives the actual outcome, in nats. The prior uses only the overall frequencies. At a pair $(i,j)$, let $q_{ij}$ be the probability of one among the matching rows. Use the same rule with each system's own distribution. Score it at the **actual pair**, with the original joint probabilities. The expected reduction in loss is the signed categorical redundancy of [Makkeh, Gutknecht and Wibral (MGW)](https://doi.org/10.1103/PhysRevE.103.032149). The project supplies the comparison and its limits. Priority is open.

**Two populations.** Each entry below gives the number of ones among 17 outcomes. Each of the 102 outcomes per system has equal probability. Rows correspond to $X=0,1$ and columns to $Y=0,1,2$. Let $P$ and $Q$ name the two distributions. The matrices give their counts.

$$
 P:\ \begin{pmatrix}9&8&1\\16&1&10\end{pmatrix}
 \qquad
 Q:\ \begin{pmatrix}16&1&1\\9&8&10\end{pmatrix}.
$$

The inputs are independent and uniform. All twelve joint cells in each system have positive mass. These counts define the populations. There is no sample or fitted parameter. Both systems have row totals $(18,27)$ and column totals $(25,9,11)$ for ones. All pairwise distributions agree. The prior probability of one is $45/102=15/34$.

Write $s$ for the entry at the actual pair. Let $u$ count ones in its row or column. Add the row and column totals and subtract $s$ once. The match contains $51+34-17=68$ outcomes. Thus $q_{ij}=u/68$. At the first cell the two numerators are $18+25-9=34$ and $18+25-16=27$. The remaining numerators in row order are $(19,28,36,35,28)$ and $(26,28,43,28,28)$.

Let $R$ be the gain. Each one contributes $\ln(u/30)$ because $68(15/34)=30$. Each zero contributes $\ln((68-u)/38)$. Add the contributions, divide by 102 and exponentiate. With one factor per input pair, the exact check is

$$
 \exp(102R)=\prod_{(i,j)}(u/30)^s\,((68-u)/38)^{17-s}.
$$

Integer multiplication puts the products strictly between 0.93 and 0.94 for $P$, and between 1.07 and 1.08 for $Q$. The gains are about $-0.00064985$ and $+0.00067956$ nats. Pooling helps only for $Q$.

---

## What the two systems have in common

**Optimal decisions.** Let $p$ be the conditional probability of one given the available observations. Let $L(t,a)$ be any finite loss for target $t$ and action $a$ in a nonempty finite set. The best conditional loss is

$$
 \min_a\{(1-p)L(0,a)+pL(1,a)\}.
$$

Average over the distribution of $p$ to obtain the best possible loss. The two systems give the same distribution for no observation, for either source alone and for the pair. For the pair the six probabilities are the six entries divided by 17, each with weight $1/6$. The entries only change places. Even the optimal class labels agree at every pair. Both rules predict one at entries above $17/2$. Counting mistakes gives $8+8+1+1+1+7=26$ in the first system and $1+1+1+8+8+7=26$ in the second.

**Information.** The joint probabilities change places. This preserves joint entropy. The pairwise distributions fix all smaller subset entropies. Thus every mutual information and conditional mutual information between disjoint groups of these variables agrees across systems.

The [Williams–Beer minimum](https://arxiv.org/abs/1004.2515) takes the smaller of the two source-specific information values at each target and then averages. The [Bertschinger, Rauh, Olbrich, Jost and Ay (BROJA) construction](https://doi.org/10.3390/e16042161) minimizes conditional mutual information over joint distributions with the same two source-target marginals. Each method therefore gives the same answer across systems. With the three mutual informations fixed, one redundancy fixes the other three atoms by subtraction.

Here the two comparators also agree with each other. Generate a new first label from the column alone. Use probabilities $(3,9,12)/16$ for label zero. Its total count in expectation is $34(3+9+12)/16=51$. The expected number with target one is $(25\cdot3+9\cdot9+11\cdot12)/16=18$. This reproduces the first source-target table. It need not preserve the input pair. In this feasible coupling the first label adds zero information given the column. Nonnegativity makes zero the BROJA minimum. The redundancy is therefore the mutual information of the first label with the target. For each target the same random map takes both the conditional and marginal column probabilities to the corresponding first-label probabilities. The log-sum inequality says that merging the weighted probabilities cannot increase their relative entropy. Thus the first source attains the Williams–Beer minimum at each target.

**Limits.** Direct scoring also decides this question. The rule uses different numerical probabilities in the two systems. The sign need not predict another loss. For squared error, sum $s(1-q_{ij})^2+(17-s)q_{ij}^2$ over the cells and divide by 102. Subtraction from $(15/34)(19/34)$ gives the same improvement $5/13872$ in both systems. No general prediction advantage follows.

---

## Why two binary inputs cannot give this sign change

**Claim and assumptions.** Keep a binary target, all three pairwise distributions and equal optimal risks for every finite target-action loss. Opposite signs of the MGW gain require at least five occupied input pairs. Five suffice. The smallest possible input alphabet sizes are two and three, up to exchange. Dependence and zero probabilities are allowed.

**Proof.** Make one vertex for each row and each column. Join them for an occupied pair. A change in the mass of ones must sum to zero at each vertex. Every vertex with a changed edge therefore has at least two changed edges. Following changed edges without immediately going back eventually gives a cycle. Row and column vertices alternate, so the shortest cycle has four edges. With at most four occupied pairs, a change requires exactly a two by two square. Its changes must be a common positive amount on one diagonal and the negative of that amount on the other. Call the amount $d$.

Write $p$ for a conditional probability of one. For each cell let $m$ be its common input probability. Draw an arrow from its old conditional probability of one to its new probability. Give it weight $m$. Its length is $d/m$. There are two upward and two downward arrows. At any threshold $t$ between zero and one, allow a choice between paying $t$ and paying the target value. Equal optimal risks give equal averages of $\min(p,t)$. The right derivative in $t<1$ is the mass with $p>t$, by taking the derivative of each of the finitely many terms. This determines all masses, including zero and one. At each arrow endpoint, incoming and outgoing weights therefore balance.

Two arrows between the same endpoints in opposite directions have equal length and weight. Cancel such a pair and the remaining two must also reverse each other. Each pair joins opposite signs, hence neighboring cells. Both pairs then exchange rows or both exchange columns. Renaming a source value preserves the gain.

Otherwise a directed cycle exists by balance. A cycle of four distinct vertices would have equal weights and lengths. Its lowest point would have identical neighbors, a contradiction. A triangle remains. The fourth arrow must duplicate a side because a new vertex cannot balance. In a triangle on a line, the two short steps have the same direction. The long step must repeat to give two arrows each way. Balance at the middle point makes the short steps equal. Each short arrow has twice the weight of a long one. The weights are therefore $1/3,1/3,1/6,1/6$. The short cells are opposite each other. With endpoints $l<h$, the middle is $\mu=(l+h)/2$. The old probabilities on the short cells are $l,\mu$ and both long cells have $h$, or the reverse orientation. In the first orientation the new values are $\mu,h$ and both long cells have $l$. Reverse the arrows for the other orientation. The prior is $\mu$ in both.

---

## The last case and the sharp boundary

In a two by two table the union excludes just the opposite cell. At a cell with success probability $p$, let $p'$ and $m'$ be the opposite cell's probability and mass. Write $q$ for the pooled probability. Removing that cell gives

$$
 q-\mu=-m'(p'-\mu)/(1-m').
$$

For the short cells either $p=\mu$ or $q=\mu$. For the long cells $p$ and $q$ are on opposite sides of $\mu$. Apply $\ln x\leq x-1$ separately to the two terms with positive weight. A zero weight contributes zero. The actual cell belongs to the match, so all scored probabilities are positive. The conditional gain satisfies

$$
 p\ln(q/\mu)+(1-p)\ln((1-q)/(1-\mu))
 \leq (p-\mu)(q-\mu)/[\mu(1-\mu)]\leq0.
$$

At the middle cell $p=\mu$ is strictly between zero and one and $q\ne\mu$, so the first inequality is strict. Both gains are negative. This excludes every smaller support.

For five occupied pairs use the following matrices of totals, first success counts and second success counts, respectively.

$$
 \begin{pmatrix}6&8&3\\6&8&0\end{pmatrix}
 \qquad\begin{pmatrix}1&2&2\\2&1&0\end{pmatrix}
 \qquad\begin{pmatrix}2&1&2\\1&2&0\end{pmatrix}.
$$

The exchange preserves row and column sums and permutes equally weighted cells. Skip the empty cell. The prior is $8/31$. In row order the union sizes are $(23,25,17,20,22)$. Their success counts are $(7,6,5,4,5)$ and $(6,7,5,5,4)$. For a cell with total $m$, success count $s$ and pooled probability $q$, multiply $(31q/8)^s[31(1-q)/23]^{m-s}$. The products over the five cells are in $(1,1.01)$ and $(0.99,1)$. This proves attainment. The six-cell example additionally gives independent inputs and full support.

**Why all losses matter.** Use totals $(18,20,10,8)$ in row order on a two by two square. Success counts $(5,9,3,1)$ and $(7,7,1,3)$ give the same margins and the same multiset of eight joint counts. Both optimal class rules always predict zero. Yet the pooled gains are about $-0.00557$ and $+0.00072$ nats. The distributions of conditional probabilities differ. [Exact calculations and controls](audit/research/sensor-decisions/check.py)

---

## Does the boundary change with more outcome classes?

**Claim.** The five-pair minimum still holds for every finite target alphabet with at least two possible classes. Keep all pairwise distributions fixed. Require equal optimal risks for every finite set of actions and every finite loss depending only on the target and action. This extension uses the preceding argument. It concerns a fixed pooling rule, with probabilities computed separately in each population.

**Proof.** Number the classes from zero. At an occupied pair let $p$ now denote the vector of conditional class probabilities, with entry $p_k$ for class $k$. Choose a number $z$ strictly between zero and one. Give outcome $k$ cost $z^k$ for the first action and a constant $t$ for the second. The first conditional cost is $\sum_k p_k z^k$. For any two different vectors the difference of these costs is a nonzero polynomial in $z$. It has finitely many roots. The two tables have finitely many cells. Choose $z$ outside the union of all these finite sets. Then distinct vectors in either table or across tables have distinct costs. As $t$ varies, the right derivatives of the optimal risks recover the masses of these costs, including the endpoints. Hence the vector distributions agree.

With at most four occupied pairs, apply the row and column argument to any class whose counts change. There must be a full square. For every class the four changes of joint probability have alternating signs and equal magnitudes, or all vanish. Thus there is a nonzero vector $v$ such that each posterior moves by $v/m$ or $-v/m$ at a cell of mass $m$. Projection onto the chosen costs preserves all endpoints and gives the same four-arrow problem. Reversed pairs still give a relabelling. In the triangle all vectors lie on one line parallel to $v$. The middle vector is the prior, denoted by $\mu$.

Remove classes of zero prior mass. Write $q$ for the pooled vector. The opposite-cell formula applies in each coordinate. On a short cell either $p=\mu$ or $q=\mu$. On a long cell the two differences from the prior have opposite directions. The conditional gain satisfies

$$
 \sum_{k:p_k>0} p_k\ln(q_k/\mu_k)
 \leq \sum_k (p_k-\mu_k)(q_k-\mu_k)/\mu_k \leq 0.
$$

The first step uses $\ln x\leq x-1$ and $\sum_k(q_k-\mu_k)=0$. At the middle cell it is strict. Both gains are negative.

For attainment split one binary class into as many positive parts as needed. Use the same proportions at every cell in both systems. Margins and posterior masses still agree. Each split multiplies both the pooled and prior probability by the same fraction. This preserves the gain and the five occupied pairs.

---

## When can the target survive a false reading?

**Model.** Let $S$ be a finite vector of readings from finite alphabets and $T$ a finite target. Fix their clean joint distribution. Include every pair of readings and target with positive probability. Let $\alpha$ be a nonempty family of nonempty sensor groups. A report can keep all fields in any one group and replace every other field by any allowed label, including its original value. The receiver does not know which group survived. There is no probability model for the changes.

**Claim.** Recovery of the target from every allowed report is possible exactly when every intersection of two groups determines the target on the clean support. Include a group paired with itself. For an empty intersection, this requires a constant target.

**Proof.** Take two clean outcomes with different targets. If they can give the same report, then the readings agree on the intersection of their surviving groups. Conversely, if they agree there, copy the first outcome on the first group and the second on the second group. There is no conflict. Fill the remaining fields arbitrarily. This report has two possible targets. If there is no such pair, every attainable report has one target. Returning that target defines the required decoder.

**Connection to MGW.** For a family of groups the clean cumulative value equals the target entropy minus the expected logarithmic loss of the matching forecast. Each loss is nonnegative. It is zero at every supported outcome exactly when every matching outcome has the same target. This means each group alone determines the target. Apply this equality to the family of pairwise intersections. Drop duplicate groups and any group that contains another. This leaves the same union of matches. Handle an empty group separately. The [original consistency calculation](audit/research/fault-tolerant-shared-exclusions/EXPOSITION.md) supplies the event identity. The project adds the comparison between clean equality and recovery.

For $m$ sensors and at most $f$ replacements, where $0\leq f<m$, the groups have size $m-f$. Their smallest intersections have size $\max(0,m-2f)$. Each such set occurs by choosing the two omitted sets disjointly when $2f\leq m$, or covering all fields otherwise. Therefore any two outcomes with different targets must differ in more than $2f$ fields. This is the classical [Hamming distance criterion](https://doi.org/10.1002/j.1538-7305.1950.tb00463.x) applied across target classes. The clean equality for the original groups needs only more than $f$ differences. These are different placement tests.

A direct support test needs no estimated entropy. Missing a rare outcome in a recording can remove the only conflicting pair. A conclusion about the physical system requires a justified list of possible states and faults.

---

## Which sensor belongs at the third location?

**Worked decision.** A device must recover a binary contact state after one arbitrary replacement. Model the target $T$ and a nuisance reading $U$ as independent fair bits. Two installed sensors copy $T$. An equal-cost third location measures either $U$ or $T$. This is a design example with ideal labels. The copies need separate fault paths for the one-field assumption to be credible.

The full reading and any surviving pair determine $T$ in both designs. Thus joint mutual information, worst single-erasure information and the clean MGW value for the family of pairs all equal $\ln 2$ nats. Now allow one hidden replacement. The first design has different-target states $000$ and $110$ at distance two. Both can give $010$. The second has only $000$ and $111$ at distance three. Majority vote recovers the target. Select the third copy for this requirement. Its extra clean conditional mutual information is zero.

To check the loss of information in one particular channel, flip exactly one of the first two bits with equal probability independently of both bits. For either target, the first two reports are $01$ or $10$ with equal probability. In the first design the third report is independent of the target, so the whole report gives zero information. In the second the third report reveals it. These channel probabilities played no role in the zero-error proof.

**Detection and attribution.** An impossible clean reading can flag a discrepancy if the clean support is complete. A plausible reading cannot certify the absence of tampering. For clean readings $(T,U,U)$, flipping field two gives $(T,1-U,U)$. Flipping field three gives $(T,U,1-U)$. Replacing $U$ by $1-U$ preserves its distribution, so the two mechanisms agree even with the true target recorded. No statistic of these observations can identify the field in both models. Intent requires separate evidence.

**Transfer.** For an embodied controller, changing a sensor can change the actions and future inputs. Use fixed scenarios for a passive comparison, then evaluate the complete policy on new episodes. In a neuron simulation the inputs can be a stimulus and a context signal and the target a spike in a fixed time bin. A stored stimulus label can improve prediction without identifying a physiological pathway. Hold out entire stimuli or trials to test transfer. Choose the loss before looking at the results. A lower log loss need not mean more correct classes.

---

## From three source readings to a checked interval

**Statement C5 and its interval checks.** For a fixed table, can a sign or rounding error change the answer? This section uses the categorical MGW measure. The project adds a recursive check, a bound on the real logarithm and a proof about a typed report. A typed report here means an array of 108 entries, each with a rational product, a sign and two rational endpoints. The position fixes its meaning. This proof assumes the reported fields are already in memory.

**Input.** The mathematical reader accepts a canonical file with three ordered source labels and one target label per occupied row. Each count is a positive integer. The number of rows is at most 1,024. The total count $N$ is less than $2^{8192}$. The reader also checks the encoding, size and strict order of the keys. These are counts of a finite distribution. Repeated rows need no independence assumption.

At a row of count $c$, let $U$ be the count that matches a source rule, $B$ the count with its target and $V$ the count matching both. The row matches itself. Thus $c\leq V\leq U\leq N$ and $V\leq B\leq N$. The informative, misinformative and signed factors are $N/U$, $B/V$ and $NV/(UB)$. Raise each factor to its row count and multiply over rows. Taking the natural logarithm and dividing by $N$ gives the mean in nats. The 18 rules give 18 cumulative values and 18 atoms. Each has three components, giving 54 entries at each stage. For atoms, division of products implements subtraction of logarithms.

**Why seven passes suffice.** A pattern records which sources match. Three sources give eight patterns. A rule accepts the full match and rejects the empty match. Define its height here as eight minus the number of patterns it accepts. Heights range from one to seven. A strictly lower rule accepts a strict superset of patterns. Its height is smaller.

Start every atom at zero. At each pass, replace each atom by its cumulative mean minus the sum of the **previous** atoms at all strictly lower rules. Height one has no predecessor. If heights through $k$ are correct, the next pass is correct through height $k+1$. The product version starts at one and divides by the product of those predecessors. The identity $\ln(a/b)=\ln a-\ln b$ for positive $a,b$ connects the two recursions. The [Lean proof](audit/formal/sxpid3-count-intervals/README.md) shows that the resulting means agree with the original inverse matrix. The recursion needs no coefficient table. Both calculations share the same source events.

**A check by hand.** Take three observations with source triples $(0,0,0)$ twice and $(0,1,0)$ once. Set the target equal to the second source. For the rule requiring the second source alone, the signed product is $(3/2)^2\,3=27/4$. The mean is $\ln(27/4)/3$. Here the cumulative value **equals** the signed atom. Each strict predecessor must also allow a match on a group of the constant sources. That event is certain, so all those lower cumulatives and atoms vanish. Requiring both sources 1 and 2 also gives $27/4$ before inversion. After inversion its product is one and its atom is zero. The earlier guide failed to state the equality at source 2 alone. [Reproduce the two cases](audit/research/categorical-decoded-inversion/checks/PLAN.md)

---

## Which part of a report does the proof check?

For a positive rational product $Q$ the required number is $\ln(Q)/N$. Its sign follows by comparing $Q$ with one. Thus $Q=9/16$ and $N=3$ give a negative value even without decimal evaluation.

**Bounding the logarithm.** Write $Q=2^e r$ with integer $e$ and $1\leq r<2$. The difference of the two integer bit lengths estimates $e$. Lower that difference by one if the resulting ratio is below one. This works because an integer with $k$ bits lies between $2^{k-1}$ inclusive and $2^k$ exclusive. Put $z=(r-1)/(r+1)$. Then $0\leq z<1/3$. For $\ln 2$ use $z=1/3$. For $9/16$ the exponent is $-1$, the reduced ratio is $9/8$ and $z=1/17$.

Let $j$ be the number of retained odd powers. Let $H_j(z)$ be half the logarithm of $(1+z)/(1-z)$ minus the sum of $z^{2i+1}/(2i+1)$ for integers $0\leq i<j$. At a fixed endpoint $0\leq z<1$, compare the derivative of $H_j$ at $t$ with $t^{2j}/(1-z^2)$. The finite geometric sum gives $H_j'(t)=t^{2j}/(1-t^2)$. Integrating from zero to $z$ gives

$$
 0\leq H_j(z)\leq z^{2j+1}/[(2j+1)(1-z^2)] .
$$

Both inequalities are strict for $z>0$. At an output precision of $p$ bits the inner grid uses $b=p+24$ bits and $j=\lceil b/3\rceil+1$. The omitted full logarithm times $2^b$ is below $1/36$. One extra upper unit suffices. For a negative exponent use the upper bound on $\ln 2$ in the lower endpoint. Divide the resulting integer endpoints by $N2^{24}$, rounding down and up respectively. Each result indexes a grid with step $2^{-p}$ nats.

**Implication.** For every accepted count input, all 108 computed intervals contain the respective means. At every integer precision from zero through 2,048 the width is at most two steps. The typed test requires the correct product and sign, ordered endpoints at most $2^{-160}$ nats apart and inclusion of the entire computed interval at one of the seven scheduled precisions per entry. Every passing report encloses every mean. The proof constructs a passing report at 256 bits for each accepted input. A narrower true interval can fail. The [41 statements](audit/formal/sxpid3-count-intervals/STATEMENTS.txt) and [dependency diagram](audit/formal/sxpid3-count-intervals/DEPENDENCIES.md) cover this model. Report bytes, resource checks, a separate solver and compiled Rust still require evidence.

---

## Rust implementation and computational cost

These comparisons use the [stable categorical Rust functions](crates/pid-core/src/sxpid.rs) for two or three sources. The public module is `pid_core::stable::categorical`. Call `discrete_sxpid2_averaged` or `discrete_sxpid3_averaged`. No optional feature is required. Each source and the target has the same positive row count. The examples use one integer label per variable per row. The three-source routine returns floating-point means. It does not accept or certify rational reports. The [typed proof](audit/formal/sxpid3-count-intervals/README.md) and [finite checks](audit/research/sensor-decisions/check.py) are separate offline work. No timing, calibration or deployment claim is made.

For $r$ occupied rows a direct reference calculation can scan all rows at each reference outcome. For three sources it checks 18 rules, so it needs at most $18r^2$ rule comparisons plus count arithmetic. It can store the table and one set of totals at a time. With the previous layer saved, each of seven inverse passes uses at most $18^2$ pair tests per component and two vectors of 18 entries. The simple proof definition can recompute those entries. This cost refers to the version that saves a layer.

Each logarithm needs at most two series evaluations, each with $\lceil(p+24)/3\rceil+1$ terms. Products, shifts and division use integers whose bit lengths depend on the input. The mathematical bound does not limit memory or time. The separate file verifier can refuse large exponents before multiplication. A stopped calculation has no complete report.

For recovery with $m$ fields and $g$ allowed survivor groups, comparing every ordered pair of supported outcomes on every group intersection takes at most $r^2g^2m$ label comparisons. A direct scan needs no stored graph. For a threshold fault count, counting different fields takes at most $r^2m$ comparisons. Report the first conflicting pair with its two groups. If there is no conflict, record the support assumption. No fit or resampling enters this test.

**Evidence.** Artificial intelligence assisted the search, derivations and checks. The searches reused observed results. They establish examples and supply no unbiased performance comparison. The four registered attempts at the sharper bound remain unsuccessful. A separate proof uses a fixed endpoint in the derivative comparison. Lean checked formal statements. The numerical and scientific assumptions require their own review. [Selection, checks and unsuccessful routes](audit/research/sensor-decisions/REVIEW.md) · [Software citation](CITATION.cff)

---

## A worse forecast can retain more information

A gripper stores one number from its touch and current readings. Should it use that number as a probability or learn what each value means? The distinction changes a decision even with known probabilities.

**Terms and assumptions.** Use the two populations on page 49. Each of six input pairs occurs 17 times. The 102 cases have equal probability in each population. The target is contact. Call the two populations $P$ and $Q$ and the binary target $T$. A **report** is the number $U$ of contacts in the 68 cases that match either input. The [categorical definition of Makkeh, Gutknecht and Wibral](https://arxiv.org/abs/2002.03356v5) uses the probability $U/68$. A **decoder** sees only $U$ and knows which population it serves. It can use a separate action for each value. The report is exact.

In row order the reports are $(34,19,28,36,35,28)$ and $(27,26,28,43,28,28)$. Group actual cases by their report. A cell with $s$ contacts adds $s$ contacts and $17-s$ noncontacts. For instance, report 28 in $P$ has $1+10=11$ contacts and $16+7=23$ noncontacts.

| Report in P | Contacts | Noncontacts | Report to send in Q |
|---:|---:|---:|---:|
| 19 | 8 | 9 | 28 |
| 28 | 11 | 23 | 28 |
| 34 | 9 | 8 | 43 |
| 35 | 1 | 16 | 26 |
| 36 | 16 | 1 | 27 |

**Use the last column without seeing the target.** The first two rows combine to give $(19,32)$ at 28. The other three give $(9,8)$ at 43, $(1,16)$ at 26 and $(16,1)$ at 27. In $Q$, report 28 combines $1+8+10=19$ contacts and $16+9+7=32$ noncontacts. Its other counts agree row by row. Hence the conversion reproduces the joint distribution of the report and contact in $Q$.

Apply any rule for $Q$ after conversion. The probabilities of action and target agree exactly. With a common finite action set and finite costs depending only on action and target, the best decoder in $P$ therefore costs at most as much as the best in $Q$. This is an application of [Blackwell's comparison of experiments](https://arxiv.org/abs/1701.07602). The project contribution is the conversion for these pooled forecasts and the reversal below. It does not reconstruct the original pair or the outcome of an individual trial.

---

## A controller with only one threshold can choose differently

A **miss** fails to report contact when it occurs. A **false alarm** reports contact when there is none. Charge three units per miss and two per false alarm. Correct reports cost zero. For contact probability $p$, reporting contact costs $2(1-p)$ in expectation. Reporting no contact costs $3p$. Choose contact for $p\ge 2/5$. Use the same convention at a tie. Divide all totals below by 102 for mean cost.

**Free choice at each report.** With $h$ contacts and $z$ noncontacts, take the smaller of $3h$ and $2z$. In the order of the preceding table the five costs in $P$ are $18,33,16,3,2$. They sum to 72. In $Q$ the first two become one cost, $\min(57,64)=57$, giving $57+16+3+2=78$. This strict difference rules out a conversion back. With the original pairs the minimum in both systems is $16+18+3+2+3+14=56$.

**One increasing threshold.** Report contact if the number reaches the threshold. Start with contact everywhere, costing $2\cdot57=114$. Raise the threshold past each distinct number in turn. Each step adds $3h-2z$. Equal numbers must move together. For example, passing 19 in $P$ gives $114+24-18=120$. Then passing 28 gives $120+33-46=107$.

| Population | Reports passed in order | Total costs including the start |
|---|---|---|
| P | 19, 28, 34, 35, 36 | 114, 120, 107, 118, 89, 135 |
| Q | 26, 27, 28, 43 | 114, 85, 131, 124, 135 |

The best threshold now favours $Q$, 85 against 89. The conversion on page 59 changes the order. In $P$, 19 has a higher contact rate than 35. A lookup can act on 19 and ignore 35. An increasing threshold cannot. Using $U/68$ directly at $2/5$ instead gives 120 and 131. Both lose to always reporting contact.

**Equal error costs.** At a fixed threshold of one half, $P$ reports contact at 34, 35 and 36. It misses $8+11=19$ contacts and makes $8+16+1=25$ false alarms. In $Q$ only 43 passes, giving 36 misses and eight false alarms. Both totals are 44. Rejecting a tie changes only 34 in $P$, replacing eight false alarms by nine misses. The total becomes 45.

---

## Check the range of costs and the forecast itself

Let $t$ be the false alarm cost divided by the sum of the two error costs. Both costs are nonnegative and their sum is positive. Divide costs by this sum. A rule with $m$ misses and $f$ false alarms costs $m(1-t)+ft$. A free decoder prefers contact above contact rate $t$. Only the merged rows can affect its advantage. Their rates are $11/34$ and $8/17$. The advantage for $P$ is strict exactly between those rates. Outside this interval, including its endpoints, the two rows share a best action.

**Thresholds.** The cost lines follow by adding $h(1-t)-zt$ at each step on page 60. Here are all lines in step order.

$$
\begin{aligned}
 P:\quad &57t,\ 8+40t,\ 19+6t,\ 28-11t,\ 29-28t,\ 45-45t,\\
 Q:\quad &57t,\ 1+40t,\ 17+23t,\ 36-28t,\ 45-45t .
\end{aligned}
$$

Number each list from zero. The minimum in $P$ uses lines 0, 4, 5 in turn, changing at $29/85,16/17$. In $Q$ it uses 0, 1, 3, 4 at $1/17,35/68,9/17$. Equate consecutive selected lines for the cuts. Checking every line at both ends of each interval suffices because the differences are linear. For example, $29-28t=1+40t$ gives $t=7/17$. Comparing the two minima gives a strict advantage for $Q$ on $(1/17,7/17)$ and for $P$ on $(7/17,16/17)$. Elsewhere they tie. Thus **the rankings are opposite for every cost share strictly between 11/34 and 7/17**.

**What if the device rounds the number?** The comparison assumes the stated groups of equal reports. If every pair gives a different number, a lookup can recover the pair. For example, add $2^i/1000$ to the contact weight of pair $i$ and remove it from its noncontact weight. Number pairs from zero through five. All weights stay positive. Each match adds less than one to an integer numerator. The six sets of matching pairs differ, so their sums of powers of two differ. Each exact report now identifies its pair. Rounding the numerator to the nearest integer restores the old groups, since the total increment is $63/1000$. The probabilities have changed. Recompute the risks. This example tests precision and makes no claim of equal margins after the change.

---

## A report is also an observation

Write $q=U/68$ for the forecast used directly. At one report with $h$ contacts and $z$ noncontacts the true contact rate is $p=h/(h+z)$. The forecast is **calibrated** if these numbers agree at every occupied report. In $P$, a report of 35 means $q=35/68$ but $p=1/17$. A lookup can replace $q$ by $p$ when the population is known.

**Which loss is being compared?** Let $R$ be the signed shared information in nats for the categorical measure. It is the mean log loss saved over the prior, using $q$. The mutual information $I(T;U)$ is the same saving using $p$. Their difference $D$ is the mean extra loss of $q$ over $p$. Each contact contributes $\ln(p/q)$ and each noncontact contributes $\ln[(1-p)/(1-q)]$. Thus, summing over the distinct reports,

$$
 I(T;U)-R=D=\frac{1}{102}\sum_U
 \left[h\ln\frac{p}{q}+z\ln\frac{1-p}{1-q}\right]\ge 0 .
$$

Indeed $-\ln x\ge 1-x$ bounds the bracket below by $(h+z)[p-q+(1-p)-(1-q)]=0$. It is strictly positive when the rates differ. All probabilities in this example are interior. This uses the [classical decomposition of forecast scores](https://arxiv.org/abs/0806.0813).

| Nats per case, rounded | P | Q |
|---|---:|---:|
| Saving with the reported probability | −0.000650 | +0.000680 |
| Saving with the actual rate at each report | 0.171332 | 0.166253 |
| Extra loss from using the reported probability | 0.171982 | 0.165573 |

The first system retains more information and loses more to incorrect probabilities. The signed value alone cannot rank devices. The [exact check](audit/research/sensor-decisions/decoding.py) compares products before rounding. Direct cost evaluation also finds the reversal. It requires the complete report counts. The two separate sensor–target tables cannot supply them.

**Related evidence.** On [9,752 later office rows](audit/evidence/occupancy-fixed-predictor-loss-decomposition-2026-09-10.md), carbon dioxide supplied 0.001558 nats per row beyond light. The fitted forecast lost 0.003319 nats per row because its extra error was larger. This is a separate observation about forecast error. It does not test the conversion.

### Rust implementation and computational cost

The stable two-source call on page 58 gives $R$. The lookup and threshold tests are offline Python calculations. Grouping 102 cases gives five or four reports. Sorting $k$ distinct reports costs $O(k\log k)$ comparisons and the sweep uses $k$ updates and $O(k)$ storage. The check also tries all $2^k$ binary rules. No fitting, timing or physical gain is claimed. On measurements fit and test the rule on separate recordings.

---

## How many readings must match?

A controller checks the readings of four binary sensors. A check bit is one for an even number of ones and zero otherwise. The controller has the complete input. To test its table, ask it to estimate the check bit from stored cases. It accepts a case if at least a specified number of readings match the input. It predicts the more frequent label among the accepted cases. Does a stricter rule always help?

Use each of the 16 inputs once, with its correct label. The four input bits are independent and fair. At any query the numbers of cases that differ in zero through four places are $1,4,6,4,1$. An even number of differences preserves the label. For at least two matches, take distances zero through two. Seven of the eleven accepted cases give the correct label.

| Minimum matches | Accepted | Correct label in pool | Majority decision |
|---:|---:|---:|:---|
| 1 | 15 | 7/15 | Wrong |
| 2 | 11 | 7/11 | Right |
| 3 | 5 | 1/5 | Wrong |
| 4 | 1 | 1 | Right |

The match rule uses frequencies from the same table, including the query. This is a calculation on a known distribution. The check bit itself is a simple calculation. Counting ones solves the task perfectly. The table tests what a matching rule will do. Three matches can be worse than two. Every set of three inputs leaves an unknown fair bit. No such subset alone predicts the label.

**Source.** [Makkeh, Gutknecht and Wibral](https://arxiv.org/abs/2002.03356v5) (MGW) give the event, local score and averaging in equations (4), (6)–(8) and (17). Their Figure 3 and Table IV already give two-bit and three-bit parity examples. Their Figure 4 uses two specified pairs. Here each minimum uses **all** groups of that size.

**Contribution in pid-rs.** The next pages derive a rule for the sign of the mean score for every grouping under one explicit independence assumption. They also show when that sign fails to predict decision cost. These results concern categorical shared exclusions. No continuous density estimate or physical error rate enters the calculation.

---

## Which part of the match rule sets the direction?

Let $n\ge2$ count ordered categorical inputs. Write $N=\{1,\ldots,n\}$ for their indices, $S$ for the random input vector and $T$ for the target. All alphabets are finite. Use $P$ for their joint probability law and its marginals. For each proper subset of $N$, its **whole input vector** must be independent of $T$. It suffices to check each deletion of one coordinate. Summation gives all smaller cases. The inputs can depend on each other.

Fix a possible observation $x$ of positive probability $w$. A rule $\mathcal A$ is a nonempty family of nonempty subsets of $N$, none containing another. Call these subsets groups. Event $A$ occurs if a case agrees with $x$ on every coordinate of at least one group. Count each case once. Put $u=P(A)\ge w$. For each target label $t$ with prior probability $\pi_t=P(T=t)>0$, write $p_t=P(T=t\mid S=x)$ and $q_t=P(T=t\mid A)$.

A cover is a selection of groups whose union is $N$. Let $K$ be the number of covers with an odd number of groups minus the number with an even number. Write $p,q,\pi$ for the vectors of probabilities defined above. Put $c=Kw/u$. Then

$$
q_t-\pi_t=c(p_t-\pi_t).
$$

**Proof.** Expand $P(A,T=t)-\pi_t P(A)$ by inclusion and exclusion. Each nonempty subfamily of $j$ groups gives sign $(-1)^{j+1}$. Its intersection requires agreement on the union of the groups. For a proper union the two terms cancel by independence. For a cover their difference is $w(p_t-\pi_t)$. Sum and divide by $u$.

**Earlier mathematics.** This integer is the coefficient of the product of all input indicators in the Boolean rule. [Marichal, Theorem 1](https://arxiv.org/abs/1401.0803v2) gives the expansion. It is also called signed domination in reliability theory. Each indicator is one when a coordinate matches and zero otherwise. The project relates this known coefficient to the MGW conditional probabilities. At this node the mean log gain is a **cumulative** value. Subtract the atoms of the strictly lower nodes to obtain the atom.

---

## From the coefficient to the log score

For any set $B$ of matching positions let $h(B)$ equal one if $B$ contains a group, zero otherwise. Then

$$
K=\sum_{B\subseteq N}(-1)^{n-|B|}h(B).
$$

Expand $h$ by inclusion and exclusion. For a proper union choose an index outside it. Adding or removing that index pairs terms of opposite sign. Each cover contributes only at $B=N$. This gives the same integer. With all $n$ singleton groups, just one subfamily covers all inputs, so $K=(-1)^{n+1}$. If at least $k$ of $n$ positions must match, with $1\le k\le n$, then

$$
K=\sum_{j=k}^n(-1)^{n-j}\binom nj=(-1)^{n-k}\binom{n-1}{k-1}.
$$

Substitute $\binom nj=\binom{n-1}{j-1}+\binom{n-1}j$ and cancel adjacent terms. Treat an out-of-range binomial coefficient as zero. The first term with lower index $k-1$ remains. See [Pascual-Ortigosa and Sáenz-de-Cabezón, Proposition 7.3](https://arxiv.org/abs/2611.35845v1). For four inputs the integers are $-1,3,-3,1$. For the three groups $12,23,34$ (digits give indices), only the two outer groups together and the triple cover all four. Thus $K=0$ despite coverage. That rule always reports the prior.

Define the **conditional mean gain** at the full input by $g=\sum_{p_t>0} p_t\ln(q_t/\pi_t)$ nats. Sum $wg$ over occupied inputs for the MGW mean. If the sole group is $N$, then $q=p$. Otherwise a proper match has positive probability and is independent of $T$, so every retained $q_t$ is positive.

For distributions $v,z$ define relative entropy $D(v\Vert z)=\sum_{v_t>0}v_t\ln(v_t/z_t)$ where $z_t>0$ on this support. The inequality $-\ln y\ge1-y$ for $y>0$ gives $D(v\Vert z)\ge1-\sum_{v_t>0}z_t\ge0$, with equality only at $v=z$. Thus the full group gives $g=D(p\Vert\pi)$ even when some $p_t$ vanish.

---

## The exact sign rule

For any other family, multiply $cp=q+(c-1)\pi$ by the vector of log ratios $\ln(q_t/\pi_t)$ and sum over labels. This gives

$$
c g=D(q\Vert\pi)+(1-c)D(\pi\Vert q).
$$

If $K<0$, the gain is negative wherever $p\ne\pi$. If $K=0$, it is zero everywhere. If $K=1$, then $0<c\le1$ and the gain is positive wherever $p\ne\pi$. The same positive conclusion holds for $K=2$. For $K\ge3$ either sign of the average is possible.

**Why two is special.** For $K=2$ only $c>1$ needs work. Put $d=c-1$, so $0<d\le1$. The pool contains the full cell. Thus $q_t\ge (w/u)p_t=cp_t/2=(q_t+d\pi_t)/2$. The ratio $z=q_t/\pi_t$ is at least $d$. Define

$$
F(z)=(z+d)\ln z-(1+d)(z-1).
$$

We have $F(1)=0$ and $F'(z)=\ln z+d/z-d$, so $F'(1)=0$. Twice differentiating gives $F''(z)=(z-d)/z^2$. It is positive above $d$. Thus $F(z)\ge0$ on the allowed interval, with equality only at one. Summing with weights $\pi_t$ cancels the linear term because both probability vectors sum to one. The result is $cg\ge0$, strict if $q\ne\pi$.

For $K<0$ and $K=1,2$ the corresponding mean sign is strict unless the entire input vector is independent of the target. Indeed positive weights multiply conditional means of one sign. In particular with one-match pooling the sign alternates with the number of inputs. At two, three and four fair independent bits with the parity target, the realized label gets probabilities $1/3,4/7,7/15$.

**A local exception.** Take two of these bits. Independently reverse their parity label with probability $1/3$. For a reversed label, the full input gives probability $1/3$. Each of the two other matching inputs gives $2/3$. The pool gives $(1+2+2)/9=5/9$. This exceeds the prior $1/2$. Such a case gives a positive log ratio even though the conditional mean is negative.

**Why the premise matters.** With three fair independent input bits, take the parity of the first two as target. Every single bit is uninformative. The only input omitted by the one-match rule is the complement of the query. It has the same target. Only three of seven matches give the true label despite $K=1$. The first two inputs together violate the required independence.

---

## When is it safe to act on the pooled probability?

Consider a common nonempty finite set of actions. Costs are finite real numbers depending only on action and target. Minimize expected cost separately at each observation. Fix an optimal action for the prior and one optimal for the forecast $q$. For any target distribution $v$, let $L(v)$ be the mean cost of the first action minus that of the second. Positive values favour acting on the forecast.

We have $L(\pi)\le0$ and $L(q)\ge0$. Use the same two actions throughout. Linearity gives

$$
cL(p)=L(q)-(1-c)L(\pi).
$$

For $c<0$ the forecast action cannot reduce cost at this input. For $0<c\le1$ it cannot increase cost. This holds for every choice among optimal actions at a tie. For $c=0$ the same fixed tie rule gives identical actions. Two distinct actions tied at the prior can differ at a particular input. No strict conclusion holds for all costs.

**A positive log gain with a cost increase.** Use four bits. Match the first bit or at least two of the other three. The three pairs among the last three require at least two pairs to cover those indices. Include the first bit as well. This gives $K=3-1=2$. Take the 16 parity cases. Add six pairs of cases at $0000$, each pair having one of each target. Add seven such pairs at each input outside the pool for $0000$. Four inputs lie outside it. The new total is $16+12+56=84$. Proper marginal target proportions stay at one half.

A miss costs 23, a false alarm 27, a correct action zero. A reported probability $r$ favours action one when $27(1-r)\le23r$. Predict one at probabilities at least $27/50$. At $0000$ the true rate is $7/13$, below this threshold. The pool gives $13/24$, above it. Every other pool contains at least one of the enlarged outside cells, as proved next. Each pool originally had 12 cases. With at least 14 more, its forecast is at most $1/2+1/26<27/50$. Only $0000$ switches. The prior costs $42\cdot23=966$. The forecast costs $35\cdot23+6\cdot27=967$ despite the positive mean log gain.

---

## Why the two limits differ

Fix **any** family with $K\ge2$. Use one case at each binary input. Give it target one for even parity, zero otherwise. Call the number of cases in the pool at the all-zero input $B$. Flipping the query bits permutes the cube, so every pool has size $B$. The identity gives probability $(B+K)/(2B)>1/2$ for the true label. The mean log gain is positive and the rule beats a constant under equal costs.

Now increase the weight of the all-zero input to an odd integer $W$ by adding equal numbers of both targets. Also add $H$ such pairs at each input outside its pool. Every proper subset still gives prior one half. The pool at zero has size $U=W+B-1$. At zero the target counts differ by one. The identity multiplies this count difference by $K$ in the pool. The true and reported probabilities of one are $1/2+1/(2W)$ and $1/2+K/(2U)$.

Every other query has an enlarged outside input among its matches. Choose a position where the query is one. Some group contains that position because $K\ne0$. Copy the query on that group and put ones elsewhere. The zero positions are a proper subset of the chosen group. They cannot contain another group. This case matches the query and lies outside the pool at zero.

**Decision limit.** Choose $W$ large enough that $KW>U$. Place the action threshold strictly between the two rates at zero. Use it as the cost of a false alarm and its complement as the cost of a miss. For every other input the report differs from one half by at most $K/(4H)$, since its pool has at least $2H$ cases. Increase $H$ until every other report stays below the threshold. Only the zero input changes action. Acting costs more there. This proves that $K\ge2$ permits either ranking for a suitable distribution and loss.

**Scope.** The proof varies the distribution while keeping the groups fixed. A particular table can still have $0<c\le1$ at every input. An action chosen after recalibrating the report uses a different rule.

---

## When can the mean gain change sign?

Continue with $K\ge3$. At the zero input there is one more positive case than negative cases. Write $a=K/U$, where $U$ is its pool size. Increase $W$ so that $0<a<1$. Before division by the total case count, the contribution at zero is

$$
\ln(1+a)+\frac{W-1}{2}\ln(1-a^2)
\le a-\frac{W-1}{2}a^2.
$$

One case gives the first term. Each balanced pair gives the logarithm of $(1+a)(1-a)$. Use $\ln z\le z-1$ for $z>0$. Denote the upper bound by $b$. It is negative if $(K-2)(W-1)>2B$, since $U=W-1+B$. An odd $W=2B+3$ suffices.

Each other input has one extra case with its parity label. For pool size $m$ this extra case contributes $\ln(1+K/m)\le K/m$. Balanced pairs can only decrease this sum. As $m\ge 2H$, choose the integer $H$ larger than $(2^n-1)K/(-2b)$. The total is then negative. This completes the proof for every fixed family with $K\ge3$.

**Check by hand.** Require two matches out of four. Then $B=11$, $K=3$. Take $W=51$ and $H=2500$. There are five outside inputs and $16+50+5\cdot5000=25066$ cases. The upper bound at zero is $3/61-25(3/61)^2=-42/3721$. The sum of the other contributions is at most $45/5000$. Their total is strictly negative. Equal input weights on the original cube gave a positive gain.

Each table has a finite alphabet. Empty input and target combinations are allowed. The sign of this cumulative value does not determine the sign of its atom after subtraction of lower terms. [Exact count checks](audit/research/sensor-decisions/groups.py)

---

## Can the controller undo a poor forecast?

Take a binary target. Write $p,q,\pi$ here for the probabilities of label one given the full input, given its pool and before either observation. For nonnegative miss and false-alarm costs of positive sum, divide both by that sum. Call the resulting false-alarm cost $t$. At probability $p$, action one costs $t(1-p)$, action zero costs $(1-t)p$. Their difference is $t-p$. Choose one on equality.

**An increasing switch.** Let $f(q)$ be the chance of action one. Use only the number $q$ and fresh randomness independent of the case. Assume $f$ is nondecreasing. Let $E$ denote expectation over the input. When $K<0$, the pooled and full probabilities are on opposite sides of the prior. Hence

$$
(f(q)-f(\pi))(p-\pi)\le0,\qquad
E[f(q)(p-\pi)]\le0.
$$

The second inequality uses $E[p]=\pi$. The mean cost is $(1-t)\pi+E[f(q)(t-p)]$. A rule with constant probability $E[f(q)]$ of action one costs no more. The mixture cost is a weighted mean of the two constant costs, hence at least their minimum. At $t=\pi$ the reverse rule, act for $q\le\pi$, achieves the full optimum. For $K>0$ the usual rule at $\pi$ achieves it instead.

**A free lookup.** A constant nonzero $c$ allows exact recovery by $p=\pi+(q-\pi)/c$. In general, all finite target-based decisions survive precisely when all inputs with the same report have the same posterior. Sufficiency follows by minimizing at that posterior. For necessity choose a label on which two posteriors differ. A threshold strictly between the two probabilities requires opposite actions. Both inputs have positive mass. No single action or random mixture can achieve both optima. This is the finite decision principle behind [Blackwell comparison](https://arxiv.org/abs/1701.07602).

**Limit.** With $c\ne0$ and the prior known exactly, an absolute report error $e$ gives inversion error $e/|c|$. Knowing the prior alone need not suffice.

**If a single reading is informative.** For two inputs match either reading. Allow any law. For each row and column subtract $\pi$ times its probability from its joint probability with label one. Let $D$ at a pair be the sum of its row and column differences. Over the whole rectangle $\sum D=0$. At an occupied pair, counting the common cell once gives $w(p-\pi)=D-u(q-\pi)$.

Let $r$ be the stored probability, with $|r-q|\le e$. Put $a=f(r)-f(\pi)$. The saving over the best constant is at most the saving over the constant mixture above, now using $E[f(r)]$. Subtract the costs. The mixture saving is $E[f(r)(p-\pi)]=E[a(p-\pi)]$ since $E[p]=\pi$. Thus

$$
\sum_{w>0}aw(p-\pi)\ \le\ \sum_{\text{all pairs}}\max(D,0)+e\sum_{w>0}u.
$$

Indeed $a(r-\pi)\ge0$ and $|a|\le1$. Hence $-au(q-\pi)\le au(r-q)\le ue$. Extend $a$ by zero at empty pairs. Then $\sum aD=\sum (a+f(\pi))D$, with multipliers in $[0,1]$. This proves the bound. Empty pairs matter. In the [thirty-case example](audit/research/sensor-decisions/EXTENSION.md) every occupied pair has $D\le0$, yet an increasing rule saves one error. Act at reports of $29/70$ or higher. At equal costs it gives three misses and eleven false alarms. Either constant makes fifteen errors. The sum of the positive differences on the whole rectangle is $4/30$.

---

## Two controllers with identical signed information

Take two new populations A and B. These are separate from the 102-case comparison. Let $X$ be binary touch, $Y$ a four-level current reading and $T$ verified contact. Each population contains 24 equally probable cases. At the eight input pairs below, $m$ is the total count and $s$ the contact count. The first four entries use $X=0$, the next four use $X=1$. Within each row $Y$ runs from one to four.

$$
\begin{array}{c|rrrr|rrrr}
 &1&2&3&4&1&2&3&4\\ \hline
 m&2&2&2&4&2&2&6&4\\
 s_{\mathrm A}&2&0&0&3&0&2&4&1\\
 s_{\mathrm B}&2&2&0&1&0&0&4&3
\end{array}
$$

There are twelve contacts. In each row and each column exactly half the cases have contact. The two-input rule accepts either match. If the pool has size $d$, the report is $q=1/2-(s-m/2)/d$ because $K=-1$. Add the row and column sizes and subtract $m$ once. This gives

$$
\begin{array}{c|rrrr|rrrr}
d&12&12&16&14&16&16&16&18\\
q_{\mathrm A}&5/12&7/12&9/16&3/7&9/16&7/16&7/16&5/9\\
q_{\mathrm B}&5/12&5/12&9/16&4/7&9/16&9/16&7/16&4/9
\end{array}
$$

For instance in A at $(1,2)$ the pool contains $14+4-2=16$ cases and $7+2-2=7$ contacts. At $(1,3)$ it contains $14+8-6=16$ cases and $7+4-4=7$ contacts. The full probabilities are $1$ and $2/3$.

In both models the full probabilities $0,1/4,2/3,3/4,1$ occur on $6,4,6,4,4$ cases respectively. Thus every full-input optimum for a finite decision based on the target has the same mean cost. Neither input alone improves on the prior. All entropies of subsets of $X,Y,T$ agree across models. The proper margins coincide. For all three variables, add the same input entropy to the same average conditional target entropy.

---

## What is missing when we keep all four atoms?

In columns two and four switch the target label on each case in A. This pairs cases with B at the same input. It preserves the probability of each relevant event, namely the row, column, cell and union. It also preserves each event probability **given the paired realized label**. Rows and columns remain balanced. Cell counts at the corresponding labels agree. The union follows by inclusion and exclusion. Each label occurs twelve times.

For each event the two local MGW components are minus the natural logarithms of the event probability and its probability given the realized label. All eight numbers agree case by case. At each node subtracting lower components gives its atoms. Thus the whole vector of local components and signed values has the same distribution even together with the input, **if the target name is omitted**. Keeping the label changes this conclusion. A local score uses the probability of the label that occurs. A controller needs the probability of one specified label. At $(0,2)$ the forecast of contact is $7/12$ in A and $5/12$ in B. At decision time the eventual target is unknown.

Write $R$ for signed redundancy and $J$ for full mutual information in nats. At each cell use its own $q,m,s$ from the preceding table. Multiply these factors across cells to obtain

$$
e^{24R}=\prod(2q)^s[2(1-q)]^{m-s}=\frac{367653125}{4076863488}.
$$

Replacing $q$ by $s/m$ gives $e^{24J}=2^{12}$. Use a factor of one at exponent zero. Both models give $R\simeq-0.100248$ nats. Each unique atom is $-R$ because the corresponding single input carries zero information. Synergy is $J+R$.

The [Williams–Beer minimum](https://arxiv.org/abs/1004.2515v1) gives zero redundancy. Each individual input distribution stays unchanged at each target. For the [Bertschinger and colleagues optimization](https://arxiv.org/abs/1311.2852v2), making the inputs jointly independent of the target preserves both required margins and gives zero conditional information. The minimum cannot be smaller. Both unique values and redundancy are zero. Neither calculation contains the contact counts within each stored report.

---

## Six report values can preserve less than five

Charge one unit per miss and four per false alarm. Correct actions cost zero. Predict contact from probability $4/5$ upwards. Compute the cost for each group of cases sharing one stored value. If it contains $a$ contacts and $b$ other cases, the best cost is $\min(a,4b)$. The full rule calls only at probability one. It gets four contacts right and misses eight in both populations.

In A, the report $7/16$ combines two contacts in two cases with four contacts in six. The separate cost is $0+4=4$. Together it is $\min(6,8)=6$. All other ties join equal posteriors. In B each report gives one posterior. For one increasing threshold, silence attains the prior minimum. The inequality for $K<0$ precludes a better result. Each minimum shown can be attained with only misses.

| Allowed observation and rule | A | B |
|:---|---:|---:|
| Full pair | 8 | 8 |
| Separate action for each exact report | 10 | 8 |
| One increasing threshold, including constant actions | 12 | 12 |
| Best constant | 12 | 12 |

For normalized false-alarm cost $t$, the extra total in A is $\min(6(1-t),2t)-\min(4(1-t),2t)$. This equals $\max(0,\min(6t-4,2-2t))$. Thus the loss is strict exactly for $2/3<t<1$. Divide by 24 for the mean. At equal costs both lookups make four errors. Directly using the report at one half gives eleven misses and nine false alarms in each model.

**What to store.** A has six different reports and B has five. In A even storing both pool counts leaves the harmful tie. One flag identifying which of the two inputs produced $7/16$ repairs it. If the interface can change, send the full posterior. Five symbols suffice and are necessary for all costs in either model. If costs are fixed and the action can be chosen before storage, one bit suffices. Rounding the reports to hundredths preserves the displayed lookup optima. At tenths both costs rise to twelve. Use nearest with ties to even. [Case and precision checks](audit/research/sensor-decisions/matched.py)

The project adds the paired cases and their proof. A full labelled table decides all these comparisons directly.

---

## How many neural readings must be kept together?

An investigator records several neural responses to a task label. Computing a complete decomposition becomes expensive as the number of sources grows. Can the investigator join responses into blocks, calculate fewer numbers and bound the original result? Here a block stores **all** its readings in order. No value is rounded or dropped.

[Ehrlich, Schneider, Priesemann, Wibral and Makkeh](https://arxiv.org/abs/2209.10438v2) (2023, Sections 3.1–3.2) use categorical shared exclusions. Let $S$ contain $n$ finite inputs and let $T$ be a finite target. Assume the mutual information $J=I(T;S)$ is positive. Each node $a$ is a family of groups as defined above. Its degree $m(a)$ is the smallest number of inputs in any of its groups. Write $\Pi_a$ for its mean signed atom in nats. Equations (4) and (5) define the dimensionless **representational complexity**

$$
C=\frac{\sum_a m(a)\Pi_a}{J},\qquad J=\sum_a\Pi_a.
$$

For equal blocks of size $d$ the paper gives $C_{\rm block}\le C\le d C_{\rm block}$ in equation (6) and Theorems A.2 and A.3. We find that **both comparisons can fail with signed atoms**. The project examples below test each direction separately. Grouping and inversion use the same event definition throughout. This comparison needs no independence assumption. It makes no claim about the trained networks in the paper.

**Four equally likely observations.** The first two bits are inputs and the last is the label. Use $011,101,110,111$. The label is one in three cases. Its probability at the three occupied inputs $01,10,11$ is $1,1,1/2$. For the rule matching either input the probabilities are $2/3,2/3,3/4$. The last pool is the full table. Both individual inputs have the same relation to the label. Grouping the two inputs as one vector preserves $J$ and gives $C_{\rm block}=1$.

The following calculation uses the paper's stated measure. It is a project assessment of the published formula, with no author or publisher confirmation claimed.

---

## The lower bound fails with four cases

Use $I_1,I_2$ for the individual mutual informations and $R$ for the mean signed MGW redundancy. For each of the four observed rows, divide the probability of its label after the specified observation by the prior probability of that label. Take the product. Natural logarithms and division by four give the corresponding means.

$$
\begin{aligned}
 e^{4J}&=(4/3)^2\,(2/3)\,2=64/27,\\
 e^{4I_1}=e^{4I_2}&=(4/3)^2\,(8/9)^2=1024/729,\\
 e^{4R}&=(8/9)^2=64/81.
\end{aligned}
$$

For either input, the zero category contains one positive case. The one category contains two positive cases and one negative case. They give ratios $4/3$, $8/9$, $8/9$ and $4/3$ respectively. For the pooled rule the two cases at $11$ each give ratio one.

The joint-only atom is the signed synergy $Y=J-I_1-I_2+R$. Thus

$$
 e^{4Y}=\frac{(64/27)(64/81)}{(1024/729)^2}=\frac{243}{256}<1.
$$

Only this atom has degree two. All others have degree one. Consequently
$$
 C=1+\frac{Y}{J}=1+\frac{\ln(243/256)}{\ln(64/27)}
 \simeq0.939614<1=C_{\rm block}.
$$

With four inputs and two blocks of two the lower bound also fails. Use five equally likely cases, $00001$, $10100$, $10101$, $10111$ and $11001$, with the target last. The [same finite calculation](audit/research/sensor-decisions/complexity.py) gives $e^{5J}=3125/1024$ and $e^{5JC}=375/128$. Their ratio in the order second over first is $24/25$. Thus $C$ is about $0.963412$ before grouping and one afterwards.

**Decision.** In the four-case table a constant and the best full rule both achieve three correct labels at equal costs. To preserve all the information, however, neither individual reading suffices since $1024/729<64/27$. The signed value below one is no count of readings to buy.

---

## The upper bound fails with fourteen cases

Use four binary inputs. Group the first two as $A$ and the last two as $B$. Each entry gives the counts of labels zero and one, in that order. The unlisted column $B=10$ is empty. Each of the fourteen cases has probability $1/14$. Treat the response patterns as inputs and the task label as target.

$$
\begin{array}{c|ccc}
 A\backslash B&00&01&11\\ \hline
 00&(1,0)&(0,0)&(0,0)\\
 01&(1,1)&(1,1)&(1,1)\\
 10&(1,1)&(1,1)&(1,1)\\
 11&(0,1)&(0,0)&(0,0)
\end{array}
$$

The prior is one half. Only the two single-case inputs change the label probability. The first pair identifies both. Thus $J=2\ln(2)/14$. Every column is balanced. At each occupied input its row-or-column pool is also balanced. For a single-case input the row adds nothing to column $00$. In the middle rows the row, column and intersection are all balanced.

For the grouped inputs the information of $A$ is $J$, that of $B$ is zero and their signed MGW redundancy is zero. Only the atom unique to $A$ remains, with degree one. Therefore $C_{\rm block}=1$. The upper comparison would require $C\le2$. The full signed calculation gives instead

$$
 \exp\{14J(C-2)\}=\left(\frac{434109375}{389801984}\right)^2>1,
 \qquad C\simeq 2.155317.
$$

The next two pages derive the product without listing 166 atoms. These examples also allow all joint cells to have positive mass. Mix in a sufficiently small positive proportion of the uniform law. Each strict inequality persists by continuity. Indeed the event contains the occupied row. Both the unconditional event probability and its probability given the label are at least the row mass. Thus each component’s weighted logarithm at a vanishing row of mass $r$ lies between zero and $-r\ln r$, which tends to zero. At a positive row the logarithms are continuous. Inversion uses finite sums and $J$ stays positive.

---

## A shorter calculation for the weighted sum

For each family $a$, let $R_a$ be the cumulative signed mean at its matching event. By the redundancy order, $R_a$ adds exactly the atoms whose family has some group contained in each member of $a$. The contained group can differ from member to member. In particular a node lies below the one-group node for $G$ precisely if it has a group inside $G$.

Fix a size $k$ from one to $n-1$. Write $\mathcal G_k$ for all groups of exactly $k$ inputs. An atom has degree at most $k$ exactly when it lies below **at least one** of those one-group nodes. Expand the union of their sets of lower nodes by inclusion and exclusion. The intersection for a subfamily $a$ contributes $R_a$. The sum $D_k$ of all atoms of degree at most $k$ therefore satisfies

$$
D_k=\sum_{\varnothing\ne a\subseteq\mathcal G_k}(-1)^{|a|+1}R_a,
\qquad JC=nJ-\sum_{k=1}^{n-1}D_k .
$$

Indeed an atom of degree $m$ is subtracted at $k=m,\ldots,n-1$, exactly $n-m$ times. The result holds with signed weights. Using just the one family of **all** groups of size $k$ would take an intersection where a union is needed.

In the fourteen-case table there are $4,6,4$ groups at sizes $1,2,3$ respectively. Their nonempty subfamilies number $15,63,15$. For each subfamily and each distinct query input, include a case once if it matches all positions in some selected group. Count the two labels. A balanced pool gives a factor one. Otherwise the pool contains exactly one single-case input and some number $b$ of the balanced input pairs. Its label counts are $b$ and $b+1$.

**Check on one query.** At $0000$ and $k=1$ the first coordinate alone matches the query and three balanced pairs. So does the second alone. Selecting both gives six balanced pairs. Including either of the last two coordinates also includes the other single case and balances the pool.

---

## Reconstruct the upper comparison

At a single-case query the probability ratio for the observed label is $U_b=2(b+1)/(2b+1)$. At a balanced input the two cases together give $V_b=4b(b+1)/(2b+1)^2$. The second formula multiplies the ratios for both labels. Each exponent below is the number of even-sized subfamilies minus the number of odd-sized ones, summed over distinct query inputs at this size and factor. This sign comes from subtracting $D_k$. Skip balanced pools.

| Size of a group | Single-case factors | Balanced-input factors |
|---:|:---|:---|
| 1 | $U_3^{-4}U_6^2$ | $V_3^{-12}V_4^4V_5^4$ |
| 2 | $U_0^{-2}$ | $V_1^{-4}V_2^{-4}V_3^{12}V_4^{-4}$ |
| 3 | $U_0^{-2}$ | $1$ |

For example, the preceding query gives $U_3^{-2}U_6$. The query $1100$ doubles its exponents. At size three the two single-case queries contribute $U_0^{-2}$ in total. Each has four possible triples. Two triples match only the query. If one of the other triples also matches, the choice of adding or removing a query-only triple cancels that contribution. The nonempty subsets of the two query-only triples have signs $-1,-1,+1$.

For an exact enumeration, [the short check](audit/research/sensor-decisions/complexity.py) uses the following three operations. Choose each nonempty subfamily once. At each query count both labels as above. If counts differ, add $(-1)^{|a|}$ to the entry for that query type and the smaller count $b$. It also computes all atoms separately.

Since $e^{14J}=4$, start with $4^2$ for the term $4J-2J$. The factor $U_0^{-4}$ cancels it. All that remains is

$$
 U_6^2\left(\frac{V_5}{U_3 V_1 V_2}\right)^4
 =\left(\frac{14}{13}\right)^2
 \left(\frac{120}{121}\cdot\frac78\cdot\frac98\cdot\frac{25}{24}\right)^4.
$$

This yields the stated fraction. The first two inputs retain all target information. With equal penalties even the first bit alone ties the full decision at eight correct labels in fourteen.

---

## A replacement using the two components

The degree comparison in Lemma A.2 of the 2023 paper is valid. In the proofs of Theorems A.2 and A.3 the next step weights such inequalities by atoms. A negative multiplier reverses the inequality. A decomposition with nonnegative atoms and the required aggregation property does permit that step.

**Project result.** Partition the original inputs into disjoint nonempty blocks. For each grouped node $b$ let $\ell_b$ be its smallest group size in blocks. Let $h_b$ be the smallest total number of original inputs in any of its groups. Write $P_b,M_b$ for the grouped mean informative and misinformative MGW atoms, both nonnegative. Then

$$
\frac{\sum_b(\ell_bP_b-h_bM_b)}{J}\ \le\ C\ \le\
\frac{\sum_b(h_bP_b-\ell_bM_b)}{J}.
$$

**Proof.** Map each original group to the set of blocks it touches. In a family, discard repetitions and strict supersets. Call this the image of the family. To expand a grouped family, replace each of its groups by all the original indices in those blocks. An original family lies below the expansion precisely when its image lies below the grouped family. Indeed each expanded member contains some original group exactly when the corresponding block set contains its image. Removing supersets does not change this test.

Each grouped match is exactly the match on its expansion. Both unconditional and target-conditioned probabilities agree. Thus both cumulative components agree. Sum original atoms with the same image, separately for each component. Summing these over lower grouped nodes reproduces the grouped cumulatives by the order equivalence. Subtraction from lower to higher nodes gives a unique inverse. Hence the grouped sums equal $P_b$ and $M_b$ after averaging.

Each original degree in this sum is at least $\ell_b$. A member realizing $h_b$ comes from an original group inside those blocks, so the degree is at most $h_b$. Apply these inequalities to each nonnegative component separately, reversing the bounds on the subtracted component. Divide by the unchanged positive information $J$. This proves the claim.

---

## What can the grouped result decide?

The two components come from MGW equations (15a,b) and Theorem IV.3. When each block has $d$ inputs, $h_b=d \ell_b$. If the target determines all inputs, the conditional match probability at every realized label is one. All misinformative terms vanish. The original comparison then follows. The reverse assumption, that the inputs determine the target, need not make those terms vanish.

**A decisive case.** Take a fair binary target and three inputs. The first copies the target, the other two always give zero. Group the constants together. The only positive component belongs to the first block alone. It equals $J=\ln 2$ and has $\ell_b=h_b=1$. Both limits give one. In contrast, the four-case interval extends approximately from $-2.819$ to $5.819$. In the fourteen-case example it runs from about $-22.687$ to $25.687$. Both are too wide to settle the disputed comparisons. Use the original readings when a bound cannot answer the question.

### Rust implementation and computational cost

The [stable Rust route](crates/pid-core/src/sxpid.rs) is `pid_core::stable::categorical::discrete_sxpid_n_averaged`. It accepts two through four aligned categorical sources and a target. No optional feature is needed. The examples use one integer label per variable and case. A grouped tuple receives one distinct code per value. The fourteen rows have eight input patterns and fourteen complete states. The [engineering analysis](RUST_IMPLEMENTATION_AND_COST.md) gives validation, sorting, quadratic work in occupied support, lattice costs and memory limits. Budget rejection or cancellation gives no complete result.

The new proofs, decision rules and bounds are separate offline calculations. Given grouped components, the bounds scan each listed group and sum its block sizes. The reference checks try all four nodes for two sources, 18 for three and 166 for four. They use rational products of increasing bit length. At four sources a direct scan can compare each of 166 rules on each ordered pair of occupied states. Each rule has at most six groups of at most four indices. The reference stores counts, products per node and component, and the order relation among nodes. No fitting, timing or resampling is reported. [Selection, sources and limitations](audit/research/sensor-decisions/EXTENSION.md) · [Software citation](CITATION.cff)

---

## What did the additional mathematics change?

**A fixed rule.** On a labelled table, direct counting decides what the controller should do. The extra question is what one can know **without** such a table for every possible system. The two 102-case populations agree on subset entropies, optimal input decisions and two other decompositions. Yet using the MGW probability saves log loss in only one. The definition specifies which observations to pool. The paired construction in pid-rs proves why the listed summaries cannot replace that calculation.

**All systems under a stated condition.** Earlier work gives the Boolean coefficient and particular parity examples. The new probability identity converts that integer into a sign test. The sharp distinctions at one and two separate what is safe for actions from what is safe for logarithms. A test of a few truth tables could not establish either universal limit. The two 24-case populations also show where even complete signed summaries stop helping. The controller needs the target frequencies at each retained value.

**A large recording array.** The 2023 definition and the separate MGW components already existed. Their combination raises a mathematical question. Does joining channels preserve the claimed bounds? The new counterexamples answer no for signed weights. The new component proof gives limits from the smaller grouped calculation alone. It can save the full calculation when the limits settle a decision. A wide interval leaves the question open.

**A finite recording.** These proofs concern exact laws. An observed table does not establish exact independence. The project's [finite-sample argument](DEPENDENCY_COLORED_SXPID_CONCENTRATION.md) and [continuity estimate](SUPPORT_CHANGE_TOLERANT_AVERAGED_SXPID_CONTINUITY.md) serve a different purpose. A justified dependence model and an error allowance can turn observed counts into a statement about a population atom. The [worked comparison](audit/research/sensor-decisions/README.md) shows why repeating each of 10,000 trials three times can remove a sign guarantee obtained with 30,000 independent trials. That bound supplies no general guarantee for a fitted decision or a normalized ratio.

**What to test next.** Fix the measurement scale, recording unit, action costs and precision before collecting new data. Compare a constant, each single input, the full input, the literal report and a fitted decoder on the same held-out episodes. Report both error types. No software check can replace these observations.

---

## Does more synergy mean fewer mistakes?

A recorder measures an input to a neuron and a second signal from its surroundings. Both take two values. Does positive synergy show that the neuron uses both? Should a controller pay to read both signals?

**A test by hand.** A sign takes either value $+1$ or $-1$. Take independent fair signs $R$ and $C$ for the input and context. Let the response be $Y=R$. For each pair, three of the four possible pairs match at least one sign. Two of these three give the observed response. Its probability rises from $1/2$ to $2/3$. The shared information under the categorical rule of [Makkeh, Gutknecht and Wibral (MGW), equations 6–8](https://arxiv.org/abs/2002.03356v5), is therefore $\log_2(4/3)$ bits. Count a pair that matches both signs only once.

**Terms and sources.** Partial information decomposition (PID) writes the mutual information between the pair and the response as four terms. Redundancy is the shared term. Each source gives redundancy plus its own unique term. Synergy is the remainder in the pair. All four terms here are averages. One bit is the information in the result of a fair coin. A base-two log gives bits. A natural log gives nats. To convert nats to bits, divide by the natural logarithm of two. In MGW a signed term can be negative. In the example the context alone gives zero information. Its unique term must be $-\log_2(4/3)$ bits. It adds nothing given the first input, so synergy is $+\log_2(4/3)$ bits. The first input already predicts perfectly.

[Finn and Lizier, Figure 6](https://doi.org/10.3390/e20040297), use a related example. The second sign disagrees with the response one quarter of the time. Here it disagrees half the time. The authors use a different definition. MGW apply their own definition to the quarter-error example in Table III. There the negative unique term cancels the positive synergy. [Bertschinger, Rauh, Olbrich, Jost and Ay (BROJA)](https://arxiv.org/abs/1311.2852v2) use constrained optimization. [Williams and Beer](https://arxiv.org/abs/1004.2515v1) take a minimum at each target value. [Kay and Graham, Theorems 1 and 2](https://arxiv.org/abs/2610.05360v1), give BROJA results for binary response models. These sources define the comparisons. The [project analysis](audit/research/symmetric-response/README.md) below derives bounds, the direction of change and two decisions. It makes no claim to historical priority.

**What earlier results leave open.** The copy gives only one value. A nonzero difference there cannot tell us whether the difference has a fixed sign, can grow with either response contrast or must change a decision. We first keep the same response distribution while changing the information definition. We then compare two populations that have the same summaries. In each comparison we also use the actual table of input pairs and responses.

---

## Sharp bounds for a symmetric response

Write $P$ for probability and $E$ for expectation under one distribution. Define $d$ as MGW redundancy minus BROJA redundancy in bits. At fixed data the two single-input and the joint information values do not change with the definition. Subtract the three identities on the preceding page. The changes from BROJA to MGW are $(d,-d,-d,d)$ in the order redundancy, unique to $R$, unique to $C$, synergy.

**Theorem.** Suppose every triple $(R,C,Y)$ of signs has the same probability as its simultaneous reverse. Write $q=P(R=C)$. Let $g=RC$ indicate agreement $+$ or disagreement $-$. The respective probabilities are $s_+=q$ and $s_-=1-q$. For $0<q<1$, put $a_g=E[RY\mid RC=g]$. Then

$$
0\le d\le U(q),\qquad U(q)=-\sum_{g\in\{+,-\}}s_g\log_2[s_g(2-s_g)]\le\log_2(4/3).
$$

At fixed $q$ the difference increases strictly with either $|a_g|$ when the other stays fixed. Zero occurs exactly when the response is independent of the pair. The upper value $U(q)$ occurs exactly for a copy of one sign or its negative. The largest $U$ occurs only at $q=1/2$. At $q=0$ or $1$ the difference is always zero.

**Proof.** Write $r,c,y$ for observed signs. In group $g=rc$, the product $RY$ equals $+1$ with probability $(1+a_g)/2$. Reversal splits each product's mass equally between its two triples. Thus

$$
 P(R=r,C=c,Y=y)=s_g(1+rya_g)/4 .
$$

All three signs are fair. Independence of the response from the pair is equivalent to $a_+=a_-=0$. Put $t_g=s_g a_g$. Since $C=gR$ in the group, the two correlations with the response are $u_R=E[RY]=t_++t_-$ and $u_C=E[CY]=t_+-t_-$.

---

## Derive both measures from the same cells

Use natural logarithms and nats for this proof. For $-1\le v\le1$ let
$$
J(v)=\tfrac12[(1+v)\ln(1+v)+(1-v)\ln(1-v)],\qquad 0\ln 0=0.
$$
For either source $S$, the chance of agreement with each given response sign is $(1+u_S)/2$. Divide by the marginal probability $1/2$. The likelihood ratios for agreement and disagreement are $1+u_S$ and $1-u_S$. Thus each response gives specific information $J(u_S)$. The function is even. Averaging the two equal specific information values gives the mutual information. The derivative $J'(v)=\tfrac12\ln[(1+v)/(1-v)]$ is positive on $(0,1)$.

Call a source with larger absolute correlation the stronger source. Either qualifies in a tie. BROJA minimizes joint information over distributions that keep both target–source tables. The chain rule gives the stronger information as a lower bound. Multiply the stronger sign by an independent sign whose mean is the weaker correlation divided by the stronger one. This ratio lies in $[-1,1]$. If both vanish, use a fair sign. The result has the required weaker table and adds zero information given the stronger one. The coupling need not keep the original input pair table. To check the construction, call the independent sign $D$ and the strong source $S$. Then $E[DSY]=E[D]E[SY]$ gives the desired correlation and $E[DS]=0$. With fair signs this specifies the entire target–source table.

BROJA redundancy is the sum of the two single information values less that minimum. It equals the smaller information. The Williams–Beer minimum gives the same answer here. Put $x=|t_+|$ and $h=|t_-|$. The smaller of $|t_++t_-|$ and $|t_+-t_-|$ is $|x-h|$. Thus both give $B=J(x-h)$.

For MGW the matching event excludes only $(-r,-c)$. Its excluded mass is $s_g/2$. The excluded mass at response $y$ is $s_g(1-rya_g)/4$. Subtract the latter from $1/2$ and divide by $1-s_g/2$. The probability at the union is
$$
 P(Y=y\mid R=r\text{ or } C=c)=(1+ryz_g)/2,\qquad z_g=t_g/(2-s_g).
$$

---

## Why either group can increase the difference

In one group write $s,t,z$ for $s_g,t_g,z_g$. Divide the union probability by the prior $1/2$ and average the log at the **observed** pair. The contribution $L$ is even in $t$ and satisfies
$$
 L(s,t)=\tfrac{s+t}{2}\ln(1+z)+\tfrac{s-t}{2}\ln(1-z)
       =tJ'(z)+\tfrac{s}{2}\ln(1-z^2).
$$
Hence $d\ln2=L(q,x)+L(1-q,h)-J(x-h)$. For the first coordinate set $s=q$ and $z=x/(2-s)$. On $0<x<s<1$, we have $0<z<x$ and $-1<x-h<1$. Use $J''(v)=1/(1-v^2)$ and $dz/dx=1/(2-s)$. Differentiation gives
$$
 L_x(s,x)=J'(z)+\frac{x-sz}{(2-s)(1-z^2)}
         =J'(z)+\frac{2(1-s)z}{(2-s)(1-z^2)}.
$$
Here $L_x$ denotes differentiation in the second argument. Divide the two ratios in the formula for $J'$. Since $x-z=(1-s)z>0$ and $\ln(1+w)<w$ for $w>0$,
$$
 J'(x)-J'(z)=\tfrac12\ln\!\left(1+\frac{2(1-s)z}{(1-x)(1+z)}\right)
          <\frac{(1-s)z}{(1-x)(1+z)}.
$$
Now $J'(x-h)\le J'(x)$. Subtract the last bound. The numerator factor $2(1-x)-(2-s)(1-z)$ equals $s-x$. Therefore
$$
 L_x(s,x)-J'(x-h)>
 \frac{(1-s)z(s-x)}{(2-s)(1-z^2)(1-x)}>0.
$$
Continuity and the mean value theorem cover the closed interval. Exchange the groups and use evenness of $J$ to obtain the other direction. The derivative vanishes at the origin. A strict increase between two different values does not require a positive derivative at every point.

A second check uses $J''$ directly. Write $w=2-s$. On $[x/w,x]$ the second derivative is at most $1/(1-x^2)$. Therefore $J'(x)-J'(x/w)\le (1-s)x/[w(1-x^2)]$. The extra derivative term exceeds this upper bound. After cancelling $(1-s)x/w>0$, the required inequality is $2w/(w^2-x^2)>1/(1-x^2)$. Its numerator after subtraction is $ws-(2w-1)x^2\ge 2s(1-s)^2>0$.

---

## Locate both equality cases

We have $0\le x\le q$ and $0\le h\le1-q$. Each pair of magnitudes in the rectangle is possible because the two group means can vary independently in $[-1,1]$. Strict increase gives a unique minimum in these coordinates, at $(0,0)$. There $L$ and $J$ vanish. The unique maximum is at $(q,1-q)$. Each group then has $|a_g|=1$. The four pairs of signs for $(a_+,a_-)$ give exactly $Y=R,-R,C,-C$. Substitution gives
$$
\begin{aligned}
 L(s,s)&=s\ln[2/(2-s)],\\
 J(2q-1)&=q\ln(2q)+(1-q)\ln(2(1-q)),\\
 U(q)\ln2&=-\sum_g s_g\ln[s_g(2-s_g)] .
\end{aligned}
$$

To maximize over $q$, put $f(s)=-s\ln[s(2-s)]$. Then
$f''(s)=-1/s+1/(2-s)+2/(2-s)^2$. Write $v=q(1-q)$. Adding the two derivatives gives
$$
 (\ln2)U''(q)=f''(q)+f''(1-q)
     =\frac{-4+12v-2v^2}{v(2+v)^2}<0
$$
because $0<v\le1/4$. Symmetry gives the unique maximum at $q=1/2$. Each factor $s_g(2-s_g)$ is then $3/4$. When $q=0$ or $1$ the two inputs determine each other. On the support the union equals either single match. The redundancies agree and no conditioning on an absent group is needed. This completes the proof.

**What did the computer prove?** [Four Lean declarations](audit/research/symmetric-response/SymmetricChecks.lean) check the swap, strict increase in each coordinate and the corner inequalities with both equality conditions for the real formula. The probability interpretation, optimization over $q$ and decisions are written arguments. [Types and terms](audit/research/symmetric-response/Terms.txt) · [Replay](audit/research/symmetric-response/replay.py)

---

## Count mistakes before interpreting synergy

Each wrong answer costs one unit and a correct one costs zero. For an observed pair the mean of $Y$ is $r a_g$. Choose the more likely sign. Either answer works at equality. The minimum error probability for the pair is
$$
 \sum_g s_g(1-|a_g|)/2=(1-x-h)/2=(1-\max(|u_R|,|u_C|))/2.
$$
The last equality follows from $\max(|t_++t_-|,|t_+-t_-|)=x+h$. The better single input has exactly this error. A specified weaker input can do worse.

![In the symmetric model, moving right or up increases the difference in redundancy. For equal error costs the pair always ties the best single input.](audit/research/symmetric-response/figures/symmetric-response.svg)

The union has the same decision because $z_g$ has the sign of $a_g$. But it shrinks every nonzero conditional mean. Log loss is the negative logarithm of the probability assigned to the actual answer. For $0<q<1$ and a response dependent on the pair, the true pair probabilities have strictly smaller expected log loss. The saving is the joint information less MGW redundancy. It is an average of relative entropies between the true and pooled response distributions.

The weaker source has zero unique information under BROJA and $-d$ bits under MGW. The latter can coexist with positive synergy. These terms describe a particular assignment of information. They cannot establish that the neuron uses the context or that an extra sensor reduces mistakes.

---

## The same BROJA atoms can conceal an alarm

Let a false alarm cost four units and a miss cost one. Correct actions are free. If $p$ is the chance of $Y=+1$, an alarm costs $4(1-p)$ in expectation. Silence costs $p$. Sound the alarm when $p>4/5$. Use silence at equality.

Keep reversal symmetry and fix $t_+=1/4$, $t_-=1/8$. Vary $q$ in $(1/4,7/8)$. Both target–input tables stay fixed since $u_R=3/8$, $u_C=1/8$. Their maximum positive-response probabilities are $(1+u_R)/2=11/16$ and $(1+u_C)/2=9/16$, so the best single rule always stays silent. The mean cost is $1/2$.

Let $F(q)$ be the information in the pair in bits and $M(q)$ the MGW redundancy in nats. The likelihood ratio at the pair is $1+rya_g$. Thus
$$
 F(q)=\big[qJ(t_+/q)+(1-q)J(t_-/(1-q))\big]/\ln2,\quad
 M(q)=\sum_g L(s_g,t_g).
$$
With rounding to six decimal places, substitution gives
$$
\begin{array}{c|cc}
 q & F(q)\ \text{in bits} & M(q)/\ln2\ \text{in bits}\\
 0.500&0.117144&0.063067\\
 0.796&0.116973&0.062547\\
 0.797&0.117240&0.062535
\end{array}
$$
For each logarithm of $v>0$ put $w=(v-1)/(v+1)$. Integrate the geometric series for $2/(1-w^2)$ from zero to $w$. The sum $2\sum_{j=0}^{15}w^{2j+1}/(2j+1)$ has absolute remainder at most $2|w|^{33}/[33(1-w^2)]$. Here $|w|<1/2$, including for $\ln2$. The [rational check](audit/research/symmetric-response/check.py) encloses each result inside its displayed rounding interval. By continuity some $0.796<q_*<0.797$ satisfies $F(q_*)=F(1/2)$. The equality needs this root. Rounding can break it.

---

## Which observations distinguish the two cases?

BROJA and the Williams–Beer minimum give identical four-term decompositions across the two distributions. All three information values with the target agree. The MGW values differ. To see this, differentiate $L(s,t)$ at fixed $t$ with $z=t/(2-s)$ and $dz/ds=z/(2-s)$. This gives
$$
 \frac{\partial L}{\partial s}=\tfrac12\ln(1-z^2)
               +\frac{2(1-s)}{2-s}\frac{z^2}{1-z^2}.
$$
For $0.796\le s\le0.797$ and $t=1/4$, we have $0<z<1/4$. The coefficient of $z^2$ in the second term is at most $0.408/(1.203\cdot15/16)<1/2$. Since $\ln(1-z^2)\le-z^2$, the derivative is negative. In the other group, $0.203\le s\le0.204$ and $t=1/8$. Now $2(1-s)/(2-s)>1/2$. The inequality $\ln(1-z^2)\ge-z^2/(1-z^2)$ makes the derivative positive. Both log bounds follow by integrating $1/(1-v)$ from $0$ to $z^2$. The second mass decreases as the first increases. Thus $M(q_*)<M(0.796)<M(1/2)$.

![The point and interval in each row are conditional probabilities of a positive response. Only the second case permits an alarm.](audit/research/symmetric-response/figures/contextual-cost.svg)

---

## Is a price of 0.003 units worthwhile?

At $q=1/2$ the largest conditional probability of a positive response is $3/4$. No pair calls for an alarm. At $q=q_*$ only $(R,C)=(+1,-1)$ crosses the threshold. In fact, its probability of a positive response is $p_*=[1+1/(8(1-q_*))]/2>4/5$. The other positive-$R$ pair gives $[1+1/(4q_*)]/2<4/5$. The reversed pairs give the complements.

The alarm cell has probability $(1-q_*)/2$. Multiply this by the difference in expected cost between silence and an alarm. The saving per case is
$$
 \frac{1-q_*}{2}(5p_*-4)=\frac5{32}-\frac34(1-q_*)
      \ \in\ (0.00325,0.00400).
$$
This covers a price of $0.003$ per case only in the second population. The calculation assumes the buyer knows which population applies and pays before seeing the readings. The pair is available at decision time if purchased. Costs are the same in both populations. A buyer who can ask for the second input after seeing the first faces another problem.

**A simpler comparison.** Keeping the two target–input tables and the joint information loses the distinction. Adding MGW redundancy separates these two specified alternatives. So does recording $q$. Under the symmetry assumption the three pairwise tables recover every cell. From a complete table one can compute action costs directly.

**Do not use the union as the true probability.** Its disagreement coefficient is $t_-/(1+q_*)<1/8$. The agreement coefficient is at most $1/4$. The pooled forecast stays below $4/5$. Using the number directly misses the alarm. The four exact pooled numbers are distinct here, so a separate lookup can recover the pair. Rounding can remove that option.

---

## A check on the symmetry assumption

Keep each sign fair and all three pair tables fixed with $0<q<1$. Write $\tau=E[RCY]$. The product $(1+rR)(1+cC)(1+yY)/8$ indicates the observed triple. Take its expectation and expand. The probability of that triple is
$$
 P(r,c,y)=\tfrac18[1+(2q-1)rc+u_Rry+u_Ccy+\tau rcy].
$$
The symmetry holds exactly when $\tau=0$. In group $g=rc$, put $a_g=(u_R+g u_C)/(2s_g)$, $b_g=g\tau/(2s_g)$ and $k_g=s_g/(2-s_g)$. The true mean is $m=r a_g+b_g$. The mean at the reverse pair is $-r a_g+b_g$. Thus $|a_g|+|b_g|\le1$ is necessary and sufficient in each group. Excluding the reverse gives the pooled mean $v=k_g(r a_g-b_g)$.

The expected log ratio at the pair is $\phi(m,v)=[(1+m)\ln(1+v)+(1-m)\ln(1-v)]/2$ in nats. Let $M(\tau)$ be its mean, with weight $s_g/2$ per pair. Negating both $r$ and $\tau$ shows that this mean is even. Write $b=b_g$ and $k=k_g$. Then $dm/db=1$, $dv/db=-k$, and
$$
 -\frac{d^2\phi}{db^2}=\frac{2k}{1-v^2}
       +\frac{k^2}{2}\left[\frac{1+m}{(1+v)^2}+\frac{1-m}{(1-v)^2}\right]\ge2k .
$$
Here $|m|\le1$ and $|v|\le k<1$. Multiply by $(db/d\tau)^2=1/(4s_g^2)$ and sum with the stated weights. Since $M'(0)=0$, two integrations give
$$
 M(0)-M(\tau)\ge\frac{\tau^2}{4}\sum_g\frac1{2-s_g}
 =\frac{3\tau^2}{4[2+q(1-q)]}.
$$
The BROJA redundancy stays fixed. The difference strictly decreases with $|\tau|$ on any nontrivial feasible interval.

---

## A changed sign and a changed purchase

Set $q=1/2$, $u_R=1/4$ and $u_C=0$. BROJA redundancy is zero. At symmetry $M(0)>0$. The true pair forecast bounds $M(0)$ above by $J(1/4)\le1/30$ nats since $J(0)=J'(0)=0$ and $J''\le16/15$ on $[0,1/4]$. At $\tau=1/2$ the decrease is at least $1/12$ nat. Thus the difference becomes negative. Averaging $|r a_g+b_g|$ over $r$ gives $\max(|a_g|,|b_g|)$. Pair error falls from $3/8$ to $1/4$. The joint information also changes.

**Can all the average terms agree and the purchase still differ?** Here are two other populations. Reverse all three signs to go from A to B. Each sign is fair, so the three pair tables are unchanged. Reversal permutes the terms of every average MGW score. The BROJA constraints and Williams–Beer inputs agree. Joint information agrees. All four averages for each definition therefore agree across A and B.

![Two populations with matching pairwise tables and average decompositions. The marks give all 128 outcomes.](audit/research/symmetric-response/figures/equal-information.svg)

For the fixed positive label, a false alarm costs four units and a miss one. The largest single-input probabilities are $23/32$ and $19/32$. The pair saves $6/64=3/32$ per case in A and zero in B. A price of $1/16$ is worthwhile only in A. The joint counts settle this. No list of the stated averages can do so.

---

## Rust implementation and computational cost

These are constructed populations. There are two categorical inputs and one categorical response, each with two possible values. The joint support has at most eight cells. No data splitting, training, resampling or fitted probabilities enter the calculation. The examples describe decisions under known distributions. They do not measure costs in a deployed controller.

**Exact checks.** [The counting program](audit/research/symmetric-response/check.py) uses the product of the likelihood ratios, each raised to its integer cell count. For $n$ equal-weight cases, its logarithm divided by $n$ gives the mean. Comparing products of fractions avoids rounding the means before comparing signs. For the finite grid, assign nonnegative integer weights to the four pairs of reversed triples. Their sum ranges from 1 through 12. This gives $\binom{16}{4}-1=1819$ tables before removal of proportional duplicates. The test keeps all of them. The real-variable proof supplies the comparisons between grid points.

**Compiled comparison.** Use the stable [categorical](crates/pid-core/src/sxpid.rs) and [minimum](crates/pid-core/src/discrete_pid.rs) routes. The Rust functions are `stable::categorical::discrete_sxpid2` and `stable::imin::imin_pid2` in `pid_core`. No experimental feature is required. The Python calls take three integer columns of shape $n$ by one. The comparison checks the four signed MGW atoms and four Williams–Beer values in nats for each table. There is no BROJA optimizer in this test. The derivation on page 84 gives its value here.

For these fixed alphabets, counting takes linear time in $n$. The count tables have constant size. Expanding the rows takes linear space. Exact product bit lengths can grow with the number of cases. The largest example uses 4,000 rows. The comparison is an offline check with an absolute tolerance of $2\cdot10^{-14}$ nats for each compiled value. A missing dependency, refused input, resource failure, cancellation or incomplete run supplies no result. There is no timing claim. See [the reproduction record](audit/research/symmetric-response/README.md).

---

## When is a different name harmless?

Two programs group the **same cases**. One calls a group A and the other calls it 7. A name given by a clustering program can be arbitrary. The question is whether the same cases stay together. For example, [Lin and colleagues](https://doi.org/10.1038/s41374-021-00639-w) evaluate single-cell clusters by the largest fraction of correct labels under one-to-one matching. Their data include worm neurons. A reference classification need not give the true cell type. This is a use of the matching question. The authors did not use the bound developed here.

**Renaming** uses one dictionary for the whole table. Keep each case in place. Pair a recorded label with at most one original label. Each original can have at most one partner. Score one error for each case outside those pairs. Choose a dictionary that minimises the count. It cannot change from one occurrence of 9 to the next.

![A merge and a split each cost one case under renaming. With a free lookup only the merge prevents recovery of the original labels.](audit/research/partition-agreement/figures/renaming.svg)

**Read the middle panel.** Label 7 always means A. Label 9 occurs once with B and once with C. Either choice loses one case. On the right, two codes, 7 and 8, would both need to mean A. A free lookup can do this. A one-to-one dictionary cannot. Which rule is useful depends on the decision.

---

## What must stay fixed?

**Pair cases before comparing labels.** If the cases are cells, keep their identities. If they are positions in two images, establish the correspondence first. If some cases have no partner, record them. A comparison restricted to paired cases does not count the missing ones. Never pair observations by the answer one wants to predict.

| Task | One case | Labels that can be compared |
|---|---|---|
| Robot record | One transfer | Event and final position class. Compare how they group transfers. |
| Spike delivery | One channel in one run | Complete spike-time lists. Equal lists have the same label. |
| Short intervals | One channel and one time interval | A spike was present or absent. Check misses separately. |
| Brain images | One retained position in one visit | Two rank bands. Reversal exchanges 0 with 3 and 1 with 2 for four bands. |

**Three different decisions.** Keep literal labels when a wire or an action has a fixed meaning. Allow a one-to-one translation to compare group membership. Allow repeated answers in a lookup if only one direction matters. Then each recorded value takes the most frequent original among its cases. Reversing this calculation need not give the same number of errors.

In the last line of the figure, every value occurs once in each record. Any two such lists agree after renaming, even if they have no names in common. A zero error can therefore conceal complete loss of the original spike times. Compare the actual times and their multiplicities on each channel to test delivery. [Buccino and colleagues](https://doi.org/10.7554/eLife.61834) compare spike sorters by matching units using scores based on spikes close in time. Their scores and the exact label test here have different definitions.

**When only summaries remain.** The new result in pid-rs gives a worst-case limit from two numbers already computed for an information analysis. It cannot reconstruct the dictionary. No survey here shows how often laboratories retain just those numbers. With a free choice of what to store, keep the direct error count and denominator for this question. Keep the dictionary too if a translation is needed.

---

## Can two records agree after relabelling?

A label can split as well as merge. A dictionary can undo a change of names exactly when the two records group the same cases together.

**What counts as an error?** Take one paired observation. Let $X$ and $Y$ be its two labels. Both alphabets are finite. A **matching** selects pairs of labels, with each label on at most one pair. A match succeeds if the observed pair was selected. An unpaired value fails. Let $e$ be the smallest failure probability over all matchings. For observed counts use the proportion of cases. This is the classification error between partitions in [Meilă, 2005, equation 13](https://doi.org/10.1145/1102351.1102424). Empty labels can pad the smaller alphabet. A tie between best matchings leaves the same error.

**A four-case decision.** A device can tolerate errors on at most two fifths of its cases. In each table, rows name the first labels and columns name the second. Each 1 represents one observation. The cost is one per failure.

$$
 A=\begin{pmatrix}0&0&1\\0&0&1\\1&1&0\end{pmatrix},
 \qquad B=\begin{pmatrix}0&0&1\\0&1&0\\1&0&1\end{pmatrix}.
$$

In $A$ the first two rows compete for one column. The third row can use only one of its two cells. Keep two out of four. In $B$ the top right, middle and bottom left cells give three matches. There are only three rows. Thus $e$ is $1/2$ in $A$ and $1/4$ in $B$. Only $B$ meets the limit.

**When the counts are available, solve the matching directly.** Now suppose the counts have been discarded. Can a summary of the information still certify the limit? Each table has row totals and column totals $(1,1,2)$ and four cells of mass $1/4$. The marginal and joint entropies cannot distinguish these cases.

---

## Which part of shared exclusions is useful here?

[Makkeh, Gutknecht and Wibral (MGW), equations 6–8, 13 and 15](https://arxiv.org/abs/2002.03356v5), define categorical shared exclusions. Here each source is a single label. Take any finite target $T$. A local contribution concerns one observed triple of positive probability. The **informative** part uses source probabilities. The **misinformative** part uses the corresponding probabilities conditional on the observed target. Their difference gives the signed value. Use natural logarithms and nats throughout.

At the observed pair $(i,j)$ write $c=P(X=i,Y=j)$, $a=P(X=i)$ and $b=P(Y=j)$. Count each case with either label once. The mass of this union is $u=a+b-c$. The informative shared term is $-\ln u$. The first source alone supplies $-\ln a$. Remove the shared term to obtain its informative unique part. The other source gives the second part.

$$
-\ln a+\ln u=\ln(u/a),\qquad -\ln b+\ln u=\ln(u/b).
$$

Call their sum $\ell=\ln(u^2/(ab))$. Let $D$ be its mean, summed over all positive cells with their masses $c$. The letters $a,b,c,u,\ell$ change with the cell. Empty cells contribute zero. This uses the shared entropy in [Varley and colleagues, equations 3, 4 and 20](https://doi.org/10.1073/pnas.2300888120). The quantity $D$ here denotes the sum of unique entropies.

**Check the target.** The two terms above do not use $T$. For a constant target the conditional calculation repeats them, so every signed contribution vanishes. For the target $T=(X,Y)$ both conditional source events have mass one. The conditional terms now vanish. The same holds for any target that determines the label pair.

The published definition supplies $D$. Statement G2 in pid-rs converts it into an error limit for a one-to-one translation. It uses no estimator for continuous measurements.

---

## Sharp bound on disagreement after relabelling

**Theorem.** For any probability distribution on two finite alphabets, let $e$ be the minimum failure probability of a one-to-one matching of their labels. Let $D$ be the mean sum of the two MGW informative unique parts in nats. Then

$$
 (\ln 4)e\le D.
$$

No larger constant works for every such distribution. Equality holds precisely when the positive cells split into separate pieces of the following kinds. A piece is one cell, or two equal cells sharing one row or one column. Separate pieces share no row or column.

**Proof. Step 1. Give each cell a weight.** Write $K=\ln 4$. Set the weight of an empty cell to zero. At a positive cell set $w=\max(0,1-\ell/K)$. A large local cost permits a small weight. We will show that every row sum and every column sum of these weights is at most one. This will give a matching that keeps mass at least $\sum cw$.

In a positive row let $p=c/a$ be the share of the row in a positive cell. Set $z=b/a$. Then $z\ge p>0$. The argument of the logarithm in $\ell$ is $r=(1-p+z)^2/z$. Two expansions give

$$
 z[r-4(1-p)]=(z-1+p)^2,\qquad
 pz[r-1/p]=(z-p)[p(z-p)+2p-1].
$$

The first right side is always nonnegative. The second is nonnegative when $p\ge1/2$. Apply the increasing logarithm to the respective lower bounds on $r$. Subtract the result divided by $K$ from one. Both upper bounds below are nonnegative, so they also bound $w$.

$$
 w\le f(p),\qquad
 f(p)=\begin{cases}
 -\ln(1-p)/K & 0\le p\le 1/2,\\
 1+\ln p/K & 1/2\le p\le 1 .
 \end{cases}
$$

Both expressions give $1/2$ at the join. The first gives zero at an empty cell in a positive row.

---

## Why the weights fit on each line

**Step 2. Bound a row.** The shares in a positive row sum to one. First suppose that each share is at most one half. On this interval $f$ has second derivative $1/[K(1-p)^2]>0$. Thus the graph lies below the straight line through its endpoints $(0,0)$ and $(1/2,1/2)$. In particular $f(p)\le p$, strictly for $0<p<1/2$. Sum over the row to obtain $\sum w\le1$.

Otherwise there is exactly one share $p>1/2$. Denote the other positive shares by $q_1,\ldots,q_m$. Each is less than one half. Their sum is $1-p$. Then

$$
 \prod_{k=1}^m(1-q_k)\ \ge\ 1-\sum_{k=1}^m q_k=p.
$$

For no other shares the product is one. To add a share $q$ when the previous sum is $s$, multiply the previous lower bound by $1-q$. The result is $(1-s)(1-q)=1-s-q+sq\ge1-s-q$. The inequality is strict once there are two positive small shares. All factors stay positive. Take logarithms to get

$$
 \sum_{k=1}^m f(q_k)
 =-\frac1K\ln\prod_{k=1}^m(1-q_k)
 \le-\ln p/K=1-f(p).
$$

The weight of the large cell is at most $f(p)$. Thus the total again fits. An empty row has weight zero. Exchange the two alphabets to get the same conclusion for each column.

**A simpler comparison from the cells.** The proof bounded even the sum of the $f$ values on each row. Use that result on both rows and columns. Since $f$ is increasing, the alternative weight $v=f(c/\max(a,b))$ at each positive cell is the smaller of the two bounds. Use zero elsewhere. These weights also fit and $v\ge w$. This comparison needs the cells. The eight-input example below shows why $D$ alone cannot supply this comparison.

---

## How a matching attains at least the weighted sum

**Step 3. Replace fractions by choices.** Write $W$ for any nonnegative rectangular weight matrix with row sums $s_i$ and column sums $t_j$ at most one. Make a square matrix with one index for each row and each column. Write $\operatorname{diag}$ for a diagonal matrix and $W^{\mathsf T}$ for the transpose. Set

$$
 Q=\begin{pmatrix}
 \operatorname{diag}(1-s_i)& W\\
 W^{\mathsf T}&\operatorname{diag}(1-t_j)
 \end{pmatrix}.
$$

All entries are nonnegative. Every row and column sums to one. Here is the part of the [Birkhoff and von Neumann argument](https://arxiv.org/abs/1711.06818v1) that we need.

Select the largest possible number of positive entries with no shared row or column. Suppose a row remains free. From it, visit columns through positive entries. From a visited column return to its selected row, if any. Repeat until no new index is reached. A free column would give a shortest path of alternating unselected and selected entries. Switching their roles gains one selection. Thus all visited columns are paired with distinct visited rows, in addition to the initial free row. But the visited rows send their entire mass to those columns. More rows than columns cannot do so when all sums are one. This contradiction proves that the selection uses every row and column.

Let $\delta$ be the smallest selected entry. If $\delta=1$, the matrix already has one 1 per row and column and zeros elsewhere. Otherwise subtract $\delta$ at each selected entry and divide the matrix by $1-\delta$. This preserves the sum conditions and removes at least one positive entry. Repeating gives a finite weighted average of permutation matrices. Each upper right block is a partial matching. At least one such matching keeps as much mass as their average.

Apply this to $v$ and $w$. Since $1-w\le\ell/K$ at positive cells and $\sum c=1$,

$$
 e\le1-\sum cv\le1-\sum cw\le D/K .
$$

---

## When can the error reach the bound?

**Step 4. Necessity for equality.** Suppose $D=Ke$. Then the weight matrix with entries $w$ attains the best matching mass. Call a row or column full when its weights sum to one. Each positive cell touches a full row or column. Otherwise we could increase its weight slightly, keep the line sums at most one and obtain a better matching by Step 3.

Consider a full row. Every weight must equal its bound $f(p)$, since their sums are one and at most one respectively. If all shares are at most one half, strict convexity in Step 2 forces exactly two halves. At each half the first square in Step 1 must vanish. Thus $z=1-p=p$ and $b=c$. Each of the two columns ends at this row.

For a share $p>1/2$, equality in the second expansion forces $z=p$, again giving $b=c$. If $p=1$, this is a single isolated cell. If $p<1$, the strict product inequality in Step 2 allows only one smaller positive share. Its weight is positive. Move some of that weight to the larger cell. Its column contains no other positive cell and its weight is less than one. This move preserves feasibility and raises the weighted mass because the two masses differ. That contradicts optimality. A full column gives the same alternatives with the labels exchanged. This covers every positive cell.

**Step 5. Sufficiency and sharpness.** An isolated cell contributes no cost and can be matched completely. In a separate pair of equal cells, each costs $\ln 2$ and exactly half the mass can be kept. Add over the pieces. This gives $D=Ke$. One constant source and one fair bit give just such a pair with $e=1/2$. This excludes every larger coefficient and ends the proof.

The [Lean proof](audit/research/partition-agreement/PartitionProof.lean) checks the general inequality. A [second proof](audit/research/partition-agreement/PartitionLimit.lean) checks sharpness and a missing-normalization example. The equality classification above is a written argument.

---

## How much do the usual entropies tell us?

Let $H(X\mid Y)$ denote the mean negative log probability of the observed first label given the second. Its local term is $\ln(b/c)$. The reverse term is $\ln(a/c)$. Their sum averaged over the cells is [Meilă's variation of information](https://doi.org/10.1145/1102351.1102424), written $V$ here. One can also obtain it by subtracting both marginal entropies from twice the joint entropy.

Subtract the local cost $\ell$ from the sum of the two conditional terms. The difference is twice the informative synergy, the remainder after subtracting the shared and unique contributions from $-\ln c$.

$$
 V-D=2\sum c\ln\frac{ab}{cu}\ \ge\ 0,
 \qquad ab-cu=(a-c)(b-c)\ge0.
$$

Thus $D/K$ gives at least as tight an upper bound as $V/K$. The older error argument for $V$ needs no decomposition. For each column guess its most likely row. For each row guess its most likely column. Break ties once. The pairs where these guesses agree form a matching. Its failures lie in the union of the two error events.

For completeness let $m$ be the largest conditional probability in one such guess. When $m\le1/2$ each surprise is at least $-\ln m\ge K(1-m)$. The second inequality holds at one half and the difference has derivative $K-1/m<0$ below it. When $m>1/2$, merging all other labels can only reduce entropy. Binary entropy is concave. Between one half and one it lies above the chord $K(1-m)$, with $0\ln0=0$ at the endpoint. Average in each direction and add. This gives $e\le V/K$ by the [Hellman and Raviv error bound](https://www-ee.stanford.edu/~hellman/publications/07.pdf).

The new error comparison removes twice the informative synergy from the numerator. The proof of the improved bound was needed because simply subtracting a nonnegative amount from an upper bound can invalidate it.

---

## The same entropies can hide a lost distinction

Return to the four observations in $A$ and $B$. Each row and column distribution is $(1/4,1/4,1/2)$. Its entropy is $(3/2)\ln 2$. The joint entropy is $\ln 4$. Thus $V=2\ln4-3\ln2=\ln2$ and $V/K=1/2$ in both.

![The matching in two count tables and the error limits calculated from them.](audit/research/partition-agreement/figures/matching.svg)

To compute $D$, use counts instead of masses inside each ratio. The common denominator cancels. In $A$ all four ratios $u^2/(ab)$ equal 2. In $B$, in row order, they are $2,1,2,9/4$. For example, the last cell has $a=b=2/4$, $c=1/4$ and $u=3/4$. Average the logs by multiplying the ratios and dividing the log by four.

$$
 D_A=\tfrac14\ln16,\qquad D_B=\tfrac14\ln9,\qquad
 \frac{D_B}{K}=\frac{\ln9}{4\ln4}<\frac25 ,
$$

where the strict comparison follows from $9^5=59049<65536=4^8$. Thus the informative parts certify the limit in $B$. The same decision cannot be certified from just these entropies, since $A$ violates it. An upper bound above the limit gives no rejection by itself. A direct count in $A$ establishes failure.

---

## What remains unknown from the two unique parts?

**Equality and near equality.** Every error from zero through one half is possible at equality. Give one equal pair total probability $2e$ and give a separate single cell the rest. Omit a piece of zero mass. For larger errors there is no equality. The same straight line is still the best lower limit on $D$ if alphabet sizes can grow.

To see why, put uniform mass on an $n$ by $n$ block, where $n\ge2$ is an integer. A matching keeps at most $n$ of its $n^2$ cells and can keep that many. Each positive cell has ratio $(2-1/n)^2$. Given a desired error $0<e<1$, take $n$ large enough that $1-1/n\ge e$. Give the block total mass $h=e/(1-1/n)$ and put the rest on a separate singleton. Scaling a block does not change its local ratios. The error stays $e$ and

$$
 D=2h\ln(2-1/n)\ \longrightarrow\ e\ln4
$$

as $n$ grows. Every finite table has some positive cell to keep, so $e=1$ itself is impossible. This limiting argument is separate from the formal proof.

**The same $D$ need not mean the same error.** Give eight distinct inputs equal probabilities and merge them into groups. Each input has one output label. In a group of size $g$, the row mass is $1/8$ and the column and union masses are $g/8$. The first unique part is $\ln g$. The second is zero. Retain one input per group.

Groups of sizes $(4,1,1,1,1)$ give $D=(4/8)\ln4=\ln2$ and $e=3/8$. Four groups of two give $D=\ln2$ and $e=1/2$. Even both unique means together fail to determine $e$. The full memberships do. These examples also give different alternative weights in Step 2. The mean weight is $(1+f(1/4))/2$ in the first case and $1/2$ in the second.

---

## Can one robot record replace the other?

A robot transfers a part. Does the type of collision identify where the part ended up? [Seabra Lopes and Camarinha-Matos](https://sweet.ua.pt/lsl/pubs/CLI-1998-a-kluwer.pdf) report 47 transfer cases on pages 380–381 and 386. Learning problem 2 (LP2) records the event. Problem 3 (LP3) records the position class. These labels describe different facts. A dictionary tests whether they separate the same cases. It cannot turn a collision direction into a position measurement.

![A one-to-one pairing keeps 31 transfers. Allowing several events to predict the same position keeps 36. Each dot counts one transfer.](audit/research/partition-agreement/figures/robot-labels.svg)

**Check the pairing first.** Each [file](https://doi.org/10.24432/C5M89N) contains 15 samples per record. Each sample has three force and three torque readings. All $47\times15\times6=4{,}230$ integers agree in order. Rows 45 and 46 are identical within each file. Both have a back collision and a slightly moved part. Interchanging them leaves the counts unchanged. The shared cases and equal measurements were already reported [elsewhere](https://www.mdpi.com/2076-3417/16/21/10719). There are no independent trial identifiers. Keep both records. Never use these two files as independent tests.

---

## Which information should the robot log?

**One-to-one dictionary.** Select at most one cell per row and column of the preceding table. All counts are nonnegative, so any partial choice can be extended to four cells without losing a success. There are $5\times4\times3\times2=120$ full choices. In column order the largest counts are $20,5,4,2$. They sum to 31, an upper limit. OK needs normal, slight movement needs left and lost needs front. Of the three rows with four moved parts, only back remains. Thus exactly one pairing reaches 31. The next best keeps 30. The minimum error count is $47-31=16$. The pairing assigns a front collision to a lost part so that a back collision can use the moved column. This is a way to maximise total agreement. It is a poor account of a front collision considered alone.

**Position from event.** Allow the same answer in several rows. Take each row maximum. This keeps $20+4+4+3+5=36$. The error count falls to 11. The front row recovers two cases. The unpaired right row recovers three. Three rows now use the moved column.

**Event from position.** Select the largest count in each column. This keeps $20+5+4+2=31$. The moved column ties at four for front, back and left. The one-to-one optimum uses back. A fixed guess without the other field keeps 20 in either direction. All these rules cost one per wrong case. A different cost for losing a part requires a different calculation.

**How much does normal operation hide?** All 20 normal transfers have position OK, and no collision has that label. In the 27 collision records alone the one-to-one rule still misses 16. The free position lookup still misses 11. This subgroup was examined after inspecting the full table. Both rules were chosen and scored on these records. These are minimum errors on the table, with no estimate of future accuracy. No sensor signal was used to predict a future transfer.

**Implication.** If both descriptions are needed, preserve both. The labels alone establish this conclusion by counting. The [new calculation](audit/research/partition-agreement/robot/counts.json) tests a different use of the information bound on the next page.

---

## What does the new bound add on these transfers?

Write $N=47$. Let $r,s,k$ be a row, column and positive cell count. The count of cases with either label is $w=r+s-k$. For the cell with a front collision and a moved part, $r=6$, $s=15$, $k=4$ and $w=17$. Its four occurrences multiply the informative product by $(17^2/(6\cdot15))^4$. Form the product $P$ of $(w^2/(rs))^k$ over the positive cells. For the conditional entropy comparison form the product $Q$ of $(rs/k^2)^k$. Then

$$
 D=\frac{\ln P}{N}\simeq0.621096,\qquad
 V=\frac{\ln Q}{N}\simeq1.098104\quad\text{nats}.
$$

The project bound (statement G2) gives $Ne\le\ln P/\ln4$. For an integer error count, compare the rational products to integer powers. Here $4^{21}\le P<4^{22}$ and $4^{37}\le Q<4^{38}$. Thus G2 guarantees at most **21 errors**. The sum of conditional entropies guarantees at most **37** by this comparison. For every tolerance from 21 to 36 errors, only G2 of these two guarantees suffices. Neither tells us the dictionary.

**Use counts when possible.** The sorted row totals are $20,9,7,6,5$. The column totals, padded with zero, are $20,15,9,3,0$. Each pairing keeps at most the smaller total. At each integer height the number of pairs reaching that height is at most the smaller number of margins reaching it. Pairing in sorted order attains these separate limits. Thus the margins alone allow at most $20+9+7+3+0=39$ correct. This gives a lower limit of eight errors. For an upper limit, give each cell weight $k/\max(r,s)$. Row and column sums are at most one. The matching argument above gives a pairing that keeps at least $\sum k^2/\max(r,s)=2969/105>28$ cases. It keeps at least 29, so at most 18 errors remain. Direct enumeration gives exactly 16. Both calculations need more data than G2.

**Rust implementation and computational cost.** The [client](audit/research/partition-agreement/read.rs) checks categorical shared exclusions with the two recorded columns. The error calculation uses small tables and exact products offline. [Inputs, alternatives and replay](audit/research/partition-agreement/robot/RESULTS.md). No runtime comparison is claimed.

---

## Did the simulator preserve each spike train?

A **spike train** is an ordered list of firing times, including repeated times. A controller may respond differently to spikes from different cells. A correct total count cannot check the channel assignments. The [NEST and MUSIC study](https://github.com/sepahead/NCP/tree/479ae410bc30695eb531def32239f5ed33eb0a09/benchmarks/nest-campaign/music-threads) already compared complete trains in each simulation. We now compare what two smaller summaries reveal. This is a new analysis of the same records.

The [Brunel network implementation](https://github.com/sepahead/NCP/blob/479ae410bc30695eb531def32239f5ed33eb0a09/benchmarks/nest-campaign/harness/networks.py) uses 800 excitatory and 200 inhibitory integrate-and-fire cells. Each cell receives 80 excitatory and 20 inhibitory recurrent connections plus a Poisson drive. NEST 3.10.0 simulated two seconds in steps of 0.1 milliseconds. MUSIC 1.2.1 transferred events at one millisecond intervals. This exchange used no NCP messages.

For each of 1, 2, 4 and 8 threads, use eight simulator seeds from 20261025 to 20261032. Connect the cells separately or with one list. The two forms gave equal records for each setting. Keep all 64 records. Do not count the two forms as independent evidence. Changes in thread count can change the simulated activity. Compare the receiver only with the recorder in the same run.

**Example.** Seed 20261025 with four threads gave 116,858 recorded spikes and 116,888 received. Match equal times on the same channel up to the smaller multiplicity. Only 29,833 match. There are 87,025 missing and 87,055 extra. Their difference is just 30.

Number channels from zero through 999. In all records with $t$ threads the train received on channel $i$ was the local train on channel

$$
 t\lfloor i/t\rfloor+t-1 .
$$

Here $\lfloor\cdot\rfloor$ rounds down. Thus for $t=4$ the first four channels all carried the local train of channel 3. This describes the observed pattern. It does not identify a fault in a particular component.

---

## Which summary detects the loss of whole trains?

Choose one channel uniformly. Its local and received trains define the categorical variables $X$ and $Y$. The 1,000 local trains are distinct in every run. Let $G$ count channels with the same received train as the chosen channel. Then $a=c=1/1000$, $b=u=G/1000$. Write $\mathbb E$ for the average over channels. The local unique terms are $\ln G$ and zero. One matching can keep exactly one label per receiver group. A group of size $g$ contributes $g$ copies of $1/g$ to the sum of those reciprocals. Hence

$$
 D=\mathbb E[\ln G],\qquad e=1-\mathbb E[1/G]\le1-\exp(-D).
$$

Indeed $x\mapsto\exp(-x)$ is convex. Its mean at $\ln G$ is at least its value at the mean. This bound uses the distinctness of the local trains. Here all groups have the same size $t$, so equality holds. Each row of the following table applies to all eight seeds and to both connection forms. The variation $V$ equals $D$ because each row has just one positive cell.

| Threads | Different trains received | $D$ in nats | General $D/\ln4$ | Actual $e=1-1/t$ |
|---:|---:|---:|---:|---:|
| 1 | 1,000 | $0$ | 0 | 0 |
| 2 | 500 | $\ln2$ | 1/2 | 1/2 |
| 4 | 250 | $\ln4$ | 1 | 3/4 |
| 8 | 125 | $\ln8$ | 3/2 | 7/8 |

**Neither expression is always smaller.** The curve $1-\exp(-D)$ is strictly concave. It meets the line $D/\ln4$ at zero and $\ln2$. It lies above that line between the two points and below it for larger $D$. With four distinct inputs and group sizes 2, 1, 1 the actual error and G2 limit are $1/4$. The exponential limit is $1-1/\sqrt2$, about 29.29%.

The general bound gives no useful restriction at four or eight threads. Counting distinct trains suffices here. Even $e=0$ guarantees only a translation. Rotate an intact list by one position. All 1,000 channel assignments are then wrong, yet each train has a unique partner and $D=e=0$. Preserve literal channel identifiers when the controller depends on them.

---

## Silence can win even when the channel has information

Take a uniformly chosen channel and one of 2,000 successive one millisecond intervals. Include the right endpoint and exclude the left. Set $X=1$ for any recorded spike and $Y=1$ for any received spike in this interval. Otherwise use zero. At four threads and seed 20261025 the two million pairs give the counts below. The [table calculation](audit/research/partition-agreement/trains.py) checks bins in two ways. Time and multiplicity within a bin are lost.

| Recorder | Received zero | Received one | Total |
|---|---:|---:|---:|
| Zero | 1,801,372 | 81,770 | 1,883,142 |
| One | 81,740 | 35,118 | 116,858 |

**Two choices of rule.** To reproduce the recorded bit using a one-to-one translation, keep the bit or reverse it. These make 163,510 and 1,836,490 errors respectively. With no translation constraint we can also always output zero or always output one. These make 116,858 and 1,883,142 errors. The constant zero rule wins for equal costs, despite missing every active bin.

**Why the cost matters.** A received one raises the fraction of active bins from $116858/2000000$ overall to $35118/116888$. Even so, fewer than half are active. Charge one unit for each false alarm and $d\ge0$ for each missed active bin. Passing the received bit costs $81770+81740d$. Silence costs $116858d$. Thus passing the bit beats silence exactly when

$$
 d>81770/35118\ \simeq\ 2.33 .
$$

At equality these two choices tie. This is a comparison of two fixed rules. For a large enough miss cost it pays to call even a received zero active. The threshold for that change is $1801372/81740$. The cells alone give both thresholds. No controller was trained or tested on a future run.

---

## What changes across the eight seeds?

For a uniform channel and interval, the better permutation always keeps the activity bit. Reversing the bit makes errors on more than half of all pairs. The best unrestricted binary rule keeps the bit at one and two threads. It always predicts silence at four and eight. These preferences hold separately in every run at equal error costs.

![Two resolutions of spike delivery. The ranges give the lowest and highest miss fractions over eight seeds at each setting with errors.](audit/research/partition-agreement/figures/spike-agreement.svg)

| Threads | False alarms | Misses | Active bins missed | $e$ | $D/\ln4$ | $V/\ln4$ |
|---:|---:|---:|-------:|---:|---:|---:|
| 1 | 0 | 0 | 0% | 0 | 0 | 0 |
| 2 | 54,687 | 54,702 | 46.80% | 0.05469 | 0.16721 | 0.23676 |
| 4 | 82,032 | 82,049 | 70.23% | 0.08204 | 0.23544 | 0.29462 |
| 8 | 95,766 | 95,771 | 81.97% | 0.09577 | 0.26664 | 0.31284 |

These are arithmetic means of eight run values for either connection form. Counts are rounded to the nearest integer. The miss fraction uses active bins. The error $e$ uses all bins. The [records](audit/research/partition-agreement/observed.json) give each value, sample standard deviation, median and range. They describe the runs. Bins and channels are dependent.

The sharper general bound improves on $V/\ln4$ in the three settings with errors. Both bounds exceed the observed loss. Neither measures the risk of missing an active interval.

---

## Which parts did the checks establish?

**All finite alphabets.** The [fixed statement](audit/research/partition-agreement/PartitionModel.lean) quantifies over finite row and column types with decidable equality. It uses nonnegative real weights summing to one. For each table it states the existence of a permutation of the disjoint union of those types. Retain the edges that go from a row to a column. This is a matching. If its mass is $m$, the program checks $K(1-m)\le D$. Maximizing the retained mass can only reduce the left side.

[Lean 4.34.1](audit/research/partition-agreement/replay.py) rechecked the local proof modules. The 15 named theorems include intermediate steps, a fair-bit obstruction to every larger coefficient and the zero table that fails without normalization. The proof terms use propositional extensionality, classical choice and the quotient axiom. An added axiom failed the reader's test even though Lean accepted the declaration. This proof does not test data or certify floating-point arithmetic. The interpretation of the informative terms and classification of all equality cases are written arguments.

**A separate finite calculation.** For integer counts with total $n>0$, write $k$ for a positive cell count, $a,b$ for its marginal counts here, and $m$ for the largest number of matched observations. Then $e=1-m/n$. Multiply by $n$ and exponentiate the bound to obtain the equivalent test

$$
 \prod_{\text{positive cells}}\left(\frac{(a+b-k)^2}{ab}\right)^k
 \ \ge\ 4^{n-m}.
$$

The [exact comparison](audit/research/partition-agreement/check.py) uses fractions. It keeps all tables with totals 1 through 9, including zero cells. The shapes $2\times2$, $2\times3$ and $3\times3$ give 714, 5,004 and 48,619 tables. The counts at equality were 124, 402 and 1,935. Each agreed with the classification. The grid also checks the comparison with $V$. Enumeration cannot supply the general proof.

---

## Rust implementation and computational cost

The [study client](audit/research/partition-agreement/read.rs) expands a table to three integer columns of shape $n$ by one. It calls `pid_core::stable::categorical::discrete_sxpid2`. No experimental feature is required. The small grid uses a constant target and then the joint label. The train and activity comparisons use a constant target. They check the informative parts and require the signed parts to vanish to tolerance. These are checks on the [categorical implementation](crates/pid-core/src/sxpid.rs). The matching bound and optimization are separate from that API.

With fixed column widths, input storage is linear in $n$. Ordered counting takes at most order $n\log(n+1)$ comparisons. If $s$ distinct triples occur, the event scans for two sources take at most order $s^2$ work. Pointwise storage is linear in $s$. For the train labels $n=s=1000$. For the bits $n=2000000$ and $s\le4$. The API estimates work before finding $s$, allowing $s=n$.

**Two refusals.** The bit comparison first exceeded the default byte ceiling. Raising just that ceiling left the operation limit in force. The offline client requires both refusals, then uses `discrete_sxpid2_with_budget` with the exact estimates for these inputs. It permits 2,256,004,800 bytes and 128,001,498,001,088 operation units. These are conservative estimates. The test stops on any further refusal, timeout or incomplete result. No timing is reported.

The grid compares all 238,788 occupied cells per target and the means. The absolute tolerance is $10^{-11}$ nats. A mathematically zero informative synergy rounded to about $-1.39\cdot10^{-17}$ nats in one mean. No sign was clipped. The exact product test avoids that decision error. This evidence does not establish rounding guarantees, performance on other networks or a better method of transmission. [Study and replay](audit/research/partition-agreement/README.md) · [Review](audit/research/partition-agreement/REVIEW.md)

---

## Does a second reading improve a forecast?

A recorder measures fluorescence in a fish. It has a recent reading and an older one. A second recorder measures the response of a person to a picture. It has two readings from the same visit. **Which observations should each recorder keep?** There are three different decisions.

1. Does a forecast that uses both readings have lower loss on later observations than a forecast that uses only one?
2. Can a single number preserve both inputs? If it can, is that number also a good probability?
3. If the receiver makes one decision with fixed costs, could the sender transmit just that decision?

**The answers can differ on the same recordings.** In one fish, the pair beat the recent reading in 42 of 64 comparisons. In 32 of those 42, the pooled forecast failed to beat the recent reading. Yet in every one of these 32 comparisons the receiver could have recovered both input bits from that probability. In the human recordings a positive average shared information occurred even when the pair lost to both single readings.

**What did we add?** [Makkeh, Gutknecht and Wibral](https://arxiv.org/abs/2002.03356v5) define the categorical matching event and its signed information. Their definition already supplies the information calculation below. The project relates this number to the loss of a forecast, tests which actions survive storage and checks those distinctions on these recordings. The training rules, tests on later runs and rounding analysis are project choices. Direct counts give every comparison here.

These are two small exploratory studies. They do not compare the best available imaging systems. The measured signals are real-valued. The information calculations concern **binary readings obtained after a threshold**. No continuous density, differential entropy or continuous PID estimator occurs here. The threshold removes differences within each bin. We did not test how much these differences could help predict the target.

---

## How to read one row

Use a separate table for each fish condition and trace group, or for each person, pair of signals, time window and choice of images. A row is one eligible observation. All rows in a table have equal weight. Use the same rows for the methods being compared.

Let $X$ and $Y$ be the first and second binary readings. A bit is 1 above a cutoff and 0 otherwise. Let $T$ be a binary target. The target is high fluorescence on the next volume, or an intact face in the picture that was shown. Use the order $00,01,10,11$ for the input pairs. At each pair give the number of zeros of $T$ first and then the number of ones. For instance, the following training counts refer to the first trace group in the gain condition of the fish study.

| Observed pair | 00 | 01 | 10 | 11 |
|:--------------|---:|---:|---:|---:|
| Target 0 | 143 | 34 | 11 | 39 |
| Target 1 | 29 | 12 | 31 | 147 |

For a query $(x,y)$ select the rows that qualify. The **pair** rule requires both inputs to match. The **either** rule requires $X=x$ or $Y=y$. Count a row that satisfies both conditions once. The single rules match only one specified input. The rate rule uses all rows. For each rule let $m$ be its selected training count and $h$ the number of target ones in it. Estimate the probability of 1 by $(h+1)/(m+2)$. This adds one case of each target value. An empty group gives $1/2$.

For query 01, the pair gives $13/48$. Matching either input excludes only 10. The selected total is $446-42=404$ and the selected ones number $219-31=188$. The result is $189/406=27/58$. The two calculations answer different questions. Neither uses the outcome to select rows.

---

## What does a better forecast mean?

Let $p$ be the probability reported for target 1. Put $b=p$ when the observed target is 1 and $b=1-p$ otherwise. Log loss is $-\ln b$ nats. The squared error is $(p-t)^2$ for the actual target $t$. A smaller mean is better. Every fitted probability above is strictly between zero and one.

For $n$ later rows, number the four input pairs by $i=0,1,2,3$ in the order on the previous page. Let $u_i$ and $v_i$ count zeros and ones of the target on these rows. Let $p_i$ denote the fitted probability at pair $i$. The mean log loss $L$ and the probability product $Q$ satisfy

$$
Q=\prod_{i=0}^3(1-p_i)^{u_i}p_i^{v_i},\qquad
L=-\frac{\ln Q}{n},\qquad n=\sum_{i=0}^3(u_i+v_i).
$$

A larger $Q$ gives a smaller loss on the same rows. The comparison uses exact fractions. It is an arithmetic identity. It assumes no statistical independence. A printed mean across tables gives each table the same weight. In contrast, the reported total numbers of errors add the actual counts.

**One action.** Predict 1 if $p>1/2$. Count a false alarm for predicting 1 on a zero and a miss for predicting 0 on a one. This threshold minimizes expected mistakes if $p$ is the true conditional probability and mistakes cost the same. A fitted probability need not have this property. Compare both constant actions. Also count ties as ones in a separate calculation.

An increasing threshold must give an action at least as large for a higher report. A lookup can use any order. Both must give the same action for equal reports. A single bit can always store one fixed action if the sender sees both inputs. A later change of costs can require more information.

---

## Which part of the comparison comes from PID?

For this page only, use the empirical distribution of **one** table. Use no added counts. For a positive row type $(x,y,t)$ write $A$ for the event $X=x$ and $B$ for $Y=y$. Write $C=A\cup B$. Let $P$ denote the relative frequency in the table. Let $r_E(t)=P(T=t\mid E)$ for $E=A,B,C,A\cap B$. Every denominator and every probability of the observed outcome is positive. Define $r_0(t)=P(T=t)$. Omit unobserved row types.

For any of these rules, write $L_E$ for the mean of $-\ln r_E(t)$ over the actual queries and outcomes. Write $L_0$ for the corresponding loss at $r_0$. An expectation below means this same average. In [categorical shared exclusions, equations 6–8 and 13](https://arxiv.org/abs/2002.03356v5), the signed average shared term $R$ in nats is

$$
R=\mathbb E\ln\frac{r_C(t)}{r_0(t)}=L_0-L_C.
$$

Put $I_X=L_0-L_A$, $I_Y=L_0-L_B$ and $I_{XY}=L_0-L_{A\cap B}$. These are the empirical mutual informations with the target. For two inputs subtract $R$ from $I_X$ and $I_Y$ to get the signed unique terms $U_X,U_Y$. The remaining term $S=I_{XY}-R-U_X-U_Y$ is the signed synergy. Thus

$$
L_A-L_{A\cap B}=I_{XY}-I_X=U_Y+S,\qquad
L_A-L_C=R-I_X=-U_X.
$$

The first difference is the conditional mutual information of $Y$ with $T$ given $X$. It cannot be negative. The second can have either sign. These equalities concern the same empirical table. They supply **no ordering of fitted losses on later rows**. In particular, $R>0$ only compares the empirical either rule with the empirical target rate.

---

## When is it safe to discard the inputs?

Fix the training table. Let $q_i$ be the fitted either probability at pair $i$. For a chosen precision let $d_i$ be the value sent. It can be $q_i$ itself. The decoder knows the table and the rounding rule. The cost comparison counts only the message. It omits measurement, training, table identity and decoder storage.

A decoder can reproduce a desired value $a_i$ on **all four inputs** exactly when $d_i=d_j$ implies $a_i=a_j$ for every $i,j$. Necessity follows because the decoder sees one value. For sufficiency, store the common answer for each value. Test the pair forecast and each pair action separately.

A different test asks what can be learned from the observed evaluation rows. Put $n_i=u_i+v_i$ and use only $n_i>0$. Let $s_i=v_i/n_i$. For a message $d$, define $\bar s(d)$ by adding the ones and totals over its inputs before dividing. Write $H(w)=-w\ln w-(1-w)\ln(1-w)$, with $0\ln0=0$.

At any frequency $w$ the mean log loss of reporting $z$ is $-w\ln z-(1-w)\ln(1-z)$. Its derivative for $0<z<1$ is $(z-w)/[z(1-z)]$. Hence the minimum is $H(w)$ at $z=w$, including the two constant cases by limits. A zero probability for an observed event gives infinite loss.

The smallest loss with the message minus the smallest loss with both inputs is therefore

$$
\frac1n\sum_{i:n_i>0} n_i[H(\bar s(d_i))-H(s_i)].
$$

It is nonnegative. The pair decoder can use the best message decoder. Equality requires identical frequencies within each occupied group because each minimum is unique. The difference between the **literal** loss and the message minimum measures a separate cost. Both minima use evaluation outcomes. Neither is a forecast that was available in advance.

---

## The calcium recording and the time split

[Lueckmann and colleagues](https://arxiv.org/abs/2503.02618v1) recorded calcium fluorescence in a larval zebrafish. Use their [released traces](https://zapbench-release.storage.googleapis.com/volumes/README.html) from 30 September 2024 under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). The original array has 7,879 volumes at intervals of 914 milliseconds and 71,721 traces. A trace represents a segmented region thought to contain a cell body. Its value measures a dimensionless change relative to baseline. It is not a spike count.

Take the first 512 columns in stored order. For each integer $j=0,\ldots,7$, average columns $64j$ through $64j+63$ at each time. These groups have no assigned anatomical meaning. This analysis changes the task. The original benchmark predicts many traces over 32 time steps.

Follow the [release boundaries](https://github.com/google-research/zapbench/blob/7347b3b21a3f332e281b774c945f1505dd966abf/zapbench/constants.py), starting at zero. The first indices of the nine conditions, followed by the end, are

$$
0,\ 649,\ 2422,\ 3078,\ 3735,\ 5047,\ 5638,\ 6623,\ 7279,\ 7879.
$$

Skip condition 3, reserved by the benchmark. For each other condition remove its first and last volume. If $b$ volumes remain, leave the last $\lfloor b/5\rfloor$ aside. Use the preceding $\lfloor b/10\rfloor$ for evaluation and the rest for training. The floor is the greatest integer at most its argument.

For the first condition, gain, $b=649-2=647$. Leave 129 aside. This gives 454 training and 64 evaluation volumes. Start a fresh history of eight volumes within **each** part. Thus this condition gives 446 training and 56 evaluation targets per group. No earlier training volume supplies an input to an evaluation window.

---

## A prediction one volume ahead

For one group and condition let $z_t$ be its mean at volume index $t$. Let $c$ be the median of all training values in this series. For an even number of values take the mean of the two middle entries in sorted order. For each eligible $t$ use the indicator $1\{E\}$, which equals one when $E$ holds and zero otherwise.

$$
X_t=1\left\{\sum_{i=1}^{4}z_{t-i}>4c\right\},\qquad
Y_t=1\left\{\sum_{i=5}^{8}z_{t-i}>4c\right\},\qquad T_t=1\{z_t>c\}.
$$

Thus $X_t$ is recent, $Y_t$ is older and $T_t$ concerns the next volume. A further single input uses $1\{z_{t-1}>c\}$. Every step advances by one volume.

| Condition | Training targets | Later targets |
|:----------|-----------------:|--------------:|
| Gain | 446 | 56 |
| Dots | 1,232 | 169 |
| Flash | 451 | 57 |
| Turning | 909 | 123 |
| Position | 406 | 50 |
| Open loop | 681 | 90 |
| Rotation | 451 | 57 |
| Dark | 412 | 51 |
| Total per group | 4,988 | 653 |

The eight groups give 39,904 training and 5,224 evaluation windows. There are only 653 distinct evaluation times. Adjacent windows share eight volumes. The [original processing, Appendix B](https://arxiv.org/abs/2503.02618v1) uses a 128-step median filter for registration offsets and a 400-step baseline calculation. A split of the released traces cannot ensure separate raw inputs or availability in real time. This is an offline comparison on one animal. No estimate of sampling variation or effect of an intervention follows.

---

## A literal forecast can waste an intact code

![Which forecasts beat the recent bit on the same observations? Both forecasts use the two readings. The pair requires both to match. The pooled rule accepts either. Each cell represents one condition and trace group.](audit/research/recorded-imaging/figures/trace-forecast.svg)

**Read a row.** The turning condition gave eight wins for the pair over the recent bit. In all eight cases the either forecast was worse than the recent forecast. In the rotation condition both forecasts won in four groups. There was no tie with the recent forecast in these 64 comparisons.

**What did we lose?** In all 32 cases marked P the four exact either probabilities were distinct. The decoder could identify the two input bits and recover their fitted forecast from a table. Treating the number as a probability imposed a cost that a different lookup could avoid. Distinct numbers do not have to occur in the right order for a threshold rule. A full table of counts and the fitted rule suffice for this test.

---

## A gain can disappear in either direction

Use group 0 in the turning condition. The columns below are ordered input pairs, recent bit first.

| Sample and target | 00 | 01 | 10 | 11 |
|:------------------|---:|---:|---:|---:|
| Training 0 | 362 | 53 | 2 | 34 |
| Training 1 | 37 | 2 | 57 | 362 |
| Evaluation 0 | 55 | 8 | 0 | 3 |
| Evaluation 1 | 6 | 0 | 8 | 43 |

For 01 the pair predicts $(2+1)/(53+2+2)=1/19$. Recent alone gives $(37+2+1)/(362+53+37+2+2)=5/57$. Matching either drops 10 and gives $(37+2+362+1)/(909-59+2)=67/142$. All eight later outcomes at 01 are zero. The three contributions to total log loss there are $-8\ln(18/19)$, $-8\ln(52/57)$ and $-8\ln(75/142)$, respectively.

Use all four columns in the probability product. Mean loss is 0.257735 for the pair, 0.262055 for recent alone and 0.367074 for either match. On the evaluation table itself, shared information is 0.325357 nats. The older unique term is $-0.139766$ and synergy is 0.150108 nats. Their sum gives approximately 0.010342 nats of conditional information. This is different from the fitted gain $0.262055-0.257735=0.004320$.

**A counterexample.** For gain, group 0, the later zero counts are $(37,4,0,2)$ and the one counts are $(4,0,4,5)$. The training counts appeared earlier. Conditional information is 0.025331 nats. Yet pair loss is 0.372534 against 0.367468 for recent alone. Of the 52 positive conditional values, 30 accompanied a gain and 22 a loss.

---

## A fitted gain with no variation in the readings

In the other 12 comparisons, only one input pair occurred during evaluation. In dots, group 0, all 169 later inputs were 11. The target was zero 4 times and one 165 times. All mutual informations and signed atoms were zero. There was no variation in the inputs with which to distinguish the two outcomes.

The two training rules gave different probabilities even for this one pair. At 11 the pair gave $469/549$ and recent alone gave $509/621$. To compare, substitute each value for $p$ in

$$
-\frac{4\ln(1-p)+165\ln p}{169}.
$$

Both probabilities are below $165/169$. The derivative on the earlier loss page is negative below that value. The larger forecast, from the pair, therefore did better. In all 12 one-pair cases the pair won. This cannot show that the extra input separated any two evaluation outcomes within those cases.

**A different failure.** In open loop, group 5, the either forecasts for 01 and 10 were both $1/2$. Yet the pair forecasts were $29/67$ and $3/7$. They are different but both give action zero. A lookup can recover all four actions. It cannot recover both fitted probabilities at the shared value.

For these same two inputs the later counts were $(7,4)$ and $(4,7)$ in zero, one order. Pooling them gives a rate of $11/22$. Of 90 evaluation rows, 22 are in this group. The resulting increase in minimum mean loss is

$$
(22/90)\,[\ln 2-H(4/11)]=0.009207\ \text{nats per row, approximately}.
$$

The literal either forecast nevertheless beat the fitted pair, 0.607681 against 0.639882. A limitation of the best possible lookup and the performance of two fitted forecasts answer different questions.

---

## Rounding need not preserve an action

![The sender rounds a probability that pools either matching input. Each receiver knows the training table. Check whether it can recover the action from the pair forecast on all four queries.](audit/research/recorded-imaging/figures/stored-action.svg)

For the first group in gain the two middle pair forecasts are $13/48$ and $8/11$. They require opposite actions. The two corresponding either reports, $27/58$ and $104/201$, lie on opposite sides of one half but inside $(0.45,0.55)$. One decimal place merges them. Whole-number rounding separates them. Count all four inputs even if one does not occur during evaluation. Round directly from each exact fraction to the nearest value, taking an even last digit at equality.

This is possible because these two partitions of the interval are **not nested**. The bin for 0.5 crosses the whole-number boundary. Under a genuine refinement, the coarser value is a function of the finer one. Then every decision based on the coarser value remains available by composition. The 51 examples above concern these two particular rounding rules and one fixed action. No claim concerns arbitrary encoders or an optimal compression rate.

---

## When the extra decimal place helps

Check the converse on the same 64 fish comparisons. In each, a receiver knows the four input pairs and the complete fitted table. It needs one action for each stored report. Take the action to be one when the fitted pair probability exceeds one half and zero otherwise.

| Which precision allows a lookup for every input? | Comparisons |
|:-----------------------------------------------|------------:|
| Only whole numbers | 51 |
| Only tenths | 3 |
| Both | 4 |
| Neither | 6 |

In the first row, 40 of the 51 comparisons still contain a conflicting pair when restricted to the inputs that occurred in validation. The other 11 conflicts concern possible inputs that did not all appear together. The number 51 does not count new errors on the validation rows.

**A counterexample in the other direction.** Use `z57`, the eighth group in the position condition. These are the [four queries](audit/research/recorded-imaging/zebrafish/counts.json).

| Input | Required action | Either forecast | Whole | Tenths | Later rows |
|:------|----------------:|----------------:|------:|-------:|-----------:|
| 00 | 0 | $59/242$ | 0 | 0.2 | 12 |
| 01 | 1 | $177/376$ | 0 | 0.5 | 6 |
| 10 | 1 | $91/188$ | 0 | 0.5 | 9 |
| 11 | 1 | $183/232$ | 1 | 0.8 | 23 |

Here the whole-number code zero would have to give both actions. Tenths work because the two inputs merged at 0.5 both need action one. This is the same check in both directions. The original matching definition gives a probability. The extra calculation tests whether its rounded code still identifies the requested action.

---

## The result depends on the loss

The table gives equally weighted means over 64 comparisons. Log loss is in nats per target. The last two columns add errors over 5,224 rows. A tie predicts zero.

| Forecast | Log loss | Squared error | False alarms | Misses |
|:---------|---------:|--------------:|-------------:|-------:|
| Fitted rate | 0.693543 | 0.250198 | 743 | 2,313 |
| Last bit | 0.483692 | 0.154192 | 417 | 418 |
| Recent | 0.471142 | 0.148191 | 394 | 397 |
| Older | 0.548837 | 0.182280 | 548 | 564 |
| Pair | 0.461758 | 0.145139 | 388 | 407 |
| Either | 0.496455 | 0.158504 | 369 | 433 |
| Fitted bit | 0.469280 | 0.147620 | 395 | 400 |

**One stored bit.** Consider all assignments of the four queries to two values. Swapping the values leaves the forecasts unchanged after a refit. Fix 00 at zero. Number the eight remaining choices from 0 to 7, with weights 1, 2 and 4 for setting 01, 10 and 11 to one. Minimize empirical log loss on training with no added counts. Break ties by the smallest index. Then fit with one count added to each target in each bin. Against recent alone this won 5 times, tied 57 and lost twice on later rows.

The pair beat both individual intervals in 39 cases. Yet it made $388+407=795$ mistakes against 791 for recent. Calling the 18 ties ones gives $394+395=789$. Always reporting zero or one makes 3,010 or 2,214 mistakes.

**A real-valued target.** For absolute error in $z_t$ the recent four-volume mean gave 0.003271, the last value 0.003569 and the overall training median 0.006186. Training medians by recent bit or by pair gave 0.004562 or 0.004445. Use training target rows with a complete history and the overall median for a missing bin. Keeping a real number helps in this comparison.

---

## Does a second measurement help identify an intact face?

[Wakeman and Henson](https://doi.org/10.1038/sdata.2015.1) recorded responses to familiar faces, unfamiliar faces and scrambled images. The participants judged symmetry. Here the task is different. Given the recorded signals after a presentation, estimate the probability that the picture was intact. Use $T=1$ for both types of intact face and $T=0$ for a scrambled picture. This is classification after the picture, with no inference about identity, recognition, diagnosis or learning.

Use the first five identifiers, 01 through 05, in [OpenNeuro ds000117, version 2.0.0](https://github.com/OpenNeuroDatasets/ds000117/tree/74fb8db3352f0cf425f11ebeba6c7a2aa1974c0e). The release retained 16 of 19 people. This is a fixed small sample. The participants had separate visits for the two recording methods. The visits can use different photographs of the same people. Never pair trials across visits.

**First visit type.** Use simultaneous electroencephalography (EEG), the electrical recording, and magnetoencephalography (MEG), the magnetic recording. Fit on runs 1–4. Evaluate on runs 5–6. There are 2,947 training presentations and 1,478 later ones in all.

**Second visit type.** Use two regions of the same functional magnetic resonance imaging (fMRI) volume. Fit on runs 1–6. Evaluate on runs 7–9. Use the structural magnetic resonance imaging (MRI) scan in a separate check. Neither visit label specifies which visit came first.

For each person, recording method and time window compute one scalar per source and trial. Fit the median of each scalar on training presentations. Code the scalar as 1 only above its own median. Analyse all initial, immediate repeat and delayed repeat presentations together. Also repeat the entire fit and evaluation on initial presentations alone. Exclude button events. Never fit one person with data from another.

---

## Which sample starts a trial?

At 1,100 samples per second a one-sample timing error is about 0.91 milliseconds. The electrical and magnetic recordings have a digital channel called STI101. Index samples from zero in each file. Retain the low eight bits of the channel. The two permitted button flags have values 256 and 4,096. They can coincide with a stimulus. The codes in the order initial, immediate repeat and delayed repeat are 5, 6, 7 for familiar, 13, 14, 15 for unfamiliar and 17, 18, 19 for scrambled images.

**First failure.** In person 01, run 1, the first event record gives 26,627. Code 13 starts at 26,590. Their difference of 37 samples is about 33.64 milliseconds. This is close to the 34 millisecond delay in the paper. We required exactly 37 on every event. This tests the relation between the event table and the channel. It cannot establish optical onset.

**Second failure.** Counting every change to a nonzero code as a new onset failed on 12 of 30 runs. For example, in person 02, run 3, a value 5 occurred for one sample at index 490,011 between 13 and 0. Code 5 is itself legal. Dropping only unfamiliar codes would not help.

**Revised check.** Require zero on both sides of each pulse. Within it require a constant code for 825 to 1,210 samples. At either edge allow at most one other nonzero sample. Its set bits must be a strict subset of the sustained code. Use the first full code as the start for timing. Starts must differ by at least 2,750 samples. These limits are study choices after inspecting timing, with no guarantee about the instrument.

All 4,425 presentations matched in order with the 37-sample shift. Nine starts coincided with buttons. The check found seven leading and eight trailing exceptions. It cannot distinguish an extra one-sample message from a partial transition.

---

## How to measure a response

Each run had 70 good electrical channels in volts and 102 good magnetometer channels in tesla. Keep each modality separate. Match the names, units and status with the recording. Exclude the channels for eyes and heart, other sensor types and the digital channel. Use the released calibration. Apply no extra time filter or fitted correction.

Call the full-code onset $g$. Use offsets from $g$. The interval $[a,b)$ contains samples $g+a$ through $g+b-1$. For a channel $j$ take the mean of its 88 values on $[181,269)$ minus the mean of its 110 values on $[-110,0)$. Write this difference as $d_j$. Relative to the **event table**, subtract 37 from both endpoints of both windows. The first window becomes $[144,232)$, about 131 to 211 milliseconds after the listed event. Do not shift it again.

Let $m$ be the channel count for one modality. Compute

$$
\bar d=\frac1m\sum_{j=1}^m d_j,\qquad
v=\sqrt{\frac1m\sum_{j=1}^m(d_j-\bar d)^2}.
$$

This measures variation across channels in their changes. Adding the same change to all channels leaves $v$ unchanged. It retains the original units. The first bit $X$ comes from the electrical $v$ and the second $Y$ from the magnetic $v$. The signals can include movement, eye activity and other sources. The statistic does not identify a brain region or a particular waveform.

**Earlier comparison.** Use $[-220,-132)$ minus $[-330,-220)$ with the same calculation and a fresh training median. **Timing comparison.** Repeat using the first nonzero sample in place of $g$. Only the seven leading exceptions can move a window. A change to a training value can also move the median for other trials. Refit each table before comparing labels.

---

## Two boxes in a functional MRI volume

For each run use the 208 stored volumes of the blood oxygen level dependent recording. The conversion already removed two volumes. Use stored indices from zero. The grid has $64$ by $64$ by $33$ voxels. Reorder the first axis to increase toward the right. The next axes increase toward the front of the head and upward. Keep the header orientation and tilt without interpolation. We do not register this grid to an anatomical template or correct movement.

For a zero-based index $i$ along an axis with $m$ entries, its centre fraction is $(i+1/2)/m$. Keep centre fractions in $[0.10,0.35)$ along the second axis and $[0.25,0.75)$ along the third. Along the first use $[0.20,0.50)$ for box 1 and $[0.50,0.80)$ for box 2. Thus each box has $19\cdot16\cdot17=5168$ voxels. Take their mean recorded intensity in scanner units.

In the original stored array the first-axis index ranges are $[32,51)$ for box 1 and $[13,32)$ for box 2. Reverse each range to compare with the reoriented readings. Use $[6,22)$ and $[8,25)$ on the remaining axes. Both calculations give the same voxels and means.

**Same indices need not mean the same anatomy.** The header gives 3 millimetres on both in-plane axes. The spacing on the third axis is 3.75 millimetres for 01 and 05 and approximately 3.90 for 02, 03 and 04. Neither an equal voxel count nor the header direction ensures equal physical coverage or the presence of brain tissue in every voxel. Responses in these boxes do not locate the source of a signal.

---

## Which four MRI volumes enter the comparison?

Let $a$ be a listed onset in seconds from the start of the stored series. Volumes start two seconds apart. Write $s=a/2$ and let $k=\lfloor s\rfloor$. Use exact decimal times. For each box use the following differences of mean intensities.

- For the response subtract volume $k$ from the volume starting nearest to $a+6$ seconds. The latter index is $\lceil s+5/2\rceil$, where the ceiling is the smallest integer at least its argument. This rounds $s+3$ to the nearest integer with ties to the earlier index.
- For the earlier comparison subtract volume $k-4$ from volume $k-1$. This uses the last complete two-second interval by onset. A volume that has started can still be in progress.

Require all four indices to be in the same run and between 0 and 207 inclusive. For $a=7$ seconds, $k=3$. The nearest starts to 13 seconds are 12 and 14. Select index 6. The earlier indices are 2 and $-1$, so exclude that presentation from both comparisons.

Of 4,204 presentations in 45 runs, 135 fell outside this common range. They comprised 49 familiar, 46 unfamiliar and 40 scrambled pictures. This left 2,713 training and 1,356 later presentations. Use the bit from box 1 first and box 2 second.

**Dependence matters.** The 4,069 presentations used $4\cdot4069=16276$ volume references but only 7,747 different run and volume combinations. Slices started at different times up to about 1.95 seconds after a volume started. The onset volume can contain post-onset samples. Responses to neighbouring pictures can overlap. A six-second offset cannot isolate the effect of one stimulus.

---

## The result for each person

![The two gains in each panel compare log losses on the same later presentations. The pair must have both gains positive to beat the two single forecasts. Shared is the signed categorical average from matching either input on the evaluation data.](audit/research/recorded-imaging/figures/face-forecast.svg)

The pair beat EEG alone for 01, 04 and 05. It beat MEG alone for 02, 03 and 04. These lists share **only 04**. Counting three wins in each column does not imply three wins over both. With the MRI boxes the one win in each column occurred for a different person.

Signed shared information and both conditional mutual informations were positive on all ten evaluation tables. Still, the pair lost to both single forecasts in three MRI comparisons. Direct scores already establish this. The additional information calculation identifies exactly which comparison the positive number does support.

---

## One person and two decisions

For person 04 in the electrical and magnetic visit, the counts were as follows.

| Sample and target | 00 | 01 | 10 | 11 |
|:------------------|---:|---:|---:|---:|
| Training scrambled | 72 | 34 | 59 | 32 |
| Training intact | 72 | 117 | 92 | 111 |
| Later scrambled | 37 | 25 | 27 | 11 |
| Later intact | 35 | 65 | 42 | 53 |

The pair forecasts are $73/146=1/2$, $118/153$, $93/153=31/51$ and $112/145$. For example, the probability of the 72 observed outcomes at 00 has product $(1/2)^{72}$. Multiply by $(35/153)^{25}(118/153)^{65}$ for 01, $(20/51)^{27}(31/51)^{42}$ for 10 and $(33/145)^{11}(112/145)^{53}$ for 11. Take minus the natural logarithm and divide by 295. This gives 0.609561 nats per presentation.

**The decision at equality matters.** If the tie gives zero, the pair gives 63 false alarms and 35 misses. Always calling intact gives 100 false alarms and no misses. The saving is only two mistakes. Calling the tie intact removes it.

**The order matters too.** At 00 the either probability is $(72+117+92+1)/(144+151+151+2)=141/224$. At 10 it is $(72+92+111+1)/(144+151+143+2)=69/110$. The first is higher, but its desired action is zero and the second requires one. No increasing threshold works for this tie rule. The other reports, $301/440$ and $107/149$, differ from these and each other. A lookup can recover the pair. This ordering effect was invisible in the mean losses.

---

## Which comparison actually needed a new result?

**Test the forecast first.** No new decomposition is required to count prediction errors or compare mean log losses. Both the exact pair and the either rule use two readings. The former uses the exact input combination. The latter uses the union of the two match events defined by Makkeh, Gutknecht and Wibral. In both rules the project adds one training count for each target value. Count a win only when the mean log loss on the same later presentations is strictly smaller. Use all eligible pictures and the response window.

| Rule and comparator | EEG and MEG | Functional MRI |
|:--------------------|:------------|:---------------|
| Exact pair beats both separate readings | 04 | None |
| Either beats both separate readings | 02, 03 | 02, 03, 05 |
| Either beats exact pair | 02, 03 | All five |
| Either beats all five alternatives | 02, 03 | 02, 05 |

The entries identify people. The five alternatives are the fitted rate, the two separate readings, the exact pair and the fitted bit. In functional MRI the either rule has the lowest mean loss, by about 0.000048 nats relative to the better single reading. It does not save a single decision error. In EEG and MEG the pair has lower mean loss than the either rule. These results concern six fitted forecasts in five people. They establish no advantage for every use of both measurements.

**What did pid-rs add?** G13 gives a counterexample to inferring the cost of storage from local information values when the target name is absent. It does not predict the result on these records. Here we retain the names. The project tests the actual groups of inputs formed by the codes. A direct count suffices. This test can show a loss that vanishes when only the fitted actions are compared.

---

## How much did the merged code lose?

Use functional MRI for person 04. Each column gives the two input bits. The [counts](audit/research/recorded-imaging/face-task/counts.json) use the identifier `f4ra`.

| Sample and target | 00 | 01 | 10 | 11 |
|:------------------|---:|---:|---:|---:|
| Training scrambled | 84 | 8 | 8 | 78 |
| Training intact | 170 | 11 | 11 | 175 |
| Later scrambled | 49 | 2 | 4 | 35 |
| Later intact | 84 | 7 | 6 | 83 |

The two middle columns both give the fitted pair probability $(11+1)/(8+11+2)=4/7$. Matching either reading omits only the opposite input. Both reports therefore give $(170+11+175+1)/(254+19+253+2)=119/176$. The outer reports $193/294$ and $198/293$ are distinct. A lookup can give the fitted pair probability at all four inputs.

The later middle rates are $7/9$ and $6/10$. The best merged rate is $13/19$. Define $h(s,t)=(s+t)\ln(s+t)-s\ln s-t\ln t$ for positive counts $s$ of scrambled and $t$ of intact pictures. This is the total log loss after fitting the rate $t/(s+t)$ on those counts. The two outer columns are unchanged. The increase per presentation over the 270 later rows is

$$
\frac{h(6,13)-h(2,7)-h(4,6)}{270}\ \approx\ 0.001304\ \text{nats}.
$$

The fitted decision remains the same. The best forecasts based on the later counts differ. The last calculation uses the later rows both to fit and to score the rates. It measures the empirical distinction lost in merging these two columns. It cannot estimate a gain on a new visit.

---

## What did the average hide?

Give each person weight $1/5$ in the losses. The columns count errors over presentations, with equality assigned to zero. The fitted bit uses the eight training choices described earlier.

| Forecast | EEG and MEG loss | False, missed | MRI loss | False, missed |
|:---------|-----------------:|--------------:|---------:|--------------:|
| Fitted rate | 0.635747 | 491, 0 | 0.637685 | 454, 0 |
| First only | 0.635123 | 491, 0 | 0.637780 | 454, 0 |
| Second only | 0.622270 | 491, 0 | 0.637411 | 454, 0 |
| Pair | 0.621546 | 421, 68 | 0.639817 | 454, 0 |
| Either | 0.624495 | 491, 0 | 0.637363 | 454, 0 |
| Fitted bit | 0.623917 | 458, 33 | 0.639954 | 454, 0 |

All losses are in nats per presentation. A false alarm calls a scrambled picture intact. A miss calls an intact picture scrambled. Always calling scrambled misses 987 and 902 intact pictures in the two visits. The errors of always calling intact equal those of the rate forecast. Calling the 72 pair ties intact in the first visit gives 458 false alarms and 33 misses. There were no pair ties in the second.

---

## What changes with time or repeated pictures?

Refit every model with the same inclusion rule as its evaluation. The entries below are mean log losses in nats per presentation. Initial means the first presentation of a picture. Earlier means the earlier windows of the same trials. The final column counts people with strictly lower pair loss than **both** single losses.

| Visit and choice | First | Second | Pair | Either | Both |
|:-----------------|------:|-------:|-----:|-------:|-----:|
| EEG and MEG, all | 0.63512 | 0.62227 | 0.62155 | 0.62449 | 1 |
| Initial only | 0.63456 | 0.61949 | 0.61672 | 0.62250 | 3 |
| Earlier, all | 0.63560 | 0.63641 | 0.63712 | 0.63557 | 0 |
| Earlier, initial | 0.63808 | 0.63794 | 0.64043 | 0.63733 | 1 |
| MRI, all | 0.63778 | 0.63741 | 0.63982 | 0.63736 | 0 |
| Initial only | 0.63867 | 0.63670 | 0.64052 | 0.63745 | 0 |
| Earlier, all | 0.63905 | 0.63981 | 0.64310 | 0.63887 | 1 |
| Earlier, initial | 0.64006 | 0.64018 | 0.64918 | 0.63939 | 1 |

In the last row, the average pair loss exceeds both single losses. Yet for person 02 the pair loss is 0.630433, below 0.630933 and 0.634279 for the single readings. Compare forecasts within each person before counting wins. [Counts and exact check](audit/research/recorded-imaging/REVIEW.md)

Initial-only counts for training and evaluation were 1,500 and 750 for EEG and MEG, and 1,374 and 689 for MRI. No stimulus file name crossed a training boundary within a person and visit. The later samples nevertheless contained 728 and 650 presentations beyond the first occurrence of a file there. Different photographs can also show the same person.

**Timing check.** With the first nonzero sample, the all-picture EEG and MEG mean pair loss became 0.62171. For EEG and MEG, the earlier, initial-only win count changed from one to two. The response win counts did not change. The earlier comparisons warn against attributing every difference to the picture.

---

## Which magnetic resonance sequences did we use?

[Wakeman and Henson, MRI acquisition](https://doi.org/10.1038/sdata.2015.1) report a field of three tesla. The [metadata](audit/research/recorded-imaging/face-task/INPUTS.sha256) for all 45 functional runs and five structural images agree.

- The functional acquisition used echo-planar imaging. A volume started every two seconds. The echo time was 30 milliseconds. The flip angle was 78 degrees. The two boxes measure signal changes within that same acquisition.
- The structural image used magnetization-prepared rapid gradient echo (MPRAGE). The repetition time was 2.25 seconds, the echo time 2.98 milliseconds and the inversion time 0.9 seconds. We used the image dimensions as a constant for each person.
- The original study also acquired multi-echo images. We used none of those echoes to estimate a tissue parameter.

A weighted image shows contrast that depends on both tissue and sequence settings. A quantitative map assigns estimates of a specified physical quantity to spatial locations. One example is the longitudinal relaxation time, written $T_1$. See the [quantitative magnetic resonance recommendations](https://doi.org/10.1002/mrm.29084). The face study compares predictors on three-tesla measurements. It gives no comparison of pulse sequences, fitted relaxation times or field strengths.

**Why the constant matters.** A constant can supply no extra information about the varying pictures within a person. Yet pooling either match with a constant reading admits every training row. This is a direct consequence of the published event definition. The project used the constant as a check of the code. No new mathematical result is necessary for that check.

---

## What a structural scan can add here

The structural scan for each person was a T1-weighted image with a $192$ by $256$ by $256$ grid and one millimetre spacing on each axis. T1 refers to longitudinal magnetic relaxation. We used the **voxel count** as a deliberate constant control. This equals 12,582,912 on every trial. This experiment used no anatomical classifier.

More generally, hold one person fixed. Let $X$ be one of the recorded binary features. Suppose a second input $Y$ has the same value on all trials. Every query at that value matches the second input in every row. Then matching both returns exactly the rows of $X$. Matching either returns all rows. These set identities hold both before and after the fitting operation that adds one count per target.

Consequently, the pair and first feature agree on their fitted forecasts, losses and actions. On either empirical table, $I_{XY}=I_X$ and $R=I_Y=0$. Hence $U_X=I_X$, $U_Y=0$ and $S=0$. We checked each original feature in turn against the constant in the primary comparisons. There were no changed pair predictions.

This calculation does not test the value of anatomy between people, anatomical registration, or an interaction between anatomy and another measurement across people. Measuring that would require variation in a specified anatomical feature and a design that keeps evaluation people out of preprocessing, selection and training.

**Practical conclusion.** Check which readings can vary for the person, event or time point of interest. Check a forecast with new rows before using it. If the receiver needs one action, compare a direct bit. If the receiver will apply other costs, check which probabilities or inputs the code preserves. A shared information value alone settles none of these design choices.

---

## How were signs, comparisons and thresholds checked?

**Exact counts.** Each empirical information term in these two studies is a mean of logarithms of positive fractions on occupied cells. Counts, action errors and squared losses need different calculations. Write $c_j$ for a positive cell count and $r_j$ for its ratio. The mean is $\ln(\prod_j r_j^{c_j})/\sum_j c_j$. Its sign comes from comparing the product with one. To subtract means on the same table divide their products. To compare fitted forecasts use the product $Q$ defined earlier. None of these tests needs rounded logarithms.

**Recorded signals.** Check the release files first. The fish values are binary32 numbers. Multiplication by $2^{149}$ makes each finite value an integer. Sum 64 integers before forming a group mean. A second calculation uses exact fractions for the same stored values. For the MRI boxes subtract sums of 16-bit integers and divide by 5,168. This gives exact comparisons in stored units.

For EEG and MEG use the calibrated binary64 samples. On the observed windows each sample multiplied by $2^{256}$ is a finite integer. The lengths 88 and 110 both divide 440. Use denominator $440\cdot2^{256}$ for each difference of means. Compute $v^2=\sum_j d_j^2/m-\bar d^2$ exactly. A second calculation checks the square root in floating-point arithmetic.

If $a,b$ are the squares of the two middle training values, compare a nonnegative test value $v$ with $(\sqrt a+\sqrt b)/2$. For an odd sample use $b=a$. Squaring both nonnegative sides reduces the comparison to $w=4v^2-a-b$ against $2\sqrt{ab}$. A negative $w$ is below. Otherwise compare $w^2$ with $4ab$. Equality stays in the lower bin. This avoids replacing a median of roots by the root of their mean.

All these checks concern stored or calibrated values. They give no guarantee about the original physical signals.

---

## Rust implementation and computational cost

These are offline [project studies](audit/research/recorded-imaging/README.md). [The Rust reader](audit/research/recorded-imaging/read.rs) calls `discrete_sxpid2` with the default features of `pid_core`. Its public module is `stable::categorical`. Each table becomes three integer columns of shape $n$ by one with binary entries. The study caps $n$ at 5,000. The observed joint support contains at most eight triples. No new public estimator, imaging interface or trained model is part of the library.

Reading and sorting expanded rows costs order $n\log(n+1)$ comparisons and linear storage. Scanning matching events on $s$ occupied triples costs order $s^2$ here. The [comparison program](audit/research/recorded-imaging/compare.py) fits four queries by adding counts over at most eight cells. It compares all eight one-bit partitions and eight precisions including the exact report. The integers in the exact probability products grow with $n$. An expanded-row [second calculation](audit/research/recorded-imaging/direct.py) uses the same counts, different selection code and checks the group totals.

The fish comparison covers 128 tables with 897 occupied cells. The human comparison covers 180 tables with 1,199 occupied cells. These include training and evaluation, timing checks and the structural controls. Compare all local and mean informative, misinformative and signed atoms with the Rust outputs to an absolute tolerance of $10^{-11}$ nats. Compare all three mutual informations at the mean. Decimal summaries use 60 digits of working precision. No uniform error bound follows.

Reading the raw data dominates storage. The fish reader uses 16 blocks of 512 by 512 values. The human analysis processes runs separately. It holds the selected channels or the volume series for one run and computes responses over the specified windows. There is no resampling, search across cutoffs, online latency test or timing claim. Stop on missing files, inconsistent clocks, incomplete tables, command failure or a comparison outside tolerance. [Study record and limitations](audit/research/recorded-imaging/REVIEW.md)

---

## Can one label replace another in a 7 tesla brain scan?

A laboratory already needs the image contrast at each voxel, a small volume in a three-dimensional grid. It wants to keep only one label per voxel. Could that label also recover a band of longitudinal relaxation time, $T_1$? Count one error for each wrong band. Use the same positions throughout one comparison.

**Result.** With four bands, reversing the band names gave a mean error of 0.0633% across 25 scans. No other permutation did better. Direct counts give this answer. In a separate test, a new bound in pid-rs gave an error limit from two saved information values. A later calculation from two classical entropy summaries gave a tighter limit in all 150 tables. Keep the error count and the rule if this is the only question.

**Why compare these images?** Magnetic resonance imaging (MRI) uses a pulse sequence to acquire signals. [Marques and colleagues](https://doi.org/10.1016/j.neuroimage.2009.10.002) combine two images at different inversion times. The sequence is magnetization-prepared two rapid gradient echoes (MP2RAGE). Its uniform image shows $T_1$-weighted contrast. A signal model gives a quantitative map of $T_1$. Both products use the same acquisition. This dependence can explain close agreement of ranks.

An order reversal of **bands** need not hold for every sequence or for the underlying values. [Ruijters, Lund and Vinding](https://doi.org/10.1002/mrm.30363) discuss ambiguous signal values and a second contrast in a different study at 3 tesla. Our comparison uses processed images at 7 tesla. It tests neither that correction nor the accuracy of $T_1$. The contrast bands are ranks within a scan. They carry no time unit and give no tissue diagnosis.

---

## Which observations enter the comparison?

Use Maximilian Völker's [Traveling Heads Quantitative MRI 7T Dataset, version 4590281](https://doi.org/10.5281/zenodo.4590281), under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). [Voelker and colleagues, section 2.2.2](https://doi.org/10.1016/j.neuroimage.2021.117910) describe the acquisition and transmit-field correction. The release identifies the uniform image and $T_1$ map after gradient distortion correction and brain extraction by the suffix `gdc_brain`. Use those files together. Do not mix in the separate `corr` files or the earlier one-visit release.

- The archive has 29 person-visit directories at ten sites. Both people lack the required pair in Leipzig and Vienna. The remaining 25 visits cover eight sites. One person contributed 13 visits and the other 12. Each scan means one such pair.
- Require the same grid, millimetre coordinates and 0.75 mm spacing along each axis. Check both active coordinate transforms for each image at all eight corners. The largest distance between corresponding corners was below 0.000024 mm. The tolerance was 0.01 mm. These checks cannot establish anatomical accuracy.
- All entries were finite and nonnegative. At 409,218,210 positions both values were zero. At 86,164,200 both were positive. At 745,590 only $T_1$ was positive. None had positive contrast alone.

**Primary mask.** Retain all 86,909,790 positions with positive $T_1$. The sender has both maps. The receiver needs the saved mask. Zero contrast alone cannot identify it. Repeat after excluding zero contrast and recompute both rankings. No coordinates are matched across visits. Voxels and repeat visits are dependent. Treat the results as descriptions of these files.

---

## How to label one voxel

Let $n$ be the number of retained positions in a scan. Use $k=4$ bands first. Also use $k=2$ and $k=8$. In each image separately, let $l$ be the number of values strictly below the current value. Let $t$ count all its ties, including itself. The band is

$$
 \left\lfloor \frac{k(2l+t)}{2n}\right\rfloor .
$$

This places a group of ties at the midpoint of the fraction of positions it occupies. The floor takes the largest integer no greater than its argument. Labels run from zero through $k-1$. An exact cut enters the higher band. Bands need not have equal sizes.

**Why this matters.** Take five distinct values in increasing order and a second list in decreasing order. With four bands the lists give $0,1,2,2,3$ and $3,2,2,1,0$. The middle position has label 2 on both sides. Reversing names predicts 1 there. Even opposite orders can give a wrong label. No midpoint landed exactly on a cut in the measured comparisons.

Write $X$ for the contrast band and $Y$ for the time band. Add one to the cell for $(X,Y)$ at each position. Give each position probability $1/n$ within the scan. Count a correct prediction when the proposed time label equals $Y$. Fit and score any chosen translation on these same counts. There is no training split or forecast for a new subject.

**Storage.** Four names take two bits each, apart from the mask and coding instructions. If only time bands matter, store them directly. Keep both when exact recovery of both is required. The comparison presumes that the contrast band is already needed.

---

## An example with 3284501 positions

Use the first person in Berlin on 11 December 2018. Keep positive $T_1$. In each row, predict the column with the largest count. The column headings give the time bands.

| Contrast | 0 | 1 | 2 | 3 | Errors |
|---:|---:|---:|---:|---:|---:|
| 0 | 0 | 0 | 0 | 820688 | 0 |
| 1 | 0 | 68 | 820331 | 1386 | 1454 |
| 2 | 403 | 820284 | 0 | 0 | 403 |
| 3 | 821341 | 0 | 0 | 0 | 0 |

**The answer by inspection.** Reverse the names. The winning entry contains more than half of its row and more than half of its column. The four winners occupy different columns. Thus even a rule that could reuse a column would not help. The same argument applies from time to contrast. The optimum is unique. The errors by time band are 403, 68, 0 and 1,386.

The error is $(68+1386+403)/3284501$, or about 0.05654%. Unchanged names give only 68 correct entries. Always guessing the most frequent time band gives 822,074 correct entries and 2,462,427 errors. These baselines define very different tasks from recovering a physical time value.

**A single translation.** In all 150 tables the reversed entries have both strict majorities. Thus reversal works best for each person and for every positive weighted mean of the scan errors at fixed $k$. This conclusion needs a check. Two scans with balanced binary labels, one identical and one reversed, each allow perfect recovery. One common permutation makes 50% errors if they have equal weight.

---

## Why the errors occur at band boundaries

This check came after we saw the tables. Reverse the order of the time columns. Number the new rows and columns from 1 through $k$. Let $A_i$ count positions in the first $i$ rows and $B_j$ count positions in the first $j$ columns. Set $A_0=B_0=0$.

Suppose one list of positions puts both band labels in increasing order, with ties allowed. Then row $i$ occupies positions $A_{i-1}+1$ through $A_i$. Column $j$ occupies positions $B_{j-1}+1$ through $B_j$. Their overlap gives the count

$$
 \max\{0,\min(A_i,B_j)-\max(A_{i-1},B_{j-1})\}.
$$

This is the classical common ordering of two variables. Conversely these counts construct such a list. A crossing would require two occupied cells with one row index increasing and its column index decreasing. Sorting by row and then column constructs the list whenever there is no crossing.

**Check the premise.** Every cell in all 150 tables matched. Each wrong pair was one band apart. At cut $i$ the first $A_i$ and $B_i$ positions are nested. Exactly $|A_i-B_i|$ cross the cut. In Berlin the three differences were 1,386, 68 and 403. They sum to 1,857. A two-band jump would count twice. The result concerns the band labels only.

The two sets of band sizes alone do not prove this order. A table with counts 2 on both diagonal cells and zero elsewhere has the same margins as a table of four ones. Their best errors are zero and one half. Even the best fixed-label lower bound from the margins, half the sum of absolute size differences, gave only 1,789 in Berlin. It counts only net excess per band.

---

## What did the new pid-rs result add?

Suppose only two informative means are available. Can a reader still limit the best error? [Makkeh, Gutknecht and Wibral](https://arxiv.org/abs/2002.03356v5) define the categorical shared exclusions of partial information decomposition (PID). At a positive cell of probability $c$, let $a$ and $b$ be its row and column probabilities. Matching either label has probability $u=a+b-c$. The two informative unique parts are $\ln(u/a)$ and $\ln(u/b)$. Use natural logarithms and nats. Average each part with weights $c$. Let $D$ be the sum of the two means.

**The added step is G2.** Write $e$ for the least fraction wrong after a permutation. The sharp matching bound proved earlier gives $e\le D/\ln4$. The definition alone gives no such inequality. A constant target suffices to compute these informative means. All signed terms would be zero with that target. The target conveys no tissue information.

In the Berlin table the cell of count 68 has row sum 821,785 and column sum 820,352. The union count is 1,642,069. Its first part is $\ln(1642069/821785)$. Multiply by $68/3284501$. Add the corresponding products for the other six occupied cells. The means for the two directions are approximately 0.00095662728 and 0.00095632200 nats.

Use the unrounded means. The number of errors is an integer. It is at most $\lfloor nD/\ln4\rfloor=4532$. This answers a question about the existence of a translation. It supplies neither its name nor a guarantee for a particular reversal. Direct counts gave both the rule and the 1,857 errors. No new theorem was required for that observation.

---

## Which simpler limits also apply?

Let $H(X)$ be the sum of $-a\ln a$ over positive row probabilities. Define $H(Y)$ using columns and $H(X,Y)$ using cells. All three are entropies in nats. Set $H(Y\mid X)=H(X,Y)-H(X)$ and exchange $X,Y$ for the other direction.

**Conditional entropies.** Their sum $V$ is the average of $\ln(ab/c^2)$. Since $ab-uc=(a-c)(b-c)\ge0$, we have $u^2/(ab)\le ab/c^2$. Thus $D\le V$. The bound $V/\ln4$ cannot improve on G2.

**Cell counts.** Give a positive cell weight $c/\max(a,b)$ and give every empty cell zero. A row sum is at most $\sum c/a=1$ for a positive row. The same holds for columns. By the matching argument in G2, a permutation retains at least the weighted sum of the cell probabilities. Therefore

$$
 e\le 1-\sum_{c>0}\frac{c^2}{\max(a,b)}
 \le 1-\frac{\sum c^2}{m}
 \le 1-\frac{\exp[-H(X,Y)]}{m},
$$

where $m$ is the largest marginal probability. The middle inequality increases each denominator. For the last step use concavity of the logarithm with weights $c$. It gives $\ln\sum c^2\ge\sum c\ln c$. The last bound needs only the joint entropy and $m$. Equal band sizes cannot be assumed.

In Berlin these three upper limits on the count were 20,797 for $V$, 5,495 for the cells and 18,156 for the exponential formula. A complete table permits exact matching. These simple bounds also show why one must specify the summaries in any comparison.

---

## A stronger use of entropy

The first two entropy formulas were loose. After seeing the results, we tested another calculation. It uses two classical summaries and the known values $k,n$. Let $g$ be the smaller marginal entropy. Let $h$ be the smaller conditional entropy. Use a lower limit on $g$ and an upper limit on $h$ when rounding. The two minima need not come from the same direction.

**Step 1. Bound the smallest band.** For either label let $p$ be the mass of one band and set $q=1/k$. For fixed $p$, entropy is greatest when all remaining masses are equal. This follows by concavity of $-x\ln x$ with value zero at zero. Thus

$$
 \ln k-g\ \ge\
 p\ln(p/q)+(1-p)\ln((1-p)/(1-q))\ \ge\ 2(p-q)^2.
$$

For the second inequality, subtract $2(p-q)^2$. The value and slope vanish at $p=q$. The second derivative $1/[p(1-p)]-4$ is nonnegative inside $(0,1)$. Take limits at the ends. This is the binary case of Pinsker's inequality. Each band has mass at least

$$
 L=1/k-\sqrt{(\ln k-g)/2}.
$$

**Step 2. Bound a directional error.** Choose the direction that gives $h$. In each input row, choose the most frequent output. Write $a_i$ for the row probability, $q_i$ for its conditional error and $d=\sum_i a_iq_i$. For $q_i\le1/2$, the row entropy is at least the binary entropy $b(q_i)=-q_i\ln q_i-(1-q_i)\ln(1-q_i)$. Merging all errors into one category removes their internal entropy. The chord of $b$ gives $b(q_i)\ge q_i\ln4$.

---

## When can this rule recover both labels?

For $q_i>1/2$ each positive conditional probability is at most $1-q_i$. Thus row entropy is at least $-\ln(1-q_i)$. This equals $q_i\ln4$ at $1/2$ and has derivative at least $2>\ln4$ above it. Averaging proves $d\le h/\ln4$. See also [Hellman and Raviv, 1970](https://www-ee.stanford.edu/~hellman/publications/07.pdf).

**Step 3. Check before using the inverse.** Require $L>0$ and $h<L\ln2$. Then $d<L/2$. Every row has a strict majority since $a_i q_i\le d<a_i/2$. An unused output would cost at least $L$. Therefore all $k$ outputs occur among $k$ choices. The rule is a permutation and $e=d$. Without this test a constant output given a fair binary input has conditional entropy zero but best permutation error $1/2$.

**Step 4. Invert the small-error bound.** Write $x_i=a_iq_i$. For $x>0$ and $a>x$, the derivative of $a\,b(x/a)$ in $a$ is $-\ln(1-x/a)>0$. For $x=0$ the product is zero. Therefore

$$
 h\ \ge\ \sum_i a_i b(x_i/a_i)
 \ \ge\ L\sum_i b(x_i/L)\ \ge\ L b(e/L).
$$

For $e>0$, concavity gives $b(x_i/L)\ge(x_i/e)b(e/L)$, since $b(0)=0$. Sum and use $\sum x_i=e$. At zero the result is immediate. The binary entropy increases on $[0,1/2]$. Find the largest integer $j\le nL/2$ with $L b(j/(nL))\le h$. This limits the error count. The project combined these steps for the comparison. No claim of priority or formal proof of this calculation is made.

---

## The answer across all scans

For Berlin the lower limits on $g,L$ were 1.386293895475 nats and 0.249517483217. The upper limit on $h$ was 0.004388771789 nats. The left side of $L b(j/(nL))\le h$ is about 0.004388057 at 2,064 and 0.004389878 at 2,065. The rule therefore gives 2,064. All tables passed both conditions. Even the smallest $L$ exceeded 0.1226 and the largest $h$ was below 0.0193 nats.

**Mean percentages.** For each scan turn each limit into an integer count first. Divide by the scan size. Give the 25 visits equal weight. Use positive $T_1$ throughout. Under **Both**, also require nonzero contrast and recompute the ranks. The inverse uses the stronger entropy calculation.

| Mask | Bands | Actual | G2 | Inverse | Cells | Exponential | $V/\ln4$ |
|---|---:|---:|---:|---:|---:|---:|---:|
| Primary | 4 | 0.0633 | 0.1544 | 0.0728 | 0.1780 | 0.6306 | 0.7109 |
| Primary | 2 | 0.0188 | 0.0459 | 0.0188 | 0.0563 | 0.2021 | 0.2312 |
| Primary | 8 | 0.1697 | 0.4134 | 0.2370 | 0.4695 | 1.6769 | 1.6762 |
| Both | 4 | 0.0714 | 0.1742 | 0.0836 | 0.1979 | 0.6991 | 0.7972 |
| Both | 2 | 0.0208 | 0.0509 | 0.0208 | 0.0625 | 0.2234 | 0.2583 |
| Both | 8 | 0.1734 | 0.4224 | 0.2437 | 0.4767 | 1.6734 | 1.7129 |

**What changed?** G2 beat both initial entropy formulas 150 times. The cell bound beat G2 twice. The inverse beat G2 every time and gave the exact count on all 50 binary tables. All five limits met all five planned tolerances of 5%, 10%, 20%, 30% and 50%. No planned decision changed.

---

## Which limit would change the decision?

![Berlin, person 1. Reversing four bands gives the fewest errors on 3,284,501 positions with positive relaxation time. The entropy and G2 limits apply to an optimal translation. Source data from Völker. Calculations in pid-rs.](audit/research/recorded-imaging/figures/contrast-bands.svg)

**Read panel A by row.** The time bands run from short to long across the page. The contrast bands run from low to high down the page. Each count gives the number of positions in both bands. Read the largest entries from the upper right to the lower left. Every other positive count is an error under reversal.

**Read panel B from the same zero.** The first bar gives observed errors. The next two give maximum counts guaranteed for a best permutation. The entropy limit needs sufficiently large bands and sufficiently low uncertainty. G2 needs only the two informative means in this finite problem.

For a tolerance of 2,064 through 4,531 errors the stronger entropy calculation certifies that a permutation suffices. G2 alone does not settle those cases. From 1,857 through 2,063, exact counting settles cases that both limits leave open. Below 1,857 the optimum itself rules out success. These intervals describe the measured example. We selected no new tolerance after the results.

**Source.** Völker, Traveling Heads, person 1 in Berlin. The project formed the bands and checked these limits. The figure concerns one acquisition and uses the positive relaxation-time mask.

---

## What to retain and how to check the result

**Practical choice.** Keep both measurements for any task that needs the values. If the task requires both labels exactly, even reversal loses information. If only one result may be stored, the best error count and the denominator decide every tolerance question for this fixed comparison. Add the winning permutation to decode. A higher bound than the tolerance is inconclusive.

For any one scan, a smaller bound certifies extra tolerances from that bound inclusive to the larger bound exclusive. In Berlin G2 certifies counts from 4,532 through 18,155 that neither initial entropy formula settles. The stronger entropy comparison already settles them. It also certifies 2,064 through 4,531. Only a separate comparison such as direct counting establishes that reversal itself suffices. The follow-up comparisons used the same exposed data.

**What changes with the mask?** With four bands the error ranged from about 0.0196% to 0.1224%. Removing zero contrast improved it in ten scans and worsened it in fifteen. The retained set and its ranks both change. The first person's mean was 0.0628% on the primary mask. The second person's was 0.0637%. Equal weight per person gives 0.0633%. These figures supply no population error interval.

**How to repeat the comparison.** See the [complete tables and instructions](audit/research/recorded-imaging/quantitative/README.md), [inputs](audit/research/recorded-imaging/quantitative/maps.json), [permutations](audit/research/recorded-imaging/quantitative/results.json), [order check](audit/research/recorded-imaging/quantitative/order.json) and [integer limits](audit/research/recorded-imaging/quantitative/entropy.json). The cell formula won against G2 for the second person at ERL on 26 February 2019 and at ES on 13 August 2019, both with four bands and the primary mask. The 150 tables reuse 25 scan pairs from two people. There is no independent confirmation.

---

## How the error limits were calculated

Use rational arithmetic to enclose a logarithm with argument at least one. Divide by powers of two to give $1\le r\le2$. Put $z=(r-1)/(r+1)$. Integrate the geometric series for $2/(1-z^2)$ from zero to $z$ to obtain $\ln r$. Keep the terms $2z^j/j$ for odd $j$ through 53. Bound the omitted sum by $2z^{55}/[55(1-z^2)]$. Apply the same rule to $\ln 2$ and add back one copy per division.

For joint entropy $H$ we have $0\le H\le\ln64<5$. For $\exp H$ keep powers through 50 with their factorial denominators. Divide the first omitted term by $1-H/52$ to bound the tail. Round lower endpoints down and upper endpoints up. Take the square root in the mass bound upwards. Use intervals for the cost at every step of the integer search. Recheck the comparison with 65-digit decimal arithmetic. No interval straddled a needed decision.

## Rust implementation and computational cost

The [offline reader](audit/research/recorded-imaging/quantitative/read.rs) expands the table into three integer columns. It uses the two band labels and a constant target. It calls `discrete_sxpid2_averaged_with_budget` in the default categorical interface. It checks the standard resource refusals before setting explicit study limits. No change to library defaults is required.

For $n$ positions and $s$ occupied pairs, each input has shape $n$ by one. Here $n$ ranged from 3,237,235 to 3,652,138 and $s$ was 3, 7 or 15. With the number of sources and dimensions fixed, allow order $n\log n+s^2$ work and order $n+s$ storage. Python sorts for ranking and scores $k!$ permutations in each table. No fitting of a signal model, resampling, timing claim or formal proof of the image reader is involved.

**Execution.** Each of 150 tables supplies 15 values. Compare the informative, misinformative and signed means at four atoms and three mutual information values. With a constant target the first two parts agree and every signed result is zero in exact arithmetic. The release build finished within 120 seconds per table. Five debug attempts timed out under that limit. A [separate debug run](audit/research/recorded-imaging/quantitative/debug-plan.md) allowed 600 seconds per table. It finished within the same six-hour total limit. All 2,250 numbers agreed between builds. The largest difference from the decimal reference was below $4.45\times10^{-16}$ nats. The two builds share the inputs and library.

---

## Can another acquisition supply the same time labels?

**Decision.** A laboratory has two maps of longitudinal relaxation time ($T_1$) from one visit. It needs the four-level label of a position in the first map. Can it recover that label from the second? The positions and the reference mask, a list of positions to keep, are available. The laboratory can compute the labels before removing any map. The test asks about files as supplied at 7 tesla. It cannot establish which map measures the true time more accurately.

**Two different inputs.** The reference map comes from the two inversion times of the MP2RAGE sequence. The uniform contrast image comes from that same acquisition. The second time map comes from multiparameter mapping (MPM) with separate multi-echo gradient echo data. [Voelker and colleagues, sections 2.2.2 and 2.2.5](https://doi.org/10.1016/j.neuroimage.2021.117910) describe the acquisitions. The [archive](https://doi.org/10.5281/zenodo.4590281) describes the MPM file `mpm_T1.nii.gz` in seconds. Use that time, not its reciprocal rate. Multiplying by a positive constant preserves ranks.

**Result.** With four bands the mean error on covered requests was 52.5372% for the other time map. Reversing the contrast labels from the same acquisition gave 0.0574% on the very same requests. Direct comparisons give both answers. The project tested whether its bound G2 could certify a low error from two informative means alone. It added no pass at any planned tolerance.

**Selection.** Of 29 visits, 13 lacked MPM and four lacked the first pair. Keep all 12 with both. Each person contributed one visit at each of five sites and a second at one site. Use equal weight per visit. These people recur in the 25 scans in the first study. Neither voxels nor visits are independent study participants.

---

## How to find a position in the other file

A voxel index has three integer coordinates, starting at zero. Each refers to a centre. The [NIfTI image header](https://nifti.nimh.nih.gov/nifti-1.html) can give two transforms. Each converts indices to coordinates in millimetres. Use the scanner transform (`sform` code 1) from each file. Let $F$ give the reference transform and $G$ the MPM transform. Include both offsets. For index $i$ compute $G^{-1}F(i)$. Add one half to each coordinate and round down to the next integer at or below it. An exact tie goes up. This selects an index box. A sheared grid need not give the nearest centre.

The MPM grid has 336 by 384 by 256 positions. Its axes point posteriorly, superiorly and to the right. The spacings are approximately 0.651, 0.651 and 0.700 mm. Do not copy the array index from the 0.75 mm reference grid. Across all covered requests, the largest distance between corresponding centres in header coordinates was 0.57647 mm. No exact tie occurred.

**What can go wrong?** The paper describes registering a proton-density-weighted echo to an inversion image and transferring region masks. This gives no guarantee of anatomical correspondence for the two exported maps. Both acquisitions can also share field corrections. Header agreement cannot rule out motion, distortion or common error.

**Arithmetic check.** Compute the transform between indices as rational numbers from the stored coefficients. Round each coefficient down in units of $10^{-12}$. With nonnegative indices, the resulting coordinate is low by less than one unit times $1+i_1+i_2+i_3$. If this interval touches a rounding boundary, resolve the coordinate exactly. Repeat with the decoded `qform` transforms as a sensitivity check. Their codes are 1 for the reference and 2 for MPM. Code 2 permits an aligned frame. These transforms changed 357 selected indices.

---

## Which values enter the ranks?

Use all reference positions with positive finite time and finite uniform contrast. Keep those original labels even when MPM fails. Let $n$ count requests in a visit. Let $m$ count those with a finite positive MPM value in the chosen voxel. Across visits, 41,250,413 of 41,329,843 requests were covered. All 79,430 failures were zero values. No chosen index lay outside the grid. Equal-visit mean coverage was 99.8035%.

Rank MPM values only on the $m$ covered requests of that visit. For $k$ bands numbered from zero, let $l$ values be smaller and $t$ values equal to the one in question. Assign the integer part of $k(2l+t)/(2m)$. This requires the reference mask. It differs from ranking the entire MPM volume.

**What has to be retained?** If the reference band alone matters, store it directly. It costs the same number of bits per position as the other band. Transferring a label is of interest when the second map already serves another purpose. A band cannot recover a numerical time.

**Loss.** A fixed rule uses the same band name for MPM. The uniform contrast rule reverses the order. Charge one error per wrong label. For $d$ errors on covered requests, compare $d/m$ on matching positions. For MPM also report $(d+n-m)/n$ on all requests. A common error is to drop $n-m$ silently.

**A limit from repeated requests.** Group requests by the MPM voxel chosen. A rule that sees only that voxel can get at most the largest reference-band count in its group correct. Sum the remaining counts to bound unavoidable errors from reuse. No MPM index repeated within a visit on these primary requests. That lower bound was zero and could explain none of the mismatch.

---

## What can a better translation fix?

The first person in Berlin had 3,284,501 requests. Here are all 3,264,736 covered pairs. Rows give the MPM band. Columns give the requested MP2RAGE time band. These are counts of positions.

| Band | 0 | 1 | 2 | 3 |
|---|---:|---:|---:|---:|
| 0 | 428618 | 218015 | 92187 | 77364 |
| 1 | 304089 | 306836 | 141799 | 63460 |
| 2 | 55194 | 223714 | 338968 | 198308 |
| 3 | 16976 | 70697 | 247177 | 481334 |

Keeping the names gives $428618+306836+338968+481334=1555756$ correct. The difference gives 1,708,980 errors. Add 19,765 uncovered requests for 1,728,745 total failures. By contrast, the reversed uniform image gave 1,855 errors on covered requests and 1,857 on all requests.

**Keep every name distinct.** A permutation must use each output once. Each diagonal entry above is largest in its row. Therefore identity is optimal here. Exhaustive assignment gave identity as the unique best permutation on all 12 four-band tables.

**Allow a merger.** For the second person in Berlin, row 1 contained 338,611, 281,850, 144,587 and 91,510 positions. Sending bands 0 and 1 to label 0 gave $338611-281850=56761$ more correct answers. This rule preserves order but discards a distinction. It reduced the errors from 1,977,128 to 1,920,367. Six visits benefited from this change. The remaining six had no gain. These are fits to each table and use the answers.

---

## How much changes with the number of bands?

Average the error percentage of each visit with equal weight. The first three rules use the second acquisition. The fourth uses the uniform image from the reference acquisition. All four use the same covered requests. The last column charges uncovered MPM requests as errors for the same-name rule.

| Bands | Same name | Permutation | Lookup | Contrast | All requests |
|---:|---:|---:|---:|---:|---:|
| 2 | 23.3033 | 23.3033 | 23.3033 | 0.0158 | 23.4531 |
| 4 | 52.5372 | 52.5372 | 52.0103 | 0.0574 | 52.6281 |
| 8 | 72.1621 | 71.9262 | 70.7926 | 0.1797 | 72.2165 |

The lookup takes the most frequent reference band in each row. Take the smallest label in a tie. The best nondecreasing MPM rule attained this minimum on all 36 tables. To reproduce it, list nondecreasing sequences of $k$ labels, one output per row. Minimise errors and take the first sequence in dictionary order among ties. For contrast use nonincreasing sequences. Reversal attained the row minimum on all 36 contrast tables.

With four bands, always giving the most frequent target would miss 74.9346%. Predicting MPM from the reference by column maxima missed 52.5372%. Exchanging the roles of the maps changes the lookup problem.

**Variation between visits.** The four-band same-name error on covered requests ranged from 44.0308% to 57.7056%. Person means were 50.0713% and 55.0032%. With failures included they were 50.2049% and 55.0513%. Two people cannot establish performance at new sites.

---

## Does the choice of coordinate matter?

Test the primary scanner rule, the alternate header rule and a one-index shift either way on each MPM axis. Keep the four-band cutoffs fixed at the primary values. For new values use the same smaller and equal counts against that original set. Cap the assigned band at 3. Use only the 41,061,391 positions covered under all eight choices to compare the common error. Average within each visit, then over visits. The last column uses every request and charges missing values. All numerical results in the table are percentages.

| MPM coordinate | Covered | Common error | All errors |
|---|---:|---:|---:|
| Scanner | 99.8035 | 52.6666 | 52.6281 |
| Alternate | 99.8035 | 52.6666 | 52.6281 |
| Posterior +1 | 99.7997 | 53.4380 | 53.4018 |
| Posterior −1 | 99.8075 | 54.3996 | 54.3454 |
| Superior +1 | 99.8086 | 51.4477 | 51.4180 |
| Superior −1 | 99.7987 | 55.4717 | 55.4166 |
| Right +1 | 99.7994 | 54.6261 | 54.5784 |
| Right −1 | 99.8060 | 53.8224 | 53.7743 |

Equal printed values in the first two rows conceal a change from 52.666591% to 52.666608% in common error. One index in the superior direction reduced it in nine visits. Selecting a shift after observing the answers cannot establish correct alignment. The result concerns the stated coordinate lookup. It cannot identify a tissue effect or the cause of the discrepancy.

---

## Which guarantees survive the change of acquisition?

G2 bounds the smallest fraction of mismatches under a permutation. It uses two mean informative contributions for categorical labels. It does not choose the rule. For the first Berlin table the two means were approximately 0.489563 and 0.489530 nats. Sum them and divide by $\ln4$. Multiply by 3,264,736 covered requests. With the unrounded values, at most 2,305,773 errors are necessary. The cell bound gave 2,090,154. Counting gave exactly 1,708,980.

**Why did the earlier comparison change?** On the same acquisition the inverse entropy bound had a tighter limit than G2, even after restricting to the 36 covered tables here. For MPM its small-error premise failed on all 36. For example, in the Berlin table the smaller conditional entropy exceeded 1.15 nats. The lower mass bound times $\ln 2$ was below 0.18. The cell bound was tighter than G2 on all 36 MPM tables. It needs the joint counts, which also give the answer directly.

**Decisions.** A uniformly random permutation gets an expected fraction $1/k$ correct. Some permutation does at least this well. Limit every error bound to $1-1/k$, multiply by the count and round down. Test 5%, 10%, 20%, 30% and 50%, including equality. G2 certified only the twelve two-band 50% passes, already guaranteed by this simple argument. Direct counts put all twelve below 30% and two four-band errors below 50%. No extra tolerance pass needed G2. Its value here is a guarantee when only the two informative means remain.

## Rust implementation and computational cost

The [reproduction files](audit/research/recorded-imaging/quantitative/transfer/README.md) use Python for coordinate conversion, ranking and assignment. For $n$ requests allow order $n\log n$ work and order $n$ extra storage beside the images for fixed $k\le8$. Score $k!$ permutations and check the subset recurrence. The Rust test of the first study does not cover this second calculation. There is no new Rust interface, runtime comparison or clinical conclusion.

---

## Which applications matter most?

This order is a judgement about practical use. A decision comes first. Next ask which method changed the conclusion on the same inputs and whether the test is repeatable. A rank gives no statistical confidence. No study establishes a state-of-the-art predictor or a better deployed controller.

**1. Decide what to transmit.** A gripper can send a forecast, a code for a lookup or a fixed action. These choices give different costs even at the same precision. In [one recording from a zebrafish](audit/research/recorded-imaging/README.md), the receiver knew the training table and assigned a tie to the low action. Of 64 comparisons, 51 permitted a lookup for every input with whole numbers alone. Three permitted it with tenths alone. Both worked in four. Neither worked in six. Test what a stored value merges. For one fixed decision, try sending the action bit first.

**2. Specify what a sensor failure can do.** A [project extension](audit/research/fault-tolerant-shared-exclusions/EXPOSITION.md) pooled clean rows consistent with a given fault limit. On office records with random or stuck faults added and the number of selected fields given, its mean log loss was lower in 39 of 40 comparisons with five simple forecasts. Eight intervals from 720-row blocks included zero. The two fitted rules using the fault mechanism won 9 of 16 comparisons. They ranked on opposite sides of consistency in five of eight cases. Holding one choice fixed at a time traced three reversals to the count added for each label and two to the fallback forecast. Against worst-case faults the constant forecast beat the extension in all four tests.

**3. Check spike delivery.** In [a simulation](audit/research/partition-agreement/README.md) with four threads, only 250 distinct trains arrived for 1,000 distinct inputs. No translation can undo that loss. The new sharp bound improves on the entropy bound for the activity bits. It gives no useful limit for those whole trains. Counting the groups gives the exact answer.

**4. Check a second sensor on a new recording.** [In the office](audit/evidence/occupancy-fixed-predictor-loss-decomposition-2026-09-10.md), adding carbon dioxide to light helped the earlier probability forecast and hurt the later one. All four extra correct calls later required calling ties occupied. The signed contributions explain why a large joint contribution can leave little additional information. Scoring the fitted probabilities answers the practical question.

**5. Test the combination for each person.** In the [face study](audit/research/recorded-imaging/README.md), the exact pair beat both singles for 1 of 5 people with electrical and magnetic readings and 0 of 5 with functional MRI. Matching either input beat both singles in 2 and 3 people respectively. All ten primary evaluation tables gave positive signed shared information. That sign alone cannot select a better forecast for later runs.

---

## Should a platform pay for a second reading?

A second copy of the first reading adds no information if both always arrive. Now suppose that a second link sometimes works when the first link fails. A copy can then help. How much does it help, and which records would tell us?

Use one prediction time as the unit. A **source** is a reading. The **target** is the outcome to predict. A **mask** reports which readings arrived. A **forecast** gives a probability for each possible outcome. The **log loss** is minus the natural logarithm of the probability given to the observed outcome. Its unit is the nat. A smaller mean loss is better. The **Bayes risk** here is the smallest mean loss possible with the stated observations and the true distribution.

Take a fair binary target. Each of its two values has probability one half. Without any reading the best probability is one half, so the loss is $\ln 2$. With a copy of the target the loss is zero. Suppose the delivery pattern is independent of the target. For a second copy, multiply $\ln 2$ by the probability of receiving only the second reading. Two individual delivery rates do not give that probability.

[Makkeh, Gutknecht and Wibral (MGW)](https://arxiv.org/abs/2002.03356v5), equations (6)–(8) and (13), define categorical shared exclusions. They give a matching rule and information values. They do not specify which readings either predictor receives in this decision. The [project comparison](audit/research/embodied-sensor-utility/EXPOSITION.md) specifies that experiment. The [new proofs](audit/research/statement-proofs/README.md) connect the actual inverse of the matching rule to the two different values below. The saving can also be calculated directly from the complete table.

---

## Which probabilities minimise loss?

Let $r$ be the true probability distribution of a finite target and $q$ a proposed one. Both sum to one. Write $S$ for the labels $y$ with $r(y)>0$. Require $q(y)>0$ on $S$. Define entropy $H(r)=-\sum_{y\in S}r(y)\ln r(y)$ and the relative entropy

$$
D(r\Vert q)=\sum_{y\in S}r(y)\ln\!\frac{r(y)}{q(y)} .
$$

For $x>0$, $x-1-\ln x$ decreases to zero at one and then increases, by its derivative $1-1/x$. Use $x=q(y)/r(y)$ and multiply by $r(y)$. The resulting inequality, summed over $S$, gives

$$
D(r\Vert q)\ \ge\ \sum_{y\in S}[r(y)-q(y)]
 =1-\sum_{y\in S}q(y)\ \ge\ 0 .
$$

Equality requires the ratio to be one at every supported label and no forecast mass elsewhere. Those conditions also suffice. This is Gibbs' inequality. The [Lean proof](audit/research/statement-proofs/Decision.lean) checks both directions. The original inequality is prior work.

For a supported label, $-\ln q(y)=-\ln r(y)+\ln[r(y)/q(y)]$. Multiply by $r(y)$ and add. The loss is $H(r)+D(r\Vert q)$, with minimum $H(r)$ at $q=r$. This argument uses no PID.

Why require positive forecast probabilities? Against a fair bit, a forecast $(1,0)$ incurs infinite loss with positive probability. Lean defines both division by zero and the real logarithm at zero to be zero. Substituting these conventions without the support condition gives a spurious relative entropy of $-(\ln 2)/2$. The [adverse example](audit/research/statement-proofs/extensions/MaskChecks.lean) checks this failure.

---

## What does an extra observation buy?

Each state $k$ of a finite set has mass $p(k)\ge0$, with total one. A state determines the target $Y$, an observation $A$ and another observation $B$. Each has a finite alphabet. For an observed value $a$ let $p_a=P(A=a)$. When $p_a>0$, the posterior $r_a(y)=P(A=a,Y=y)/p_a$ is the true probability after observing $a$. Ignore absent observations. For a forecast $q_a$ that satisfies the preceding support condition, group states by $a$. The loss identity gives

$$
L_A(q)=\sum_{a:p_a>0}p_a H(r_a)
       +\sum_{a:p_a>0}p_a D(r_a\Vert q_a).
$$

The first sum is the conditional entropy $H(Y\mid A)$ and the minimum risk $R(A)$. A constant observation gives $H(Y)$. Mutual information $I(Y;A)$ is the mean logarithm of $r_A(Y)/P(Y)$, with the denominator evaluated at the observed target. Expanding the logarithm gives $H(Y)-R(A)$.

Write $r_{a,b}$ for the posterior after both observations. On a positive cell, divide $r_{a,b}(y)$ by $r_a(y)$. The mean log ratio is conditional mutual information. Subtraction gives

$$
R(A)-R(A,B)=I(Y;B\mid A)=I(Y;A,B)-I(Y;A).
$$

The left side is nonnegative. One admissible forecast after both observations is to ignore $B$. If $B$ is a function of $A$ on the support, the two posteriors agree and the gain is zero. The [formal derivation](audit/research/statement-proofs/Decision.lean) proves these classical identities. A fitted predictor can give a different result because its two relative entropy penalties can differ.

---

## What counts as a match?

Let $X_1,\ldots,X_n$ be finite readings, $n\ge1$. Write $X$ for their tuple. Fix a reference tuple $x$. A pattern $e$ is the set of indices where another tuple agrees with $x$. A group $B$ matches if $B\subseteq e$. A family $\alpha$ accepts the pattern if at least one of its groups matches. Mark this event $E_\alpha(x)$. Count each matching row once, even when two groups match.

Say $\alpha$ is below $\beta$, written $\alpha\preceq\beta$, when each group in $\beta$ contains a group in $\alpha$. Every pattern accepted by $\beta$ is then accepted by $\alpha$. Conversely, use each group of $\beta$ as the whole pattern. Implication on all patterns supplies the required group in $\alpha$. This also works for families of sets on an infinite index set. We use only finite sets in probability calculations.

An empty family matches nothing. A family containing the empty group matches everything. Neither is a PID node. A PID node is a nonempty family of nonempty groups, none strictly containing another. Such a family is called an **antichain**. For two nodes with both comparisons, start at a group of the first, choose a contained group of the second, then a contained group of the first. The first and last groups agree by the antichain condition. The middle group agrees too. Interchanging the families proves equality.

Event inclusion follows on any domain. Intersecting both events with the same target event preserves inclusion. Probabilities respect both inclusions. To recover the order from events, it suffices that every pattern occurs on the tested domain. On a full product with an alternate value for each reading, change precisely the coordinates outside the pattern. With two copies and a supported reference pair, neither single-coordinate change occurs on the support. The singleton rules can then agree there but differ elsewhere. [Order proof and hypotheses](audit/research/statement-proofs/SourceOrder.lean)

---

## How is a signed atom obtained?

Fix a supported observation $(x,y)$ of the sources and target. At a node $\alpha$, set $a=P(E_\alpha(x))$, $v=P(Y=y)$ and $j=P(E_\alpha(x),Y=y)$. All three are positive because the observed cell contributes to each. The two MGW components are $-\ln a$ and $-\ln(j/v)$. Their difference is

$$
c_\alpha(x,y)=\ln\!\frac{j}{av}
 =\ln P(Y=y\mid E_\alpha(x))-\ln v .
$$

The **atom** at a node is the amount left after subtracting the atoms strictly below it. To see why this gives a unique answer, order the finitely many nodes so that the smaller ones come first. One can sort by the number of nodes at or below each node. A strict comparison gives strict growth of this number. In that order compute

$$
\pi_\alpha=c_\alpha-\sum_{\beta\prec\alpha}\pi_\beta .
$$

This construction gives $c_\alpha=\sum_{\beta\preceq\alpha}\pi_\beta$. Two solutions agree because at their first disagreement all earlier subtractions agree. The inverse uses linear operations, so it commutes with subtraction and finite weighted sums. Thus inverting the two components and subtracting gives the same signed atom as inverting the difference. Absent observations have zero weight.

Write $\Pi_\alpha$ for the mean signed atom. At the top node the only group is the set of all indices. Its event is $X=x$. The local ratio therefore gives the ordinary local mutual information. Averaging the lower sum at the top gives $\sum_\alpha\Pi_\alpha=I(Y;X)$. [Inverse](audit/research/statement-proofs/OrderSum.lean) · [Component proof](audit/research/statement-proofs/extensions/Components.lean)

---

## Which distribution enters each calculation?

The first MGW component uses only the source distribution. Write $p_X(x)=\sum_y P(X=x,Y=y)$. At fixed $x$, the event probability depends only on $x$ and $p_X$. Summing first over $y$ gives the mean informative term

$$
\sum_{x:p_X(x)>0} p_X(x)\left[-\ln
  \sum_{x'\in E_\alpha(x)}p_X(x')\right].
$$

The inverse is fixed by the order. The same complete source distribution gives the same informative atoms even on different target alphabets. Individual source distributions alone do not determine the probability of a union. Conditional target probabilities enter the second component, so the argument does not fix a signed atom.

Now let $Y=(T,V)$ be a pair. For a supported row with target $(t,v)$ write $E=E_\alpha(x)$. Factor the joint probabilities in the local ratio.

$$
\frac{P(T=t,V=v\mid E)}{P(T=t,V=v)}
=\frac{P(T=t\mid E)}{P(T=t)}
 \frac{P(V=v\mid T=t,E)}{P(V=v\mid T=t)} .
$$

All denominators are positive. Take logs, apply the same inverse to the three vectors indexed by nodes and average. Write $\Pi_\alpha(T)$ for the mean signed atom for target $T$. Then

$$
\Pi_\alpha(T,V)=\Pi_\alpha(T)+
\sum_{t:P(T=t)>0} P(T=t)\,\Pi_\alpha(V\mid T=t).
$$

The last atom uses the distribution of the full source tuple and target conditional on $T=t$. Summing two unconditional contributions can count a fair bit twice when $V=T$. The [formal proof](audit/research/statement-proofs/extensions/TargetChain.lean) checks this published target chain rule for a pair. The rule concerns signed values. It gives no calibration claim.

---

## A missing value differs from a wrong value

A sensor can send a wrong value without disclosing which field changed. In this example the platform receives a complete report $r$ with $n$ fields. Let $s$ be a possible clean tuple and $D(r,s)$ the set of fields where they differ. A node $\alpha$ tolerates a fault set $F$ when some group in $\alpha$ contains no index from $F$. Thus $s$ matches $r$ under the MGW rule if and only if $\alpha$ tolerates $D(r,s)$. An entire group must agree. Merely agreeing on one member of a group is insufficient.

For an integer $f$ from zero through $n-1$, take $\alpha_f$ to contain every group of size $n-f$. A surviving group exists exactly when at least $n-f$ fields agree. Equivalently, at most $f$ differ. The resulting set of possible tuples is a **Hamming ball** of radius $f$. Enlarging $f$ includes more possibilities or leaves the set unchanged. It need not improve the forecast.

Let $E=E_\alpha(r)$ be the set of matching clean tuples. The [project forecast](audit/research/fault-tolerant-shared-exclusions/EXPOSITION.md) uses the clean distribution, with

$$
q_\alpha(y\mid r)=P(X\in E,Y=y)/P(X\in E).
$$

If the true supported pair $(s,y)$ matches, the numerator is at least $P(X=s,Y=y)>0$. The denominator is positive and at most one. Dividing preserves this lower bound. If the true tuple falls outside the ball, a positive-mass ball can assign zero probability to its target. A ball of probability zero gives no forecast by this formula. The [proof](audit/research/fault-tolerant-shared-exclusions/lean/FaultTolerantInformation.lean) supplies a support guarantee. Assigning probabilities to faults requires an additional model of how reports arise.

---

## How much information does that rule cost?

Evaluate the preceding rule on clean reports $r=X$. Use $q_f$ for the forecast from node $\alpha_f$. The local signed shared information is $\ln q_f(Y\mid X)-\ln P(Y)$ at the observed label. Its average is the **fault-tolerant value**

$$
\mathrm{FT}_f=H(Y)-\mathbb E[-\ln q_f(Y\mid X)] .
$$

At radius zero the rule conditions on the entire observed tuple. Thus $\mathrm{FT}_0=I(Y;X)$. Subtract the sum of atoms below $\alpha_f$ from the sum below the top. Each common term cancels, leaving

$$
I(Y;X)-\mathrm{FT}_f=\sum_{\beta\not\preceq\alpha_f}\Pi_\beta.
$$

The result also equals the mean relative entropy of the true conditional target probabilities against $q_f$. It is nonnegative by Gibbs' inequality. A specific signed summand can be negative. The formula evaluates the cost of using this forecast on clean data. It does not measure losses in the presence of actual faults.

For example, take three independent fair bits and let $Y$ be their parity, zero for an even sum and one otherwise. At each clean row, radii zero, one and two include $1$, $1+3=4$ and $1+3+3=7$ tuples. Flipping one bit changes parity. Flipping two preserves it. The true label thus has forecast probabilities $1$, $1/4$ and $4/7$. Divide each by the prior probability $1/2$ and take logs. The three **gains** over the prior are $\ln2$, $\ln(1/2)$ and $\ln(8/7)$. They fall and then rise. [Score proof](audit/research/statement-proofs/FaultScore.lean) · [Component subtraction](audit/research/statement-proofs/extensions/Components.lean)

---

## The added value of a second reading

For delivery failures let $X_1,X_2$ be two readings and $Y$ the target. For $i=1,2$ let $M_i=1$ indicate delivery and $M_i=0$ absence. Both predictors see $M=(M_1,M_2)$ and the first reading if present. Only the second also uses the second reading if present. Assume the pair $M$ is independent of the complete tuple $(X_1,X_2,Y)$. The bits may depend on one another.

Let $p_{ij}=P(M_1=i,M_2=j)$ for $i,j$ zero or one. Define $\Delta$ as the decrease in Bayes risk per prediction from using the second reading. Average over **all** predictions. In a pattern of positive probability the distribution of readings and target is unchanged. Patterns $00$ and $10$ give the same inputs to both predictors. In $01$ the first predictor has no reading. In $11$ both have the first. Thus

$$
\Delta=p_{01} I(Y;X_2)+p_{11}I(Y;X_2\mid X_1).
$$

Let $R,U_1,U_2,S$ now denote the mean signed MGW atoms, in order from the shared node through the two unique nodes to synergy. The single-source informations are $R+U_1$ and $R+U_2$. Subtract the first from the sum of all four. This gives $U_2+S$ for the conditional information. Hence

$$
\Delta=p_{01}R+(p_{01}+p_{11})U_2+p_{11}S.
$$

Write $a=P(M_1=1)$ and $b=P(M_2=1)$. If the bits are also independent of each other, $p_{01}=(1-a)b$ and $p_{11}=ab$, giving $\Delta=b[(1-a)R+U_2+aS]$. The [proof](audit/research/statement-proofs/Availability.lean) builds both observations from the same joint distribution.

---

## Equal synergy can conceal a useless reading

Give eight triples of independent fair bits $A,B,U$ equal mass. Fix the target $Y=(A,B)$ and first reading $X_1=A$. Write $\ell=\ln 2$ and $k=\ln(4/3)$ in nats. Compare three options for $X_2$.

For $X_2=U$ or $B$, four rows match the first reading and four match the second. Two match both. The union contains six rows. Both rows with the observed target match the first reading. So the target probability in the union is $2/6$ against the prior $2/8$. The log ratio is $k$ at every query. This gives $R=k$ and $U_1=\ell-k$.

Alone, $U$ gives zero information and $B$ gives $\ell$. Subtract $k$ to get the second unique atom. The joint informations are $\ell$ and $2\ell$. Subtract the three lower terms from each. Both synergies equal $k$. For a copy $X_2=A$ the union has just four rows. The target probability there is $2/4$, so $R=\ell$ and all other terms vanish.

| Added reading | $R$ | $U_1$ | $U_2$ | $S$ | $\Delta$ |
|---|---:|---:|---:|---:|---:|
| Unrelated $U$ | $k$ | $\ell-k$ | $-k$ | $k$ | $0$ |
| Missing bit $B$ | $k$ | $\ell-k$ | $\ell-k$ | $k$ | $0.9\ell$ |
| Copy of $A$ | $\ell$ | $0$ | $0$ | $0$ | $0.18\ell$ |

For the last column take independent bits with $a=0.8$, $b=0.9$ and a mask independent of the triple. Only the second arrives with probability $0.18$ and both arrive with probability $0.72$. The gains are $0$, $0.623832$ and $0.124766$ nats to six decimals. [Same-target comparison](audit/research/embodied-sensor-utility/EXPOSITION.md)

---

## Is a backup worth the price?

Keep the mask independent of the data. A second copy of a fair target bit saves $p_{01}\ln2$. Holding the two individual delivery probabilities $a$ and $b$ fixed leaves one free entry $q=p_{01}$. The other probabilities must be $p_{11}=b-q$, $p_{10}=a-b+q$ and $p_{00}=1-a-q$. Nonnegativity gives

$$
\max(0,b-a)\le q\le\min(b,1-a).
$$

Conversely these four numbers sum to one and are nonnegative for every $q$ in the interval. This proves both endpoints are attainable. For $a=4/5$ and $b=9/10$, the probability of receiving only the second is between $1/10$ and $1/5$.

| Delivery example | $p_{00}$ | $p_{01}$ | $p_{10}$ | $p_{11}$ |
|---|---:|---:|---:|---:|
| Smallest backup value | $5/50$ | $5/50$ | $0$ | $40/50$ |
| Independent bits | $1/50$ | $9/50$ | $4/50$ | $36/50$ |
| Largest backup value | $0$ | $10/50$ | $5/50$ | $35/50$ |

For example, suppose an agreed cost conversion prices the second link at $0.15\ln2$ nats per prediction. Install it only if the expected saving exceeds that cost. It fails the test in the first case and passes in the other two. Choosing the independent model without checking joint delivery can change the decision.

With equal individual rates of one half, two links that always deliver together save nothing on adding a copy. Independent links give $(\ln2)/4$. [Exact examples](audit/research/statement-proofs/extensions/MaskChecks.lean) · [Checked tables](audit/research/statement-proofs/smt/enumerate.py)

---

## Even all pairwise delivery counts can agree

If delivery depends on the data, keep the same two predictors but compute information **within** each observed pattern. For a pattern $ij$ with $p_{ij}>0$, let $P_{ij}$ be the distribution of readings and target given that pattern. Omit absent patterns. The risk comparison gives

$$
\Delta=p_{01} I_{P_{01}}(Y;X_2)+p_{11} I_{P_{11}}(Y;X_2\mid X_1).
$$

Take independent fair bits $Y,U,V$. Let $X_1$ be constant and $X_2=Y$. The first system has $M=(U,V)$. The second has $M=(U,U\mathbin{\oplus}Y)$, where $\oplus$ is addition modulo two.

For both systems every pair among $M_1,M_2,Y$ has two rows at each of its four possible values. In the first system the remaining bit is free. In the second, any two of these values determine the third and the unused bit $V$ is free. Even the entire distribution of $M$ agrees.

In the first system, before the second reading, the probability assigned to the true label is $1/2$ eight times. The product is $1/256$. Afterward it is one for four rows and $1/2$ for the rest. The product is $1/16$. Minus the logarithm of each product divided by eight gives the mean loss. The saving is $(\ln2)/2$.

In the second system the mask already tells both predictors that $Y=M_1\mathbin{\oplus}M_2$. Both products are one. The saving is zero. Checking independence one bit at a time misses the difference. [Count formulas](audit/research/statement-proofs/smt/cases/posterior.smt2) · [Second calculation](audit/research/statement-proofs/smt/enumerate.py)

---

## The total and the increment have different weights

Return to $n$ readings. Let $M$ now be the random subset of indices that arrive. All predictors know the same $M$. Suppose $M$ is independent of the complete data. For a fixed subset $A$ write $X_A$ for its tuple of readings in index order. Take the empty tuple to be constant. The saving $J$ from using **all** available readings compared with using **none** is

$$
J=\sum_{A\subseteq\{1,\ldots,n\}}P(M=A) I(Y;X_A).
$$

For a node $\alpha$, let $C_\alpha(A)$ mean that some group in $\alpha$ is a subset of $A$. For nonempty $A$ this is exactly $\alpha\preceq\{A\}$. Because matching $A$ means matching its whole tuple, the mean value at that node is $I(Y;X_A)$. This property is called self-redundancy. Sum the atoms below the node to obtain this value. For empty $A$ the information and empty sum both vanish. Exchange the two finite sums. The coefficient on $\Pi_\alpha$ in $J$ is $P(C_\alpha(M))$.

Instead ask what reading $i$ adds. In the baseline withhold it even when delivered. Removal can destroy a complete group but cannot create one. Subtract the baseline sum from $J$. The saving $\Delta_i$ is

$$
\Delta_i=\sum_\alpha P\bigl(C_\alpha(M)\ \text{and}\
             \neg C_\alpha(M\setminus\{i\})\bigr)\,\Pi_\alpha .
$$

Two always-present copies of a fair target bit give $J=\ln2$ and $\Delta_2=0$. Confusing these weights would justify buying a useless extra reading. The [project proof](audit/research/statement-proofs/extensions/AvailabilityOrder.lean) uses signed atoms. Neither total requires an assumption about the sign of each atom.

---

## How can the wrong event pass a proof?

Four numbers with the correct sums are enough for the weighted identity. To see the limitation, write $I_1,I_2,I_{12}$ for the two single-source informations and their joint information. Choose **any** real number $r$. Set

$$
U_1=I_1-r,\quad U_2=I_2-r,\quad S=I_{12}-I_1-I_2+r .
$$

Then $r+U_2=I_2$ and $U_2+S=I_{12}-I_1$ regardless of $r$. A proof of these sums cannot tell whether a program really computed MGW redundancy.

In an adverse version of the proof we changed “match either reading” to “match both readings” in both the event and the event with the target. We also supplied the true fact that the reference row matches both. The general saving formula still compiled. The new [two-source proof](audit/research/statement-proofs/extensions/PairOrder.lean) identifies all four nodes, their matching events and their exact lower sets. It rejected the change at the two event equalities. [Actual diagnostics](audit/research/statement-proofs/extensions/development/PairOrder.txt)

For a concrete difference, take two independent fair bits with target their sum modulo two. At the all-zero row the target probability is one half. Three rows match at least one source, but only one of those has target zero. The correct ratio is $(1/3)/(1/2)=2/3$. Requiring both selects just one row with target zero. Its ratio is $1/(1/2)=2$. The sign of the log ratio changes. All four reference rows give the same comparison. The lower sum alone misses even this sign change.

---

## Rust implementation and computational cost

These are finite population calculations. A row is a categorical source tuple and a target label. For $n$ sources with alphabet sizes $d_i$ and $t$ target labels, at most $t\prod_i d_i$ joint cells can be occupied. Ignore unoccupied cells when taking logarithms. A dense input table still needs space for them.

For two sources the existing Rust call is `discrete_sxpid2` in `pid_core::stable::categorical` with the default features. It takes three aligned integer columns with one entry per row. Encoding $N$ rows can use sorting with order $N\log(N+1)$ comparisons and linear storage. A direct scan of all matching pairs of $s$ occupied cells costs order $s^2$ tests for two sources. Here $N=8$ for the three candidates. The [project study](audit/research/embodied-sensor-utility/EXPOSITION.md) distinguishes the library calculation from the proposed use of a controller.

The new proofs use real numbers. There is no new Rust predictor, automatic test of delivery independence or runtime guarantee. With $n$ sources one can compute a complete set of $2^n-1$ nonempty subset informations directly, or just those used by the observed masks and their baselines. Aggregating $s$ cells for one subset takes at most order $ns\log(s+1)$ coordinate comparisons by sorting, with order $ns$ storage. One can reuse the storage. The full PID can require many more nodes. Use it when the separate signed terms matter.

The [finite checks](audit/research/statement-proofs/REVIEW.md) use exact integer counts and rational products. Their integer lengths grow with the number of predictions. They stop on missing cases, a changed input, a failed command or disagreement. No training, resampling, timing comparison or finite-precision error theorem is part of this proof.

---

## What exactly did the formal checks establish?

Lean checked the named declarations, including their assumptions. The two groups contain 98 and 68 theorem declarations. The first includes 12 from the earlier fault model. They contain many steps for one scientific conclusion. There are also 19 and 17 unnamed applications checked by the compiler. These are separate from the named declarations replayed by the kernel.

Two programs for satisfiability modulo theories (SMT), Z3 and cvc5, received the same 28 finite or algebraic questions. For each, the premises first admitted a solution. In 16 cases the solver found no solution with the claimed conclusion negated. In 12 cases there was a counterexample to a false alternative. Both programs returned these answers. They share the input translation. A second calculation enumerated all 65,536 ordered pairs of families on three coordinates, for example. It cannot prove the result for every dimension.

The [statement list](audit/research/result-map/README.md) includes earlier mathematics. The [review](audit/research/statement-proofs/REVIEW.md) specifies which clauses have matching proofs and where further correspondence is needed. A proof about real numbers need not hold for rounded results. A proof with independent delivery cannot establish that an actual system had this property. A later data set could change the application judgement.

A practical sequence is to record the full delivery pattern, compare the two predictors on identical cases, and inspect where the loss changes. Compare a copy at the same cost before adding a new type of measurement. The value of the decomposition here is in explaining the difference between signed contributions. It gives no evidence that a fitted PID controller beats a simpler one.

---

## Can we trust the sign of a very small contribution?

A report gives a value of $10^{-80}$ nats for an information component. Is that evidence of a positive contribution? One answer is to print more digits. A stronger answer is to find out which terms must be zero before computing any logarithm. This distinction changes four entries in an office calculation.

**Definitions.** A pattern lists **all** the input positions at which a row agrees with the observation being explained. A rule is a list of alternative groups of positions. All positions within one group must agree. Any one group suffices. A rule **covers** a pattern if the pattern contains such a group. A contribution specific to one rule after subtracting contributions of the weaker rules is an **atom**. Here each atom has an informative component and a misinformative component. Subtract the second from the first to obtain the signed atom.

Use the categorical definition of [Makkeh, Gutknecht and Wibral (MGW), equations 6–8, 13 and 15](https://arxiv.org/abs/2002.03356v5). Their Theorem IV.3 and Proposition A.3 give nonnegativity and an alternating sum. Use natural logarithms for nats. Multiplying their bit values by $\ln 2$ gives the same units. The [project note of 11 October](audit/archive/retained-worktree-fragments-20261113/payload/shared-pending-v1/output/POSITIVE_CATEGORICAL_COMPONENT_BOUNDS_2026_10_11.md.txt) identifies the individual pattern probabilities in that sum. They give a geometric way to check for zero. We derive it next.

The [new comparisons](audit/research/component-bounds/README.md) go further. They show when a more complicated bound helps, give a strictly narrower interval using two moments, reduce three small cases to rational identities and prove how many series terms suffice after rescaling. They also show a limit. The narrower interval can still be less useful than a short series for a prescribed precision.

The question is numerical. Each answer concerns a given probability table. A recorded table does not give the true probabilities on new visits. None of these bounds measures sampling error or validates a continuous estimator.

---

## Which patterns decide the result?

Let $I$ be a nonempty finite set of source positions. Each source and the target $T$ take finitely many values. Fix a row $z$ with positive probability. Write $z_i$ for source $i$ and $t$ for the target in that row. For the informative component use the joint source distribution $Q$. For the misinformative one take $Q$ to be the distribution of the sources given $T=t$.

For a source row $x$, let $A(x)=\{i\in I:x_i=z_i\}$. For each subset $B$ of $I$, write $m_B=Q(A=B)$. The masses sum to one. In particular $m_I>0$. Use a nonempty family $\alpha$ of nonempty groups. Omit a group that strictly contains another in the same family. These families are the nodes of the order. The mass $u$ covered by $\alpha$ is the sum of $m_B$ over patterns containing at least one group of $\alpha$. Count each pattern once. Then $u\ge m_I>0$.

Write $\beta\preceq\alpha$ if every pattern covered by $\alpha$ is covered by $\beta$. The cumulative component $-\ln u$ is the sum of the component atoms at all nodes $\beta\preceq\alpha$. The inverse is unique. Start with the weakest node, then at each node subtract all the already determined contributions strictly below it.

Every subset of an uncovered pattern is uncovered. The empty pattern is uncovered. The full pattern $I$ is covered. List the maximal uncovered patterns as $B_1,\ldots,B_k$. Thus $k\ge1$. Maximal means that adding **any** remaining position gives a covered pattern. Put $w_i=m_{B_i}$. Form this list before examining which patterns have positive mass.

For example, with two sources and the rule requiring both, the maximal uncovered patterns are the two singletons. The empty pattern is uncovered too, but is contained in both. The rule accepting either source leaves only the empty pattern uncovered.

---

## A9. The localised inverse

Let $p_*$ be the component atom for $\alpha$ at $z$. In the following sum $D$ ranges over all subsets of the $k$ indices, including the empty set. Its size is $|D|$. Then

$$
 p_*=\sum_{D\subseteq\{1,\ldots,k\}}(-1)^{|D|}
             \left[-\ln\left(u+\sum_{i\in D}w_i\right)\right].
$$

**Proof.** Consider the nonempty proper subsets of $I$ ordered by inclusion. An ideal contains every smaller member of this order whenever it contains a given member. The nonempty uncovered patterns form an ideal $J$. Conversely, given $J$, add the empty pattern to the uncovered set. The minimal remaining patterns form a node. Indeed, each remaining pattern contains a minimal one by finite descent. These assignments are inverse. A weaker rule has a smaller ideal.

Write $F(J)$ for the cumulative component of the node for $J$. Let $\max J$ be its maximal patterns. Test the candidate inverse

$$
 g(J)=\sum_{D\subseteq\max J}(-1)^{|D|} F(J\setminus D).
$$

Sum $g(K)$ over ideals $K\subseteq J$. For a fixed ideal $L\subseteq J$, the terms in $F(L)$ come from adding to $L$ a subset of the minimal members of $J\setminus L$. Every predecessor of a deleted maximal member belongs to $L$. Conversely the added members are incomparable, and none lies below a member of $L$, so they can be deleted together.

If $L\ne J$ there are $r>0$ minimal choices. The coefficient is $(1-1)^r=0$. Only $L=J$ survives with coefficient one. This proves inversion. Each deleted pattern makes its disjoint cell newly covered, proving the displayed formula when $J$ is nonempty. For $J$ empty the inverse is $-\ln u$. Including the empty pattern gives one more term with $\ln(u+w_1)=\ln1=0$. Covering that pattern means accepting every row. An empty family would accept none.

---

## A9. An integral with one coordinate per pattern

For $x>0$ put $f(x)=-\ln x$. For each width $w\ge0$ define $\Delta_w f(x)=f(x)-f(x+w)$. These differences commute since translating by different widths commutes. Applying one difference per width at $u$ expands into precisely the alternating sum. From the fundamental theorem of calculus,

$$
 \Delta_w f(x)=-\int_0^w f'(x+y)\,dy .
$$

Apply this identity $k$ times. All arguments lie in the compact interval from $u>0$ to $u+\sum_iw_i$, on which the derivatives are continuous. Induction gives $f^{(k)}(x)=(-1)^k(k-1)!x^{-k}$. Thus the two signs cancel and the result is

$$
 p_*=(k-1)!\int_0^{w_1}\cdots\int_0^{w_k}
             \frac{dy_k\cdots dy_1}{(u+y_1+\cdots+y_k)^k}.
$$

The integrand is strictly positive. The box has zero volume exactly when some width is zero. This proves the zero criterion. It is often easier to check one missing pattern than to subtract nearly equal logarithms.

**How many widths?** Write $n=|I|$. The maximal patterns are pairwise incomparable under inclusion. In a uniformly random ordering of the positions, at most one maximal pattern is an initial segment. A specified pattern of size $j$ has probability $j!(n-j)!/n!=1/\binom nj$ to be that segment. The sum of these probabilities over the maximal patterns is at most one. The largest binomial coefficient is the central one, by taking successive ratios. Hence $k\le\binom n{\lfloor n/2\rfloor}$. This is [Sperner's bound](https://doi.org/10.1007/BF01171114) with [Lubell's argument](https://doi.org/10.1016/S0021-9800(66)80035-2). The rule accepting any $\lfloor n/2\rfloor+1$ matches attains it. Three sources need at most three widths. Four can need six.

---

## A10. Which component can vanish alone?

At every supported observation and every node, a positive misinformative atom implies a positive informative atom. The implication also holds for their joint-probability averages at each node.

**Proof.** Use the same rule and query for both components. The maximal patterns do not depend on the target distribution. For any pattern $B$ its source probability is at least

$$
 P(T=t)\,P(A=B\mid T=t).
$$

The first factor is positive. If all the conditional widths are positive, all the unconditional ones are too. Apply A9. For the average, a positive weighted sum of nonnegative conditional components has a positive term at a supported row. Its informative component is positive and has the same positive weight.

The converse fails. Take a single fair source bit $S$ and set $T=S$. At either supported row the informative component is $\ln2$ and the misinformative component is zero. The implication also gives no ordering of sizes. Let $T$ be fair with $P(S=0\mid T=0)=3/4$ and $P(S=0\mid T=1)=1/4$. At $S=0,T=1$ the two values are $\ln2$ and $\ln4$ respectively.

**A second proof.** For $0<u\le1$ expand $-\ln u=\sum_{j\ge1}(1-u)^j/j$. The power is the chance that $j$ independent auxiliary draws all miss the event. For each draw list include all subsets of its matching positions. Take the union of these collections. If any draw matches every source, that list contributes zero to every node. Otherwise the minimal subsets outside the collection form a node $\beta$. The draws all miss $\alpha$ exactly when $\beta\preceq\alpha$. Group the nonnegative terms by $\beta$. Uniqueness of the inverse gives the component atoms. A list of positive conditional probability also has positive unconditional probability. This proof from the [third-source study](audit/research/categorical-third-source-budget-sharpness/EXPOSITION.md) uses no independence of recorded rows.

---

## A11. How rare must a missing pattern be?

Write $W=\sum_iw_i$ and $C=(k-1)!\prod_iw_i$. Then

$$
 \frac{C}{(u+W)^k}\le p_*\le\frac{C}{u^k},
 \qquad p_*\le\min_i\ln(1+w_i/u).
$$

**Proof.** On the box the denominator in A9 lies between $u^k$ and $(u+W)^k$. Integrate the two constant bounds to obtain the first interval, called the rectangle interval below.

For the other bound, let $D_J(x)$ be the result of applying the differences with indices in a nonempty set $J$ to $-\ln x$. The same integral gives $D_J(x)\ge0$ for every $x>0$. It needs no normalisation. Keep an index $i$ and remove any other index $j$ from $J$. Then

$$
 D_J(u)=D_{J\setminus\{j\}}(u)-D_{J\setminus\{j\}}(u+w_j)
       \le D_{J\setminus\{j\}}(u).
$$

Continue until only $i$ remains. The last difference is $\ln(1+w_i/u)$. This proves the bound for every $i$.

A maximal uncovered mass that becomes small **relative to $u$** therefore forces the component to zero. A small absolute mass does not. Use two binary sources, a constant target and the rule requiring both. For $0<\epsilon<1/3$ take $u=w_1=w_2=\epsilon$, assigning the rest to no match. The component is

$$
 \ln\frac{(u+w_1)(u+w_2)}{u(u+w_1+w_2)}=\ln(4/3).
$$

Instead use $u=w_1=w_2=(1-\epsilon)/3$ and give no match mass $\epsilon$. Even the ratio of this last mass to $u$ tends to zero, but this pattern is not maximal. The component stays $\ln(4/3)$. Finally set $u=w_1=1/2$ and $w_2=0$. The answer is zero. Deleting the missing pattern would incorrectly give $\ln2$.

---

## Which quantities do the bounds use?

**One component.** Let $p_*$ be the informative or misinformative component of one categorical MGW atom, in nats, at an observation of positive mass. Compute the pattern probabilities without conditioning for the informative part. For the other part condition on the observed target. Use $u>0$ for the mass covered by the rule. Use $w_i$ for the mass of the $i$th maximal uncovered pattern, for $1\le i\le k$ and $k\ge1$. The patterns are distinct and uncovered, so $u+\sum_i w_i\le1$. If any width is zero, return zero before taking ratios. Assume henceforth that all widths are positive.

Put $C=(k-1)!\prod_i w_i$. Let $Z$ be the sum of independent auxiliary variables $Z_i$, each uniform on $[0,w_i]$. The density on the box is $1/\prod_i w_i$. The integral therefore gives $p_*=C\,\mathbb E[(u+Z)^{-k}]$. Only the integration variables must be independent. Define the mean $\mu$, the centred sum $\delta$, the variance $v$ and the fourth central moment $m$ by

$$
 \mu=\tfrac12\sum_i w_i,\qquad \delta=Z-\mu,\qquad
 v=\mathbb E[\delta^2],\qquad m=\mathbb E[\delta^4].
$$

Symmetry and independence give

$$
 v=\frac{\sum_i w_i^2}{12},\qquad
 m=\frac{\sum_i w_i^4}{80}
   +\frac{\sum_{i<j} w_i^2w_j^2}{24}
   =3v^2-\frac{\sum_i w_i^4}{120}.
$$

Indeed, integrating the second and fourth powers on $[-w_i/2,w_i/2]$ and dividing by $w_i$ gives $w_i^2/12$ and $w_i^4/80$. Odd powers have mean zero. In the expansion of the fourth power each pair of squares occurs six times.

Write $h=u+\mu$, $G=C/u^k$ and $J=C/h^k$. The rectangle has upper endpoint $G$. Set

$$
 D_2=\frac{Ck(k+1)v}{2},\qquad
 D_4=\frac{Ck(k+1)(k+2)(k+3)m}{24}.
$$

These are positive. Denote the second-order and paired fourth-order upper endpoints by $U_2$ and $U_{4s}$, respectively. Their formulas are

$$
 U_2=J+\frac{D_2}{u^{k+2}},\qquad
 U_{4s}=J+\frac{D_2}{h^{k+2}}+
 \frac{D_4}{2}\left(\frac1{u^{k+4}}+\frac1{(u+2\mu)^{k+4}}\right).
$$

---

## When does a higher order help?

**A12. Choosing the upper endpoint.** Both endpoints bound $p_*$ from above. At fixed proportions of the positive widths, there is exactly one positive value of $d=\mu/u$ where $U_{4s}=U_2$. Below this value $U_{4s}<U_2$. Above it $U_2<U_{4s}$. For every such box,

$$
 \min\{G,U_2,U_{4s}\}=\min\{G,U_{4s}\}.
$$

**Proof.** Put $f(y)=(u+y)^{-k}$. For a positive integer $\ell$ its derivative of order $\ell$ is $(-1)^\ell k(k+1)\cdots(k+\ell-1)(u+y)^{-k-\ell}$. Taylor's formula at $\mu$ through degree $\ell-1$ has remainder

$$
 \delta^\ell\int_0^1
 \frac{(1-t)^{\ell-1}}{(\ell-1)!}f^{(\ell)}(\mu+t\delta)\,dt .
$$

For $\ell=2$ the odd term has mean zero and the derivative is at most $f''(0)$. Integrating the weight gives $1/2$. This gives $U_2$. For $\ell=4$ the constant and quadratic terms give $J+D_2/h^{k+2}$ after averaging and multiplying by $C$. The derivative $f^{(4)}$ is convex. At two opposite offsets its average is at most the average of its endpoint values on $[0,2\mu]$. To see this, replace each value by the line through the endpoints. The two line values average to the midpoint of the line. The deviations $\delta$ and $-\delta$ have the same distribution. Their fourth powers agree. Integrating the weight gives $1/24$, so this calculation gives $U_{4s}$.

Introduce positive constants that depend only on the width proportions,

$$
 B=\frac{k(k+1)v}{2\mu^2},\qquad
 c=\frac{(k+2)(k+3)m}{24v\mu^2}.
$$

Put $x=(1+d)^{-1}$ and $t=(1+2d)^{-k-4}$. Divide the endpoints by $G$. Using $h/u=1+d$ gives

$$
 U_2/G=x^k+Bd^2,\qquad
 U_{4s}/G=x^k+Bd^2 x^{k+2}+Bc d^4(1+t).
$$

Since $d\cdot x=1-x$, we have $d\sum_{j=1}^{k+2}x^j=1-x^{k+2}$. Consequently

$$
 U_{4s}-U_2=GBd^3\left[c d(1+t)-\sum_{j=1}^{k+2}x^j\right].
$$

The bracket is continuous for $d\ge0$. The sum decreases strictly. The derivative of $d(1+t)$ is

$$
 \frac{(1+2d)^{k+5}+1-2(k+3)d}{(1+2d)^{k+5}}>0,
$$

because the binomial expansion gives $(1+2d)^{k+5}\ge1+2(k+5)d$. The bracket starts at $-(k+2)$ and is positive for $d>(k+2)/c$. This proves the unique crossing and both strict inequalities since $GBd^3>0$ for $d>0$. Every ratio can occur. Give the full pattern mass $1/(1+2d)$, divide the remaining mass in the chosen proportions among the maximal uncovered patterns, and give all other patterns mass zero.

---

## Can a simpler upper bound win?

If $U_2>G$, the second-order endpoint cannot lower the minimum. Suppose $U_2\le G$. Then $Bd^2\le1-x^k$. Put $H=c/B$. We need $H\le1$ and $2H\le1+2/k$. For $k=1$ the moment formula gives $m=9v^2/5$ and $H=9/10$. For $k\ge2$ use $m\le3v^2$ to get

$$
 H=\frac{(k+2)(k+3)m}{12k(k+1)v^2}
 \le\frac{(k+2)(k+3)}{4k(k+1)}
 \le\frac{k+2}{2k}\le1 .
$$

The middle step uses $k+3\le2(k+1)$. Now

$$
 1+2t/k-H(1+t)=(1-H)(1-t)+(1+2/k-2H)t\ge0 .
$$

As $0<x<1$ and $t<x^{k+1}$, the geometric sum gives

$$
 \frac{2t}{k}(1-x^k)\le2t(1-x)
 < 2x^{k+1}(1-x)< x^k(1-x^2).
$$

The last step uses $2x<1+x$. Thus

$$
 cd^2(1+t)\le(1+2t/k)(1-x^k)<1-x^{k+2}.
$$

The endpoint difference above is strictly negative. Hence $U_{4s}<U_2$ whenever $U_2\le G$. This proves the minimum identity.

**Why the proportions matter.** In units of one count, take a covered mass of 3 and two widths with sum 10. Divide the three numbers by 13 for probabilities. In each case $d=5/3$, $x=3/8$ and $t=(3/13)^6$. Widths $(5,5)$ give $c=1/3$. Widths $(1,9)$ give $c=427/1025$. Substitution gives

$$
 \tfrac13 d(1+t)
 <\tfrac38+\left(\tfrac38\right)^2+
 \left(\tfrac38\right)^3+\left(\tfrac38\right)^4
 <\tfrac{427}{1025}d(1+t).
$$

Thus the two Taylor endpoints exchange order. In both cases the rectangle is tighter still. An endpoint comparison does not measure the actual error of a point estimate.

---

## Which information about the widths helps?

**Keep two moments instead.** A moment of a variable is the mean of one of its powers. Put $r=\mu/h$ and $q=(\delta/\mu)^2$. Then $0<r<1$ and $0\le q\le1$. The first two moments of $q$ are $a=v/\mu^2$ and $b=m/\mu^4$. Define, for $0\le y\le1$,

$$
 F(y)=\tfrac12\big[(1-r\sqrt y)^{-k}+(1+r\sqrt y)^{-k}\big],
 \qquad H(y)=\int_0^1 F(yx^2)\,dx .
$$

Here $H$ is a function of one number. We no longer use the ratio $c/B$ from the endpoint proof. Average the two offsets $\pm\delta$ in the box integral. Since $u+Z=h+\delta$, the result is $p_*=J\mathbb E[F(q)]$. The function $H$ averages $F$ over a uniform point in $[0,1]$ before the last expectation.

For a function $f$ on $[0,1]$ and two numbers $A,B$ with $A^2<B<A<1$, define two weighted sums. Put

$$
 x_-=\frac BA,\quad \lambda_-=\frac{A^2}{B},\qquad
 x_+=\frac{A-B}{1-A},\quad
 \lambda_+=\frac{B-A^2}{1-2A+B}.
$$

The sums and the interval they define are

$$
 \begin{aligned}
 L(f,A,B)&=(1-\lambda_-)f(0)+\lambda_- f(x_-),\\
 U(f,A,B)&=(1-\lambda_+)f(x_+)+\lambda_+ f(1),\\
 \mathcal I(f,A,B)&=[L(f,A,B),U(f,A,B)] .
 \end{aligned}
$$

For the functions used below the lower sum cannot exceed the upper sum. A multiple of the interval by a positive number means that we multiply both endpoints by that number.

**A13. Tighter bounds from two moments.** For the stated positive widths, $p_*\in J\mathcal I(F,a,b)$. If $k\ge2$ then $p_*\in J\mathcal I(H,3a,5b)$ and both endpoints of this second interval are strictly inside the first. For $k=1$ use the first interval. For any zero width use $[0,0]$. For rational masses all these endpoints are rational. Frequency-weighted averages preserve containment. Subtracting the intervals in reverse endpoint order encloses the signed atom.

---

## Why do two points on each side suffice?

**Proof.** *The two weighted sums.* The comparison for two given moments is classical. See [Denuit, Lefèvre and Shaked, Theorem 5.2](https://files.ele-math.com/articles/mia-01-56.pdf). Here is a direct proof. From the assumptions, $0<x_+<A<x_-<1$ and both weights lie strictly between zero and one. The first distribution puts weight $\lambda_-$ on $x_-$ and the rest on zero. Its first two moments are $\lambda_-x_-=A$ and $\lambda_-x_-^2=B$. For the second distribution observe that

$$
 (1-\lambda_+)(1-x_+)=1-A,\qquad
 (1-\lambda_+)(1-x_+^2)=(1-A)(1+x_+)=1-B .
$$

It too has moments $A,B$. Thus the two sums give the same answer for every polynomial of degree at most two.

Suppose $f$ has three continuous derivatives on $[0,1]$ with $f'''>0$. For the lower sum put $p=x_-$ and $e=0$. For the upper sum put $p=x_+$ and $e=1$. Construct the quadratic

$$
 Q(y)=f(p)+f'(p)(y-p)+
 \frac{f(e)-f(p)-f'(p)(e-p)}{(e-p)^2}(y-p)^2 .
$$

It gives the required endpoint and interior values and $Q'(p)=f'(p)$. If $y$ differs from both points, choose $K$ so that $f(z)-Q(z)-K(z-p)^2(z-e)$ vanishes at $z=y$. It already has a double zero at $p$ and a zero at $e$. Apply Rolle's theorem three times, counting the zero of the first derivative at $p$. At some interior point $\xi$ the third derivative is zero. Hence $K=f'''(\xi)/6>0$. The error at $y$ has the sign of $y-e$. Thus for $e=0$ the quadratic lies below $f$. For $e=1$ it lies above. For any distribution on $[0,1]$ with moments $A,B$, its expectation of $Q$ equals the corresponding two-point sum for $f$. Equality in either bound requires all the probability on its two points.

For $F$, the binomial series in $r\sqrt y$ retains only even powers. Specifically the coefficient of $y^i$ is $\binom{k+2i-1}{2i}r^{2i}>0$ for every integer $i\ge0$. For $H$ this coefficient is divided by $2i+1$. Both series converge for $|y|<1/r^2$ and $1/r^2>1$. Termwise integration and three differentiations on $[0,1]$ are valid. Both third derivatives are strictly positive, also at zero. The sum of the uniforms has a density that is positive in the interior of its range. Each interior value is the sum of interior points of the intervals, with a neighbourhood of choices for all but the last point. Hence $q$ has positive variance and takes values in $(0,1)$ almost surely. Therefore $a^2<b<a<1$, and the first comparison applies.

---

## What extra fact makes the second interval tighter?

*A random upper limit.* Suppose $k\ge2$. The density of the sum of two centred uniforms is proportional to the overlap length of two intervals as their centres separate. It is even, continuous, piecewise linear and nonincreasing on the positive half-line. It vanishes at the ends of its support. To add a centred uniform of half-width $b_0>0$ to a sum with such an even density $f_0$, take the average of $f_0$ over $[x-b_0,x+b_0]$. For $x>0$ its derivative is

$$
 \frac{f_0(x+b_0)-f_0(x-b_0)}{2b_0}\le0
$$

because $x+b_0\ge |x-b_0|$. This preserves evenness, absolute continuity and zero endpoint values. Thus the density $g$ of $|\delta|/\mu$ on $[0,1]$ is nonincreasing and absolutely continuous, with $g(1)=0$.

Use the mixture argument in [Denuit, Lefèvre and Shaked, proof of Theorem 5.4](https://files.ele-math.com/articles/mia-01-56.pdf). First draw an upper limit $R$ in $[0,1]$. Then draw a uniform point on $[0,R]$. This is a mixture of uniform distributions. Choose $R$ with density $-s g'(s)$ for $0<s<1$. This density is nonnegative almost everywhere. Integration by parts gives total mass $[-s g(s)]_0^1+\int_0^1g(s)\,ds=1$. Let $V$ be independent and uniform on $[0,1]$. Conditional on $R=s$, the product $RV$ has density $1/s$ on $[0,s]$. Its density at $0<x<1$ is therefore

$$
 \int_x^1 (1/s)(-s g'(s))\,ds=g(x)-g(1)=g(x).
$$

Consequently $q$ has the same distribution as $R^2V^2$. The second and fourth moments of $V$ are $1/3$ and $1/5$. Hence $\mathbb E[R^2]=3a$, $\mathbb E[R^4]=5b$ and $\mathbb E[F(q)]=\mathbb E[H(R^2)]$. The variable $R$ has a density, so its square has positive variance and lies strictly between zero and one almost surely. Thus $(3a)^2<5b<3a<1$. The second comparison applies. For $k=1$ the variable $|\delta|/\mu$ is itself uniform. A constant $R=1$ gives $3a=5b=1$. The second formula with its denominators cannot be used.

---

## Why is the improvement strict?

*Strict improvement.* Use each of the two proposed distributions with moments $3a,5b$ in place of $R^2$. Multiply its value by an independent $V^2$. The new variable has moments $a,b$. Each proposed distribution has positive probability at a strictly positive point. Multiplication by $V^2$ then gives a continuous part, which cannot be concentrated on the two interpolation points of either bound for $F$. Thus the two expectations of $F$ both lie strictly inside $\mathcal I(F,a,b)$. By conditioning they are the two endpoints of $\mathcal I(H,3a,5b)$. These endpoints are distinct since the actual $R^2$ also gives strict inequalities.

*Rational expressions.* To evaluate the functions put $z=r\sqrt y$. Giving the two powers in $F$ a common denominator and cancelling odd powers gives

$$
 F(y)=\frac{\sum_{2i\le k}\binom{k}{2i}(r^2y)^i}{(1-r^2y)^k}.
$$

For $k\ge2$ and $z>0$, integrate $(1\pm zx)^{-k}$ in $x$ from zero to one. The two constant terms cancel. Thus

$$
\begin{aligned}
 H(y)&=\frac{(1-z)^{1-k}-(1+z)^{1-k}}{2z(k-1)}\\
 &=\frac{\sum_{2i+1\le k-1}\binom{k-1}{2i+1}(r^2y)^i}
 {(k-1)(1-r^2y)^{k-1}} .
\end{aligned}
$$

In each sum $i$ ranges over nonnegative integers. The second formula also gives $H(0)=1$. All denominators are positive. This proves rationality.

*Averages and differences.* Multiply the lower and upper endpoints by the same nonnegative row weight, then sum each side. This preserves both inequalities. If the two component intervals are $[L_+,U_+]$ and $[L_-,U_-]$, their difference lies in $[L_+-U_-,U_+-L_-]$. A lower limit above zero certifies a positive atom. An upper limit below zero certifies a negative atom. Two zero endpoints certify zero. Any other interval leaves the sign open under this rule.

---

## Can a short summary give the exact logarithm argument?

**A different use of the same inputs.** The two-moment proof compares the averages of a function over distributions that share specified moments. Its extreme distributions need not arise from sums of uniforms. Can a calculation that uses the actual widths do better? With at most three widths the same short summaries even determine the exact argument of the logarithm.

**A14. Exact ratios for up to three widths.** For $k$ positive widths put $s=1-r$, $t=1+r$ and $E=2r^2(1-3a)$. Let $\rho=\exp(p_*)$. For $1\le k\le3$,

$$
 \rho-1=
 \begin{cases}
  J/s & k=1,\\
  J/(st) & k=2,\\
  J/\bigl[s(st^2+Et-J/2)\bigr] & k=3 .
 \end{cases}
$$

All denominators are positive. Different patterns may have equal widths.

**Proof.** Divide all masses by $h$. Then $u/h=s$ and $(u+2\mu)/h=t$. The common scale cancels from the alternating sum of logarithms, since the signs sum to $(1-1)^k=0$. Exponentiation puts odd-sized subsets in the numerator and even-sized subsets in the denominator. Let $x,y,z$ denote the scaled widths, using only the first $k$ letters. For one width $\rho=(s+x)/s$ and $J=x$. For two widths $\rho=(s+x)(s+y)/(st)$, with $s+x+y=t$. Subtracting the denominator from the numerator gives $xy=J$.

For three widths write $S=x+y+z=2r$. Then $xyz=J/2$ and

$$
 xy+xz+yz=\frac{S^2-(x^2+y^2+z^2)}2
 =\frac{4r^2-12a r^2}2=E .
$$

The three scaled pair sums including covered mass are $t-x,t-y,t-z$. Their product is $t^3-St^2+Et-xyz=st^2+Et-J/2>0$. Consequently

$$
 \rho=\frac{t(s+x)(s+y)(s+z)}{s(t-x)(t-y)(t-z)}
 =\frac{t(s^2t+Es+xyz)}{s(st^2+Et-xyz)} .
$$

The numerator minus the denominator is $(t+s)xyz=2xyz=J$. This proves the formula.

For example, with $u=1/5$ and two widths $2/5$, we have $h=3/5$, $J=4/9$ and $r=2/3$. Thus $\rho=1+(4/9)/(5/9)=9/5$. No extreme distribution is needed.

---

## How many terms give a relative guarantee?

**Rescale before taking logarithms.** In the next result, the width of an interval $[L,L+W]$ is $W$. When $L>0$, any value inside differs from the arithmetic midpoint by at most $W/2$. Its relative error is at most $W/(2L)$. This rule can be conservative.

**A15. Relative error after range reduction.** For each argument $\rho\ge1$ write $\rho=2^e H_0$ with an integer $e\ge0$ and $1\le H_0<2$. For both $\ln H_0$ and $\ln 2$, use the first $j\ge1$ terms of the odd-power series and the remainder bound below. Add the intervals with weights $1$ and $e$. For $\ln\rho>0$, the relative error of the arithmetic midpoint is at most

$$
 \frac{9}{16(2j+1)9^j}.
$$

The same bound holds for every finite nonnegative weighted sum of these logarithms with positive value. Two terms suffice for one per cent. Five suffice for four parts per million. For each tolerance every smaller positive number of terms fails the stated interval test at $\rho=2$.

**Proof.** Choose the largest integer $e$ such that $2^e\le \rho$ and put $H_0=\rho/2^e$. Then $\ln\rho=\ln H_0+e\ln2$. For either argument $x\in[1,2]$ put $z=(x-1)/(x+1)$. Thus $0\le z\le1/3$ and $x=(1+z)/(1-z)$. Integrating the geometric series for $2/(1-t^2)$ from zero to $z$ gives a lower endpoint $L_j$ and a width $W_j$,

$$
 L_j=2\sum_{i=0}^{j-1}\frac{z^{2i+1}}{2i+1},\qquad
 0\le\ln x-L_j\le W_j=
 \frac{2z^{2j+1}}{(2j+1)(1-z^2)} .
$$

Indeed the omitted integrand is $2t^{2j}/(1-t^2)$. Bound its last factor by $1/(1-z^2)$ before integrating. For $z>0$ the lower endpoint is at least $2z$. Hence

$$
 \frac{W_j}{2L_j}\le
 \frac{z^{2j}}{2(2j+1)(1-z^2)}
 \le\frac{9}{16(2j+1)9^j}.
$$

For $z=0$ both endpoints vanish. The width inequality before division therefore holds also in that case. Nonnegative weighted addition preserves the inequality. A positive sum has at least one positive term of positive weight and thus a positive lower endpoint. Substitution gives $1/720$ for $j=2$ and $1/1154736$ for $j=5$.

For $\rho=2$ the only nonzero contribution uses $z=1/3$. One term gives $L_1=2/3$, $W_1=1/36$ and $W_1/(2L_1)=1/48$. For four terms the same substitution gives

$$
 L_4=2\left(\frac13+\frac1{81}+\frac1{1215}+\frac1{15309}\right)
 =\frac{53056}{76545},\qquad
 W_4=\frac{2}{9\cdot3^9(1-1/9)}=\frac1{78732}.
$$

Thus $W_4/(2L_4)=35/3820032>4/10^6$. Fewer terms increase the width and decrease the lower endpoint. The failed test concerns the interval. The actual midpoint error can be smaller.

**Meaning for the calculation.** An exact ratio identifies an exact zero when it equals one. For a positive component the short series gives a uniform relative guarantee only after the change of scale. If an application needs the sign of a very small *difference*, compare exact products when available. Subtracting two very accurate positive values can still leave an interval containing zero. All these statements assume exact arithmetic on the inputs. A machine implementation must also bound roundoff.

---

## One small value by four calculations

Take 100 rows, two binary sources, a constant target and the rule requiring both sources to agree with $(0,0)$. There are 80 matches on both, one on the first alone, one on the second alone and 18 on neither. Here $u=4/5$ and both widths are $w=1/100$. Their sum is $2w$. The exact component in nats is

$$
 p_*=\ln\frac{0.81^2}{0.80\cdot0.82}=\ln(6561/6560).
$$

**Rectangle.** A11 gives $L=1/6724$ and $U=1/6400$. For a fixed estimate $b$ in this interval the relative error $|b-p_*|/p_*$ is largest at one of the endpoints, by monotonicity on each side of $b$. With $b=\sqrt{LU}=1/6560$ the two endpoint errors are $1/40$ and $1/41$. The worst is $2.5\%$. The arithmetic midpoint instead permits $(U-L)/(2L)=81/3200$, or $2.53125\%$.

**Second order.** Here $C=w^2$, $\mu=w$ and $v=w^2/6$. The second derivative decreases, so using its smallest instead of its largest value in the proof of A12 gives the lower endpoint. This yields

$$
 L_2=\frac1{6561}+\frac1{32\cdot 41^4},\qquad
 U_2=\frac1{6561}+\frac1{81920000}.
$$

For the arithmetic midpoint the relative error is at most

$$
 \frac{U_2-L_2}{2L_2}=\frac{1743657921}{463006274560000}<4\times10^{-6}.
$$

**A short series for this ratio.** Put $x=1/6561$. Then $p_*=-\ln(1-x)=\sum_{j\ge1}x^j/j$. After three terms the remainder is positive and at most $x^4/[4(1-x)]$. Since $p_*\ge x$, the relative width is at most $1/1129545959040<10^{-12}$. The target is constant. Both component distributions are therefore identical, which proves that the signed atom is exactly zero. Subtracting two copies of a nonzero-width interval alone would leave the sign open.

---

## Why a higher order can be worse

With two equal widths $w$, the fourth central moment from A12 is $m=2w^4/80+6(w^2/12)^2=w^4/15$. The upper endpoint $U_4$ before pairing uses the maximum fourth derivative. Thus

$$
 U_4=J+D_2/h^4+D_4/u^6.
$$

Now take $u=1/5$, $w=2/5$ and no mass outside these patterns. Then $C=4/25$, $\mu=2/5$, $v=2/75$, $m=16/9375$ and $J+D_2/h^4=44/81$. The component is $\ln(9/5)$. Direct substitution gives

$$
 G=4< U_2=\frac{76}{9}
 <U_{4s}=\frac{44}{81}+\frac{32}{3}\left(1+\frac1{5^6}\right)
 < U_4=\frac{1772}{81}.
$$

Pairing improves the fourth-order upper endpoint. It still loses to second order. The rectangle beats both on this example. Intersect valid intervals by taking the largest lower and smallest upper endpoint. A12 explains why $U_2$ cannot reduce the upper endpoint if the other two choices $G$ and $U_{4s}$ are available.

**Why symmetry matters.** Consider a different variable $X$ taking values zero and $1/15$ with respective probabilities $1/4$ and $3/4$. For $h_1(s)=(1+s)^{-1}$ the exact mean of $h_1(X)$ is $1/4+(3/4)(15/16)=61/64$. The two deviations from the mean $1/20$ are $-1/20$ and $1/60$. Their second, third and fourth moments are $1/1200$, $-1/36000$ and $7/4320000$ by direct averaging.

Omitting the cubic term would give the supposed upper endpoint

$$
 h_1(1/20)+\frac{h_1''(1/20)}{2400}
 +\frac{7h_1^{(4)}(0)}{24\cdot4320000}
 =\frac{4236807203}{4445280000}<\frac{61}{64}.
$$

The integration variables for the box cannot have this asymmetric sum.

---

## A check on two office data sets

Use the [retained joint counts](audit/archive/retained-worktree-fragments-20261113/payload/shared-pending-v1/output/data/component-bound-screen-20261011/input-analysis.json.txt). The three inputs in order are light, carbon dioxide and temperature. Each has four labels. A row is a combination of the three labels and one target value, with its observed count. Use each table as its own probability distribution, dividing every count by its table total. No new predictors are fitted.

* [UCI 357](https://archive.ics.uci.edu/dataset/357/occupancy+detection) gives two tables of 2,665 and 9,752 observations. The target is absence or presence.
* [UCI 864](https://archive.ics.uci.edu/dataset/864/room+occupancy+estimation) gives five days with 126, 1,716, 1,063, 997 and 1,048 observations, and their pool of 4,950. Use counts zero to three as the target and repeat after merging every positive count into one class. The days, pool and recoded tables overlap.

For each of these $2+2(5+1)=14$ tables, list all nonempty families of nonempty subsets of the three positions. Discard families containing a group that strictly contains another. There are seven possible single groups, nine incomparable pairs and two incomparable triples. This gives 18 rules. For each of the 109 occupied rows over all tables, calculate both components at all rules. There are $109\times2\times18=3924$ local values. Weighting by the row frequencies gives $14\times2\times18=504$ means.

**Sign reference.** At each rule and each occupied row $z$ with count $n_z$ write $\rho_{z,+},\rho_{z,-}$ for the two exact ratios in A14. If $N$ is the total, the signed mean is

$$
 \frac1N\ln\left(\frac{\prod_z\rho_{z,+}^{n_z}}{\prod_z\rho_{z,-}^{n_z}}\right).
$$

Compare the products directly. Of 252 signed means, 89 are positive, 15 are negative and 148 are zero. The [earlier exact product calculation](audit/formal/sxpid3-decoded-real-means/README.md) already suffices for signs. No mixture bound is needed for it.

---

## Six methods on exactly the same rows

For a positive component interval $[L,U]$ with $L>0$, require $(U-L)/(2L)$ at most the tolerance. For a signed mean use the interval subtraction in A13. Count any undecided sign as open. Run these rules on rational endpoints before rounding for display.

**Six choices.** The first uses $U_2$ from A12 and its lower counterpart with $u+2\mu$ in place of $u$ in the correction. The second keeps just the first moment $a$ of $q$. Convexity of $F$ puts $JF(a)$ below the expectation scaled by $J$. The line through the endpoints puts $J[1-a+aF(1)]$ above. The next two choices are the basic and mixture intervals in A13. Use the basic one for a single width. The last two methods combine A14 and A15 with two or five terms.

![Checks of signed averages and of precision on positive component means](audit/research/component-bounds/figures/component-precision.svg)

The left column counts signs proved among the 104 nonzero differences. The right counts relative precision on the 184 positive means before subtraction. A difference of zero and a zero component are separate events. The mixture closes the eight signs left open by the basic rule. Both short series also settle those signs. Only the longer series certifies four parts per million on every positive mean here.

The comparison uses exact arithmetic. It measures no speed advantage. The two data sets do not give 14 independent trials. Success on their counts is not a guarantee for future sensor readings.

---

## What do the unsuccessful calculations tell us?

In this table each precision entry counts guarantees, rather than measurements of the actual error. The two local columns use 2,085 positive local values. The next two columns use 184 positive means. The last column uses all 252 signed means. Write **ppm** for parts per million.

| Interval | Local 1% | Local 4 ppm | Mean 1% | Mean 4 ppm | Open |
|:---------------------|------:|------:|------:|------:|-----:|
| Second order | 957 | 313 | 21 | 0 | 55 |
| One moment | 1,384 | 622 | 58 | 6 | 17 |
| Two moments | 1,607 | 1,019 | 87 | 23 | 8 |
| Mixture | 1,836 | 1,195 | 120 | 29 | 0 |
| Ratio, two terms | 2,085 | 1,284 | 184 | 49 | 0 |
| Ratio, five terms | 2,085 | 2,085 | 184 | 184 | 0 |

For one, two and three widths, respectively, the mixture calculation certifies four parts per million on 727 of 1,021, 444 of 910 and 24 of 154 positive local values. The counts for positive means are 9 of 80, 20 of 92 and 0 of 12. The method is useful for some questions even where it cannot deliver high relative precision.

Among the 2,085 positive local components, the paired fourth-order upper endpoint beats the second-order one 1,595 times and loses 490 times. The rectangle beats the paired endpoint 521 times. The single-width logarithm bound from A11 beats even the mixture **upper** endpoint 1,069 times. To decide a sign one usually needs a lower endpoint as well.

Applying the series to each row's ratio $\rho_{z,+}/\rho_{z,-}$ also gives the correct 252 signs with either length. For a ratio below one, invert the ratio, then negate the logarithm and reverse the limits. A relative guarantee on nonnegative terms does not survive subtraction in general.

---

## One sign recovered and four false residues

Use bits 1, 2 and 4 for the three source positions. A group has the sum of its bits as its code. Separate alternative groups with a plus sign. For example, 01+06 requires a match on light or a match on **both** carbon dioxide and temperature.

**A sign that the basic interval misses.** Use the earlier UCI 357 table. For each query, count the covered rows and the rows that match only positions 2 or 3, respectively. These last two patterns are the maximal uncovered ones. Repeat within its target class. For example, the query $(0,0,1)$ at target zero occurs 1,303 times. Its three counts are $(1801,74,0)$ out of 2,665 and $(1655,16,0)$ out of 1,693. Both components vanish at this row. Repeat over all 19 occupied rows, weighting each by its count divided by 2,665.

Subtract the averaged intervals before rounding. In units of $10^{-7}$ nats, round lower limits down and upper limits up to integers. The basic two-moment calculation gives $[-48504,1524]$. The mixture gives $[-7122,-4892]$. Five series terms give $[-5984,-5983]$. Only the last two of these three calculations settle the negative sign. This is a distinction between numerical certificates, with no change in data.

**A decimal can suggest the wrong sign.** Take the pooled presence table from UCI 864. For 03+05+06 any two matches suffice. At $(0,0,0)$ with target zero the row count is 4,502. The covered count and the three single-match counts are $(4699,141,0,0)$ out of 4,950. Within target zero they are $(4585,71,0,0)$ out of 4,656. Every one of the ten occupied rows has a missing width for each component. Both means and the difference are zero.

The [old decimal output](audit/archive/retained-worktree-fragments-20261113/payload/shared-pending-v1/output/data/component-bound-screen-20261011/analysis-normal.json.txt) gives $10^{-80}$ nats for this informative mean and difference. It gives $10^{-80}$ and $-10^{-80}$ nats for the misinformative means at 05 and 07 on 10 January 2018 in the four-class table. All four values are exactly zero. The separate interval and product checks already gave the correct signs.

---

## What did Lean check about the mixture?

The [component proof](audit/research/component-bounds/README.md) contains 227 theorem declarations among 301 names. It includes local support, the alternating sum, repeated integration, rational bounds, the crossing in A12, strict improvement in A13, the ratios and the series. These names include intermediate steps. The [direct uses](audit/research/result-map/USES.md) show how the compiler checked separate applications. A changed use must give the expected type error. For example, increasing a valid upper bound can leave a true statement. Its proof may still fail when applied directly to the new expression. This failure does not refute the new statement.

The formal proof of A13 avoids assuming a probability density theorem. It works with repeated one-dimensional integrals. Here is why the alternative argument works. For a function $f$ and point $p$ use a function $g$ such that $f(x)=f(p)+(x-p)g(x)$. This equation also holds at $x=p$. Repeat at $p$ and then at the endpoint $e$. With the next functions $h$ and $j$, the result is

$$
 f(x)=f(p)+(x-p)g(p)+(x-p)^2 h(e)+(x-p)^2(x-e)j(x).
$$

For the functions in A13 one can choose $j$ positive. For example, for $t=r^2$ the factor $W(x)=1/(1-tx)$ has $g(x)=tW(p)W(x)$. For a product of two functions $a,b$ use $g_a(x)b(x)+a(p)g_b(x)$. The numerators of $F$ and $H$ have nonnegative coefficients and positive constants. Repeated application gives nonnegative factors, with a strictly positive term from the reciprocal factor. This supplies the two supporting quadratics by exact algebra.

The proof also checks the moment restrictions from the widths. If $S=\sum_iw_i$, $T=\sum_iw_i^2$ and $U=\sum_iw_i^4$, then $3a=T/S^2$ and $5b=(5T^2-2U)/(3S^4)$. For at least two positive widths, $T^2-U$ is a sum of strictly positive products $w_i^2w_j^2$ over ordered distinct indices. Each $w_iw_j\le T$ gives $T^2-U\le T(S^2-T)$. Hence $(3a)^2<5b<3a<1$ by substitution and $T<S^2$.

---

## Why compare integrals of the errors?

Put $q=(x/\mu)^2$ for $0\le x\le\mu$. The integral of the even function $F((s/\mu)^2)$ from zero to $x$ is $xH(q)$ by substituting $s=xv$. Take either supporting quadratic $Q(y)=A+By+Dy^2$ for $H$ from the previous calculation. Its integral counterpart is $xQ(q)$. The derivative of this last expression is

$$
 A+3B(x/\mu)^2+5D(x/\mu)^4.
$$

This explains the factors 3 and 5. One cannot infer an inequality for the derivatives just from an inequality for the integrals.

**The missing step.** For the lower bound put $P(x)=x[H(q)-Q(q)]$ on $[0,\mu]$. This integrates $F((s/\mu)^2)-A-3B(s/\mu)^2-5D(s/\mu)^4$ from zero to $x$. For the upper bound reverse the subtraction. Extend by $P(-x)=-P(x)$. In both cases $P(x)\ge0$ for $0\le x\le\mu$. If $b_0>0$ is the half-width of the next uniform variable, integrating after averaging over that variable gives

$$
 \frac1{2b_0}\int_{-b_0}^{b_0}\left[P(x+y)-P(y)\right]dy
 =\frac1{2b_0}\int_{|x-b_0|}^{x+b_0} P(y)\,dy\ \ge0 .
$$

Indeed the centred integral of $P(y)$ is zero. If $x<b_0$ the two portions around zero cancel. Use only offsets whose sum stays in $[-\mu,\mu]$. The averaged integrand is even again. Repeat until one uniform variable remains. Its mean difference is the remaining integral from zero to its half-width divided by that half-width. This proves the bound. Taking expectations of the polynomial gives $A+3Ba+5Db$. The [strict comparison](audit/research/component-bounds/StrictPrimitive.lean) integrates a strict gap on an interval avoiding a contact point.

This argument and the density argument use the same definitions and are part of the same study. Formal checking covers the stated real and finite objects. It cannot certify calibration of a physical sensor.

---

## Rust implementation and computational cost

These checks use finite joint counts and exact rational arithmetic around logarithms. The stable Rust function `pid_core::stable::categorical::discrete_sxpid_n_averaged` computes categorical shared exclusions for two to four aligned sources and one aligned target without an optional feature. It gives floating-point values. The [implementation](crates/pid-core/src/sxpid.rs) and the [cost reference](RUST_IMPLEMENTATION_AND_COST.md) describe that computation. The new interval comparisons are offline research programs. No new Rust bound, online guarantee or learner is claimed.

For $s$ occupied rows, $n$ sources and $m_0$ rules, comparing all ordered pairs of rows takes order $ns^2$ symbol comparisons. A direct array of masses for one query has $2^n$ entries. Each rule can be checked against each pattern by trying its groups. Retain possible patterns with zero counts. The office check has $n=3$ and $m_0=18$. Given the $k$ widths, their powers and product take order $k$ operations. The two polynomial numerators can be evaluated by multiplying by the next linear factor and keeping the even and odd parts separately. This takes order $k$ operations.

The general alternating product uses $2^k$ factors. The three closed forms avoid that expansion here. A rescaled logarithm costs $j$ series terms per argument. These counts omit integer bit costs, input storage, rule generation and output vectors of length $m_0$. Multiplicities can make products large. There is no timing claim. A stopped calculation, unsupported input or failed check produces no valid conclusion.

The [comparison](audit/research/component-bounds/compare.py) and [second calculation](audit/research/component-bounds/recount.py) use different ways to count matches and evaluate the functions. They share the input tables. The [controls](audit/research/component-bounds/test.py) include omitted comparisons. The [solver checks](audit/research/component-bounds/smt/PLAN.md) test 20 arithmetic implications and 12 examples using Z3 and cvc5. The same formulas go to both. The solvers do not prove the integration argument. See the [limits and older solutions](audit/research/component-bounds/REVIEW.md).

---

## Why the nominal 95% range has coverage 64/81

**Coverage** is the probability, over repeated original samples, that the interval contains the population value. A label on a range of resampled values cannot guarantee its coverage.

Draw four independent binary targets with probability $p=1/3$ of one. Both sources copy the target. For either switch the matching event identifies the target with certainty. Thus the average shared value of Makkeh, Gutknecht and Wibral equals the binary entropy. In natural logarithms and with $0\ln0=0$ it is

$$
H(p)=-p\ln p-(1-p)\ln(1-p),\qquad H(1/3)=\tfrac13\ln(27/4)\ \text{nats}.
$$

Each **bootstrap resample** draws four original rows with replacement. With $k$ ones it gives $H(k/4)$. Reset seed 7 for each original sample. Use block length one and 200 resamples. Sort their entropies in increasing order. Entries 5 and 194, counting from zero, give the nominal 95% range. The only possible values are $0$, $H(1/4)$ and $\ln 2$. Only the last exceeds $H(1/3)$. Call a resample **balanced** if it has exactly two ones. Only balanced resamples reach this last value.

**Which samples contribute?** A sequence with $r$ ones has probability $2^{4-r}/81$. Write a sequence as an integer, adding 1, 2, 4 and 8 for ones in the respective positions. Flipping all four labels preserves the number of resamples with exactly two ones. The program ran both sequences in each pair.

| Sequence numbers | 0 and 15 | 1 and 14 | 2 and 13 | 3 and 12 |
|:---|---:|---:|---:|---:|
| Balanced out of 200 | 0 | 36 | 41 | 69 |

| Sequence numbers | 4 and 11 | 5 and 10 | 6 and 9 | 7 and 8 |
|:---|---:|---:|---:|---:|
| Balanced out of 200 | 42 | 72 | 73 | 47 |

Both constant samples give $[0,0]$. Their probability is $(1-p)^4+p^4=17/81$. For every other sample, between 36 and 73 resamples are balanced. This puts index 194 in the highest group and index 5 below it. All 14 intervals contain the population value. The probability covered is $1-17/81=64/81$. This conclusion uses the fixed procedure and seed. [Derivation and software](FINITE_COPY_BOOTSTRAP_COVERAGE.md) · [Stored endpoints](audit/evidence/finite-copy-bootstrap-coverage/README.md)

---

## What did a proof or a test establish?

**Choose a question before counting results.** Can we trust the sign on this count table? Read C5 and C11. Does it carry over to new trials? Read D6 to D8 for the sampling assumptions. Does the sign decide whether to buy a sensor? Read G and J. The loss of a missed contact may matter more than average information. A proof for one question cannot settle the others by itself.

**Reading key.** The next pages cover all 98 selected statements. The letter and number identify a row in the [register](audit/research/result-map/README.md). An entry names its type, evidence, argument and main limitation. Read the letters after its type together. The types describe how the results are stated. Evidence marks can overlap. They are selective. For example, B2 has an open question even though no entry has the letter O.

| Mark | Meaning in this register |
|:---|:---|
| P | An earlier source supplies a definition or result. |
| R | A project argument is available. It can rederive a known result. |
| T | The symmetric response has a supplementary derivation. |
| X | A counterexample rejects a proposed statement. |
| B | A finite check covers only the specified cases. |
| E | A program ran on specified inputs. |
| L | A formal tool checked a stated part of the argument. |
| O | An obligation remains open. |

**Check the correspondence.** The Lean proof assistant checks a statement under precise definitions. Compare the definitions with the source paper. A program that reads a sensor log may use different labels, ordering, arithmetic or units. A solver checks the formula sent to it. An omitted premise or a change of quantifier can change the answer.

Of the 98 statements, 32 carry L and 33 carry E. Twelve carry both. The [79 direct uses of proofs](audit/research/result-map/USES.md) concern 23 headings. Each use has a changed version with an expected diagnostic. Even a weaker conclusion can fail when one tries to use a proof with the wrong type. That failure does not show the conclusion is false.

Read the [individual limitations](audit/research/result-map/SCOPE.md), [proof declarations](audit/research/result-map/LEAN.md) and [input dependencies](audit/formal/sxpid3-count-intervals/DEPENDENCIES.md) separately. One mathematical result may need many declarations. The counts give no total of original discoveries.

---

## A1–A4. Events and contributions

**A1. Gibbs inequality.** Lemma. P,L. [Source](audit/research/statement-proofs/README.md)

This earlier result compares two distributions on a finite alphabet. Both must sum to one. Skip terms with zero weight. For a finite value, the reference must give positive probability to every outcome with positive weight under the first distribution.

**A2. What holds for every finite distribution.** Proposition. P,R,L. [Source](audit/research/statement-proofs/README.md)

The formal steps include local component signs, subtraction, reconstruction and renaming. These are separate identities. Inspect the event and the support of the logarithms before combining them. A signed contribution may be negative.

**A3. Target chain rule.** Proposition. P,L. [Source](audit/research/statement-proofs/README.md)

Apply the logarithm law on a supported observation and then average. The second term uses the conditional law. This does not justify splitting sources in the same way.

**A4. Order reverses implication.** Theorem. P,R,L. [Source](audit/research/statement-proofs/README.md)

The order on collections reverses implication of their match events. Test all possible agreement patterns. Inclusion on one small recorded support is a weaker condition.

---

## A5–A8. Events and contributions

**A5. Antisymmetry on antichains.** Lemma. R,L. [Source](audit/research/statement-proofs/README.md)

Each collection must be an antichain. Without that condition a redundant branch can leave the event unchanged and break recovery of the original collection.

**A6. Events shrink up the lattice.** Proposition. R,L. [Source](audit/research/statement-proofs/README.md)

The set inclusion holds for the stated order. Strict reduction of probability needs mass on the difference. A pair of equal probabilities need not identify the events.

**A7. Recovering the order from events.** Theorem. R,L. [Source](audit/research/statement-proofs/README.md)

Pattern witnesses give the converse on a sufficiently rich domain. A variable with only one possible state can remove a needed witness. See also B1 and B2 for test data.

**A8. Source-marginal factorisation.** Proposition. P,R,L. [Source](audit/research/statement-proofs/README.md)

Group observations by their source tuple. The informative part depends on these source frequencies alone. The target still enters the other component and the signed result. This is the premise behind G2.

---

## A9–A12. Events and contributions

**A9. Localised inverse and box integral.** Theorem. P,R,L,E. [Source](audit/research/component-bounds/README.md)

Local inversion leaves an alternating sum indexed by maximal failing patterns. Positive covered mass gives a regular integrand. Check the occurrence of each width, including repeated values. This result is for finite labels.

**A10. Positive misinformative atoms require positive informative atoms.** Corollary. R,L. [Source](audit/research/component-bounds/README.md)

For a supported query a positive misinformative atom requires a positive informative one. Check the inclusion of patterns after conditioning. The converse fails if conditioning removes a required pattern.

**A11. Elementary bounds.** Corollary. R,L. [Source](audit/research/component-bounds/README.md)

Bounds apply to each nonnegative component separately. For a signed difference subtract the opposite endpoints. Shared support alone cannot settle a near cancellation.

**A12. Choosing the upper endpoint.** Theorem. R,L,E. [Source](audit/research/component-bounds/README.md)

Compare upper estimates under the specified width and order conditions. A higher order need not reduce the error. This proves an endpoint rule for the supplied estimates, with no speed claim.

---

## A13–A15. Events and contributions

**A13. Tighter bounds from two moments.** Theorem. R,L,E. [Source](audit/research/component-bounds/README.md)

Use the actual widths and the second and fourth moments. The formal proof checks the weak bounds. The written strict improvement needs at least two widths and all must be positive. With a zero width use zero before dividing.

**A14. Exact ratios for up to three widths.** Proposition. R,L,E. [Source](audit/research/component-bounds/README.md)

The rational logarithm argument can be recovered for one, two or three positive widths. Count widths, not sources. Recovery of the argument does not give a representable floating logarithm.

**A15. Relative error after range reduction.** Corollary. R,L,E. [Source](audit/research/component-bounds/README.md)

Bound the series after dividing the argument by a power of two. Treat exact zero separately. A relative error for a positive component cannot be reused for a nearly cancelling signed difference.

---

## B1–B4. Tests of the rules

**B1. Testing all three-source rule comparisons on one table.** Proposition. R,L,E. [Source](audit/research/categorical-count-order/README.md)

The single nine-row example tests the registered three-source rules and their order. The formal part checks finite comparisons in its own encoding. It does not qualify every file parser.

**B2. Least size of a joint-count test for source rules.** Theorem. R,E. [Source](audit/research/categorical-agreement-and-test-size/README.md)

The minimum concerns a fixed source query, the specified joint counts and sources with at least two states. A complete formal link from the general minimum to every generated test remains open.

**B3. Signed information compared at every target.** Corollary. R,E. [Source](audit/research/categorical-agreement-and-test-size/README.md)

Compare signed information for a fixed source query across every positive target label. Joint-count order alone need not determine the comparison after normalization. Check zero intersections before taking logs.

**B4. Replacing target labels in the nine-row distribution.** Proposition. R,E. [Source](audit/research/categorical-target-replacement/README.md)

The population calculation replaces each target with the same probability and uses the prescribed fresh distribution. A realized nine-row sample need not retain the population comparison.

---

## B5–B8. Tests of the rules

**B5. Two sampling designs for the nine-row rule test.** Proposition. R,E. [Source](audit/research/categorical-target-replacement/README.md)

Keeping the source rows and replacing only targets differs from drawing whole new rows. The two designs give different probabilities of seeing a witness. State which design was used.

**B6. Least number of independent product distributions for comparing source rules.** Proposition. R,E. [Source](audit/research/independent-categorical-order/README.md)

This minimum counts product distributions tested together at one binary query. Independence is a premise on the input law. The minimum does not count observations in a table.

**B7. Independence detected at one source query.** Proposition. R,E. [Source](audit/research/independent-categorical-order/README.md)

Independence here concerns the agreement pattern and the target. Equality is needed for all the specified match events and target outcomes. One matched marginal is insufficient.

**B8. Least number of observations with independent source coordinates.** Proposition. R,E. [Source](audit/research/independent-categorical-order/README.md)

Check the allowed target alphabet before counting occupied keys and unit observations. Source independence differs from mutual independence of sources and target in B6.

---

## C1–C4. Exact arithmetic

**C1. A state reader preserves the remaining bytes.** Proposition. R,L,E. [Source](audit/research/categorical-state-token/README.md)

The formal state reader consumes exactly the valid token and preserves its suffix. Acceptance of that prefix does not validate the rest of the file.

**C2. A count table and its exact bytes.** Proposition. R,L,E. [Source](audit/research/categorical-whole-count-input/README.md)

This reader requires the complete canonical ordered count table. A valid state token cannot by itself rule out duplicate keys, trailing bytes or an invalid total.

**C3. Sharp byte limits for a fixed number of occupied rows.** Proposition. R,E. [Source](audit/research/categorical-whole-count-input/README.md)

The extremal lengths use the specified token alphabet and at most 1,024 occupied rows. Reapply the overall byte limit after the length calculation. The C2 decoder proof alone does not establish sharpness.

**C4. Exact event counts on the decoded table.** Proposition. R,L,E. [Source](audit/research/categorical-counted-events/README.md)

The formal model links counts to decoded input, event and query. Positivity follows at an occupied query. An absent key or target can invalidate a logarithm even if the file parses.

---

## C5–C8. Exact arithmetic

**C5. Exact products and real information means from a decoded count table.** Theorem. R,L,E. [Source](audit/research/categorical-decoded-inversion/README.md)

The checked real means come from positive rational products in the formal three-source reader. Compare the 108 coordinates in their declared order. The code used on an office table is a separate implementation.

**C6. Largest scaled logarithm remainder.** Proposition. R,L. [Source](audit/formal/sxpid3-count-intervals/Peak.lean)

Let $b$ count binary precision steps from zero and let $x$ be the series argument in $[0,1/3]$. The [earlier series attempts](audit/formal/real-log-odd-tail/README.md) remain separate. The later proof gives a unique maximum $\ln 2-2/3$ at $b=0$, $x=1/3$ over the whole family. The actual precision schedule starts above zero. Integer rounding is a separate step.

**C7. Width on the admitted product range.** Proposition. R. [Source](audit/research/signed-log-certificate-enclosure/EXPOSITION.md)

The product range limits the exponent used in range reduction. This is a premise on the admitted factors. An arbitrary rational need not obey it.

**C8. Exact width for independent scalar inputs.** Proposition. R. [Source](audit/research/signed-log-certificate-enclosure/EXPOSITION.md)

The sharp width permits scalar inputs to vary independently. Count-derived inputs have arithmetic constraints. A scalar extremizer need not be a feasible table.

---

## C9–C12. Exact arithmetic

**C9. Sharp interval width for finite count tables.** Theorem. R. [Source](audit/research/signed-log-certificate-enclosure/EXPOSITION.md)

Check the admissible count construction and scheduled precisions for the claimed width. The enclosure proof is distinct from attainment by an input.

**C10. One grid unit suffices on each side.** Corollary. R. [Source](audit/research/signed-log-certificate-enclosure/EXPOSITION.md)

The unit is a step on the specified output grid. Compare each endpoint to the exact scaled value under the stated interval assumptions. A one-sided guarantee need not give correct rounding.

**C11. Exact sign reduction.** Theorem. R,L. [Source](audit/formal/lean-exact-log-product/PidExactLogProduct.lean)

Compare the exact product with one. Monotonicity transfers this sign to its logarithm divided by a positive count. An approximation to the logarithm is unnecessary.

**C12. A cancellation-free relative enclosure.** Theorem. R. [Source](audit/research/signed-log-certificate-enclosure/EXPOSITION.md)

The relative calculation uses a positive count and positive numerator and denominator. Equal integers give exact zero. A bound on absolute error alone cannot replace this step.

---

## D1–D4. Sampling error

**D1. Deterministic plug-in convergence.** Theorem. P,R. [Source](FINITE_ALPHABET_PLUGIN_CONVERGENCE.md)

The finite-sum limit assumes appropriate convergence of cell probabilities and positivity at the limiting logarithms. A deterministic Lean limit does not give sampling assumptions.

**D2. Which sampling models deliver the premises.** Corollary. P,R,X. [Source](FINITE_ALPHABET_PLUGIN_CONVERGENCE.md)

Check what the stated stochastic assumptions imply about frequencies. Marginal equality alone cannot supply almost-sure convergence. Retain the counterexample.

**D3. Local moduli on a common support.** Theorem. R. [Source](SUPPORT_CHANGE_TOLERANT_AVERAGED_SXPID_CONTINUITY.md)

The common-support estimate needs lower bounds on positive arguments. A disappearing cell can defeat a single Lipschitz constant. The finite-alphabet register contains ingredients.

**D4. Residual-plus-load bound.** Theorem. R. [Source](SUPPORT_CHANGE_TOLERANT_AVERAGED_SXPID_CONTINUITY.md)

Separate unmatched mass from contributions of common rows. Bound both before adding. This gives a deterministic error for two laws, with no coverage probability.

---

## D5–D8. Sampling error

**D5. Unions of equivalence classes.** Corollary. R. [Source](SUPPORT_CHANGE_TOLERANT_AVERAGED_SXPID_CONTINUITY.md)

The same fixed equivalence relations act on both laws. Use the corrected common-mass estimate, then include the residual. A pointwise expansion at a zero mass would fail.

**D6. Averaged atom bounds.** Theorem. R. [Source](SUPPORT_CHANGE_TOLERANT_AVERAGED_SXPID_CONTINUITY.md)

Apply the event bounds to averaged components and the signed inversion. Check the sum of absolute coefficients. A large bound can be valid while leaving the sign unsettled.

**D7. DC-1: concentration under an independence grouping.** Theorem. P,R. [Source](DEPENDENCY_COLORED_SXPID_CONCENTRATION.md)

DC-1 is the identifier of this concentration bound. For the common-law bound fix the groups before sampling. The complete rows have the same distribution. They must be mutually independent within each group. Dependence across groups is allowed. A label in a file cannot prove independence.

**D8. Overlapping windows invalidate the independent-row bound.** Proposition. X,B. [Source](DEPENDENCY_COLORED_SXPID_CONCENTRATION.md)

Overlapping windows can share an observation. One finite counterexample defeats the unrestricted independent-row guarantee. It does not invalidate every model with temporal dependence.

---

## E1–E4. A third source

**E1. Five positions.** Proposition. R,E. [Source](audit/research/finite-three-source-controls/README.md)

The pair down-set contains the node for the first two readings together and all nodes below it. The five other nodes require the third reading in every group. These positions need not have positive contributions.

**E2. The budget of a third source.** Theorem. R,E. [Source](audit/research/categorical-third-source-budget-sharpness/README.md)

Sum the five local components separately before subtracting. A small net conditional information can hide cancellation. The bound controls a sum of absolute contributions and depends on both component totals.

**E3. A determined source has zero atoms outside the pair downset.** Corollary. R,E. [Source](audit/research/categorical-third-source-budget-sharpness/README.md)

A supported deterministic function of the pair leaves no component outside the pair down-set. A zero signed gain alone is weaker. Check support before calling the third input redundant.

**E4. Equality and the smallest positive gap.** Theorem. R,E. [Source](audit/research/categorical-third-source-budget-sharpness/README.md)

The unused part of the upper bound depends on overlap of the two components at each node. A smallest positive gap needs the stated count restriction. Do not extrapolate it to all real probability laws.

---

## E5–E7. A third source

**E5. Cancellation when the target copies a source.** Proposition. R,E. [Source](audit/research/categorical-third-source-budget-sharpness/README.md)

The second input is constant and the target copies the first. The explicit cancellation pattern needs this construction. The general target-copy identity G8 does not establish it.

**E6. The upper bound is sharp across alphabets.** Proposition. R,E. [Source](audit/research/categorical-third-source-budget-sharpness/README.md)

The sequence of larger alphabets tests the best uniform bound. A limiting example need not attain equality at a prescribed finite alphabet size.

**E7. Near redundancy.** Corollary. R,E. [Source](audit/research/categorical-third-source-budget-sharpness/README.md)

A stated decoder and a finite alphabet give an error bound on conditional entropy. Carry the remaining terms into the component budget. A low observed error alone gives no population guarantee.

---

## E8–E10. A third source

**E8. Atoms for three nested categorical readings.** Theorem. R. [Source](audit/research/nested-categorical-sources/EXPOSITION.md)

The partitions must be nested on the stated support. The integer incidence and event checks are ingredients. A numerical correlation cannot replace exact nesting.

**E9. Least positive informative difference on a count table.** Proposition. R. [Source](audit/research/nested-categorical-sources/EXPOSITION.md)

The gap counts repeated observations separately. A failure of the fine label to determine the coarse one has an integer cost. Arbitrary real weights would change the minimum.

**E10. Sharp limits for a specified number of fine categories.** Proposition. R. [Source](audit/research/nested-categorical-sources/EXPOSITION.md)

Fix both the number of unit rows and the number of occupied fine categories. Check feasibility of a nonfunctional pair before applying the extremal construction.

---

## F1–F4. Grouping and changes of labels

**F1. After replacement at most one atom can be nonzero.** Lemma. R. [Source](audit/research/source-coupling-compression/EXPOSITION.md)

Replace all specified inputs by constants and retain one source. Only its node can carry a nonzero atom. It need not carry one. The operation differs from grouping intact tuples.

**F2. The largest change is the entropy of the replaced inputs.** Theorem. P,R,E. [Source](audit/research/source-coupling-compression/EXPOSITION.md)

The entropy cost refers to the replaced inputs jointly. Use the same target under both laws. A per-coordinate maximum does not bound the sum by the same number.

**F3. Total change of the signed atoms.** Theorem. P,R,E. [Source](audit/research/source-coupling-compression/EXPOSITION.md)

Sum absolute changes of the signed atoms after subtraction. Compare the entropy upper bound with a direct calculation on the full law. The best constant remains a separate question.

**F4. An OR bound for two bits.** Lemma. R. [Source](output/BINARY_SXPID_ALLOCATION_BOUND_2026_10_13.md)

OR allows either match or both. The union of the two bit matches determines the pooled report. An estimate for this one term needs the remaining terms before it bounds the total change.

---

## F5–F8. Grouping and changes of labels

**F5. Two binary sources.** Proposition. P,R. [Source](output/BINARY_SXPID_ALLOCATION_BOUND_2026_10_13.md)

The two sources are binary. The target alphabet can vary. The reported bounds leave the sharp universal coefficient open. Read the alternatives alongside the retained estimate.

**F6. What the information changes fix.** Lemma. R. [Source](audit/research/source-coupling-compression/EXPOSITION.md)

Each source subset gives a linear equation for signed atom changes. The two-source formal bridge and algebraic checks cover ingredients. In general these equations do not identify a unique vector.

**F7. The best lower bound from the information changes.** Proposition. R,E. [Source](audit/research/source-coupling-compression/EXPOSITION.md)

The optimal lower bound uses all real vectors obeying F6. The constructive step uses a chain of level sets. Solver checks of selected cuts cannot prove every optimizer is realized by a probability distribution.

**F8. A bound from the recoding alone.** Proposition. R. [Source](audit/research/source-coupling-compression/EXPOSITION.md)

Use the declared recoding and each subset weight. The sum of weighted changes is an upper bound. An equality-of-events check does not justify a lossy recoding.

---

## F9–F11. Grouping and changes of labels

**F9. Least signed atom change for a fixed measured marginal.** Proposition. R,E. [Source](audit/research/signed-motion-marginal-envelopes/README.md)

Hold the measured marginal fixed and vary only the allowed completions. A minimum over that class is different from the loss measured on one recording.

**F10. Both grouping inequalities can fail.** Proposition. R,X. [Source](audit/research/sensor-decisions/README.md)

The counterexamples concern two grouping inequalities for signed categorical atoms. Check the precise source version and both signs. A counterexample to an inequality does not refute the grouping identity.

**F11. Grouping bounds for signed atoms.** Theorem. R. [Source](audit/research/sensor-decisions/README.md)

Keep every reading in each block and use a positive normalization. Account for negative weights when comparing sums. The argument does not apply to a block average or coarser bins.

---

## G1–G4. Prediction and matching

**G1. Sharp bounds for a symmetric response.** Theorem. R,T,L,E. [Source](audit/research/symmetric-response/README.md)

The analytical Lean comparison covers the specified interior interval. The reduction from the symmetric response law, endpoint arguments and decision example require their own checks. Compare each PID using its own definition.

**G2. Sharp bound on disagreement after relabelling.** Theorem. R,B,L,E. [Source](audit/research/partition-agreement/README.md)

The proof uses the sum of two mean informative unique contributions for finite labels. It bounds disagreement after a one-to-one partial matching. It cannot certify the prescribed names. Read the four-observation limit and the recorded tests separately.

**G3. Log-score decomposition.** Theorem. P,R,L. [Source](audit/research/statement-proofs/README.md)

Separate log loss into conditional entropy and a nonnegative discrepancy. Check the forecast wherever a target has positive probability. The formal relative-entropy result does not train a calibrated predictor.

**G4. Information equals Bayes-risk reduction.** Theorem. P,R,L. [Source](audit/research/statement-proofs/README.md)

Under log loss and unrestricted conditional probabilities, the ideal risk reduction is mutual information. The statement changes if an instrument restricts the allowed forecasts.

---

## G5–G7. Prediction and matching

**G5. Same synergy, different conditional information.** Proposition. R. [Source](audit/formal/lean-mgw-fixed-world/PUBLICATION.md)

The fixed-law examples have equal synergy and different conditional information. The formal calculation verifies particular examples although this title has no L label. It cannot rank fitted predictors.

**G6. An independent label.** Theorem. R,E. [Source](audit/research/independent-label-shared-exclusions/README.md)

An independently generated label can affect the exclusion event. Check independence of the variables actually required in the construction. An arbitrary identifier does not meet it by definition.

**G7. Bounds for an independent label of any size.** Corollary. R,E. [Source](audit/research/independent-label-shared-exclusions/README.md)

The bound varies the independent label alphabet under the given law. A label selected using the target or fitted from the same observation needs a new argument.

---

## G8–G10. Prediction and matching

**G8. Target-copy identity and bounds.** Theorem. R. [Source](audit/formal/lean-mgw-target-copy/PUBLICATION.md)

The target copies the named input. The formal identities and bounds need the relevant positive probabilities. This special law does not model a noisy target.

**G9. Ideal gain is conditional information.** Proposition. P,L. [Source](audit/research/statement-proofs/README.md)

The formal steps include a deterministic extra observation and the conditional gain. The optimal action has access to the stated information. An experiment with a fixed fitted forecast need not show this gain.

**G10. Sign of the mean gain for a fixed family.** Theorem. R. [Source](audit/research/sensor-decisions/README.md)

Keep the fitted family and data law fixed. Compare the two expected log losses on the same cases. A gain in one family is not a guarantee of higher conditional information.

---

## G11–G13. Prediction and matching

**G11. Cost of using the reported probability.** Proposition. R. [Source](audit/research/sensor-decisions/README.md)

A stored report can identify an input pair even if its numerical probability is a poor forecast. Compare literal use with the best lookup given that report. A lookup needs its own calibration data for future use.

**G12. Saving with imperfect readings and storage.** Proposition. R,X. [Source](audit/research/sensor-decisions/README.md)

Check the set of allowable decisions, the cost of each error, precision, ties and the allowed readings. Extra precision can alter the action when the device applies a fixed threshold.

**G13. Matching local information and different costs.** Proposition. R,X. [Source](audit/research/sensor-decisions/README.md)

The two examples match on the specified information summaries when the target name is withheld. Their decision costs differ. A full labelled table resolves the question by ordinary counting.

---

## H1–H4. Finite sequences

**H1. Join-coefficient identity.** Theorem. R. [Source](audit/research/finite-prefix-mgw-gradient/EXPOSITION.md)

The coefficient identity concerns intersections indexed by joins. Keep all signs and the finite alphabet. It is not a claim that arbitrary events are independent.

**H2. Exact expectations.** Theorem. R. [Source](audit/research/finite-prefix-mgw-gradient/EXPOSITION.md)

Compute the expectation of the specified finite sequence under the stated draws. Reuse of a row in dependent windows may change it. The finite-word proof does not qualify every simulator.

**H3. The mean converges to the atom.** Theorem. R. [Source](audit/research/finite-prefix-mgw-gradient/EXPOSITION.md)

Passage to the categorical mean requires a limit in prefix length. Check the treatment of zero masses before taking it. This result is about expectations.

**H4. Finite-horizon bias bounds.** Theorem. R. [Source](audit/research/finite-prefix-mgw-gradient/EXPOSITION.md)

The remainder controls finite-horizon bias under the given probabilities. A small bias cannot guarantee small scatter in a single realization. Formal bias inequalities do not calibrate resampling.

---

## H5–H7. Finite sequences

**H5. Derivative bias, score identity and second moment.** Theorem. R. [Source](audit/research/finite-prefix-mgw-gradient/EXPOSITION.md)

The score calculation requires the stated differentiability and support assumptions. Bias and second moment have different bounds. A finite score identity is not a proof of learning or recall.

**H6. Complete-key cancellation.** Proposition. R. [Source](audit/formal/lean-stopped-prefix-probability/EXPOSITION.md)

A previous complete match can cancel a later term in the declared finite expression. Keep the order and stopping event. The formal calculation does not allow arbitrary data-dependent truncation.

**H7. Finite first-hit distribution.** Proposition. R. [Source](audit/formal/lean-stopped-prefix-probability/EXPOSITION.md)

Use independent rows and count the preceding misses. The endpoint with zero event probability gives no finite hit. Finite first-hit probabilities do not by themselves prove a general stopped estimator unbiased.

---

## I1–I3. Continuous measurements

**I1. A small-ball limit on hyperbolic space.** Proposition. R. [Source](MATHEMATICAL_FOUNDATIONS_2026_11.md)

Both sources have the specified equal dimension and hyperbolic volume convention. Check local density regularity and the relative radii. This is a population limit. Changing the metric of an estimator alone supplies no transfer theorem.

**I2. An angular three-source top atom.** Proposition. R. [Source](audit/research/angular-four-moment-radius/EXPOSITION.md)

The continuous functional uses the prescribed density and common source scale. Check the measure and top-atom convention. No nearest-neighbour estimation or mixed support is involved.

**I3. Two bounds on the range of the four-moment calculation.** Proposition. R. [Source](audit/research/angular-four-moment-radius/EXPOSITION.md)

The sufficient and failing ranges refer to four even moments of this family. Distinguish an interval for a threshold from the proof of its exact characterization in I5.

---

## I4–I6. Continuous measurements

**I4. Worst direction at every order.** Proposition. R. [Source](audit/research/angular-truncation-extremum/EXPOSITION.md)

Fix the order and the sum of absolute amplitudes strictly between zero and one. The extremal direction is a property of the specified relative error. A finite angular grid cannot prove extremality.

**I5. Sharp four-moment limit.** Proposition. R. [Source](audit/research/angular-truncation-extremum/EXPOSITION.md)

The stated tolerance is one part per million at order four. A unique threshold can be defined implicitly. Its numerical enclosure and the analytical existence argument have different checks.

**I6. Population error up to unit amplitude.** Proposition. R. [Source](audit/research/angular-unit-boundary/EXPOSITION.md)

Extend the population argument to amplitude one. A density can vanish there. Treat zero times its logarithm by continuity. The zero-amplitude relative error remains excluded.

---

## I7–I9. Continuous measurements

**I7. Least order for one part per million.** Proposition. R. [Source](audit/research/angular-unit-boundary/EXPOSITION.md)

A minimum order needs both sufficiency and failure one order below. Use the specified strict tolerance over the full allowed amplitude range. Agreement of two quadrature grids is insufficient.

**I8. Strict increase along each direction.** Proposition. R. [Source](audit/research/angular-ray-monotonicity/EXPOSITION.md)

Hold a nonzero direction fixed. The strict comparison is in the positive radial parameter. It does not give a comparison of arbitrary directions or an estimator error guarantee.

**I9. Attainable neighbour counts.** Theorem. R. [Source](audit/research/strict-neighbour-count-geometry/README.md)

The formal integer feasibility step concerns attainable pairs of counts. The geometric construction, strict inequalities, dimensional assumptions and tie policy require separate checks. No bias bound follows.

---

## J1–J3. Sensor faults and availability

**J1. MGW events are fault-consistency sets.** Theorem. R,L. [Source](audit/research/fault-tolerant-shared-exclusions/EXPOSITION.md)

MGW denotes Makkeh, Gutknecht and Wibral. A clean state is compatible with a report exactly when its disagreement set avoids one of the specified surviving groups. An actual failed field may still show its original value.

**J2. Threshold antichains give Hamming balls.** Corollary. R,L. [Source](audit/research/fault-tolerant-shared-exclusions/EXPOSITION.md)

Requiring a surviving group of the given size gives a ball of at most the allowed number of differences. Selecting exactly that many fields and forcing each to change gives a shell instead.

**J3. Information value and its cost.** Proposition. R,L. [Source](audit/research/fault-tolerant-shared-exclusions/EXPOSITION.md)

On the clean supported law the signed cumulative term equals a mean log-score gain. The cost uses the complementary atoms. A fitted, smoothed forecast under faults has a different loss.

---

## J4–J5. Sensor faults and availability

**J4. Validity under tolerated faults.** Theorem. R,L. [Source](audit/research/fault-tolerant-shared-exclusions/EXPOSITION.md)

The formal probability inequality uses a supported true state and label under the same law, with an allowed report. It prevents zero probability for the truth. It cannot certify minimax optimality.

**J5. Availability-weighted gain.** Proposition. R,L. [Source](audit/research/statement-proofs/README.md)

The expected gain uses the distribution of the observed availability mask. The independence assumption concerns the entire mask and data. The formula using products of delivery rates assumes mutually independent deliveries.

---

## How far can four atoms move when one input stops varying?

**F4 and F5.** Suppose a binary sensor always reports the same value after a fault. Keep the other reading and the original outcome on each row. Which contributions to information can change? The sum of the signed changes can hide cancellation. Add the absolute changes to see the total movement.

**Scope and notation.** Let $X$ be the retained bit, $C$ the bit to replace and $T$ any finite target. Start with any probability distribution $p$ on their triples. Form $q$ by setting $C$ to a constant. Keep the entire joint law of $X,T$. Even if $T$ was calculated from $C$, do not calculate it again. The comparison describes the recorded variables. It makes no prediction about how a physical fault would affect the target.

Use [categorical shared exclusions](https://arxiv.org/pdf/2002.03356v5) in nats. Write $H$ for entropy, the mean negative natural logarithm of the probability of the observed value. Conditional entropy averages that quantity under each supported conditioning value. Mutual information $I$ is the decrease in entropy on learning another variable. A vertical bar denotes conditioning. In the original law put

$$
h=H(C),\quad h_T=H(C\mid T),\quad i=I(C;X),\quad j=I(C;X\mid T).
$$

For a supported row $(x,c,t)$, the matching event $E$ keeps rows with $X=x$ **or** $C=c$. Count each once. Let $L$ be the mean of $-\ln p(E)$ and $M$ the mean of $-\ln p(E\mid T=t)$ over original rows. Use row probabilities, including multiplicities. Both probabilities are positive because the query itself matches.

**Subtract lower contributions.** Order the four positions as shared, unique to $X$, unique to $C$, and joint only. The informative totals for the two single matches are $H(X)$ and $h$. For the pair the total is $H(X,C)=H(X)+h-i$. Subtract the shared term $L$ at each single match. Then subtract all three lower atoms once at the pair. Apply the same steps conditional on $T$ and average. The two vectors are

$$
\begin{aligned}
 \Pi^+(p)&=(L,H(X)-L,h-L,L-i),\\
 \Pi^-(p)&=(M,H(X\mid T)-M,h_T-M,M-j).
\end{aligned}
$$

The signed vector is $\Pi(p)=\Pi^+(p)-\Pi^-(p)$. Compute the averages before taking absolute values. See the [original derivation and corrections](output/BINARY_SXPID_ALLOCATION_BOUND_2026_10_13.md).

---

## What survives when the second source is constant?

In $q$ every row matches on $C$. Both mean negative logarithms of the match probability vanish. So do the entropy of $C$ and the information it adds to the first reading. **The pair can still have entropy.** Appending a fixed bit to $X$ keeps its distribution on a renamed set of labels. Thus $H_q(X,C)=H_p(X)$ and likewise conditional on the target. For a fair $X$ the pair retains $\ln 2$ nats of entropy.

Define $R=L-M$ for the original signed shared atom. The collapsed vector and the difference, original minus collapsed, are

$$
\begin{aligned}
 \Pi(q)&=(0,I(X;T),0,0),\\
 \Pi(p)-\Pi(q)&=(R,-R,h-h_T-R,R-i+j).
\end{aligned}
$$

Here $I(X;T)$ is unchanged. Let $D$ be the sum of absolute values of the four entries in this difference. If $C$ was already constant, $D=0$. Otherwise ask how large $D/h$ can be.

**Why the source table is insufficient.** With two independent fair switches, a constant target gives $D=0$ because both component vectors agree. Set $T=X$ on the same switches. The opening example gives $R=\ln(4/3)$ and the four changes are $R,-R,-R,R$. Thus $D=4\ln(4/3)$. Both examples have the same source law. The first example has zero change in every atom. The second has zero change in total information but a change in every atom.

**Begin the upper bound.** Write $A=h-i=H(C\mid X)$ and $B=h_T-j=H(C\mid X,T)$. Outside the unique position of $X$, the informative entries sum to $A+L$ and the misinformative entries sum to $B+M$. These component entries are nonnegative. At those three positions the collapsed values are zero. Bound each absolute difference by the sum of its two parts. Keep the exact change at the remaining position.

$$
 D\le |L-M|+A+L+B+M=A+B+2\max(L,M).
$$

The pooled event contains the match on $C$. Its negative log probability cannot exceed that of the match on $C$. This gives $L\le h$ and, conditionally, $M\le h_T$. Since $0\le A,B,h_T\le h$, we have $D\le4h$. We can improve this coefficient for binary inputs.

---

## Why two binary readings give a tighter bound

**F4.** Use any joint law of $X,C$, including a conditional law given a supported target. Write $p_{xy}$ for the probability of $(X,C)=(x,y)$ with $x,y$ in $\{0,1\}$. Let $w_x,q_y$ be the probabilities of these individual labels. Here $q_y$ is a marginal probability. Let $u_{xy}=1-p_{1-x,1-y}$ be the chance of matching either bit. Write $F$ for the mean negative log of this chance and $J=F-I(C;X)$. If $C$ is constant then $F=I(C;X)=0$. Otherwise every $u_{xy}$ is positive.

At an occupied cell of mass $s$, let $v_1,v_2$ be the masses of the two cells differing in just one bit. Then $w_xq_y=(s+v_1)(s+v_2)=s u_{xy}+v_1v_2$. Hence

$$
 J=\sum_{p_{xy}>0}p_{xy}\ln\frac{w_xq_y}{p_{xy}u_{xy}}\ge0.
$$

By concavity of the logarithm, the mean of the logarithms is at most the logarithm of the mean. Add nonnegative terms for empty cells only **after** cancelling $p_{xy}$ in that mean. This gives $J\le\ln Z$ for $Z=\sum_{x,y}w_xq_y/u_{xy}$.

**Expand the four terms.** Write $a,b,c,d$ for the masses in order $00,01,10,11$. For example $q_0/u_{00}=1-b/(1-d)$. Subtract the corresponding fractions from one for all four cells and use $w_0+w_1=1$. Then $Z=2-K_0-K_1$ with

$$
\begin{aligned}
 K_0&=\frac{w_0a}{1-c}+\frac{w_1c}{1-a}
     =q_0^2+q_1\left(\frac{ab}{1-a}+\frac{cd}{1-c}\right),\\
 K_1&=\frac{w_0b}{1-d}+\frac{w_1d}{1-b}
     =q_1^2+q_0\left(\frac{ab}{1-b}+\frac{cd}{1-d}\right).
\end{aligned}
$$

For the first line multiply by $(1-a)(1-c)$ and subtract $q_0^2(1-a)(1-c)$. Replacing $w_0,w_1,q_0$ by $a+b,c+d,a+c$ and $d$ by $1-a-b-c$ leaves $(b+d)[ab(1-c)+cd(1-a)]$. Exchange the two labels of $C$ for the second line. Thus $Z\le2-q_0^2-q_1^2=1+2q_0q_1$.

---

## Convert the bound to a fraction of entropy

Write $\theta=q_1$ and define the binary entropy $h_2(t)=-t\ln t-(1-t)\ln(1-t)$ for $0\le t\le1$, using $0\ln0=0$. Put $\beta=\ln(3/2)/\ln2$ and $z=|1-2\theta|$. Then $1+2q_0q_1=(3-z^2)/2$. To prove $\ln(1+2q_0q_1)\le\beta h_2(\theta)$, consider

$$
 g(z)=\beta h_2((1-z)/2)-\ln((3-z^2)/2).
$$

Both endpoint values are zero. For $0<z<1$ put $a(z)=\int_0^z(1-u^2)^{-1}\,du$. Differentiation gives

$$
 g'(z)=a(z)[k(z)-\beta],\qquad k(z)=\frac{2z}{(3-z^2)a(z)}.
$$

The logarithmic derivative of $k$ equals
$(3+z^2)/(z(3-z^2))-1/[(1-z^2)a(z)]$. It is negative. Indeed, integrating $1+u^2/(1-u^2)$ and bounding the second denominator from below gives

$$
 a(z)< z+\frac{z^3}{3(1-z^2)}
 \le\frac{z(3-z^2)}{(1-z^2)(3+z^2)}.
$$

The last comparison reduces to $-2z^4\le0$ after clearing positive factors. Since $a(z)/z$ tends to one at zero and $a(z)$ diverges at one, $k$ decreases from $2/3$ to zero. Also $0<\beta<2/3$ since $(3/2)^3<2^2$. Thus $g$ first increases and then decreases. Its endpoint values give $g\ge0$.

**F5.** The binary result gives $L-i\le\beta h$. Apply it to each conditional table and average to obtain $M-j\le\beta h_T$. Now

$$
 A+2L=h+L+(L-i)\le(2+\beta)h,\qquad
 B+2M\le(2+\beta)h_T.
$$

If $L\ge M$, add $B\le h$ to the first inequality. Otherwise add $A\le h$ to the second and use $h_T\le h$. Both cases in the bound for $D$ give $D\le(3+\beta)h$.

The simpler bound $4h$ still holds. The improvement uses the binary source alphabets, not a restriction to binary targets.

---

## Why a coefficient below three fails

Take a fair bit $X$ and an independent bit $C$ with probability $p$ of one, $0<p\le1/2$. Set the target $T$ to one exactly when the bits differ. In the following example $p=1/4$. The last column gives the counts among eight equally likely cases.

| $X$ | $C$ | $T$ | Count |
|---:|---:|---:|---:|
| 0 | 0 | 0 | 3 |
| 0 | 1 | 1 | 1 |
| 1 | 0 | 1 | 3 |
| 1 | 1 | 0 | 1 |

**Keep each row’s original target.** When we replace $C$ by zero, the target in the second row must still be one. Recomputing it would change the prediction question.

Write $h=h_2(p)$. Given either value of $C$, the target is fair. Given $T$, each bit determines the other. Thus $i=0$, $j=h_T=h$ and $H(X\mid T)=h$. In each conditional table both bits differ between the two occupied cells. The match therefore keeps just the observed cell and $M=h$. Without conditioning, the match excludes one cell with the opposite bit values. Its probability is $p/2$ for the excluded cell when $C=0$, and $(1-p)/2$ when $C=1$. Hence

$$
\begin{aligned}
 L&=-(1-p)\ln(1-p/2)+p\ln(2/(1+p)),\\
 \Pi&=(L-h,\ln2-L,h-L,L),\\
 \Pi_{\rm fixed}&=(0,\ln2-h,0,0).
\end{aligned}
$$

The first three absolute changes are $h-L$ each, the fourth is $L$. Thus $D/h=3-2L/h$. Integration gives $-\ln(1-p/2)\le p/(2-p)$, so $L\le p(1/2+\ln2)$. Also $h\ge p\ln(1/p)$. Therefore $L/h$ tends to zero as $p$ decreases to zero.

Write $K$ for the smallest coefficient that works for every such binary source problem and finite target with $h>0$. This limit proves $3\le K$. The upper bound gives $K\le3+\beta$. At zero entropy the change is zero and the ratio is undefined. **Whether three suffices remains open.**

---

## Why seven labels and four labels answer different questions

A source table alone cannot determine the movement $D$. To describe how the target is related to the sources, fix the four-cell table $P$ of $X,C$. For each supported label $t$ let $w_t$ be its probability and $P_t$ the table conditional on $T=t$. Then $\sum_t w_tP_t=P$. Let $F(P_t)$ be the mean negative log probability of a match on either bit in table $P_t$.

**Preserve the changes exactly.** For each $P_t$ take its first three cell probabilities in order $00,01,10$, then $H(C)$, $H(C\mid X)$ and $F$ computed under $P_t$. The weighted means give the prior, $h_T$, $B$ and $M$. The fourth prior cell follows by subtraction from one. The prior gives $h,i,L$. Since $j=h_T-B$, the six means fix all four changes.

Prepend one to each six-entry column to get a vector $v_t$. With more than seven positive weights, linear dependence gives coefficients $a_t$, not all zero, with $\sum_t a_t v_t=0$. The first entry gives $\sum_t a_t=0$, so both signs occur. Set

$$
 s=\min_{a_t>0} w_t/a_t,\qquad w'_t=w_t-s a_t .
$$

All new weights are nonnegative, at least one vanishes and all six means stay fixed. Repeat until at most seven labels remain. This keeps the changes but need not keep $I(X;T)$ or either original vector of atoms.

**Keep or increase the ratio.** For $h>0$ use just the four entries of each $P_t$ as columns. More than four positive weights again give a dependence. The column entries sum to one, so the coefficients again sum to zero. Move to the first zero weight in each direction. Both endpoints retain $P$ and hence $h$. Each change is an affine function of the weights. The sum of absolute changes is convex. The starting weights lie between the endpoints, so at least one endpoint has $D$ as large. Keep that endpoint and repeat.

Four labels therefore suffice for the supremum. This choice can change the three conditional means. Neither procedure is a rule for compressing a measured target. Each constructs a new joint law. In each comparison we still keep that law's own distribution of $X,T$. See the [earlier alternatives](output/BINARY_SXPID_BOUND_ALTERNATIVES_2026_10_13.md).

---

## Which values can we check without rerunning the search?

The October search varied a four-label target subject to a **lower limit** on the entropy $h$. Its [program](audit/evidence/math-stats-review-adjudication-2026-10-30/binary-constant-search.py.txt) reports cell probabilities to six decimal places. A small positive mass can appear as zero. The earlier conclusion that the best laws had an exact exclusive-or form is withdrawn.

**Construct a feasible law instead.** Use the two-bit family above with $p=n/2^{32}$ on $0<p\le1/2$. Find the first positive integer $n$ whose entropy meets the lower limit. The entropy increases on this half of its range since its derivative is $\ln((1-p)/p)>0$ in the interior. Check the preceding integer too. The ratio column rounds both the constructed value and the October result to three decimals.

| Limit in nats | $n$ | $D/h$ | Limit in nats | $n$ | $D/h$ |
|---:|---:|---:|---:|---:|---:|
| 0.600 | 1235285863 | 2.209 | 0.050 | 37421906 | 2.588 |
| 0.400 | 589624785 | 2.306 | 0.020 | 12572712 | 2.652 |
| 0.200 | 216918042 | 2.432 | 0.005 | 2547493 | 2.717 |
| 0.100 | 88070494 | 2.522 | | | |

For $p=10^{-2},10^{-4},10^{-6},10^{-8}$ the ratios round to 2.579, 2.766, 2.839 and 2.877. These eleven feasible values do not prove optimality.

**Check the decimals.** For a logarithm of a positive fraction below one, invert the fraction and negate the result. For $x\ge1$ write $x=2^e y$ with integer $e\ge0$ and $1\le y<2$. Use $\ln x=e\ln 2+\ln y$. For $v=2$ and $v=y$, put $z=(v-1)/(v+1)$. Integrate the geometric series for $2/(1-z^2)$ from zero to $z$. After the first 24 terms $2z^{2k+1}/(2k+1)$ for integers $0\le k<24$, the remaining sum lies between zero and

$$
 \frac{2z^{49}}{49(1-z^2)} .
$$

Use positive rational endpoints for $L,h$. Divide the upper endpoint of $L$ by the lower endpoint of $h$ for the lower bound on $3-2L/h$. Exchange endpoints for the upper bound. Each interval lies inside its rounding cell. [Counts and arithmetic](audit/research/result-map/binary/ratios.py) · [Results and controls](audit/research/result-map/binary/REVIEW.md)

---

## What the binary bound cannot guarantee

**A tempting shortcut fails.** Recall that $L$ is the mean negative logarithm of the probability of matching either bit, $h=H(C)$ and $A=H(C\mid X)$. One might try to prove $L\le h-A/2$ so that uncertainty left in $C$ forces a gap. Take cell probabilities $(1-p)/2,p/2,p/2,(1-p)/2$ in order $00,01,10,11$, for $0<p\le1/2$. Both bits are fair and the probability that they differ is $p$. Then $A=h_2(p)$ and

$$
 L=(1-p)\ln\frac{2}{1+p}-p\ln(1-p/2).
$$

We have $h=\ln2$. Drop the nonnegative last term of $L$ and use $\ln(1+p)\le p$. This gives $0\le h-L\le p(1+\ln2)$. But $A\ge p\ln(1/p)$. Thus $(h-L)/A$ tends to zero. No fixed positive multiple of $A$ works here.

**A prediction decision needs another test.** With the copied target the first switch still gives the answer. Losing the second changes the allocation even when the best prediction is unchanged. For fault detection, compare which clean reports and changed reports can coincide. A bound on the change of four atoms gives no failure rate or cost of a missed alarm.

## Rust implementation and computational cost

The [categorical Rust implementation](crates/pid-core/src/sxpid.rs) computes mean atoms from observations. The default interface `stable::categorical::discrete_sxpid2_averaged_with_budget` uses two input columns and one target column. Its result uses finite precision. It does not certify the universal coefficient or implement the reduction of target labels.

With $N$ rows and $k$ target labels there are at most $4k$ occupied triples. A proposed ordered table needs $O(N\log(k+1)+k)$ operations and $O(k)$ stored counts. This estimate treats arithmetic as having fixed cost. The [eleven-law calculation](audit/research/result-map/binary/PLAN.md) instead works on four occupied triples per law. Integer size matters. It uses no fitting, resampling or row expansion. No timing is reported. The arithmetic check is separate from the proof of the bound.
