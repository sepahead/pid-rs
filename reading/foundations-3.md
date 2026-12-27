[Previous · 2](foundations-2.md) · [Foundations](../MATHEMATICAL_FOUNDATIONS_2026_11.md) · [Full PDF](../output/pdf/mathematical-foundations-reader.pdf) · [Next · 4](foundations-4.md)

# 3. Categorical-Sx theory

### 3.1 Foundational semantic audit

**Scope and formula.** Let $`p`$ be the joint distribution of the sources and target and choose an outcome $`z=(s,t)`$ with $`p(s,t)>0`$. Here $`s`$ gives the source values and $`t`$ the target value. An antichain $`\alpha`$ lists nonempty groups of sources, with none containing another. Its match event $`A_\alpha(s)`$ contains $`s`$, so the match, the target value and their intersection all have positive probability. Write $`c_\alpha^+`$ for the informative cumulative value, $`c_\alpha^-`$ for the misinformative one and $`c_\alpha^{\mathrm{net}}`$ for their difference. Suppress the fixed reference $`s`$ in the event notation. The three values at that observation are

```math
c_\alpha^+=-\log p(A_\alpha),\qquad
c_\alpha^-=\log\frac{p(T=t)}{p(T=t,A_\alpha)},\qquad
c_\alpha^{\mathrm{net}}=c_\alpha^+-c_\alpha^-.
```

The full-lattice atoms are the fixed finite Möbius inverse of these cumulatives. [Rota
(1964)](https://doi.org/10.1007/BF00531932) supplies the classical tool. pid-rs did not invent
Möbius inversion.

**What is being tested?** Some plausible requirements are false for this signed definition. The detailed study gives counterexamples. These questions refer to changing or summarizing a law, not to an error made during numerical evaluation.

- Must sharing for a target that copies two inputs equal the mutual information between the inputs? Must all local net contributions be nonnegative?
- Can we exchange an input and the target without changing the answer?
- Must a signed contribution decrease after grouping labels?
- Do the two input–target tables fix the result?
- Can a reduced description of the input replace the full law without further assumptions?

The example in Section 7.6 already answers the first two questions in the first item. The target switches are independent of each other and have zero mutual information, but their shared contribution about the pair is positive. For the unrelated input the unique contribution is negative at all eight outcomes.

Published informative and misinformative component atoms are nonnegative on the stated full
lattice. The net difference may be negative.

Exact witnesses and a generic Lean descriptor-factorization lemma do not prove all laws, Rust
refinement, causality, or a unique interpretation. **[P,R,X,B,E,O]**

**Cost and use.** The result adds no new estimator. Sampled use requires the empirical full joint PMF.
Lattice/event cost grows sharply from 4 to 18 to 166 nodes.

In neural or sensor work, a negative signed atom does not by itself prove harm, suppression, or
common deterministic information. A separate domain theorem must support any such label.

**Read next.** [`FOUNDATIONAL_SHARED_EXCLUSIONS_PID_AUDIT.md`](../FOUNDATIONAL_SHARED_EXCLUSIONS_PID_AUDIT.md)
and the corresponding [PDF](../output/pdf/foundational-shared-exclusions-pid-audit.pdf). Catalog entry:
`validation.foundational-shared-exclusions-audit`.

### 3.2 Fixed finite-alphabet plug-in convergence

**Conditions and result.** Fix one finite alphabet, one lattice and a law $`P`$ with support $`S`$. Here $`n`$ is a positive integer index and $`z`$ is a cell of the alphabet. Write $`\mathrm{supp}`$ for the support of a law. Require both conditions on the sequence of laws $`Q_n`$.

- $`Q_n(z)\to P(z)`$ for every cell.
- $`\mathrm{supp}(Q_n)\subseteq S`$.

For each cell in $`S`$, convergence makes its mass at least half the positive limit from some index onward. Take the largest of these finitely many indices. No other cell is admitted. Hence the supports agree after that index. At a supported reference the three probabilities in the logarithms then converge to positive values. Take logarithms, then the fixed finite linear combinations for the atoms and the finite weighted averages. Every one of these values converges. Separate continuity arguments cover $`I_{\min}`$ and the Shannon quantities.

For empirical laws $`Q_n`$, convergence of the cell proportions is needed only for a finite set of indicators. A **strictly stationary** sequence has joint distributions invariant under a common time shift. It is **ergodic** if every event invariant under this shift has probability zero or one. The ergodic theorem gives convergence of these time averages to their expectations. A cell of zero probability never occurs with probability one, by the countable union bound.

The premises hold almost surely in either of two cases:

- The rows are i.i.d. with marginal $`P`$.
- The rows are strictly stationary **ergodic** with marginal $`P`$.

Stationarity alone is insufficient. Toss one fair coin and repeat the same result forever. Each row has the right marginal. In each sequence one of the two cells never occurs. **[P,R,X]**

For i.i.d. rows on $`K`$ cells and $`n\ge1`$ observations, write $`\widehat P_n`$ for the empirical law. Here $`\alpha`$ denotes an allowed failure probability between zero and one, excluding the endpoints. The distance $`\lVert\widehat P_n-P\rVert_1`$ is the sum of absolute cell differences. To bound it for all sample sizes together, assign failure probability $`6\alpha/(K\pi^2n^2)`$ to one cell at time $`n`$. The sum over all cells and times is $`\alpha`$ since the reciprocal squares sum to $`\pi^2/6`$.

For a cell and tolerance $`u>0`$, Hoeffding bounds the two-sided probability of error at least $`u`$ by $`2\exp(-2nu^2)`$. Equate this to the assigned probability, take logarithms, solve for $`u`$ and add $`K`$ equal tolerances. The resulting radius $`B_n`$ gives, with probability at least $`1-\alpha`$ simultaneously for all $`n`$,

```math
\lVert\widehat P_n-P\rVert_1
\le B_n:=K\sqrt{\frac{\log(K\pi^2n^2/(3\alpha))}{2n}}.
```

A guaranteed support-entry time also needs a known population floor
$`p_{\min}=\min_{z\in S}P(z)>0`$. An empirical minimum cannot reveal an unseen rare cell.

**Fit once, then evaluate.** Write $`\mathcal G`$ for the training information, expressed as the collection of events determined by the saved fit and training record. This collection is a sigma-field, closed under complements and countable unions. Let $`\omega`$ be an outcome of the experiment, $`W_i`$ the raw evaluation row at index $`i`$ and $`x`$ a possible row in its space $`\mathcal X`$. Assume the following conditions.

- The measurable input space is standard Borel. This means that it can be represented by a Borel subset of a complete separable metric space, with a measurable inverse. Write $`\mathcal B(\mathcal X)`$ for its measurable sets.
- The output alphabet $`\mathcal Z`$ and the division of inputs into blocks are finite and fixed. An extra failure symbol $`\bot`$ is outside that alphabet.
- Training chooses the map $`Q(\omega,x)`$ measurably. This means joint measurability for the product sigma-field $`\mathcal G\otimes\mathcal B(\mathcal X)`$ with values in $`\mathcal Z\cup\{\bot\}`$. Apply that same map to every test row at every sample size.
- Evaluation rows are conditionally i.i.d. given $`\mathcal G`$. Write $`Q(W_i)`$ for the value with the fitted map. Require $`\Pr(Q(W_1)\ne\bot\mid\mathcal G)=1`$ almost surely.

Conditional on $`\mathcal G`$, evaluating a fixed map preserves independence and the common conditional law. The failure probability is zero for each row and hence for the countable sequence. Write $`P_Q`$ for the resulting conditional law of the transformed row. It is called the push-forward law and satisfies
$`P_Q(z)=\Pr(Q(W_1)=z\mid\mathcal G)`$. It is generally not the unconditional mixture law. The
theorem applies to the conditional functional for almost every training realization.

An i.i.d. raw evaluation sequence independent of the training artifact is an important special
case. Otherwise, the corollary does not require independence from the training artifact after the
conditional-i.i.d. contract is proved.

The stable software interfaces for a fitted quantizer impose an extra condition. The training record must be independent of the raw evaluation sequence. The theorem does not relax this software condition.

**Evidence, cost and use.** Lean covers a deterministic core. Lean does not cover the stochastic
theorem, complete higher-source semantics, Rust, or floating point. The bound can be conservative.

This result gives a consistency route for an empirical plug-in estimator. The result is not a new
estimator or calibration theorem. The corollary covers a held-out quantizer application only when
all frozen-transform conditions hold. Quantization changes the estimand. **[R,B,E,O]**

**Read next.** [`FINITE_ALPHABET_PLUGIN_CONVERGENCE.md`](../FINITE_ALPHABET_PLUGIN_CONVERGENCE.md) and
the corresponding [PDF](../output/pdf/finite-alphabet-plugin-convergence.pdf). Catalog entry:
`validation.finite-alphabet-plugin-convergence`.

### 3.3 Support-change-tolerant averaged-Sx continuity

**Conditions and result.** Fix these three objects before comparing two probability laws.

- One complete finite alphabet of size $`K`$.
- The source-event family.
- The full Möbius lattice.

Compare laws $`p,q`$ on this alphabet. A cell $`z`$ with mass $`p_z`$ in the first law has mass $`q_z`$ in the second. Either mass may be zero. Let $`\eta`$ be half the sum of absolute differences. Use $`r`$ for the mass in common, $`a,b`$ for the two remaining parts, $`E`$ for the entropy sum of a nonnegative vector $`d`$, and $`E_\vee,E_\Sigma`$ for the larger and the sum of the two remaining entropy sums. Explicitly,

```math
\begin{aligned}
 \eta&=\tfrac12\lVert p-q\rVert_1,\quad r_z=\min(p_z,q_z),\quad a=p-r,\quad b=q-r,\\
 E(d)&=-\sum_{d_z>0}d_z\log d_z,\quad
 E_\vee=\max(E(a),E(b)),\quad E_\Sigma=E(a)+E(b).
\end{aligned}
```

The distance $`\eta`$ is called total variation. Both remaining parts have this total mass, since the total positive difference equals the total negative difference in magnitude. For rules $`\alpha,\beta`$, write $`M_{\alpha\beta}`$ for the coefficient of cumulative value $`\beta`$ in atom $`\alpha`$. Write $`J_\beta`$ for the number of groups in rule $`\beta`$.

For any positive integer $`J`$, define $`g_J(\eta)=(1-\eta)\log(1+J\eta/(1-\eta))`$ on $`0<\eta<1`$, with zero at both endpoints. Define a weighted sum $`W_\alpha=\sum_\beta|M_{\alpha\beta}|g_{J_\beta}(\eta)`$ and the row sum $`s_\alpha=\sum_\beta M_{\alpha\beta}`$. In the following formulas $`g_1`$ is evaluated at $`\eta`$. The symbol $`\Delta\Pi_\alpha`$ denotes the difference of the mean atoms under the two laws, with superscripts as in Section 3.1. The atom bounds are

```math
|\Delta\Pi_\alpha^+|\le E_\vee+W_\alpha,\quad
|\Delta\Pi_\alpha^-|\le E_\vee+W_\alpha+|s_\alpha|g_1,\quad
|\Delta\Pi_\alpha^{\mathrm{net}}|\le E_\Sigma+2W_\alpha+|s_\alpha|g_1.
```

For $`\eta>0`$ (which implies $`K\ge2`$),
$`E_\vee\le\eta\log((K-1)/\eta)`$ and
$`E_\Sigma\le\eta\log(\lfloor K^2/4\rfloor/\eta^2)`$. Both envelopes take the value zero at
$`\eta=0`$.

The bound functions above need not all increase on $`[0,1]`$. Suppose a statistical result gives only
$`\eta\le\varepsilon`$. Direct substitution of $`\varepsilon`$ into the exact formulas is invalid
without a monotonicity proof.

For $`K\ge2`$, the monotone upper envelopes are:

```math
\bar e_K^\vee(\varepsilon)
=\varepsilon\left[1+\log\frac{K-1}{\varepsilon}\right],
\qquad
\bar e_K^\Sigma(\varepsilon)
=\varepsilon\left[2+\log\frac{\lfloor K^2/4\rfloor}{\varepsilon^2}\right].
```

Here $`\lfloor x\rfloor`$ means the greatest integer at most $`x`$. To see why the two unbarred limits hold, divide each nonzero remaining part by $`\eta`$ to get a probability law. Its entropy is at most the logarithm of its number of positive entries. Multiplying back contributes a further $`-\eta\log\eta`$ per part. The parts have disjoint support, so each occupies at most $`K-1`$ entries. If their sizes are $`i,j`$, then $`ij\le (i+j)^2/4\le K^2/4`$ and $`ij`$ is an integer. This gives the two limits.

Both barred envelopes take the value zero at $`\varepsilon=0`$. For
$`0\le\eta\le\varepsilon\le1`$, the valid replacements satisfy:

```math
E_\vee\le\bar e_K^\vee(\varepsilon),
\qquad
E_\Sigma\le\bar e_K^\Sigma(\varepsilon),
\qquad
g_J(\eta)\le J\eta\le J\varepsilon.
```

Differentiating each barred expression leaves just the displayed logarithm, which is nonnegative on this interval. For the last inequality use $`\log(1+x)\le x`$ for $`x\ge0`$, with the endpoints evaluated separately. Now a statistical upper limit on the distance can replace the unknown distance.

**What is still open?** The project splits the error into contributions from the remaining masses and the changes in the match probabilities. Within the specific family of bounds in the linked study, examples require leading coefficients of at least one for components and two for signed atoms. This does not claim optimality among all bounds.

The argument controls averages. It supplies no bound proportional to distance alone across the whole domain. It gives no local value at a vanished observation. It uses the alphabet size and the complete lattice. It does not show that one may substitute the observed support size into an entropy inequality or drop rules from the lattice.

Lean covers subclaims. Lean does not cover the complete probability/Rust bridge. **[R,X,B,E,O]**

**Cost and use.** The result adds neither an estimator nor a confidence interval. A separately
justified law-distance radius can feed the deterministic modulus through the barred replacements
above. Fixed lattice coefficients are precomputable.

The result applies when rare cells enter/leave while the alphabet and quantizer remain fixed.

**Read next.** [`SUPPORT_CHANGE_TOLERANT_AVERAGED_SXPID_CONTINUITY.md`](../SUPPORT_CHANGE_TOLERANT_AVERAGED_SXPID_CONTINUITY.md)
and the corresponding [PDF](../output/pdf/support-change-tolerant-averaged-sxpid-continuity.pdf).
Catalog entry:
`validation.support-change-tolerant-averaged-sxpid-continuity`.

[Previous · 2](foundations-2.md) · [Foundations](../MATHEMATICAL_FOUNDATIONS_2026_11.md) · [Full PDF](../output/pdf/mathematical-foundations-reader.pdf) · [Next · 4](foundations-4.md)
