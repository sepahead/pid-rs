# What motion counts determine about information reallocation

Sepehr Mahmoudian, 27 November 2026. [Searchable PDF](../../../output/pdf/signed-motion-marginal-envelopes.pdf)

<!-- body -->
## Can a motion signal be replaced by a constant?

Two ceiling-mounted motion sensors record whether they detected activity. A partial information decomposition assigns signed contributions to individual sensors and their combinations. Each such contribution is an *atom*. We measure information in *nats*, the unit for natural logarithms. Suppose the readings are changed to zero before this calculation. Other sensor readings and the occupant count stay as recorded. If only the motion-by-occupancy table is available, how much must the allocation of signed information change?

**The four measured atoms set a sharp minimum.** Compute the four signed contributions of the two motion sensors and add their absolute values. Every compatible third reading gives at least this much change in the full three-source decomposition. A constant third reading attains the minimum. The measured frequency table has **16** cells.

In one room recording from the University of California, Irvine (UCI) repository, the minimum is **0.248003 nats**. A hypothetical third reading that copies the occupant count gives **1.133266 nats** on the same observations. With that copy, the motion readings add zero conditional information for predicting the count. Nevertheless, their replacement changes the signs or magnitudes allocated across the decomposition. The copy is a mathematical completion of a missing variable. [Dataset and licence](https://doi.org/10.24432/C5P605)

**Terms.** A *source* is a named categorical input. A *target* is the categorical quantity it may describe. A *marginal distribution* sums out the unspecified variables. A *completion* specifies a joint distribution that has this marginal. An *atom* is a signed mean contribution recovered by subtracting lower contributions on the redundancy lattice. That lattice is an ordered set of source rules. An average weights each supported outcome by its joint probability. We use the finite shared-exclusions definition of Makkeh, Gutknecht and Wibral (MGW). [Defining paper, Eqs. 15b and 16](https://arxiv.org/abs/2002.03356v5) · [Order and parthood](https://arxiv.org/abs/2008.09535v2)

**Notation.** Let $A=(A_1,\ldots,A_k)$ contain the measured readings, $X=(X_1,\ldots,X_m)$ the retained ones, and $T$ the target. Each alphabet is finite, with $k,m\geq1$. Write $H$ for entropy, $I$ for mutual information and $I(A;T\mid X)$ for conditional mutual information. These describe the given finite distribution. For the room data, each recorded row has weight $1/10129$. No inference about independent draws is needed for this interpretation.

<!-- page -->
## What can change with the retained reading?

The complete measured input is the following table. The first bit is the passive-infrared detector `S6_PIR` and the second is `S7_PIR`. The target, `Room_Occupancy_Count`, is a manually recorded count. One row of the file is one timestamped observation. Each comparison in Figure 1 adds one hypothetical retained reading to those same rows. The three source positions are this reading and the two measured bits.

| Motion state | 0 people | 1 person | 2 people | 3 people |
|---|---:|---:|---:|---:|
| 00 | 8,204 | 297 | 270 | 160 |
| 01 | 4 | 4 | 120 | 157 |
| 10 | 12 | 143 | 158 | 79 |
| 11 | 8 | 15 | 200 | 298 |

![Four guaranteed atom decreases round down. The two attained changes are approximate. For any one retained source the total is at most 1.71176 nats.](figures/motion-groups.svg)

<a href="https://raw.githubusercontent.com/sepahead/pid-rs/main/assets/figures/motion-groups.png"><img src="../../../assets/zoom.svg" alt="Zoom in" width="100" height="28"></a>

**Figure 1.** A drop means the old signed mean minus its value after both motion bits are set to zero. Left, each marginal sum is spread over the named number of full-system atoms. At least one drop is at least the group mean. Here $A$ and $B$ in the figure are the first and second motion bit. “Or” means agreement with a reference row on any named source. Right, both measured tables are identical. The upper bound applies to **one** retained source and need not be attained. For five-decimal guarantees, the four drops round down and the ceiling rounds up. At least one shared atom drops by at least 0.05363 nats. The total is at most 1.71176 nats. The two attained totals carry an approximation sign. [Integer endpoints](RESULT.json)

The two motion bits have all four states and all four occupant counts occur with each state. There are 1,198 rows with some motion. Of the 8,931 rows without detected motion, 727 have occupants. These are counts from the same recording. [Original observations](https://archive.ics.uci.edu/static/public/864/room+occupancy+estimation.zip) · [All 18 changes per completion](DETAILS.json)

<!-- page -->
## The measured groups determine four signed sums

A *branch* is a nonempty set of source indices. Agreement on it means that every source in it equals the corresponding reference value. A *rule* $\alpha$ is a nonempty family of branches in which no branch contains another. For a supported reference tuple $z$ and its target value $t$, let $E_\alpha(z)$ be the union of the branch agreement events. A comparison outcome that satisfies two branches still counts only once. The signed redundancy value $F_\alpha$ is the expectation, over the reference tuple, of
$$
\log\frac{P(E_\alpha(z),T=t)}{P(E_\alpha(z))P(T=t)}.
$$
The anchor's positive probability makes every factor positive. The order $\alpha\preceq\beta$ means that every branch of $\beta$ contains a branch of $\alpha$. The signed atoms $\pi_\alpha$ are the unique real values satisfying $F_\beta=\sum_{\alpha\preceq\beta}\pi_\alpha$ for every $\beta$. Recursion from the lowest rules is finite Möbius inversion. Let $p$ be the completed distribution and $q$ its image under replacement of each measured source by a chosen constant. Define $d_\alpha=\pi_\alpha(p)-\pi_\alpha(q)$ and $D=\sum_\alpha|d_\alpha|$.

For any full rule $\alpha$, keep only the **whole branches** lying entirely inside the measured indices. Denote this subfamily by $\rho(\alpha)$. It can be empty. For a nonempty measured rule $\beta$, its agreement event ignores every retained reading. Its old mean is its measured marginal mean. Its new event is certain, so its new signed mean is zero. Moreover $\alpha\preceq\beta$ holds exactly when $\rho(\alpha)$ is nonempty and $\rho(\alpha)\preceq\beta$. Thus the sum of $d_\alpha$ below each pure measured $\beta$ determines the sums within the groups $\rho(\alpha)=\gamma$. Finite inversion on the measured lattice gives
$$
\sum_{\rho(\alpha)=\gamma}d_\alpha=\lambda_\gamma ,
$$
where $\lambda_\gamma$ is the signed atom at measured rule $\gamma$. This argument applies to every nonempty measured rule, including rules with several branches.

At the full single-branch rule, the sum of all changes is the old joint mutual information minus $I(X;T)$. The chain rule gives $I(A;T\mid X)$. The measured group sums add to $I(A;T)$. Therefore the remaining, empty group has signed sum $I(A;T\mid X)-I(A;T)$. These identities follow from source-event agreement and reconstruction even when some signed atoms are negative. [MGW source](https://doi.org/10.1103/PhysRevE.103.032149) · [Classical reconstruction and order](https://doi.org/10.1098/rspa.2021.0110)

<!-- page -->
## The least movement is attained

Put $L=\sum_\gamma|\lambda_\gamma|$, with the sum over all rules on the measured sources. Applying the triangle inequality separately within every group, including the empty group, gives
$$
D\ \geq\ L+\big|I(A;T\mid X)-I(A;T)\big|.
$$
The last term can be positive. Cancellations within a group can make the inequality strict. In the room example with $X=T$, its right side is $0.496006$ nats, while $D$ is $1.133266$ nats.

**Attainment.** Give every retained index a constant label. This time remove the constant indices **inside each branch**, then remove duplicate branches and strict supersets. If a branch becomes empty, the original agreement event is certain, its signed value is zero and no embedded measured rule precedes the original rule. Otherwise the reduced rule is nonempty. It has exactly the same agreement event as the full rule. An embedded measured rule precedes the full rule exactly when it precedes this reduced rule. Consequently the marginal signed atoms, placed at their original measured rules with zero at every other position, reconstruct every full signed mean. Uniqueness of inversion proves this placement. After the measured sources are replaced too, all sources are constant and all signed atoms vanish. Therefore $D=L$.

For one measured source, its only signed atom is its mutual information with the target. The same attainment proof applies. The construction works for an arbitrary finite probability distribution and also for integer counts. On an observed table, give every original row the same retained label. No row needs to be divided. A fixed retained distribution, a constraint that it vary, a prespecified sensor or a restriction on its dependence can remove this minimizer.

**When does the marginal identify $D$?** If the measured tuple is constant, the replacement merely renames its fixed state. If $T$ is constant, every local signed log ratio is zero before and after replacement. In either case every completion has $D=0$.

Conversely suppose both the measured tuple and $T$ vary. If $I(A;T)>0$, assigning $X_1=T$ and making all other retained indices constant gives zero conditional mutual information and $D\ge L+I(A;T)>L$. If $I(A;T)=0$, the finite variables are independent. Pick one nontrivial binary indicator of the measured tuple and one of $T$. Set $X_1$ to their exclusive or, which equals one when the indicators differ. In the stratum $X_1=0$, the two equal-label pairs have positive mass and the two unequal pairs have zero mass. The indicators, hence the underlying variables, are conditionally dependent there. Thus $I(A;T\mid X)>0$ and $D>L$. Every assignment is deterministic on the original rows. This identifies exactly the marginals with a unique movement under the allowed completions.

<!-- page -->
## Which of the 18 signed atoms must drop?

For this three-source application write $A,B$ for the two motion bits and $X$ for the retained source. In the table below juxtaposition within a branch means “and” in the source agreement test. The vertical separator $\mid$ between branches means “or”. For example, $A\mid XB$ accepts agreement on $A$ alone or on both $X$ and $B$. A row in the table groups full-system atoms by the pure measured branches that remain.

| Measured atom | Full rules in its group | Signed sum of drops (nats) |
|---|---|---:|
| Shared | $X\mid A\mid B$, $A\mid B$ | 0.107273 |
| First only | $X\mid A$, $A\mid XB$, $A$ | 0.054196 |
| Second only | $X\mid B$, $XA\mid B$, $B$ | 0.059191 |
| Joint only | $X\mid AB$, $XA\mid XB\mid AB$, $XA\mid AB$, $XB\mid AB$, $AB$ | 0.027343 |
| No pure measured branch | $X$, $XA\mid XB$, $XA$, $XB$, $XAB$ | $I(AB;T\mid X)-I(AB;T)$ |

Here $AB$ inside an information function denotes the ordered pair $(A,B)$. The four marginal atoms are strictly positive, so $L=I((A,B);T)$ **on this table**. In a group of size $s$ with signed sum $\lambda>0$, at least one old-minus-new change is at least $\lambda/s$. When $\lambda<0$, at least one change is at most $\lambda/s$, a rise of at least $|\lambda|/s$. For the two shared rules, one drop exceeds $0.053636260852$ nats. Both fixed choices can miss. With constant $X$, the changes at $A\mid B$ and $X\mid A\mid B$ are $+0.107273$ and zero. With $X=T$, they are $-0.039259$ and $+0.146531$ nats. The same sum holds in both cases. The October recording study guaranteed a drop exceeding $0.01$ nat somewhere among 13 rules. [October occupancy study](https://github.com/sepahead/pid-rs/blob/287a2857269102eac6b17b0a7d752d7b2b67b4cd/audit/archive/retained-worktree-fragments-20261113/payload/shared-pending-v1/output/CONSTANT_CHANNEL_OCCUPANCY_SCREEN_2026_10_12.md.txt)

**An upper bound for one retained source.** In this paragraph $A$ again means the complete measured tuple. The October proof bounds $D$ by $H(A\mid X)+H(A\mid X,T)+2\max(J^+,J^-)$. The two $J$ terms are the mean informative and misinformative shared exclusions at the rule “$X$ agrees or all of $A$ agrees”. They satisfy $0\le J^+\le H(A)$ and $0\le J^-\le H(A\mid T)\le H(A)$. Since $H(A\mid X)\le H(A)$ and $H(A\mid X,T)\le H(A\mid T)$, we obtain
$$
D\le 4H(A)-I(A;T).
$$
The ceiling for this recording is below $1.711751$ nats. A maximum over all completions and possible gaps between attainable values remain undetermined. The earlier result allows exactly one original retained source, which can be vector-valued if registered as one source from the start. [Original component proof, sections 3–4](https://github.com/sepahead/pid-rs/blob/287a2857269102eac6b17b0a7d752d7b2b67b4cd/audit/archive/retained-worktree-fragments-20261113/payload/shared-pending-v1/output/SXPID_ALLOCATION_L1_BOUND_2026_10_12.md.txt)

<!-- page -->
## What do simpler quantities and other decompositions show?

Let $A,B$ be independent fair bits, let the retained source be constant and use the four equally weighted pairs. Two targets give the same measured entropy $H(A,B)=\log4$, the same joint information $I((A,B);T)=\log2$ and perfect count-table readout from the two bits.

* If $T$ is their exclusive or, the shared agreement event has probability $3/4$. Its intersection with the reference target has probability $1/4$. The signed shared mean is $\log(2/3)$. The two unique means are each $\log(3/2)$; the joint-only mean is $\log(4/3)$. Adding their absolute values gives $L=\log(9/2)$, or $1.504077$ nats.
* If $T=A$, the same event has probability $3/4$ and its intersection with the target has probability $1/2$. The shared mean is $\log(4/3)$. The first unique mean is $\log(3/2)$, the second is $-\log(4/3)$, and the joint-only mean is $\log(4/3)$. The result is $L=\log(32/9)$, or $1.268511$ nats.

In both cases the original target is fair and after replacing both bits with constants the best same-distribution prediction succeeds on one half of the rows. Thus these two Shannon summaries and this prediction loss leave different sharp minima possible. Other Shannon quantities distinguish the examples, such as the information shared by $A$ and $T$ alone. MGW already gives the exclusive-or signed allocation as a worked example. [MGW source, Fig. 3H](https://arxiv.org/pdf/2002.03356v5)

Williams and Beer's minimum-specific-information redundancy averages, over target values, the least information provided by a source. For exclusive or, each source by itself is independent of each target value. Both specific-information values and their minimum are zero. This assigns all $\log2$ nats to the joint-only term. The bivariate optimization of Bertschinger and colleagues gives the same allocation on this law. Its feasible distributions preserve the two single-source/target marginals, and the fully independent three-variable distribution lies in that set. Neither calculation supplies the MGW minimum over completions. [Williams and Beer, 2010](https://arxiv.org/abs/1004.2515v1) · [Bertschinger et al., 2014](https://doi.org/10.3390/e16042161)

For a second boundary, take eight unit rows with $A,B,T$ independent fair bits. The marginal has $I=L=0$. A constant retained source gives $D=0$; $X=A$ exclusive-or $T$ gives $I((A,B);T\mid X)=\log2$ and $D=2.315008$ nats. This uses a target-dependent completion to test identification. A predictor run before the target is known could not use it. [All six exact examples](RESULT.json)

<!-- page -->
## Data provenance, decisions and related mathematics

Adarsh Pal Singh and Sachin Chaudhari supplied the *Room Occupancy Estimation* dataset. UCI lists it as a time series and reports a roughly $6$ by $4.6$ metre room, sensor transmissions every 30 seconds and manual occupancy labels. The donor describes four days of controlled collection. The distributed file contains seven calendar dates. It has 1,462, 2,779, 1,064, 1,716 and 1,063 rows on 22–26 December 2017, then 997 and 1,048 on 10–11 January 2018. Its longest adjacent timestamp gap is 1,318,547 seconds, from 26 December 09:10:01 to 10 January 15:25:48. The analysis retains all 10,129 rows in supplied order and fits no time-series model. The original file is distributed under Creative Commons Attribution 4.0. [Dataset and field definitions](https://archive.ics.uci.edu/dataset/864/room+occupancy+estimation) · [Licence](https://creativecommons.org/licenses/by/4.0/)

A simple rule predicts presence when either detector is active and matches 9,378 recorded presence labels. Always predicting an empty room matches 8,228. A modal rule fitted separately to the four motion states matches 8,817 of the four-valued count labels. These are different targets and same-recording scores. The mathematical conclusion can rule out a proposed software tolerance on signed allocation for these recorded counts. Choosing hardware or predicting later occupancy also needs a defined loss, an actual retained reading, future availability, a time-respecting evaluation and failure costs.

**Earlier results and this calculation.** Lyu, Clark and Raviv's Corollary 1, Eqs. (8)–(9), already writes the shared two-member and first unique three-member decomposition for a subsystem of three sources. Pairwise order supplies analogous relations. Their Theorem 2 considers additional axioms including independent identity. The MGW construction uses directly computed finite events and permits negative signed atoms. Our argument proves the group sums from those events for all measured rules and applies them to the change from a specified recoding. The attained minimum and its identification conditions concern that recoding. Historical priority beyond the inspected sources is unassessed. [Primary preprint, p. 9](https://arxiv.org/pdf/2508.05530v2#page=9) · [Version of record](https://doi.org/10.1103/8rzp-w5z1)

Gutknecht's source-chain rule instead asks what is available after a context is known. It adjoins the known sources to each proposed collection, or averages under the conditional distributions. In this report, a pure marginal makes mixed branches disappear in their entirety. A constant extension removes fixed indices *within* branches. For example, the rule $A\mid XB$ has pure part $A$. When $X$ is constant the same rule reduces to $A\mid B$. The October proof already embeds the two active sources into a larger lattice with additional constants. [Gutknecht, v1, sections 3.1–3.3](https://arxiv.org/abs/2610.33743v1) · [October embedding proof](https://github.com/sepahead/pid-rs/blob/287a2857269102eac6b17b0a7d752d7b2b67b4cd/audit/archive/retained-worktree-fragments-20261113/payload/shared-pending-v1/output/SXPID_ALLOCATION_L1_BOUND_2026_10_12.md.txt)

<!-- page -->
## Rust implementation and computational cost

In the `pid_core::stable::categorical` module, the functions `discrete_sxpid2_averaged` and `discrete_sxpid3_averaged` compute empirical MGW mean atoms using the default library surface. Provide aligned integer source and target matrix rows, with the source group boundaries fixed. In this study each group has width one. The measured table has 16 occupied complete $(A,B,T)$ keys. Both UCI completions also have 16 occupied complete keys before recoding. The direct Rust calls accept expanded rows, perform binary64 arithmetic and return numerical means. The budgeted, cancellable variants provide operation and allocation limits. There is no stable library call for the unknown-source extremum. The mathematical result for an arbitrary finite number of sources extends beyond the Rust routine's two-to-four-source support. [Stable methods](../../../METHODS.md) · [Original Rust kernel](https://github.com/sepahead/pid-rs/blob/287a2857269102eac6b17b0a7d752d7b2b67b4cd/crates/pid-core/src/sxpid.rs) · [Engineering cost](../../../RUST_IMPLEMENTATION_AND_COST.md)

Let $N$ be the row count, $K$ the number of occupied keys, $h$ the total scalar width, $u$ the number of lattice nodes and $a$ the greatest number of branches in a node. At fixed width, Rust constructs the empirical table by sorting in $O(N\log(\max(2,N)))$ work. A direct event pass takes at most $O(uahK^2)$ coordinate comparisons, followed by lattice inversion. Averaged-only calls omit the pointwise output table but still process each occupied key. For the public Python replay, input validation and counting scan the entire CSV once. The replay stores times for checking gaps and the 16 counts, builds exact positive rational products, and enumerates the fixed small tables. Integer work and memory also depend on product bit lengths. A cancelled run yields no completed check. There is no training or resampling. On the recorded single-machine run, the complete Python arithmetic took 37.17 seconds in ordinary mode and 38.23 in optimized mode. Peak sampled process-group memory was 66,781,184 and 74,530,816 bytes, respectively, under a one-gibibyte limit. Both runs returned identical bytes. These are measurements of the finite checker. This study reports no Rust estimator or real-time latency measurement.

**Count check.** For a supported row of count $w$, let $U$ count its source event, $V$ its intersection with the row's target, and $T_c$ that target's count. The exact factor is $(NV/(U T_c))^w$. Multiplication over rows, then division by lower products, gives the exponential of $N$ times the signed mean atom. A unit product proves an exact zero. Sign uses comparison with one. A rational odd-power series with an explicit positive tail bound locates nonzero natural logarithms between consecutive multiples of $10^{-12}$ nat. All displayed endpoints round outward; the decimal labels in the tables and figure are shorter reading values.

Across all one- through four-row binary measured tables there are 494 frequency tables and 5,630 choices of a partition of the distinct row *indices* for the missing reading. Inverting each completed table checked the four groups, their complement and both inequalities with exact rational comparisons. Different partitions of repeated rows can induce the same count table. These finite checks and the handwritten proof are separate. The application has no population confidence interval, held-out validation or formal implementation correspondence. Model assistants developed the reported checks and reviewed the same public inputs; this supplies no independent human review. [Runnable source and evidence](EVIDENCE.md)

**Citation.** Sepehr Mahmoudian (2026), *What motion counts determine about information reallocation*. Cite the exact repository commit or release together with the method papers and dataset. [Software citation](../../../CITATION.cff)
