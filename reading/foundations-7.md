[Previous · 6](foundations-6.md) · [Foundations](../MATHEMATICAL_FOUNDATIONS_2026_11.md) · [Full PDF](../output/pdf/mathematical-foundations-reader.pdf)

# 7. Six questions about finite categorical data

A laboratory can compare new readings with one stored reading. Does the average of these comparisons recover a particular part of the target information? How many comparisons are needed? What changes if we vary the probabilities?

These six studies use the categorical shared exclusions of Makkeh, Gutknecht and Wibral (MGW). A source is an input. An alphabet is a finite list of possible values. The joint law assigns a probability to each combination of sources and target. Its support is the set of combinations with positive probability. Mutual information (MI) is the mean log ratio of a target probability after observing the inputs to its probability before.

A group matches if all its input values match. A rule accepts a row if at least one listed group matches. Keep only distinct, nonempty groups that do not contain another listed group. The resulting family is an antichain. Order rules by implication. A rule is lower if every match of the higher rule implies a match of the lower one on the formal inputs. Equivalently, each higher group contains a lower group. All such families form the redundancy lattice. The partial information decomposition (PID) writes the value at a rule as the sum of contributions at that rule and all lower rules. Each contribution is an atom. This determines it by subtraction in order from lower to higher rules.

The project supplied the comparison statistic, bounds, matched examples and formal checks. The score identity used below
is classical. No package establishes scientific priority, a continuous-PID transfer or an
application advantage. All logarithms are natural.

A local Lean result proves its exact target under the recorded definitions, imports and axiom
policy. It does not certify every sentence in a publication or close a hosted replay obligation.

### 7.1 A row experiment whose mean approaches an MGW atom

Fix a nonempty finite set of sources and a target, all with finite alphabets and joint distribution $`p`$. Let $`\theta_\alpha`$ be the signed population MGW atom for rule $`\alpha`$ in the complete redundancy lattice. For integer $`h\ge0`$, draw $`h+1`$ independent observations from $`p`$, each containing every source and the target. Compare each later observation, in order, with the first (the anchor). Variables within an observation may depend on each other.

The **anchor** is the first row. The next $`h`$ rows are comparison rows. At step $`j`$ from 1 to $`h`$, the **prefix** is the list of the first $`j`$ comparison rows. Apply the following test to a list. A list fails if empty or if any of its rows agrees with the anchor on all sources.

For each remaining row, write down the set of input indices on which it differs from the anchor. Turn the indices into single-element groups. To **join** two such lists of groups, take all unions of one group from each list. Discard duplicates and strict supersets. Repeat in order through the rows. For example, a mismatch on input 1 only followed by a mismatch on input 2 only gives one group containing both indices. A list passes precisely when the final family is **equal** to the chosen rule $`\alpha`$.

The signed statistic $`B_h(\alpha)`$ starts at zero. At each step add $`1/j`$ if the whole prefix passes. If the current target differs from the anchor target, do nothing further at that step. Otherwise keep just the rows in the prefix with the anchor target. Write $`m`$ for their number. It is positive because the current row qualifies. Subtract $`1/m`$ if this retained list passes.

For one source the sole rule needs its one index. Suppose the source differs from the anchor three times and the targets match only on the last two draws. Add $`1,1/2,1/3`$ and subtract $`0,1,1/2`$. This gives $`1/3`$ on this list. It is not the expected value. With no comparison rows the sum is zero.

The paper on the mean calls this statistic $`Y_h`$. Write $`\mathbb E`$ for expectation and $`p^{\otimes(h+1)}`$ for the law of the independent rows, including the anchor. The project proves

```math
\lim_{h\to\infty}\mathbb E_{p^{\otimes(h+1)}}[B_h(\alpha)]
=\theta_\alpha.
```

**Use and boundary.** This connects a fully specified row experiment to an MGW atom without
assuming access to a table of joint probabilities. One block consumes $`h+1`$ rows and the required mismatch-join
operations. No implementation cost advantage is established.

**Why does the mean work?** Condition on the first observation $`z`$ with $`p(z)>0`$. For any rule $`\beta`$ let $`a`$ be its match probability, $`v`$ the probability of the first target value and $`q`$ the probability of both events. All are positive because $`z`$ satisfies both. At this rule sum the statistic over the rule and all lower rules. At step $`j`$ the positive part enters this sum precisely when none of the $`j`$ rows matches $`\beta`$. Indeed, each group of $`\beta`$ must contain a mismatch for each row. Choosing one mismatch per row makes just the unions in the join above. Thus the mean positive increment in the sum is $`(1-a)^j/j`$.

For the other part, suppose exactly $`m`$ of these $`j`$ rows match the target, with $`1\le m\le j`$. Given this number, the last row is retained with probability $`m/j`$. Each retained row misses $`\beta`$ with conditional probability $`1-q/v`$. Independence given the retained positions makes the chance of all these misses $`(1-q/v)^m`$. Multiplication by $`1/m`$ cancels $`m`$. Average over $`m`$ with its binomial probabilities. Including the possible value zero would give $`[(1-v)+v(1-q/v)]^j/j`$. Remove its term $`(1-v)^j/j`$. The expected subtracted increment is therefore $`[(1-q)^j-(1-v)^j]/j`$.

For $`0<x\le1`$ the series with terms $`(1-x)^j/j`$ from $`j=1`$ sums to $`-\ln x`$. Apply it to $`a,q,v`$. The signed cumulative mean at this first observation tends to $`-\ln a+\ln q-\ln v=\ln(q/(av))`$. By conditional probability this is the local MGW value. There are finitely many observations and rules. Taking the weighted mean and subtracting the lower contributions therefore commute with this limit.

The result concerns expectations.
It does not prove consistency of an observed estimate, a finite-horizon error tolerance or a
confidence interval. Short-prefix means can have the wrong sign.

**Evidence and next reading.** Three targets have local Lean acceptance and a locally accepted
portable replay. Hosted proof replay remains open. Read the [current mean exposition](../audit/formal/lean-prefix-mgw-mean/EXPOSITION.current.md),
[PDF](../output/pdf/prefix-mgw-mean.pdf) and [publication status](../audit/formal/lean-prefix-mgw-mean/PUBLICATION.md).

### 7.2 Finite-horizon error before sampling uncertainty

Keep the experiment in Section 7.1 and write
$`e_h=\theta_\alpha-\mathbb E[B_h(\alpha)]`$. This is population value minus expected statistic.
For a supported anchor $`z`$ with target $`t_z`$, let $`E_\alpha(z)`$ be the event of agreement on all sources in at least one group of the rule. Write $`P`$ for probability under $`p`$ and set
$`q_z=P(E_\alpha(z)\cap\{T=t_z\})`$. The positive anchor lies in this event, so $`q_z>0`$.
Define $`K_q=\sum_{z:p(z)>0}p(z)/q_z`$. Then

```math
|e_h|\le\frac{K_q-1}{h+1}.
```

If a justified population floor satisfies $`q_z\ge\eta`$ at every supported anchor, with
$`0<\eta\le1`$, a separate bound is

```math
|e_h|\le\frac{(1-\eta)^{h+1}}{(h+1)\eta}.
```

The paper also gives signed bounds and bounds from positive projection-support counts.
Overlapping source events need not form a partition, so $`K_q`$ need not be an integer.

**Derivation.** Define the remainder $`R_h(x)`$ of the logarithm series for $`0<x\le1`$. Replace $`1/j`$ by $`1/(h+1)`$ in the tail and sum the geometric series. This gives

```math
0\le R_h(x)=\sum_{j>h}\frac{(1-x)^j}{j}
\le\frac{(1-x)^{h+1}}{(h+1)x}
\le\frac{1/x-1}{h+1}.
```

With the anchor fixed use $`a,v,q`$ from Section 7.1 at rule $`\alpha`$, so $`q=q_z`$. An increment at one rule is bounded by the sum of the increments at and below it, separately for the two nonnegative parts. The omitted positive tail is at most $`R_h(a)`$. The omitted subtracted tail is at most $`R_h(q)-R_h(v)`$. The absolute difference cannot exceed the larger of these bounds. Both are at most $`R_h(q)`$ since $`q\le a,v`$ and the series decreases in its argument. Average the last bound in the display over $`z`$ for the first claim. Substitute the floor in the middle bound for the second.

For example, one fair input copied into the target gives $`q_z=1/2`$ for either anchor and $`K_q=2`$. With three comparisons the bounds give $`1/4`$ and $`1/32`$ nat. The actual error is $`\ln 2-(1/2+1/8+1/24)`$, about $`0.0265`$ nat. Both bounds cover it. Only the second certifies an error below $`0.05`$ nat.

**Use and boundary.** A population model can make these bounds useful for choosing or rejecting
a prefix horizon before paying its row and computation cost. Sample occupancy and the smallest
observed frequency do not establish population support or a probability floor. These are
approximation-error bounds, separate from variation in an observed block or average.

**Evidence and next reading.** Five targets have local Lean acceptance. Hosted proof replay,
Rust correspondence and finite-sample coverage remain open. Read the [bias paper](../audit/formal/lean-prefix-mgw-bias/EXPOSITION.md),
[PDF](../output/pdf/prefix-mgw-bias.pdf), [one-page summary](../output/pdf/prefix-mgw-bias-summary.pdf)
and [theorem map](../audit/formal/lean-prefix-mgw-bias/THEOREM_MAP.md).

### 7.3 Prefix derivatives and the score of every row

Use a real parameter $`t`$ with reference value $`t_0`$. Let $`p_t`$ be joint laws on fixed finite alphabets with the same positive-probability outcomes throughout an open interval about $`t_0`$. Assume each cell probability is differentiable at $`t_0`$.
For outcome $`z`$, let $`p_z=p_{t_0}(z)`$ and let $`d_z`$ be the derivative of its probability at $`t_0`$. Require $`|d_z|\le Lp_z`$ for $`L\ge0`$. The score $`s(z)`$ equals $`d_z/p_z`$ when $`p_z>0`$ and zero elsewhere. The independent observations $`Z_0,\ldots,Z_h`$ have distribution $`p=p_{t_0}`$, and the sum includes the anchor $`Z_0`$. The score here is the derivative of the log probability at a supported row. Define $`G_h`$ as the statistic times the sum of the row scores. A particular supported block has probability equal to the product of its row probabilities. The product rule differentiates one factor at a time. Dividing each derivative by that factor leaves the original product times the sum of scores. Other blocks have probability zero throughout the interval. Sum over finitely many blocks to get

```math
G_h=B_h(\alpha)\sum_{r=0}^{h}s(Z_r),\qquad
\left.\frac{d}{dt}\mathbb E_{p_t^{\otimes(h+1)}}[B_h(\alpha)]\right|_{t=t_0}
=\mathbb E[G_h].
```

For the next bound require the target distribution to have zero derivative. In other words, sum $`d_z`$ over all cells with any one target value. The answer must be zero for each such value. Require also that the signed local MGW values on the support equal the sums of atoms at and below the respective rules throughout the interval. The operation of summing a function over the rules at and below each rule is the zeta transform $`\mathcal Z_{\mathrm{lat}}`$.
The row $`c_\alpha`$ of the inverse matrix has one coefficient per rule $`\beta`$, so
$`\sum_\beta c_\alpha(\beta)(\mathcal Z_{\mathrm{lat}}f)(\beta)=f(\alpha)`$ for every node function $`f`$.
Set $`q_{z,\beta}=P_{p_{t_0}}(E_\beta(z)\cap\{T=t_z\})`$ and
$`C_\alpha(p)=\sum_\beta|c_\alpha(\beta)|\sum_{z:p_z>0}p_z/q_{z,\beta}`$.
The atom derivative exists and satisfies

```math
\left|\left.\frac{d}{dt}\theta_\alpha(p_t)\right|_{t=t_0}
-\mathbb E[G_h]\right|\le\frac{2LC_\alpha(p)}{h+1}.
```

**Why the factor two?** Fix one rule $`\beta`$. For each anchor use $`a,q,v`$ from Section 7.1 under $`p_t`$, with a prime for the derivative at $`t_0`$. The signed cumulative error averages $`R_h(a)-R_h(q)+R_h(v)`$ with weights $`p_t(z)`$. Terms from differentiating the last remainder vanish since $`v'=0`$. Terms from differentiating its weights sum to zero after grouping by target.

Write $`m=h+1`$. The log formula minus the finite series gives $`R'_h(x)=-(1-x)^h/x`$. For $`0<x\le1`$ we have $`mx(1-x)^h\le1`$ because $`m`$ terms of the geometric sum with powers from zero to $`h`$ each have at least its final value. Hence $`|R'_h(x)|\le 1/(mx^2)`$. Integrate from $`q`$ to $`a`$ to get $`0\le R_h(q)-R_h(a)\le(1/q-1/a)/m`$.

For one supported anchor the derivative of the weight therefore costs at most $`Lp_z(1/q-1/a)/m`$ in absolute value. Summing the cell derivative bound over the events gives $`|a'|\le La`$ and $`|q'|\le Lq`$. The two remaining derivatives cost at most $`Lp_z(1/a+1/q)/m`$. Adding the bounds cancels the terms in $`1/a`$. Sum $`2Lp_z/(mq)`$ over anchors. Apply the inverse row and bound its terms in absolute value to obtain the displayed result. All derivatives here are for a fixed alphabet and support.

Let $`H_h=\sum_{j=1}^h1/j`$ and $`H_0=0`$. Each of the two parts of the statistic lies between zero and $`H_h`$ since retained ranks never repeat. Thus $`|B_h|\le H_h`$. The mean row score is zero because all cell derivatives sum to zero. Independence makes the expected products of scores at distinct rows zero. For one row write $`\mathbb E[s^2]=\sum_z p_zs(z)^2`$. It follows that

```math
\mathbb E[G_h^2]\le(h+1)H_h^2\mathbb E[s^2]\le(h+1)H_h^2L^2.
```

Derivatives use nats per parameter unit.

**Use and boundary.** Finite latent maps and fixed-base encoders can provide a sampled score
without listing the probabilities of every possible output. The cost includes all $`h+1`$ row scores. For a small table of known probabilities direct differentiation may be simpler. A longer prefix lowers the stated derivative-bias bound
but does not establish lower variance, useful training, confidence coverage or stopping validity.

**Evidence and next reading.** Eleven targets have local Lean acceptance. Hosted replay and any
Rust/Python implementation remain separate. Read the [gradient paper](../audit/research/finite-prefix-mgw-gradient/EXPOSITION.md),
[PDF](../output/pdf/finite-prefix-mgw-gradient.pdf) and [theorem map](../audit/formal/lean-prefix-mgw-gradient/THEOREM_MAP.md).
The paper's consequence for mean squared error with independent blocks is handwritten, outside those eleven targets.

### 7.4 A support-changing MI cusp with zero cell tangents

Here a cell tangent is the derivative of a probability. A cusp means that the graph has distinct finite slopes from the two sides. Take binary random variables $`X,Y`$ with joint law $`p_t`$ indexed by a real number $`t`$. Write $`e`$ for the base of natural logarithms. For $`|t|<e^{-2}`$, set $`\varepsilon(0)=0`$ and
$`\varepsilon(t)=|t|/\log(1/|t|)`$ for $`t\ne0`$. Give each diagonal cell probability
$`(1-\varepsilon)/2`$ and each off-diagonal cell probability $`\varepsilon/2`$.
Both marginals stay fair and every cell tangent at zero is zero. Nevertheless,

```math
I_{p_t}(X;Y)-I_{p_0}(X;Y)=-|t|(1+o(1)).
```

To see this, $`\varepsilon(t)/|t|`$ tends to zero, which gives the zero cell derivatives. Given either bit, the other differs with probability $`\varepsilon`$. Thus the MI is $`\ln 2`$ minus the binary entropy of this error. For nonzero $`t`$ write $`b=\ln(1/|t|)`$. Then

```math
-\varepsilon\ln\varepsilon=|t|(1+\ln b/b),\qquad
0\le -(1-\varepsilon)\ln(1-\varepsilon)\le\varepsilon.
```

The last inequality follows by integrating $`1/(1-x)`$ from zero to $`\varepsilon`$ and bounding it by its endpoint value. Since $`b`$ grows without bound, the entropy divided by $`|t|`$ tends to one. This proves the display, where $`o(1)`$ tends to zero. The right derivative is $`-1`$ and the left derivative is $`+1`$, in nats per parameter unit.
There is no ordinary derivative at zero. The joint support changes there, so this example
violates the common-support premise of Section 7.3. For one source, the signed MGW atom is MI.
Every fixed finite-prefix mean is a finite sum of products of cell probabilities with fixed coefficients. The product rule gives derivative zero along this path. Convergence of those means
does not justify interchanging the limit and derivative.

**Use and boundary.** Checking only base-point cell tangents can miss first-order information
changes from entering support. This is a four-cell analytic obstruction, with no runtime or
learning-performance claim. The retained failed choice $`\varepsilon(t)=t^2`$ has MI derivative
zero. Support change alone therefore does not force a cusp.

**Evidence and next reading.** This is a handwritten negative example, with no accepted Lean
formalization or executed-fixture evidence. Read the [full argument](../audit/research/support-change-mi-cusp/EXPOSITION.md)
and [PDF](../output/pdf/support-change-mi-cusp.pdf). It does not contradict a function-value
continuity theorem or show that common support is necessary for every differentiable path.

### 7.5 Target-copy identities and conditional-entropy bounds

Let the two sources $`S_1,S_2`$ and a residual variable $`U`$ have any joint distribution on finite alphabets. The target is $`T=(S_1,U)`$ at every outcome of positive probability. For any positive-probability source pair $`(x,y)`$,
write $`a=P(S_1=x)`$, $`c=P(S_2=y)`$ and $`j=P(S_1=x,S_2=y)`$. The joint-only contribution is called synergy. Write $`s(x,y)`$ for its signed local MGW value. At a supported target containing $`x`$, a source match on either input is certain given that target. The shared term is therefore $`-\ln(a+c-j)`$. Combining the four information terms gives

```math
s(x,y)=\log\frac{ac}{j(a+c-j)}.
```

To check this, at the observed target value let $`b`$ be the conditional probability of the second reading $`y`$. It is positive. The information values for the pair, first input and second input are respectively $`\ln(b/j)`$, $`\ln(1/a)`$ and $`\ln(b/c)`$. Subtract the last two from the first and add the shared term. The factor $`b`$ cancels. Average the result with weight $`j`$ over the supported pairs. This defines $`S`$.

The average $`S`$ depends only on the joint distribution of the two sources, even if the conditional distribution of the residual changes. The formal same-law comparison uses one common residual alphabet.
The local and averaged bounds are

```math
0\le s(x,y)\le\min\{\log(c/j),\log(a/j)\},\qquad
0\le S\le\min\{H(S_1\mid S_2),H(S_2\mid S_1)\}.
```

Indeed $`ac-j(a+c-j)=(a-j)(c-j)\ge0`$. This gives the lower bound. In the denominator $`a+c-j`$ is at least both $`a`$ and $`c`$. Replacing it by either gives the two upper bounds. The conditional entropy $`H(S_1\mid S_2)`$ is the average of $`-\ln(j/c)`$ over the occupied pairs. Exchanging the sources gives the average of $`-\ln(j/a)`$. The average of the minimum is at most either average. All sums use nats. This package does
not identify them with a separate entropy library. Fixing only source marginals is insufficient.

**Use and boundary.** The identity provides a diagnostic for finite probability distributions and a reference for a
separately mapped implementation. Evaluating it uses the declared source joint law. It does not
infer target copying from observed samples or turn synergy into added information or task value.
The source-copy condition must hold at every supported joint key, not only at one anchor.

**Evidence and next reading.** Eleven targets have local Lean acceptance. Complete replay
acceptance remains open because retained operational evidence is incomplete. Read the
[target-copy note](../audit/evidence/finite-target-copy-mgw-synergy.md), [PDF](../output/pdf/finite-target-copy-mgw-synergy.pdf)
and [replay record](../audit/formal/lean-mgw-target-copy/REPLAY_ACCEPTANCE.json).

### 7.6 Equal synergy, different added Shannon information

Let $`A,B,U`$ be mutually independent fair bits on one eight-outcome world. Keep target
$`Y=(A,B)`$ and existing source $`A`$ fixed. Compare adding $`U`$ with adding $`B`$. Write $`S`$ for the categorical MGW signed synergy of the displayed sources about $`Y`$, and $`I`$ for information. In either pair each occupied cell has $`a=c=1/2`$ and $`j=1/4`$. The ratio in Section 7.5 is $`(1/4)/[(1/4)(3/4)]=4/3`$. Conditional mutual information (CMI) measures the additional mean log score given the existing input. With $`A`$ known, $`B`$ is still fair. Observing $`U`$ leaves it fair. Observing $`B`$ removes that remaining uncertainty. Thus

```math
S(A,U;Y)=S(A,B;Y)=\log(4/3),\qquad
I(U;Y\mid A)=0,\quad I(B;Y\mid A)=\log2.
```

These are assigned probabilities on a finite set. No sampling assumption is needed. Write $`C`$ for the added source and $`\mathrm{Unq}_C`$ for its signed unique contribution. The full signed PID gives $`I(C;Y\mid A)=\mathrm{Unq}_C+S`$. The unique atom is $`-\log(4/3)`$ for $`C=U`$
and $`\log2-\log(4/3)`$ for $`C=B`$. Thus the synergy coordinate ties candidates whose added
Shannon information differs.

**Use and boundary.** Synergy alone cannot rank these candidates by added Shannon information.
CMI answers the declared added-information question. A prediction or
placement decision still needs its own model, cost and task evaluation. The MGW paper already
describes cancellation between signed atoms. The matched comparison and formalization do not
establish a discovery-priority claim or a result for another PID.

**Evidence and next reading.** Twenty-one targets have local Lean checks and a retained replay
using the same kernel implementation. A reusable public replay and fresh hosted formal
qualification remain open. Read the [fixed-world note](../audit/evidence/mgw-fixed-world-added-information-2026-09-09.md),
[PDF](../output/pdf/mgw-fixed-world-added-information.pdf) and [current publication status](../audit/formal/lean-mgw-fixed-world/PUBLICATION.md).

[Previous · 6](foundations-6.md) · [Foundations](../MATHEMATICAL_FOUNDATIONS_2026_11.md) · [Full PDF](../output/pdf/mathematical-foundations-reader.pdf)
