# Can a higher order give a worse upper bound?

Sepehr Mahmoudian · 26 December 2026

## Question and known evidence

Estimate an informative or misinformative **local** atom at one supported categorical observation, in nats. The definition is from [Makkeh, Gutknecht and Wibral](https://arxiv.org/abs/2002.03356v5), equations (6) to (8), (13) and Appendix A. Use the same nonempty antichains of nonempty subsets, the inclusion order and distinct source or target-conditioned agreement distributions. Retain every pattern, even a pattern of mass zero. The [archived project derivation](../../archive/retained-worktree-fragments-20261113/payload/shared-pending-v1/output/POSITIVE_CATEGORICAL_COMPONENT_BOUNDS_2026_10_11.md.txt) has SHA-256 `e59526bddcd8eb725363229642a5b02ebca1847aed2bf6270182ba493f68ef46` at `9ccb3580bcafa63f6982a08f8669efddb6b0585a`. It gives the integral and bounds, including the warning after (10). It is historical evidence. Do not edit the earlier files. This is a new, retrospective verification and extension. It does not revive an old release or promote a failed draft.

A review has supplied a counterexample to the stronger claim that pairing positive and negative offsets always improves on the second-order upper endpoint. The earlier note makes no such promise. For covered mass 1/5 and two widths 2/5, the old second and raw fourth upper bounds are 76/9 and 1772/81. Reapplying (10) gives 14188364/1265625 between them. Also distinguish the geometric and arithmetic midpoints in (16), and require a **maximal** uncovered cell in the relative rarity claim. The reviewed examples, their solutions, other checks and older source material are exposed. These facts cannot earn first-attempt, blind, external, human or statistical replication credit.

## Additional question before computing a cutoff

Can a user tell which upper bound is tighter from the ratio of total width to covered mass alone when the shape is fixed? A shape keeps all widths in fixed proportions. Test the following project derivation. No priority claim. Seek a theorem on a real variable, not a fit to a grid.

Let $k\ge1$ be the number of maximal uncovered patterns. First handle zero widths by giving a zero integral. Otherwise let $w_i>0$ be their masses, $u>0$ the covered mass and $\mu=\sum_i w_i/2$. Let $v$ and $m$ be the second and fourth central moments of the sum of independent auxiliary uniforms on $[0,w_i]$. They describe the integral and impose no sampling assumption. Set $d=\mu/u$ and $c=(k+2)(k+3)m/(24v\mu^2)>0$. Hold $k$ and $c$ fixed under a common change of width scale. Check by substitution that $U_{4s}\le U_2$ if and only if

$$
 c d\left[1+(1+2d)^{-k-4}\right]\le \sum_{j=1}^{k+2}(1+d)^{-j}.
$$

Expected proof. The left side is strictly increasing by differentiation and a Bernoulli inequality, and the right side is strictly decreasing. At zero the left side vanishes and the right side is positive. As $d$ increases the left side exceeds $k+2$. Check continuity, strictness, limits, signs, the equality case and both orders. Construct probability distributions of the indicated shape on both sides. The upper endpoint comparison is not a comparison of the true errors of two point estimates. Check whether intersecting valid intervals gives a safer selection rule.

## Verification to perform

- Extend [the finite proof group](../statement-proofs/PLAN.md) under the same Lean version, mathlib revision, standard axiom policy, ceilings and recorded trust. Allow real calculus, the interval integral, finite sets and finite sums. In the new group, use `BoxOrder` for localization by adding subsets of maximal uncovered patterns, `BoxIntegral` for successive differences as iterated integrals with all integrability premises, `BoxBounds` for the two endpoints, zero and strict positivity, and `BoxSupport` for local and averaged support transfer. Use `Relabel` and `Permutation` for value and index bijections including transport of weights, outcomes, nodes and atom averages. Use `Switch` for the scalar comparison with actual endpoint expressions, and `SwitchRate` for monotonicity and the unique crossing. Split modules further if compilation requires it, recording the change before use. Include tested formulas, actual applications with changed conclusions or missing assumptions and a fresh kernel replay. Preserve earlier versions. A leaf lemma is not the whole result.
- Use exact rational calculations independent of the displayed arithmetic. Include both unscaled and scaled coordinates, a nonmaximal uncovered cell of vanishing mass, an actual zero width, a skew distribution where symmetry cannot be used, one source, two equal widths and unequal widths, and the original and symmetric fourth-order endpoints. Require agreement with ordinary inversion for all pattern counts 0, 1 or 2 outside a single full-match row for one, two and three coordinates. Compare bounds by positive products or exact rational inequalities. On any finite grid check every intended example, including equality, and label the domain. Use rational bisection and certify endpoints of any reported root bracket. Keep test cases for a missing width, a wrong sign, a changed constant, a spurious equality and an unsound integer or Boolean coercion. No estimates of sampling variation.
- Use Python 3.15.0 in both ordinary and optimized isolated modes. Use Z3 4.16.0 and cvc5 1.4.2 for exact algebraic challenges if they cover the claim, with the same status, witness, premise and 90-second rules as [the previous group](../statement-proofs/BRIDGE-PLAN.md). Do not ask for numerical solver evidence for a transcendental identity. No random or fitted data. Stop a check on an unexpected diagnostic, missing case, unverified term, counterexample or unexplained disagreement. Preserve the affected result as open and resolve the first wrong step.
- For every successful part identify the published premises, actual formal types, analytical correspondence, limitations, the numerical check and the original study. Repeat both Python modes and the applicable publication checks on the final files. Use the current guide for the new derivation. Do not attribute this calculation to prior versions. Keep the two earlier formulae and the new comparison distinguishable.

## Choice of method

| Option | Cost, risk and use |
|---|---|
| Leave an ambiguous summary | Cheapest. Can imply that the higher order always wins. Reject. |
| Evaluate the two-source log directly | Preferred with the four masses for this example. Does not compare the two approximation rules. |
| Use the rectangle | Simple endpoints, often wide. Keep as an independent limit. |
| Use a one-width upper bound | Captures relative rarity. Can miss the effect of several small widths. |
| Always take the second order | Inexpensive, can waste precision. Retain it when tighter. |
| Always take the raw fourth order | More moments and sometimes worse. Keep its failure example. |
| Always use paired offsets | Valid for symmetric offsets, tighter than raw fourth. Compare with second explicitly. |
| Integrate numerically | Useful for exploration. No guarantee without a rigorous remainder. |
| Use more positive series terms | A controlled alternative when the relative widths are small. Test its large-ratio limit. |
| Fit a threshold to examples | Inadequate for all shapes and cannot certify a crossing. Reject. |
| Derive an exact threshold at fixed shape | Choose for explanation and a falsifiable quantitative consequence. Keep its domain explicit. |
| Intersect the valid intervals | Choose if both are computed. Improves or preserves the certificate without guessing which formula wins. |

One shared development and review environment with visible tests. Two separate first reviews examined the inverse, support, failure examples and proof scope. Request separate first critiques of the endpoint comparison before implementing it. Reconsider the route on a contradiction or an unmet assumption. No executable refinement, human endorsement, external priority, controller advantage or practical speed claim.
