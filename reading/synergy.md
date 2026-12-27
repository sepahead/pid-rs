[Previous · How many neural inputs must stay together?](neurons.md) · [Guide](../MATHEMATICAL_RESULTS_GUIDE_CURRENT.md) · [PDF pp. 87–98](../output/pdf/mathematical-results-guide-current.pdf) · [Next · Which errors can a change of names repair?](labels.md)

# The same contributions can lead to different alarms

Check the assumptions behind the symmetry result and test the loss of each action.

[Definitions and a worked example](start.md)

---

## Does more synergy mean fewer mistakes?

A recorder measures an input to a neuron and a second signal from its surroundings. Both take two values. Does positive synergy show that the neuron uses both? Should a controller pay to read both signals?

**A test by hand.** A sign takes either value $`+1`$ or $`-1`$. Take independent fair signs $`R`$ and $`C`$ for the input and context. Let the response be $`Y=R`$. For each pair, three of the four possible pairs match at least one sign. Two of these three give the observed response. Its probability rises from $`1/2`$ to $`2/3`$. The shared information under the categorical rule of [Makkeh, Gutknecht and Wibral (MGW), equations 6–8](https://arxiv.org/abs/2002.03356v5), is therefore $`\log_2(4/3)`$ bits. Count a pair that matches both signs only once.

**Terms and sources.** Partial information decomposition (PID) writes the mutual information between the pair and the response as four terms. Redundancy is the shared term. Each source gives redundancy plus its own unique term. Synergy is the remainder in the pair. All four terms here are averages. One bit is the information in the result of a fair coin. A base-two log gives bits. A natural log gives nats. To convert nats to bits, divide by the natural logarithm of two. In MGW a signed term can be negative. In the example the context alone gives zero information. Its unique term must be $`-\log_2(4/3)`$ bits. It adds nothing given the first input, so synergy is $`+\log_2(4/3)`$ bits. The first input already predicts perfectly.

[Finn and Lizier, Figure 6](https://doi.org/10.3390/e20040297), use a related example. The second sign disagrees with the response one quarter of the time. Here it disagrees half the time. The authors use a different definition. MGW apply their own definition to the quarter-error example in Table III. There the negative unique term cancels the positive synergy. [Bertschinger, Rauh, Olbrich, Jost and Ay (BROJA)](https://arxiv.org/abs/1311.2852v2) use constrained optimization. [Williams and Beer](https://arxiv.org/abs/1004.2515v1) take a minimum at each target value. [Kay and Graham, Theorems 1 and 2](https://arxiv.org/abs/2610.05360v1), give BROJA results for binary response models. These sources define the comparisons. The [project analysis](../audit/research/symmetric-response/README.md) below derives bounds, the direction of change and two decisions. It makes no claim to historical priority.

**What earlier results leave open.** The copy gives only one value. A nonzero difference there cannot tell us whether the difference has a fixed sign, can grow with either response contrast or must change a decision. We first keep the same response distribution while changing the information definition. We then compare two populations that have the same summaries. In each comparison we also use the actual table of input pairs and responses.

---

## Sharp bounds for a symmetric response

Write $`P`$ for probability and $`E`$ for expectation under one distribution. Define $`d`$ as MGW redundancy minus BROJA redundancy in bits. At fixed data the two single-input and the joint information values do not change with the definition. Subtract the three identities on the preceding page. The changes from BROJA to MGW are $`(d,-d,-d,d)`$ in the order redundancy, unique to $`R`$, unique to $`C`$, synergy.

**Theorem.** Suppose every triple $`(R,C,Y)`$ of signs has the same probability as its simultaneous reverse. Write $`q=P(R=C)`$. Let $`g=RC`$ indicate agreement $`+`$ or disagreement $`-`$. The respective probabilities are $`s_+=q`$ and $`s_-=1-q`$. For $`0<q<1`$, put $`a_g=E[RY\mid RC=g]`$. Then

```math
0\le d\le U(q),\qquad U(q)=-\sum_{g\in\{+,-\}}s_g\log_2[s_g(2-s_g)]\le\log_2(4/3).
```

At fixed $`q`$ the difference increases strictly with either $`|a_g|`$ when the other stays fixed. Zero occurs exactly when the response is independent of the pair. The upper value $`U(q)`$ occurs exactly for a copy of one sign or its negative. The largest $`U`$ occurs only at $`q=1/2`$. At $`q=0`$ or $`1`$ the difference is always zero.

**Proof.** Write $`r,c,y`$ for observed signs. In group $`g=rc`$, the product $`RY`$ equals $`+1`$ with probability $`(1+a_g)/2`$. Reversal splits each product's mass equally between its two triples. Thus

```math
 P(R=r,C=c,Y=y)=s_g(1+rya_g)/4 .
```

All three signs are fair. Independence of the response from the pair is equivalent to $`a_+=a_-=0`$. Put $`t_g=s_g a_g`$. Since $`C=gR`$ in the group, the two correlations with the response are $`u_R=E[RY]=t_++t_-`$ and $`u_C=E[CY]=t_+-t_-`$.

---

## Derive both measures from the same cells

Use natural logarithms and nats for this proof. For $`-1\le v\le1`$ let
```math
J(v)=\tfrac12[(1+v)\ln(1+v)+(1-v)\ln(1-v)],\qquad 0\ln 0=0.
```
For either source $`S`$, the chance of agreement with each given response sign is $`(1+u_S)/2`$. Divide by the marginal probability $`1/2`$. The likelihood ratios for agreement and disagreement are $`1+u_S`$ and $`1-u_S`$. Thus each response gives specific information $`J(u_S)`$. The function is even. Averaging the two equal specific information values gives the mutual information. The derivative $`J'(v)=\tfrac12\ln[(1+v)/(1-v)]`$ is positive on $`(0,1)`$.

Call a source with larger absolute correlation the stronger source. Either qualifies in a tie. BROJA minimizes joint information over distributions that keep both target–source tables. The chain rule gives the stronger information as a lower bound. Multiply the stronger sign by an independent sign whose mean is the weaker correlation divided by the stronger one. This ratio lies in $`[-1,1]`$. If both vanish, use a fair sign. The result has the required weaker table and adds zero information given the stronger one. The coupling need not keep the original input pair table. To check the construction, call the independent sign $`D`$ and the strong source $`S`$. Then $`E[DSY]=E[D]E[SY]`$ gives the desired correlation and $`E[DS]=0`$. With fair signs this specifies the entire target–source table.

BROJA redundancy is the sum of the two single information values less that minimum. It equals the smaller information. The Williams–Beer minimum gives the same answer here. Put $`x=|t_+|`$ and $`h=|t_-|`$. The smaller of $`|t_++t_-|`$ and $`|t_+-t_-|`$ is $`|x-h|`$. Thus both give $`B=J(x-h)`$.

For MGW the matching event excludes only $`(-r,-c)`$. Its excluded mass is $`s_g/2`$. The excluded mass at response $`y`$ is $`s_g(1-rya_g)/4`$. Subtract the latter from $`1/2`$ and divide by $`1-s_g/2`$. The probability at the union is
```math
 P(Y=y\mid R=r\text{ or } C=c)=(1+ryz_g)/2,\qquad z_g=t_g/(2-s_g).
```

---

## Why either group can increase the difference

In one group write $`s,t,z`$ for $`s_g,t_g,z_g`$. Divide the union probability by the prior $`1/2`$ and average the log at the **observed** pair. The contribution $`L`$ is even in $`t`$ and satisfies
```math
 L(s,t)=\tfrac{s+t}{2}\ln(1+z)+\tfrac{s-t}{2}\ln(1-z)
       =tJ'(z)+\tfrac{s}{2}\ln(1-z^2).
```
Hence $`d\ln2=L(q,x)+L(1-q,h)-J(x-h)`$. For the first coordinate set $`s=q`$ and $`z=x/(2-s)`$. On $`0<x<s<1`$, we have $`0<z<x`$ and $`-1<x-h<1`$. Use $`J''(v)=1/(1-v^2)`$ and $`dz/dx=1/(2-s)`$. Differentiation gives
```math
 L_x(s,x)=J'(z)+\frac{x-sz}{(2-s)(1-z^2)}
         =J'(z)+\frac{2(1-s)z}{(2-s)(1-z^2)}.
```
Here $`L_x`$ denotes differentiation in the second argument. Divide the two ratios in the formula for $`J'`$. Since $`x-z=(1-s)z>0`$ and $`\ln(1+w)<w`$ for $`w>0`$,
```math
 J'(x)-J'(z)=\tfrac12\ln\!\left(1+\frac{2(1-s)z}{(1-x)(1+z)}\right)
          <\frac{(1-s)z}{(1-x)(1+z)}.
```
Now $`J'(x-h)\le J'(x)`$. Subtract the last bound. The numerator factor $`2(1-x)-(2-s)(1-z)`$ equals $`s-x`$. Therefore
```math
 L_x(s,x)-J'(x-h)>
 \frac{(1-s)z(s-x)}{(2-s)(1-z^2)(1-x)}>0.
```
Continuity and the mean value theorem cover the closed interval. Exchange the groups and use evenness of $`J`$ to obtain the other direction. The derivative vanishes at the origin. A strict increase between two different values does not require a positive derivative at every point.

A second check uses $`J''`$ directly. Write $`w=2-s`$. On $`[x/w,x]`$ the second derivative is at most $`1/(1-x^2)`$. Therefore $`J'(x)-J'(x/w)\le (1-s)x/[w(1-x^2)]`$. The extra derivative term exceeds this upper bound. After cancelling $`(1-s)x/w>0`$, the required inequality is $`2w/(w^2-x^2)>1/(1-x^2)`$. Its numerator after subtraction is $`ws-(2w-1)x^2\ge 2s(1-s)^2>0`$.

---

## Locate both equality cases

We have $`0\le x\le q`$ and $`0\le h\le1-q`$. Each pair of magnitudes in the rectangle is possible because the two group means can vary independently in $`[-1,1]`$. Strict increase gives a unique minimum in these coordinates, at $`(0,0)`$. There $`L`$ and $`J`$ vanish. The unique maximum is at $`(q,1-q)`$. Each group then has $`|a_g|=1`$. The four pairs of signs for $`(a_+,a_-)`$ give exactly $`Y=R,-R,C,-C`$. Substitution gives
```math
\begin{aligned}
 L(s,s)&=s\ln[2/(2-s)],\\
 J(2q-1)&=q\ln(2q)+(1-q)\ln(2(1-q)),\\
 U(q)\ln2&=-\sum_g s_g\ln[s_g(2-s_g)] .
\end{aligned}
```

To maximize over $`q`$, put $`f(s)=-s\ln[s(2-s)]`$. Then
$`f''(s)=-1/s+1/(2-s)+2/(2-s)^2`$. Write $`v=q(1-q)`$. Adding the two derivatives gives
```math
 (\ln2)U''(q)=f''(q)+f''(1-q)
     =\frac{-4+12v-2v^2}{v(2+v)^2}<0
```
because $`0<v\le1/4`$. Symmetry gives the unique maximum at $`q=1/2`$. Each factor $`s_g(2-s_g)`$ is then $`3/4`$. When $`q=0`$ or $`1`$ the two inputs determine each other. On the support the union equals either single match. The redundancies agree and no conditioning on an absent group is needed. This completes the proof.

**What did the computer prove?** [Four Lean declarations](../audit/research/symmetric-response/SymmetricChecks.lean) check the swap, strict increase in each coordinate and the corner inequalities with both equality conditions for the real formula. The probability interpretation, optimization over $`q`$ and decisions are written arguments. [Types and terms](../audit/research/symmetric-response/Terms.txt) · [Replay](../audit/research/symmetric-response/replay.py)

---

## Count mistakes before interpreting synergy

Each wrong answer costs one unit and a correct one costs zero. For an observed pair the mean of $`Y`$ is $`r a_g`$. Choose the more likely sign. Either answer works at equality. The minimum error probability for the pair is
```math
 \sum_g s_g(1-|a_g|)/2=(1-x-h)/2=(1-\max(|u_R|,|u_C|))/2.
```
The last equality follows from $`\max(|t_++t_-|,|t_+-t_-|)=x+h`$. The better single input has exactly this error. A specified weaker input can do worse.

![In the symmetric model, moving right or up increases the difference in redundancy. For equal error costs the pair always ties the best single input.](../assets/figures/symmetric-response.png)

[![Zoom in](../assets/zoom.svg)](https://raw.githubusercontent.com/sepahead/pid-rs/main/assets/figures/symmetric-response.png) In the symmetric model, moving right or up increases the difference in redundancy. For equal error costs the pair always ties the best single input. [Original figure](../audit/research/symmetric-response/figures/symmetric-response.svg)

The union has the same decision because $`z_g`$ has the sign of $`a_g`$. But it shrinks every nonzero conditional mean. Log loss is the negative logarithm of the probability assigned to the actual answer. For $`0<q<1`$ and a response dependent on the pair, the true pair probabilities have strictly smaller expected log loss. The saving is the joint information less MGW redundancy. It is an average of relative entropies between the true and pooled response distributions.

The weaker source has zero unique information under BROJA and $`-d`$ bits under MGW. The latter can coexist with positive synergy. These terms describe a particular assignment of information. They cannot establish that the neuron uses the context or that an extra sensor reduces mistakes.

---

## The same BROJA atoms can conceal an alarm

Let a false alarm cost four units and a miss cost one. Correct actions cost zero. If $`p`$ is the chance of $`Y=+1`$, an alarm costs $`4(1-p)`$ in expectation. Silence costs $`p`$. Sound the alarm when $`p>4/5`$. Use silence at equality.

Keep reversal symmetry and fix $`t_+=1/4`$, $`t_-=1/8`$. Vary $`q`$ in $`(1/4,7/8)`$. Both target–input tables stay fixed since $`u_R=3/8`$, $`u_C=1/8`$. Their maximum positive-response probabilities are $`(1+u_R)/2=11/16`$ and $`(1+u_C)/2=9/16`$, so the best single rule always stays silent. The mean cost is $`1/2`$.

Let $`F(q)`$ be the information in the pair in bits and $`M(q)`$ the MGW redundancy in nats. The likelihood ratio at the pair is $`1+rya_g`$. Thus
```math
 F(q)=\big[qJ(t_+/q)+(1-q)J(t_-/(1-q))\big]/\ln2,\quad
 M(q)=\sum_g L(s_g,t_g).
```
With rounding to six decimal places, substitution gives
```math
\begin{array}{c|cc}
 q & F(q)\ \text{in bits} & M(q)/\ln2\ \text{in bits}\\
 0.500&0.117144&0.063067\\
 0.796&0.116973&0.062547\\
 0.797&0.117240&0.062535
\end{array}
```
For each logarithm of $`v>0`$ put $`w=(v-1)/(v+1)`$. Integrate the geometric series for $`2/(1-w^2)`$ from zero to $`w`$. The sum $`2\sum_{j=0}^{15}w^{2j+1}/(2j+1)`$ has absolute remainder at most $`2|w|^{33}/[33(1-w^2)]`$. Here $`|w|<1/2`$, including for $`\ln2`$. The [rational check](../audit/research/symmetric-response/check.py) encloses each result inside its displayed rounding interval. By continuity some $`0.796<q_*<0.797`$ satisfies $`F(q_*)=F(1/2)`$. The equality needs this root. Rounding can break it.

---

## Which observations distinguish the two cases?

BROJA and the Williams–Beer minimum give identical four-term decompositions across the two distributions. All three information values with the target agree. The MGW values differ. To see this, differentiate $`L(s,t)`$ at fixed $`t`$ with $`z=t/(2-s)`$ and $`dz/ds=z/(2-s)`$. This gives
```math
 \frac{\partial L}{\partial s}=\tfrac12\ln(1-z^2)
               +\frac{2(1-s)}{2-s}\frac{z^2}{1-z^2}.
```
For $`0.796\le s\le0.797`$ and $`t=1/4`$, we have $`0<z<1/4`$. The coefficient of $`z^2`$ in the second term is at most $`0.408/(1.203\cdot15/16)<1/2`$. Since $`\ln(1-z^2)\le-z^2`$, the derivative is negative. In the other group, $`0.203\le s\le0.204`$ and $`t=1/8`$. Now $`2(1-s)/(2-s)>1/2`$. The inequality $`\ln(1-z^2)\ge-z^2/(1-z^2)`$ makes the derivative positive. Both log bounds follow by integrating $`1/(1-v)`$ from $`0`$ to $`z^2`$. The second mass decreases as the first increases. Thus $`M(q_*)<M(0.796)<M(1/2)`$.

![The point and interval in each row are conditional probabilities of a positive response. Only the second case permits an alarm.](../assets/figures/contextual-cost.png)

[![Zoom in](../assets/zoom.svg)](https://raw.githubusercontent.com/sepahead/pid-rs/main/assets/figures/contextual-cost.png) The point and interval in each row are conditional probabilities of a positive response. Only the second case permits an alarm. [Original figure](../audit/research/symmetric-response/figures/contextual-cost.svg)

---

## Is a price of 0.003 units worthwhile?

At $`q=1/2`$ the largest conditional probability of a positive response is $`3/4`$. No pair calls for an alarm. At $`q=q_*`$ only $`(R,C)=(+1,-1)`$ crosses the threshold. In fact, its probability of a positive response is $`p_*=[1+1/(8(1-q_*))]/2>4/5`$. The other pair with $`R=+1`$ gives $`[1+1/(4q_*)]/2<4/5`$. The reversed pairs give the complements.

The alarm cell has probability $`(1-q_*)/2`$. Multiply this by the difference in expected cost between silence and an alarm. The saving per case is
```math
 \frac{1-q_*}{2}(5p_*-4)=\frac5{32}-\frac34(1-q_*)
      \ \in\ (0.00325,0.00400).
```
This covers a price of $`0.003`$ per case only in the second population. The calculation assumes the buyer knows which population applies and pays before seeing the readings. The pair is available at decision time if purchased. Costs are the same in both populations. A buyer who can ask for the second input after seeing the first faces another problem.

**A simpler comparison.** Keeping the two target–input tables and the joint information loses the distinction. Adding MGW redundancy separates these two specified alternatives. So does recording $`q`$. Under the symmetry assumption the three pairwise tables recover every cell. From a complete table one can compute action costs directly.

**Do not use the union as the true probability.** Its disagreement coefficient is $`t_-/(1+q_*)<1/8`$. The agreement coefficient is at most $`1/4`$. The pooled forecast stays below $`4/5`$. Using the number directly misses the alarm. The four exact pooled numbers are distinct here, so a separate lookup can recover the pair. Rounding can remove that option.

---

## A check on the symmetry assumption

Keep each sign fair and all three pair tables fixed with $`0<q<1`$. Write $`\tau=E[RCY]`$. The product $`(1+rR)(1+cC)(1+yY)/8`$ indicates the observed triple. Take its expectation and expand. The probability of that triple is
```math
 P(r,c,y)=\tfrac18[1+(2q-1)rc+u_Rry+u_Ccy+\tau rcy].
```
The symmetry holds exactly when $`\tau=0`$. In group $`g=rc`$, put $`a_g=(u_R+g u_C)/(2s_g)`$, $`b_g=g\tau/(2s_g)`$ and $`k_g=s_g/(2-s_g)`$. The true mean is $`m=r a_g+b_g`$. The mean at the reverse pair is $`-r a_g+b_g`$. Thus $`|a_g|+|b_g|\le1`$ is necessary and sufficient in each group. Excluding the reverse gives the pooled mean $`v=k_g(r a_g-b_g)`$.

The expected log ratio at the pair is $`\phi(m,v)=[(1+m)\ln(1+v)+(1-m)\ln(1-v)]/2`$ in nats. Let $`M(\tau)`$ be its mean, with weight $`s_g/2`$ per pair. Negating both $`r`$ and $`\tau`$ shows that this mean is even. Write $`b=b_g`$ and $`k=k_g`$. Then $`dm/db=1`$, $`dv/db=-k`$, and
```math
 -\frac{d^2\phi}{db^2}=\frac{2k}{1-v^2}
       +\frac{k^2}{2}\left[\frac{1+m}{(1+v)^2}+\frac{1-m}{(1-v)^2}\right]\ge2k .
```
Here $`|m|\le1`$ and $`|v|\le k<1`$. Multiply by $`(db/d\tau)^2=1/(4s_g^2)`$ and sum with the stated weights. Since $`M'(0)=0`$, two integrations give
```math
 M(0)-M(\tau)\ge\frac{\tau^2}{4}\sum_g\frac1{2-s_g}
 =\frac{3\tau^2}{4[2+q(1-q)]}.
```
The BROJA redundancy stays fixed. The difference strictly decreases with $`|\tau|`$ on any nontrivial feasible interval.

---

## A changed sign and a changed purchase

Set $`q=1/2`$, $`u_R=1/4`$ and $`u_C=0`$. BROJA redundancy is zero. At symmetry $`M(0)>0`$. The true pair forecast bounds $`M(0)`$ above by $`J(1/4)\le1/30`$ nats since $`J(0)=J'(0)=0`$ and $`J''\le16/15`$ on $`[0,1/4]`$. At $`\tau=1/2`$ the decrease is at least $`1/12`$ nat. Thus the difference becomes negative. Averaging $`|r a_g+b_g|`$ over $`r`$ gives $`\max(|a_g|,|b_g|)`$. Pair error falls from $`3/8`$ to $`1/4`$. The joint information also changes.

**Can all the average terms agree and the purchase still differ?** Here are two other populations. Reverse all three signs to go from A to B. Each sign is fair, so the three pair tables are unchanged. Reversal permutes the terms of every average MGW score. The BROJA constraints and Williams–Beer inputs agree. Joint information agrees. All four averages for each definition therefore agree across A and B.

![Two populations with matching pairwise tables and average decompositions. The marks give all 128 outcomes.](../assets/figures/equal-information.png)

[![Zoom in](../assets/zoom.svg)](https://raw.githubusercontent.com/sepahead/pid-rs/main/assets/figures/equal-information.png) Two populations with matching pairwise tables and average decompositions. The marks give all 128 outcomes. [Original figure](../audit/research/symmetric-response/figures/equal-information.svg)

For the fixed positive label, a false alarm costs four units and a miss one. The largest single-input probabilities are $`23/32`$ and $`19/32`$. The pair saves $`6/64=3/32`$ per case in A and zero in B. A price of $`1/16`$ is worthwhile only in A. The joint counts settle this. No list of the stated averages can do so.

---

## Rust implementation and computational cost

These are constructed populations. There are two categorical inputs and one categorical response, each with two possible values. The joint support has at most eight cells. No data splitting, training, resampling or fitted probabilities enter the calculation. The examples describe decisions under known distributions. They do not measure costs in a deployed controller.

**Exact checks.** [The counting program](../audit/research/symmetric-response/check.py) uses the product of the likelihood ratios, each raised to its integer cell count. For $`n`$ equal-weight cases, its logarithm divided by $`n`$ gives the mean. Comparing products of fractions avoids rounding the means before comparing signs. For the finite grid, assign nonnegative integer weights to the four pairs of reversed triples. Their sum ranges from 1 through 12. This gives $`\binom{16}{4}-1=1819`$ tables before removal of proportional duplicates. The test keeps all of them. The real-variable proof supplies the comparisons between grid points.

**Compiled comparison.** Use the stable [categorical](../crates/pid-core/src/sxpid.rs) and [minimum](../crates/pid-core/src/discrete_pid.rs) routes. The Rust functions are `stable::categorical::discrete_sxpid2` and `stable::imin::imin_pid2` in `pid_core`. No experimental feature is required. The Python calls take three integer columns of shape $`n`$ by one. The comparison checks the four signed MGW atoms and four Williams–Beer values in nats for each table. There is no BROJA optimizer in this test. The derivation on page 89 gives its value here.

For these fixed alphabets, counting takes linear time in $`n`$. The count tables have constant size. Expanding the rows takes linear space. Exact product bit lengths can grow with the number of cases. The largest example uses 4,000 rows. The comparison is an offline check with an absolute tolerance of $`2\cdot10^{-14}`$ nats for each compiled value. A missing dependency, refused input, resource failure, cancellation or incomplete run supplies no result. There is no timing claim. See [the reproduction record](../audit/research/symmetric-response/README.md).

---

[Previous · How many neural inputs must stay together?](neurons.md) · [Guide](../MATHEMATICAL_RESULTS_GUIDE_CURRENT.md) · [PDF pp. 87–98](../output/pdf/mathematical-results-guide-current.pdf) · [Next · Which errors can a change of names repair?](labels.md)
