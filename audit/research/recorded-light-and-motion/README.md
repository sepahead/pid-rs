# What a recorded light level adds to a motion comparison

Sepehr Mahmoudian, 27 November 2026. [Searchable PDF](../../../output/pdf/recorded-light-and-motion.pdf)

<!-- body -->
## Which information changes, and which decisions change?

Two motion detectors and a light sensor recorded activity in a room where an observer also noted the number of people. We ask two questions. How does ignoring both motion readings change the information assigned to combinations of the three sensors? On later dates, how much does access to motion change the four-class predictions made from light?

A partial information decomposition separates contributions from sets of sources. Each signed contribution is an *atom*. We use the finite categorical shared-exclusions definition of Makkeh, Gutknecht and Wibral (MGW). The unit is the *nat*, which uses natural logarithms. A *source* is an input to the calculation. The *target* here is the recorded occupant count, zero through three. “Light on” in this report means that the stored light value exceeds zero lux, the recorded unit of illuminance. It does not establish physical darkness or a switch position when the value is zero. [MGW definition, Eqs. 15b and 16](https://arxiv.org/abs/2002.03356v5) · [Original measurement descriptions](https://archive.ics.uci.edu/dataset/864/room+occupancy+estimation)

**Information allocation.** On all 10,129 rows, replacing both motion readings by zero moves the 18 mean signed atoms by approximately **0.486127 nats** in total absolute value. Two named shared atoms drop by about 0.034349 and 0.072923 nats. On the 5,888 later rows the same two drops are about 0.041887 and 0.044941 nats. Use a two-sided tolerance of 0.05 nats per atom. A change passes when its absolute value is at most 0.05. One shared atom fails on all rows. Both shared atoms pass on the later rows, but the later atom assigned to light alone increases by about 0.073565 nats and fails.

**Four-class decisions.** Three conditional probability tables were fitted on the first two recorded dates. Compared on identical later rows, light plus motion made **144 more correct classifications** than light alone and reduced average logarithmic loss by about **0.144921 nats per row**. Here log loss is the negative logarithm of the fitted probability assigned to the recorded class. Each classification uses sensor readings from the same time as its target. There is no prediction horizon. [All three results](RESULT.json)

**Symbols.** Write $X$ for the light bit, $A,B$ for the individual motion bits, $C=(A,B)$ for their ordered pair, and $T$ for the occupant count. A joint empirical distribution gives each timestamp one unit of weight. A mean atom averages over its supported joint outcomes. A replacement sets both recorded motion bits to zero on every row while keeping its $X,T$ pair. A hard decision gives one class. A probabilistic decision assigns a probability to each of the four classes.

<!-- page -->
## What do the original rows contain?

Adarsh Pal Singh and Sachin Chaudhari supplied the *Room Occupancy Estimation* data. The raw file provides `Date`, `Time`, `S1_Light` in lux, `S6_PIR` and `S7_PIR` from ceiling-mounted passive infrared detectors, and `Room_Occupancy_Count`. The recorded count is a manual label. We used the literal two motion indicators, in that order. The criterion for $X=1$ was fixed as a light value strictly greater than zero. All finite nonnegative readings were retained. [Dataset and licence](https://doi.org/10.24432/C5P605) · [Original archive and instructions](data/README.md)

The training dates were 22 and 23 December 2017, in the order supplied. They contribute 1,462 and 2,779 rows. The later dates were 24, 25 and 26 December 2017 and 10 and 11 January 2018. Their row counts are 1,064, 1,716, 1,063, 997 and 1,048. The longest adjacent time gap lasts 1,318,547 seconds. The University of California, Irvine (UCI) repository describes four days of controlled collection, a roughly 6 by 4.6 metre room, and nominal transmissions every 30 seconds. The distributed file spans seven recorded calendar dates. We use its order and do not interpolate across the gap. [Time and class totals](DETAILS.json)

Each line below is one input group. Its three bits are light, first motion, second motion. Entries inside each count vector follow occupant classes 0, 1, 2, 3. All four target classes were present in training. Only classes 0, 2 and 3 appeared on the later dates.

| Input bits | Training counts by occupant class | Later counts by occupant class |
|---|---|---|
| 000 | 1,819, 0, 0, 0 | 4,017, 0, 0, 0 |
| 001 | 1, 0, 0, 0 | 1, 0, 0, 0 |
| 010 | 0, 0, 0, 0 | 3, 0, 0, 0 |
| 011 | 1, 0, 0, 2 | 1, 0, 0, 0 |
| 100 | 800, 297, 255, 116 | 1,568, 0, 15, 44 |
| 101 | 2, 4, 108, 110 | 0, 0, 12, 47 |
| 110 | 5, 143, 146, 59 | 4, 0, 12, 20 |
| 111 | 6, 15, 146, 206 | 0, 0, 54, 90 |
| **Total** | **2,634, 459, 655, 493** | **5,594, 0, 93, 201** |

The later 294 nonempty observations all occur on 10 January. Class 1 has no later observation. Each timestamp has equal weight, so a sustained episode contributes several rows. The labels supply neither one independent trial per timestamp nor performance in another room.

<!-- page -->
## Two measured rules and three probability tables

![The two signed decreases on all and later rows, beside later four-class log loss and correct counts for the three sensor inputs](figures/measured-light-and-motion.svg)

**Figure 1.** The left panel compares two particular MGW atoms. At a reference row, “either motion” means that a comparison row agrees on at least one of the two motion bits. “Light or either motion” includes agreement on light as another way to qualify. Each numerical point is its old mean atom minus its mean after both motion bits are replaced. The probability tables on the right use the same 4,241 fitting rows and the same 5,888 later rows. The label tally rewards a correct class equally at every timestamp. Log loss evaluates the full vector of reported class probabilities. Decimal labels in this figure are approximations. [Source and count check](EVIDENCE.md)

**One target, two decisions.** The two shared atoms have a fixed signed sum set by the measured motion–target marginal of each period. This identity can rule out a tolerance without knowing which atom will cross it. For all rows their sum is about 0.107273 nats. At least one drop exceeds 0.05363 nats. The measured light reading shows that the second atom is the larger one. It also happens to be larger on the later subset, whose shared sum is only about 0.086828 nats. In that subset both drops are strictly below 0.05. The algebra does not require the same atom to be larger under a different completion. [Companion marginal proof](../signed-motion-marginal-envelopes/README.md)

**A third atom fails the same check.** We examined the light-only atom after the original 18 positions had been calculated. On the later rows it changes from about $-0.013296$ nats to $+0.060268$ nats when both motion bits are set to zero. The original value minus the replacement value lies between $-0.073564586444$ and $-0.073564586443$ nats. Its magnitude exceeds 0.05 even though both shared atoms in the figure pass. Step 2 of the October allocation proof gives a direct way to check the sign. The change equals minus the original mean signed redundancy at the rule “light matches, or both motion bits match.” [October proof, Step 2](https://github.com/sepahead/pid-rs/blob/287a2857269102eac6b17b0a7d752d7b2b67b4cd/audit/archive/retained-worktree-fragments-20261113/payload/shared-pending-v1/output/SXPID_ALLOCATION_L1_BOUND_2026_10_12.md.txt#L120-L133) · [Exact three-atom comparison](TOLERANCE-RETURN.json)

The hard decisions without a sensor and with light alone both select zero on every later row. Yet light alone assigns different probabilities to occupied classes in its two groups. Its mean log loss falls from about 0.556 to 0.367 nats per row. Adding the two motion bits changes the probability table again. Those decisions identify some recorded two- and three-person observations and also miss five empty observations that light alone classified correctly. This is useful for distinguishing a software tolerance on an atom from an application criterion on a four-class decision.

<!-- page -->
## How are the signed changes calculated?

For an occupied reference tuple $z=(x,a,b,t)$, a *branch* specifies the source coordinates that must all agree. A *rule* is a nonempty list of nonempty branches, with no branch containing any other. Its source event $E$ is the union of the branch agreement events. Each comparison row satisfying one or more branches counts once. Let $N$ be the sample size, $U$ the source event count, $V$ its count among the rows with target $t$, and $n_t$ the count of target label $t$ across all rows. The local signed redundancy value is $\log(NV/(Un_t))$. The anchor supplies a positive row to every factor. The empirical mean weights that value by the frequency of the anchor. [MGW finite construction](https://arxiv.org/pdf/2002.03356v5) · [Ordering the rules](https://doi.org/10.1098/rspa.2021.0110)

At each rule, its mean redundancy value equals the sum of the signed atoms below it, including its own. A rule lies below another if every branch of the latter contains a branch of the former. Successively subtracting the lower atoms determines all 18 signed atoms. Denote by $d_i$ the old mean atom at rule $i$ minus its mean after replacement. The total movement is $D=\sum_i |d_i|$. The motion marginal alone determines four two-source atoms. Their summed absolute magnitude $L$ is the previously proved minimum over unrestricted retained-source completions. Write $H(C)$ for motion-pair entropy, $I(C;T)$ for mutual information and $I(C;T\mid X)$ for the conditional information gained from motion when light is supplied.

| Quantity in nats, approximate | All 10,129 rows | Later 5,888 rows |
|---|---:|---:|
| Motion entropy $H(C)$ | 0.489938 | 0.211751 |
| Motion information $I(C;T)$ | 0.248003 | 0.138295 |
| Sharp marginal minimum $L$ | 0.248003 | 0.138295 |
| Conditional information $I(C;T\mid X)$ | 0.142072 | 0.093485 |
| Refined lower bound | 0.353934 | 0.183105 |
| Measured movement $D$ | 0.486127 | 0.243195 |
| Upper bound for one retained source | 1.711751 | 0.708710 |

The companion inequality is $D\ge L+|I(C;T\mid X)-I(C;T)|$. The October one-retained-source inequality implies $D\le4H(C)-I(C;T)$. The table approximates each quantity. As six-decimal guarantees, $D$ is at least 0.353934 and at most 1.711751 on all rows, and at least 0.183105 and at most 0.708710 on later rows. The sharp marginal minima exceed 0.248003 and 0.138294, respectively. The exact outward integer intervals accompany every entry. The complete and later distributions have 21 and 14 occupied joint keys, with the light bit equal to one on 4,284 and 1,866 rows. [Exact reported intervals](RESULT.json) · [October upper bound, sections 3–4](https://github.com/sepahead/pid-rs/blob/287a2857269102eac6b17b0a7d752d7b2b67b4cd/audit/archive/retained-worktree-fragments-20261113/payload/shared-pending-v1/output/SXPID_ALLOCATION_L1_BOUND_2026_10_12.md.txt)

<!-- page -->
## How were the later decisions scored?

Each fitted model has one group without sensors, two groups with light alone, or eight groups with all three bits. For training group $g$, let $n_{gt}$ be its count of target $t$ and $n_g$ its total count. We add one half-count for each of four classes. The fitted probabilities are
$$
q_g(t)=\frac{n_{gt}+1/2}{n_g+2}.
$$
These probabilities are positive even when the training group is empty. The hard decision chooses the smallest target attaining the highest probability. All training groups and the light threshold were fixed before scoring. The later labels enter the evaluation and the descriptive later decomposition. They do not enter the fitted tables.

For input 010, the training count is zero for every class. Its probabilities are all one quarter. Its three later rows have observed target zero, so the tie rule counts all three as correct, with loss $\log4$ nats each. This shows why a correct hard decision does not imply a confident probability. For input 101, training counts are 2, 4, 108, 110. The fitted target-3 probability is $221/452$. Class 3 is the decision, accounting for 47 correct target-3 observations and 12 incorrect target-2 observations in this later group. The other two models have no unobserved training groups.

| Fitted input | Correct later labels by true classes 0, 1, 2, 3 | Correct total | Mean log loss, nats per row |
|---|---|---:|---:|
| No sensor | 5,594, 0, 0, 0 | 5,594 | 0.555726 |
| Light only | 5,594, 0, 0, 0 | 5,594 | 0.367418 |
| Light and both motion bits | 5,589, 0, 12, 137 | 5,738 | 0.222496 |

On the very same later outcomes, adding motion makes 149 newly correct and five newly incorrect classifications. Its mean loss minus the light-only loss lies between $-0.144921185799$ and $-0.144921185798$ nats per row. We enclose the exact product of the paired probability ratios, then divide its logarithm by the number of later rows. This uses the pairing before rounding. The earlier periods have a different class mix and there is no observed later target 1 on which to assess that class. A single later-record comparison with these models cannot identify a preferred sensor for a different time, room or decision cost. [Confusion tables and exact probabilities](DETAILS.json) · [Mean losses by recorded class](LATER-CLASSES.json)

<!-- page -->
## Rust implementation and computational cost

The Rust module `pid_core::stable::categorical` provides `discrete_sxpid3_averaged` for 18 empirical three-source means and `discrete_sxpid2_averaged` for the two-source marginal. Both are on the default library surface. Provide aligned source and target matrices of integer labels, with each of $X,A,B$ identified as a separate scalar source. A second call on the recoded rows supplies the other set of atoms. These library functions use binary64 floating point. The fixed probability forecasts, exact integer verification and this paired comparison are implemented in the portable Python source. This study measured the exact reference calculation. It did not time or compare a Rust invocation here. [Stable methods](../../../METHODS.md) · [Rust calculation and budgets](../../../RUST_IMPLEMENTATION_AND_COST.md)

With $N$ rows, fixed width and $K$ occupied complete keys, the Rust histogram requires at most $O(N\log(\max(2,N)))$ work. The event calculation uses at most $O(uahK^2)$ coordinate comparisons for $u$ rules, at most $a$ branches per rule and total scalar width $h$. Inversion follows per supported key. Asking for pointwise values can retain $O(K(u+h))$ extra output. The averaged-only version avoids that output. The resource-limited variants support a work budget and cancellation. After input validation the probability-table fit and later score scan have linear row cost for this fixed eight-group, four-class design. The exact Python computation also depends on the sizes of the integer factors.

The original event-count program took 67.04 and 56.59 seconds in the two Python modes on the shared host. Its sampled process-group peaks were 71,598,080 and 78,725,120 bytes, under a one-gibibyte limit (a gibibyte is $2^{30}$ bytes). The programs reconstruct increasing timestamps, fit the declared counts and test exact source event and probability products. A second implementation builds rule truth sets and factors each integer count into primes, preserving all before, after and change products. Each program had a 480-second limit. A failed guard gives no completed verification. No resampling, fitted parameters beyond group counts, or real-time guarantee enters the result. [Code, workload and adverse cases](EVIDENCE.md) · [Integer product certificates](EXACT-PRODUCTS.json)

The October project study already gave the 4 by 4 motion–occupancy table and simple binary-presence and modal-count comparisons on the same recording. The separate marginal study proved a completion bound without using an observed third reading. This report applies that bound to a specified recorded light value, then compares actual later four-class decisions and probability losses. The user of a forecast can use the direct class and loss table without selecting a decomposition. A different loss, light threshold, site or split would define another study. Model-assisted reviewers shared the donor, definitions and computer. The precise calculations are reproducible, but this is neither a human scientific review nor a population calibration study. [October occupancy evidence](https://github.com/sepahead/pid-rs/blob/287a2857269102eac6b17b0a7d752d7b2b67b4cd/audit/archive/retained-worktree-fragments-20261113/payload/shared-pending-v1/output/CONSTANT_CHANNEL_OCCUPANCY_SCREEN_2026_10_12.md.txt)

**Citation.** Sepehr Mahmoudian (2026), *What a recorded light level adds to a motion comparison*. Give the exact repository commit or release, along with the UCI data and MGW citations. [CITATION.cff](../../../CITATION.cff)
