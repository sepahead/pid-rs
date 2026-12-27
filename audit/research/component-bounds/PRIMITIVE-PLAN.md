# Two proof routes to the moment comparison

26 December 2026. Preserve the earlier plans, routes, status and
execution records. In particular retain the density argument in
[the additional comparisons](COMPARISONS.md). The analytic methods
and proposed claims in this supplement are deterministic and
retrospective. No new method selection or empirical calculation.
The current comparison results and endpoints are already known.
The original inversions, quadrature integrals, analytic hypotheses,
failure rules, development limits, axiom and stock replay policy
are unchanged. Obtain two separate first critiques of the
following proof strategy before attempting it.

## Can one dispense with the density when proving the inequalities?

The same bounds might follow without the shape theorem for a
convolution density. Work with the actual alternating sum of
logarithms. Keep the written proof from Denuit, Lefèvre and Shaked
and the actual density calculation for interpretation and strict
comparisons. The following route is to prove the weak inequalities
directly. Include all powers, weights, quantifiers and support
conditions. Report separately what was formally checked.

Fix positive widths and positive covered mass. Use the same
notation as in [the moment plan](MOMENT-PLAN.md). Try this order.

1. Obtain the quadratic interpolation inequalities by algebra. On
   the unit interval use the class of nonnegative functions whose
   divided differences through order three are nonnegative, with
   an explicit choice of each extension at a repeated point.
   Prove closure under addition, product and powers by telescoping
   each difference. Include positive constants, the variable and
   the function $1/(1-tq)$ for $0<t<1$. Express the even numerator
   and the odd numerator divided by the offset by a two-term
   recurrence multiplying by $1+z$, $z^2=tq$. This covers $F$
   and the mixture function $H$ for all allowed $k$.
2. Take successively two differences about $p$ and a third about
   $r$, where $p$ is the interior node and $r=0$ for the lower
   bound or $1$ for the upper. The error is a nonnegative function
   times $(q-p)^2(q-r)$. Check both two-point laws, means, second
   moments and denominator signs. Evaluate any quadratic by the
   prescribed moments. For the basic rule put $q=x^2/\mu^2$ and
   use the even polynomial argument of [the derivative check](TAYLOR-PLAN.md).
3. For the mixture rule, $k\ge 2$, the paired integrand at offset
   $x$ is $K(x)$ including its factorial and $c^{-k}$ where
   $c=u+\mu$. The integrated expression $\int_0^x K(y)\,dy$
   is $x$ times the same scale times $H(x^2/\mu^2)$. Prove this
   from the two reciprocal powers of order $k-1$, including zero.
   A quadratic $A+Bq+Dq^2$ bounding the average thus bounds the
   primitive by a polynomial $Ax+Bx^3/\mu^2+Dx^5/\mu^4$ times
   this scale. Its derivative has coefficients $A,3B,5D$.
4. Subtract the true kernel from its polynomial majorant (reverse
   for a lower bound). The residual need only have nonnegative
   primitive on $[0,\mu]$. Does this property survive successive
   convolutions with centred uniform intervals? For an even
   residual the primitive is odd. After adding a centred interval
   of half-width $b$, the new primitive at $x\ge0$ is the integral
   of the old one from $x-b$ to $x+b$, up to normalization.
   Its interval reflected below zero cancels by oddness. The
   part from $|x-b|$ to $x+b$ is nonnegative. Reduce the allowed
   interval at each step. The final centred value is twice the
   preceding primitive at the final half-width, divided by the
   width for normalized averages. Use differences of the actual
   one-dimensional antiderivatives to avoid hidden assumptions.
   Check the empty step, last step, negative side, zero widths,
   normalization, and differentiability throughout. Compare the
   resulting formula with the actual mixture using $3a,5b$.
5. For actual widths, derive the inequalities on $a,b,3a,5b$
   separately, including strictness or explicit boundary branches.
   Preserve the simpler one-width fallback. A conditional result
   on an arbitrary pair of moments does not check this link.

## Selection and limits

Keep the twelve alternatives in the earlier plans. For the proof,
direct rational arithmetic is preferred in examples. Bounds on a
derivative can give simpler but weaker results. Citing the
classical theorem alone leaves the correspondence to the uniform
box open. A full distribution formalization has additional
measure-theory dependencies. A power series argument needs
justification of convergence. Formal calculus on a general Hermite
remainder would need endpoint and multiplicity checks. A fitted
approximation, simulation, bare SMT numerator test or finite grid
alone cannot certify a uniform statement. Try the algebraic
divided differences and odd primitive with a separate paper proof
through densities. Reconsider the route on any sign, regularity,
scaling, domain, coverage or replay discrepancy.

Use `Quadratic`, `MomentApplication`, `Mixture`, `SmallWidth`
and, for separate subjects under the same plan, `Differences`,
`RationalPair`, `Quadrature`, `WidthDomain`, `OddPrimitive`,
`OddShift`, `OddBounds` and `MixtureApplication`. Only import
the earlier finite real, calculus and interval-integral material,
these named modules and the earlier named dependencies. No extra
axioms, native decision procedures or placeholder proof steps.
A result about the extremal weights alone cannot establish
the atom comparison. No statistical, Rust, timing or priority
conclusion. A failed proof remains a failure of that attempt.
Use the same adverse changes, kernel checks, source inspection
and publication checks as for the other components.
