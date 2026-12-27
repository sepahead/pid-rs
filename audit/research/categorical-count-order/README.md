# How do 18 source rules compare on one count file?

**Sepehr Mahmoudian · 2026**

[Standalone report](../../../output/pdf/categorical-count-order.pdf) · [Exact evidence](EVIDENCE.md) · [Nine observed rows](finite/words/combined.json)

<!-- body -->

## What can one artificial table check?

A data reader can return the correct number of source rules while assigning the wrong meaning to one of them. Consider a robot with three categorical sensor readings and a categorical task outcome. One rule can require that two sensor readings match a query. Another can accept a match on either sensor. A change from “and” to “or” changes which observations contribute to shared information. An artificial count table lets us check the distinction before interpreting observations from a robot.

The defining construction is the finite categorical shared-exclusions measure of Makkeh, Gutknecht and Wibral. It asks which observations agree with a query on at least one allowed group of sources. A **branch** is one nonempty group of source positions. Every position in a branch must match. A **rule** accepts a row if at least one of its branches matches. We remove a branch if it contains a different branch of the same rule, since that larger branch adds no observations. A nonempty family satisfying this condition is an **antichain**. There are 18 such rules for three named sources. [Defining measure](https://doi.org/10.1103/PhysRevE.103.032149) · [Order and logical implication](https://doi.org/10.1098/rspa.2021.0110)

A **key** gives all three source states and the target state. An **occupied key** occurs at least once. A **query** specifies the key against which to compare each observation. A **count file** stores each occupied key once, with its positive integer multiplicity. In our example, every multiplicity is one. The target is observed in the same row as the three sources. Count units are observations.

Write $U_F$ for the number of observations accepted by rule $F$. Write $V_F$ for the number accepted by $F$ that also have the queried target value. Both counts depend on the table and query. We give one table with nine observations. Three queries recover all 324 ordered rule comparisons. Nine occupied keys and three target queries are the least possible under the measurement procedure specified below. All data here are artificial. [Count definition and complete reader](../categorical-counted-events/README.md)

<!-- page -->

## Read the three counts from nine rows

Hold the source query at three zeroes. Read the rows for one target at a time. In each group one row matches all three sources. The two remaining rows match a smaller group, then a subset of it. The circles label the source positions which match the fixed query.

![For three target values, nine unit rows give source 1 AND source 2 counts of 2, 1 and 1. Source 1 alone gives 3, 1 and 2.](figures/count-order-chains.svg)

<a href="https://raw.githubusercontent.com/sepahead/pid-rs/main/assets/figures/count-order-chains.png"><img src="../../../assets/zoom.svg" alt="Zoom in" width="100" height="28"></a>

For example, source 1 and source 2 both equal zero in rows 000 and 001 at target 1. Source 1 equals zero in all three rows at that target. At target 2, only row 000 matches source 1. The two resulting vectors are $(2,1,1)$ and $(3,1,2)$. Comparing each position gives the three true inequalities shown in the figure. The reverse comparison fails twice.

Each group forms a **chain** of source agreement patterns. This means that one pattern is a subset of the next. Once a rule accepts one pattern, it accepts every pattern above it. The count specifies exactly which final part of that chain the rule accepts. Each of the six proper, nonempty agreement patterns occurs in one of the three groups. The empty pattern is rejected by every rule and the full pattern is accepted by every rule. The three counts therefore determine the acceptance of every pattern. The drawing program checks the exact input file. The two displayed count triples alone cannot establish all 324 comparisons. [Original bytes](finite/words/combined.json) · [Source of the figure](figures/generate.py)

<!-- page -->

## Why these comparisons hold on every input

For a row and a query, the **agreement pattern** $P$ is the set of source positions that match. For rule $F$, let $E(F)$ be the set of agreement patterns it accepts. Thus $P$ belongs to $E(F)$ precisely when some branch of $F$ is a subset of $P$. Write $E(F)\subseteq E(G)$ when every pattern accepted by $F$ is also accepted by $G$. A **universal comparison** must hold at every occupied query of every admitted table.

If $E(F)\subseteq E(G)$, each row counted for $F$ is counted for $G$. Adding nonnegative multiplicities preserves the inequality. Restricting both events to the same target first also preserves it. This direction works even at a query that is absent from the table. Conversely, suppose a pattern $P$ is accepted by $F$ alone. It can be neither the empty nor the full pattern. Take a binary source alphabet, fix the zero source query and use one target value. Put one observation at the full-match key. Put a second at the key with zero exactly on $P$ and one elsewhere. The query is occupied. The two rules give counts two and one for both $U$ and $V$. This proves both reverse implications in

$$
 E(F)\subseteq E(G)
 \quad\Longleftrightarrow\quad U_F\le U_G\text{ universally}
 \quad\Longleftrightarrow\quad V_F\le V_G\text{ universally}.
$$

The two observations form an admissible canonical file. The original grammar requires three sources, a target, strictly sorted distinct keys, positive counts and one prescribed byte spelling. Its ceilings are 1,024 occupied keys, 4,194,304 file bytes and a total strictly below $2^{8192}$. A categorical state is a sequence of 1 to 64 tokens. Each token has 1 to 128 bytes drawn from uppercase and lowercase English letters, digits, period, underscore, colon and hyphen. These are 66 permitted byte values. The test uses single-character states and unit counts. The implication about *all* files allows different tables to witness different failed comparisons. [Complete input specification](../categorical-count-table-encoding/README.md) · [Byte reader](../categorical-whole-count-input/README.md)

The usual redundancy order is reversed here. Write $F\preceq G$ when every branch of $G$ contains a branch of $F$. Then $E(G)\subseteq E(F)$. In the stored matrix $Z$, row $i$ and column $j$ contain one when rule $j$ is below rule $i$. Hence that entry asserts $U_i\le U_j$, not its converse. For example, row 2 means “sources 1 and 2”, while row 0 means “source 1”. The entry at $(2,0)$ is one. The entry at $(0,2)$ is zero. Positions start at zero. [Original matrix and carrier](../finite-three-source-controls/lean/Contract.lean)

<!-- page -->

## Which earlier checks identify the same 18 rules?

A **mask** is the integer that represents a subset of sources. Use bits worth one, two and four for source positions 1, 2 and 3. Thus the single branch requiring positions 1 and 2 has mask 3. There is a second encoding for a *family* of branches. A branch of mask $m$, for $1\le m\le7$, contributes a bit worth $2^{m-1}$. Add the bits for the branches present.

These encodings differ. A single branch with mask 3 has family code 4. A rule allowing source 1 or source 2 has masks 1 and 2 and family code 3. A list can contain 18 distinct codes even if one of them is invalid. For example, replace the first code 1 by 0. The 18 codes remain distinct. The first now represents the empty family, which violates the definition.

The earlier formal study called W02 establishes two properties of its original formula. Exactly 18 of the 128 seven-bit family codes meet the validity test. Eighteen separately listed literal codes are pairwise distinct. To use those very literals as the rules, each literal must also satisfy the test. We checked every literal against the independently generated valid families and retained its position. Their ordered codes are

$$
 1,2,4,8,16,32,64,3,9,33,10,18,12,20,36,48,11,52.
$$

The complete count reader uses the same 18 positions. The earlier carrier on a set of three source indices uses finite sets of source subsets. Its 19 checked statements already cover valid-family membership, the position map, its injectivity and coverage, source-mask decoding, the reverse logical implication and its stored order matrix. Our source check reads the actual tables from both representations. It compares every matrix entry with the event definition and checks all six permutations of the three named sources. Thus it also detects the exchange of two source names in an otherwise unchanged list. The 129 true and 195 false entries agree. [Original W02 study](../three-source-w02/README.md) · [Original finite-set proofs](../finite-three-source-controls/lean/Candidate.lean) · [Exact comparison](finite/observed.json)

<!-- page -->

## Why three scalar measurements and nine rows are necessary

Each queried target supplies one ordered integer $V_F$. The decision procedure declares $E(F)\subseteq E(G)$ exactly when each count for $F$ is at most the corresponding count for $G$. All queries must use the same source vector, each queried target must be distinct, and each complete query key must be occupied. Positive integral row weights may be chosen freely.

**Three counts.** Take the eight rules which accept every doubleton (a two-position pattern) and the full pattern. Each can choose freely which of the three one-position patterns to accept. Inclusion between these rules is inclusion between those chosen sets. For each $i$ among the three singleton choices, let $L_i$ choose just $i$ and let $H_i$ choose the other two. The comparison from $L_i$ to $H_i$ fails. For $i\ne j$, the comparison from $L_i$ to $H_j$ holds. Suppose one scalar coordinate detected failures for both $i$ and $j$. Denoting its value by $s$, we would have

$$
 s(L_i)>s(H_i)\ge s(L_j)>s(H_j)\ge s(L_i).
$$

This is impossible in a total order. Three failed diagonal comparisons therefore need at least three scalar coordinates. This lower bound also applies to other totally ordered scalar values compared one coordinate at a time. An arbitrary decoder of a single integer follows a different procedure.

**Six further rows.** Choose a proper nonempty pattern $P$. One valid rule accepts $P$ and every superset of $P$. A second accepts only the strict supersets of $P$. Both accept the full pattern. Their answers differ at $P$ alone. If no observed source row has exactly pattern $P$, their count vectors coincide for every target. Six different proper patterns therefore require six different occupied rows. Each queried target also needs its own occupied full-match row. Adding those rows gives at least nine occupied keys, at least nine observations and at least seven different source vectors. The figure attains all three bounds. [Independent nine-row calculation](single-table/SINGLE-FILE-ORDER.md)

The exact byte minimum in this specific file format is 807. The required prefix has 87 bytes and the suffix has 82. A shortest row uses 70 bytes, with one single-character token per state and one decimal count digit. Nine rows require eight separating commas. Both supplied nine-row files attain $87+82+9\cdot70+8=807$ bytes. [Second canonical file](single-table/NINE-ROW.json)

<!-- page -->

## How the least size changes with the number of sources

Now allow any finite number $n\ge2$ of sources. Assume that each source alphabet contains at least two different states. Allow enough distinct target states for every query, and keep the fixed-source, occupied-target, componentwise measurement procedure. Here we give a mathematical result for finite tables. The serialized reader used in the examples has exactly three sources.

Let $w=\binom{n}{\lfloor n/2\rfloor}$, the number of subsets of $n$ positions of size $\lfloor n/2\rfloor$. The floor symbol means the greatest integer at most $n/2$. The least possible number of target queries is $w$. The least possible number of occupied keys and observations is $2^n-2+w$. The least number of distinct source vectors is $2^n-1$. All these minima hold together. If fewer than $w$ target values are available, this single-table comparison procedure cannot recover the full rule order.

For the **lower bounds**, take all $w$ patterns of the stated size. Accept all larger patterns and freely choose which of these $w$ patterns to accept. The resulting rules are distinct and their selected subsets form an inclusion order. In each rule the minimal accepted patterns form the required antichain. For every one of the $w$ choices, compare the rule selecting that choice alone with the rule selecting all the other choices. The same crossed inequalities as on the previous page require $w$ scalar coordinates. For every proper nonempty pattern, the two rules accepting its supersets or only its strict supersets differ on that pattern alone. There are $2^n-2$ required proper patterns. They need distinct source vectors. The $w$ full-match rows add one shared source vector and $w$ distinct keys.

For **attainment**, order the proper nonempty subsets by inclusion. The subsets of size $\lfloor n/2\rfloor$ are pairwise incomparable. Sperner's theorem states that no larger pairwise-incomparable set exists. Removing the full and empty subsets preserves that middle rank for $n\ge2$. Dilworth's theorem partitions the remaining subsets into $w$ chains. Give each chain its own target. Add one full-match row at that target, and one unit row for every pattern in its chain. Binary source states realize exactly those patterns. An increasing event accepts a terminal segment of each chain. Its count, minus the common full-match contribution of one, is the length of that segment. Segment lengths order the segments by inclusion. Testing all coordinates therefore determines the rule order. [Sperner, 1928, p. 544](https://doi.org/10.1007/BF01171114) · [Dilworth, 1950, Theorems 1.1–1.2](https://doi.org/10.2307/1969503)

An exact finite check tested all 27,896 ordered rule pairs for two, three and four sources. With four sources the 166 rules give 7,246 true and 20,310 false comparisons. Six target queries, 15 distinct source vectors and 20 occupied rows suffice. The four-source case uses a mathematical table outside the three-source wire format. [Finite results](general/RESULT.json)

The finite constructor splits chains when a new binary coordinate is added. This is a reflected orientation of the classical symmetric-chain construction for the divisors of a product of distinct primes. Identifying a divisor with its subset of primes gives the subset construction. [de Bruijn, van Ebbenhorst Tengbergen and Kruyswijk, 1951, Theorem 2](https://pure.tue.nl/ws/portalfiles/portal/4373475/597494.pdf)

The partial-order construction has classical precedents. The project result realizes these coordinates with actual occupied count queries and supplies matching input-size bounds for this protocol. Historical priority for the realization has not been adjudicated. [Dushnik and Miller, 1941](https://doi.org/10.2307/2371374) · [Earlier finite-source controls](../finite-three-source-controls/README.md)

<!-- page -->

## What can fail even when the signed information is correct?

A direct check of the eight possible source-agreement patterns is the simplest way to compare two given mathematical rules. It does not exercise a count-file reader, a target restriction or a serialized source order. Those are the reasons to use the nine-row file. Alternatively, make a separate two-row input for each of the six proper agreement patterns. The three shorter single-target files in this study each combine two patterns. They have 381 bytes each. The nine-row file combines all three and queries three target values in the same file.

The target restriction here matters. If we use the target-free count $U$ of the combined file at each query, it is the same at all three targets since the source query never changes. That substitution gets 60 of the 324 ordered comparisons wrong. In the three separate files each target is constant. For any occupied query there, total target mass is the whole sample and $V=U$. The ratio of the informative and misinformative factors is one. All 54 original cumulative signed products on these inputs equal one. Their logarithms give zero nats, a unit of information based on the natural logarithm. A check of those signed numbers alone cannot recover the event order. [Three input files and exact outputs](finite/observed.json)

Another calculation read the target labels as a, b and c in an independently built 807-byte file. It exercised 54 actual calls of the earlier count reader in Lean, a proof assistant, one per rule and target. It also checked all $3^6=729$ assignments of the six proper patterns to three labelled target groups with unit counts and the three occupied query rows. Exactly 12 assignments recover the entire order. There are two ways to pair the three singleton patterns with the three doubletons that contain them, and six ways to label the resulting three pairs. Each valid assignment is one of these two perfect matchings with one of the six labellings. Positive arbitrary weights, extra rows and different query protocols form separate cases. [Independent finite output and working command](single-table/README.md) · [Original 54 read checks](single-table/NineRows.lean)

For a sensor-data implementation, this table gives a fixed acceptance example before analysing observed signals. It can detect certain source swaps, incorrect event aggregation or accidental loss of target labels. It measures neither sensing accuracy nor the effect of acting on a signal. A task-loss or ablation experiment would need sampled outcomes, an action model and a comparison policy. An estimate of continuous shared exclusions would need a different model and estimator. No measured robot or neural observations enter this result.

<!-- page -->

## Why the signed values usually cross

Fix a source query. For this result, include every target label $t$ of positive observed mass and require that the full query key at each such target is occupied. This occupancy makes every joint count positive. For the probability calculation alone, positive joint counts for both compared rules at every target also suffice. An absent full key contributes zero weight to an empirical mean. Let $N$ be the total count, let $T_t$ be the count at target $t$, and write $p(t)=T_t/N$. The conditional target distribution for a rule $F$ is $q_F(t)=V_F(t)/U_F$. Its probabilities sum to one because the target labels separate all rows counted in $U_F$ into disjoint groups.

The paper-defined signed pointwise value in nats is $i_F(t)=\ln(q_F(t)/p(t))$. Here $\ln$ is the natural logarithm. Suppose $i_F(t)\le i_G(t)$ at every positive-mass target. The logarithm is increasing and $p(t)$ is common and positive. Hence $q_F(t)\le q_G(t)$ for all $t$. The two probability vectors both sum to one. Every inequality must therefore be an equality. If the two profiles differ, the signed differences must have opposite strict signs at two targets. Observing an occupied query at just one target is insufficient for this conclusion. Changing the source query with the target also removes the common normalization.

If $E(F)\subseteq E(G)$, then $U_F\le U_G$ and $V_F(t)\le V_G(t)$. Thus the informative term $\ln(N/U_F)$ and the misinformative term $\ln(T_t/V_F(t))$ are each at least the corresponding term for $G$. Their difference is the signed value. The subtraction need not preserve their common ordering.

**Three unit observations.** Use (000,a), (000,b) and (010,a). Let $F$ require all sources and $G$ require only source 1. Both query keys with source vector 000 are occupied. The source counts are 2 and 3. Their target-restricted counts are $(1,1)$ and $(2,1)$. The conditional target probabilities are $(1/2,1/2)$ and $(2/3,1/3)$. Therefore $i_F-i_G$ equals $\ln(3/4)$ at a and $\ln(3/2)$ at b. Add one unit observation at (010,b). The two different events now have identical signed values at both targets. These are checks of local cumulative terms. [Exact integer examples](signed/SIGNED.json)

**A different task.** To identify which rule produced a signed profile, two targets suffice. Keep source query 000. Put one observation at each full query key at a and b. At a also include one row for each mask 1 through 6, with respective multiplicities 1, 2, 4, 8, 16 and 32. For a rule $F$, let $A_F$ be its sum of accepted proper-pattern weights. Its conditional probability at b is $1/(2+A_F)$. The binary sums distinguish the 18 accepted-pattern sets. All 18 profiles differ. Each unequal pair has opposite signed differences at the two targets. Comparing signed coordinates componentwise therefore does not give their event inclusion.

This identification procedure needs eight occupied keys. The six proper patterns are indispensable by the pair of rules that differ on each one alone. The two occupied full query keys are additional. The example attains eight keys and uses 65 observations. The count of 65 gives an upper bound on the least total number of observations. [Eight-row table](signed/two-target/word.json) · [Exact profiles](signed/two-target/RESULT.json)

<!-- page -->

## Three rows separate every pair of distinct signed rules

Two different antichains have different acceptance sets. Indeed, the minimal accepted patterns recover the antichain uniquely. Take a proper nonempty agreement pattern $P$ on which the two rules differ. The empty pattern is rejected by both and the full pattern is accepted by both. Give each source two possible states. Fix a source vector $x$ and take a second vector $y$ agreeing with $x$ exactly at the positions in $P$.

Choose two different target labels a and b. Use one observation at each of $(x,\mathrm{a})$, $(x,\mathrm{b})$ and $(y,\mathrm{a})$. Both full query keys based on $x$ are occupied. One rule accepts $y$ and the other rejects it. The accepting rule therefore has target probabilities $(2/3,1/3)$. The rejecting rule has $(1/2,1/2)$. Subtract the accepting rule's signed value from the other. The differences are $\ln(3/4)$ at a and $\ln(3/2)$ at b. Changing which rule we list first reverses both signs together.

It follows that a pointwise signed inequality can hold for every admitted table and occupied query only when the two rules are identical. Identical rules give equality everywhere that the terms are defined. This statement assumes that the input alphabets can realize the separating pattern and both target states. It concerns the cumulative signed quantities of categorical shared exclusions before the node contributions are obtained by inversion.

The construction uses two source vectors, two target states, three occupied keys and three observations. They are the least possible to see both strict signs at occupied queries sharing a source vector. With only two occupied keys and two queried targets, both rows must be the two query keys. Every rule accepts both. One target cannot display two opposing signs. If only one source vector occurs, every rule accepts every row. Positive integral counts make the number of observations at least the number of distinct keys.

A finite check read six different 381-byte files, one for each possible separating pattern. It checked 216 positive four-count readings across the 18 rules and two targets. All 153 unordered pairs have a file where their signed differences cross. Removing any one of the six patterns leaves a specific pair indistinguishable on the others. [Complete pairwise results](signed/universal/RESULT.json)

**Decision example.** Use the two fixed forecasts $q_F=(1/2,1/2)$ and $q_G=(2/3,1/3)$, in target order a, b. Evaluate both on the same hypothetical population, with target probability $r$ of a, for $0\le r\le1$. Log loss for a forecast $q$ at observed target $t$ is $-\ln q(t)$. The expected loss of $G$ minus that of $F$ is

$$
 r\ln(3/4)+(1-r)\ln(3/2)=\ln(3/2)-r\ln 2 .
$$

Thus $F$ gives lower loss when $r<\ln(3/2)/\ln 2$, the losses agree at that threshold and $G$ gives lower loss above it. At $r=1/2$ the reduction is positive because $9>8$. At $r=2/3$ it is negative because $27<32$. The example separates the artificial rows supplying two forecasts from the chosen distribution for evaluating them. The target mixture is hypothetical. [Defining paper](https://doi.org/10.1103/PhysRevE.103.032149)

<!-- page -->

## Which parts passed a proof checker?

The Lean kernel checks that each supplied proof term has its stated mathematical type. With the standard Lean 4.34.1 distribution, the selected proof contains 16 named declarations. They use the original compiled complete-file and event-count definitions. The new small model reproduces exactly the two historical functions for the source-mask list and the order matrix. A separate finite program checks their text and values against the actual historical sources. [Complete selected proof](stock/OrderProof.lean) · [Named statements and axiom lists](stock/observed/compile-OrderAudit.txt)

The two universal declarations quantify over an arbitrary byte word, a table to which the original reader decodes it, and a query of positive weight. They require both indexed count readings to succeed and compare their selected integer components. The source count and the target-restricted count each characterize the same oriented matrix entry. Other declarations bind the named positions, seven mask bits, original literal codes, three-file counts and the one-table counts. A further declaration excludes any two maps into the natural numbers whose componentwise order yields this matrix. The general totally ordered scalar argument, sharp minimum row and byte counts, all-target signed result and theorem for arbitrary source number are written mathematical results.

For the 16 statements the complete types and proof bodies have 20,539 expression nodes in total. Each declaration has its own graph. The four permitted dependency outcomes obtained were as follows. Eleven declarations use three standard axioms. One uses the first and third, three use the first alone and one uses none. The first, `propext`, identifies logically equivalent propositions. The second, `Classical.choice`, chooses a witness from a nonempty type. The third, `Quot.sound`, identifies the quotient images of related representatives. [Machine-readable per-declaration records](stock/observed/scientific.json)

The native procedure compiled and separately invoked fresh stock replay on five named module roots. Fresh replay enters a new kernel environment at trust level zero and processes eligible declarations in the loaded environment, including eligible imports. It skips unsafe and partial declarations, admits declared axioms, and rechecks supplied theorem bodies. Another procedure reads each complete named expression in an imported environment reporting trust level 1025. It rejects unsafe or partial declarations in that specific transitive dependency closure and compares two axiom calculations. The 20 true model checks, six false model checks and one rejected unknown theorem name exercise different parts of the procedure. [Trust scope](stock/README.md) · [Stock replay source](https://github.com/leanprover/lean4/blob/5045d0056413266e57c625dcd7c365b10e377c52/src/Lean/Replay.lean)

Three candidate proof bodies failed before the fourth passed. A separate attempt to load both the historical finite-set model from Mathlib, Lean’s mathematical library, and the decoded-event model in one process exceeded the group memory limit of one gibibyte ($2^{30}$ bytes) before it completed the name check. Thus there is a checked stock result and a checked source-table comparison, with a separate open direct-import correspondence. These results do not give a complete refinement of a Rust implementation. [Original proof attempts and bounded import](EVIDENCE.md)

<!-- page -->

## Rust implementation and computational cost

The three-source file stores at most 1,024 distinct keys. In the worked table nine distinct keys store nine observations. Each source and target has categorical states, each represented by a sequence of tokens. One query scans rows, checks the target state and tests the source branches. Each branch contains at most three source positions. Each position can require comparing up to 64 tokens of up to 128 bytes each. The exact integers in an admitted file have at most 8,192 bits. Equality and addition costs therefore also depend on state size and the bit lengths of the counts.

For this table and 18 rules, three target queries give 54 integer joint counts. A direct scan uses at most $54\times9=486$ rule and row visits. Comparing the 18 resulting triples uses at most $324\times3=972$ scalar comparisons. The table has nine rows and the 54 returned integers fit in the set $\{1,2,3\}$. For an arbitrary file and a single query, storage comprises the decoded keys, their counts and the fixed collection of rule totals. Repeating the scan at every occupied query can require a number of row comparisons proportional to the square of the occupied support size. For $n$ sources the optimal constructed table must store $2^n-2+w$ rows, each with $n$ source states and a target. Its size grows exponentially in $n$. No fitting, signal preprocessing, independent-sample assumption, resampling or approximation enters the finite theorem.

The stable Rust module `pid_core::stable::categorical` exports `discrete_sxpid3` and `discrete_sxpid3_averaged`. Both are available in the default build and accept typed observations with three categorical sources. They calculate information in nats. They use a different interface from the complete byte reader. No public Rust function implements this matched three-query test as a dedicated report. The averaged Rust API (application programming interface) supports a resource budget and cancellation. This study supplies an offline mathematical and software test with exact integer counts. It reports no estimator deployment, processing latency for an online sensor or external data validation. [Rust implementation](../../../crates/pid-core/src/sxpid.rs) · [Cost reference](../../../RUST_IMPLEMENTATION_AND_COST.md)

The two Python modes returned the same exact 324-entry result. The one-second resource monitor measured 1.03 seconds for each small original run, including its monitoring interval. The two 16-proof runs took 151.19 and 173.43 seconds on a single Apple Silicon worker. Their maximum sampled process-group sizes were 1,049,100,288 and 1,048,985,600 bytes. The limit was one gibibyte, or $2^{30}$ bytes. In another run an extra Python process took the sampled group to 1,080,623,104 bytes and the monitor stopped it. The unchanged judge run directly used 1,048,461,312 sampled bytes and reproduced the result. The reproduction guide gives the direct command. A memory, pressure or time stop gives no proof credit. These figures measure verification on this host. [Native resource records](stock/observed/two-modes.json) · [Reproduction commands](EVIDENCE.md)

Cite Sepehr Mahmoudian (2026), *How do 18 source rules compare on one count file?* Include the exact repository commit or release. [Software citation](../../../CITATION.cff)
