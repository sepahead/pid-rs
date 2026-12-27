# What a source match can identify

Sepehr Mahmoudian, 2026.

[Printable report](../../../output/pdf/categorical-agreement-and-test-size.pdf)

A separate study counts every false implication on two positive count tables. [Worked counterexample](noisy-parity/README.md) · [PDF](../../../output/pdf/categorical-agreement-noisy-parity.pdf)

<!-- body -->

What does a zero shared-information value tell us about a sensor? A sensor with three possible readings may respond differently in two states that both fail to match a reference. This report determines exactly which part of the sensor data the local values can detect. It also gives the smallest complete test of a related event-count calculation when the source coordinates must be independent in the supplied table. These are project derivations for finite categorical shared exclusions. Makkeh, Gutknecht and Wibral defined the information measure. Gutknecht, Wibral and Makkeh gave the logic of the source propositions. Historical priority of the two project statements is open. [Defining paper, version 5](https://arxiv.org/abs/2002.03356v5) · [Parthood and formal logic](https://arxiv.org/abs/2008.09535v2)

## Source observations, rules and counts

A **source** supplies one categorical reading. A **target** supplies the label under study. Use a specified joint probability distribution on finite sets, or use the exact relative counts of complete observations. Each occurrence then has equal weight. Independence between different observations is unnecessary for these identities. An inference about an unknown population needs a sampling model.

Write $S=(S_1,\ldots,S_n)$ for the source tuple, $n\ge1$, and $T$ for the target. Fix a reference source vector $x$. The **agreement set** $A$ contains each position $i$ at which $S_i=x_i$. A **branch** requires every position in one specified nonempty subset to match. A **rule** $F$ accepts a reading if any of its branches matches. Use one or more branches. Removing a branch that contains another keeps the event unchanged. Write $B_F$ for the event the rule accepts. Count a reading once even when two branches match it. [Source-event definition](https://doi.org/10.1103/PhysRevE.103.032149)

For a table with $N$ observations, let $U_F$ count the accepted observations, $T_t$ those with target $t$, and $V_F(t)$ those satisfying both requirements. An **occupied key** is a distinct source and target combination with positive count. At a positive target and positive joint event mass, the signed local shared information is $\ln[NV_F(t)/(U_F T_t)]$ nats. Natural logarithms give nats. The original paper uses base two for bits. This value concerns the rule itself, before the subtraction that assigns contributions to individual positions on the redundancy lattice. In the second result we compare integer counts directly.

<!-- page -->

## Which independence follows from zero?

**Proposition 1.** At a fixed source query, $A$ and $T$ are independent if and only if every rule and every positive target satisfy
$$
 \Pr(B_F,T=t)=\Pr(B_F)\Pr(T=t).
$$
It suffices to use each branch on its own. These equalities make sense at zero event mass. Every signed logarithm for every rule and positive target is finite exactly when the full source query occurs with each such target. The full-match branch requires this condition. Each rule accepts a full match, so it also suffices. In that domain the probability equalities are equivalent to zeros of the local information.

For the proof, a single branch on a set $J$ tests $J\subseteq A$. Start with all positions. Its match is already an exact agreement pattern. Then, in descending order of size, subtract the masses of all strict supersets of $J$ from the mass with $J\subseteq A$. This leaves the mass at $A=J$. Perform the same subtraction with target $t$ fixed. Each subtracted term has the factor $\Pr(T=t)$, so the remainder keeps it. Subtract all nonempty patterns from the respective totals to get the empty pattern. Conversely the accepted patterns form disjoint outcomes. Adding their factorizations gives the rule equation. This uses classical finite inclusion and exclusion. [Rota on inversion](https://doi.org/10.1007/BF00531932)

![Counts before and after testing coordinate equality at the reference 000.](figures/query-agreement.svg)

<a href="https://raw.githubusercontent.com/sepahead/pid-rs/main/assets/figures/query-agreement.png"><img src="../../../assets/zoom.svg" alt="Zoom in" width="100" height="28"></a>

The four observations above give 36 zero signed values, two targets at each of 18 rules. The whole source tuple still gives $\tfrac12\ln2$ nats of mutual information about the target. Half the observations identify their target. At the other half a fair binary choice remains. If distinct supported tuples always have distinct agreement sets, independence of the set does imply independence of the tuple. Binary sources with the query in each source alphabet meet this condition. A contingency table of the original labels detects what the equality test erased.

<!-- page -->

## Three independent binary inputs in one test

A different question concerns the test data for a reader of event counts. We want $B_F\subseteq B_G$ on **all possible agreement patterns** exactly when $V_F(t)\le V_G(t)$ at every queried target in the test table. One implication follows for any nonnegative counts. The converse is what the test must detect. Direct Boolean comparison gives the abstract order. A count table also exercises the processing of the supplied source and target labels.

The reference is $000$. Each source bit is nonconstant. Assume their **empirical joint distribution** is the product of its three marginals. The target can depend on the sources. All three target labels must occur at the reference. Here is a complete table. An entry gives the count for the indicated source and target. A zero means the joint key has no observation.

| Source | Matching positions | Target a | Target b | Target c |
|---|---|---:|---:|---:|
| 000 | 1, 2, 3 | 1 | 1 | 1 |
| 001 | 1, 2 | 3 | 0 | 0 |
| 010 | 1, 3 | 0 | 0 | 3 |
| 011 | 1 | 3 | 0 | 0 |
| 100 | 2, 3 | 0 | 1 | 0 |
| 101 | 2 | 0 | 1 | 0 |
| 110 | 3 | 0 | 0 | 1 |
| 111 | none | 1 | 0 | 0 |

The match probabilities are $3/4,1/2,1/2$. Each of the four source states beginning with zero has count three. Each other state has count one. The table has ten occupied joint keys and 16 observations. For target a, the proper patterns are $\{1\}\subset\{1,2\}$. Targets b and c give $\{2\}\subset\{2,3\}$ and $\{3\}\subset\{1,3\}$. Within each chain a rule accepts a final segment. Because counts are positive, the accepted weight strictly increases with that segment. The full query adds one to each rule at its target. No rule accepts the empty pattern. All 129 true ordered inclusions pass. All 195 false ones fail. A fair-input table needs 24 observations, as the next proof shows. [Exact integer inputs and calculation](check.py)

<!-- page -->

## A lower bound from the source rules

**Proposition 2.** Fix $n\ge2$ mutually independent, nonconstant empirical binary sources. Require all $k\ge1$ positive target labels to occur at one common source query. Write $w=\binom{n}{\lfloor n/2\rfloor}$, the number of subsets in a largest rank. Ranks group subsets of equal size. A complete comparison on one table is impossible if $k<w$. Otherwise the least number of occupied joint keys is $2^n+k-1$. The least total number of observations is
$$
\min\left\{\prod_{i=1}^n(a_i+1):\ 1\le a_i\le k,\ a_i\text{ integers},\
                    \prod_{i=1}^n a_i\ge k\right\}.
$$
A single table reaches both minima. If all sources must also be fair, the least total is $2^n k$.

First take a middle-rank subset $J$. Let $F_J$ require every match in $J$. Let $G_J$ accept any match outside $J$. Only the exact pattern $J$ separates $F_J$ from $G_J$ in this direction. At least one target must have $V_{F_J}>V_{G_J}$. For two different middle sets $J,L$, $F_J$ implies $G_L$, and $F_L$ implies $G_J$. One target cannot witness both strict comparisons, since they would give a strict cycle. Hence $k\ge w$. Mutual independence and nonzero probabilities for both states require all $2^n$ source vectors. The full-query vector needs a distinct key at each target. This gives $2^n-1+k$ keys.

For attainment, partition the subsets into $w$ chains under inclusion. Here is the construction. At zero coordinates use the single empty subset. On adjoining one coordinate to $n$ coordinates, a chain $D_j,\ldots,D_{n-j}$ of consecutive ranks yields one chain with those original sets followed by $D_{n-j}$ with the new coordinate. A second chain consists of the copies of $D_j,\ldots,D_{n-j-1}$ with the new coordinate, if that list is nonempty. The two chains cover exactly the originals and their copies. Their endpoint ranks sum to $n+1$. Thus every resulting chain passes through the middle rank once. At any fixed $n$, removing the empty and full patterns leaves the required proper patterns in chains. [Original chain construction](https://pure.tue.nl/ws/portalfiles/portal/4373475/597494.pdf)

Assign the proper patterns of each chain to its own target. Put a positive full-query count at every target and the empty pattern at any target. The final segments of a chain are nested and have strictly ordered weights when different. Thus the target counts distinguish every failed inclusion while preserving every true one. The rule count concerns an exact test on a chosen table. It does not assume that independently drawn observations attain the desired table.

<!-- page -->

## Why 16 observations are necessary

It remains to find the smallest set of source counts that supplies at least $k$ observations at the reference. Write the odds of matching source $i$ as $u_i:v_i$, where the two numbers are positive coprime integers. Let $D=\prod_i(u_i+v_i)$. Independence gives $2^n$ cell probabilities with common denominator $D$. Each numerator selects one integer from each pair and multiplies them.

These numerators have greatest common divisor one. For any prime, at least one number in each pair avoids it. Choosing these numbers gives a numerator that avoids the prime. All $N$ times the cell probabilities must be integers. Therefore the denominator of $N/D$, when reduced, divides the greatest common divisor of the numerators. It is one. Write $N=dD$. At the reference the count is $d\prod_i u_i\ge k$.

Put $a_1=du_1$, and put $a_i=u_i$ at the remaining coordinates. Then $a_1+1\le d(u_1+v_1)$, and $a_i+1\le u_i+v_i$ elsewhere. Hence $\prod_i(a_i+1)\le N$. Reducing any $a_i>k$ to $k$ leaves $\prod_i a_i\ge k$. This establishes the asserted finite lower bound.

Conversely choose minimizing integers and set the match odds to $a_i:1$. At total $\prod_i(a_i+1)$, all source counts are positive integers and the full-match count is at least $k$. Split these full matches among the $k$ targets. Assign the other counts to the chains as above, using exactly one target for every nonquery vector. This attains both bounds. With fair bits every source vector has count $N/2^n$. Hence $N\ge 2^nk$, and assigning $k$ copies per vector attains equality.

For $n=k=3$, at least one factor $a_i$ must be at least three or at least two factors must be at least two. The first case gives $N\ge4\cdot2\cdot2=16$. The second gives $N\ge3\cdot3\cdot2=18$ when all $a_i\le2$. The displayed table attains 16. Requiring fair inputs changes this answer to 24. A complete source vector independent of the target would instead give $V_F(t)=U_F T_t/N$ for every rule. Such a table supplies only one scalar ordering and cannot test all the incomparable rules. Here “independent inputs” refers to mutual independence among the different source coordinates, with no independence restriction on the target.

<!-- page -->

## Three experiments with different sampling assumptions

Start with the nine unit keys given by one common query at three targets and its six proper patterns in the chains on the worked table. Remove the all-mismatch key. Each original key now has weight one. Each target occurs three times. Keeping any strictly positive multiplicity on these same nine keys preserves the count comparisons, because a strict enlargement of a chain segment acquires positive mass. Keeping just the two empirical marginals need not preserve the test. Give each source vector at each of the three targets its original source count. The resulting 27 observations on 21 keys make the full source vector independent of the target. The two separate singleton rules for positions 1 and 2 now both have counts $(6,6,6)$. An exact comparison falsely accepts 60 ordered inclusions.

First, hold the nine source rows fixed. Independently for each row, with probability $e$ replace its target by a fresh draw from the three equally probable target labels. Let $a=1-2e/3$ be the chance of the original label, and $b=e/3$ the chance of either specified alternative. Success needs all three query labels and a chain at each target. The three query rows can permute in six ways. The six proper rows have the two chain matchings and six assignments of target labels to each matching. Group the accepted assignments by how many labels change. The probability is
$$
 (a^3+3ab^2+2b^3)(a^6+2a^3b^3+6a^2b^4+3b^6).
$$
For $z=1-e$, the coefficients of $3^9$ times this probability, in ascending powers of $z$, are $72,0,486,756,2673,2430,4833,5346,2187,900$. They are nonnegative and the quadratic coefficient is positive. Thus success decreases strictly with the replacement probability on $[0,1]$. At full replacement the probability is $72/3^9$.

Second, sample nine complete observations independently and uniformly from the original nine keys. Each key must appear once, so the success probability is $9!/9^9$. Third, sample nine times from all 24 combinations of three fair mutually independent source bits and an independent uniform three-label target. Nine observations permit only the three full query keys and one key at each of the six proper patterns. Any missing proper pattern leaves indistinguishable the rules accepting its supersets and its strict supersets. The three anchors must each occur and leave only unit multiplicities for the proper patterns. The two chain matchings times six label assignments give twelve successful multisets. Each has $9!$ distinct orders. Success has probability $12\cdot9!/24^9=35/21233664$. One specified successful multiset has probability $35/254803968$. If every cell has probability $p_s q_t$, replace the uniform mass of a sequence by $p_x^3(\prod_s p_s)(q_1q_2q_3)^3$, where this product over $s$ includes only the six proper patterns and $p_x$ is the full-match probability. Every successful sequence uses each target three times. This formula assumes iid draws of complete observations, exactly nine draws, a fixed query and binary sources. [Exact expansion and enumeration](sampling.py)

<!-- page -->

## Checks and scientific use

The synthetic example is a test of how software reads categorical inputs. Each input column, reference, weight and target is specified. No filtering, randomized fitting, resampling or held-out evaluation was used. One calculation enumerated all 14,400 possible marginal count triples for totals up through 16 before testing integrality and reference occupancy. A second enumerated 12,870 positive eight-cell compositions for totals 8 through 16. Those calculations used the same mathematics and machine. Only three ordered marginal triples were feasible at 16, the permutations of $(12,8,8)$. The second calculation also used the original three-source file reader on a ten-key word. Separate normal and optimized executions reproduced the fixtures. The general bound has a written proof. No new Lean theorem or independent human review is claimed here. [First calculation](check.py) · [Second calculation and encoded input](independent/)

Checking just one positive target in a three-class problem can fail. Two equally likely source vectors with target counts $(2,3,1)$ and $(2,1,3)$ both leave the probability of the first target at one third. They change the other two probabilities. With exactly two positive target labels, equality for one supplies the other by subtraction. Checking source coordinates separately can also miss dependence. For independent fair bits and a target equal to the exclusive-or of the first two, each singleton leaves the target fair. Requiring all bits to match $000$ determines target zero.

## Rust implementation and computational cost

The default Rust API $\texttt{pid\_core::stable::categorical::discrete\_sxpid3}$ takes four aligned categorical matrices. It calculates empirical information quantities in floating-point nats. The package here provides exact offline test code and the worked ten-key table. It adds no production optimizer or sampling-law estimator. No Rust runtime measurement is reported. [Rust categorical source](https://github.com/sepahead/pid-rs/blob/6a9f087be84bc21a89ff51e7da8e626e6883d73e/crates/pid-core/src/sxpid.rs) · [Implementation and cost](../../../RUST_IMPLEMENTATION_AND_COST.md)

For one fixed query and $H$ occupied keys, reading $n$ single-label coordinates needs at most order $nH$ equality tests. Store counts by agreement pattern and target in at most $k2^n$ integer cells. Subset sums can then be computed in order $nk2^n$ additions by accumulating one bit position at a time. Comparing all $h$ rule profiles needs at most order $kh^2$ count comparisons after the profiles are formed. Computing the general minimum by direct search over its finite box tests $k^n$ vectors and uses $n$ working integers per vector. Bit costs grow with the represented counts. The supplied script uses a direct finite enumeration for three sources and the stated totals. A failed check exits with an exception. Interruption leaves the inputs unchanged. No accuracy bound for a sampled population or continuous estimator follows.

Cite Sepehr Mahmoudian, *What a source match can identify* (2026). Include the exact repository commit or release. Cite the source authors for their measure and the project citation for the software. [MGW](https://doi.org/10.1103/PhysRevE.103.032149) · [Software citation](../../../CITATION.cff)
