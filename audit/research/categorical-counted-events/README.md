# Which observations belong to a shared source event?

**Sepehr Mahmoudian · 2026**

[Standalone paper](../../../output/pdf/categorical-counted-events.pdf) · [Study evidence](EVIDENCE.md) · [Original event definition](https://doi.org/10.1103/PhysRevE.103.032149)

<!-- body -->

## What does an event count measure?

Suppose each observation records three categorical source readings and a target label. A source reading can, for example, record a contact state in a robot. A target can record a task outcome. Two observations can agree on the first source, the second source, or both. If the rule accepts either match, a single observation that matches both sources counts once. This paper asks whether a precise mathematical reader of count files implements that rule, including the additional requirement that the target matches. All numerical examples here are artificial.

A **key** consists of the three source states and the target state in that order. A **state** is an ordered list of 1 to 64 text tokens. Each token uses 1 to 128 single-byte characters. Its alphabet contains uppercase and lowercase English letters, digits, the period, underscore, colon and hyphen. A **query key** specifies the four states against which to compare each observation. An **occupied key** appears in at least one observation. A **row** gives one such key and its positive integer **count**, the number of observations at that key. A **branch** names a nonempty subset of the three sources. Every source named in one branch must match. At least one branch must match for the **source event** to occur. An **event** here is a set of occupied keys that satisfy a stated condition. The **target event** selects keys whose target equals the query target. The **joint event** requires both events. [Categorical shared exclusions, Eqs. 5–8 and Appendix B](https://arxiv.org/abs/2002.03356v5) · [Complete count-file rules](../categorical-whole-count-input/README.md)

Write $N$ for the total number of observations, $U$ for the source event count, $T$ for the target event count and $V$ for the joint event count. The four numbers count observations. The reader admits 1 to 1,024 distinct rows in key order. Their total must be below $2^{8192}$ and the complete input can use at most 4,194,304 bytes. The counts have no logarithmic unit. A number of table rows can be smaller than its event count because one row can represent many observations. In this paper the file fixes an empirical distribution. There is no assumption of random sampling, independence, measured sensor accuracy or population calibration.

The finite categorical event and the separate informative and misinformative quantities come from Makkeh, Gutknecht and Wibral. The complete-word reader, integer comparison and the correspondence between its count calculation and a separately defined set sum are project work. These results do not address the continuous nearest-neighbour measures. [Source mapping](../../../claims/SX-CERTIFIED-AVERAGED-PID3-001/source-correspondence-v4.md) · [Original event obligation](../../../claims/SX-CERTIFIED-AVERAGED-PID3-001/obligations.md)

<!-- page -->

## A count that changes when one word changes

Use three occupied keys. In each key the positions mean first source, second source, third source and target. The counts at $(0,0,0,0)$, $(0,0,0,1)$ and $(0,1,0,0)$ are respectively 2, 5 and 7. All other keys have count zero. Query $(0,0,0,0)$. The total is 14. Nine observations have the query target, because the first and third rows contribute $2+7=9$.

![A fourteen-observation example with counts 2, 5 and 7. Requiring both source 1 and source 2 gives a source count of 7 and a joint count of 2. Allowing either source gives a source count of 14 and a joint count of 9. Both rules have a target count of 9.](figures/counted-event-example.svg)

<a href="https://raw.githubusercontent.com/sepahead/pid-rs/main/assets/figures/counted-event-example.png"><img src="../../../assets/zoom.svg" alt="Zoom in" width="100" height="28"></a>

If one branch requires both sources 1 and 2, the first two rows match. Thus $U=2+5=7$. Only the first also has the query target, so $V=2$. The complete result in the order $(N,U,T,V)$ is $(14,7,9,2)$. If two branches instead allow source 1 **or** source 2, all three rows match because their first source is zero. The result becomes $(14,14,9,9)$. Adding the two branch counts would incorrectly count the first seven observations twice.

Now query a target label absent from every row. Its target count and joint count are both zero. An absent *complete key* has a different effect. For instance, changing only the query's third source to an unobserved label still leaves all observations in the event “source 1 or source 2” and nine in its intersection with the target. This query has zero empirical weight. Both source and joint counts can still be positive. [Concrete model examples](stock/contract/EventFixtures.lean)

<!-- page -->

## From a source rule to a sum over the file

Write $x_j$ and $z_j$ for the states of source $j$ in an occupied row $x$ and query $z$, respectively. Write $x_t,z_t$ for their target states. Let $c_x$ be the positive count at row $x$. A mask $m$ lists the sources in one branch. Let $\alpha$ list the masks used for the source event. Define the following sets on the occupied keys.

$$
E_m(z)=\{x: x_j=z_j\text{ for each }j\in m\},\qquad
E_\alpha(z)=\bigcup_{m\in\alpha}E_m(z),\qquad
F(z)=\{x:x_t=z_t\}.
$$

Their exact counts are

$$
N=\sum_x c_x,\qquad U=\sum_{x\in E_\alpha(z)} c_x,\qquad
T=\sum_{x\in F(z)}c_x,\qquad V=\sum_{x\in E_\alpha(z)\cap F(z)}c_x.
$$

The implementation uses three binary digits to record source matches. Source 1 has value 1, source 2 value 2 and source 3 value 4. The sum of the values of the matching sources is an integer from 0 to 7. Use the same encoding for a mask. Intersecting their set bits and recovering the mask is equivalent to matching every required source. There are eight possible comparison patterns and seven nonempty masks. The equivalence also has a direct set proof: each required source contributes a different power of two, so intersecting with the mask keeps every one of its bits exactly when each required equality holds.

The program accepts a row if at least one mask passes the test. Intersecting this decision with target equality gives joint membership. For an empty table the sum is zero. For a table with a first row and a tail, add the first count if its row passes, then use the same calculation on the tail. Induction on the row list therefore gives the filtered sums above, including arbitrary positive multiplicities and overlapping branches. Even a repeated mask leaves the result unchanged.

For any occupied query $z$, every branch agrees with that query row itself. With at least one branch, $0<c_z\le V\le U\le N$, and $V\le T\le N$. The occupied query row contributes its own positive count to $V$. If the key is absent, $c_z=0$ and the weak inequality $c_z\le V$ becomes $0\le V$. The other inequalities follow from set inclusion. If all rows have the query target, $T=N$ and $V=U$. [Set and integer definitions](stock/contract/EventModel.lean)

<!-- page -->

## Why a correct signed number can hide an error

The *informative* local term equals $\ln(N/U)$. The *misinformative* local term equals $\ln(T/V)$. Their difference gives a signed local information. Here $\ln$ is the natural logarithm. The source paper uses base two and reports bits. This study uses nats, as specified by the count-file protocol. On an admitted table both logarithms are finite exactly when $V>0$. Indeed, $V>0$ implies $U,T,N>0$. If $V=0$, the second ratio is undefined. A positive query count and a nonempty source rule guarantee $V>0$. Only occupied keys enter the empirical average. A comparison can avoid floating-point rounding. Multiply the positive ratios over the occupied query keys, raising each ratio to its integer count. Call the resulting informative and misinformative products $Q^+$ and $Q^-$, respectively. The signed empirical mean is $\ln(Q^+/Q^-)/N$. [Defining paper](https://doi.org/10.1103/PhysRevE.103.032149) · [Exact original examples](../../../claims/SX-CERTIFIED-AVERAGED-PID3-001/failures/event-connective-and-target-mutations.md)

**An absent key with two finite logarithms.** In the table on page 2, query $(0,0,1,0)$ and require sources 1 and 2. The queried value of the third source never occurs. The counts are still $(14,7,9,2)$. Both ratios exist and equal $2$ and $9/2$. Their quotient is $4/9$, but the query has weight zero and contributes nothing to the empirical mean. If instead the query is $(0,1,0,1)$ and only source 2 must match, then $U=7$ and $T=5$ but $V=0$. Positive marginal counts alone do not suffice. [Exact six-query calculation](MISSING-QUERY.json) · [Arithmetic domain correction](DOMAIN-CORRECTION.md)

**Two rows with one target.** Use only $(0,0,0,0)$ and $(0,1,0,0)$ with count one at each. Allow source 1 or source 2. Both rows share source 1, so $U=T=V=N=2$ at each observed key. Both products are one. If an implementation instead requires *both* sources, at each observed key $U=V=1$ and $T=N=2$. Each product becomes $2\times2=4$. Their quotient is one in both calculations. A verification test that reads only the signed mean sees zero both times. Checking the two components detects the error. For a single branch that requires both sources, the intended and incorrect results above are reversed.

**Two rows with opposite targets.** Use only $(0,0,0,0)$ and $(0,0,0,1)$ with count one each. Require all three sources. Correct matching gives $U=N=2$ and $T=V=1$ at either observed key. Both products are again one. If the joint calculation ignores the target, it uses $V=2$. The misinformative product becomes $(1/2)^2=1/4$ and the informative product stays one. The resulting false signed mean is $\ln(4)/2=\ln 2$ nats. It is a substantive error in an implementation, even though every source match was correct.

The examples identify different uses of AND and OR in the paper. They do not challenge its defining event. A direct frequency table, with one column per test and an integer count per row, suffices to check the examples. Its limitation is that it covers only the rows actually supplied. [Original executable reference](stock/contract/reference.py)

<!-- page -->

## Which rules does the certificate use?

A **node** is one of the permitted branch families. The family is an **antichain** if no branch contains a different branch of that family. For example, “match source 1 or match both sources 1 and 2” has the same event as “match source 1”. Removing the second branch leaves the measured event unchanged. The project gives each node a stable key. Each two-digit number in the following table is a source mask in hexadecimal notation. Here the digits run only from 1 to 7. For example, `03` represents sources 1 and 2 together because $1+2=3$. A plus sign between masks means that either branch can match. It does not mean that their counts should be added.

| Number of branches | Keys, in certificate order |
|---|---|
| One | `01`, `02`, `03`, `04`, `05`, `06`, `07` |
| Two | `01+02`, `01+04`, `01+06`, `02+04`, `02+05`, `03+04`, `03+05`, `03+06`, `05+06` |
| Three | `01+02+04`, `03+05+06` |

Seven nonempty masks have $2^7-1=127$ nonempty subfamilies in total. A separate finite enumeration keeps exactly the 18 antichains above. The table and its original order match the reference certificate implementation. A node's zero-based position lies between 0 and 17. The caller must compare different interfaces by the named mask family. For example, the certificate puts mask `03` before `04`. A different enumeration can place the one-source mask `04` before the two-source mask `03`. [Original coordinate convention](../../../claims/SX-CERTIFIED-AVERAGED-PID3-001/conventions.md) · [Order and logic of decomposition](https://doi.org/10.1098/rspa.2021.0110)

A mathematical count call first reads a complete input. It then selects the node by its position. A successful result comprises the whole decoded table and the four exact counts. The complete-input inverse identifies the unique admitted table and its exact canonical spelling. The event calculation acts on that same table. These two facts together specify the result for every input word, every node position and every query. An invalid complete word or a position of 18 or more gives no result. An empty list of branches would give zero source and joint counts in the standalone sum. It is absent from the certificate's 18 permitted families. [Whole-file inverse](../categorical-whole-count-input/README.md) · [Count definitions](stock/contract/EventModel.lean)

On 26 November 2026 a separate study checked the named rules against the earlier order matrix. Three occupied queries in one nine-row input recover all 324 rule comparisons from the target-restricted counts. [Count-order study](../categorical-count-order/README.md) · [Count-order paper](../../../output/pdf/categorical-count-order.pdf)

A complete report has six groups of 18 coordinates. One group per component gives accumulated information at each node. Three more groups give the individual information contributions after inversion over the ordered nodes. The net component is the informative component minus the misinformative one. The four event counts in this paper supply inputs to the three accumulated quantities. Verifying an entire numerical output report also requires checking its products, inversion, logarithms, error intervals and wire format. [Six original numerical reports](../three-source-six-certificate-observations/README.md)

<!-- page -->

## Finite checks against the original reference

The independent count calculation replaces each small row by one copy per represented observation. For each source it makes the set of observation indices that match the query. It forms the intersections within the branches, then their union, and finally the intersection with the target set. The second calculation uses the three-bit comparison pattern and integer row counts. The two procedures share the query, categorical table and definitions. They use different representations for the comparisons and the count.

The finite check used 522 named cases with 520 distinct complete byte words. They include six earlier inputs, one- and two-row tables on a binary alphabet with different weights, unequal weights on three rows and states with several tokens. Each query-node comparison uses one key, occupied or explicitly chosen to be absent, and one of the 18 source rules. Across the campaign there were 37,206 such comparisons. The original reference and the separate calculation also agreed on 28,188 informative, misinformative and net products. These are product comparisons across the labelled cases, including the repeated words. The check read the identity and order of all 108 report positions. Its numerical comparison covered the three accumulated products per node. [Original finite comparison and examples](stock/contract/reference.py) · [Exact reproduced output](stock/contract/REFERENCE.json)

One test can use direct event counts to check whether an implementation silently sums overlapping sensor conditions. The 2, 5 and 7 example on page 2 gives the expected intermediate values, before a logarithm or averaging step can hide the fault. If the question instead is how often a particular category occurs, direct counting already gives the answer. Neither worked example tests a sensor, estimates uncertainty or establishes that a control policy improves.

<!-- page -->

## What the proof assistant checked

Lean is a proof assistant whose kernel checks a proof against its stated proposition. The standard Lean 4.34.1 compiler and its fresh module checker checked 21 named declarations in the new event proof. The word reader used here is the exact earlier mathematical reader of complete count files. The checker rebuilt eight original project modules, including the complete-file proof, and matched their compiled bytes. For each new declaration it recovered the actual type and proof body, including shared subexpressions, from the checked environment. [All 21 statements and proof bodies](stock/EventProof.lean) · [Named dependency record](stock/observed/EventAudit-compile.txt)

| Mathematical statement | What follows |
|---|---|
| Source match, union and target intersection | The three-bit algorithm selects exactly the keys specified by the source and target sets. |
| Integer sums and table equivalence | The four returned counts equal those of separately filtered rows on the decoded table. |
| Containment, presence and constants | Positive observed count gives the lower bound. An absent target and a constant target give the stated special cases. |
| Repeated branches and fixed registry | A duplicate branch preserves all four counts. The 18 listed nodes are distinct, nonempty and have pairwise incomparable masks. |
| Complete word and node | A successful pair of table and counts is equivalent to canonical admissibility, position lookup and the specified set sums. Invalid bytes or positions are refused. |

The stock axiom names in the [full record](stock/observed/EventAudit-compile.txt) have exact meanings. `propext` identifies logically equivalent propositions. `Quot.sound` identifies the images of related representatives in a quotient. `Classical.choice` selects an element of a nonempty type. Seven named proofs use the first principle alone, eight use the first two and six use all three. The scans found only these stock axioms. They found no unsafe or partial declaration in the scanned dependency paths. For 13 named module roots, the stock fresh checker loaded the root and its imports, then replayed their eligible declarations in a new kernel environment at trust level zero. It skips unsafe and partial declarations and accepts axioms as assumptions. A separate reader examined the 21 actual proof bodies and their dependencies in a loaded environment at trust level 1025. [Replay and dependency checks](stock/README.md)

The first proof payload failed its permitted syntax. The next two failed the original stock compiler on three proof steps and one proof step, respectively. The fourth passed the fixed complete procedure in two fresh directories. Both runs recorded the same 11,429 expression nodes across the 21 declarations. Six deliberately false native statements were refused. No human scientific review is recorded. [Actual selection and failure records](stock/history/selection.json) · [Two native returns](stock/observed/two-modes.json)

<!-- page -->

## Rust implementation and computational cost

The input table has $r$ occupied rows, up to 1,024. It stores three finite source states, one target state and one positive integer count per row. Its counts sum to $N$. The four event counts have units of observations. The mathematical checker operates directly on the row counts. It does not train a model, draw a new sample, perform an inversion or estimate a population parameter. No public Rust interface runs this stock-checked count-file decoder or theorem.

For one query and one registered node, the mathematical calculation visits the list a fixed number of times. Each source comparison tests up to three branches and up to three source states per branch. Equality of two states can inspect their tokens and bytes. Each count addition acts on integers with at most 8,192 bits for an admitted table. For all $r$ occupied queries at all 18 nodes, direct repetition can take a number of key comparisons proportional to $18r^2$. The input occupies memory for $r$ keys and counts. The mathematical definitions use lists, and the separate set-sum construction filters and maps the input. These statements do not give a compiled stack bound or a measured worst-case runtime.

The Rust module `pid_core::stable::categorical` exports the stable functions `discrete_sxpid3` and `discrete_sxpid3_averaged`. Both accept typed categorical observations with no optional feature. They provide information quantities in nats and use different input and output structures. The averaged Rust variant can use an explicit resource budget and a cancellation token. Comparing the actual returned values of that implementation for all admitted serialized tables would require another proof. [Rust source](../../../crates/pid-core/src/sxpid.rs) · [Rust cost reference](../../../RUST_IMPLEMENTATION_AND_COST.md)

The finite occurrence-index check expands the original small row counts into repeated observation indices. Large counts make this reference impractical, even if the encoded table fits readily in memory. The two fresh, single-worker proof and verification runs took 195.80 and 193.69 seconds. Their largest observed process-group sizes were 1,031,929,856 and 1,032,241,152 bytes under a one-gibibyte limit, equal to $2^{30}$ bytes. Each run checked 56 external command outcomes, including the actual original-source comparison. These are verification measurements on the pinned Apple Silicon host. They are separate from runtime for a sensor, a learner or a Rust estimator. [Original measurements](stock/observed/two-modes.json) · [Reproduction commands](stock/README.md)

Cite Sepehr Mahmoudian (2026), *Which observations belong to a shared source event?* Include the exact repository commit or release. [Software citation](../../../CITATION.cff)
