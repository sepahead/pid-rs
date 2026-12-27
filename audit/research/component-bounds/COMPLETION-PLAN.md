# Endpoint comparisons and range reduction

26 December 2026. Preserve all earlier protocols. This supplement
specifies how to check the remaining comparisons before the
formal arguments. It adds no selected data, estimator, comparison
or threshold. Both first reviews of the primitive calculation
derived the power-sum conditions and checked the coefficients
and nodes from shared plans and the working mathematical sources.
They did not run the proofs or inspect other critiques. One also
identified a strict remainder argument through the reciprocal
factor. Use this account separately from the weaker sign proof.

For the comparison of the two rules, a quadratic upper bound for
either sign of the basic function can be integrated. The resulting
quadratic in the squared radius has its two nonconstant coefficients
divided by three and five. Evaluating it on the mixture extremizer
then recovers the original bound. Test strictness at positive
arguments by expressing each nonconstant function as a positive
multiple of the reciprocal, keeping a strictly positive factor
under each divided difference. If the strict comparison needs
further analysis state the weaker checked result explicitly.
Use `PositiveDifference`, `StrictPrimitive`, `Mixture` and
`Nested` under the same earlier calculus and finite real imports.
Include endpoints, nonnegative weights, the allowed moment domain
and the case of one width. No automatic transfer to measured
timings, signed errors or arbitrary nonuniform input distributions.

For the series use [the earlier positive odd tail](../../formal/real-log-odd-tail/README.md)
and [Mathlib's derivative](https://github.com/leanprover-community/mathlib4/blob/d13f23b723b8a846827a245b89c10fc7d3f11612/Mathlib/Analysis/SpecialFunctions/Log/Deriv.lean#L263).
Keep the previous formal statement, proof, controls and receipts.
Try the simpler fixed-denominator comparison on a real interval.
When proving a tail bound at $z$, hold $1-z^2$ fixed and positive
while comparing derivatives at $0\le y\le z$. Check both signs and
the endpoint. Scale back to a real ratio $2^e h$ with nonnegative
integer $e$ and $1\le h\le2$. Require the same explicit polynomial
sum, same tail denominator and same midpoint convention as in
`compare.py`. Prove an additive width inequality before dividing.
Test $z=0$, $h=2$, $e=0$, a positive average with zeros, the two
promised guarantees and the shorter rules with one and four terms.
The comparison concerns a sufficient certificate. Do not equate
it with an observed error or a lower bound on all possible methods.
Use `LogSeries`, `RangeReduction` and `LogGuarantee` with the
same allowed imports. The declarations can be checked against the
Python calculation without presuming code refinement.

These alternatives follow the original plans and the prior
written critiques suggesting both range reduction and the
stronger shape comparison. Retain all earlier failures. Use
`BoxChecks` and the changed version `BoxWrong` for applications.
Add checks of the exact small-width argument, weights, sign of
the mean and log series, including false expressions and omitted
premises. The earlier smaller set of calls remains an intermediate
attempt. Use the same time and memory limits, software, dependencies,
axiom policy and refusal rules. No blind or independent validation.
