[Previous · 5](foundations-5.md) · [Foundations](../MATHEMATICAL_FOUNDATIONS_2026_11.md) · [Full PDF](../output/pdf/mathematical-foundations-reader.pdf) · [Next · 7](foundations-7.md)

# 6. Choosing an estimator and checking its limits

Decide first if the question is about recorded counts or an unknown distribution. A sensor code is a finite label. A voltage on a continuous scale needs a different model. Binning voltages changes the object. If a target occurs 18 times in 20 records, the proportion 0.9 is exact for those records. It need not predict the next reading.

In this section a **functional** is a rule that assigns a value to a distribution. An **estimator** uses data to approximate that value. A **consistent** estimator approaches its intended value as the sample size grows, in a stated sense such as convergence in probability. Its **bias** is its expectation minus that value. For a finite alphabet, a probability mass function (PMF) lists all cell probabilities. Substituting sample frequencies gives a plug-in estimate. Independent observations from the same law are called independent and identically distributed (i.i.d.). Uncertainty quantification (UQ) describes the error under declared sampling assumptions.

For names and equations see Section 1. Mutual information (MI) measures the average change in log score when a reading becomes available. The Kraskov, Stögbauer and Grassberger (KSG) estimator uses distances. The categorical shared-exclusions method (SxPID) of Makkeh, Gutknecht and Wibral (MGW) uses matches. Partial information decomposition (PID) with two or three sources is abbreviated PID2 or PID3 here. A number of sources does not identify a definition.

| Data/question | First route | Still required |
|---|---|---|
| Supplied finite PMF/counts | Direct categorical functional. Exact assurance within its scope | Correct method/event encoding |
| I.i.d. categorical sample | Empirical plug-in plus finite-alphabet result | Fixed law, support/sample-size and UQ arguments |
| Explicit dependence coloring | Dependency-color bound | Predeclared valid within-color mutual independence |
| Nearby distributions on a finite alphabet with different occupied outcomes | Averaged-Sx modulus | Same alphabet/event/lattice and a justified law-distance radius |
| Continuous sample | Check KSG for MI. Check the experimental Ehrlich estimator separately for shared information | Support, geometry, bias/calibration, dependence, and UQ |
| Near-zero empirical SxPID2 value | Compare exact products with one if the work fits the declared resource limits | Use the complete joint counts, including the target. An incomplete check leaves the sign open |

### 6.1 Can distances replace exact matches?

Three lines of work with Wibral use related constructions. MGW use categorical events. Schick-Poland and colleagues give a general construction with probability measures. It allows discrete values, continuous values and mixtures. Ehrlich and colleagues give a formula with densities and a separate method based on neighbours. A generic MI estimator, projection,
geometry diagnostic, or Lorentz embedding is not itself an extension of shared exclusions.

A neighbour is one of the closest readings under a chosen distance. A shell contains all points at the cutoff distance. A gauge here specifies how source neighbourhoods shrink relative to each other. A manifold is a space that locally has coordinates like a Euclidean space. Hyperbolic space has constant negative curvature. The Lorentz model uses coordinates on a hyperboloid for that space. Two equal numbers in different coordinate systems need not represent equal distances.

The project computes distances in hyperbolic space. It does not yet implement a shared-exclusions functional or estimator there. Calling
the existing Lorentz KSG route “hyperbolic PID” would conflate a prerequisite MI calculation with
the missing redundancy term and lattice decomposition.

- **Finite categorical MGW SxPID.** The public software accepts two through four sources.
  Population claims still need fixed laws, meaningful alphabets, dependence handling, and UQ. Use this route for recorded labels if the scientific question concerns categorical matches.
- **Fitted-quantized categorical MGW SxPID.** A fitted quantizer feeds the paper-defined categorical
  functional. The estimand is the frozen quantized law. Use requires separate fitting data and
  justified bin semantics.
- **Euclidean continuous Ehrlich SxPID.** Two-source PID is experimental, and mixed-dimensional
  PID3 has no complete implementation in this project. Use needs declared regular support, finite information, a justified gauge,
  calibration, and dependence-aware UQ. Restrict it to low-dimensional offline analysis.
- **Frozen projection or screening.** Principal component analysis uses directions of high input variance. Partial least squares can also use the target. Grouping and hashing replace several readings by fewer codes. These operations can reduce work. The result describes the transformed data. If selection uses targets, test on data kept apart or rotate through subsets, fitting without the subset under test. This route does not recover the original high-dimensional estimand.
- **Lorentz KSG MI.** Typed distance, diagnostics, and pairwise reports are research-only. Even MI
  still needs a population manifold model and a consistency theorem. No redundancy is computed.
  Raw sensor values do not become hyperbolic by declaration.
- **Hyperbolic shared exclusions.** No implementation exists. The conditional lemma below settles
  one population limit only. Estimator consistency, the grouped product-source MI route, and the
  shared-exclusions kernel remain research tasks. No current Galadriel or CREBAIN use depends on them.
- **General mixed support.** No estimator is implemented. The Schick-Poland construction still needs
  tractable conditional-kernel and Radon--Nikodým estimation. This gap matters when variables mix
  positive masses at individual values and a continuous part. A conditional kernel specifies a conditional distribution for each input. A Radon–Nikodým derivative gives a density relative to a stated reference measure when it exists. It is not deployment-ready.

The continuous Ehrlich construction explains why a metric substitution is insufficient. Its
nearest-neighbour estimator changes the KSG search region from a conjunction to a union of source
neighbourhoods intersected with the target neighbourhood. The derivation relies on compatible local
scales and shrinking neighbourhoods whose volume terms have the required cancellation. Replacing
the maximum norm with Lorentz distance does not by itself supply those facts. They must be derived
for the declared manifold and its reference measures.

There is a second obstruction even if the one-variable Lorentz geometry is correct. For inputs $`S_1,S_2`$ and target $`T`$, a two-input PID uses the three mutual informations $`I(S_1;T)`$, $`I(S_2;T)`$, and
$`I((S_1,S_2);T)`$ as well as a shared-exclusions redundancy. The joint source $`(S_1,S_2)`$ lies on a
product space. Concatenating two Lorentz-coordinate vectors does not generally produce a point on a
larger hyperboloid.

The public hyperbolic MI report accepts two Lorentz blocks at curvature $`-1`$. The blocks can have
different intrinsic dimensions. The joint neighbourhood uses the maximum of the two geodesic
distances. This pairwise route therefore already uses a product-manifold neighbourhood.

The public software has no way to supply a grouped source $`(S_1,S_2)`$ against a third target block. That composition is
needed for $`I((S_1,S_2);T)`$. It also lacks a general combination of different geometric model families.
The internal grouped-source routine uses the Chebyshev distance, the largest absolute coordinate difference.

A manifold PID route still needs the grouped-source and shared-exclusions kernels. It must declare
product reference measures, compatible source scales, shell conventions, and tie rules. These
conditions are needed to relate all four inputs to the same law and gauge. **[O]**

#### A proved population-level transfer, and why it stops there

**Status.** The following result is a repository-derived conditional lemma, catalogued as
project-defined **[R]**. It proves that a common-geodesic-radius event ratio converges to an
expression with the algebraic form of Ehrlich et al.'s bivariate analytic formula. The expression
is evaluated with declared Riemannian-volume densities. Ehrlich et al. define the analytic formula
and relative precision, but they do not prove this manifold small-ball lemma. It is not a new PID
functional, an estimator, or a scientific-priority claim.

A ball is the set of points at distance less than its radius. The geodesic distance is the length of a shortest path in the space when such a path exists. Use the associated volume as reference measure. Let $`d,q\geq1`$ be integer dimensions. Write $`M=\mathbb H^d_{-1}`$ for the $`d`$-dimensional hyperbolic space in the curvature $`-1`$ convention. In one dimension use the line with arclength. Write $`\mu`$ for the volume on $`M`$. Both sources take values in
the same measured space $`M`$. Let the target take values in a $`q`$-dimensional Riemannian manifold
$`N`$ with volume $`\nu`$. At a fixed point $`(t,s_1,s_2)`$ and radius $`r>0`$, write $`B_M`$ and $`B_N`$ for source and target balls. For input number $`i`$ equal to 1 or 2, let $`E_{i,r}`$ denote a source hit, $`C_r`$ a target hit and $`A_r`$ a hit on either input. Thus

```math
E_{i,r}=\{S_i\in B_M(s_i,r)\},\qquad
C_r=\{T\in B_N(t,r)\},\qquad
A_r=E_{1,r}\cup E_{2,r}.
```

These events are subsets of the underlying sample space. Their intersection means that the
source conditions hold on the same draw. The figure shows separate source-coordinate copies of
$`M`$. It does not show disjoint sample-space events, and it does not assume source independence.

A density $`f`$ integrates to a probability over each event. Its subscript lists the variables retained. The symbol $`\otimes`$ combines reference measures on separate coordinates. A measure is absolutely continuous relative to another if every null set for the second also has zero mass for the first. A locally essentially bounded density has a finite upper bound in a neighbourhood except on a set of zero volume.

Assume the joint law of $`(T,S_1,S_2)`$ is absolutely continuous with respect to
$`\nu\otimes\mu\otimes\mu`$. Its displayed marginals are then absolutely continuous with respect to
the corresponding marginal product measures. Require the laws to admit the following density
versions at the fixed point:

- Each $`f_{S_i}`$ is continuous at $`s_i`$.
- $`f_T`$ is continuous at $`t`$.
- Each $`f_{T,S_i}`$ is continuous at $`(t,s_i)`$.
- A version of $`f_{S_1,S_2}`$ is essentially bounded on a neighbourhood of $`(s_1,s_2)`$.
- A version of $`f_{T,S_1,S_2}`$ is essentially bounded on a neighbourhood of $`(t,s_1,s_2)`$.
- $`f_T(t)`$ and both density sums in the following ratio are strictly positive.

Selected continuous versions matter because changing a density on a null set can change its value at
one point. Continuity of the last two densities is a stronger sufficient condition. Under these
assumptions, the common-radius limit exists in nats:

```math
\boxed{
\lim_{r\downarrow0}\log
\frac{\Pr(C_r\cap A_r)}{\Pr(C_r)\Pr(A_r)}
=\log
\frac{f_{T,S_1}(t,s_1)+f_{T,S_2}(t,s_2)}
{f_T(t)\,[f_{S_1}(s_1)+f_{S_2}(s_2)]}}
```

The right side has the bivariate local analytic form that Ehrlich et al. define. Here it is evaluated
with Riemannian-volume densities and a repository-declared common-radius gauge.
Their Definition 2 uses $`\log_2`$ and reports bits. pid-rs uses $`\ln`$ and reports nats. Their
Definitions 1--2 and Equations 7--8 identify finite density and relative source precision as
substantive premises. **[P,R]**

**Proof.** Write $`v_r`$ and $`w_r`$ for source and target ball volumes. A distance-preserving map can carry either source centre to the other and preserves volume. Thus

```math
v_r=\mu(B_M(s_1,r))=\mu(B_M(s_2,r)),\qquad
w_r=\nu(B_N(t,r)).
```

As $`r`$ tends down to zero, $`o(1)`$ denotes any quantity that tends to zero. For positive $`b(r)`$, $`o(b(r))`$ divided by $`b(r)`$ tends to zero. In $`O(b(r))`$ the absolute ratio stays bounded. Write $`\asymp`$ or $`\Theta`$ when a positive ratio stays between two fixed positive constants. Write $`\sim`$ when it tends to one.

The difference between the average density on a small ball and the centre value is bounded by the largest absolute deviation there, using a supremum if needed. By continuity this bound tends to zero. Apply the same argument to the product of two balls. Multiplication by their volumes gives

```math
\begin{aligned}
\Pr(E_{i,r})&=v_r[f_{S_i}(s_i)+o(1)],\\
\Pr(C_r)&=w_r[f_T(t)+o(1)],\\
\Pr(C_r\cap E_{i,r})&=w_rv_r[f_{T,S_i}(t,s_i)+o(1)].
\end{aligned}
```

Local essential boundedness supplies finite constants $`K_{12}`$ and $`K_{T12}`$ for all small balls.
It therefore controls the two overlap terms:

```math
\begin{aligned}
\Pr(E_{1,r}\cap E_{2,r})&\leq K_{12}v_r^2=O(v_r^2)=o(v_r),\\
\Pr(C_r\cap E_{1,r}\cap E_{2,r})&\leq K_{T12}w_rv_r^2
=O(w_rv_r^2)=o(w_rv_r).
\end{aligned}
```

For the discarded overlaps it suffices to have the two displayed rates. Local essential boundedness is
a convenient sufficient condition, not a necessary one.

Exact inclusion--exclusion now gives

```math
\begin{aligned}
\Pr(A_r)
 &=v_r[f_{S_1}(s_1)+f_{S_2}(s_2)+o(1)],\\
\Pr(C_r\cap A_r)
 &=w_rv_r[f_{T,S_1}(t,s_1)+f_{T,S_2}(t,s_2)+o(1)].
\end{aligned}
```

The factors $`w_rv_r`$ cancel in the probability ratio. Positivity makes its logarithm defined for
all sufficiently small $`r`$. Continuity of $`\log`$ proves the boxed limit.

In coordinates from orthonormal directions at the centre, small geodesic balls correspond to Euclidean balls. The volume density tends to one at the centre. Thus $`v_r\asymp r^d`$ and $`w_r\asymp r^q`$. The discarded overlap terms are $`O(r^{2d})`$ and
$`O(r^{q+2d})`$. Positivity makes the retained union scales $`\Theta(r^d)`$ and
$`\Theta(r^{q+d})`$. The target dimension can differ because $`w_r`$ cancels.

![Two source balls of the same radius. The overlap must be negligible both with and without the target restriction for this argument to drop it.](../assets/figures/common-radius-small-ball-bridge.png)

[![Zoom in](../assets/zoom.svg)](https://raw.githubusercontent.com/sepahead/pid-rs/main/assets/figures/common-radius-small-ball-bridge.png) Two source balls of the same radius. The overlap must be negligible both with and without the target restriction for this argument to drop it. [Original figure](../audit/formal/latex/figures/mathematical-results-guide/common-radius-small-ball-bridge.svg)

**Why the displayed smooth marginals do not suffice.** Even if the densities of the target, each source and each source paired with the target are smooth near their test points, a bound on the full joint density **near the tested triple** does not force a smaller order of source overlap. The following absolutely-continuous
counterexample breaks that shortcut **[X]**.

Set $`N=\mathbb R`$. Use a geodesic coordinate $`x`$ on
$`\mathbb H^1`$. Its Riemannian arclength is Lebesgue measure $`dx`$, and $`B(0,r)=(-r,r)`$. Test the
lemma at $`(t,s_1,s_2)=(0,0,0)`$.

Choose smooth probability densities $`g_0,g_1`$ on $`\mathbb R`$ with disjoint supports and
$`g_0(0)>0`$. Thus, $`g_1`$ vanishes on a neighbourhood of zero. Draw a component label $`Z`$ with
$`\Pr(Z=0)=\alpha\in(0,1)`$.

In both components, let $`U_i=|S_i|`$ be uniform on $`(0,1)`$. Draw two fair signs independently of
each other and of $`(U_1,U_2)`$, and use them to form $`S_1,S_2`$. Each source is therefore uniform on
$`(-1,1)`$ with density $`1/2`$. Conditional on $`Z`$, draw $`T`$ independently of the sources with density
$`g_Z`$.

When $`Z=0`$, draw $`U_1,U_2`$ independently. When $`Z=1`$, couple $`(U_1,U_2)`$ with the modern
positive-parameter Clayton form at a fixed parameter $`\theta>0`$. It is used here as an ordinary
copula, a joint law with uniform margins. No time to an event is implied. Define $`C_\theta`$ as the joint cumulative probability up to $`0<u,v<1`$ and $`c_\theta`$ as its mixed derivative. Setting either argument equal to one in the cumulative probability gives the uniform margin for the other argument. For $`0<\varepsilon<1`$ the integral on the smaller square follows by evaluating the cumulative probability at its four corners. This form reparametrizes Clayton's 1978 survival-association model.

```math
\begin{aligned}
C_\theta(u,v)&=(u^{-\theta}+v^{-\theta}-1)^{-1/\theta},\\
c_\theta(u,v)&=(1+\theta)(uv)^{-1-\theta}
 (u^{-\theta}+v^{-\theta}-1)^{-2-1/\theta},\\
\int_\varepsilon^1\!\int_\varepsilon^1 c_\theta(u,v)\,du\,dv
 &=1-2\varepsilon+C_\theta(\varepsilon,\varepsilon)\longrightarrow1.
\end{aligned}
```

The limit verifies normalization despite the density's corner singularity. With axes assigned
arbitrarily, the signed mixture has the following Lebesgue density almost everywhere:

```math
f_{T,S_1,S_2}(t,x,y)=
\frac{\alpha}{4}g_0(t)\mathbf 1_{\{|x|,|y|<1\}}
+\frac{1-\alpha}{4}g_1(t)c_\theta(|x|,|y|)
 \mathbf 1_{\{0<|x|,|y|<1\}}.
```

The construction is therefore absolutely continuous. On a sufficiently small neighbourhood of the
tested triple, $`g_1`$ vanishes and the full density is $`\alpha g_0(t)/4`$. Hence that density is locally
bounded. The relevant marginals are

```math
\begin{aligned}
f_{S_1,S_2}(x,y)
 &=\tfrac{\alpha}{4}\mathbf 1_{\{|x|,|y|<1\}}
 +\tfrac{1-\alpha}{4}c_\theta(|x|,|y|)
 \mathbf 1_{\{0<|x|,|y|<1\}},\\
f_T(t)&=\alpha g_0(t)+(1-\alpha)g_1(t),\\
f_{T,S_i}(t,x)&=\tfrac12[\alpha g_0(t)+(1-\alpha)g_1(t)]
 \mathbf 1_{\{|x|<1\}}.
\end{aligned}
```

These formulas make the one-source, target, and target-source density versions continuous at the
tested points. The copula density is continuous on $`(0,1)^2`$. Its diagonal blow-up therefore
persists on positive-measure open sets in every neighbourhood. Thus, the pair density is essentially
unbounded near the origin because

```math
c_\theta(r,r)\sim(1+\theta)2^{-2-1/\theta}r^{-1},\qquad
C_\theta(r,r)\sim\lambda r,\quad \lambda=2^{-1/\theta}>0.
```

At the origin, $`f_T=\alpha g_0`$, $`f_{S_i}=1/2`$, and $`f_{T,S_i}=\alpha g_0/2`$. The boxed
right-side ratio therefore equals one. For $`0<r<1`$, put
$`G_0(r)=\int_{-r}^{r}g_0(u)\,du`$. For all sufficiently small $`r`$, the disjoint target supports give

```math
\begin{aligned}
\Pr(A_r)&=2r-\alpha r^2-(1-\alpha)C_\theta(r,r),\\
\Pr(C_r)&=\alpha G_0(r),\\
\Pr(C_r\cap A_r)&=\alpha G_0(r)(2r-r^2).
\end{aligned}
```

Substitution and cancellation now give

```math
\frac{\Pr(C_r\cap A_r)}{\Pr(C_r)\Pr(A_r)}
\longrightarrow \frac{2}{2-(1-\alpha)\lambda}>1.
```

For example, take $`\alpha=1/2`$ and $`\theta=1`$. Then $`\lambda=1/2`$. The limiting ratio is $`2/(2-1/4)=8/7`$. Its logarithm is positive, while substituting the smooth marginal densities gives $`\ln 1=0`$.

The locality of the density bound matters. At a fixed target value where $`g_1`$ is positive, substitute $`u=v=r`$ in the density above. This gives

```math
c_\theta(r,r)=(1+\theta)\,r^{-1}(2-r^\theta)^{-2-1/\theta}.
```

It diverges as $`r`$ decreases to zero. Continuity away from the axes gives positive-volume regions above any fixed bound. This example has no global bound on the full density. A bound near the tested triple controls the overlap restricted to the target ball. The source overlap integrates over **all** target values. That is why the latter can still have order $`r`$. The example does not prove that pair local boundedness is necessary.
To discard each overlap separately one needs control of that term. In other examples the two errors could cancel in the ratio. Taking identical inputs would give a large overlap by construction, but the joint law would then lie on the diagonal. The example above has a density.

**Gauge and dimension boundary.** Keep the continuity and positivity assumptions. Let $`v_i(r)`$ be the source ball volume for input $`i`$, let $`a(r)`$ be a positive common scale that tends to zero and let $`\lambda_i`$ be the limiting relative volume. Suppose
$`v_i(r)/a(r)\to\lambda_i\in(0,\infty)`$. Also assume
$`\Pr(E_{1,r}\cap E_{2,r})=o(a(r))`$ and
$`\Pr(C_r\cap E_{1,r}\cap E_{2,r})=o(w_r a(r))`$. The unlogged limit then becomes

```math
\frac{\lambda_1f_{T,S_1}+\lambda_2f_{T,S_2}}
{f_T(\lambda_1f_{S_1}+\lambda_2f_{S_2})}.
```

With two positive constants $`a_1,a_2`$, radii $`a_1r,a_2r`$ in a common dimension $`d`$ give weights proportional to $`a_1^d,a_2^d`$. Now consider a separate case with unequal dimensions $`d_1<d_2`$. Keep continuity of all the one-variable and source–target densities and positivity of the target density. For equal radii the ratio of the second ball volume to the first tends to zero. Both overlaps are bounded by the events for the second input alone, with and without the target condition. Thus if $`f_{S_1}(s_1)`$ and $`f_{T,S_1}(t,s_1)`$ are positive, the first terms dominate their respective sums. If either coefficient vanishes, continuity alone does not determine which branch dominates or its replacement rate. Densities with
different units cannot be added without a declared reference and scaling rule. Equal numeric source
radii are therefore a gauge choice.

Hyperbolic curvature affects higher-order ball-volume terms, not the boxed leading identity. The
proof extends to same-dimensional smooth Riemannian source spaces with matched leading ball scales.
This fact narrows the result: curvature is not the mechanism that creates shared exclusions.

**What this leaves open.** The lemma proves no adaptive-kNN consistency, bias, variance, calibration,
global expectation interchange, PID-atom property, mixed-support result, or software refinement.
It does not authorize a Chebyshev-to-geodesic metric substitution. For two source pairs let $`\delta_1,\delta_2`$ be their two coordinate distances. The minimum $`\min(\delta_1,\delta_2)`$ can be zero when only one coordinate agrees. It is therefore not a metric on the pairs and a generic metric neighbour theorem does not automatically apply. **[O]**

The proof uses the classical addition rule for probabilities of unions and the symmetry of hyperbolic space. Ratcliffe gives
the latter geometry. Ehrlich et al. supply the analytic shared-exclusions formula and relative
precision in their Euclidean density setting. They do not supply this manifold-domain theorem.
The Riemannian-volume gauge and conditional bridge are repository work. The repository-derived
contribution, catalogued as project-defined, includes the assumption ledger and counterexamples.

A spatial index called a kd-tree divides points into regions to avoid testing all pairs. The current code uses this search for Chebyshev distances only. For the Lorentz model it compares pairs directly. Doubling a large sample can therefore multiply the number of distance calculations by about four. A faster search must preserve the rules for neighbours and points on the cutoff shell to compute the same result. It would not prove
estimator consistency.

#### Ranked research program

1. **Keep the deployable baseline finite and low arity.** Use categorical MGW SxPID on frozen,
   source-meaningful alphabets. Fit any quantizer on disjoint training data and report the changed
   estimand. This is the most credible current ecosystem path.
2. **Strengthen the low-dimensional continuous Wibral path first.** Add analytic and simulated
   calibration families for the existing Ehrlich estimator, with source exchange, gauge,
   neighbourhood-shell, strong-dependence, and sample-size trajectories. A negative or abstaining
   result is acceptable. This work directly tests the estimator already used by pid-rs.
3. **Extend the proved population bridge before an estimator.** The lemma above settles one local
   common-radius limit. It does not settle random kNN radii, shell counts, bias, or global
   integration. Prove those obligations for a declared manifold model before deriving an estimator.
4. **Treat intrinsic dimension as a diagnostic, not a replacement exponent.** The existing
   Levina--Bickel trajectory can reveal scale instability. It cannot authorize substituting an
   estimated dimension into the Ehrlich formula. A future intrinsic-manifold estimator must prove
   which marginal, joint, and disjunctive dimensions enter each branch and how their estimation
   error propagates.
5. **Keep mixed support separate.** The Schick-Poland paper supplies measure-theoretic direction but
   states that a tractable estimator remains open. Barà and colleagues give a narrower
   discrete-target/continuous-source estimator based on the Williams--Beer minimum over specific
   information. It is not the MGW/Ehrlich shared-exclusions redundancy. That method is a useful
   comparator, not evidence that the general Wibral construction or a hyperbolic version has been
   implemented.
6. **Do not import a generic high-dimensional MI correction unchanged.** Gao, Ver Steeg, and
   Galstyan show a strong-dependence limitation of kNN MI and propose a local-nonuniformity
   correction. Their correction is not a shared-exclusions estimator. Any transfer would have to
   rederive the correction for the target-intersected union regions and prove that PID
   reconstruction uses compatible MI and redundancy estimands.

The highest-value new-math target is therefore not “use a hyperbolic metric.” It is a consistency
theorem for the target-intersected source-union estimator on a declared manifold model. The theorem
must cover random radii, shell conventions, bias, and global integration. The best near-term
engineering target is different. Make low-dimensional categorical or Ehrlich analyses
reproducible, held out, resource bounded, and fast enough for offline ecosystem studies.

#### What would count as a sound new estimator

A candidate must pass all of the following gates before it enters a stable or ecosystem-facing
surface:

1. **Estimand identity:** state the pointwise and averaged functional, units, source gauge,
   reference measures, and lattice coordinates. State whether the result is categorical,
   continuous, manifold, or mixed-support SxPID.
2. **Population premises:** state row dependence, support, density, dimension, curvature,
   injectivity, finite-information, and tie assumptions. A sample diagnostic cannot prove them.
3. **Estimator argument:** derive every neighbourhood and count, prove the required limiting volume
   relations, and give bias, variance, or consistency conditions. A correct distance formula is not
   this argument.
4. **Algebraic correspondence:** show that redundancy and all MI terms refer to the same law and
   gauge. The declared Möbius reconstruction identities must hold without clamping.
5. **Independent controls:** include analytic laws, source permutations, nulls, near-deterministic
   stress, mixed-dimension counterexamples, and an oracle that does not read production answers.
6. **High-dimensional comparison:** compare against the unprojected abstention, a frozen projection,
   categorical/quantized MGW, joint MI or conditional MI, and direct held-out task loss. Equal
   information access and compute budgets are required.
7. **Resource and latency evidence:** record sample/source/dimension scaling, peak memory,
   cancellation, exact backend, and deployment-hardware benchmarks. A single fast fixture is not a
   complexity result.
8. **Application utility:** preregister the decision that the PID allocation can change and compare
   it with simpler baselines. If joint MI, conditional MI, ablation, or task loss answers the
   question, PID must remain an explanatory audit rather than a forced objective.

#### Concrete ecosystem meaning

For a sensor study, one row can contain frozen categorical camera, microphone, radar, and optional
thermal states. The target label can come from a separate measurement, with no copy of that label in the inputs. This design does not imply statistical independence. The MGW output allocates
target information among redundancy, source-specific terms, and joint-only terms under its own
event semantics. It does not estimate detection range, choose map coordinates, prove causal
necessity, or authorize a control action.

The practical calculation should normally be offline. Two or three modality banks keep the lattice
small. Four sources already require 166 lattice positions. Five sources are unsupported. Grouping
multiple cameras or microphones into one source can make the calculation feasible only when that
group has a fixed scientific meaning. Grouping changes the source variables and therefore changes
the PID question.

PID has a legitimate extra role when the full symmetric allocation matters. For example, consider two independent fair bits and let the target be one exactly when they differ. This is the exclusive OR (XOR) operation. With either input fixed the target stays fair. With both inputs fixed it is known. Each single-input MI is zero, while the joint MI is $`\ln 2`$ nats. Joint MI or
conditional MI can already detect that dependence. MGW SxPID adds a measure-specific allocation of
the joint information. If that allocation changes no scientific or engineering conclusion, the PID
calculation is unnecessary.

The detailed current-versus-proposed Galadriel and sensor-placement analysis is in
[the sensor and Galadriel guide](../PID_SENSOR_PLACEMENT_AND_GALADRIEL_GUIDE.md). It keeps
the current record-only studies separate from proposed placement research. It compares PID with
task loss, joint MI, conditional MI, ablation, coverage, and established placement objectives.

**How to check a comparison.** A reference calculation must recompute the expected answer from the inputs. Reading stored answers can test the file but cannot independently test the calculation. Keep tolerances fixed. If a method cannot decide a sign, report that outcome. Never replace a negative signed atom by zero or a proven zero by a small nonzero number.

Binning or adding noise can change the quantity measured. Shared names and common source code do not make two definitions equal. Agreement on selected data applies to those data. These examples do not establish causal effects, safety for deployment or full formal verification.

These sources describe process and durable evidence:

- [`MATHEMATICAL_PROBLEM_SOLVING_WORKFLOW.md`](../MATHEMATICAL_PROBLEM_SOLVING_WORKFLOW.md) and the
  corresponding [PDF](../output/pdf/mathematical-problem-solving-workflow.pdf).
- [`PID_MATHEMATICAL_AUDIT_PROTOCOL.md`](../PID_MATHEMATICAL_AUDIT_PROTOCOL.md).
- [`PID_DISCOVERY_VERIFICATION_AND_DURABILITY_BLUEPRINT.md`](../PID_DISCOVERY_VERIFICATION_AND_DURABILITY_BLUEPRINT.md).
- [`FORMAL_TOOL_ADOPTION_AUDIT.md`](../FORMAL_TOOL_ADOPTION_AUDIT.md).
- [`KNOWN_LIMITATIONS.md`](../KNOWN_LIMITATIONS.md).

These workflows preserve evidence. The workflows do not raise a theorem beyond its assumptions.

The guide uses these primary sources:

- [Makkeh, Gutknecht and Wibral](https://arxiv.org/abs/2002.03356v5) for finite categorical shared exclusions.
- The [account of information parts by logical implication](https://doi.org/10.1098/rspa.2021.0110).
- The [Ehrlich continuous-Sx paper](https://arxiv.org/html/2311.06373v3), especially Definitions
  1--2 and Equations 7--8 for the analytic formula and source gauge.
- The [Schick-Poland et al. measure-theoretic construction](https://arxiv.org/abs/2106.12393v2).
- The [Barà et al. restricted mixed-variable estimator](https://doi.org/10.1103/58bg-5n9s), which
  uses Williams--Beer minimum-specific-information redundancy rather than shared exclusions.
- [Williams and Beer](https://arxiv.org/abs/1004.2515v1) for the minimum of specific information $`I_{\min}`$.
- [Bertschinger et al. (2014)](https://doi.org/10.3390/e16042161) on bivariate finite-alphabet
  unique information.
- [Kraskov, Stögbauer and Grassberger](https://doi.org/10.1103/PhysRevE.69.066138) for estimating MI from neighbour counts.
- [Gao, Ver Steeg, and Galstyan](https://proceedings.mlr.press/v38/gao15.html) on strong-dependence
  limits and local nonuniformity correction for generic kNN MI.
- [Nickel and Kiela](https://proceedings.mlr.press/v80/nickel18a.html) for Lorentz-model geometry,
  not for shared exclusions or PID.
- [Ratcliffe](https://doi.org/10.1007/978-0-387-47322-2) for standard hyperbolic geometry, not for
  shared exclusions or PID.
- [Clayton (1978)](https://doi.org/10.1093/biomet/65.1.141) for the original survival-association
  model behind the reparameterized copula family used only in the pair-regularity counterexample,
  not for shared exclusions or PID.
- [Levina and Bickel](https://papers.nips.cc/paper_files/paper/2004/hash/74934548253bcab8490ebd74afed7031-Abstract.html)
  for the intrinsic-dimension diagnostic basis.
- [NIST DLMF Equation 5.4.14](https://dlmf.nist.gov/5.4.E14).
- [Rota's Möbius theory](https://doi.org/10.1007/BF00531932).
- [Hoeffding](https://doi.org/10.1080/01621459.1963.10500830).
- [Janson](https://doi.org/10.1002/rsa.20008).
- [Weissman et al](https://shiftleft.com/mirrors/www.hpl.hp.com/techreports/2003/HPL-2003-97R1.pdf).

The linked detailed reports give equation-level provenance. Each report marks the precise point
where each source stops applying.

[Previous · 5](foundations-5.md) · [Foundations](../MATHEMATICAL_FOUNDATIONS_2026_11.md) · [Full PDF](../output/pdf/mathematical-foundations-reader.pdf) · [Next · 7](foundations-7.md)
