[Previous · Can one brain image supply the labels of another?](scans.md) · [Guide](../MATHEMATICAL_RESULTS_GUIDE_CURRENT.md) · [PDF pp. 167–183](../output/pdf/mathematical-results-guide-current.pdf) · [Next · Can we trust the sign of a very small value?](precision.md)

# Applications, faults and backup sensors

Compare additional readings at the same cost. Separate absent measurements from wrong measurements.

[Definitions and a worked example](start.md)

---

## Which applications matter most?

I rank a change to a working reader first, then a direct test of training in a feedback loop. Next come storage, faults and checks on the numbers. These ranks express a judgement. No study establishes a performance record.

**1. Recover a command.** The [CREBAIN study](../audit/research/wrist-command/RESULTS.md) led to a check against complete recordings. No mixed steps appeared. Allow one of four groups to change on export. In 186 possible rows, the last five command bits left 48 conflicting pairs. Another five-bit label left none. See J6–J8 and pages 246–268. For [two worlds](../audit/research/wrist-command/FEEDBACK.md) see G8 and pages 306–325.

**2. Test the controller.** With [sensor gaps](../audit/research/spiking-readout/RESULTS.md), two rules made 552 and 580 imitation errors on the same 3,240 decisions. In control the first gave worse position error at all 12 starts. The mean root mean square errors were 2.561 and 2.472 metres. A sign rule gave 2.257. Minimizing the G2 bound and counting errors selected the same rule in training. See G14–G15 and pages 269–305.

**3. Decide what to store.** In [one zebrafish recording](../audit/research/recorded-imaging/README.md), 51 of 64 comparisons allowed recovery of all fitted actions from whole numbers alone. Three worked with tenths alone. Both worked in four. Neither worked in six. G13 explains why the test is needed.

**4. Specify the fault.** With [office faults added](../audit/research/fault-tolerant-shared-exclusions/EXPOSITION.md), pooling compatible rows won 39 of 40 log-loss comparisons with simple rules. The rule knew how many fields were selected. Eight intervals from 720-row blocks included zero. Rules using the fault mechanism beat pooling in 9 of 16 comparisons. A constant beat it in all four worst cases.

**5. Check spike delivery.** A [four-thread simulation](../audit/research/partition-agreement/README.md) delivered 250 distinct trains for 1,000 distinct inputs. Counting settles this. G2 helped with activity bits only.

**6. Keep both robot labels.** In [47 transfers](../audit/research/partition-agreement/robot/RESULTS.md) a one-to-one pairing lost 16. Predicting position without this restriction lost 11. G2 guaranteed at most 21 pairing errors from two averages.

**7. Check tiny values.** Exact products gave [four zeros](../audit/research/component-bounds/README.md) on room tables. See C5, A13 and pages 184–207.

**8. Score the extra bit.** In the [neuron simulation](../audit/research/dendritic-stimulus-resolution/README.md) on page 7, both fitted log losses fell at width 100. Both error counts rose. E2 splits the information gain.

**9. Retest a sensor.** Adding carbon dioxide to light helped the earlier [office forecast](../audit/evidence/occupancy-fixed-predictor-loss-decomposition-2026-09-10.md) and hurt the later one. All four extra correct calls later required calling ties occupied.

**10. Test recoding.** With [fewer stored values](../audit/research/source-coupling-compression/EXPOSITION.md) and refitting, log loss fell in the office and rose in the room. F7 concerns a change in explanation. Direct scores decide prediction.

---

## Should a platform pay for a second reading?

A second copy of the first reading adds no information if both always arrive. Now suppose that a second link sometimes works when the first link fails. A copy can then help. How much does it help, and which records would tell us?

Use one prediction time as the unit. A **source** is a reading. The **target** is the outcome to predict. A **mask** reports which readings arrived. A **forecast** gives a probability for each possible outcome. The **log loss** is minus the natural logarithm of the probability given to the observed outcome. Its unit is the nat. A smaller mean loss is better. The **Bayes risk** here is the smallest mean loss possible with the stated observations and the true distribution.

Take a fair binary target. Each of its two values has probability one half. Without any reading the best probability is one half, so the loss is $`\ln 2`$. With a copy of the target the loss is zero. Suppose the delivery pattern is independent of the target. For a second copy, multiply $`\ln 2`$ by the probability of receiving only the second reading. Two individual delivery rates do not give that probability.

[Makkeh, Gutknecht and Wibral (MGW)](https://arxiv.org/abs/2002.03356v5), equations (6)–(8) and (13), define categorical shared exclusions. They give a matching rule and information values. They do not specify which readings either predictor receives in this decision. The [project comparison](../audit/research/embodied-sensor-utility/EXPOSITION.md) specifies that experiment. The [new proofs](../audit/research/statement-proofs/README.md) connect the actual inverse of the matching rule to the two different values below. The saving can also be calculated directly from the complete table.

---

## Which probabilities minimise loss?

Let $`r`$ be the true probability distribution of a finite target and $`q`$ a proposed one. Both sum to one. Write $`S`$ for the labels $`y`$ with $`r(y)>0`$. Require $`q(y)>0`$ on $`S`$. Define entropy $`H(r)=-\sum_{y\in S}r(y)\ln r(y)`$ and the relative entropy

```math
D(r\Vert q)=\sum_{y\in S}r(y)\ln\!\frac{r(y)}{q(y)} .
```

For $`x>0`$, $`x-1-\ln x`$ decreases to zero at one and then increases, by its derivative $`1-1/x`$. Use $`x=q(y)/r(y)`$ and multiply by $`r(y)`$. The resulting inequality, summed over $`S`$, gives

```math
D(r\Vert q)\ \ge\ \sum_{y\in S}[r(y)-q(y)]
 =1-\sum_{y\in S}q(y)\ \ge\ 0 .
```

Equality requires the ratio to be one at every supported label and no forecast mass elsewhere. Those conditions also suffice. This is Gibbs' inequality. The [Lean proof](../audit/research/statement-proofs/Decision.lean) checks both directions. The original inequality is prior work.

For a supported label, $`-\ln q(y)=-\ln r(y)+\ln[r(y)/q(y)]`$. Multiply by $`r(y)`$ and add. The loss is $`H(r)+D(r\Vert q)`$, with minimum $`H(r)`$ at $`q=r`$. This argument uses no PID.

Why require positive forecast probabilities? Against a fair bit, a forecast $`(1,0)`$ incurs infinite loss with positive probability. Lean defines both division by zero and the real logarithm at zero to be zero. Substituting these conventions without the support condition gives a spurious relative entropy of $`-(\ln 2)/2`$. The [adverse example](../audit/research/statement-proofs/extensions/MaskChecks.lean) checks this failure.

---

## What does an extra observation buy?

Each state $`k`$ of a finite set has mass $`p(k)\ge0`$, with total one. A state determines the target $`Y`$, an observation $`A`$ and another observation $`B`$. Each has a finite alphabet. For an observed value $`a`$ let $`p_a=P(A=a)`$. When $`p_a>0`$, the posterior $`r_a(y)=P(A=a,Y=y)/p_a`$ is the true probability after observing $`a`$. Ignore absent observations. For a forecast $`q_a`$ that satisfies the preceding support condition, group states by $`a`$. The loss identity gives

```math
L_A(q)=\sum_{a:p_a>0}p_a H(r_a)
       +\sum_{a:p_a>0}p_a D(r_a\Vert q_a).
```

The first sum is the conditional entropy $`H(Y\mid A)`$ and the minimum risk $`R(A)`$. A constant observation gives $`H(Y)`$. Mutual information $`I(Y;A)`$ is the mean logarithm of $`r_A(Y)/P(Y)`$, with the denominator evaluated at the observed target. Expanding the logarithm gives $`H(Y)-R(A)`$.

Write $`r_{a,b}`$ for the posterior after both observations. On a positive cell, divide $`r_{a,b}(y)`$ by $`r_a(y)`$. The mean log ratio is conditional mutual information. Subtraction gives

```math
R(A)-R(A,B)=I(Y;B\mid A)=I(Y;A,B)-I(Y;A).
```

The left side is nonnegative. One admissible forecast after both observations is to ignore $`B`$. If $`B`$ is a function of $`A`$ on the support, the two posteriors agree and the gain is zero. The [formal derivation](../audit/research/statement-proofs/Decision.lean) proves these classical identities. A fitted predictor can give a different result because its two relative entropy penalties can differ.

---

## What counts as a match?

Let $`X_1,\ldots,X_n`$ be finite readings, $`n\ge1`$. Write $`X`$ for their tuple. Fix a reference tuple $`x`$. A pattern $`e`$ is the set of indices where another tuple agrees with $`x`$. A group $`B`$ matches if $`B\subseteq e`$. A family $`\alpha`$ accepts the pattern if at least one of its groups matches. Mark this event $`E_\alpha(x)`$. Count each matching row once, even when two groups match.

Say $`\alpha`$ is below $`\beta`$, written $`\alpha\preceq\beta`$, when each group in $`\beta`$ contains a group in $`\alpha`$. Every pattern accepted by $`\beta`$ is then accepted by $`\alpha`$. Conversely, use each group of $`\beta`$ as the whole pattern. Implication on all patterns supplies the required group in $`\alpha`$. This also works for families of sets on an infinite index set. We use only finite sets in probability calculations.

An empty family matches nothing. A family containing the empty group matches everything. Neither is a PID node. A PID node is a nonempty family of nonempty groups, none strictly containing another. Such a family is called an **antichain**. For two nodes with both comparisons, start at a group of the first, choose a contained group of the second, then a contained group of the first. The first and last groups agree by the antichain condition. The middle group agrees too. Interchanging the families proves equality.

Event inclusion follows on any domain. Intersecting both events with the same target event preserves inclusion. Probabilities respect both inclusions. To recover the order from events, it suffices that every pattern occurs on the tested domain. On a full product with an alternate value for each reading, change precisely the coordinates outside the pattern. With two copies and a supported reference pair, neither single-coordinate change occurs on the support. The singleton rules can then agree there but differ elsewhere. [Order proof and hypotheses](../audit/research/statement-proofs/SourceOrder.lean)

---

## How is a signed atom obtained?

Fix a supported observation $`(x,y)`$ of the sources and target. At a node $`\alpha`$, set $`a=P(E_\alpha(x))`$, $`v=P(Y=y)`$ and $`j=P(E_\alpha(x),Y=y)`$. All three are positive because the observed cell contributes to each. The two MGW components are $`-\ln a`$ and $`-\ln(j/v)`$. Their difference is

```math
c_\alpha(x,y)=\ln\!\frac{j}{av}
 =\ln P(Y=y\mid E_\alpha(x))-\ln v .
```

The **atom** at a node is the amount left after subtracting the atoms strictly below it. To see why this gives a unique answer, order the finitely many nodes so that the smaller ones come first. One can sort by the number of nodes at or below each node. A strict comparison gives strict growth of this number. In that order compute

```math
\pi_\alpha=c_\alpha-\sum_{\beta\prec\alpha}\pi_\beta .
```

This construction gives $`c_\alpha=\sum_{\beta\preceq\alpha}\pi_\beta`$. Two solutions agree because at their first disagreement all earlier subtractions agree. The inverse uses linear operations, so it commutes with subtraction and finite weighted sums. Thus inverting the two components and subtracting gives the same signed atom as inverting the difference. Absent observations have zero weight.

Write $`\Pi_\alpha`$ for the mean signed atom. At the top node the only group is the set of all indices. Its event is $`X=x`$. The local ratio therefore gives the ordinary local mutual information. Averaging the lower sum at the top gives $`\sum_\alpha\Pi_\alpha=I(Y;X)`$. [Inverse](../audit/research/statement-proofs/OrderSum.lean) · [Component proof](../audit/research/statement-proofs/extensions/Components.lean)

---

## Which distribution enters each calculation?

The first MGW component uses only the source distribution. Write $`p_X(x)=\sum_y P(X=x,Y=y)`$. At fixed $`x`$, the event probability depends only on $`x`$ and $`p_X`$. Summing first over $`y`$ gives the mean informative term

```math
\sum_{x:p_X(x)>0} p_X(x)\left[-\ln
  \sum_{x'\in E_\alpha(x)}p_X(x')\right].
```

The inverse is fixed by the order. The same complete source distribution gives the same informative atoms even on different target alphabets. Individual source distributions alone do not determine the probability of a union. Conditional target probabilities enter the second component, so the argument does not fix a signed atom.

Now let $`Y=(T,V)`$ be a pair. For a supported row with target $`(t,v)`$ write $`E=E_\alpha(x)`$. Factor the joint probabilities in the local ratio.

```math
\frac{P(T=t,V=v\mid E)}{P(T=t,V=v)}
=\frac{P(T=t\mid E)}{P(T=t)}
 \frac{P(V=v\mid T=t,E)}{P(V=v\mid T=t)} .
```

All denominators are positive. Take logs, apply the same inverse to the three vectors indexed by nodes and average. Write $`\Pi_\alpha(T)`$ for the mean signed atom for target $`T`$. Then

```math
\Pi_\alpha(T,V)=\Pi_\alpha(T)+
\sum_{t:P(T=t)>0} P(T=t)\,\Pi_\alpha(V\mid T=t).
```

The last atom uses the distribution of the full source tuple and target conditional on $`T=t`$. Summing two unconditional contributions can count a fair bit twice when $`V=T`$. The [formal proof](../audit/research/statement-proofs/extensions/TargetChain.lean) checks this published target chain rule for a pair. The rule concerns signed values. It gives no calibration claim.

---

## A missing value differs from a wrong value

A sensor can send a wrong value without disclosing which field changed. In this example the platform receives a complete report $`r`$ with $`n`$ fields. Let $`s`$ be a possible clean tuple and $`D(r,s)`$ the set of fields where they differ. A node $`\alpha`$ tolerates a fault set $`F`$ when some group in $`\alpha`$ contains no index from $`F`$. Thus $`s`$ matches $`r`$ under the MGW rule if and only if $`\alpha`$ tolerates $`D(r,s)`$. An entire group must agree. Merely agreeing on one member of a group is insufficient.

For an integer $`f`$ from zero through $`n-1`$, take $`\alpha_f`$ to contain every group of size $`n-f`$. A surviving group exists exactly when at least $`n-f`$ fields agree. Equivalently, at most $`f`$ differ. The resulting set of possible tuples is a **Hamming ball** of radius $`f`$. Enlarging $`f`$ includes more possibilities or leaves the set unchanged. It need not improve the forecast.

Let $`E=E_\alpha(r)`$ be the set of matching clean tuples. The [project forecast](../audit/research/fault-tolerant-shared-exclusions/EXPOSITION.md) uses the clean distribution, with

```math
q_\alpha(y\mid r)=P(X\in E,Y=y)/P(X\in E).
```

If the true supported pair $`(s,y)`$ matches, the numerator is at least $`P(X=s,Y=y)>0`$. The denominator is positive and at most one. Dividing preserves this lower bound. If the true tuple falls outside the ball, a positive-mass ball can assign zero probability to its target. A ball of probability zero gives no forecast by this formula. The [proof](../audit/research/fault-tolerant-shared-exclusions/lean/FaultTolerantInformation.lean) supplies a support guarantee. Assigning probabilities to faults requires an additional model of how reports arise.

---

## How much information does that rule cost?

Evaluate the preceding rule on clean reports $`r=X`$. Use $`q_f`$ for the forecast from node $`\alpha_f`$. The local signed shared information is $`\ln q_f(Y\mid X)-\ln P(Y)`$ at the observed label. Its average is the **fault-tolerant value**

```math
\mathrm{FT}_f=H(Y)-\mathbb E[-\ln q_f(Y\mid X)] .
```

At radius zero the rule conditions on the entire observed tuple. Thus $`\mathrm{FT}_0=I(Y;X)`$. Subtract the sum of atoms below $`\alpha_f`$ from the sum below the top. Each common term cancels, leaving

```math
I(Y;X)-\mathrm{FT}_f=\sum_{\beta\not\preceq\alpha_f}\Pi_\beta.
```

The result also equals the mean relative entropy of the true conditional target probabilities against $`q_f`$. It is nonnegative by Gibbs' inequality. A specific signed summand can be negative. The formula evaluates the cost of using this forecast on clean data. It does not measure losses in the presence of actual faults.

For example, take three independent fair bits and let $`Y`$ be their parity, zero for an even sum and one otherwise. At each clean row, radii zero, one and two include $`1`$, $`1+3=4`$ and $`1+3+3=7`$ tuples. Flipping one bit changes parity. Flipping two preserves it. The true label thus has forecast probabilities $`1`$, $`1/4`$ and $`4/7`$. Divide each by the prior probability $`1/2`$ and take logs. The three **gains** over the prior are $`\ln2`$, $`\ln(1/2)`$ and $`\ln(8/7)`$. They fall and then rise. [Score proof](../audit/research/statement-proofs/FaultScore.lean) · [Component subtraction](../audit/research/statement-proofs/extensions/Components.lean)

---

## The added value of a second reading

For delivery failures let $`X_1,X_2`$ be two readings and $`Y`$ the target. For $`i=1,2`$ let $`M_i=1`$ indicate delivery and $`M_i=0`$ absence. Both predictors see $`M=(M_1,M_2)`$ and the first reading if present. Only the second also uses the second reading if present. Assume the pair $`M`$ is independent of the complete tuple $`(X_1,X_2,Y)`$. The bits may depend on one another.

Let $`p_{ij}=P(M_1=i,M_2=j)`$ for $`i,j`$ zero or one. Define $`\Delta`$ as the decrease in Bayes risk per prediction from using the second reading. Average over **all** predictions. In a pattern of positive probability the distribution of readings and target is unchanged. Patterns $`00`$ and $`10`$ give the same inputs to both predictors. In $`01`$ the first predictor has no reading. In $`11`$ both have the first. Thus

```math
\Delta=p_{01} I(Y;X_2)+p_{11}I(Y;X_2\mid X_1).
```

Let $`R,U_1,U_2,S`$ now denote the mean signed MGW atoms, in order from the shared node through the two unique nodes to synergy. The single-source informations are $`R+U_1`$ and $`R+U_2`$. Subtract the first from the sum of all four. This gives $`U_2+S`$ for the conditional information. Hence

```math
\Delta=p_{01}R+(p_{01}+p_{11})U_2+p_{11}S.
```

Write $`a=P(M_1=1)`$ and $`b=P(M_2=1)`$. If the bits are also independent of each other, $`p_{01}=(1-a)b`$ and $`p_{11}=ab`$, giving $`\Delta=b[(1-a)R+U_2+aS]`$. The [proof](../audit/research/statement-proofs/Availability.lean) builds both observations from the same joint distribution.

---

## Equal synergy can conceal a useless reading

Give eight triples of independent fair bits $`A,B,U`$ equal mass. Fix the target $`Y=(A,B)`$ and first reading $`X_1=A`$. Write $`\ell=\ln 2`$ and $`k=\ln(4/3)`$ in nats. Compare three options for $`X_2`$.

For $`X_2=U`$ or $`B`$, four rows match the first reading and four match the second. Two match both. The union contains six rows. Both rows with the observed target match the first reading. So the target probability in the union is $`2/6`$ against the prior $`2/8`$. The log ratio is $`k`$ at every query. This gives $`R=k`$ and $`U_1=\ell-k`$.

Alone, $`U`$ gives zero information and $`B`$ gives $`\ell`$. Subtract $`k`$ to get the second unique atom. The joint informations are $`\ell`$ and $`2\ell`$. Subtract the three lower terms from each. Both synergies equal $`k`$. For a copy $`X_2=A`$ the union has just four rows. The target probability there is $`2/4`$, so $`R=\ell`$ and all other terms vanish.

| Added reading | $`R`$ | $`U_1`$ | $`U_2`$ | $`S`$ | $`\Delta`$ |
|---|---:|---:|---:|---:|---:|
| Unrelated $`U`$ | $`k`$ | $`\ell-k`$ | $`-k`$ | $`k`$ | $`0`$ |
| Missing bit $`B`$ | $`k`$ | $`\ell-k`$ | $`\ell-k`$ | $`k`$ | $`0.9\ell`$ |
| Copy of $`A`$ | $`\ell`$ | $`0`$ | $`0`$ | $`0`$ | $`0.18\ell`$ |

For the last column take independent bits with $`a=0.8`$, $`b=0.9`$ and a mask independent of the triple. Only the second arrives with probability $`0.18`$ and both arrive with probability $`0.72`$. The gains are $`0`$, $`0.623832`$ and $`0.124766`$ nats to six decimals. [Same-target comparison](../audit/research/embodied-sensor-utility/EXPOSITION.md)

---

## Is a backup worth the price?

Keep the mask independent of the data. A second copy of a fair target bit saves $`p_{01}\ln2`$. Holding the two individual delivery probabilities $`a`$ and $`b`$ fixed leaves one free entry $`q=p_{01}`$. The other probabilities must be $`p_{11}=b-q`$, $`p_{10}=a-b+q`$ and $`p_{00}=1-a-q`$. Nonnegativity gives

```math
\max(0,b-a)\le q\le\min(b,1-a).
```

Conversely these four numbers sum to one and are nonnegative for every $`q`$ in the interval. This proves both endpoints are attainable. For $`a=4/5`$ and $`b=9/10`$, the probability of receiving only the second is between $`1/10`$ and $`1/5`$.

| Delivery example | $`p_{00}`$ | $`p_{01}`$ | $`p_{10}`$ | $`p_{11}`$ |
|---|---:|---:|---:|---:|
| Smallest backup value | $`5/50`$ | $`5/50`$ | $`0`$ | $`40/50`$ |
| Independent bits | $`1/50`$ | $`9/50`$ | $`4/50`$ | $`36/50`$ |
| Largest backup value | $`0`$ | $`10/50`$ | $`5/50`$ | $`35/50`$ |

For example, suppose an agreed cost conversion prices the second link at $`0.15\ln2`$ nats per prediction. Install it only if the expected saving exceeds that cost. It fails the test in the first case and passes in the other two. Choosing the independent model without checking joint delivery can change the decision.

With equal individual rates of one half, two links that always deliver together save nothing on adding a copy. Independent links give $`(\ln2)/4`$. [Exact examples](../audit/research/statement-proofs/extensions/MaskChecks.lean) · [Checked tables](../audit/research/statement-proofs/smt/enumerate.py)

---

## Even all pairwise delivery counts can agree

If delivery depends on the data, keep the same two predictors but compute information **within** each observed pattern. For a pattern $`ij`$ with $`p_{ij}>0`$, let $`P_{ij}`$ be the distribution of readings and target given that pattern. Omit absent patterns. The risk comparison gives

```math
\Delta=p_{01} I_{P_{01}}(Y;X_2)+p_{11} I_{P_{11}}(Y;X_2\mid X_1).
```

Take independent fair bits $`Y,U,V`$. Let $`X_1`$ be constant and $`X_2=Y`$. The first system has $`M=(U,V)`$. The second has $`M=(U,U\mathbin{\oplus}Y)`$, where $`\oplus`$ is addition modulo two.

For both systems every pair among $`M_1,M_2,Y`$ has two rows at each of its four possible values. In the first system the remaining bit is free. In the second, any two of these values determine the third and the unused bit $`V`$ is free. Even the entire distribution of $`M`$ agrees.

In the first system, before the second reading, the probability assigned to the true label is $`1/2`$ eight times. The product is $`1/256`$. Afterward it is one for four rows and $`1/2`$ for the rest. The product is $`1/16`$. Minus the logarithm of each product divided by eight gives the mean loss. The saving is $`(\ln2)/2`$.

In the second system the mask already tells both predictors that $`Y=M_1\mathbin{\oplus}M_2`$. Both products are one. The saving is zero. Checking independence one bit at a time misses the difference. [Count formulas](../audit/research/statement-proofs/smt/cases/posterior.smt2) · [Second calculation](../audit/research/statement-proofs/smt/enumerate.py)

---

## The total and the increment have different weights

Return to $`n`$ readings. Let $`M`$ now be the random subset of indices that arrive. All predictors know the same $`M`$. Suppose $`M`$ is independent of the complete data. For a fixed subset $`A`$ write $`X_A`$ for its tuple of readings in index order. Take the empty tuple to be constant. The saving $`J`$ from using **all** available readings compared with using **none** is

```math
J=\sum_{A\subseteq\{1,\ldots,n\}}P(M=A) I(Y;X_A).
```

For a node $`\alpha`$, let $`C_\alpha(A)`$ mean that some group in $`\alpha`$ is a subset of $`A`$. For nonempty $`A`$ this is exactly $`\alpha\preceq\{A\}`$. Because matching $`A`$ means matching its whole tuple, the mean value at that node is $`I(Y;X_A)`$. This property is called self-redundancy. Sum the atoms below the node to obtain this value. For empty $`A`$ the information and empty sum both vanish. Exchange the two finite sums. The coefficient on $`\Pi_\alpha`$ in $`J`$ is $`P(C_\alpha(M))`$.

Instead ask what reading $`i`$ adds. In the baseline withhold it even when delivered. Removal can destroy a complete group but cannot create one. Subtract the baseline sum from $`J`$. The saving $`\Delta_i`$ is

```math
\Delta_i=\sum_\alpha P\bigl(C_\alpha(M)\ \text{and}\
             \neg C_\alpha(M\setminus\{i\})\bigr)\,\Pi_\alpha .
```

Two always-present copies of a fair target bit give $`J=\ln2`$ and $`\Delta_2=0`$. Confusing these weights would justify buying a useless extra reading. The [project proof](../audit/research/statement-proofs/extensions/AvailabilityOrder.lean) uses signed atoms. Neither total requires an assumption about the sign of each atom.

---

## How can the wrong event pass a proof?

Four numbers with the correct sums are enough for the weighted identity. To see the limitation, write $`I_1,I_2,I_{12}`$ for the two single-source informations and their joint information. Choose **any** real number $`r`$. Set

```math
U_1=I_1-r,\quad U_2=I_2-r,\quad S=I_{12}-I_1-I_2+r .
```

Then $`r+U_2=I_2`$ and $`U_2+S=I_{12}-I_1`$ regardless of $`r`$. A proof of these sums cannot tell whether a program really computed MGW redundancy.

In an adverse version of the proof we changed “match either reading” to “match both readings” in both the event and the event with the target. We also supplied the true fact that the reference row matches both. The general saving formula still compiled. The new [two-source proof](../audit/research/statement-proofs/extensions/PairOrder.lean) identifies all four nodes, their matching events and their exact lower sets. It rejected the change at the two event equalities. [Actual diagnostics](../audit/research/statement-proofs/extensions/development/PairOrder.txt)

For a concrete difference, take two independent fair bits with target their sum modulo two. At the all-zero row the target probability is one half. Three rows match at least one source, but only one of those has target zero. The correct ratio is $`(1/3)/(1/2)=2/3`$. Requiring both selects just one row with target zero. Its ratio is $`1/(1/2)=2`$. The sign of the log ratio changes. All four reference rows give the same comparison. The lower sum alone misses even this sign change.

---

## Rust implementation and computational cost

These are finite population calculations. A row is a categorical source tuple and a target label. For $`n`$ sources with alphabet sizes $`d_i`$ and $`t`$ target labels, at most $`t\prod_i d_i`$ joint cells can be occupied. Ignore unoccupied cells when taking logarithms. A dense input table still needs space for them.

For two sources the existing Rust call is `discrete_sxpid2` in `pid_core::stable::categorical` with the default features. It takes three aligned integer columns with one entry per row. Encoding $`N`$ rows can use sorting with order $`N\log(N+1)`$ comparisons and linear storage. A direct scan of all matching pairs of $`s`$ occupied cells costs order $`s^2`$ tests for two sources. Here $`N=8`$ for the three candidates. The [project study](../audit/research/embodied-sensor-utility/EXPOSITION.md) distinguishes the library calculation from the proposed use of a controller.

The new proofs use real numbers. There is no new Rust predictor, automatic test of delivery independence or runtime guarantee. With $`n`$ sources one can compute a complete set of $`2^n-1`$ nonempty subset informations directly, or just those used by the observed masks and their baselines. Aggregating $`s`$ cells for one subset takes at most order $`ns\log(s+1)`$ coordinate comparisons by sorting, with order $`ns`$ storage. One can reuse the storage. The full PID can require many more nodes. Use it when the separate signed terms matter.

The [finite checks](../audit/research/statement-proofs/REVIEW.md) use exact integer counts and rational products. Their integer lengths grow with the number of predictions. They stop on missing cases, a changed input, a failed command or disagreement. No training, resampling, timing comparison or finite-precision error theorem is part of this proof.

---

## What exactly did the formal checks establish?

Lean checked the named declarations, including their assumptions. The two groups contain 98 and 68 theorem declarations. The first includes 12 from the earlier fault model. They contain many steps for one scientific conclusion. There are also 19 and 17 unnamed applications checked by the compiler. These are separate from the named declarations replayed by the kernel.

Two programs for satisfiability modulo theories (SMT), Z3 and cvc5, received the same 28 finite or algebraic questions. For each, the premises first admitted a solution. In 16 cases the solver found no solution with the claimed conclusion negated. In 12 cases there was a counterexample to a false alternative. Both programs returned these answers. They share the input translation. A second calculation enumerated all 65,536 ordered pairs of families on three coordinates, for example. It cannot prove the result for every dimension.

The [statement list](../audit/research/result-map/README.md) includes earlier mathematics. The [review](../audit/research/statement-proofs/REVIEW.md) specifies which clauses have matching proofs and where further correspondence is needed. A proof about real numbers need not hold for rounded results. A proof with independent delivery cannot establish that an actual system had this property. A later data set could change the application judgement.

A practical sequence is to record the full delivery pattern, compare the two predictors on identical cases, and inspect where the loss changes. Compare a copy at the same cost before adding a new type of measurement. The value of the decomposition here is in explaining the difference between signed contributions. It gives no evidence that a fitted PID controller beats a simpler one.

---

[Previous · Can one brain image supply the labels of another?](scans.md) · [Guide](../MATHEMATICAL_RESULTS_GUIDE_CURRENT.md) · [PDF pp. 167–183](../output/pdf/mathematical-results-guide-current.pdf) · [Next · Can we trust the sign of a very small value?](precision.md)
