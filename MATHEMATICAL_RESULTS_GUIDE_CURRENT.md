# Mathematical results guide for December 2026

**Sepehr Mahmoudian · 20 December 2026**

Which readings must a controller keep? Pages 42–66 explain why a matching rule can help or hurt. Pages 67–73 test two bounds on neural representations. Page 74 explains the new proofs. Pages 75–86 test synergy against errors and cost. Pages 2–5 compare neural responses and robot records. Robot data sets LP2 and LP3 assign different class labels to the same 47 recorded cases. Later sections cover counts, logarithms, nested sources and strict neighbour counts. The angular example gives two sharp thresholds and the fewest moments for the full range. The [revised foundation guide](MATHEMATICAL_FOUNDATIONS_2026_11.md) and its [28-page PDF](output/pdf/mathematical-foundations-reader.pdf) define the types of rows used in these calculations.

## Reading the results

A **law** gives outcome probabilities. An **empirical law** uses relative counts. **Coverage** is the probability, over repeated original samples, that an interval contains the population value. Partial information decomposition (PID) assigns information from **sources** about a **target**. In the finite shared-exclusions method of Makkeh, Gutknecht and Wibral, each node lists one or more nonempty source sets, none containing another. The **matching event** matches all labels in at least one set. For target $T$ with observed label $t$ and matching event $A$, the pointwise value is $\ln[P(T=t\mid A)/P(T=t)]$. Redundancy is its probability-weighted average. Natural logarithms give **nats**. [Defining categorical paper](https://doi.org/10.1103/PhysRevE.103.032149) · [Method catalog](METHODS.md)

## Why the nominal 95% range has coverage 64/81

Draw four independent binary targets with probability $p=1/3$ of one. Both sources copy the target. Either source reveals its label, so the average information is the binary entropy

$$
H(p)=-p\ln p-(1-p)\ln(1-p),\qquad H(1/3)=\tfrac13\ln(27/4)\ \text{nats}.
$$

Set $0\ln0=0$. Each **bootstrap resample** draws four original rows with replacement. With $k$ ones it gives $H(k/4)$. For each original sample, seed 7 and block length one give 200 resamples. Sort their entropies in increasing order. Entries 5 and 194, counting from zero, give the nominal 95% range. [Derivation and software scope](FINITE_COPY_BOOTSTRAP_COVERAGE.md)

Both constant samples give $[0,0]$. Their total probability is $(1-p)^4+p^4=17/81$. Each of the other 14 ordered samples gave endpoints zero and approximately $\ln2$ nats, enclosing $H(1/3)$. The covered probability is $1-17/81=64/81$. [Exact table and stored endpoints](audit/evidence/finite-copy-bootstrap-coverage/README.md)

---

## A stored bit on 651 neuron simulation settings

Shai and colleagues simulated a neuron at 31 basal input levels and 21 tuft input levels. Give each of the 651 settings equal weight. The target groups the spike counts into three classes. They contain zero, one or two, and three or four spikes, respectively. The two recorded sources are the basal and tuft counts rounded down to multiples of 100. A third source stores a bit equal to one when the original basal count exceeds the original tuft count. [Original control data and study](audit/research/dendritic-stimulus-resolution/EVIDENCE.md)

Predict the most frequent class at each pair of recorded input ranges. Adding the bit leaves **486 of 651** predictions correct. It still changes probabilities. In one pair of ranges the high-spike class occurs at 70 of 100 settings. Splitting by the bit gives 31 of 55 and 39 of 45. It remains the most frequent class in both groups. Over the whole grid the bit adds **0.011554 nats** of conditional mutual information, the reduction in mean log loss when the empirical class probabilities are known.

![Mean signed contributions and Williams–Beer values for the five positions at input width 100.](audit/research/dendritic-stimulus-resolution/figures/five-contributions.svg)

The Makkeh–Gutknecht–Wibral (MGW) mean contribution at the bit-alone position is **−0.059624 nats**. Four other positions have positive values. Williams and Beer's minimum-specific-information decomposition assigns the whole gain to the position for all three sources together, and exactly zero to each of the other four. A separate test fitted probabilities after removing one entire input level at a time. Adding the bit reduced average log loss in both procedures at width 100 and increased it in both procedures at width 50. A choice about storing the bit can use that test and a cost for storage. The signed values explain how this empirical decomposition assigns the gain. [All five values and prediction results](audit/research/dendritic-stimulus-resolution/README.md) · [Report](output/pdf/dendritic-stimulus-resolution.pdf)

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

A separate simulation injected faults into two office recordings. When told the correct fault count, the forecast based on compatible states won 39 of 40 point comparisons against five baselines under random or stuck faults. Eight difference intervals included zero. In all four worst-case conditions the constant prior had lower loss. These were injected faults on previously examined recordings. [Finite game and reporting channel](output/RESEARCH_NOTES_2026_10_10.md) · [Office simulation, baselines and limits](audit/research/fault-tolerant-shared-exclusions/EXPOSITION.md)

### Fixed occupancy forecasts on 9,752 later minutes

Candanedo released the February 2015 office recordings through UCI in 2016. This project fitted four equal-width bins per sensor and both occupancy forecasts on the 8,143 training minutes. [UCI data release](https://doi.org/10.24432/C5X01N). Six of the 16 possible pairs are absent from training. Two of these six occur in both test recordings, (2, 1) and (3, 1). The rule predicts occupancy with probability $1/2$ for each absent pair. For light bin 2 and carbon dioxide bin 1, the later recording has two occupied minutes. Their fitted occupancy probabilities are $1/3$ with light alone and $1/2$ with both readings. These minutes contribute $(2/9752)\ln(3/2)$ nats to the mean gain.

The mean log loss measures the surprise of the recorded outcome under a forecast, in nats per minute. On the later recording, the observed conditional mutual information for carbon dioxide given light is 0.001558012 nats to nine decimal places. Adding carbon dioxide to the fixed light forecast increases the loss. The gain rounded from the counts is −0.003318968 nats per minute. The three previously rounded terms add to −0.003318969. [Fixed predictors and original counts](audit/evidence/occupancy-fixed-predictor-loss-decomposition-2026-09-10.md) · [Interval from integer counts](audit/evidence/occupancy-fixed-predictor-loss-decomposition-2026-09-10/rounding-by-count.json)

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

**A sharper bound.** The remainder is this half-logarithm minus the finite sum. With $n$ terms, the sharper upper bound divides the existing bound on the remainder by the next odd exponent, $2n+1$. Four registered attempts failed. The later proof on page 50 is separate. The first text used a forbidden expression. On each of the next three attempts, Lean compiled the model and rejected the proposed proof. The records retain the original expressions and compiler messages. [Four proof attempts and their outcomes](audit/formal/real-log-odd-tail/HOSTED-RESULTS.md)

**A type check for a count-table function.** Given a categorical count table, a rule and a component, Lean checked the expression that converts a rational factor to a real number and takes its natural logarithm. The first Linux run stopped at the joint import. After a source-header correction, the three fresh checks passed. Lean also rejected the deliberately incorrect request for a natural-number result at the intended line. The run checked 53 commands. That run left equality with an empirical information average open. The next page gives the later proof for the model that uses the same inverse matrix. [Original and corrected imports](audit/formal/decoded-real-log-import/HOSTED-RESULTS.md) · [Recorded commands and compiler outputs](audit/formal/decoded-real-log-import/history/two-linux-runs/README.md)

---

### From a count file to 108 real information values

A row records one distinct combination of three source labels and a target label. Its positive count says how many observations have that combination. The accepted file defines the entire empirical distribution. A match on any one of the source groups in a rule is sufficient. All labels in that group must agree. Makkeh, Gutknecht and Wibral define the categorical shared-exclusions measure used here. [Defining paper](https://doi.org/10.1103/PhysRevE.103.032149)

**What the proof adds.** At each occupied row, count the observations that match the source rule, the target, and both. These counts give the informative, misinformative and signed factors. First multiply the factors over observations, or first take the logarithm at each row and average with its count. Six new Lean declarations prove that the two calculations agree at each of the 108 returned positions. These positions cover 18 rules, three components, and values before and after the lower contributions are removed. Both calculations use the same inverse matrix to remove those contributions. [Exact definitions and proof](audit/formal/sxpid3-decoded-real-means/README.md)

**A negative contribution.** The three equally frequent outcomes are 1011, 1101 and 1110. The final bit is the target. For a match on source 2 or source 3 the informative atom product is $9/4$ and the misinformative one is $4$. Their quotient is $9/16$. The exact signed mean is $\ln(9/16)/3<0$ nats. Comparing the positive product with one gives all three possibilities, including exact cancellation. This comparison supplies a reference when rounded software values are near zero. [Worked counts and printed proof](output/pdf/categorical-decoded-inversion.pdf)

The new order recursion and the interval proof appear below. A separate solver and compiled software remain open. Ten recovered studies give the original definitions, finite tests and recorded failures. [Study index](audit/research/categorical-studies-index.md)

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

The local informative term is $\ln(N/U)$ and the misinformative term is $\ln(T/V)$ in nats. Both are finite exactly when $V>0$. The joint count is at most the source count and at most the target count. Both counts are at most $N$. Changing the query to $(0,0,1,0)$ leaves the two-source rule and target unchanged. The two logarithms still have positive arguments 2 and $9/2$. This full key has weight zero. The empirical mean weights each occupied full key by its count divided by $N$. [Absent-query cases](audit/research/categorical-counted-events/MISSING-QUERY.json)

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

Take two observations with source values $(0,0,0)$ and one with $(0,1,0)$. Require the first two sources to match. Multiplying the three informative factors gives $(3/2)^2(3/1)=27/4$. With a constant target the misinformative product is also $27/4$, so their quotient is one. When the target equals the second source the misinformative product is one. The signed average becomes $\ln(27/4)/3$ nats. [Illustrated proof](output/pdf/categorical-decoded-inversion.pdf)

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

Fix a finite distribution in which the reading and target are dependent. As the label design varies, the signed shared mean approaches the mutual information of $R$ and $T$ exactly when the **largest label probability approaches zero**. For example, let $R=T$ be a fair bit. Keep one label of probability one half and repeatedly split the other half. The limiting shared mean is $\ln 2-\tfrac12\ln(3/2)$, about 0.490415 nat. The original reading still carries $\ln 2$ nats. A constant label gives zero shared mean. When $R$ and $T$ are independent, the shared mean is zero for every independent label design.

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

For the same room observations, set the third reading to one when the recorded light exceeds zero lux and to zero otherwise. Replacing both motion bits by zero moves the 18 mean signed contributions by **0.486127 nats** on all 10,129 timestamps. The two shared contributions drop by about 0.034349 and 0.072923 nats.

On the later 5,888 timestamps those drops are 0.041887 and 0.044941 nats. Both pass a tolerance of 0.05 nats in either direction. A separate check of the saved results found that the light-only contribution rises from about −0.013296 to +0.060268 nats. Its change exceeds the same tolerance. Checking just the two shared contributions would miss this change.

![Changes in signed contributions on all and later observations, with decisions from probability tables fitted on the first two dates.](audit/research/recorded-light-and-motion/figures/measured-light-and-motion.svg)

For the four-class task, fit counts on the first 4,241 timestamps, adding one half to each class count in each input group. On the later timestamps, light alone classifies 5,594 correctly. Light plus motion classifies 5,738 correctly, with 149 improvements and five newly incorrect decisions. Its mean log loss falls by **0.144921 nats per observation**. These decisions use readings taken at the time of each recorded count. The classification and log-loss scores answer the prediction question directly. The signed calculation identifies which information contributions cross a software tolerance. [Measurements, code and costs](audit/research/recorded-light-and-motion/README.md) · [Saved tolerance calculation](audit/research/recorded-light-and-motion/TOLERANCE-RETURN.json) · [Six-page report](output/pdf/recorded-light-and-motion.pdf)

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

For a fixed table, can a sign or rounding error change the answer? This section uses the categorical MGW measure. The project adds a recursive check, a bound on the real logarithm and a proof about a typed report. A typed report here means an array of 108 entries, each with a rational product, a sign and two rational endpoints. The position fixes its meaning. This proof assumes the reported fields are already in memory.

**Input.** The mathematical reader accepts a canonical file with three ordered source labels and one target label per occupied row. Each count is a positive integer. The number of rows is at most 1,024. The total count $N$ is less than $2^{8192}$. The reader also checks the encoding, size and strict order of the keys. These are counts of a finite distribution. Repeated rows need no independence assumption.

At a row of count $c$, let $U$ be the count that matches a source rule, $B$ the count with its target and $V$ the count matching both. The row matches itself. Thus $c\leq V\leq U\leq N$ and $V\leq B\leq N$. The informative, misinformative and signed factors are $N/U$, $B/V$ and $NV/(UB)$. Raise each factor to its row count and multiply over rows. Taking the natural logarithm and dividing by $N$ gives the mean in nats. The 18 rules give 54 cumulative means and 54 atoms. For atoms, division of products implements subtraction of logarithms.

**Why seven passes suffice.** A pattern records which sources match. Three sources give eight patterns. A rule accepts the full match and rejects the empty match. Define its height here as eight minus the number of patterns it accepts. Heights range from one to seven. A strictly lower rule accepts a strict superset of patterns. Its height is smaller.

Start every atom at zero. At each pass, replace each atom by its cumulative mean minus the sum of the **previous** atoms at all strictly lower rules. Height one has no predecessor. If heights through $k$ are correct, the next pass is correct through height $k+1$. The product version starts at one and divides by the product of those predecessors. The identity $\ln(a/b)=\ln a-\ln b$ for positive $a,b$ connects the two recursions. The [Lean proof](audit/formal/sxpid3-count-intervals/README.md) shows that the resulting means agree with the original inverse matrix. The recursion needs no coefficient table. Both calculations share the same source events.

**A check by hand.** Take three observations with source triples $(0,0,0)$ twice and $(0,1,0)$ once. Set the target equal to the second source. For the rule requiring the second source alone, the signed product is $(3/2)^2\,3=27/4$. The mean is $\ln(27/4)/3$. This is a cumulative value. It is not the atom at that rule.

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

**Terms and assumptions.** Use the two populations on page 42. Each of six input pairs occurs 17 times. The 102 cases have equal probability in each population. The target is contact. Call the two populations $P$ and $Q$ and the binary target $T$. A **report** is the number $U$ of contacts in the 68 cases that match either input. The [categorical definition of Makkeh, Gutknecht and Wibral](https://arxiv.org/abs/2002.03356v5) uses the probability $U/68$. A **decoder** sees only $U$ and knows which population it serves. It can use a separate action for each value. The report is exact.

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

The best threshold now favours $Q$, 85 against 89. The conversion on page 52 changes the order. In $P$, 19 has a higher contact rate than 35. A lookup can act on 19 and ignore 35. An increasing threshold cannot. Using $U/68$ directly at $2/5$ instead gives 120 and 131. Both lose to always reporting contact.

**Equal error costs.** At a fixed threshold of one half, $P$ reports contact at 34, 35 and 36. It misses $8+11=19$ contacts and makes $8+16+1=25$ false alarms. In $Q$ only 43 passes, giving 36 misses and eight false alarms. Both totals are 44. Rejecting a tie changes only 34 in $P$, replacing eight false alarms by nine misses. The total becomes 45.

---

## Check the range of costs and the forecast itself

Let $t$ be the false alarm cost divided by the sum of the two error costs. Both costs are nonnegative and their sum is positive. Divide costs by this sum. A rule with $m$ misses and $f$ false alarms costs $m(1-t)+ft$. A free decoder prefers contact above contact rate $t$. Only the merged rows can affect its advantage. Their rates are $11/34$ and $8/17$. The advantage for $P$ is strict exactly between those rates. Outside this interval, including its endpoints, the two rows share a best action.

**Thresholds.** The cost lines follow by adding $h(1-t)-zt$ at each step on page 53. Here are all lines in step order.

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

**Related evidence.** On [9,752 later office minutes](audit/evidence/occupancy-fixed-predictor-loss-decomposition-2026-09-10.md), carbon dioxide supplied 0.001558 nats per minute beyond light. The fitted forecast lost 0.003319 nats per minute because its extra error was larger. This is a separate observation about forecast error. It does not test the conversion.

### Rust implementation and computational cost

The stable two-source call on page 51 gives $R$. The lookup and threshold tests are offline Python calculations. Grouping 102 cases gives five or four reports. Sorting $k$ distinct reports costs $O(k\log k)$ comparisons and the sweep uses $k$ updates and $O(k)$ storage. The check also tries all $2^k$ binary rules. No fitting, timing or physical gain is claimed. On measurements fit and test the rule on separate recordings.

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

**Compiled comparison.** Use the stable [categorical](crates/pid-core/src/sxpid.rs) and [minimum](crates/pid-core/src/discrete_pid.rs) routes. The Rust functions are `stable::categorical::discrete_sxpid2` and `stable::imin::imin_pid2` in `pid_core`. No experimental feature is required. The Python calls take three integer columns of shape $n$ by one. The comparison checks the four signed MGW atoms and four Williams–Beer values in nats for each table. There is no BROJA optimizer in this test. The derivation on page 77 gives its value here.

For these fixed alphabets, counting takes linear time in $n$. The count tables have constant size. Expanding the rows takes linear space. Exact product bit lengths can grow with the number of cases. The largest example uses 4,000 rows. The comparison is an offline check with an absolute tolerance of $2\cdot10^{-14}$ nats for each compiled value. A missing dependency, refused input, resource failure, cancellation or incomplete run supplies no result. There is no timing claim. See [the reproduction record](audit/research/symmetric-response/README.md).
