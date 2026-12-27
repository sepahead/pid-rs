[Previous · From three inputs to 108 values](counts.md) · [Guide](../MATHEMATICAL_RESULTS_GUIDE_CURRENT.md) · [PDF pp. 38–45](../output/pdf/mathematical-results-guide-current.pdf) · [Next · What changes if the recording changes?](measurement.md)

# Which rows enter the calculation?

Follow one input file through decoding. Find false implications by changing an outcome label.

[Definitions and a worked example](start.md)

---

## From four observations to one information value

One observation records three source labels and one target label together. Write the target after the semicolon. Suppose four observations are (0,0,0;0), (0,0,0;0), (1,0,0;0) and (1,1,0;1). A **joint key** is a distinct tuple of all four labels. The three keys have **multiplicities** 2, 1 and 1. These counts give empirical probabilities 2/4, 1/4 and 1/4. Repeating a measurement increases its key's count.

In the categorical method of Makkeh, Gutknecht and Wibral, each rule lists one or more nonempty source sets. None contains another. The **matching event** $`A`$ occurs if all labels in at least one set match the query. At an observed outcome with target label $`t`$, local redundancy is $`\ln[P(T=t\mid A)/P(T=t)]`$. Redundancy is its probability-weighted mean. [Defining categorical paper](https://doi.org/10.1103/PhysRevE.103.032149)

Use the first observation as the query. Select the rule “source one has the query value”. Two of all four observations match. Of the three observations with target zero, two match. The informative component is the surprise of the match, $`-\ln(2/4)=\ln 2`$ nats. The misinformative component is its surprise conditional on that target, $`-\ln(2/3)=\ln(3/2)`$ nats. Subtracting gives the signed local redundancy $`\ln(4/3)`$ nats at this query. To get a mean, calculate the local value at each key and weight it by that key's share of observations. [Defining components in the categorical paper](https://arxiv.org/abs/2002.03356v5)

The three-source certificate reports 18 rules. At each rule it gives a cumulative value and an atom. The cumulative includes the atom at that rule and the atoms at all strictly lower rules. Subtract the strictly lower atoms to obtain the atom at the chosen rule. For each of these two quantities it reports informative, misinformative and signed values. One **output coordinate** therefore identifies a rule, quantity and component. These choices give 108 coordinates for the entire counted table. A physical sensor coordinate, such as the vertical force component, is an input measurement. [Six complete certificate examples](../audit/research/three-source-six-certificate-observations/README.md)

---

## When two complete count files represent the same counts

The table has three source states and one target state at each occupied key. Give each key its positive integer count. Assign zero to every absent key. The **suffix** is the sequence of bytes after the table. A state reader consumes one bracketed list of one to 64 quoted tokens and leaves the suffix intact. The shortest state uses five bytes. The longest uses 8,385 bytes. [State proof and examples](../audit/research/categorical-state-arrays/README.md) · [State report](../output/pdf/categorical-state-arrays.pdf)

Let $`E(T)`$ be the canonical bytes for an admitted table $`T`$. The prefix reader returns $`T`$ and suffix $`s`$ exactly when its input is $`E(T)`$ followed by $`s`$. Here $`s`$ can be any sequence of bytes. The complete-file reader also requires an empty suffix. The table must obey the byte, count and ordering limits in the section on reconstructing integer counts. Two such files are equal exactly when their integer counts agree at every key. [Whole-input proof](../audit/research/categorical-whole-count-input/README.md) · [Illustrated report](../output/pdf/categorical-whole-count-input.pdf)

![Byte lengths in the shortest complete input. Using counts one and nine at its only key gives the same empirical law and different file bytes.](../assets/figures/count-input-boundaries.png)

[![Zoom in](../assets/zoom.svg)](https://raw.githubusercontent.com/sepahead/pid-rs/main/assets/figures/count-input-boundaries.png) Byte lengths in the shortest complete input. Using counts one and nine at its only key gives the same empirical law and different file bytes. [Original figure](../audit/research/categorical-whole-count-input/figures/count-input-boundaries.svg)

For one row with count one and four one-character tokens, the row needs 70 bytes. The complete file needs $`86+1+70+1+81=239`$ bytes. Changing the digit to nine leaves the empirical probability at one and changes the file. This matters when two programs need the original number of observations.

Stock Lean 4.34.1 checked nine state-array statements and, in a separate field, 28 complete-input statements. The original Python file reader accepted 14 examples and rejected 43. They include files at four mebibytes and one byte above. The Rust categorical estimator takes observations. A separate proof gives the first row count that can reach four mebibytes. It is 117 if counts may vary and 125 if all counts equal one. With 116 rows the sharp maximum is 4,182,540 bytes. The 28 Lean statements do not prove these new extrema. [Capacity proof and original file checks](../audit/research/categorical-whole-count-input/row-capacity/MINIMUM-OCCUPIED-ROWS.md)

The output certificate and universal agreement with an executable reader require further proof. [Formal scope and costs](../audit/research/categorical-whole-count-input/EVIDENCE.md)

---

## Which observations enter a shared source event?

Take a finite table with three categorical sources, one target and a positive integer count for each occupied four-state key. A **query** specifies all four states. A **branch** lists source positions that must all match the query. A row belongs to the **source event** if it matches at least one branch. Count a matching row once, with its stored weight. Let $`N`$ be the total weight, $`U`$ the source-event weight, $`T`$ the weight with the query target and $`V`$ the weight in both events. [Count definitions and proof](../audit/research/categorical-counted-events/README.md)

![Three rows with counts 2, 5 and 7. Requiring matches in both source positions gives source and joint counts 7 and 2. Allowing either position gives counts 14 and 9.](../assets/figures/counted-event-example.png)

[![Zoom in](../assets/zoom.svg)](https://raw.githubusercontent.com/sepahead/pid-rs/main/assets/figures/counted-event-example.png) Three rows with counts 2, 5 and 7. Requiring matches in both source positions gives source and joint counts 7 and 2. Allowing either position gives counts 14 and 9. [Original figure](../audit/research/categorical-counted-events/figures/counted-event-example.svg)

Give the keys $`(0,0,0,0)`$, $`(0,0,0,1)`$ and $`(0,1,0,0)`$ counts 2, 5 and 7. Query the first key. Requiring both of the first two sources selects the first two rows. Only the first also matches the target. Thus $`(N,U,T,V)=(14,7,9,2)`$. Allowing either source selects all three rows and gives $`(14,14,9,9)`$.

The local informative term is $`\ln(N/U)`$ and the misinformative term is $`\ln(T/V)`$ in nats. Both are finite exactly when $`V>0`$. The joint count is at most the source count and at most the target count. Both counts are at most $`N`$. Change the query to $`(0,0,1,0)`$ and require both sources 1 and 2 to match. The target stays zero. The logarithm arguments remain 2 and $`9/2`$. For the rule that accepts either match, both arguments are 1. This full key has weight zero. The empirical mean weights each occupied full key by its count divided by $`N`$. [Absent-query cases](../audit/research/categorical-counted-events/MISSING-QUERY.json)

For every table accepted by the specified mathematical reader and every one of its 18 registered source rules, the four computed totals equal these weighted event counts. The 21 checked statements use the decoder’s returned table. The earlier 22 statements apply to general labeled indices with natural weights. [Exact checks and limits](../audit/research/categorical-counted-events/EVIDENCE.md) · [Illustrated study](../output/pdf/categorical-counted-events.pdf)

---

## When do three target counts recover a rule comparison?

For three named categorical sources, a **rule** accepts a row if it matches the query on every position of at least one branch. Each of the 18 rules is written without redundant branches. A more permissive rule accepts every pattern accepted by a more restrictive rule. The source count and the source-and-target count of the restrictive rule are then at most the corresponding counts of the permissive rule. The converse holds when the inequality must hold for all admitted tables and occupied queries. [Rule definitions, proof and its order convention](../audit/research/categorical-count-order/README.md)

![The three target counts for a match on both sources 1 and 2 are 2, 1 and 1. For source 1 alone they are 3, 1 and 2. All six proper, nonempty patterns of agreement on the three source positions occur in this table.](../assets/figures/count-order-chains.png)

[![Zoom in](../assets/zoom.svg)](https://raw.githubusercontent.com/sepahead/pid-rs/main/assets/figures/count-order-chains.png) The three target counts for a match on both sources 1 and 2 are 2, 1 and 1. For source 1 alone they are 3, 1 and 2. All six proper, nonempty patterns of agreement on the three source positions occur in this table. [Original figure](../audit/research/categorical-count-order/figures/count-order-chains.svg)

One artificial table tests all 324 ordered comparisons. Keep the same source query at each of three distinct targets. At each target the corresponding full query key occurs in the table. For each rule, read its three joint counts and compare them coordinate by coordinate. The figure compares two of the 18 rules. Requiring both sources 1 and 2 gives counts $`(2,1,1)`$. Requiring source 1 alone gives $`(3,1,2)`$.

Under this measurement procedure, three target queries and nine distinct occupied joint keys are necessary. Nine unit counts attain both bounds in an 807-byte input. The 16 kernel-checked declarations concern the specified decoded count model. The finite test also checks the original 18-rule register. [Input and complete count matrix](../audit/research/categorical-count-order/single-table/README.md) · [Formal and finite scope](../audit/research/categorical-count-order/EVIDENCE.md)

---

## When can a wrong outcome label hide a false implication?

Keep the nine equally weighted records in the preceding example. Fix the source query at 000. Independently of the original pair, keep its target with probability $`1-e`$. With probability $`e`$ draw a fresh target from the three equally likely labels. The parameter $`e`$ ranges from zero to one. The new label can equal the old one. A **false inclusion** is a pair of rules for which the first accepts a pattern that the second refuses, although their measured joint counts suggest inclusion.

![There are 0, 6, 24 and 60 false inclusions in the four specified ranges. Filled and open dots mark which endpoint is included.](../assets/figures/replacement-thresholds.png)

[![Zoom in](../assets/zoom.svg)](https://raw.githubusercontent.com/sepahead/pid-rs/main/assets/figures/replacement-thresholds.png) There are 0, 6, 24 and 60 false inclusions in the four specified ranges. Filled and open dots mark which endpoint is included. [Original figure](../audit/research/categorical-target-replacement/figures/replacement-thresholds.svg)

The exact joint law gives zero false inclusions below $`3/5`$, six from $`3/5`$ up to $`3/4`$, 24 from $`3/4`$ up to one, and 60 at one. Each lower endpoint is included. All 129 genuine inclusions survive. The signed local information values keep their original order at each fixed target while $`e<1`$. At complete replacement they are all zero. These are different comparisons of the same categorical events. [Complete derivation and known-rate inverse](../audit/research/categorical-target-replacement/README.md) · [Illustrated study](../output/pdf/categorical-target-replacement.pdf)

Random finite tables give other results. Relabel the nine fixed records independently at $`e=1`$. Only 72 of the 19,683 equally likely assignments retain all three occupied queries and all 324 correct comparisons. If instead each complete record is drawn independently from the original nine equally likely keys, success requires all nine keys to appear. The first sample size for a 95 percent chance is 44. These numbers can guide a test of a sensor log reader under the specified artificial designs. [All finite assignments and independent sampling checks](../audit/research/categorical-target-replacement/EVIDENCE.md)

---

## How many independent test tables do we need?

Each record has three binary source states and a fair binary target. Choose one common source query. Within each designed distribution the three sources and the target are mutually independent. Thus the joint probability of a rule and a target label is the rule's source probability times the label probability. All labels in one table give the same ordering. Across tables we can choose different source match probabilities.

![Target-zero counts for the three one-source rules. The four variables are mutually independent within each table.](../assets/figures/product-source-counts.png)

[![Zoom in](../assets/zoom.svg)](https://raw.githubusercontent.com/sepahead/pid-rs/main/assets/figures/product-source-counts.png) Target-zero counts for the three one-source rules. The four variables are mutually independent within each table. [Original figure](../audit/research/independent-categorical-order/figures/product-source-counts.svg)

Three tables are necessary and sufficient to test all 324 logical comparisons by these counts. Give the three source match probabilities the values $`7/8`$, $`1/2`$ and $`1/8`$, and rotate their positions across tables. Give every joint cell its exact positive integer count out of 256. Requiring source 1 alone has target-zero counts $`(112,16,64)`$. Requiring source 3 alone gives $`(16,64,112)`$. Only the first table rejects the false comparison by its target-zero counts, because 112 exceeds 16. Removing any one of the three tables loses 15 correct refusals. [Construction, proof and native count checks](../audit/research/independent-categorical-order/README.md)

For $`n\ge2`$ named binary sources the exact minimum number of such distributions is $`\binom{n}{\lfloor n/2\rfloor}`$, the number of subsets of size $`\lfloor n/2\rfloor`$. This counts tables. For three sources the smallest such three tables have 48 observations each. Rotate $`3/4,1/2,1/3`$ with a fair target. At target zero, $`18>12+8-4`$ and $`9>8`$ separate the first source from the union of the others and the first pair from the third. The weakest decisive difference falls from 40 to one. Omitting corresponding tables loses 15 refusals with 14 in common. These counts give no sample size for recordings. A direct Boolean calculation gives the logical answer. The tables test whether a count reader reproduces it for these independent inputs. [Illustrated study](../output/pdf/independent-categorical-order.pdf)

---

## Why the same rule can give a higher and a lower signed score

An event count and a signed pointwise score answer different questions. At an occupied query, let $`q`$ be the probability of the query target among rows accepted by the rule. Let $`p`$ be the probability of that target in the whole table. Both probabilities are positive. The signed score is $`\ln(q/p)`$ nats. Both rules use the same $`p`$.

Any two unequal rules disagree on a source agreement pattern. Choose one source vector for the query and a second vector with that pattern of matches. Record three unit observations. Place the query vector at both target labels a and b. Place the second vector only at a. The rule that accepts the second vector gives target probabilities $`(2/3,1/3)`$. The rule that rejects it gives $`(1/2,1/2)`$. Subtracting the accepting rule's score from the rejecting rule's score gives $`\ln(3/4)`$ at a and $`\ln(3/2)`$ at b.

Both full query keys are occupied. For a selected pair, three occupied keys and three observations are necessary and sufficient. A different construction covers all 153 unordered rule pairs in one table. It uses eight occupied keys and 65 observations. Eight keys are necessary for this full comparison under the specified common query. The minimum observation count across all such tables remains open. These scores are local cumulative shared-exclusions values before inversion into atoms. [Signed computations and positive-query conditions](../audit/research/categorical-count-order/README.md) · [Illustrated study](../output/pdf/categorical-count-order.pdf)

---

## How do exact products give the 108 categorical values?

A count file lists the distinct combinations of three source labels and one target label. Each entry gives the number of observations with that combination. For an observation, a **source rule** selects the observations that match specified source labels. The informative factor is the total count divided by the matching count. The misinformative factor is the number in the observation's target class divided by the number in that class that also match the rule. All denominators are positive at an observed combination. [Source events and counts](../audit/research/categorical-counted-events/README.md)

![Two distinct source triples have counts two and one. The diagram compares two target assignments for the same three observations.](../assets/figures/count-products.png)

[![Zoom in](../assets/zoom.svg)](https://raw.githubusercontent.com/sepahead/pid-rs/main/assets/figures/count-products.png) Two distinct source triples have counts two and one. The diagram compares two target assignments for the same three observations. [Original figure](../audit/research/categorical-decoded-inversion/figures/count-products.svg)

Take two observations with source values $`(0,0,0)`$ and one with $`(0,1,0)`$. Require the first two sources to match. Multiplying the three informative factors gives $`(3/2)^2(3/1)=27/4`$. With a constant target the misinformative product is also $`27/4`$, so their quotient is one. When the target equals the second source the misinformative product is one. The signed cumulative mean becomes $`\ln(27/4)/3`$ nats. The atom at this rule remains zero. Source 2 alone already supplies that mean. [Illustrated proof](../output/pdf/categorical-decoded-inversion.pdf)

For every file the mathematical reader accepts, seven checked statements recover all 108 positive rational products. Each position specifies one of 18 rules, one of three information components, and either the cumulative value or the atom assigned to that rule alone. Multiply the atom product at each rule below the chosen rule, then multiply by the atom product at the chosen rule. This recovers its cumulative product with each rule counted once. In a separate comparison, two calculations agreed on 2,160 products across 20 files, including the 648 entries of six earlier certificates. One signed atom product was $`9/16`$, giving a negative average. The universal proof concerns rational arithmetic. Logarithm evaluation, certificate rounding and the numerical Rust functions have separate checks. [Original 54 cumulative products](../audit/research/categorical-decoded-cumulative-products/stock/README.md) · [Joined result](../audit/research/categorical-decoded-inversion/README.md) · [20 files and adverse tests](../audit/research/categorical-decoded-product-checks/README.md) · [Four-page report](../output/pdf/categorical-decoded-product-checks.pdf)

---

[Previous · From three inputs to 108 values](counts.md) · [Guide](../MATHEMATICAL_RESULTS_GUIDE_CURRENT.md) · [PDF pp. 38–45](../output/pdf/mathematical-results-guide-current.pdf) · [Next · What changes if the recording changes?](measurement.md)
