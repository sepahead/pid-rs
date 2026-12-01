# Independent distributions that test source-event inclusion

**Sepehr Mahmoudian, 2026.** Cite this report with the exact repository commit or release. [Software citation](../../../CITATION.cff) · [Standalone PDF](../../../output/pdf/independent-categorical-order.pdf) · [Reproduce the study](REPRODUCE.md)

<!-- body -->

## Why use several distributions?

Suppose a program counts observations that match a rule. A test should detect a false claim that one rule always implies another. We ask how many different test distributions this needs when the sources and the target must all be independent. For three binary sources, **three distributions are necessary and sufficient**. Our three count files each contain 256 observations. Removing any one file gives 15 false inclusions. All inputs are synthetic.

A **categorical variable** takes values from a set of labels. A **source** is such an input variable. A **target** is the categorical variable recorded with the sources. A binary variable, or bit, has two possible values. A **query** specifies a value at every source and a target label. We keep the source query fixed. A **complete key** is one joint source–target value. Its count is its number of observations. The example gives each complete key a positive count. Such a table has **full support**.

An **agreement pattern** lists the source positions where an observation matches the query. A source **rule** accepts specified patterns. It is increasing: once a pattern is accepted, every pattern containing it is accepted. We use the rules that reject the empty pattern and accept the full pattern. They are unions of nonempty source intersections in finite categorical shared exclusions. The quantity compared in this report is the target-specific event count, before the logarithm and the decomposition into information atoms. [Defining categorical measure](https://doi.org/10.1103/PhysRevE.103.032149) · [Logical foundations](https://doi.org/10.1098/rspa.2021.0110)

Write $n$ for the number of sources, $S$ for their complete vector, $T$ for the target, $t$ for a target label and $B_F$ for the event that rule $F$ accepts. Write $M_F=\Pr(B_F)$ and $V_F(t)=\Pr(B_F,T=t)$. If these are empirical probabilities from a table of $N$ observations, then $NM_F$ and $NV_F(t)$ are the integer source-event and joint counts. A population distribution has a table of that size exactly when $N$ times each complete-key probability is an integer. Each observation contributes once, even if several branches of a rule match it. [Exact input and count definitions](../categorical-counted-events/README.md)

<!-- page -->

## Read one comparison at a fixed target

The source query is 000. Each of the three sources and the target has two states. All four variables are mutually independent within a table: the joint probability is the product of the four marginal probabilities. Different tables can have different source marginals. The target is fair, so both target values are equally probable.

![Inside each file the three sources and target are mutually independent. At source query 000 and target zero, the three files give the singleton source counts (112,64,16), (16,112,64) and (64,16,112). Each omitted file gives 15 false inclusions.](figures/product-source-counts.svg)

For example, the event that source 1 matches has counts $(112,16,64)$ across the files. The corresponding counts for source 3 are $(16,64,112)$. Table 1 rules out the claim that a match on source 1 implies a match on source 3. Without it, the two remaining comparisons, $16\le64$ and $64\le112$, give the wrong answer. Table 3 rules out the reverse claim. The shapes label the tested source positions; the integer counts supply the comparison.

**How to read the figure.** Each mark is the number of observations at target zero that match one specified source. A count of 112 means 112 of the 128 observations at that target in that file. Each row represents a separate distribution. The printed failure beside each omitted file is one of 15 false claims among the 324 ordered rule comparisons. [All 108 native count records](observed/stock-108.txt) · [Drawing source](figures/generate.py)

<!-- page -->

## Why two distributions cannot work

Say that the count tests **recover inclusion** if, for every two rules, the following equivalence holds:
$$
F\subseteq G \quad\Longleftrightarrow\quad
V_F(t)\le V_G(t)\quad\text{in every chosen table and at every queried target.}
$$
Here the rules on the left are sets of accepted patterns. The right compares numbers within each table. Use at least one target with positive probability per table. Under target independence $V_F(t)=M_F\Pr(T=t)$. Thus every positive target in one table gives the same scalar ordering by $M_F$, even with arbitrarily many labels. Multiplying all counts by one positive integer also preserves it.

Start with all three doubleton patterns, which have two matching positions, and the full pattern. Add any subset of the three singleton patterns, which have one matching position each. These eight increasing rules are ordered exactly as the eight subsets by inclusion. For $i=1,2,3$ let $A_i$ add only singleton $i$, and let $B_i$ add the other two singletons. Rule $A_i$ is not contained in $B_i$, but it is contained in every $B_j$ with $j\ne i$.

Each failed comparison $A_i\subseteq B_i$ requires a scalar $h$ with $h(A_i)>h(B_i)$. If the same scalar reversed both failed pairs at $i$ and $j$, the two true cross comparisons would give
$$
h(A_i)>h(B_i)\ge h(A_j)>h(B_j)\ge h(A_i).
$$
This is impossible. At least three distributions are needed. Ties are allowed; a tie cannot refute a false weak comparison. This argument also covers real probabilities outside the empirical examples. The classical *order dimension* is the least number of linear orders whose common comparisons give a partial order. Here the displayed six-rule argument permits tied scalar masses. [Dushnik and Miller, 1941](https://doi.org/10.2307/2371374)

A separate finite check orders the six labelled points and allows all ties. Six points have 4,683 different weak rankings. Of the 446 that obey the six true cross comparisons, 338 reverse none of the three diagonal pairs. Exactly 36 reverse each individual pair. None reverses two. The calculation therefore rejects every attempt to cover all three reversals with two scalar rankings. [Finite ranking record](observed/three-tables.json)

<!-- page -->

## Three positive count tables suffice

A **chain** is a collection of patterns in which any two are comparable by inclusion. Use the three chains below. The singleton $P$ and the doubleton $Q$ in each chain differ by one source. Together these chains contain all six nonempty proper patterns; a proper pattern omits at least one source. Match probabilities refer to source value zero.

| Table | $P$ | $Q$ | Source 1 | Source 2 | Source 3 |
|---:|:---:|:---:|---:|---:|---:|
| 1 | $\{1\}$ | $\{1,2\}$ | $7/8$ | $1/2$ | $1/8$ |
| 2 | $\{2\}$ | $\{2,3\}$ | $1/8$ | $7/8$ | $1/2$ |
| 3 | $\{3\}$ | $\{1,3\}$ | $1/2$ | $1/8$ | $7/8$ |

The bit in $P$ matches with probability $7/8$. The bit added in $Q$ is fair. The remaining bit mismatches with probability $7/8$. Independence gives probability $49/128$ for exactly pattern $P$ and $49/128$ for exactly pattern $Q$. The other six patterns together have probability $30/128$.

If $F$ is not contained in $G$, select a pattern that only $F$ accepts. On its chain each rule accepts a final segment, possibly empty. At least one chain pattern is accepted by $F$ alone. No chain pattern is accepted by $G$ alone. Both rules can accept the same pattern. Even if all other patterns favor $G$, the source-event advantage of $F$ is at least $(49-30)/128=19/128$. At either fair target its joint-probability advantage is at least $19/256$. Every true inclusion holds by addition of nonnegative masses. Thus all 18 rules and their 324 ordered pairs are tested correctly.

To obtain one word, give an observation weight seven for a match at the high-probability bit, one for a mismatch, and use the reverse weights for the low-probability bit. The free bit and target both have unit weight at each value. Multiply the four weights. Every one of the 16 complete keys has count 1, 7 or 49; the total is 256. On Table 1 the key with source 001 and target zero has count 49. Across all 195 false pairs, the smallest best single-target count advantage in the actual three files is 40. A second construction uses $9/10,1/2,1/10$ in the same roles and 400 observations per table. No minimum observation count is claimed. [First input](tables/chain-1.json) · [Second construction](independent/ordinary-product.json)

<!-- page -->

## The exact number for any finite source count

Suppose $n\ge2$ binary sources and a binary target have full support. Keep the source query fixed. Each separate distribution may have its own independent source marginals. The minimum number of such distributions is
$$
k=\binom{n}{\lfloor n/2\rfloor}.
$$
For example, this gives two distributions at two sources, three at three sources and six at four. If $n=1$, there is one admissible rule. Zero tests already recover its reflexive order if the empty test family is permitted.

**Lower bound.** Put $r=\lfloor n/2\rfloor$. There are $k$ distinct subsets of size $r$, none containing another. Accept all larger subsets and add any selection of these $k$ middle subsets. Applying the construction from page 3 to those $k$ positions gives $k$ failed diagonal comparisons. Each scalar event mass can reverse at most one. This argument needs only independence of the target from the full source vector. The sources themselves may be dependent for this lower bound.

**Chains for the construction.** The classical symmetric-chain decomposition partitions the Boolean subset lattice into $k$ chains. A symmetric chain contains consecutive sizes $a$ through $b$ with $a+b=n$. Start with the single empty set at $n=0$. Add a new position $x$ to an $n$-position universe. From each old chain $A_a,\ldots,A_b$, form a chain of all those sets followed by $A_b\cup\{x\}$. If $a<b$, form a second chain $A_a\cup\{x\},\ldots,A_{b-1}\cup\{x\}$. The two lists partition the old chain and its new copies. The endpoint sizes sum to $n+1$ in each list. Induction gives a symmetric partition for every $n$. Each chain contains exactly one set of middle size $r$, so there are $k$ chains. Insert any missing subsets to extend each to a maximal chain. In its coordinate ordering every assigned pattern is an initial segment. The extended chains can overlap. This is the squarefree case of the classical divisor construction. [Sperner, 1928](https://doi.org/10.1007/BF01171114) · [Dilworth, 1950, Theorems 1.1 and 1.2](https://doi.org/10.2307/1969503) · [de Bruijn, van Ebbenhorst Tengbergen and Kruyswijk, 1951, Theorem 2, p. 192](https://pure.tue.nl/ws/portalfiles/portal/4373475/597494.pdf)

The chain theorem gives a partition of abstract patterns. To finish the upper bound we must realize the needed scalar order with a positive product distribution on each chain. The next two constructions do this with different source probabilities. Their integer sizes differ. Neither changes the lower bound.

<!-- page -->

## First construction using ordered integer weights

In a maximal chain's coordinate order, give position $i$ match-to-mismatch odds
$$
o_i=2^{\,2^{n-i}},\qquad 1\le i\le n.
$$
Odds $o$ give probabilities $o/(1+o)$ for a match and $1/(1+o)$ for a mismatch. Choose the bits independently. Let $b(Q)$ be the binary integer whose digits record membership in pattern $Q$, with the first coordinate as the most significant digit. The unnormalized weight of $Q$ is the product of the odds of its matching coordinates. This product is $2^{b(Q)}$. The sum of all pattern weights is $Z=2^{2^n}-1$.

Take a false inclusion $F\not\subseteq G$ and a separating pattern $P$ accepted by $F$ alone. Work in the order of its assigned chain. The positions of $P$ form an initial segment. Any pattern $R$ that favors $G$ over $F$ is incomparable with $P$. If $P\subseteq R$, then $F$ accepts $R$. If $R\subseteq P$, then $G$ accepts $P$. Both cases contradict the choice of the two patterns.

Therefore $R$ misses a coordinate of the initial segment $P$. Its first digit differing from $P$ is zero where $P$ has one. Hence $b(R)<b(P)$. The combined weight of all such opposing patterns is at most
$$
\sum_{m=0}^{b(P)-1} 2^m=2^{b(P)}-1.
$$
The weight of $P$ alone exceeds this total. Consequently $M_F-M_G\ge1/Z$ for this distribution. Choose an independent fair binary target and copy every positive pattern weight to each of its two target cells. The resulting table has $2Z$ observations. It rejects the false inclusion at both targets. The $k$ distributions reject every false inclusion because their assigned chains cover every possible separating pattern.

For example, for two sources with the first position most significant, the four weights at bit strings $00,01,10,11$ are $1,2,4,8$. A 1 here denotes a match. The prefix $10$ has weight four, more than the sum of all lower weights, which is three. Adding the independent fair target gives 30 observations. [Finite reproduction](general/check.py)

<!-- page -->

## Second construction using a probability bound

For the same ordered positions, choose independent match probabilities
$$
p_i=2^{-2^{i-1}},\qquad 1\le i\le n.
$$
These start at $1/2,1/4,1/16$. They decrease rapidly but never vanish. Again choose an independent fair target.

Take a separating initial segment $P$ of length $j$, where $1\le j<n$. Every pattern matching all the first $j$ positions is accepted by $F$. Independence gives a lower bound for its mass,
$$
M_F\ \ge\ \prod_{i=1}^{j}p_i
     =2^{-(2^j-1)}=2p_{j+1}.
$$
Rule $G$ rejects $P$. Since it is increasing, it also rejects every subset of $P$. A pattern accepted by $G$ must match at least one later coordinate. The union bound gives $M_G\le\sum_{i=j+1}^{n}p_i$. Set $x=p_{j+1}\le1/4$. Repeated squaring gives
$$
\sum_{i=j+1}^{n}p_i\le x+x^2+x^4+\cdots
 \le \frac{x}{1-x}<2x.
$$
Thus $M_F>M_G$. The fair target preserves the strict inequality in each target count. The product of the source denominators is $2^{2^n-1}$. A counted realization with equally many copies at both targets therefore has $2^{2^n}$ observations. With the lower bound, both constructions prove the same sharp minimum $k$.

The numbers below concern the two general constructions. Each distribution has $2^{n+1}$ occupied complete keys. The observations in each column refer to one table.

| Sources | Tables | Rules | True / false pairs | First construction | Second construction |
|---:|---:|---:|:---:|---:|---:|
| 2 | 2 | 4 | 9 / 7 | 30 | 16 |
| 3 | 3 | 18 | 129 / 195 | 510 | 256 |
| 4 | 6 | 166 | 7,246 / 20,310 | 131,070 | 65,536 |

Both calculations returned every logical answer on these 27,896 distinct ordered pairs. Deleting any one of the selected tables lost a needed refusal. The 256-observation example on page 4 uses different probabilities from the second general construction at three sources. [Complete finite returns](observed/two-general-constructions.json) · [Separately written proof](independent/GENERAL-N-FIRST.md)

<!-- page -->

## Verification and interpretation

A canonical count file has one permitted, ordered byte spelling for each table. The three inputs went through its encoder and decoder, a second reader that validates the row types, and the stock Lean 4.34.1 executable. Lean is a proof assistant. Here it **evaluated** the original decoded-count function on the worked inputs. For each rule, table and target it returned four integers: the total, source-event count, target count and intersection count. All 108 actual calls agreed with direct integer sums. A missing final line feed caused the original function to refuse the input. An earlier caller failed to parse a range expression before it evaluated any count. The preserved correction changed that expression to `List.range 18`. These are finite execution results. The two general proofs are written mathematics. [Native caller](native/ReadProducts.lean) · [Original and corrected dispositions](historical/NATIVE-RETURNS.json)

The separate finite judge refused a duplicated table, a source–target correlation introduced while preserving the marginals, a change to the fixed count budget and a false reported native count. The count-budget control still describes a valid positive distribution; it lies outside the selected 256-observation fixture. The two Python modes gave identical exact outputs. A separate model-assisted reader derived the 400-observation construction and the second general proof before receiving the first general construction. The event definitions and earlier Boolean chain results were shared. [Executable checks](REPRODUCE.md)

At every supported query in all three worked tables the signed local cumulative shared information is zero. Under independence its defining ratio is $V_F(t)/(M_F\Pr(T=t))=1$, whose natural logarithm is zero. This correctly reports no target information. Substituting that signed value for the raw counts would hide all 195 false order comparisons. Likewise, changing only the target distribution while keeping all independent source marginals fixed cannot create a new scalar ordering. Varying the source query, allowing dependent targets or collecting random rather than designed counts changes the question.

The project contribution is a product-distribution realization and a sharp count of required test distributions under this measurement protocol. The abstract chain result is classical. The direct comparator evaluates inclusion on the accepted pattern sets. Passing the constructed count checks supplies a regression test against that simpler reference. It gives no assurance about all other inputs, a sensor deployment, or a hidden source of label errors. Historical priority and external human scientific review have not been established.

<!-- page -->

## Rust implementation and computational cost

The estimand is the joint probability of a finite source event and one target label in a known categorical distribution. The default Rust interface `pid_core::stable::categorical::discrete_sxpid3` and its averaged and budgeted forms compute the empirical decomposition of Makkeh, Gutknecht and Wibral. The direct interface takes four equal-row categorical arrays, one per source and a target. No experimental feature is required. This study adds no Rust estimator or public Rust function to design test distributions. It uses a byte encoder and decoder, the existing decoded-count model and standard-library integer arithmetic. The three-source byte reader receives three-source inputs only. [Rust source](../../../crates/pid-core/src/sxpid.rs) · [Method catalog](../../../METHODS.md)

The simple example has three tables, four binary variables, 16 occupied complete keys and 256 observations per table. A file stores each distinct key once with its positive integer count. No fit, preprocessing, training, held-out sample or resampling occurs. The table counts are known exactly and sorted into canonical key order. The new native source reads the three 1,308-byte words. A Python check confirms that the words can be re-encoded to the same bytes.

For $R$ rules, $k$ tables and $n$ binary sources, direct summation takes at most $kR2^n$ pattern-membership tests when the truth tables are available. Pairwise inference then takes at most $kR^2$ scalar comparisons. Storing the measured masses requires $kR$ integer fields, separate from the inputs and any stored truth tables. The cost of large-integer operations increases with their bit length. Both general constructions can require a total count that grows doubly exponentially with $n$. Their mathematical bounds are separate from the input byte caps of the three-source reader. They give no near-optimal total, confidence interval, tolerance to miscounts or real-time guarantee.

On an Apple Silicon host, the stock count reader took 0.19 seconds to return all 108 records in the selected run. The direct three-table check took about 0.045 seconds per Python mode. These timings measure the stated computations rather than a Rust estimator. The serial process-group limit was one gibibyte ($2^{30}$ bytes), with a 600-mebibyte ($600\times2^{20}$ bytes) option for Lean. Subsecond runs did not provide a reliable peak-memory estimate from the group sampler. A failed resource or input check gives no result for that input.

**Citation.** Sepehr Mahmoudian (2026), *Independent distributions that test source-event inclusion*. Include the exact repository commit or release. [Software citation](../../../CITATION.cff) · [Reproduction commands and evidence](REPRODUCE.md)
