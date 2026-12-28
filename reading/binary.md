[Previous · Which parts of 103 statements were checked?](scope.md) · [Guide](../MATHEMATICAL_RESULTS_GUIDE_CURRENT.md) · [PDF pp. 238–245](../output/pdf/mathematical-results-guide-current.pdf) · [Next · Can a reduced command record survive a stale field?](recovery.md)

# What happens when an input stops varying?

Compute bounds for four contributions. Distinguish a binary input from one with more labels.

[Definitions and a worked example](start.md)

---

## How far can four atoms move when one input stops varying?

**F4 and F5.** Suppose a binary sensor always reports the same value after a fault. Keep the other reading and the original outcome on each row. Which contributions to information can change? The sum of the signed changes can hide cancellation. Add the absolute changes to see the total movement.

**Scope and notation.** Let $`X`$ be the retained bit, $`C`$ the bit to replace and $`T`$ any finite target. Start with any probability distribution $`p`$ on their triples. Form $`q`$ by setting $`C`$ to a constant. Keep the entire joint law of $`X,T`$. Even if $`T`$ was calculated from $`C`$, do not calculate it again. The comparison describes the recorded variables. It makes no prediction about how a physical fault would affect the target.

Use [categorical shared exclusions](https://arxiv.org/pdf/2002.03356v5) in nats. Write $`H`$ for entropy, the mean negative natural logarithm of the probability of the observed value. Conditional entropy averages that quantity under each supported conditioning value. Mutual information $`I`$ is the decrease in entropy on learning another variable. A vertical bar denotes conditioning. In the original law put

```math
h=H(C),\quad h_T=H(C\mid T),\quad i=I(C;X),\quad j=I(C;X\mid T).
```

For a supported row $`(x,c,t)`$, the matching event $`E`$ keeps rows with $`X=x`$ **or** $`C=c`$. Count each once. Let $`L`$ be the mean of $`-\ln p(E)`$ and $`M`$ the mean of $`-\ln p(E\mid T=t)`$ over original rows. Use row probabilities, including multiplicities. Both probabilities are positive because the query itself matches.

**Subtract lower contributions.** Order the four positions as shared, unique to $`X`$, unique to $`C`$, and joint only. The informative totals for the two single matches are $`H(X)`$ and $`h`$. For the pair the total is $`H(X,C)=H(X)+h-i`$. Subtract the shared term $`L`$ at each single match. Then subtract all three lower atoms once at the pair. Apply the same steps conditional on $`T`$ and average. The two vectors are

```math
\begin{aligned}
 \Pi^+(p)&=(L,H(X)-L,h-L,L-i),\\
 \Pi^-(p)&=(M,H(X\mid T)-M,h_T-M,M-j).
\end{aligned}
```

The signed vector is $`\Pi(p)=\Pi^+(p)-\Pi^-(p)`$. Compute the averages before taking absolute values. See the [original derivation and corrections](../output/BINARY_SXPID_ALLOCATION_BOUND_2026_10_13.md).

---

## What survives when the second source is constant?

In $`q`$ every row matches on $`C`$. Both mean negative logarithms of the match probability vanish. So do the entropy of $`C`$ and the information it adds to the first reading. **The pair can still have entropy.** Appending a fixed bit to $`X`$ keeps its distribution on a renamed set of labels. Thus $`H_q(X,C)=H_p(X)`$ and likewise conditional on the target. For a fair $`X`$ the pair retains $`\ln 2`$ nats of entropy.

Define $`R=L-M`$ for the original signed shared atom. The collapsed vector and the difference, original minus collapsed, are

```math
\begin{aligned}
 \Pi(q)&=(0,I(X;T),0,0),\\
 \Pi(p)-\Pi(q)&=(R,-R,h-h_T-R,R-i+j).
\end{aligned}
```

Here $`I(X;T)`$ is unchanged. Let $`D`$ be the sum of absolute values of the four entries in this difference. If $`C`$ was already constant, $`D=0`$. Otherwise ask how large $`D/h`$ can be.

**Why the source table is insufficient.** With two independent fair switches, a constant target gives $`D=0`$ because both component vectors agree. Set $`T=X`$ on the same switches. The opening example gives $`R=\ln(4/3)`$ and the four changes are $`R,-R,-R,R`$. Thus $`D=4\ln(4/3)`$. Both examples have the same source law. The first example has zero change in every atom. The second has zero change in total information but a change in every atom.

**Begin the upper bound.** Write $`A=h-i=H(C\mid X)`$ and $`B=h_T-j=H(C\mid X,T)`$. Outside the unique position of $`X`$, the informative entries sum to $`A+L`$ and the misinformative entries sum to $`B+M`$. These component entries are nonnegative. At those three positions the collapsed values are zero. Bound each absolute difference by the sum of its two parts. Keep the exact change at the remaining position.

```math
 D\le |L-M|+A+L+B+M=A+B+2\max(L,M).
```

The pooled event contains the match on $`C`$. Its negative log probability cannot exceed that of the match on $`C`$. This gives $`L\le h`$ and, conditionally, $`M\le h_T`$. Since $`0\le A,B,h_T\le h`$, we have $`D\le4h`$. We can improve this coefficient for binary inputs.

---

## Why two binary readings give a tighter bound

**F4.** Use any joint law of $`X,C`$, including a conditional law given a supported target. Write $`p_{xy}`$ for the probability of $`(X,C)=(x,y)`$ with $`x,y`$ in $`\{0,1\}`$. Let $`w_x,q_y`$ be the probabilities of these individual labels. Here $`q_y`$ is a marginal probability. Let $`u_{xy}=1-p_{1-x,1-y}`$ be the chance of matching either bit. Write $`F`$ for the mean negative log of this chance and $`J=F-I(C;X)`$. If $`C`$ is constant then $`F=I(C;X)=0`$. Otherwise every $`u_{xy}`$ is positive.

At an occupied cell of mass $`s`$, let $`v_1,v_2`$ be the masses of the two cells differing in just one bit. Then $`w_xq_y=(s+v_1)(s+v_2)=s u_{xy}+v_1v_2`$. Hence

```math
 J=\sum_{p_{xy}>0}p_{xy}\ln\frac{w_xq_y}{p_{xy}u_{xy}}\ge0.
```

By concavity of the logarithm, the mean of the logarithms is at most the logarithm of the mean. Add nonnegative terms for empty cells only **after** cancelling $`p_{xy}`$ in that mean. This gives $`J\le\ln Z`$ for $`Z=\sum_{x,y}w_xq_y/u_{xy}`$.

**Expand the four terms.** Write $`a,b,c,d`$ for the masses in order $`00,01,10,11`$. For example $`q_0/u_{00}=1-b/(1-d)`$. Subtract the corresponding fractions from one for all four cells and use $`w_0+w_1=1`$. Then $`Z=2-K_0-K_1`$ with

```math
\begin{aligned}
 K_0&=\frac{w_0a}{1-c}+\frac{w_1c}{1-a}
     =q_0^2+q_1\left(\frac{ab}{1-a}+\frac{cd}{1-c}\right),\\
 K_1&=\frac{w_0b}{1-d}+\frac{w_1d}{1-b}
     =q_1^2+q_0\left(\frac{ab}{1-b}+\frac{cd}{1-d}\right).
\end{aligned}
```

For the first line multiply by $`(1-a)(1-c)`$ and subtract $`q_0^2(1-a)(1-c)`$. Replacing $`w_0,w_1,q_0`$ by $`a+b,c+d,a+c`$ and $`d`$ by $`1-a-b-c`$ leaves $`(b+d)[ab(1-c)+cd(1-a)]`$. Exchange the two labels of $`C`$ for the second line. Thus $`Z\le2-q_0^2-q_1^2=1+2q_0q_1`$.

---

## Convert the bound to a fraction of entropy

Write $`\theta=q_1`$ and define the binary entropy $`h_2(t)=-t\ln t-(1-t)\ln(1-t)`$ for $`0\le t\le1`$, using $`0\ln0=0`$. Put $`\beta=\ln(3/2)/\ln2`$ and $`z=|1-2\theta|`$. Then $`1+2q_0q_1=(3-z^2)/2`$. To prove $`\ln(1+2q_0q_1)\le\beta h_2(\theta)`$, consider

```math
 g(z)=\beta h_2((1-z)/2)-\ln((3-z^2)/2).
```

Both endpoint values are zero. For $`0<z<1`$ put $`a(z)=\int_0^z(1-u^2)^{-1}\,du`$. Differentiation gives

```math
 g'(z)=a(z)[k(z)-\beta],\qquad k(z)=\frac{2z}{(3-z^2)a(z)}.
```

The logarithmic derivative of $`k`$ equals
$`(3+z^2)/(z(3-z^2))-1/[(1-z^2)a(z)]`$. It is negative. Indeed, integrating $`1+u^2/(1-u^2)`$ and bounding the second denominator from below gives

```math
 a(z)< z+\frac{z^3}{3(1-z^2)}
 \le\frac{z(3-z^2)}{(1-z^2)(3+z^2)}.
```

The last comparison reduces to $`-2z^4\le0`$ after clearing positive factors. Since $`a(z)/z`$ tends to one at zero and $`a(z)`$ diverges at one, $`k`$ decreases from $`2/3`$ to zero. Also $`0<\beta<2/3`$ since $`(3/2)^3<2^2`$. Thus $`g`$ first increases and then decreases. Its endpoint values give $`g\ge0`$.

**F5.** The binary result gives $`L-i\le\beta h`$. Apply it to each conditional table and average to obtain $`M-j\le\beta h_T`$. Now

```math
 A+2L=h+L+(L-i)\le(2+\beta)h,\qquad
 B+2M\le(2+\beta)h_T.
```

If $`L\ge M`$, add $`B\le h`$ to the first inequality. Otherwise add $`A\le h`$ to the second and use $`h_T\le h`$. Both cases in the bound for $`D`$ give $`D\le(3+\beta)h`$.

The simpler bound $`4h`$ still holds. The improvement uses the binary source alphabets, not a restriction to binary targets.

---

## Why a coefficient below three fails

Take a fair bit $`X`$ and an independent bit $`C`$ with probability $`p`$ of one, $`0<p\le1/2`$. Set the target $`T`$ to one exactly when the bits differ. In the following example $`p=1/4`$. The last column gives the counts among eight equally likely cases.

| $`X`$ | $`C`$ | $`T`$ | Count |
|---:|---:|---:|---:|
| 0 | 0 | 0 | 3 |
| 0 | 1 | 1 | 1 |
| 1 | 0 | 1 | 3 |
| 1 | 1 | 0 | 1 |

**Keep each row’s original target.** When we replace $`C`$ by zero, the target in the second row must still be one. Recomputing it would change the prediction question.

Write $`h=h_2(p)`$. Given either value of $`C`$, the target is fair. Given $`T`$, each bit determines the other. Thus $`i=0`$, $`j=h_T=h`$ and $`H(X\mid T)=h`$. In each conditional table both bits differ between the two occupied cells. The match therefore keeps just the observed cell and $`M=h`$. Without conditioning, the match excludes one cell with the opposite bit values. Its probability is $`p/2`$ for the excluded cell when $`C=0`$, and $`(1-p)/2`$ when $`C=1`$. Hence

```math
\begin{aligned}
 L&=-(1-p)\ln(1-p/2)+p\ln(2/(1+p)),\\
 \Pi&=(L-h,\ln2-L,h-L,L),\\
 \Pi_{\rm fixed}&=(0,\ln2-h,0,0).
\end{aligned}
```

The first three absolute changes are $`h-L`$ each, the fourth is $`L`$. Thus $`D/h=3-2L/h`$. Integration gives $`-\ln(1-p/2)\le p/(2-p)`$, so $`L\le p(1/2+\ln2)`$. Also $`h\ge p\ln(1/p)`$. Therefore $`L/h`$ tends to zero as $`p`$ decreases to zero.

Write $`K`$ for the smallest coefficient that works for every such binary source problem and finite target with $`h>0`$. This limit proves $`3\le K`$. The upper bound gives $`K\le3+\beta`$. At zero entropy the change is zero and the ratio is undefined. **Whether three suffices remains open.**

---

## Why seven labels and four labels answer different questions

A source table alone cannot determine the movement $`D`$. To describe how the target is related to the sources, fix the four-cell table $`P`$ of $`X,C`$. For each supported label $`t`$ let $`w_t`$ be its probability and $`P_t`$ the table conditional on $`T=t`$. Then $`\sum_t w_tP_t=P`$. Let $`F(P_t)`$ be the mean negative log probability of a match on either bit in table $`P_t`$.

**Preserve the changes exactly.** For each $`P_t`$ take its first three cell probabilities in order $`00,01,10`$, then $`H(C)`$, $`H(C\mid X)`$ and $`F`$ computed under $`P_t`$. The weighted means give the prior, $`h_T`$, $`B`$ and $`M`$. The fourth prior cell follows by subtraction from one. The prior gives $`h,i,L`$. Since $`j=h_T-B`$, the six means fix all four changes.

Prepend one to each six-entry column to get a vector $`v_t`$. With more than seven positive weights, linear dependence gives coefficients $`a_t`$, not all zero, with $`\sum_t a_t v_t=0`$. The first entry gives $`\sum_t a_t=0`$, so both signs occur. Set

```math
 s=\min_{a_t>0} w_t/a_t,\qquad w'_t=w_t-s a_t .
```

All new weights are nonnegative, at least one vanishes and all six means stay fixed. Repeat until at most seven labels remain. This keeps the changes but need not keep $`I(X;T)`$ or either original vector of atoms.

**Keep or increase the ratio.** For $`h>0`$ use just the four entries of each $`P_t`$ as columns. More than four positive weights again give a dependence. The column entries sum to one, so the coefficients again sum to zero. Move to the first zero weight in each direction. Both endpoints retain $`P`$ and hence $`h`$. Each change is an affine function of the weights. The sum of absolute changes is convex. The starting weights lie between the endpoints, so at least one endpoint has $`D`$ as large. Keep that endpoint and repeat.

Four labels therefore suffice for the supremum. This choice can change the three conditional means. Neither procedure is a rule for compressing a measured target. Each constructs a new joint law. In each comparison we still keep that law's own distribution of $`X,T`$. See the [earlier alternatives](../output/BINARY_SXPID_BOUND_ALTERNATIVES_2026_10_13.md).

---

## Which values can we check without rerunning the search?

The October search varied a four-label target subject to a **lower limit** on the entropy $`h`$. Its [program](../audit/evidence/math-stats-review-adjudication-2026-10-30/binary-constant-search.py.txt) reports cell probabilities to six decimal places. A small positive mass can appear as zero. The earlier conclusion that the best laws had an exact exclusive-or form is withdrawn.

**Construct a feasible law instead.** Use the two-bit family above with $`p=n/2^{32}`$ on $`0<p\le1/2`$. Find the first positive integer $`n`$ whose entropy meets the lower limit. The entropy increases on this half of its range since its derivative is $`\ln((1-p)/p)>0`$ in the interior. Check the preceding integer too. The ratio column rounds both the constructed value and the October result to three decimals.

| Limit in nats | $`n`$ | $`D/h`$ | Limit in nats | $`n`$ | $`D/h`$ |
|---:|---:|---:|---:|---:|---:|
| 0.600 | 1235285863 | 2.209 | 0.050 | 37421906 | 2.588 |
| 0.400 | 589624785 | 2.306 | 0.020 | 12572712 | 2.652 |
| 0.200 | 216918042 | 2.432 | 0.005 | 2547493 | 2.717 |
| 0.100 | 88070494 | 2.522 | | | |

For $`p=10^{-2},10^{-4},10^{-6},10^{-8}`$ the ratios round to 2.579, 2.766, 2.839 and 2.877. These eleven feasible values do not prove optimality.

**Check the decimals.** For a logarithm of a positive fraction below one, invert the fraction and negate the result. For $`x\ge1`$ write $`x=2^e y`$ with integer $`e\ge0`$ and $`1\le y<2`$. Use $`\ln x=e\ln 2+\ln y`$. For $`v=2`$ and $`v=y`$, put $`z=(v-1)/(v+1)`$. Integrate the geometric series for $`2/(1-z^2)`$ from zero to $`z`$. After the first 24 terms $`2z^{2k+1}/(2k+1)`$ for integers $`0\le k<24`$, the remaining sum lies between zero and

```math
 \frac{2z^{49}}{49(1-z^2)} .
```

Use positive rational endpoints for $`L,h`$. Divide the upper endpoint of $`L`$ by the lower endpoint of $`h`$ for the lower bound on $`3-2L/h`$. Exchange endpoints for the upper bound. Each interval lies inside its rounding cell. [Counts and arithmetic](../audit/research/result-map/binary/ratios.py) · [Results and controls](../audit/research/result-map/binary/REVIEW.md)

---

## What the binary bound cannot guarantee

**A tempting shortcut fails.** Recall that $`L`$ is the mean negative logarithm of the probability of matching either bit, $`h=H(C)`$ and $`A=H(C\mid X)`$. One might try to prove $`L\le h-A/2`$ so that uncertainty left in $`C`$ forces a gap. Take cell probabilities $`(1-p)/2,p/2,p/2,(1-p)/2`$ in order $`00,01,10,11`$, for $`0<p\le1/2`$. Both bits are fair and the probability that they differ is $`p`$. Then $`A=h_2(p)`$ and

```math
 L=(1-p)\ln\frac{2}{1+p}-p\ln(1-p/2).
```

We have $`h=\ln2`$. Drop the nonnegative last term of $`L`$ and use $`\ln(1+p)\le p`$. This gives $`0\le h-L\le p(1+\ln2)`$. But $`A\ge p\ln(1/p)`$. Thus $`(h-L)/A`$ tends to zero. No fixed positive multiple of $`A`$ works here.

**A prediction decision needs another test.** With the copied target the first switch still gives the answer. Losing the second changes the allocation even when the best prediction is unchanged. For fault detection, compare which clean reports and changed reports can coincide. A bound on the change of four atoms gives no failure rate or cost of a missed alarm.

## Rust implementation and computational cost

The [categorical Rust implementation](../crates/pid-core/src/sxpid.rs) computes mean atoms from observations. The default interface `stable::categorical::discrete_sxpid2_averaged_with_budget` uses two input columns and one target column. Its result uses finite precision. It does not certify the universal coefficient or implement the reduction of target labels.

With $`N`$ rows and $`k`$ target labels there are at most $`4k`$ occupied triples. A proposed ordered table needs $`O(N\log(k+1)+k)`$ operations and $`O(k)`$ stored counts. This estimate treats arithmetic as having fixed cost. The [eleven-law calculation](../audit/research/result-map/binary/PLAN.md) instead works on four occupied triples per law. Integer size matters. It uses no fitting, resampling or row expansion. No timing is reported. The arithmetic check is separate from the proof of the bound.

---

[Previous · Which parts of 103 statements were checked?](scope.md) · [Guide](../MATHEMATICAL_RESULTS_GUIDE_CURRENT.md) · [PDF pp. 238–245](../output/pdf/mathematical-results-guide-current.pdf) · [Next · Can a reduced command record survive a stale field?](recovery.md)
