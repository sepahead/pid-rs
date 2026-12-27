[Previous · What changes if the recording changes?](measurement.md) · [Guide](../MATHEMATICAL_RESULTS_GUIDE_CURRENT.md) · [PDF pp. 54–67](../output/pdf/mathematical-results-guide-current.pdf) · [Next · How many readings must match?](thresholds.md)

# When does the best action change?

Check which information survives storage. Count both kinds of error before comparing the totals.

[Definitions and a worked example](start.md)

---

## When optimal prediction cannot rank two pooling rules

A controller receives two categorical readings. It stores a table of counts with a verified binary outcome. For each new pair it pools all rows that match **either** reading. Does that rule reduce expected logarithmic loss relative to ignoring the readings? This is a question about a specified rule. An unrestricted predictor can use a separate probability for every pair.

**Definitions.** Call the readings $`X,Y`$, in that order, and the outcome $`T`$. A forecast assigns a probability to each outcome. Its loss is minus the natural logarithm of the probability it gives the actual outcome, in nats. The prior uses only the overall frequencies. At a pair $`(i,j)`$, let $`q_{ij}`$ be the probability of one among the matching rows. Use the same rule with each system's own distribution. Score it at the **actual pair**, with the original joint probabilities. The expected reduction in loss is the signed categorical redundancy of [Makkeh, Gutknecht and Wibral (MGW)](https://doi.org/10.1103/PhysRevE.103.032149). The project supplies the comparison and its limits. Priority is open.

**Two populations.** Each entry below gives the number of ones among 17 outcomes. Each of the 102 outcomes per system has equal probability. Rows correspond to $`X=0,1`$ and columns to $`Y=0,1,2`$. Let $`P`$ and $`Q`$ name the two distributions. The matrices give their counts.

```math
 P:\ \begin{pmatrix}9&8&1\\16&1&10\end{pmatrix}
 \qquad
 Q:\ \begin{pmatrix}16&1&1\\9&8&10\end{pmatrix}.
```

The inputs are independent and uniform. All twelve joint cells in each system have positive mass. These counts define the populations. There is no sample or fitted parameter. Both systems have row totals $`(18,27)`$ and column totals $`(25,9,11)`$ for ones. All pairwise distributions agree. The prior probability of one is $`45/102=15/34`$.

Write $`s`$ for the entry at the actual pair. Let $`u`$ count ones in its row or column. Add the row and column totals and subtract $`s`$ once. The match contains $`51+34-17=68`$ outcomes. Thus $`q_{ij}=u/68`$. At the first cell the two numerators are $`18+25-9=34`$ and $`18+25-16=27`$. The remaining numerators in row order are $`(19,28,36,35,28)`$ and $`(26,28,43,28,28)`$.

Let $`R`$ be the gain. Each one contributes $`\ln(u/30)`$ because $`68(15/34)=30`$. Each zero contributes $`\ln((68-u)/38)`$. Add the contributions, divide by 102 and exponentiate. With one factor per input pair, the exact check is

```math
 \exp(102R)=\prod_{(i,j)}(u/30)^s\,((68-u)/38)^{17-s}.
```

Integer multiplication puts the products strictly between 0.93 and 0.94 for $`P`$, and between 1.07 and 1.08 for $`Q`$. The gains are about $`-0.00064985`$ and $`+0.00067956`$ nats. Pooling helps only for $`Q`$.

---

## What the two systems have in common

**Optimal decisions.** Let $`p`$ be the conditional probability of one given the available observations. Let $`L(t,a)`$ be any finite loss for target $`t`$ and action $`a`$ in a nonempty finite set. The best conditional loss is

```math
 \min_a\{(1-p)L(0,a)+pL(1,a)\}.
```

Average over the distribution of $`p`$ to obtain the best possible loss. The two systems give the same distribution for no observation, for either source alone and for the pair. For the pair the six probabilities are the six entries divided by 17, each with weight $`1/6`$. The entries only change places. Even the optimal class labels agree at every pair. Both rules predict one at entries above $`17/2`$. Counting mistakes gives $`8+8+1+1+1+7=26`$ in the first system and $`1+1+1+8+8+7=26`$ in the second.

**Information.** The joint probabilities change places. This preserves joint entropy. The pairwise distributions fix all smaller subset entropies. Thus every mutual information and conditional mutual information between disjoint groups of these variables agrees across systems.

The [Williams–Beer minimum](https://arxiv.org/abs/1004.2515) takes the smaller of the two source-specific information values at each target and then averages. The [Bertschinger, Rauh, Olbrich, Jost and Ay (BROJA) construction](https://doi.org/10.3390/e16042161) minimizes conditional mutual information over joint distributions with the same two source-target marginals. Each method therefore gives the same answer across systems. With the three mutual informations fixed, one redundancy fixes the other three atoms by subtraction.

Here the two comparators also agree with each other. Generate a new first label from the column alone. Use probabilities $`(3,9,12)/16`$ for label zero. Its total count in expectation is $`34(3+9+12)/16=51`$. The expected number with target one is $`(25\cdot3+9\cdot9+11\cdot12)/16=18`$. This reproduces the first source-target table. It need not preserve the input pair. In this feasible coupling the first label adds zero information given the column. Nonnegativity makes zero the BROJA minimum. The redundancy is therefore the mutual information of the first label with the target. For each target the same random map takes both the conditional and marginal column probabilities to the corresponding first-label probabilities. The log-sum inequality says that merging the weighted probabilities cannot increase their relative entropy. Thus the first source attains the Williams–Beer minimum at each target.

**Limits.** Direct scoring also decides this question. The rule uses different numerical probabilities in the two systems. The sign need not predict another loss. For squared error, sum $`s(1-q_{ij})^2+(17-s)q_{ij}^2`$ over the cells and divide by 102. Subtraction from $`(15/34)(19/34)`$ gives the same improvement $`5/13872`$ in both systems. No general prediction advantage follows.

---

## Why two binary inputs cannot give this sign change

**Claim and assumptions.** Keep a binary target, all three pairwise distributions and equal optimal risks for every finite target-action loss. Opposite signs of the MGW gain require at least five occupied input pairs. Five suffice. The smallest possible input alphabet sizes are two and three, up to exchange. Dependence and zero probabilities are allowed.

**Proof.** Make one vertex for each row and each column. Join them for an occupied pair. A change in the mass of ones must sum to zero at each vertex. Every vertex with a changed edge therefore has at least two changed edges. Following changed edges without immediately going back eventually gives a cycle. Row and column vertices alternate, so the shortest cycle has four edges. With at most four occupied pairs, a change requires exactly a two by two square. Its changes must be a common positive amount on one diagonal and the negative of that amount on the other. Call the amount $`d`$.

Write $`p`$ for a conditional probability of one. For each cell let $`m`$ be its common input probability. Draw an arrow from its old conditional probability of one to its new probability. Give it weight $`m`$. Its length is $`d/m`$. There are two upward and two downward arrows. At any threshold $`t`$ between zero and one, allow a choice between paying $`t`$ and paying the target value. Equal optimal risks give equal averages of $`\min(p,t)`$. The right derivative in $`t<1`$ is the mass with $`p>t`$, by taking the derivative of each of the finitely many terms. This determines all masses, including zero and one. At each arrow endpoint, incoming and outgoing weights therefore balance.

Two arrows between the same endpoints in opposite directions have equal length and weight. Cancel such a pair and the remaining two must also reverse each other. Each pair joins opposite signs, hence neighboring cells. Both pairs then exchange rows or both exchange columns. Renaming a source value preserves the gain.

Otherwise a directed cycle exists by balance. A cycle of four distinct vertices would have equal weights and lengths. Its lowest point would have identical neighbors, a contradiction. A triangle remains. The fourth arrow must duplicate a side because a new vertex cannot balance. In a triangle on a line, the two short steps have the same direction. The long step must repeat to give two arrows each way. Balance at the middle point makes the short steps equal. Each short arrow has twice the weight of a long one. The weights are therefore $`1/3,1/3,1/6,1/6`$. The short cells are opposite each other. With endpoints $`l<h`$, the middle is $`\mu=(l+h)/2`$. The old probabilities on the short cells are $`l,\mu`$ and both long cells have $`h`$, or the reverse orientation. In the first orientation the new values are $`\mu,h`$ and both long cells have $`l`$. Reverse the arrows for the other orientation. The prior is $`\mu`$ in both.

---

## The last case and the sharp boundary

In a two by two table the union excludes just the opposite cell. At a cell with success probability $`p`$, let $`p'`$ and $`m'`$ be the opposite cell's probability and mass. Write $`q`$ for the pooled probability. Removing that cell gives

```math
 q-\mu=-m'(p'-\mu)/(1-m').
```

For the short cells either $`p=\mu`$ or $`q=\mu`$. For the long cells $`p`$ and $`q`$ are on opposite sides of $`\mu`$. Apply $`\ln x\leq x-1`$ separately to the two terms with positive weight. A zero weight contributes zero. The actual cell belongs to the match, so all scored probabilities are positive. The conditional gain satisfies

```math
 p\ln(q/\mu)+(1-p)\ln((1-q)/(1-\mu))
 \leq (p-\mu)(q-\mu)/[\mu(1-\mu)]\leq0.
```

At the middle cell $`p=\mu`$ is strictly between zero and one and $`q\ne\mu`$, so the first inequality is strict. Both gains are negative. This excludes every smaller support.

For five occupied pairs use the following matrices of totals, first success counts and second success counts, respectively.

```math
 \begin{pmatrix}6&8&3\\6&8&0\end{pmatrix}
 \qquad\begin{pmatrix}1&2&2\\2&1&0\end{pmatrix}
 \qquad\begin{pmatrix}2&1&2\\1&2&0\end{pmatrix}.
```

The exchange preserves row and column sums and permutes equally weighted cells. Skip the empty cell. The prior is $`8/31`$. In row order the union sizes are $`(23,25,17,20,22)`$. Their success counts are $`(7,6,5,4,5)`$ and $`(6,7,5,5,4)`$. For a cell with total $`m`$, success count $`s`$ and pooled probability $`q`$, multiply $`(31q/8)^s[31(1-q)/23]^{m-s}`$. The products over the five cells are in $`(1,1.01)`$ and $`(0.99,1)`$. This proves attainment. The six-cell example additionally gives independent inputs and full support.

**Why all losses matter.** Use totals $`(18,20,10,8)`$ in row order on a two by two square. Success counts $`(5,9,3,1)`$ and $`(7,7,1,3)`$ give the same margins and the same multiset of eight joint counts. Both optimal class rules always predict zero. Yet the pooled gains are about $`-0.00557`$ and $`+0.00072`$ nats. The distributions of conditional probabilities differ. [Exact calculations and controls](../audit/research/sensor-decisions/check.py)

---

## Does the boundary change with more outcome classes?

**Claim.** The five-pair minimum still holds for every finite target alphabet with at least two possible classes. Keep all pairwise distributions fixed. Require equal optimal risks for every finite set of actions and every finite loss depending only on the target and action. This extension uses the preceding argument. It concerns a fixed pooling rule, with probabilities computed separately in each population.

**Proof.** Number the classes from zero. At an occupied pair let $`p`$ now denote the vector of conditional class probabilities, with entry $`p_k`$ for class $`k`$. Choose a number $`z`$ strictly between zero and one. Give outcome $`k`$ cost $`z^k`$ for the first action and a constant $`t`$ for the second. The first conditional cost is $`\sum_k p_k z^k`$. For any two different vectors the difference of these costs is a nonzero polynomial in $`z`$. It has finitely many roots. The two tables have finitely many cells. Choose $`z`$ outside the union of all these finite sets. Then distinct vectors in either table or across tables have distinct costs. As $`t`$ varies, the right derivatives of the optimal risks recover the masses of these costs, including the endpoints. Hence the vector distributions agree.

With at most four occupied pairs, apply the row and column argument to any class whose counts change. There must be a full square. For every class the four changes of joint probability have alternating signs and equal magnitudes, or all vanish. Thus there is a nonzero vector $`v`$ such that each posterior moves by $`v/m`$ or $`-v/m`$ at a cell of mass $`m`$. Projection onto the chosen costs preserves all endpoints and gives the same four-arrow problem. Reversed pairs still give a relabelling. In the triangle all vectors lie on one line parallel to $`v`$. The middle vector is the prior, denoted by $`\mu`$.

Remove classes of zero prior mass. Write $`q`$ for the pooled vector. The opposite-cell formula applies in each coordinate. On a short cell either $`p=\mu`$ or $`q=\mu`$. On a long cell the two differences from the prior have opposite directions. The conditional gain satisfies

```math
 \sum_{k:p_k>0} p_k\ln(q_k/\mu_k)
 \leq \sum_k (p_k-\mu_k)(q_k-\mu_k)/\mu_k \leq 0.
```

The first step uses $`\ln x\leq x-1`$ and $`\sum_k(q_k-\mu_k)=0`$. At the middle cell it is strict. Both gains are negative.

For attainment split one binary class into as many positive parts as needed. Use the same proportions at every cell in both systems. Margins and posterior masses still agree. Each split multiplies both the pooled and prior probability by the same fraction. This preserves the gain and the five occupied pairs.

---

## When can the target survive a false reading?

**Model.** Let $`S`$ be a finite vector of readings from finite alphabets and $`T`$ a finite target. Fix their clean joint distribution. Include every pair of readings and target with positive probability. Let $`\alpha`$ be a nonempty family of nonempty sensor groups. A report can keep all fields in any one group and replace every other field by any allowed label, including its original value. The receiver does not know which group survived. There is no probability model for the changes.

**Claim.** Recovery of the target from every allowed report is possible exactly when every intersection of two groups determines the target on the clean support. Include a group paired with itself. For an empty intersection, this requires a constant target.

**Proof.** Take two clean outcomes with different targets. If they can give the same report, then the readings agree on the intersection of their surviving groups. Conversely, if they agree there, copy the first outcome on the first group and the second on the second group. There is no conflict. Fill the remaining fields arbitrarily. This report has two possible targets. If there is no such pair, every attainable report has one target. Returning that target defines the required decoder.

**Connection to MGW.** For a family of groups the clean cumulative value equals the target entropy minus the expected logarithmic loss of the matching forecast. Each loss is nonnegative. It is zero at every supported outcome exactly when every matching outcome has the same target. This means each group alone determines the target. Apply this equality to the family of pairwise intersections. Drop duplicate groups and any group that contains another. This leaves the same union of matches. Handle an empty group separately. The [original consistency calculation](../audit/research/fault-tolerant-shared-exclusions/EXPOSITION.md) supplies the event identity. The project adds the comparison between clean equality and recovery.

For $`m`$ sensors and at most $`f`$ replacements, where $`0\leq f<m`$, the groups have size $`m-f`$. Their smallest intersections have size $`\max(0,m-2f)`$. Each such set occurs by choosing the two omitted sets disjointly when $`2f\leq m`$, or covering all fields otherwise. Therefore any two outcomes with different targets must differ in more than $`2f`$ fields. This is the classical [Hamming distance criterion](https://doi.org/10.1002/j.1538-7305.1950.tb00463.x) applied across target classes. The clean equality for the original groups needs only more than $`f`$ differences. These are different placement tests.

A direct support test needs no estimated entropy. Missing a rare outcome in a recording can remove the only conflicting pair. A conclusion about the physical system requires a justified list of possible states and faults.

---

## Which sensor belongs at the third location?

**Worked decision.** A device must recover a binary contact state after one arbitrary replacement. Model the target $`T`$ and a nuisance reading $`U`$ as independent fair bits. Two installed sensors copy $`T`$. An equal-cost third location measures either $`U`$ or $`T`$. This is a design example with ideal labels. The copies need separate fault paths for the one-field assumption to be credible.

The full reading and any surviving pair determine $`T`$ in both designs. Thus joint mutual information, worst single-erasure information and the clean MGW value for the family of pairs all equal $`\ln 2`$ nats. Now allow one hidden replacement. The first design has different-target states $`000`$ and $`110`$ at distance two. Both can give $`010`$. The second has only $`000`$ and $`111`$ at distance three. Majority vote recovers the target. Select the third copy for this requirement. Its extra clean conditional mutual information is zero.

To check the loss of information in one particular channel, flip exactly one of the first two bits with equal probability independently of both bits. For either target, the first two reports are $`01`$ or $`10`$ with equal probability. In the first design the third report is independent of the target, so the whole report gives zero information. In the second the third report reveals it. These channel probabilities played no role in the zero-error proof.

**Detection and attribution.** An impossible clean reading can flag a discrepancy if the clean support is complete. A plausible reading cannot certify the absence of tampering. For clean readings $`(T,U,U)`$, flipping field two gives $`(T,1-U,U)`$. Flipping field three gives $`(T,U,1-U)`$. Replacing $`U`$ by $`1-U`$ preserves its distribution, so the two mechanisms agree even with the true target recorded. No statistic of these observations can identify the field in both models. Intent requires separate evidence.

**Transfer.** For an embodied controller, changing a sensor can change the actions and future inputs. Use fixed scenarios for a passive comparison, then evaluate the complete policy on new episodes. In a neuron simulation the inputs can be a stimulus and a context signal and the target a spike in a fixed time bin. A stored stimulus label can improve prediction without identifying a physiological pathway. Hold out entire stimuli or trials to test transfer. Choose the loss before looking at the results. A lower log loss need not mean more correct classes.

---

## From three source readings to a checked interval

**Statement C5 and its interval checks.** For a fixed table, can a sign or rounding error change the answer? This section uses the categorical MGW measure. The project adds a recursive check, a bound on the real logarithm and a proof about a typed report. A typed report here means an array of 108 entries, each with a rational product, a sign and two rational endpoints. The position fixes its meaning. This proof assumes the reported fields are already in memory.

**Input.** The mathematical reader accepts a canonical file with three ordered source labels and one target label per occupied row. Each count is a positive integer. The number of rows is at most 1,024. The total count $`N`$ is less than $`2^{8192}`$. The reader also checks the encoding, size and strict order of the keys. These are counts of a finite distribution. Repeated rows need no independence assumption.

At a row of count $`c`$, let $`U`$ be the count that matches a source rule, $`B`$ the count with its target and $`V`$ the count matching both. The row matches itself. Thus $`c\leq V\leq U\leq N`$ and $`V\leq B\leq N`$. The informative, misinformative and signed factors are $`N/U`$, $`B/V`$ and $`NV/(UB)`$. Raise each factor to its row count and multiply over rows. Taking the natural logarithm and dividing by $`N`$ gives the mean in nats. The 18 rules give 18 cumulative values and 18 atoms. Each has three components, giving 54 entries at each stage. For atoms, division of products implements subtraction of logarithms.

**Why seven passes suffice.** A pattern records which sources match. Three sources give eight patterns. A rule accepts the full match and rejects the empty match. Define its height here as eight minus the number of patterns it accepts. Heights range from one to seven. A strictly lower rule accepts a strict superset of patterns. Its height is smaller.

Start every atom at zero. At each pass, replace each atom by its cumulative mean minus the sum of the **previous** atoms at all strictly lower rules. Height one has no predecessor. If heights through $`k`$ are correct, the next pass is correct through height $`k+1`$. The product version starts at one and divides by the product of those predecessors. The identity $`\ln(a/b)=\ln a-\ln b`$ for positive $`a,b`$ connects the two recursions. The [Lean proof](../audit/formal/sxpid3-count-intervals/README.md) shows that the resulting means agree with the original inverse matrix. The recursion needs no coefficient table. Both calculations share the same source events.

**A check by hand.** Take three observations with source triples $`(0,0,0)`$ twice and $`(0,1,0)`$ once. Set the target equal to the second source. For the rule requiring the second source alone, the signed product is $`(3/2)^2\,3=27/4`$. The mean is $`\ln(27/4)/3`$. Here the cumulative value **equals** the signed atom. Each strict predecessor must also allow a match on a group of the constant sources. That event is certain, so all those lower cumulatives and atoms vanish. Requiring both sources 1 and 2 also gives $`27/4`$ before inversion. After inversion its product is one and its atom is zero. The earlier guide failed to state the equality at source 2 alone. [Reproduce the two cases](../audit/research/categorical-decoded-inversion/checks/PLAN.md)

---

## Which part of a report does the proof check?

For a positive rational product $`Q`$ the required number is $`\ln(Q)/N`$. Its sign follows by comparing $`Q`$ with one. Thus $`Q=9/16`$ and $`N=3`$ give a negative value even without decimal evaluation.

**Bounding the logarithm.** Write $`Q=2^e r`$ with integer $`e`$ and $`1\leq r<2`$. The difference of the two integer bit lengths estimates $`e`$. Lower that difference by one if the resulting ratio is below one. This works because an integer with $`k`$ bits lies between $`2^{k-1}`$ inclusive and $`2^k`$ exclusive. Put $`z=(r-1)/(r+1)`$. Then $`0\leq z<1/3`$. For $`\ln 2`$ use $`z=1/3`$. For $`9/16`$ the exponent is $`-1`$, the reduced ratio is $`9/8`$ and $`z=1/17`$.

Let $`j`$ be the number of retained odd powers. Let $`H_j(z)`$ be half the logarithm of $`(1+z)/(1-z)`$ minus the sum of $`z^{2i+1}/(2i+1)`$ for integers $`0\leq i<j`$. At a fixed endpoint $`0\leq z<1`$, compare the derivative of $`H_j`$ at $`t`$ with $`t^{2j}/(1-z^2)`$. The finite geometric sum gives $`H_j'(t)=t^{2j}/(1-t^2)`$. Integrating from zero to $`z`$ gives

```math
 0\leq H_j(z)\leq z^{2j+1}/[(2j+1)(1-z^2)] .
```

Both inequalities are strict for $`z>0`$. At an output precision of $`p`$ bits the inner grid uses $`b=p+24`$ bits and $`j=\lceil b/3\rceil+1`$. The omitted full logarithm times $`2^b`$ is below $`1/36`$. One extra upper unit suffices. For a negative exponent use the upper bound on $`\ln 2`$ in the lower endpoint. Divide the resulting integer endpoints by $`N2^{24}`$, rounding down and up respectively. Each result indexes a grid with step $`2^{-p}`$ nats.

**Implication.** For every accepted count input, all 108 computed intervals contain the respective means. At every integer precision from zero through 2,048 the width is at most two steps. The typed test requires the correct product and sign, ordered endpoints at most $`2^{-160}`$ nats apart and inclusion of the entire computed interval at one of the seven scheduled precisions per entry. Every passing report encloses every mean. The proof constructs a passing report at 256 bits for each accepted input. A narrower true interval can fail. The [41 statements](../audit/formal/sxpid3-count-intervals/STATEMENTS.txt) and [dependency diagram](../audit/formal/sxpid3-count-intervals/DEPENDENCIES.md) cover this model. Report bytes, resource checks, a separate solver and compiled Rust still require evidence.

---

## Rust implementation and computational cost

These comparisons use the [stable categorical Rust functions](../crates/pid-core/src/sxpid.rs) for two or three sources. The public module is `pid_core::stable::categorical`. Call `discrete_sxpid2_averaged` or `discrete_sxpid3_averaged`. No optional feature is required. Each source and the target has the same positive row count. The examples use one integer label per variable per row. The three-source routine returns floating-point means. It does not accept or certify rational reports. The [typed proof](../audit/formal/sxpid3-count-intervals/README.md) and [finite checks](../audit/research/sensor-decisions/check.py) are separate offline work. No timing, calibration or deployment claim is made.

For $`r`$ occupied rows a direct reference calculation can scan all rows at each reference outcome. For three sources it checks 18 rules, so it needs at most $`18r^2`$ rule comparisons plus count arithmetic. It can store the table and one set of totals at a time. With the previous layer saved, each of seven inverse passes uses at most $`18^2`$ pair tests per component and two vectors of 18 entries. The simple proof definition can recompute those entries. This cost refers to the version that saves a layer.

Each logarithm needs at most two series evaluations, each with $`\lceil(p+24)/3\rceil+1`$ terms. Products, shifts and division use integers whose bit lengths depend on the input. The mathematical bound does not limit memory or time. The separate file verifier can refuse large exponents before multiplication. A stopped calculation has no complete report.

For recovery with $`m`$ fields and $`g`$ allowed survivor groups, comparing every ordered pair of supported outcomes on every group intersection takes at most $`r^2g^2m`$ label comparisons. A direct scan needs no stored graph. For a threshold fault count, counting different fields takes at most $`r^2m`$ comparisons. Report the first conflicting pair with its two groups. If there is no conflict, record the support assumption. No fit or resampling enters this test.

**Evidence.** Artificial intelligence assisted the search, derivations and checks. The searches reused observed results. They establish examples and supply no unbiased performance comparison. The four registered attempts at the sharper bound remain unsuccessful. A separate proof uses a fixed endpoint in the derivative comparison. Lean checked formal statements. The numerical and scientific assumptions require their own review. [Selection, checks and unsuccessful routes](../audit/research/sensor-decisions/REVIEW.md) · [Software citation](../CITATION.cff)

---

## A worse forecast can retain more information

A gripper stores one number from its touch and current readings. Should it use that number as a probability or learn what each value means? The distinction changes a decision even with known probabilities.

**Terms and assumptions.** Use the two populations on page 54. Each of six input pairs occurs 17 times. The 102 cases have equal probability in each population. The target is contact. Call the two populations $`P`$ and $`Q`$ and the binary target $`T`$. A **report** is the number $`U`$ of contacts in the 68 cases that match either input. The [categorical definition of Makkeh, Gutknecht and Wibral](https://arxiv.org/abs/2002.03356v5) uses the probability $`U/68`$. A **decoder** sees only $`U`$ and knows which population it serves. It can use a separate action for each value. The report is exact.

In row order the reports are $`(34,19,28,36,35,28)`$ and $`(27,26,28,43,28,28)`$. Group actual cases by their report. A cell with $`s`$ contacts adds $`s`$ contacts and $`17-s`$ noncontacts. For instance, report 28 in $`P`$ has $`1+10=11`$ contacts and $`16+7=23`$ noncontacts.

| Report in P | Contacts | Noncontacts | Report to send in Q |
|---:|---:|---:|---:|
| 19 | 8 | 9 | 28 |
| 28 | 11 | 23 | 28 |
| 34 | 9 | 8 | 43 |
| 35 | 1 | 16 | 26 |
| 36 | 16 | 1 | 27 |

**Use the last column without seeing the target.** The first two rows combine to give $`(19,32)`$ at 28. The other three give $`(9,8)`$ at 43, $`(1,16)`$ at 26 and $`(16,1)`$ at 27. In $`Q`$, report 28 combines $`1+8+10=19`$ contacts and $`16+9+7=32`$ noncontacts. Its other counts agree row by row. Hence the conversion reproduces the joint distribution of the report and contact in $`Q`$.

Apply any rule for $`Q`$ after conversion. The probabilities of action and target agree exactly. With a common finite action set and finite costs depending only on action and target, the best decoder in $`P`$ therefore costs at most as much as the best in $`Q`$. This is an application of [Blackwell's comparison of experiments](https://arxiv.org/abs/1701.07602). The project contribution is the conversion for these pooled forecasts and the reversal below. It does not reconstruct the original pair or the outcome of an individual trial.

---

## A controller with only one threshold can choose differently

A **miss** fails to report contact when it occurs. A **false alarm** reports contact when there is none. Charge three units per miss and two per false alarm. Correct reports cost zero. For contact probability $`p`$, reporting contact costs $`2(1-p)`$ in expectation. Reporting no contact costs $`3p`$. Choose contact for $`p\ge 2/5`$. Use the same convention at a tie. Divide all totals below by 102 for mean cost.

**Choose an action separately for each reported value.** With $`h`$ contacts and $`z`$ noncontacts, take the smaller of $`3h`$ and $`2z`$. In the order of the preceding table the five costs in $`P`$ are $`18,33,16,3,2`$. They sum to 72. In $`Q`$ the first two become one cost, $`\min(57,64)=57`$, giving $`57+16+3+2=78`$. This strict difference rules out a conversion back. With the original pairs the minimum in both systems is $`16+18+3+2+3+14=56`$.

**One increasing threshold.** Report contact if the number reaches the threshold. Start with contact everywhere, costing $`2\cdot57=114`$. Raise the threshold past each distinct number in turn. Each step adds $`3h-2z`$. Equal numbers must move together. For example, passing 19 in $`P`$ gives $`114+24-18=120`$. Then passing 28 gives $`120+33-46=107`$.

| Population | Reports passed in order | Total costs including the start |
|---|---|---|
| P | 19, 28, 34, 35, 36 | 114, 120, 107, 118, 89, 135 |
| Q | 26, 27, 28, 43 | 114, 85, 131, 124, 135 |

The best threshold now favours $`Q`$, 85 against 89. The conversion on page 64 changes the order. In $`P`$, 19 has a higher contact rate than 35. A lookup can act on 19 and ignore 35. An increasing threshold cannot. Using $`U/68`$ directly at $`2/5`$ instead gives 120 and 131. Both lose to always reporting contact.

**Equal error costs.** At a fixed threshold of one half, $`P`$ reports contact at 34, 35 and 36. It misses $`8+11=19`$ contacts and makes $`8+16+1=25`$ false alarms. In $`Q`$ only 43 passes, giving 36 misses and eight false alarms. Both totals are 44. Rejecting a tie changes only 34 in $`P`$, replacing eight false alarms by nine misses. The total becomes 45.

---

## Check the range of costs and the forecast itself

Let $`t`$ be the false alarm cost divided by the sum of the two error costs. Both costs are nonnegative and their sum is positive. Divide costs by this sum. A rule with $`m`$ misses and $`f`$ false alarms costs $`m(1-t)+ft`$. With a separate choice for each report, prefer contact if its contact rate exceeds $`t`$. Only the merged rows can affect its advantage. Their rates are $`11/34`$ and $`8/17`$. The advantage for $`P`$ is strict exactly between those rates. Outside this interval, including its endpoints, the two rows share a best action.

**Thresholds.** The cost lines follow by adding $`h(1-t)-zt`$ at each step on page 65. Here are all lines in step order.

```math
\begin{aligned}
 P:\quad &57t,\ 8+40t,\ 19+6t,\ 28-11t,\ 29-28t,\ 45-45t,\\
 Q:\quad &57t,\ 1+40t,\ 17+23t,\ 36-28t,\ 45-45t .
\end{aligned}
```

Number each list from zero. The minimum in $`P`$ uses lines 0, 4, 5 in turn, changing at $`29/85,16/17`$. In $`Q`$ it uses 0, 1, 3, 4 at $`1/17,35/68,9/17`$. Equate consecutive selected lines for the cuts. Checking every line at both ends of each interval suffices because the differences are linear. For example, $`29-28t=1+40t`$ gives $`t=7/17`$. Comparing the two minima gives a strict advantage for $`Q`$ on $`(1/17,7/17)`$ and for $`P`$ on $`(7/17,16/17)`$. Elsewhere they tie. Thus **the rankings are opposite for every cost share strictly between 11/34 and 7/17**.

**What if the device rounds the number?** The comparison assumes the stated groups of equal reports. If every pair gives a different number, a lookup can recover the pair. For example, add $`2^i/1000`$ to the contact weight of pair $`i`$ and remove it from its noncontact weight. Number pairs from zero through five. All weights stay positive. Each match adds less than one to an integer numerator. The six sets of matching pairs differ, so their sums of powers of two differ. Each exact report now identifies its pair. Rounding the numerator to the nearest integer restores the old groups, since the total increment is $`63/1000`$. The probabilities have changed. Recompute the risks. This example tests precision and makes no claim of equal margins after the change.

---

## A report is also an observation

Write $`q=U/68`$ for the forecast used directly. At one report with $`h`$ contacts and $`z`$ noncontacts the true contact rate is $`p=h/(h+z)`$. The forecast is **calibrated** if these numbers agree at every occupied report. In $`P`$, a report of 35 means $`q=35/68`$ but $`p=1/17`$. A lookup can replace $`q`$ by $`p`$ when the population is known.

**Which loss is being compared?** Let $`R`$ be the signed shared information in nats for the categorical measure. It is the mean log loss saved over the prior, using $`q`$. The mutual information $`I(T;U)`$ is the same saving using $`p`$. Their difference $`D`$ is the mean extra loss of $`q`$ over $`p`$. Each contact contributes $`\ln(p/q)`$ and each noncontact contributes $`\ln[(1-p)/(1-q)]`$. Thus, summing over the distinct reports,

```math
 I(T;U)-R=D=\frac{1}{102}\sum_U
 \left[h\ln\frac{p}{q}+z\ln\frac{1-p}{1-q}\right]\ge 0 .
```

Indeed $`-\ln x\ge 1-x`$ bounds the bracket below by $`(h+z)[p-q+(1-p)-(1-q)]=0`$. It is strictly positive when the rates differ. All probabilities in this example are interior. This uses the [classical decomposition of forecast scores](https://arxiv.org/abs/0806.0813).

| Nats per case, rounded | P | Q |
|---|---:|---:|
| Saving with the reported probability | −0.000650 | +0.000680 |
| Saving with the actual rate at each report | 0.171332 | 0.166253 |
| Extra loss from using the reported probability | 0.171982 | 0.165573 |

The first system retains more information and loses more to incorrect probabilities. The signed value alone cannot rank devices. The [exact check](../audit/research/sensor-decisions/decoding.py) compares products before rounding. Direct cost evaluation also finds the reversal. It requires the complete report counts. The two separate sensor–target tables cannot supply them.

**Related evidence.** On [9,752 later office rows](../audit/evidence/occupancy-fixed-predictor-loss-decomposition-2026-09-10.md), carbon dioxide supplied 0.001558 nats per row beyond light. The fitted forecast lost 0.003319 nats per row because its extra error was larger. This is a separate observation about forecast error. It does not test the conversion.

### Rust implementation and computational cost

The stable two-source call on page 63 gives $`R`$. The lookup and threshold tests are offline Python calculations. Grouping 102 cases gives five or four reports. Sorting $`k`$ distinct reports costs $`O(k\log k)`$ comparisons and the sweep uses $`k`$ updates and $`O(k)`$ storage. The check also tries all $`2^k`$ binary rules. No fitting, timing or physical gain is claimed. On measurements fit and test the rule on separate recordings.

---

[Previous · What changes if the recording changes?](measurement.md) · [Guide](../MATHEMATICAL_RESULTS_GUIDE_CURRENT.md) · [PDF pp. 54–67](../output/pdf/mathematical-results-guide-current.pdf) · [Next · How many readings must match?](thresholds.md)
