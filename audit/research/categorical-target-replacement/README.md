# When does replacing a target label change a source-rule comparison?

**Sepehr Mahmoudian · 2026**

[Illustrated report](../../../output/pdf/categorical-target-replacement.pdf) · [Complete input](nine-rows.json) · [Independent arithmetic checks](EVIDENCE.md)

<!-- body -->

## Can a wrong pairing change a correct comparison?

A sensor test can store a correct set of readings with the wrong outcome label. Consider three binary readings and one label per row. Keep the readings. With a known probability, discard the label and draw another from the original label distribution. The new draw can return the original label. How often can the procedure do this before the exact joint distribution gives a false comparison?

A **source** is a measured input. A **target** is the outcome of interest. A **query** specifies which source states to match. A **branch** requires every named source to match. A **rule** accepts a row if one or more of its branches match. Use a nonempty collection of nonempty branches. Remove a branch when a smaller one already accepts all its rows. For three named sources there are 18 such rules. The finite categorical shared-exclusions measure uses the event accepted by each rule. Logical implication orders these events. This study tests the event counts that enter that construction. [Makkeh, Gutknecht and Wibral, version 5](https://arxiv.org/abs/2002.03356v5) · [Gutknecht, Wibral and Makkeh, version 2](https://arxiv.org/abs/2008.09535v2)

A **joint key** consists of the three source states and one target. An **occupied** key occurs with positive mass. A **population law** specifies probabilities for all keys. An **empirical law** gives each key its observed share of the rows. A **marginal** sums joint probabilities over the other variable. A **conditional** probability restricts the law to an event of positive probability and divides by that event's probability.

Use $X$ for the three readings, $T$ for the label and $t$ for a particular label. Write $P$ for the original law, $p_t=P(T=t)$ for a positive target probability and $E_F$ for the source event of rule $F$. Write $e$ for the probability of replacement. Frequencies, chances and $e$ are dimensionless. A logarithm in this report is natural. Its information unit is the nat.

Under the exact law defined here, all 324 comparisons are correct for $0\le e<3/5$. Six false inclusions first appear at $e=3/5$. A single randomly relabelled set of nine records has a different probability of success. Independent sampling of new source-and-target records gives a third answer. The figures below use artificial data.

<!-- page -->

## Recompute the first failure

Fix the source query at 000. Each entry in the next table names one observed source row. Give each of the nine original keys probability $1/9$. Each target has mass $1/3$. The common query occurs at every target. A **genuine inclusion** means that every match pattern accepted by one rule is also accepted by the other. Check it directly on all eight possible source agreement patterns. [Original order study](../categorical-count-order/README.md)

| Target | Source rows |
|---|---|
| 1 | 000, 001, 011 |
| 2 | 000, 100, 101 |
| 3 | 000, 010, 110 |

Let $V_F(t)$ count original rows that pass $F$ and carry label $t$. Let $U_F=\sum_t V_F(t)$ count all original rows passing $F$. The **count test** accepts $E_F\subseteq E_G$ if the three target-intersection counts for $F$ are each at most those for $G$. At the population level use probabilities in the same rule. Multiplying all probabilities by the same positive constant preserves every comparison.

Keep each original target with probability $1-e$. Otherwise draw from the original target marginal independently of the original pair. The decision to replace is also independent of the pair. Under this mechanism the joint law is $P_e=(1-e)P+e P_X P_T$, where the product pairs a source draw and an independent target draw. Both marginals stay fixed. Nine times the new mass of $E_F$ at target $t$ is
$$
(1-e)V_F(t)+e\,U_F/3 .
$$

Let $F$ require sensor 1 to match. Let $G$ accept a match on sensor 2 or sensor 3. Their original count vectors are $(3,1,2)$ and $(2,3,3)$. Neither event contains the other. For $F$ minus $G$ the differences are $(1,-2,-1)$ and their sum is $-2$. At target 1 the new difference, in original count units, is $(1-e)-2e/3=1-5e/3$. It is positive below $3/5$, zero at $3/5$ and negative above. The other two coordinates remain negative. Thus at the boundary the weak count test first accepts this false inclusion. All three query keys still have mass $1/9$. This failure does not require an empty query.

<!-- page -->

## All ordered comparisons under this law

For a general finite law with positive target masses define
$$
d_t=\frac{P(E_F,T=t)-P(E_G,T=t)}{p_t},\quad
d=P(E_F)-P(E_G)=\sum_t p_t d_t,\quad m=\max_t d_t .
$$
Dividing the new target-intersection difference by $p_t$ gives $(1-e)d_t+ed$. Its maximum over targets is $(1-e)m+ed$ because every coordinate has the same terminal value $d$. A false inclusion remains detectable exactly while that maximum is positive. If $m>0>d$, equality first occurs at $e=m/(m-d)$. If $m>0=d$, it occurs only at one. If $d>0$, some target detects the failure throughout. A comparison already accepted at zero stays accepted since $d\le m$. Genuine event inclusion preserves every coordinate at every replacement probability.

![False inclusions rise from zero to 6, 24 and 60 at exact endpoints.](figures/replacement-thresholds.svg)

<a href="https://raw.githubusercontent.com/sepahead/pid-rs/main/assets/figures/replacement-thresholds.png"><img src="../../../assets/zoom.svg" alt="Zoom in" width="100" height="28"></a>

On all eight match patterns, 129 of the 324 ordered pairs are genuine inclusions. The remaining 195 start with a strict positive difference at some target. For each of these pairs the initial three integer differences have maximum $M$. Write $D$ for their sum. Its greatest joint-probability difference after replacement is $((1-e)M+eD/3)/9$. The minimum over the 195 pairs is $(1-5e/3)/9$ on the entire closed interval. The example on the preceding page attains this value. The exact comparison changes are 0, 6, 24 and 60 false inclusions on $[0,3/5)$, $[3/5,3/4)$, $[3/4,1)$ and $\{1\}$. The machine-readable record names every affected pair. [All pair thresholds](profiles.json) · [Separate truth-table check](check.py)

<!-- page -->

## Why the first threshold is sharp

The three original counts for a rule each lie between one and three. For a failed implication the nine-row construction gives $M\ge1$. If $M=2$, the other differences are at least $-2$, hence $D\ge-2$. If $M=1$, the only way to have $D<-2$ is a permutation of $(1,-2,-2)$. In each of the two negative target groups, $G$ must accept the singleton and $F$ must refuse the two-sensor match. Those two singletons force $G$ to accept every two-sensor match. To gain one in the remaining group, $F$ must then accept its singleton. That singleton also belongs to a two-sensor match at a negative group, a contradiction. Thus $M\ge1$ and $D\ge-2$ for every false pair. The worked pair attains both bounds with equality.

## Can a known error rate correct the counts?

If the exact rate $e$ is known and $e<1$, invert the joint mixture. Write $Q$ for the observed joint law and $R=Q_X Q_T$ for the product of its marginals. The original law is $(Q-eR)/(1-e)$. Holding $R$ and $e$ fixed, this inverse multiplies an error in a joint probability by $1/(1-e)$. With estimated marginals or rates, their errors enter the calculation as well.

Suppose only $Q$ is known exactly, on a finite alphabet. The greatest admissible rate is
$$
e_{\max}=\min_{(x,t):R(x,t)>0}\frac{Q(x,t)}{R(x,t)}.
$$
For a proposed rate below one, every cell of $Q-eR$ must be nonnegative. This gives the upper bound. Conversely, any such rate between zero and the bound gives a nonnegative inverse, of total mass one, with the observed marginals. If $Q=R$, even complete replacement is possible, whatever the original joint law with those marginals. This is the finite case of the known-component mixture bound. [Blanchard, Lee and Scott, Theorem 6](https://www.jmlr.org/papers/v11/blanchard10a.html) · [Scott, Proposition 2](https://proceedings.mlr.press/v38/scott15.pdf)

For the displayed law at $e=3/5$, the original key (011, target 2) has zero mass. Its product mass is $1/27$ and its observed mass is $1/45$. Their ratio is $3/5$; no other product-positive key has a smaller ratio. Without the original design, every rate from zero through $3/5$ is compatible with that same observed law. A cell missing from a small random sample need not have zero population probability. [Exact finite inverses](inverse.json)

<!-- page -->

## Which information comparisons survive?

For any source event of positive probability let $q_F(t)=P(T=t\mid E_F)$. At an occupied query, the signed local categorical redundancy is $I_F(t)=\ln(q_F(t)/p_t)$. This cumulative value comes before conversion to the separate contributions on the redundancy lattice. Occupancy at the common source vector makes the required conditional masses positive in the worked example. [Defining measure](https://doi.org/10.1103/PhysRevE.103.032149)

Replacement leaves $P(E_F)$ fixed. Dividing the joint mixture by this positive mass gives $q_{F,e}(t)=(1-e)q_F(t)+ep_t$. Therefore
$$
\exp I_{F,e}(t)=(1-e)\exp I_F(t)+e .
$$
For $e<1$ this expression is strictly increasing in the original information at each fixed target. The signed order there stays the same. At $e=1$ all these signed values are zero. This result concerns the population cumulative value at one target. It supplies no atom-order result after subtraction on the lattice. It also gives no expectation formula for a logarithm calculated from a random finite table.

At exact independence of the target and the **full source tuple**, every raw joint-count profile is proportional to the same target vector. One fixed independent table cannot capture the incomparability of the 18 rules. For the product of the displayed marginals take 27 observations. Each of the three targets receives three copies of source 000 and one copy of each of the other six supported source vectors. The two single-source rules requiring sensor 1 or sensor 2 both give $(6,6,6)$. Each rule accepts some source patterns refused by the other.

One can change the source law across experiments. If inclusion fails at a pattern, assign positive source mass both to a vector with that pattern and to the common query. Pair the sources with an independent positive two-label target. The queried event intersection differs in the required direction at both labels. Universal comparison over **all** such product laws therefore still characterizes genuine inclusion. Independence in a population also permits chance associations in a finite sample from that population. Pairwise independence of each source and the target need not imply independence of the full tuple and target.

<!-- page -->

## Relabel the original nine records independently

Keep the original nine source records fixed. Independently apply the replacement mechanism to each row. The chance of retaining its original label, including by chance after a redraw, is $a=1-2e/3$. The chance of receiving each other specified label is $b=e/3$. Success requires all three occupied query keys and the correct answer on **every** pair. Rows with the same full source vector still have distinct record identities in this experiment.

The three 000 records must receive distinct labels. Their six successful assignments consist of the original permutation, three transpositions and two cycles of length three. Their combined probability is $a^3+3ab^2+2b^3$.

The six other rows give six different match patterns. If two incomparable patterns share a target, choose two rules that accept every strict superset of either pattern. Add the first pattern to one rule and the second pattern to the other. Their only differing rows then lie at one target. One scalar cannot record their incomparability. Thus the patterns at any target must form a chain under inclusion. Conversely, nested patterns form a chain, and every rule accepts a final segment of that chain. Its length orders the final segments exactly. Each target must pair a one-sensor match with a two-sensor match that contains it. The three singleton patterns and three pair patterns form a six-cycle of admissible edges. It has two perfect matchings. Assign the target labels to the three edges in six ways.

These 12 assignments have respectively 1, 2, 6 and 3 possibilities with 0, 3, 4 and 6 changed labels among the six rows. This follows by listing the label permutations of the two matchings. For the original matching, their distances are 0 once, 4 three times and 6 twice. For the other matching they are 3 twice, 4 three times and 6 once. The records in the two groups are independent. Hence the exact probability of success is
$$
(a^3+3ab^2+2b^3)
(a^6+2a^3b^3+6a^2b^4+3b^6).
$$
At $e=0$ it equals one. At $e=3/5$ it is $6384/390625$. At $e=1$ exactly 72 of the $3^9=19{,}683$ label assignments pass, with probability $8/2187$. One passing random table at full replacement cannot establish an association in the population. [All finite assignments and two independent sampling counts](sampling.json)

<!-- page -->

## Draw new records from the original law

Now draw $s$ independent complete records, with replacement, from the original nine equally probable joint keys. Both the source and the target are drawn together. The condition for success is that all nine original keys occur. Omitting any of the three full-match keys breaks query occupancy. If a proper pattern is absent, the rules accepting all its supersets and all its strict supersets give the same observed counts. If every key occurs, positive multiplicities preserve each final-segment comparison on every chain.

There are $9^s$ equally likely ordered samples. If $j$ particular keys are forbidden, $(9-j)^s$ samples remain. Inclusion–exclusion over the nine keys gives the exact probability
$$
\frac{1}{9^s}\sum_{j=0}^9(-1)^j {9\choose j}(9-j)^s.
$$
Combinatorial powers use $0^0=1$. A second calculation starts from the one empty sequence. A sequence with $k$ distinct keys can repeat one of $k$ observed keys or add one of $9-k$ missing keys. These counts agree through 80 draws. With nine draws the probability is $9!/9^9=4480/4782969$. The smallest sample sizes for chances of at least 90, 95 and 99 percent are 38, 44 and 58. The accompanying integers check the probability at each threshold and at the previous sample size. [Source and recurrence](sampling.py)

For example, a team can inject the nine keys once each into a sensor log reader to test its interpretation of the rules. If it instead records nine independent draws from the stated balanced law, its chance of testing the same full condition is less than one in a thousand. The 44-draw figure reaches 95 percent only for independent draws from those nine equally likely keys. Unequal prevalence changes that number. Temporal dependence, other support, sensor faults and outcome-dependent missing labels need their own law. A direct Boolean comparison answers the logical question without a recording experiment. In a robot log, a lost timestamp could pair a sensor row with a different outcome. The replacement model requires the new outcome to be drawn independently with the stated prevalence. A clock fault correlated with a particular motion violates that assumption. Measuring the rate of such faults requires separate timing records.

<!-- page -->

## Rust implementation and computational cost

This is a project-defined finite comparison for categorical source events. The published partial information decomposition construction supplies the source events and local signed information. The independent label-replacement channel, exact numerical thresholds and fixed-record application in this report are project derivations. We make no claim of historical priority. The separate original word contains three named binary sources, three targets, nine occupied joint keys and nine unit observations. The exact replacement law has at most seven source vectors times three target labels. It retains the source coordinate system. It requires no fitted parameters, quantizer, nearest neighbours or resampling.

The stable Rust function `pid_core::stable::categorical::discrete_sxpid3` takes four categorical matrices with the same number of rows, one matrix for each source and one for the target. The rows define the empirical probability mass function. The function needs no optional feature. Its implementation is in `crates/pid-core/src/sxpid.rs`. No public Rust function computes this replacement curve, either exact success probability, or an estimator of the replacement probability. The reference calculations here use Python integers and rational numbers offline. There is no trained or online model. [Rust methods and availability](../../../METHODS.md) · [Implementation and cost reference](../../../RUST_IMPLEMENTATION_AND_COST.md)

For $R$ enumerated rules, $K$ occupied joint keys and $L$ targets, storing one target profile per rule takes $O(RL)$ numbers. Given precomputed event membership, accumulating the profiles takes $O(RK)$ additions. Comparing all ordered pairs takes $O(R^2L)$ operations. Keeping every pairwise result adds $O(R^2)$ values. This omits the separate cost of building the rule roster. The independent finite reader for nine records precomputes one relation bit set per possible row subset and then visits $3^9$ assignments. Those factors grow exponentially if the input dimensions increase. For $m$ draws on nine keys, the distinct-key recurrence takes $O(9m)$ integer transitions and ten integer counts if earlier answers are discarded. The integers grow with $m$. None of these operation counts is an elapsed-time or memory measurement.

Run the commands and compare the original output as specified in the evidence record. A changed file, incomplete rule roster, reversed logical order, wrong equality threshold or changed margin fails the relevant check. The replay script returns a failure if a child stops early. There is no production cancellation or real-time timing contract. The exact comparisons do not certify a Rust implementation, an arbitrary source parser, a continuous PID estimator, calibration under drift or field performance. No timing benchmark or independent human scientific review is reported. [Verification and retained controls](EVIDENCE.md)

Cite Sepehr Mahmoudian (2026), *When does replacing a target label change a source-rule comparison?* Include the exact pid-rs revision or release. Cite the method papers separately. [Software citation](../../../CITATION.cff)
