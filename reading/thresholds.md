[Previous · When does the best action change?](decisions.md) · [Guide](../MATHEMATICAL_RESULTS_GUIDE_CURRENT.md) · [PDF pp. 68–78](../output/pdf/mathematical-results-guide-current.pdf) · [Next · How many neural inputs must stay together?](neurons.md)

# How many readings must match?

Compare accepting either input with requiring both. Check whether a threshold can reproduce the desired action.

[Definitions and a worked example](start.md)

---

## How many readings must match?

A controller checks the readings of four binary sensors. A check bit is one for an even number of ones and zero otherwise. The controller has the complete input. To test its table, ask it to estimate the check bit from stored cases. It accepts a case if at least a specified number of readings match the input. It predicts the more frequent label among the accepted cases. Does a stricter rule always help?

Use each of the 16 inputs once, with its correct label. The four input bits are independent and fair. At any query the numbers of cases that differ in zero through four places are $`1,4,6,4,1`$. An even number of differences preserves the label. For at least two matches, take distances zero through two. Seven of the eleven accepted cases give the correct label.

| Minimum matches | Accepted | Correct label in pool | Majority decision |
|---:|---:|---:|:---|
| 1 | 15 | 7/15 | Wrong |
| 2 | 11 | 7/11 | Right |
| 3 | 5 | 1/5 | Wrong |
| 4 | 1 | 1 | Right |

The match rule uses frequencies from the same table, including the query. This is a calculation on a known distribution. The check bit itself is a simple calculation. Counting ones solves the task perfectly. The table tests what a matching rule will do. Three matches can be worse than two. Every set of three inputs leaves an unknown fair bit. No such subset alone predicts the label.

**Source.** [Makkeh, Gutknecht and Wibral](https://arxiv.org/abs/2002.03356v5) (MGW) give the event, local score and averaging in equations (4), (6)–(8) and (17). Their Figure 3 and Table IV already give two-bit and three-bit parity examples. Their Figure 4 uses two specified pairs. Here each minimum uses **all** groups of that size.

**Contribution in pid-rs.** The next pages derive a rule for the sign of the mean score for every grouping under one explicit independence assumption. They also show when that sign fails to predict decision cost. These results concern categorical shared exclusions. No continuous density estimate or physical error rate enters the calculation.

---

## Which part of the match rule sets the direction?

Let $`n\ge2`$ count ordered categorical inputs. Write $`N=\{1,\ldots,n\}`$ for their indices, $`S`$ for the random input vector and $`T`$ for the target. All alphabets are finite. Use $`P`$ for their joint probability law and its marginals. For each proper subset of $`N`$, its **whole input vector** must be independent of $`T`$. It suffices to check each deletion of one coordinate. Summation gives all smaller cases. The inputs can depend on each other.

Fix a possible observation $`x`$ of positive probability $`w`$. A rule $`\mathcal A`$ is a nonempty family of nonempty subsets of $`N`$, none containing another. Call these subsets groups. Event $`A`$ occurs if a case agrees with $`x`$ on every coordinate of at least one group. Count each case once. Put $`u=P(A)\ge w`$. For each target label $`t`$ with prior probability $`\pi_t=P(T=t)>0`$, write $`p_t=P(T=t\mid S=x)`$ and $`q_t=P(T=t\mid A)`$.

A cover is a selection of groups whose union is $`N`$. Let $`K`$ be the number of covers with an odd number of groups minus the number with an even number. Write $`p,q,\pi`$ for the vectors of probabilities defined above. Put $`c=Kw/u`$. Then

```math
q_t-\pi_t=c(p_t-\pi_t).
```

**Proof.** Expand $`P(A,T=t)-\pi_t P(A)`$ by inclusion and exclusion. Each nonempty subfamily of $`j`$ groups gives sign $`(-1)^{j+1}`$. Its intersection requires agreement on the union of the groups. For a proper union the two terms cancel by independence. For a cover their difference is $`w(p_t-\pi_t)`$. Sum and divide by $`u`$.

**Earlier mathematics.** This integer is the coefficient of the product of all input indicators in the Boolean rule. [Marichal, Theorem 1](https://arxiv.org/abs/1401.0803v2) gives the expansion. It is also called signed domination in reliability theory. Each indicator is one when a coordinate matches and zero otherwise. The project relates this known coefficient to the MGW conditional probabilities. At this node the mean log gain is a **cumulative** value. Subtract the atoms of the strictly lower nodes to obtain the atom.

---

## From the coefficient to the log score

For any set $`B`$ of matching positions let $`h(B)`$ equal one if $`B`$ contains a group, zero otherwise. Then

```math
K=\sum_{B\subseteq N}(-1)^{n-|B|}h(B).
```

Expand $`h`$ by inclusion and exclusion. For a proper union choose an index outside it. Adding or removing that index pairs terms of opposite sign. Each cover contributes only at $`B=N`$. This gives the same integer. With all $`n`$ singleton groups, just one subfamily covers all inputs, so $`K=(-1)^{n+1}`$. If at least $`k`$ of $`n`$ positions must match, with $`1\le k\le n`$, then

```math
K=\sum_{j=k}^n(-1)^{n-j}\binom nj=(-1)^{n-k}\binom{n-1}{k-1}.
```

Substitute $`\binom nj=\binom{n-1}{j-1}+\binom{n-1}j`$ and cancel adjacent terms. Treat an out-of-range binomial coefficient as zero. The first term with lower index $`k-1`$ remains. See [Pascual-Ortigosa and Sáenz-de-Cabezón, Proposition 7.3](https://arxiv.org/abs/2611.35845v1). For four inputs the integers are $`-1,3,-3,1`$. For the three groups $`12,23,34`$ (digits give indices), only the two outer groups together and the triple cover all four. Thus $`K=0`$ despite coverage. That rule always reports the prior.

Define the **conditional mean gain** at the full input by $`g=\sum_{p_t>0} p_t\ln(q_t/\pi_t)`$ nats. Sum $`wg`$ over occupied inputs for the MGW mean. If the sole group is $`N`$, then $`q=p`$. Otherwise a proper match has positive probability and is independent of $`T`$, so every retained $`q_t`$ is positive.

For distributions $`v,z`$ define relative entropy $`D(v\Vert z)=\sum_{v_t>0}v_t\ln(v_t/z_t)`$ where $`z_t>0`$ on this support. The inequality $`-\ln y\ge1-y`$ for $`y>0`$ gives $`D(v\Vert z)\ge1-\sum_{v_t>0}z_t\ge0`$, with equality only at $`v=z`$. Thus the full group gives $`g=D(p\Vert\pi)`$ even when some $`p_t`$ vanish.

---

## The exact sign rule

For any other family, multiply $`cp=q+(c-1)\pi`$ by the vector of log ratios $`\ln(q_t/\pi_t)`$ and sum over labels. This gives

```math
c g=D(q\Vert\pi)+(1-c)D(\pi\Vert q).
```

If $`K<0`$, the gain is negative wherever $`p\ne\pi`$. If $`K=0`$, it is zero everywhere. If $`K=1`$, then $`0<c\le1`$ and the gain is positive wherever $`p\ne\pi`$. The same positive conclusion holds for $`K=2`$. For $`K\ge3`$ either sign of the average is possible.

**Why two is special.** For $`K=2`$ only $`c>1`$ needs work. Put $`d=c-1`$, so $`0<d\le1`$. The pool contains the full cell. Thus $`q_t\ge (w/u)p_t=cp_t/2=(q_t+d\pi_t)/2`$. The ratio $`z=q_t/\pi_t`$ is at least $`d`$. Define

```math
F(z)=(z+d)\ln z-(1+d)(z-1).
```

We have $`F(1)=0`$ and $`F'(z)=\ln z+d/z-d`$, so $`F'(1)=0`$. Twice differentiating gives $`F''(z)=(z-d)/z^2`$. It is positive above $`d`$. Thus $`F(z)\ge0`$ on the allowed interval, with equality only at one. Summing with weights $`\pi_t`$ cancels the linear term because both probability vectors sum to one. The result is $`cg\ge0`$, strict if $`q\ne\pi`$.

For $`K<0`$ and $`K=1,2`$ the corresponding mean sign is strict unless the entire input vector is independent of the target. Indeed positive weights multiply conditional means of one sign. In particular with one-match pooling the sign alternates with the number of inputs. At two, three and four fair independent bits with the parity target, the realized label gets probabilities $`1/3,4/7,7/15`$.

**A local exception.** Take two of these bits. Independently reverse their parity label with probability $`1/3`$. For a reversed label, the full input gives probability $`1/3`$. Each of the two other matching inputs gives $`2/3`$. The pool gives $`(1+2+2)/9=5/9`$. This exceeds the prior $`1/2`$. Such a case gives a positive log ratio even though the conditional mean is negative.

**Why the premise matters.** With three fair independent input bits, take the parity of the first two as target. Every single bit is uninformative. The only input omitted by the one-match rule is the complement of the query. It has the same target. Only three of seven matches give the true label despite $`K=1`$. The first two inputs together violate the required independence.

---

## When is it safe to act on the pooled probability?

Consider a common nonempty finite set of actions. Costs are finite real numbers depending only on action and target. Minimize expected cost separately at each observation. Fix an optimal action for the prior and one optimal for the forecast $`q`$. For any target distribution $`v`$, let $`L(v)`$ be the mean cost of the first action minus that of the second. Positive values favour acting on the forecast.

We have $`L(\pi)\le0`$ and $`L(q)\ge0`$. Use the same two actions throughout. Linearity gives

```math
cL(p)=L(q)-(1-c)L(\pi).
```

For $`c<0`$ the forecast action cannot reduce cost at this input. For $`0<c\le1`$ it cannot increase cost. This holds for every choice among optimal actions at a tie. For $`c=0`$ the same fixed tie rule gives identical actions. Two distinct actions tied at the prior can differ at a particular input. No strict conclusion holds for all costs.

**A positive log gain with a cost increase.** Use four bits. Match the first bit or at least two of the other three. The three pairs among the last three require at least two pairs to cover those indices. Include the first bit as well. This gives $`K=3-1=2`$. Take the 16 parity cases. Add six pairs of cases at $`0000`$, each pair having one of each target. Add seven such pairs at each input outside the pool for $`0000`$. Four inputs lie outside it. The new total is $`16+12+56=84`$. Proper marginal target proportions stay at one half.

A miss costs 23, a false alarm 27, a correct action zero. A reported probability $`r`$ favours action one when $`27(1-r)\le23r`$. Predict one at probabilities at least $`27/50`$. At $`0000`$ the true rate is $`7/13`$, below this threshold. The pool gives $`13/24`$, above it. Every other pool contains at least one of the enlarged outside cells, as proved next. Each pool originally had 12 cases. With at least 14 more, its forecast is at most $`1/2+1/26<27/50`$. Only $`0000`$ switches. The prior costs $`42\cdot23=966`$. The forecast costs $`35\cdot23+6\cdot27=967`$ despite the positive mean log gain.

---

## Why the two limits differ

Fix **any** family with $`K\ge2`$. Use one case at each binary input. Give it target one for even parity, zero otherwise. Call the number of cases in the pool at the all-zero input $`B`$. Flipping the query bits permutes the cube, so every pool has size $`B`$. The identity gives probability $`(B+K)/(2B)>1/2`$ for the true label. The mean log gain is positive and the rule beats a constant under equal costs.

Now increase the weight of the all-zero input to an odd integer $`W`$ by adding equal numbers of both targets. Also add $`H`$ such pairs at each input outside its pool. Every proper subset still gives prior one half. The pool at zero has size $`U=W+B-1`$. At zero the target counts differ by one. The identity multiplies this count difference by $`K`$ in the pool. The true and reported probabilities of one are $`1/2+1/(2W)`$ and $`1/2+K/(2U)`$.

Every other query has an enlarged outside input among its matches. Choose a position where the query is one. Some group contains that position because $`K\ne0`$. Copy the query on that group and put ones elsewhere. The zero positions are a proper subset of the chosen group. They cannot contain another group. This case matches the query and lies outside the pool at zero.

**Decision limit.** Choose $`W`$ large enough that $`KW>U`$. Place the action threshold strictly between the two rates at zero. Use it as the cost of a false alarm and its complement as the cost of a miss. For every other input the report differs from one half by at most $`K/(4H)`$, since its pool has at least $`2H`$ cases. Increase $`H`$ until every other report stays below the threshold. Only the zero input changes action. Acting costs more there. This proves that $`K\ge2`$ permits either ranking for a suitable distribution and loss.

**Scope.** The proof varies the distribution while keeping the groups fixed. A particular table can still have $`0<c\le1`$ at every input. An action chosen after recalibrating the report uses a different rule.

---

## When can the mean gain change sign?

Continue with $`K\ge3`$. At the zero input there is one more positive case than negative cases. Write $`a=K/U`$, where $`U`$ is its pool size. Increase $`W`$ so that $`0<a<1`$. Before division by the total case count, the contribution at zero is

```math
\ln(1+a)+\frac{W-1}{2}\ln(1-a^2)
\le a-\frac{W-1}{2}a^2.
```

One case gives the first term. Each balanced pair gives the logarithm of $`(1+a)(1-a)`$. Use $`\ln z\le z-1`$ for $`z>0`$. Denote the upper bound by $`b`$. It is negative if $`(K-2)(W-1)>2B`$, since $`U=W-1+B`$. An odd $`W=2B+3`$ suffices.

Each other input has one extra case with its parity label. For pool size $`m`$ this extra case contributes $`\ln(1+K/m)\le K/m`$. Balanced pairs can only decrease this sum. As $`m\ge 2H`$, choose the integer $`H`$ larger than $`(2^n-1)K/(-2b)`$. The total is then negative. This completes the proof for every fixed family with $`K\ge3`$.

**Check by hand.** Require two matches out of four. Then $`B=11`$, $`K=3`$. Take $`W=51`$ and $`H=2500`$. There are five outside inputs and $`16+50+5\cdot5000=25066`$ cases. The upper bound at zero is $`3/61-25(3/61)^2=-42/3721`$. The sum of the other contributions is at most $`45/5000`$. Their total is strictly negative. Equal input weights on the original cube gave a positive gain.

Each table has a finite alphabet. Empty input and target combinations are allowed. The sign of this cumulative value does not determine the sign of its atom after subtraction of lower terms. [Exact count checks](../audit/research/sensor-decisions/groups.py)

---

## Can the controller undo a poor forecast?

Take a binary target. Write $`p,q,\pi`$ here for the probabilities of label one given the full input, given its pool and before either observation. For nonnegative miss and false-alarm costs of positive sum, divide both by that sum. Call the resulting false-alarm cost $`t`$. At probability $`p`$, action one costs $`t(1-p)`$, action zero costs $`(1-t)p`$. Their difference is $`t-p`$. Choose one on equality.

**An increasing switch.** Let $`f(q)`$ be the chance of action one. Use only the number $`q`$ and fresh randomness independent of the case. Assume $`f`$ is nondecreasing. Let $`E`$ denote expectation over the input. When $`K<0`$, the pooled and full probabilities are on opposite sides of the prior. Hence

```math
(f(q)-f(\pi))(p-\pi)\le0,\qquad
E[f(q)(p-\pi)]\le0.
```

The second inequality uses $`E[p]=\pi`$. The mean cost is $`(1-t)\pi+E[f(q)(t-p)]`$. A rule with constant probability $`E[f(q)]`$ of action one costs no more. The mixture cost is a weighted mean of the two constant costs, hence at least their minimum. At $`t=\pi`$ the reverse rule, act for $`q\le\pi`$, achieves the full optimum. For $`K>0`$ the usual rule at $`\pi`$ achieves it instead.

**Choose one answer per report, in any order.** A constant nonzero $`c`$ allows exact recovery by $`p=\pi+(q-\pi)/c`$. In general, all finite target-based decisions survive precisely when all inputs with the same report have the same posterior. Sufficiency follows by minimizing at that posterior. For necessity choose a label on which two posteriors differ. A threshold strictly between the two probabilities requires opposite actions. Both inputs have positive mass. No single action or random mixture can achieve both optima. This is the finite decision principle behind [Blackwell comparison](https://arxiv.org/abs/1701.07602).

**Limit.** With $`c\ne0`$ and the prior known exactly, an absolute report error $`e`$ gives inversion error $`e/|c|`$. Knowing the prior alone need not suffice.

**If a single reading is informative.** For two inputs match either reading. Allow any law. For each row and column subtract $`\pi`$ times its probability from its joint probability with label one. Let $`D`$ at a pair be the sum of its row and column differences. Over the whole rectangle $`\sum D=0`$. At an occupied pair, counting the common cell once gives $`w(p-\pi)=D-u(q-\pi)`$.

Let $`r`$ be the stored probability, with $`|r-q|\le e`$. Put $`a=f(r)-f(\pi)`$. The saving over the best constant is at most the saving over the constant mixture above, now using $`E[f(r)]`$. Subtract the costs. The mixture saving is $`E[f(r)(p-\pi)]=E[a(p-\pi)]`$ since $`E[p]=\pi`$. Thus

```math
\sum_{w>0}aw(p-\pi)\ \le\ \sum_{\text{all pairs}}\max(D,0)+e\sum_{w>0}u.
```

Indeed $`a(r-\pi)\ge0`$ and $`|a|\le1`$. Hence $`-au(q-\pi)\le au(r-q)\le ue`$. Extend $`a`$ by zero at empty pairs. Then $`\sum aD=\sum (a+f(\pi))D`$, with multipliers in $`[0,1]`$. This proves the bound. Empty pairs matter. In the [thirty-case example](../audit/research/sensor-decisions/EXTENSION.md) every occupied pair has $`D\le0`$, yet an increasing rule saves one error. Act at reports of $`29/70`$ or higher. At equal costs it gives three misses and eleven false alarms. Either constant makes fifteen errors. The sum of the positive differences on the whole rectangle is $`4/30`$.

---

## Two controllers with identical signed information

Take two new populations A and B. These are separate from the 102-case comparison. Let $`X`$ be binary touch, $`Y`$ a four-level current reading and $`T`$ verified contact. Each population contains 24 equally probable cases. At the eight input pairs below, $`m`$ is the total count and $`s`$ the contact count. The first four entries use $`X=0`$, the next four use $`X=1`$. Within each row $`Y`$ runs from one to four.

```math
\begin{array}{c|rrrr|rrrr}
 &1&2&3&4&1&2&3&4\\ \hline
 m&2&2&2&4&2&2&6&4\\
 s_{\mathrm A}&2&0&0&3&0&2&4&1\\
 s_{\mathrm B}&2&2&0&1&0&0&4&3
\end{array}
```

There are twelve contacts. In each row and each column exactly half the cases have contact. The two-input rule accepts either match. If the pool has size $`d`$, the report is $`q=1/2-(s-m/2)/d`$ because $`K=-1`$. Add the row and column sizes and subtract $`m`$ once. This gives

```math
\begin{array}{c|rrrr|rrrr}
d&12&12&16&14&16&16&16&18\\
q_{\mathrm A}&5/12&7/12&9/16&3/7&9/16&7/16&7/16&5/9\\
q_{\mathrm B}&5/12&5/12&9/16&4/7&9/16&9/16&7/16&4/9
\end{array}
```

For instance in A at $`(1,2)`$ the pool contains $`14+4-2=16`$ cases and $`7+2-2=7`$ contacts. At $`(1,3)`$ it contains $`14+8-6=16`$ cases and $`7+4-4=7`$ contacts. The full probabilities are $`1`$ and $`2/3`$.

In both models the full probabilities $`0,1/4,2/3,3/4,1`$ occur on $`6,4,6,4,4`$ cases respectively. Thus every full-input optimum for a finite decision based on the target has the same mean cost. Neither input alone improves on the prior. All entropies of subsets of $`X,Y,T`$ agree across models. The proper margins coincide. For all three variables, add the same input entropy to the same average conditional target entropy.

---

## What is missing when we keep all four atoms?

In columns two and four switch the target label on each case in A. This pairs cases with B at the same input. It preserves the probability of each relevant event, namely the row, column, cell and union. It also preserves each event probability **given the paired realized label**. Rows and columns remain balanced. Cell counts at the corresponding labels agree. The union follows by inclusion and exclusion. Each label occurs twelve times.

For each event the two local MGW components are minus the natural logarithms of the event probability and its probability given the realized label. All eight numbers agree case by case. At each node subtracting lower components gives its atoms. Thus the whole vector of local components and signed values has the same distribution even together with the input, **if the target name is omitted**. Keeping the label changes this conclusion. A local score uses the probability of the label that occurs. A controller needs the probability of one specified label. At $`(0,2)`$ the forecast of contact is $`7/12`$ in A and $`5/12`$ in B. At decision time the eventual target is unknown.

Write $`R`$ for signed redundancy and $`J`$ for full mutual information in nats. At each cell use its own $`q,m,s`$ from the preceding table. Multiply these factors across cells to obtain

```math
e^{24R}=\prod(2q)^s[2(1-q)]^{m-s}=\frac{367653125}{4076863488}.
```

Replacing $`q`$ by $`s/m`$ gives $`e^{24J}=2^{12}`$. Use a factor of one at exponent zero. Both models give $`R\simeq-0.100248`$ nats. Each unique atom is $`-R`$ because the corresponding single input carries zero information. Synergy is $`J+R`$.

The [Williams–Beer minimum](https://arxiv.org/abs/1004.2515v1) gives zero redundancy. Each individual input distribution stays unchanged at each target. For the [Bertschinger and colleagues optimization](https://arxiv.org/abs/1311.2852v2), making the inputs jointly independent of the target preserves both required margins and gives zero conditional information. The minimum cannot be smaller. Both unique values and redundancy are zero. Neither calculation contains the contact counts within each stored report.

---

## Six report values can preserve less than five

Charge one unit per miss and four per false alarm. Correct actions cost zero. Predict contact from probability $`4/5`$ upwards. Compute the cost for each group of cases sharing one stored value. If it contains $`a`$ contacts and $`b`$ other cases, the best cost is $`\min(a,4b)`$. The full rule calls only at probability one. It gets four contacts right and misses eight in both populations.

In A, the report $`7/16`$ combines two contacts in two cases with four contacts in six. The separate cost is $`0+4=4`$. Together it is $`\min(6,8)=6`$. All other ties join equal posteriors. In B each report gives one posterior. For one increasing threshold, silence attains the prior minimum. The inequality for $`K<0`$ precludes a better result. Each minimum shown can be attained with only misses.

| Allowed observation and rule | A | B |
|:---|---:|---:|
| Full pair | 8 | 8 |
| Separate action for each exact report | 10 | 8 |
| One increasing threshold, including constant actions | 12 | 12 |
| Best constant | 12 | 12 |

For normalized false-alarm cost $`t`$, the extra total in A is $`\min(6(1-t),2t)-\min(4(1-t),2t)`$. This equals $`\max(0,\min(6t-4,2-2t))`$. Thus the loss is strict exactly for $`2/3<t<1`$. Divide by 24 for the mean. At equal costs both lookups make four errors. Directly using the report at one half gives eleven misses and nine false alarms in each model.

**What to store.** A has six different reports and B has five. In A even storing both pool counts leaves the harmful tie. One extra bit identifying which of the two inputs produced $`7/16`$ repairs it. If the interface can change, send the full posterior. Five symbols suffice and are necessary for all costs in either model. If costs are fixed and the action can be chosen before storage, one bit suffices. Rounding the reports to hundredths preserves the displayed lookup optima. At tenths both costs rise to twelve. Use nearest with ties to even. [Case and precision checks](../audit/research/sensor-decisions/matched.py)

The project adds the paired cases and their proof. A full labelled table decides all these comparisons directly.

---

[Previous · When does the best action change?](decisions.md) · [Guide](../MATHEMATICAL_RESULTS_GUIDE_CURRENT.md) · [PDF pp. 68–78](../output/pdf/mathematical-results-guide-current.pdf) · [Next · How many neural inputs must stay together?](neurons.md)
