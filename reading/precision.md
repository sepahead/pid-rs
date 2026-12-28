[Previous · Applications, faults and backup sensors](sensors.md) · [Guide](../MATHEMATICAL_RESULTS_GUIDE_CURRENT.md) · [PDF pp. 184–208](../output/pdf/mathematical-results-guide-current.pdf) · [Next · Which parts of 103 statements were checked?](scope.md)

# Can we trust the sign of a very small value?

Separate exact zero, uncertainty about rounding and the error from a finite sample.

[Definitions and a worked example](start.md)

---

## Can we trust the sign of a very small contribution?

A report gives a value of $`10^{-80}`$ nats for an information component. Is that evidence of a positive contribution? One answer is to print more digits. A stronger answer is to find out which terms must be zero before computing any logarithm. In four entries the recorded decimals were nonzero. Exact products gave zero in each case. All four entries came from the room study (UCI 864). None came from the office study (UCI 357). See pages 201–207 for the counts and checks.

**Definitions.** A pattern lists **all** the input positions at which a row agrees with the observation being explained. A rule is a list of alternative groups of positions. All positions within one group must agree. Any one group suffices. A rule **covers** a pattern if the pattern contains such a group. A contribution specific to one rule after subtracting contributions of the weaker rules is an **atom**. Here each atom has an informative component and a misinformative component. Subtract the second from the first to obtain the signed atom.

Use the categorical definition of [Makkeh, Gutknecht and Wibral (MGW), equations 6–8, 13 and 15](https://arxiv.org/abs/2002.03356v5). Their Theorem IV.3 and Proposition A.3 give nonnegativity and an alternating sum. Use natural logarithms for nats. Multiplying their bit values by $`\ln 2`$ gives the same units. The [project note of 11 October](../audit/archive/retained-worktree-fragments-20261113/payload/shared-pending-v1/output/POSITIVE_CATEGORICAL_COMPONENT_BOUNDS_2026_10_11.md.txt) identifies the individual pattern probabilities in that sum. They give a geometric way to check for zero. We derive it next.

The [new comparisons](../audit/research/component-bounds/README.md) go further. They show when a more complicated bound helps, give a strictly narrower interval using two moments, reduce three small cases to rational identities and prove how many series terms suffice after rescaling. They also show a limit. The narrower interval can still be less useful than a short series for a prescribed precision.

The question is numerical. Each answer concerns a given probability table. A recorded table does not give the true probabilities on new visits. None of these bounds measures sampling error or validates a continuous estimator.

---

## Which patterns decide the result?

Let $`I`$ be a nonempty finite set of source positions. Each source and the target $`T`$ take finitely many values. Fix a row $`z`$ with positive probability. Write $`z_i`$ for source $`i`$ and $`t`$ for the target in that row. For the informative component use the joint source distribution $`Q`$. For the misinformative one take $`Q`$ to be the distribution of the sources given $`T=t`$.

For a source row $`x`$, let $`A(x)=\{i\in I:x_i=z_i\}`$. For each subset $`B`$ of $`I`$, write $`m_B=Q(A=B)`$. The masses sum to one. In particular $`m_I>0`$. Use a nonempty family $`\alpha`$ of nonempty groups. Omit a group that strictly contains another in the same family. These families are the nodes of the order. The mass $`u`$ covered by $`\alpha`$ is the sum of $`m_B`$ over patterns containing at least one group of $`\alpha`$. Count each pattern once. Then $`u\ge m_I>0`$.

Write $`\beta\preceq\alpha`$ if every pattern covered by $`\alpha`$ is covered by $`\beta`$. The cumulative component $`-\ln u`$ is the sum of the component atoms at all nodes $`\beta\preceq\alpha`$. The inverse is unique. Start with the weakest node, then at each node subtract all the already determined contributions strictly below it.

Every subset of an uncovered pattern is uncovered. The empty pattern is uncovered. The full pattern $`I`$ is covered. List the maximal uncovered patterns as $`B_1,\ldots,B_k`$. Thus $`k\ge1`$. Maximal means that adding **any** remaining position gives a covered pattern. Put $`w_i=m_{B_i}`$. Form this list before examining which patterns have positive mass.

For example, with two sources and the rule requiring both, the maximal uncovered patterns are the two singletons. The empty pattern is uncovered too, but is contained in both. The rule accepting either source leaves only the empty pattern uncovered.

---

## A9. The localised inverse

Let $`p_*`$ be the component atom for $`\alpha`$ at $`z`$. In the following sum $`D`$ ranges over all subsets of the $`k`$ indices, including the empty set. Its size is $`|D|`$. Then

```math
 p_*=\sum_{D\subseteq\{1,\ldots,k\}}(-1)^{|D|}
             \left[-\ln\left(u+\sum_{i\in D}w_i\right)\right].
```

**Proof.** Consider the nonempty proper subsets of $`I`$ ordered by inclusion. An ideal contains every smaller member of this order whenever it contains a given member. The nonempty uncovered patterns form an ideal $`J`$. Conversely, given $`J`$, add the empty pattern to the uncovered set. The minimal remaining patterns form a node. Indeed, each remaining pattern contains a minimal one by finite descent. These assignments are inverse. A weaker rule has a smaller ideal.

Write $`F(J)`$ for the cumulative component of the node for $`J`$. Let $`\max J`$ be its maximal patterns. Test the candidate inverse

```math
 g(J)=\sum_{D\subseteq\max J}(-1)^{|D|} F(J\setminus D).
```

Sum $`g(K)`$ over ideals $`K\subseteq J`$. For a fixed ideal $`L\subseteq J`$, the terms in $`F(L)`$ come from adding to $`L`$ a subset of the minimal members of $`J\setminus L`$. Every predecessor of a deleted maximal member belongs to $`L`$. Conversely the added members are incomparable, and none lies below a member of $`L`$, so they can be deleted together.

If $`L\ne J`$ there are $`r>0`$ minimal choices. The coefficient is $`(1-1)^r=0`$. Only $`L=J`$ survives with coefficient one. This proves inversion. Each deleted pattern makes its disjoint cell newly covered, proving the displayed formula when $`J`$ is nonempty. For $`J`$ empty the inverse is $`-\ln u`$. Including the empty pattern gives one more term with $`\ln(u+w_1)=\ln1=0`$. Covering that pattern means accepting every row. An empty family would accept none.

---

## A9. An integral with one coordinate per pattern

For $`x>0`$ put $`f(x)=-\ln x`$. For each width $`w\ge0`$ define $`\Delta_w f(x)=f(x)-f(x+w)`$. These differences commute since translating by different widths commutes. Applying one difference per width at $`u`$ expands into precisely the alternating sum. From the fundamental theorem of calculus,

```math
 \Delta_w f(x)=-\int_0^w f'(x+y)\,dy .
```

Apply this identity $`k`$ times. All arguments lie in the compact interval from $`u>0`$ to $`u+\sum_iw_i`$, on which the derivatives are continuous. Induction gives $`f^{(k)}(x)=(-1)^k(k-1)!x^{-k}`$. Thus the two signs cancel and the result is

```math
 p_*=(k-1)!\int_0^{w_1}\cdots\int_0^{w_k}
             \frac{dy_k\cdots dy_1}{(u+y_1+\cdots+y_k)^k}.
```

The integrand is strictly positive. The box has zero volume exactly when some width is zero. This proves the zero criterion. It is often easier to check one missing pattern than to subtract nearly equal logarithms.

**How many widths?** Write $`n=|I|`$. The maximal patterns are pairwise incomparable under inclusion. In a uniformly random ordering of the positions, at most one maximal pattern is an initial segment. A specified pattern of size $`j`$ has probability $`j!(n-j)!/n!=1/\binom nj`$ to be that segment. The sum of these probabilities over the maximal patterns is at most one. The largest binomial coefficient is the central one, by taking successive ratios. Hence $`k\le\binom n{\lfloor n/2\rfloor}`$. This is [Sperner's bound](https://doi.org/10.1007/BF01171114) with [Lubell's argument](https://doi.org/10.1016/S0021-9800(66)80035-2). The rule accepting any $`\lfloor n/2\rfloor+1`$ matches attains it. Three sources need at most three widths. Four can need six.

---

## A10. Which component can vanish alone?

At every supported observation and every node, a positive misinformative atom implies a positive informative atom. The implication also holds for their joint-probability averages at each node.

**Proof.** Use the same rule and query for both components. The maximal patterns do not depend on the target distribution. For any pattern $`B`$ its source probability is at least

```math
 P(T=t)\,P(A=B\mid T=t).
```

The first factor is positive. If all the conditional widths are positive, all the unconditional ones are too. Apply A9. For the average, a positive weighted sum of nonnegative conditional components has a positive term at a supported row. Its informative component is positive and has the same positive weight.

The converse fails. Take a single fair source bit $`S`$ and set $`T=S`$. At either supported row the informative component is $`\ln2`$ and the misinformative component is zero. The implication also gives no ordering of sizes. Let $`T`$ be fair with $`P(S=0\mid T=0)=3/4`$ and $`P(S=0\mid T=1)=1/4`$. At $`S=0,T=1`$ the two values are $`\ln2`$ and $`\ln4`$ respectively.

**A second proof.** For $`0<u\le1`$ expand $`-\ln u=\sum_{j\ge1}(1-u)^j/j`$. The power is the chance that $`j`$ independent auxiliary draws all miss the event. For each draw list include all subsets of its matching positions. Take the union of these collections. If any draw matches every source, that list contributes zero to every node. Otherwise the minimal subsets outside the collection form a node $`\beta`$. The draws all miss $`\alpha`$ exactly when $`\beta\preceq\alpha`$. Group the nonnegative terms by $`\beta`$. Uniqueness of the inverse gives the component atoms. A list of positive conditional probability also has positive unconditional probability. This proof from the [third-source study](../audit/research/categorical-third-source-budget-sharpness/EXPOSITION.md) uses no independence of recorded rows.

---

## A11. How rare must a missing pattern be?

Write $`W=\sum_iw_i`$ and $`C=(k-1)!\prod_iw_i`$. Then

```math
 \frac{C}{(u+W)^k}\le p_*\le\frac{C}{u^k},
 \qquad p_*\le\min_i\ln(1+w_i/u).
```

**Proof.** On the box the denominator in A9 lies between $`u^k`$ and $`(u+W)^k`$. Integrate the two constant bounds to obtain the first interval, called the rectangle interval below.

For the other bound, let $`D_J(x)`$ be the result of applying the differences with indices in a nonempty set $`J`$ to $`-\ln x`$. The same integral gives $`D_J(x)\ge0`$ for every $`x>0`$. It needs no normalisation. Keep an index $`i`$ and remove any other index $`j`$ from $`J`$. Then

```math
 D_J(u)=D_{J\setminus\{j\}}(u)-D_{J\setminus\{j\}}(u+w_j)
       \le D_{J\setminus\{j\}}(u).
```

Continue until only $`i`$ remains. The last difference is $`\ln(1+w_i/u)`$. This proves the bound for every $`i`$.

A maximal uncovered mass that becomes small **relative to $`u`$** therefore forces the component to zero. A small absolute mass does not. Use two binary sources, a constant target and the rule requiring both. For $`0<\epsilon<1/3`$ take $`u=w_1=w_2=\epsilon`$, assigning the rest to no match. The component is

```math
 \ln\frac{(u+w_1)(u+w_2)}{u(u+w_1+w_2)}=\ln(4/3).
```

Instead use $`u=w_1=w_2=(1-\epsilon)/3`$ and give no match mass $`\epsilon`$. Even the ratio of this last mass to $`u`$ tends to zero, but this pattern is not maximal. The component stays $`\ln(4/3)`$. Finally set $`u=w_1=1/2`$ and $`w_2=0`$. The answer is zero. Deleting the missing pattern would incorrectly give $`\ln2`$.

---

## Which quantities do the bounds use?

**One component.** Let $`p_*`$ be the informative or misinformative component of one categorical MGW atom, in nats, at an observation of positive mass. Compute the pattern probabilities without conditioning for the informative part. For the other part condition on the observed target. Use $`u>0`$ for the mass covered by the rule. Use $`w_i`$ for the mass of the $`i`$th maximal uncovered pattern, for $`1\le i\le k`$ and $`k\ge1`$. The patterns are distinct and uncovered, so $`u+\sum_i w_i\le1`$. If any width is zero, return zero before taking ratios. Assume henceforth that all widths are positive.

Put $`C=(k-1)!\prod_i w_i`$. Let $`Z`$ be the sum of independent auxiliary variables $`Z_i`$, each uniform on $`[0,w_i]`$. The density on the box is $`1/\prod_i w_i`$. The integral therefore gives $`p_*=C\,\mathbb E[(u+Z)^{-k}]`$. Only the integration variables must be independent. Define the mean $`\mu`$, the centred sum $`\delta`$, the variance $`v`$ and the fourth central moment $`m`$ by

```math
 \mu=\tfrac12\sum_i w_i,\qquad \delta=Z-\mu,\qquad
 v=\mathbb E[\delta^2],\qquad m=\mathbb E[\delta^4].
```

Symmetry and independence give

```math
 v=\frac{\sum_i w_i^2}{12},\qquad
 m=\frac{\sum_i w_i^4}{80}
   +\frac{\sum_{i<j} w_i^2w_j^2}{24}
   =3v^2-\frac{\sum_i w_i^4}{120}.
```

Indeed, integrating the second and fourth powers on $`[-w_i/2,w_i/2]`$ and dividing by $`w_i`$ gives $`w_i^2/12`$ and $`w_i^4/80`$. Odd powers have mean zero. In the expansion of the fourth power each pair of squares occurs six times.

Write $`h=u+\mu`$, $`G=C/u^k`$ and $`J=C/h^k`$. The rectangle has upper endpoint $`G`$. Set

```math
 D_2=\frac{Ck(k+1)v}{2},\qquad
 D_4=\frac{Ck(k+1)(k+2)(k+3)m}{24}.
```

These are positive. Denote the second-order and paired fourth-order upper endpoints by $`U_2`$ and $`U_{4s}`$, respectively. Their formulas are

```math
 U_2=J+\frac{D_2}{u^{k+2}},\qquad
 U_{4s}=J+\frac{D_2}{h^{k+2}}+
 \frac{D_4}{2}\left(\frac1{u^{k+4}}+\frac1{(u+2\mu)^{k+4}}\right).
```

---

## When does a higher order help?

**A12. Choosing the upper endpoint.** Both endpoints bound $`p_*`$ from above. At fixed proportions of the positive widths, there is exactly one positive value of $`d=\mu/u`$ where $`U_{4s}=U_2`$. Below this value $`U_{4s}<U_2`$. Above it $`U_2<U_{4s}`$. For every such box,

```math
 \min\{G,U_2,U_{4s}\}=\min\{G,U_{4s}\}.
```

**Proof.** Put $`f(y)=(u+y)^{-k}`$. For a positive integer $`\ell`$ its derivative of order $`\ell`$ is $`(-1)^\ell k(k+1)\cdots(k+\ell-1)(u+y)^{-k-\ell}`$. Taylor's formula at $`\mu`$ through degree $`\ell-1`$ has remainder

```math
 \delta^\ell\int_0^1
 \frac{(1-t)^{\ell-1}}{(\ell-1)!}f^{(\ell)}(\mu+t\delta)\,dt .
```

For $`\ell=2`$ the odd term has mean zero and the derivative is at most $`f''(0)`$. Integrating the weight gives $`1/2`$. This gives $`U_2`$. For $`\ell=4`$ the constant and quadratic terms give $`J+D_2/h^{k+2}`$ after averaging and multiplying by $`C`$. The derivative $`f^{(4)}`$ is convex. At two opposite offsets its average is at most the average of its endpoint values on $`[0,2\mu]`$. To see this, replace each value by the line through the endpoints. The two line values average to the midpoint of the line. The deviations $`\delta`$ and $`-\delta`$ have the same distribution. Their fourth powers agree. Integrating the weight gives $`1/24`$, so this calculation gives $`U_{4s}`$.

Introduce positive constants that depend only on the width proportions,

```math
 B=\frac{k(k+1)v}{2\mu^2},\qquad
 c=\frac{(k+2)(k+3)m}{24v\mu^2}.
```

Put $`x=(1+d)^{-1}`$ and $`t=(1+2d)^{-k-4}`$. Divide the endpoints by $`G`$. Using $`h/u=1+d`$ gives

```math
 U_2/G=x^k+Bd^2,\qquad
 U_{4s}/G=x^k+Bd^2 x^{k+2}+Bc d^4(1+t).
```

Since $`d\cdot x=1-x`$, we have $`d\sum_{j=1}^{k+2}x^j=1-x^{k+2}`$. Consequently

```math
 U_{4s}-U_2=GBd^3\left[c d(1+t)-\sum_{j=1}^{k+2}x^j\right].
```

The bracket is continuous for $`d\ge0`$. The sum decreases strictly. The derivative of $`d(1+t)`$ is

```math
 \frac{(1+2d)^{k+5}+1-2(k+3)d}{(1+2d)^{k+5}}>0,
```

because the binomial expansion gives $`(1+2d)^{k+5}\ge1+2(k+5)d`$. The bracket starts at $`-(k+2)`$ and is positive for $`d>(k+2)/c`$. This proves the unique crossing and both strict inequalities since $`GBd^3>0`$ for $`d>0`$. Every ratio can occur. Give the full pattern mass $`1/(1+2d)`$, divide the remaining mass in the chosen proportions among the maximal uncovered patterns, and give all other patterns mass zero.

---

## Can a simpler upper bound win?

If $`U_2>G`$, the second-order endpoint cannot lower the minimum. Suppose $`U_2\le G`$. Then $`Bd^2\le1-x^k`$. Put $`H=c/B`$. We need $`H\le1`$ and $`2H\le1+2/k`$. For $`k=1`$ the moment formula gives $`m=9v^2/5`$ and $`H=9/10`$. For $`k\ge2`$ use $`m\le3v^2`$ to get

```math
 H=\frac{(k+2)(k+3)m}{12k(k+1)v^2}
 \le\frac{(k+2)(k+3)}{4k(k+1)}
 \le\frac{k+2}{2k}\le1 .
```

The middle step uses $`k+3\le2(k+1)`$. Now

```math
 1+2t/k-H(1+t)=(1-H)(1-t)+(1+2/k-2H)t\ge0 .
```

As $`0<x<1`$ and $`t<x^{k+1}`$, the geometric sum gives

```math
 \frac{2t}{k}(1-x^k)\le2t(1-x)
 < 2x^{k+1}(1-x)< x^k(1-x^2).
```

The last step uses $`2x<1+x`$. Thus

```math
 cd^2(1+t)\le(1+2t/k)(1-x^k)<1-x^{k+2}.
```

The endpoint difference above is strictly negative. Hence $`U_{4s}<U_2`$ whenever $`U_2\le G`$. This proves the minimum identity.

**Why the proportions matter.** In units of one count, take a covered mass of 3 and two widths with sum 10. Divide the three numbers by 13 for probabilities. In each case $`d=5/3`$, $`x=3/8`$ and $`t=(3/13)^6`$. Widths $`(5,5)`$ give $`c=1/3`$. Widths $`(1,9)`$ give $`c=427/1025`$. Substitution gives

```math
 \tfrac13 d(1+t)
 <\tfrac38+\left(\tfrac38\right)^2+
 \left(\tfrac38\right)^3+\left(\tfrac38\right)^4
 <\tfrac{427}{1025}d(1+t).
```

Thus the two Taylor endpoints exchange order. In both cases the rectangle is tighter still. An endpoint comparison does not measure the actual error of a point estimate.

---

## Which information about the widths helps?

**Keep two moments instead.** A moment of a variable is the mean of one of its powers. Put $`r=\mu/h`$ and $`q=(\delta/\mu)^2`$. Then $`0<r<1`$ and $`0\le q\le1`$. The first two moments of $`q`$ are $`a=v/\mu^2`$ and $`b=m/\mu^4`$. Define, for $`0\le y\le1`$,

```math
 F(y)=\tfrac12\big[(1-r\sqrt y)^{-k}+(1+r\sqrt y)^{-k}\big],
 \qquad H(y)=\int_0^1 F(yx^2)\,dx .
```

Here $`H`$ is a function of one number. We no longer use the ratio $`c/B`$ from the endpoint proof. Average the two offsets $`\pm\delta`$ in the box integral. Since $`u+Z=h+\delta`$, the result is $`p_*=J\mathbb E[F(q)]`$. The function $`H`$ averages $`F`$ over a uniform point in $`[0,1]`$ before the last expectation.

For a function $`f`$ on $`[0,1]`$ and two numbers $`A,B`$ with $`A^2<B<A<1`$, define two weighted sums. Put

```math
 x_-=\frac BA,\quad \lambda_-=\frac{A^2}{B},\qquad
 x_+=\frac{A-B}{1-A},\quad
 \lambda_+=\frac{B-A^2}{1-2A+B}.
```

The sums and the interval they define are

```math
 \begin{aligned}
 L(f,A,B)&=(1-\lambda_-)f(0)+\lambda_- f(x_-),\\
 U(f,A,B)&=(1-\lambda_+)f(x_+)+\lambda_+ f(1),\\
 \mathcal I(f,A,B)&=[L(f,A,B),U(f,A,B)] .
 \end{aligned}
```

For the functions used below the lower sum cannot exceed the upper sum. A multiple of the interval by a positive number means that we multiply both endpoints by that number.

**A13. Tighter bounds from two moments.** For the stated positive widths, $`p_*\in J\mathcal I(F,a,b)`$. If $`k\ge2`$ then $`p_*\in J\mathcal I(H,3a,5b)`$ and both endpoints of this second interval are strictly inside the first. For $`k=1`$ use the first interval. For any zero width use $`[0,0]`$. For rational masses all these endpoints are rational. Frequency-weighted averages preserve containment. Subtracting the intervals in reverse endpoint order encloses the signed atom.

---

## Why do two points on each side suffice?

**Proof.** *The two weighted sums.* The comparison for two given moments is classical. See [Denuit, Lefèvre and Shaked, Theorem 5.2](https://files.ele-math.com/articles/mia-01-56.pdf). Here is a direct proof. From the assumptions, $`0<x_+<A<x_-<1`$ and both weights lie strictly between zero and one. The first distribution puts weight $`\lambda_-`$ on $`x_-`$ and the rest on zero. Its first two moments are $`\lambda_-x_-=A`$ and $`\lambda_-x_-^2=B`$. For the second distribution observe that

```math
 (1-\lambda_+)(1-x_+)=1-A,\qquad
 (1-\lambda_+)(1-x_+^2)=(1-A)(1+x_+)=1-B .
```

It too has moments $`A,B`$. Thus the two sums give the same answer for every polynomial of degree at most two.

Suppose $`f`$ has three continuous derivatives on $`[0,1]`$ with $`f'''>0`$. For the lower sum put $`p=x_-`$ and $`e=0`$. For the upper sum put $`p=x_+`$ and $`e=1`$. Construct the quadratic

```math
 Q(y)=f(p)+f'(p)(y-p)+
 \frac{f(e)-f(p)-f'(p)(e-p)}{(e-p)^2}(y-p)^2 .
```

It gives the required endpoint and interior values and $`Q'(p)=f'(p)`$. If $`y`$ differs from both points, choose $`K`$ so that $`f(z)-Q(z)-K(z-p)^2(z-e)`$ vanishes at $`z=y`$. It already has a double zero at $`p`$ and a zero at $`e`$. Apply Rolle's theorem three times, counting the zero of the first derivative at $`p`$. At some interior point $`\xi`$ the third derivative is zero. Hence $`K=f'''(\xi)/6>0`$. The error at $`y`$ has the sign of $`y-e`$. Thus for $`e=0`$ the quadratic lies below $`f`$. For $`e=1`$ it lies above. For any distribution on $`[0,1]`$ with moments $`A,B`$, its expectation of $`Q`$ equals the corresponding two-point sum for $`f`$. Equality in either bound requires all the probability on its two points.

For $`F`$, the binomial series in $`r\sqrt y`$ retains only even powers. Specifically the coefficient of $`y^i`$ is $`\binom{k+2i-1}{2i}r^{2i}>0`$ for every integer $`i\ge0`$. For $`H`$ this coefficient is divided by $`2i+1`$. Both series converge for $`|y|<1/r^2`$ and $`1/r^2>1`$. Termwise integration and three differentiations on $`[0,1]`$ are valid. Both third derivatives are strictly positive, also at zero. The sum of the uniforms has a density that is positive in the interior of its range. Each interior value is the sum of interior points of the intervals, with a neighbourhood of choices for all but the last point. Hence $`q`$ has positive variance and takes values in $`(0,1)`$ almost surely. Therefore $`a^2<b<a<1`$, and the first comparison applies.

---

## What extra fact makes the second interval tighter?

*A random upper limit.* Suppose $`k\ge2`$. The density of the sum of two centred uniforms is proportional to the overlap length of two intervals as their centres separate. It is even, continuous, piecewise linear and nonincreasing on the positive half-line. It vanishes at the ends of its support. To add a centred uniform of half-width $`b_0>0`$ to a sum with such an even density $`f_0`$, take the average of $`f_0`$ over $`[x-b_0,x+b_0]`$. For $`x>0`$ its derivative is

```math
 \frac{f_0(x+b_0)-f_0(x-b_0)}{2b_0}\le0
```

because $`x+b_0\ge |x-b_0|`$. This preserves evenness, absolute continuity and zero endpoint values. Thus the density $`g`$ of $`|\delta|/\mu`$ on $`[0,1]`$ is nonincreasing and absolutely continuous, with $`g(1)=0`$.

Use the mixture argument in [Denuit, Lefèvre and Shaked, proof of Theorem 5.4](https://files.ele-math.com/articles/mia-01-56.pdf). First draw an upper limit $`R`$ in $`[0,1]`$. Then draw a uniform point on $`[0,R]`$. This is a mixture of uniform distributions. Choose $`R`$ with density $`-s g'(s)`$ for $`0<s<1`$. This density is nonnegative almost everywhere. Integration by parts gives total mass $`[-s g(s)]_0^1+\int_0^1g(s)\,ds=1`$. Let $`V`$ be independent and uniform on $`[0,1]`$. Conditional on $`R=s`$, the product $`RV`$ has density $`1/s`$ on $`[0,s]`$. Its density at $`0<x<1`$ is therefore

```math
 \int_x^1 (1/s)(-s g'(s))\,ds=g(x)-g(1)=g(x).
```

Consequently $`q`$ has the same distribution as $`R^2V^2`$. The second and fourth moments of $`V`$ are $`1/3`$ and $`1/5`$. Hence $`\mathbb E[R^2]=3a`$, $`\mathbb E[R^4]=5b`$ and $`\mathbb E[F(q)]=\mathbb E[H(R^2)]`$. The variable $`R`$ has a density, so its square has positive variance and lies strictly between zero and one almost surely. Thus $`(3a)^2<5b<3a<1`$. The second comparison applies. For $`k=1`$ the variable $`|\delta|/\mu`$ is itself uniform. A constant $`R=1`$ gives $`3a=5b=1`$. The second formula with its denominators cannot be used.

---

## Why is the improvement strict?

*Strict improvement.* Use each of the two proposed distributions with moments $`3a,5b`$ in place of $`R^2`$. Multiply its value by an independent $`V^2`$. The new variable has moments $`a,b`$. Each proposed distribution has positive probability at a strictly positive point. Multiplication by $`V^2`$ then gives a continuous part, which cannot be concentrated on the two interpolation points of either bound for $`F`$. Thus the two expectations of $`F`$ both lie strictly inside $`\mathcal I(F,a,b)`$. By conditioning they are the two endpoints of $`\mathcal I(H,3a,5b)`$. These endpoints are distinct since the actual $`R^2`$ also gives strict inequalities.

*Rational expressions.* To evaluate the functions put $`z=r\sqrt y`$. Giving the two powers in $`F`$ a common denominator and cancelling odd powers gives

```math
 F(y)=\frac{\sum_{2i\le k}\binom{k}{2i}(r^2y)^i}{(1-r^2y)^k}.
```

For $`k\ge2`$ and $`z>0`$, integrate $`(1\pm zx)^{-k}`$ in $`x`$ from zero to one. The two constant terms cancel. Thus

```math
\begin{aligned}
 H(y)&=\frac{(1-z)^{1-k}-(1+z)^{1-k}}{2z(k-1)}\\
 &=\frac{\sum_{2i+1\le k-1}\binom{k-1}{2i+1}(r^2y)^i}
 {(k-1)(1-r^2y)^{k-1}} .
\end{aligned}
```

In each sum $`i`$ ranges over nonnegative integers. The second formula also gives $`H(0)=1`$. All denominators are positive. This proves rationality.

*Averages and differences.* Multiply the lower and upper endpoints by the same nonnegative row weight, then sum each side. This preserves both inequalities. If the two component intervals are $`[L_+,U_+]`$ and $`[L_-,U_-]`$, their difference lies in $`[L_+-U_-,U_+-L_-]`$. A lower limit above zero certifies a positive atom. An upper limit below zero certifies a negative atom. Two zero endpoints certify zero. Any other interval leaves the sign open under this rule.

---

## Can a short summary give the exact logarithm argument?

**A different use of the same inputs.** The two-moment proof compares the averages of a function over distributions that share specified moments. Its extreme distributions need not arise from sums of uniforms. Can a calculation that uses the actual widths do better? With at most three widths the same short summaries even determine the exact argument of the logarithm.

**A14. Exact ratios for up to three widths.** For $`k`$ positive widths put $`s=1-r`$, $`t=1+r`$ and $`E=2r^2(1-3a)`$. Let $`\rho=\exp(p_*)`$. For $`1\le k\le3`$,

```math
 \rho-1=
 \begin{cases}
  J/s & k=1,\\
  J/(st) & k=2,\\
  J/\bigl[s(st^2+Et-J/2)\bigr] & k=3 .
 \end{cases}
```

All denominators are positive. Different patterns may have equal widths.

**Proof.** Divide all masses by $`h`$. Then $`u/h=s`$ and $`(u+2\mu)/h=t`$. The common scale cancels from the alternating sum of logarithms, since the signs sum to $`(1-1)^k=0`$. Exponentiation puts odd-sized subsets in the numerator and even-sized subsets in the denominator. Let $`x,y,z`$ denote the scaled widths, using only the first $`k`$ letters. For one width $`\rho=(s+x)/s`$ and $`J=x`$. For two widths $`\rho=(s+x)(s+y)/(st)`$, with $`s+x+y=t`$. Subtracting the denominator from the numerator gives $`xy=J`$.

For three widths write $`S=x+y+z=2r`$. Then $`xyz=J/2`$ and

```math
 xy+xz+yz=\frac{S^2-(x^2+y^2+z^2)}2
 =\frac{4r^2-12a r^2}2=E .
```

The three scaled pair sums including covered mass are $`t-x,t-y,t-z`$. Their product is $`t^3-St^2+Et-xyz=st^2+Et-J/2>0`$. Consequently

```math
 \rho=\frac{t(s+x)(s+y)(s+z)}{s(t-x)(t-y)(t-z)}
 =\frac{t(s^2t+Es+xyz)}{s(st^2+Et-xyz)} .
```

The numerator minus the denominator is $`(t+s)xyz=2xyz=J`$. This proves the formula.

For example, with $`u=1/5`$ and two widths $`2/5`$, we have $`h=3/5`$, $`J=4/9`$ and $`r=2/3`$. Thus $`\rho=1+(4/9)/(5/9)=9/5`$. No extreme distribution is needed.

---

## How many terms give a relative guarantee?

**Rescale before taking logarithms.** In the next result, the width of an interval $`[L,L+W]`$ is $`W`$. When $`L>0`$, any value inside differs from the arithmetic midpoint by at most $`W/2`$. Its relative error is at most $`W/(2L)`$. This rule can be conservative.

**A15. Relative error after range reduction.** For each argument $`\rho\ge1`$ write $`\rho=2^e H_0`$ with an integer $`e\ge0`$ and $`1\le H_0<2`$. For both $`\ln H_0`$ and $`\ln 2`$, use the first $`j\ge1`$ terms of the odd-power series and the remainder bound below. Add the intervals with weights $`1`$ and $`e`$. For $`\ln\rho>0`$, the relative error of the arithmetic midpoint is at most

```math
 \frac{9}{16(2j+1)9^j}.
```

The same bound holds for every finite nonnegative weighted sum of these logarithms with positive value. Two terms suffice for one per cent. Five suffice for four parts per million. For each tolerance every smaller positive number of terms fails the stated interval test at $`\rho=2`$.

**Proof.** Choose the largest integer $`e`$ such that $`2^e\le \rho`$ and put $`H_0=\rho/2^e`$. Then $`\ln\rho=\ln H_0+e\ln2`$. For either argument $`x\in[1,2]`$ put $`z=(x-1)/(x+1)`$. Thus $`0\le z\le1/3`$ and $`x=(1+z)/(1-z)`$. Integrating the geometric series for $`2/(1-t^2)`$ from zero to $`z`$ gives a lower endpoint $`L_j`$ and a width $`W_j`$,

```math
 L_j=2\sum_{i=0}^{j-1}\frac{z^{2i+1}}{2i+1},\qquad
 0\le\ln x-L_j\le W_j=
 \frac{2z^{2j+1}}{(2j+1)(1-z^2)} .
```

Indeed the omitted integrand is $`2t^{2j}/(1-t^2)`$. Bound its last factor by $`1/(1-z^2)`$ before integrating. For $`z>0`$ the lower endpoint is at least $`2z`$. Hence

```math
 \frac{W_j}{2L_j}\le
 \frac{z^{2j}}{2(2j+1)(1-z^2)}
 \le\frac{9}{16(2j+1)9^j}.
```

For $`z=0`$ both endpoints vanish. The width inequality before division therefore holds also in that case. Nonnegative weighted addition preserves the inequality. A positive sum has at least one positive term of positive weight and thus a positive lower endpoint. Substitution gives $`1/720`$ for $`j=2`$ and $`1/1154736`$ for $`j=5`$.

For $`\rho=2`$ the only nonzero contribution uses $`z=1/3`$. One term gives $`L_1=2/3`$, $`W_1=1/36`$ and $`W_1/(2L_1)=1/48`$. For four terms the same substitution gives

```math
 L_4=2\left(\frac13+\frac1{81}+\frac1{1215}+\frac1{15309}\right)
 =\frac{53056}{76545},\qquad
 W_4=\frac{2}{9\cdot3^9(1-1/9)}=\frac1{78732}.
```

Thus $`W_4/(2L_4)=35/3820032>4/10^6`$. Fewer terms increase the width and decrease the lower endpoint. The failed test concerns the interval. The actual midpoint error can be smaller.

**Meaning for the calculation.** An exact ratio identifies an exact zero when it equals one. For a positive component the short series gives a uniform relative guarantee only after the change of scale. If an application needs the sign of a very small *difference*, compare exact products when available. Subtracting two very accurate positive values can still leave an interval containing zero. All these statements assume exact arithmetic on the inputs. A machine implementation must also bound roundoff.

---

## One small value by four calculations

Take 100 rows, two binary sources, a constant target and the rule requiring both sources to agree with $`(0,0)`$. There are 80 matches on both, one on the first alone, one on the second alone and 18 on neither. Here $`u=4/5`$ and both widths are $`w=1/100`$. Their sum is $`2w`$. The exact component in nats is

```math
 p_*=\ln\frac{0.81^2}{0.80\cdot0.82}=\ln(6561/6560).
```

**Rectangle.** A11 gives $`L=1/6724`$ and $`U=1/6400`$. For a fixed estimate $`b`$ in this interval the relative error $`|b-p_*|/p_*`$ is largest at one of the endpoints, by monotonicity on each side of $`b`$. With $`b=\sqrt{LU}=1/6560`$ the two endpoint errors are $`1/40`$ and $`1/41`$. The worst is $`2.5\%`$. The arithmetic midpoint instead permits $`(U-L)/(2L)=81/3200`$, or $`2.53125\%`$.

**Second order.** Here $`C=w^2`$, $`\mu=w`$ and $`v=w^2/6`$. The second derivative decreases, so using its smallest instead of its largest value in the proof of A12 gives the lower endpoint. This yields

```math
 L_2=\frac1{6561}+\frac1{32\cdot 41^4},\qquad
 U_2=\frac1{6561}+\frac1{81920000}.
```

For the arithmetic midpoint the relative error is at most

```math
 \frac{U_2-L_2}{2L_2}=\frac{1743657921}{463006274560000}<4\times10^{-6}.
```

**A short series for this ratio.** Put $`x=1/6561`$. Then $`p_*=-\ln(1-x)=\sum_{j\ge1}x^j/j`$. After three terms the remainder is positive and at most $`x^4/[4(1-x)]`$. Since $`p_*\ge x`$, the relative width is at most $`1/1129545959040<10^{-12}`$. The target is constant. Both component distributions are therefore identical, which proves that the signed atom is exactly zero. Subtracting two copies of a nonzero-width interval alone would leave the sign open.

---

## Why a higher order can be worse

With two equal widths $`w`$, the fourth central moment from A12 is $`m=2w^4/80+6(w^2/12)^2=w^4/15`$. The upper endpoint $`U_4`$ before pairing uses the maximum fourth derivative. Thus

```math
 U_4=J+D_2/h^4+D_4/u^6.
```

Now take $`u=1/5`$, $`w=2/5`$ and no mass outside these patterns. Then $`C=4/25`$, $`\mu=2/5`$, $`v=2/75`$, $`m=16/9375`$ and $`J+D_2/h^4=44/81`$. The component is $`\ln(9/5)`$. Direct substitution gives

```math
 G=4< U_2=\frac{76}{9}
 <U_{4s}=\frac{44}{81}+\frac{32}{3}\left(1+\frac1{5^6}\right)
 < U_4=\frac{1772}{81}.
```

Pairing improves the fourth-order upper endpoint. It still loses to second order. The rectangle beats both on this example. Intersect valid intervals by taking the largest lower and smallest upper endpoint. A12 explains why $`U_2`$ cannot reduce the upper endpoint if the other two choices $`G`$ and $`U_{4s}`$ are available.

**Why symmetry matters.** Consider a different variable $`X`$ taking values zero and $`1/15`$ with respective probabilities $`1/4`$ and $`3/4`$. For $`h_1(s)=(1+s)^{-1}`$ the exact mean of $`h_1(X)`$ is $`1/4+(3/4)(15/16)=61/64`$. The two deviations from the mean $`1/20`$ are $`-1/20`$ and $`1/60`$. Their second, third and fourth moments are $`1/1200`$, $`-1/36000`$ and $`7/4320000`$ by direct averaging.

Omitting the cubic term would give the supposed upper endpoint

```math
 h_1(1/20)+\frac{h_1''(1/20)}{2400}
 +\frac{7h_1^{(4)}(0)}{24\cdot4320000}
 =\frac{4236807203}{4445280000}<\frac{61}{64}.
```

The integration variables for the box cannot have this asymmetric sum.

---

## A check on office and room data

Use the [retained joint counts](../audit/archive/retained-worktree-fragments-20261113/payload/shared-pending-v1/output/data/component-bound-screen-20261011/input-analysis.json.txt). The three inputs in order are light, carbon dioxide and temperature. Each has four labels. A row is a combination of the three labels and one target value, with its observed count. Use each table as its own probability distribution, dividing every count by its table total. No new predictors are fitted.

* [UCI 357](https://archive.ics.uci.edu/dataset/357/occupancy+detection) gives two tables of 2,665 and 9,752 observations. The target is absence or presence.
* [UCI 864](https://archive.ics.uci.edu/dataset/864/room+occupancy+estimation) gives five days with 126, 1,716, 1,063, 997 and 1,048 observations, and their pool of 4,950. Use counts zero to three as the target and repeat after merging every positive count into one class. The days, pool and recoded tables overlap.

For each of these $`2+2(5+1)=14`$ tables, list all nonempty families of nonempty subsets of the three positions. Discard families containing a group that strictly contains another. There are seven possible single groups, nine incomparable pairs and two incomparable triples. This gives 18 rules. For each of the 109 occupied rows over all tables, calculate both components at all rules. There are $`109\times2\times18=3924`$ local values. Weighting by the row frequencies gives $`14\times2\times18=504`$ means.

**Sign reference.** At each rule and each occupied row $`z`$ with count $`n_z`$ write $`\rho_{z,+},\rho_{z,-}`$ for the two exact ratios in A14. If $`N`$ is the total, the signed mean is

```math
 \frac1N\ln\left(\frac{\prod_z\rho_{z,+}^{n_z}}{\prod_z\rho_{z,-}^{n_z}}\right).
```

Compare the products directly. Of 252 signed means, 89 are positive, 15 are negative and 148 are zero. The [earlier exact product calculation](../audit/formal/sxpid3-decoded-real-means/README.md) already suffices for signs. No mixture bound is needed for it.

---

## Six methods on exactly the same rows

For a positive component interval $`[L,U]`$ with $`L>0`$, require $`(U-L)/(2L)`$ at most the tolerance. For a signed mean use the interval subtraction in A13. Count any undecided sign as open. Run these rules on rational endpoints before rounding for display.

**Six choices.** The first uses $`U_2`$ from A12 and its lower counterpart with $`u+2\mu`$ in place of $`u`$ in the correction. The second keeps just the first moment $`a`$ of $`q`$. Convexity of $`F`$ puts $`JF(a)`$ below the expectation scaled by $`J`$. The line through the endpoints puts $`J[1-a+aF(1)]`$ above. The next two choices are the basic and mixture intervals in A13. Use the basic one for a single width. The last two methods combine A14 and A15 with two or five terms.

![Checks of signed averages and of precision on positive component means](../assets/figures/component-precision.png)

[![Zoom in](../assets/zoom.svg)](https://raw.githubusercontent.com/sepahead/pid-rs/main/assets/figures/component-precision.png) Checks of signed averages and of precision on positive component means [Original figure](../audit/research/component-bounds/figures/component-precision.svg)

The left column counts signs proved among the 104 nonzero differences. The right counts relative precision on the 184 positive means before subtraction. A difference of zero and a zero component are separate events. The mixture closes the eight signs left open by the basic rule. Both short series also settle those signs. Only the longer series certifies four parts per million on every positive mean here.

The comparison uses exact arithmetic. It measures no speed advantage. The two data sets do not give 14 independent trials. Success on their counts is not a guarantee for future sensor readings.

---

## What do the unsuccessful calculations tell us?

In this table each precision entry counts guarantees, rather than measurements of the actual error. The two local columns use 2,085 positive local values. The next two columns use 184 positive means. The last column uses all 252 signed means. Write **ppm** for parts per million.

| Interval | Local 1% | Local 4 ppm | Mean 1% | Mean 4 ppm | Open |
|:---------------------|------:|------:|------:|------:|-----:|
| Second order | 957 | 313 | 21 | 0 | 55 |
| One moment | 1,384 | 622 | 58 | 6 | 17 |
| Two moments | 1,607 | 1,019 | 87 | 23 | 8 |
| Mixture | 1,836 | 1,195 | 120 | 29 | 0 |
| Ratio, two terms | 2,085 | 1,284 | 184 | 49 | 0 |
| Ratio, five terms | 2,085 | 2,085 | 184 | 184 | 0 |

For one, two and three widths, respectively, the mixture calculation certifies four parts per million on 727 of 1,021, 444 of 910 and 24 of 154 positive local values. The counts for positive means are 9 of 80, 20 of 92 and 0 of 12. The method is useful for some questions even where it cannot deliver high relative precision.

Among the 2,085 positive local components, the paired fourth-order upper endpoint beats the second-order one 1,595 times and loses 490 times. The rectangle beats the paired endpoint 521 times. The single-width logarithm bound from A11 beats even the mixture **upper** endpoint 1,069 times. To decide a sign one usually needs a lower endpoint as well.

Applying the series to each row's ratio $`\rho_{z,+}/\rho_{z,-}`$ also gives the correct 252 signs with either length. For a ratio below one, invert the ratio, then negate the logarithm and reverse the limits. A relative guarantee on nonnegative terms does not survive subtraction in general.

---

## One sign recovered and four false residues

Use bits 1, 2 and 4 for the three source positions. A group has the sum of its bits as its code. Separate alternative groups with a plus sign. For example, 01+06 requires a match on light or a match on **both** carbon dioxide and temperature.

**A sign that the basic interval misses.** Use the earlier UCI 357 table. For each query, count the covered rows and the rows that match only positions 2 or 3, respectively. These last two patterns are the maximal uncovered ones. Repeat within its target class. For example, the query $`(0,0,1)`$ at target zero occurs 1,303 times. Its three counts are $`(1801,74,0)`$ out of 2,665 and $`(1655,16,0)`$ out of 1,693. Both components vanish at this row. Repeat over all 19 occupied rows, weighting each by its count divided by 2,665.

Subtract the averaged intervals before rounding. In units of $`10^{-7}`$ nats, round lower limits down and upper limits up to integers. The basic two-moment calculation gives $`[-48504,1524]`$. The mixture gives $`[-7122,-4892]`$. Five series terms give $`[-5984,-5983]`$. Only the last two of these three calculations settle the negative sign. This is a distinction between numerical certificates, with no change in data.

**A decimal can suggest the wrong sign.** Take the pooled presence table from UCI 864. For 03+05+06 any two matches suffice. At $`(0,0,0)`$ with target zero the row count is 4,502. The covered count and the three single-match counts are $`(4699,141,0,0)`$ out of 4,950. Within target zero they are $`(4585,71,0,0)`$ out of 4,656. Every one of the ten occupied rows has a missing width for each component. Both means and the difference are zero.

The [old decimal output](../audit/archive/retained-worktree-fragments-20261113/payload/shared-pending-v1/output/data/component-bound-screen-20261011/analysis-normal.json.txt) gives $`10^{-80}`$ nats for this informative mean and difference. It gives $`10^{-80}`$ and $`-10^{-80}`$ nats for the misinformative means at 05 and 07 on 10 January 2018 in the four-class table. All four values are exactly zero. The separate interval and product checks already gave the correct signs.

---

## What did Lean check about the mixture?

The [component proof](../audit/research/component-bounds/README.md) contains 227 theorem declarations among 301 names. It includes local support, the alternating sum, repeated integration, rational bounds, the crossing in A12, strict improvement in A13, the ratios and the series. These names include intermediate steps. The [direct uses](../audit/research/result-map/USES.md) show how the compiler checked separate applications. A changed use must give the expected type error. For example, increasing a valid upper bound can leave a true statement. Its proof may still fail when applied directly to the new expression. This failure does not refute the new statement.

The formal proof of A13 avoids assuming a probability density theorem. It works with repeated one-dimensional integrals. Here is why the alternative argument works. For a function $`f`$ and point $`p`$ use a function $`g`$ such that $`f(x)=f(p)+(x-p)g(x)`$. This equation also holds at $`x=p`$. Repeat at $`p`$ and then at the endpoint $`e`$. With the next functions $`h`$ and $`j`$, the result is

```math
 f(x)=f(p)+(x-p)g(p)+(x-p)^2 h(e)+(x-p)^2(x-e)j(x).
```

For the functions in A13 one can choose $`j`$ positive. For example, for $`t=r^2`$ the factor $`W(x)=1/(1-tx)`$ has $`g(x)=tW(p)W(x)`$. For a product of two functions $`a,b`$ use $`g_a(x)b(x)+a(p)g_b(x)`$. The numerators of $`F`$ and $`H`$ have nonnegative coefficients and positive constants. Repeated application gives nonnegative factors, with a strictly positive term from the reciprocal factor. This supplies the two supporting quadratics by exact algebra.

The proof also checks the moment restrictions from the widths. If $`S=\sum_iw_i`$, $`T=\sum_iw_i^2`$ and $`U=\sum_iw_i^4`$, then $`3a=T/S^2`$ and $`5b=(5T^2-2U)/(3S^4)`$. For at least two positive widths, $`T^2-U`$ is a sum of strictly positive products $`w_i^2w_j^2`$ over ordered distinct indices. Each $`w_iw_j\le T`$ gives $`T^2-U\le T(S^2-T)`$. Hence $`(3a)^2<5b<3a<1`$ by substitution and $`T<S^2`$.

---

## Why compare integrals of the errors?

Put $`q=(x/\mu)^2`$ for $`0\le x\le\mu`$. The integral of the even function $`F((s/\mu)^2)`$ from zero to $`x`$ is $`xH(q)`$ by substituting $`s=xv`$. Take either supporting quadratic $`Q(y)=A+By+Dy^2`$ for $`H`$ from the previous calculation. Its integral counterpart is $`xQ(q)`$. The derivative of this last expression is

```math
 A+3B(x/\mu)^2+5D(x/\mu)^4.
```

This explains the factors 3 and 5. One cannot infer an inequality for the derivatives just from an inequality for the integrals.

**The missing step.** For the lower bound put $`P(x)=x[H(q)-Q(q)]`$ on $`[0,\mu]`$. This integrates $`F((s/\mu)^2)-A-3B(s/\mu)^2-5D(s/\mu)^4`$ from zero to $`x`$. For the upper bound reverse the subtraction. Extend by $`P(-x)=-P(x)`$. In both cases $`P(x)\ge0`$ for $`0\le x\le\mu`$. If $`b_0>0`$ is the half-width of the next uniform variable, integrating after averaging over that variable gives

```math
 \frac1{2b_0}\int_{-b_0}^{b_0}\left[P(x+y)-P(y)\right]dy
 =\frac1{2b_0}\int_{|x-b_0|}^{x+b_0} P(y)\,dy\ \ge0 .
```

Indeed the centred integral of $`P(y)`$ is zero. If $`x<b_0`$ the two portions around zero cancel. Use only offsets whose sum stays in $`[-\mu,\mu]`$. The averaged integrand is even again. Repeat until one uniform variable remains. Its mean difference is the remaining integral from zero to its half-width divided by that half-width. This proves the bound. Taking expectations of the polynomial gives $`A+3Ba+5Db`$. The [strict comparison](../audit/research/component-bounds/StrictPrimitive.lean) integrates a strict gap on an interval avoiding a contact point.

This argument and the density argument use the same definitions and are part of the same study. Formal checking covers the stated real and finite objects. It cannot certify calibration of a physical sensor.

---

## Rust implementation and computational cost

These checks use finite joint counts and exact rational arithmetic around logarithms. The stable Rust function `pid_core::stable::categorical::discrete_sxpid_n_averaged` computes categorical shared exclusions for two to four aligned sources and one aligned target without an optional feature. It gives floating-point values. The [implementation](../crates/pid-core/src/sxpid.rs) and the [cost reference](../RUST_IMPLEMENTATION_AND_COST.md) describe that computation. The new interval comparisons are offline research programs. No new Rust bound, online guarantee or learner is claimed.

For $`s`$ occupied rows, $`n`$ sources and $`m_0`$ rules, comparing all ordered pairs of rows takes order $`ns^2`$ symbol comparisons. A direct array of masses for one query has $`2^n`$ entries. Each rule can be checked against each pattern by trying its groups. Retain possible patterns with zero counts. The office and room check has $`n=3`$ and $`m_0=18`$. Given the $`k`$ widths, their powers and product take order $`k`$ operations. The two polynomial numerators can be evaluated by multiplying by the next linear factor and keeping the even and odd parts separately. This takes order $`k`$ operations.

The general alternating product uses $`2^k`$ factors. The three closed forms avoid that expansion here. A rescaled logarithm costs $`j`$ series terms per argument. These counts omit integer bit costs, input storage, rule generation and output vectors of length $`m_0`$. Multiplicities can make products large. There is no timing claim. A stopped calculation, unsupported input or failed check produces no valid conclusion.

The [comparison](../audit/research/component-bounds/compare.py) and [second calculation](../audit/research/component-bounds/recount.py) use different ways to count matches and evaluate the functions. They share the input tables. The [controls](../audit/research/component-bounds/test.py) include omitted comparisons. The [solver checks](../audit/research/component-bounds/smt/PLAN.md) test 20 arithmetic implications and 12 examples using Z3 and cvc5. The same formulas go to both. The solvers do not prove the integration argument. See the [limits and older solutions](../audit/research/component-bounds/REVIEW.md).

---

## Why the nominal 95% range has coverage 64/81

**Coverage** is the probability, over repeated original samples, that the interval contains the population value. A label on a range of resampled values cannot guarantee its coverage.

Draw four independent binary targets with probability $`p=1/3`$ of one. Both sources copy the target. For either switch the matching event identifies the target with certainty. Thus the average shared value of Makkeh, Gutknecht and Wibral equals the binary entropy. In natural logarithms and with $`0\ln0=0`$ it is

```math
H(p)=-p\ln p-(1-p)\ln(1-p),\qquad H(1/3)=\tfrac13\ln(27/4)\ \text{nats}.
```

Each **bootstrap resample** draws four original rows with replacement. With $`k`$ ones it gives $`H(k/4)`$. Reset seed 7 for each original sample. Use block length one and 200 resamples. Sort their entropies in increasing order. Entries 5 and 194, counting from zero, give the nominal 95% range. The only possible values are $`0`$, $`H(1/4)`$ and $`\ln 2`$. Only the last exceeds $`H(1/3)`$. Call a resample **balanced** if it has exactly two ones. Only balanced resamples reach this last value.

**Which samples contribute?** A sequence with $`r`$ ones has probability $`2^{4-r}/81`$. Write a sequence as an integer, adding 1, 2, 4 and 8 for ones in the respective positions. Flipping all four labels preserves the number of resamples with exactly two ones. The program ran both sequences in each pair.

| Sequence numbers | 0 and 15 | 1 and 14 | 2 and 13 | 3 and 12 |
|:---|---:|---:|---:|---:|
| Balanced out of 200 | 0 | 36 | 41 | 69 |

| Sequence numbers | 4 and 11 | 5 and 10 | 6 and 9 | 7 and 8 |
|:---|---:|---:|---:|---:|
| Balanced out of 200 | 42 | 72 | 73 | 47 |

Both constant samples give $`[0,0]`$. Their probability is $`(1-p)^4+p^4=17/81`$. For every other sample, between 36 and 73 resamples are balanced. This puts index 194 in the highest group and index 5 below it. All 14 intervals contain the population value. The probability covered is $`1-17/81=64/81`$. This conclusion uses the fixed procedure and seed. [Derivation and software](../FINITE_COPY_BOOTSTRAP_COVERAGE.md) · [Stored endpoints](../audit/evidence/finite-copy-bootstrap-coverage/README.md)

---

[Previous · Applications, faults and backup sensors](sensors.md) · [Guide](../MATHEMATICAL_RESULTS_GUIDE_CURRENT.md) · [PDF pp. 184–208](../output/pdf/mathematical-results-guide-current.pdf) · [Next · Which parts of 103 statements were checked?](scope.md)
