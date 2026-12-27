[Previous · Which rows enter the calculation?](events.md) · [Guide](../MATHEMATICAL_RESULTS_GUIDE_CURRENT.md) · [PDF pp. 46–53](../output/pdf/mathematical-results-guide-current.pdf) · [Next · When does the best action change?](decisions.md)

# What changes if the recording changes?

Distinguish a missing label, a new label and a new sample. Compare measured light with a later decision.

[Definitions and a worked example](start.md)

---

### Choosing a series order for a known amplitude range

Keep the same three source angles, target angle, radian scales and population density. Only the joint term is truncated. Let $`R_*`$ be the first four-moment threshold in the section on four even moments. The error target is strictly below one part per million for the positive average top atom.

| Total amplitude $`r`$ | Choice with a stated guarantee |
|---|---|
| $`r=0`$ | Return the exact atom zero. The absolute error is zero and the relative error is undefined. |
| $`0<r<R_*`$ | Four even joint moments suffice in every direction. |
| $`R_*\le r\le1/2`$ | Seven suffice in every direction. At $`R_*`$ four moments reach equality on the first harmonic axis. |
| $`1/2<r\le1`$ | Use 7,278 for a guarantee that includes radius one. A specified smaller range can require fewer terms. |
| $`r>1`$ | The assigned weight is negative on an open set. It cannot define this density. |

For $`0<r\le1/2`$, the seven-moment error is at most $`143/268435456`$, below $`10^{-6}`$. On the second harmonic axis at $`r=1/2`$, the six-moment error is at least $`297/278921216`$, above $`10^{-6}`$. Thus seven is the least order for a guarantee over the whole half-amplitude range. An uncertain input needs a method valid throughout its interval. Use seven if that interval stays in $`(0,1/2]`$ but a comparison with $`R_*`$ remains unresolved. Rounding, parameter fitting and nearest-neighbour estimation require separate accuracy bounds. [Proof and rational endpoint calculations](../audit/research/angular-ray-monotonicity/EXPOSITION.md) · [Range conditions and a mixture example](../audit/research/angular-ray-monotonicity/MODEL-SELECTION.md)

As an example of a different input assumption, take a fair bit $`X`$ and an independent fair operating condition $`C`$. Let $`T=X`$ when $`C=0`$ and $`T=1-X`$ when $`C=1`$. For each known condition, $`X`$ gives the target, so $`I(X;T\mid C)=\ln2`$ nats. In the pooled table all four pairs are equiprobable, so $`I(X;T)=0`$. This last calculation concerns a finite categorical law. The angular truncation guarantee still requires the four-angle population above. [Categorical definition](https://doi.org/10.1103/PhysRevE.103.032149)

---

## What does a zero at one sensor setting tell us?

Fix a reference reading for each sensor. The **agreement pattern** lists the sensors that match their reference readings. A shared-exclusion rule accepts a pattern when it satisfies any of the rule's specified sets of matches. In the example, the reference is 000. The first sensor can read 0, 1 or 2. The other two always read 0.

![Four observations before and after comparing the source labels with the reference 000.](../assets/figures/query-agreement.png)

[![Zoom in](../assets/zoom.svg)](https://raw.githubusercontent.com/sepahead/pid-rs/main/assets/figures/query-agreement.png) Four observations before and after comparing the source labels with the reference 000. [Original figure](../audit/research/categorical-agreement-and-test-size/figures/query-agreement.svg)

Readings 100 and 200 predict different target labels. They give the same agreement pattern, since both differ from 000 only at the first sensor. After grouping by pattern, each group gives each target with probability one half. All 18 rules have zero signed local shared information at both targets. The original readings still give $`\ln(2)/2`$ nats of mutual information about the target.

At the fixed reference, compare the probability that a rule matches and the target has label $`t`$ with the product of the two separate probabilities. Equality for all rules and every target label with positive probability holds exactly when the **agreement pattern** and the target are independent. All the corresponding signed information values are finite exactly when the complete source reference occurs with each such label. When the pattern determines the original readings, independence also holds for those readings. Otherwise the original contingency table directly tests what grouping can hide.

A separate result gives the smallest complete test of the rule-count ordering for three mutually independent, nonconstant binary sources when all three target labels occur at the same reference. One test table needs just **ten distinct joint keys and sixteen observations**. If all three source bits must be fair, it needs twenty-four observations. The target can depend on the sources. These are exact test-table sizes. A probability of seeing those keys in random data requires a sampling model. [Proofs and original cases](../audit/research/categorical-agreement-and-test-size/README.md) · [Sampling checks](../audit/research/categorical-agreement-and-test-size/EVIDENCE.md) · [Seven-page report](../output/pdf/categorical-agreement-and-test-size.pdf)

---

## How a newly generated label changes shared information

Suppose a forecaster knows a sensor reading $`R`$ and wants to predict a target $`T`$. Draw a label $`C`$ independently of the pair $`(R,T)`$. The label cannot improve the ideal forecast given $`R`$. It can still change the shared term of the categorical measure defined by Makkeh, Gutknecht and Wibral. That measure uses the event that a reading or a label matches the observed value. [Defining paper, Sections II–III](https://arxiv.org/pdf/2002.03356v5)

![The difference between the mutual information and the signed shared mean for different independent-label probabilities. With one label held at probability one half, the gap stays above zero.](../assets/figures/label-gap.png)

[![Zoom in](../assets/zoom.svg)](https://raw.githubusercontent.com/sepahead/pid-rs/main/assets/figures/label-gap.png) The difference between the mutual information and the signed shared mean for different independent-label probabilities. With one label held at probability one half, the gap stays above zero. [Original figure](../audit/research/independent-label-shared-exclusions/figures/label-gap.svg)

Fix a finite distribution in which the reading and target are dependent. As the label design varies, the signed shared mean approaches the mutual information of $`R`$ and $`T`$ exactly when the **largest label probability approaches zero**. For example, let $`R=T`$ be a fair bit. Keep one label of probability one half. At each integer stage $`j\ge1`$, divide the other half into $`2^j`$ equal parts. The limiting shared mean is $`\ln 2-\tfrac12\ln(3/2)`$, about 0.490415 nat. The original reading still carries $`\ln 2`$ nats. A constant label gives zero shared mean. When $`R`$ and $`T`$ are independent, the shared mean is zero for every independent label design.

For $`m`$ equally likely labels, the gap has order $`1/m`$ if a target of positive probability is absent at some observed reading. With dependent variables and all those targets possible at every observed reading, the order is $`1/m^2`$. These are bounds for a fixed distribution. The program also checks 426 finite designs and five refinements. [Proof, assumptions and costs](../audit/research/independent-label-shared-exclusions/README.md) · [Exact and numerical checks](../audit/research/independent-label-shared-exclusions/EVIDENCE.md) · [Seven-page study](../output/pdf/independent-label-shared-exclusions.pdf)

---

## Replacing a sensor label and selecting observations

One observation records a retained reading $`R`$, a target $`T`$ and a label $`C`$. **Replacing** every label by one constant keeps every original observation. The frequency of each pair $`(R,T)`$ stays the same. **Selecting** observations with a particular label $`c`$ keeps only the original matches. When the label occurs, the resulting frequencies give the conditional distribution of $`(R,T)`$ given $`C=c`$. If the label never occurs, the selected sample is empty.

Give each triple in this example one observation, in reading, target and label order. With $`(0,0,0),(0,0,1),(1,1,0),(1,1,1)`$, select label 0. Two observations remain. The pairs $`(0,0)`$ and $`(1,1)`$ still have probability one half each. With just $`(0,0,0),(1,1,1)`$, selecting label 0 leaves only $`(0,0)`$. Replacing both labels instead would keep both pairs equally frequent. Selecting label 2 in either example gives no conditional frequency.

The October room-occupancy screen reports 8,204 observations with zero occupants among the 8,931 with motion label 00. Across all 10,129 observations, 8,228 have zero occupants. The fractions $`8204/8931`$ and $`8228/10129`$ differ. For this recording, selecting label 00 changes target frequencies, so it also changes the joint frequencies of any retained reading and the target. The archive calls the retained reading $`X`$. [Original screen, lines 71–72 and Section 2](../audit/archive/retained-worktree-fragments-20261113/payload/shared-pending-v1/output/CONSTANT_CHANNEL_OCCUPANCY_SCREEN_2026_10_12.md.txt) · [Two examples, original digest and exact check](../audit/research/independent-label-shared-exclusions/CONSTANT-RECODING.md)

---

## What can two sensors tell us about the change before we see a third?

One observation in the UCI room recording gives two motion bits and a manually recorded number of people, from zero to three. Suppose we keep a third reading on each observation but replace both motion bits by zero. Define the *movement* as the sum of the absolute changes in all 18 mean signed contributions of the finite categorical shared-exclusions measure. Each contribution is measured in nats.

The measured table alone gives a sharp minimum. Compute the four signed contributions for the two motion bits and add their absolute values. The result on the 10,129 observations is about **0.248003 nats**. A constant third reading attains this value. A hypothetical third reading equal to the recorded count gives **1.133266 nats** on the same observations. The two motion bits then add zero conditional mutual information given the third reading. The exact maximum over admissible third readings remains open.

![Two motion bits and the occupant count fix four group sums. The right panel shows two attained totals and an upper bound for one retained reading.](../assets/figures/motion-groups.png)

[![Zoom in](../assets/zoom.svg)](https://raw.githubusercontent.com/sepahead/pid-rs/main/assets/figures/motion-groups.png) Two motion bits and the occupant count fix four group sums. The right panel shows two attained totals and an upper bound for one retained reading. [Original figure](../audit/research/signed-motion-marginal-envelopes/figures/motion-groups.svg)

Two of the 18 contributions share a total drop of about 0.107273 nats, measured before minus after replacement. At least one drops by more than 0.05363 nats, although either one can be the larger. Lyu, Clark and Raviv give the underlying two- and three-member sums in Corollary 1, Eqs. (8)–(9). The present calculation applies finite shared-exclusions events to a specified replacement and proves when the lower bound is attained. [Primary source](https://arxiv.org/pdf/2508.05530v2#page=9) · [Proof, assumptions and computational cost](../audit/research/signed-motion-marginal-envelopes/README.md) · [Eight-page report](../output/pdf/signed-motion-marginal-envelopes.pdf)

---

## What do the recorded light level and the later decisions add?

For the same room observations, add a light reading to the two motion readings. Set it to one above zero lux and to zero otherwise. Replacing both motion bits by zero moves the 18 mean signed contributions by **0.486127 nats** on all 10,129 timestamps. The two shared contributions drop by about 0.034349 and 0.072923 nats.

On the later 5,888 timestamps those drops are 0.041887 and 0.044941 nats. Both pass a tolerance of 0.05 nats in either direction. A separate check of the saved results found that the light-only contribution rises from about −0.013296 to +0.060268 nats. Its change exceeds the same tolerance. Checking just the two shared contributions would miss this change.

![Changes in signed contributions on all and later observations, with decisions from probability tables fitted on the first two dates.](../assets/figures/measured-light-and-motion.png)

[![Zoom in](../assets/zoom.svg)](https://raw.githubusercontent.com/sepahead/pid-rs/main/assets/figures/measured-light-and-motion.png) Changes in signed contributions on all and later observations, with decisions from probability tables fitted on the first two dates. [Original figure](../audit/research/recorded-light-and-motion/figures/measured-light-and-motion.svg)

For the four-class task, fit counts on the first 4,241 timestamps, adding one half to each class count in each input group. Choose the most probable class and the smallest label in a tie. On the later timestamps, light alone classifies 5,594 correctly. Light plus motion classifies 5,738 correctly, with 149 improvements and five newly incorrect decisions. In the order light, first motion, second motion, training has no row 010. All three later rows with this input have class zero. Choosing the largest tied label gives 5,735 correct. No later row has class one. Repeated readings in one episode need not be independent. Adding motion to light reduces mean log loss by **0.144921 nats per observation**. These decisions use readings taken at the time of each recorded count. The classification and log-loss scores answer the prediction question directly. The signed calculation identifies which information contributions cross a software tolerance. [Measurements, code and costs](../audit/research/recorded-light-and-motion/README.md) · [Saved tolerance calculation](../audit/research/recorded-light-and-motion/TOLERANCE-RETURN.json) · [Six-page report](../output/pdf/recorded-light-and-motion.pdf)

---

## Why target counts can accept a false implication

At a fixed source triple, a rule selects observations that match its specified coordinates. Rule $`F`$ implies rule $`G`$ when every source triple selected by $`F`$ is also selected by $`G`$. Within each target class, implication therefore makes the count for $`F`$ less than or equal to the count for $`G`$. The project checks whether the converse holds. The source events come from the categorical shared-exclusions measure of Makkeh, Gutknecht and Wibral. [Defining measure](https://doi.org/10.1103/PhysRevE.103.032149) · [Logical order](https://doi.org/10.1098/rspa.2021.0110)

Use all eight binary source triples four times each. Set the target to the parity of the first two bits in three copies and the opposite value in the fourth. Parity is one when the bits differ. The third bit does not affect the target probabilities. All 16 possible source–target combinations occur. Compare each triple with 000.

![The source triples 011 and 100 each satisfy only one of the two rules, although the first rule has smaller counts in both target classes.](../assets/figures/counts-and-implications.png)

[![Zoom in](../assets/zoom.svg)](https://raw.githubusercontent.com/sepahead/pid-rs/main/assets/figures/counts-and-implications.png) The source triples 011 and 100 each satisfy only one of the two rules, although the first rule has smaller counts in both target classes. [Original figure](../audit/research/categorical-agreement-and-test-size/noisy-parity/figures/counts-and-implications.svg)

Let $`F`$ require a match on source 1. Let $`G`$ require a match on source 2 or a joint match on sources 1 and 3. Their counts for targets 0 and 1 are $`(8,8)`$ and $`(9,11)`$. Triple 011 satisfies only $`F`$. Across the 18 rules, the count test accepts all 129 valid implications and **42 of the 195 false implications**. Doubling each observation and splitting the copies of target 1 between labels 1 and 2 sends every count pair $`(a,b)`$ to $`(2a,b,b)`$. The same 42 errors occur with three target labels. For these test inputs, use the actual accepted source sets to check an order implementation. [Original counts and comparisons](../audit/research/categorical-agreement-and-test-size/noisy-parity/README.md) · [Four-page report](../output/pdf/categorical-agreement-noisy-parity.pdf)

---

## Which positions get positive weight after taking a logarithm?

A finite ordered set has a *join* if each pair of positions has a least common upper position. For positions $`x,y`$ write this join as $`x\vee y`$. Give each position $`x`$ a nonnegative real weight $`w(x)`$. Their total $`\rho`$ must be strictly less than one. The lower cumulative sum $`Cw(a)`$ adds the weights at and below $`a`$. We seek weights $`g`$ whose lower sums are $`Cg(a)=-\ln(1-Cw(a))`$. The logarithm is natural. This is a question about exact weights. No observations or sampling assumptions are required.

For integer $`j\geq1`$, let $`P_j(a)`$ be the sum of products $`w(x_1)\cdots w(x_j)`$ over ordered lists with join $`a`$. Then $`P_1=w`$. A join lies below or at $`a`$ precisely when every member does. Thus $`CP_j(a)=(Cw(a))^j`$ and $`\sum_aP_j(a)=\rho^j`$. The classical logarithm series now gives $`g(a)=\sum_{j\geq1}P_j(a)/j`$. Its lower sums determine $`g`$ uniquely by subtraction from the lowest positions upwards. All terms are nonnegative. Hence $`g(a)>0`$ exactly when some **nonempty** set of positive input positions has join $`a`$. [Logarithm series](https://dlmf.nist.gov/4.6.E1) · [Eight formal statements](../audit/formal/lean-prefix-mgw-mean/sources/MgwBridgeDepsV1/JoinLog/Contract.lean) · [Proofs](../audit/formal/lean-prefix-mgw-mean/sources/MgwBridgeDepsV1/JoinLog/Proofs.lean)

Keep the first $`K`$ degrees, where $`K\geq0`$ is an integer, and write $`g_K(a)`$ for their sum. Each omitted term is nonnegative. Summing by degree gives the exact total error. Replacing each omitted divisor by $`K+1`$ bounds it by a geometric series:

```math
\sum_a |g(a)-g_K(a)|=-\ln(1-\rho)-\sum_{j=1}^{K}\frac{\rho^j}{j}
\ \leq\ \frac{\rho^{K+1}}{(K+1)(1-\rho)}.
```

Put weight $`1/4`$ at each of two incomparable positions and zero at their common bottom and top. Their join is the top. Each middle position gets $`\ln(4/3)`$ and the bottom gets zero. The top gets $`\ln 2-2\ln(4/3)=\ln(9/8)>0`$. At degree two the two possible orders of the middle positions each supply $`1/16`$ to $`P_2`$ at the top. The sum over all positions through degree two is $`5/8`$. The total error is $`\ln 2-5/8\leq1/12`$. At total mass one a single positive position gives the divergent harmonic series.

The project formalised these eight statements. Four local checks succeeded. One full attempt failed. For categorical shared exclusions, possible source tuples supply weights at positions determined by the source indices that differ from a reference source-and-target outcome of positive probability. Tuples that match every source are omitted. Use unconditional probabilities for the informative part and probabilities given the reference target for the misinformative part. Both omitted masses are positive. In a sampled prefix, only rows with the reference target count towards the conditional degree. Subtracting the parts can give a negative signed value. [Original verification](../audit/evidence/prefix-mgw-mean-formal-verification-2026-09-08/dependencies/generic-acceptance.json) · [Categorical correspondence](../audit/formal/lean-prefix-mgw-mean/SOURCE_CORRESPONDENCE.md) · [Defining categorical paper](https://doi.org/10.1103/PhysRevE.103.032149)

**Rust implementation and computational cost.** The eight statements have no general Rust API. Given a stored table of joins for $`m`$ positions, start with $`P_1=w`$. For each pair $`(x,y)`$, add $`P_j(x)w(y)`$ to $`P_{j+1}(x\vee y)`$. For $`K\geq1`$ this uses $`O(Km^2)`$ exact-real operations and $`O(m)`$ further storage. No timing or floating-point error bound is reported.

---

[Previous · Which rows enter the calculation?](events.md) · [Guide](../MATHEMATICAL_RESULTS_GUIDE_CURRENT.md) · [PDF pp. 46–53](../output/pdf/mathematical-results-guide-current.pdf) · [Next · When does the best action change?](decisions.md)
