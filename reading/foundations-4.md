[Previous · 3](foundations-3.md) · [Foundations](../MATHEMATICAL_FOUNDATIONS_2026_11.md) · [Full PDF](../output/pdf/mathematical-foundations-reader.pdf) · [Next · 5](foundations-5.md)

# 4. Sampling and exact finite-table assurance

### 4.1 Dependency-color concentration

**How to group rows.** Fix a positive number $`m`$ of sources and a sample size $`n\ge1`$. For row number $`i`$, denote the readings by $`S_{1i},\ldots,S_{mi}`$ and the target by $`T_i`$. Write $`Z_i`$ for the complete row. The complete rows
$`Z_i=(S_{1i},\ldots,S_{mi},T_i)`$ for $`1\le i\le n`$ share one law $`P`$ on a $`K`$-cell alphabet with
$`K\ge2`$. A **color** is a group label. Fix the function $`\kappa`$ assigning a color to each row index in advance. The set of color
labels is finite or countable. All rows of any one color must be mutually independent.

Dependence across colors may be arbitrary. Dependence among coordinates within each complete row
is unrestricted.

None of these weaker conditions is sufficient:

- Pairwise independence.
- Zero covariance.
- Adaptive colors.
- An unspecified mixing label.

The class load $`n_{a,n}`$ counts the first $`n`$ rows that have color $`a`$. Write $`V_n`$ for the square of the sum of the square roots of these counts. For every error threshold $`\varepsilon>0`$, summing over occupied colors gives

```math
V_n=\left(\sum_a\sqrt{n_{a,n}}\right)^2,
\qquad
\Pr(\lVert\widehat P_n-P\rVert_1\ge\varepsilon)
\le\min\left\{1,(2^K-2)e^{-n^2\varepsilon^2/(2V_n)}\right\}.
```

$`V_n`$ is Janson's cover-specific factor. The factor is not an estimated effective sample size. The
derivation uses [Hoeffding](https://doi.org/10.1080/01621459.1963.10500830),
[Janson](https://doi.org/10.1002/rsa.20008), and
[Weissman et al](https://shiftleft.com/mirrors/www.hpl.hp.com/techreports/2003/HPL-2003-97R1.pdf).
To see the factor in front, the sum of the positive cell errors equals half the sum of all absolute cell errors. Select the subset with positive errors. If the total error reaches $`\varepsilon`$, some nonempty proper subset has excess at least $`\varepsilon/2`$. Apply the one-sided bound for the indicators of membership in each fixed subset and sum over all $`2^K-2`$ subsets. The project combines this reasoning with bounds for multiple sample sizes, changes of law and shared exclusions.

A separate common-support local theorem uses laws $`p`$ and $`q`$ on the same fixed complete finite
alphabet. Let $`p_{\min}`$ be the least positive cell mass of $`p`$ and let $`\delta`$ be the sum of absolute cell differences. Require both conditions.

- $`\mathrm{supp}(q)\subseteq\mathrm{supp}(p)`$.
- $`\delta=\lVert q-p\rVert_1<2p_{\min}`$.

Removing any one cell of $`p`$ would require moving at least $`p_{\min}`$ of probability. At most $`\delta/2`$ moves. Thus both laws have the same support.

The local theorem uses a supported realization $`z=(s_1,\ldots,s_m,t)`$. It also uses a nonempty
antichain $`\alpha`$ of nonempty source subsets. Take a component $`u`$ equal to $`+`$, $`-`$ or $`\mathrm{sx}`$ for the informative part, the misinformative part or their signed difference. Write $`c_\alpha^u(z;p)`$ for the local cumulative value under $`p`$. Define the upper limit $`\Lambda`$ as follows.

```math
\left|c_\alpha^u(z;q)-c_\alpha^u(z;p)\right|
\le\Lambda,
\qquad
\Lambda=\log\frac{p_{\min}}{p_{\min}-\delta/2}.
```

**Why one logarithm suffices.** Move from $`p`$ to $`q`$ along their straight line. Let $`v`$ be the fraction of this change, between zero and one. Write $`a`$ for the current chance of the match, $`c`$ for the chance of the target and $`b`$ for the chance of both. The reference belongs to both. Thus $`b\ge p_{\min}-v\delta/2>0`$. Each of $`a,c`$ is at least $`b`$.

The signed value is $`\log b-\log a-\log c`$. On cells satisfying both conditions, just the match, just the target and neither condition, the derivative coefficients with respect to the cell masses are respectively

```math
1/b-1/a-1/c,\qquad -1/a,\qquad -1/c,\qquad 0.
```

Any two coefficients differ by at most $`1/b`$. For example, the difference between the first and second is $`1/b-1/c`$. For the informative value $`-\log a`$ the range is at most $`1/a`$. For the misinformative value $`\log c-\log b`$ the coefficients are $`1/c-1/b,0,1/c,0`$, with range at most $`1/b`$. Multiply the range by the mass moved, $`\delta/2`$, and integrate over $`v`$. Integrating $`(\delta/2)/(p_{\min}-v\delta/2)`$ from zero to one gives exactly $`\Lambda`$. This bounds the absolute **change** in a value. **[P,R,X]**

**Evidence, cost and use.** Lean checks deterministic algebra. Lean does not check whether a scientific
design satisfies independence. Computing $`V_n`$ is cheap. However, $`2^K-2`$ can make the bound
vacuous, and validation of the dependence premise can be difficult. pid-rs supplies no public
automatic color estimator.

A fixed-width transformation of i.i.d. innovations can satisfy the premise. The coloring must be
predeclared, and same-color windows must use disjoint innovations. Arbitrary rolling data does not
satisfy the premise merely because a transformation has fixed width. **[B,E,O]**

**Read next.** [`DEPENDENCY_COLORED_SXPID_CONCENTRATION.md`](../DEPENDENCY_COLORED_SXPID_CONCENTRATION.md)
and the corresponding [PDF](../output/pdf/dependency-colored-sxpid-concentration.pdf). Catalog entry:
`validation.dependency-color-sxpid-concentration`.

### 4.2 Exact two-source categorical-Sx assurance

**Conditions and result.** Exactly two finite categorical sources and a finite target have natural
counts $`c_z`$ indexed by cells $`z`$, with total $`n=\sum_zc_z>0`$. The conditions allow zero cells. The conditions prohibit
smoothing. Write $`V`$ for any mean cumulative value or atom. Each local logarithm has a positive rational argument on the observed cells. The inverse coefficients are integers. Multiply the mean by $`n`$ to clear the count weights, then exponentiate the sum of logarithms. This gives a positive rational $`R`$ with

```math
V=\frac1n\log R,
\qquad
V=0\iff R=1,
\qquad
\mathrm{sign}(V)=\mathrm{sign}(R-1).
```

The assurance covers the 24 coordinates $`4\times2\times3`$. A retained counterexample shows that a
nonempty term map may still have product one. **[R,X]**

**How large can the integers become?** Index the finitely many logarithms by $`j`$. Their positive rational bases $`x_j`$ have numerators and denominators denoted by $`\mathrm{num}`$ and $`\mathrm{den}`$. Write $`\mathrm{bits}`$ for the number of binary digits of a positive integer. The coefficient $`q_j`$ in the mean satisfies $`nq_j\in\mathbb Z`$. Negative exponents swap numerator and denominator. With $`B`$ an upper estimate of the total bit lengths of the factors, counting repeats, use

```math
R=\prod_j x_j^{nq_j},
\qquad
B=\sum_j |nq_j|\left(
\mathrm{bits}(\mathrm{num}\,x_j)
+\mathrm{bits}(\mathrm{den}\,x_j)
\right).
```

For instance three logarithms with arguments 2, 3 and 6 and cleared exponents 1, 1 and $`-1`$ give product one. The list is nonempty even though its value is zero. This illustrates the arithmetic. The linked report gives an actual count-table example.

**Status 1: count-to-atom bridge.** The Lean bridge is complete only in its supplied-count,
fixed-two-source scope. It does not prove paper correspondence, component nonnegativity, decoding,
Rust/binary64, sampling, or higher sources.

**Status 2: exact-product path.** One expression has at most 256 terms. Each absolute cleared
exponent is at most 16,384. Per-expression projected bits satisfy $`B\le262{,}144`$. The aggregate
projection is at most 1,048,576. A rejection means `unavailable` and never supplies a sign.

**Status 3: conditional certifier.** Certifier revision 3 gives conditional assurance for accepted
interval reports. It gives an exact sign or zero only when status is `compared`. Integration and
independent custody remain open. The intervals are not confidence intervals. **[R,B,E,O]**

**Cost and use.** Big rational products can grow quickly. Therefore, the exact-product path is an
offline oracle/escalation path for small empirical tables or near cancellation. The exact-product
path is not a population estimator.

**Read next: count-to-atom proof.** See
[`TWO_SOURCE_SXPID_COUNT_ATOM_BRIDGE.md`](../audit/formal/TWO_SOURCE_SXPID_COUNT_ATOM_BRIDGE.md) and its
[PDF](../output/pdf/two-source-sxpid-count-atom-bridge.pdf).

**Read next: exact-product report.** See
[`EXACT_LOG_PRODUCT_SXPID2_ASSURANCE.md`](../audit/formal/EXACT_LOG_PRODUCT_SXPID2_ASSURANCE.md) and its
[PDF](../output/pdf/exact-log-product-sxpid2-assurance.pdf).

**Read next: lifecycle decisions.** See the [`count-bridge decision
v2`](../claims/SX-COUNT-ATOM-BRIDGE-001/decision-v2.md) and [`certifier decision
v3`](../claims/SX-CERTIFIED-AVERAGED-PID2-001/decision-v3.md).

[Previous · 3](foundations-3.md) · [Foundations](../MATHEMATICAL_FOUNDATIONS_2026_11.md) · [Full PDF](../output/pdf/mathematical-foundations-reader.pdf) · [Next · 5](foundations-5.md)
