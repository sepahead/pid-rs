# Additional comparisons before evaluation

Sepehr Mahmoudian · 26 December 2026

This supplement follows two separate first critiques of the
[moment plan](MOMENT-PLAN.md), SHA-256
`90a5591606904125a124f936505aab4b7b440cb51b486f495db38e76a16e438a`.
The original comparison stays in place. These alternatives were
proposed before any new moment calculation on the grid or recorded
tables. They are additional retrospective checks on exposed material.
The plans, inputs, scope, execution limits,
stop rules, ordinary and optimised modes, allowed axioms and trust
boundaries are unchanged. Add modules `Mixture` and `SmallWidth`
for corresponding proof obligations if needed.

1. For the same bounded variable $q$ of mean $a$, compare the moment
   interval to $J[F(a),1-a+aF(1)]$ using convexity. Compare to the
   original chord $JF(1)$ as an upper bound. Require containment.
2. Both first reviews independently suggested exploiting the shape
   of a sum of uniforms. Check Theorem 5.4 and its proof in Denuit,
   Lefèvre and Shaked, pp. 605–606. Derive and verify the scale
   mixture argument directly. For $k\ge2$ the variable $|Z-\mu|/\mu$
   has nonincreasing absolutely continuous density $g$ on $[0,1]$,
   with $g(1)=0$. Check this by convolution, including equal widths
   and gaps between widths. Its law should be that of $RV$ with $V$
   uniform on $[0,1]$ independent of $R$ with density $-s g'(s)$
   at $s\in(0,1)$. Then $R^2$ has mean $3a$ and second moment $5b$.
   Use the same two-point construction with
   $H(y)=\int_0^1 F(yx^2)\,dx$. Its proposed rational numerator is
   $\sum_{2j+1\le k-1}\binom{k-1}{2j+1}(r^2y)^j$, denominator
   $(k-1)(1-r^2y)^{k-1}$. Require strict containment for genuine
   positive widths with $k\ge2$ by lifting the two mixing laws.
   Keep the first moment rule of the earlier plan for $k=1$ in this
   comparison. The mixture would then be a point at radius one
   and evaluating its integral would require a logarithm. Report
   the fallback explicitly and give separate totals by $k$.
3. For $k\le3$ the full widths are unnecessary for an exact local
   ratio. Check the elementary symmetric identities using $k,r,J,a$
   alone. Use $s=1-r$, $t=1+r$, $E=2r^2(1-3a)$. For one, two and
   three widths test that the positive ratio minus one equals,
   respectively, $J/s$, $J/(st)$ and $J/[s(st^2+Et-J/2)]$.
   Verify the last denominator against the product of the three
   positive pair sums including covered mass. Compare with the
   alternating product at every point. Do not equate omission of
   shape in a bound with loss of information in the inputs. Do not
   claim optimality over distributions of genuine widths.
4. Include the elementary log series with binary range reduction.
   For an argument $h$ in $[1,2]$, use $z=(h-1)/(h+1)$. Sum the
   first $j$ terms of twice the inverse hyperbolic tangent series.
   The remaining sum is between zero and
   $2z^{2j+1}/[(2j+1)(1-z^2)]$. Include the integer multiple of
   $\ln 2$ separately. Compare the two-term and five-term versions
   at both thresholds. Test that they always meet one per cent and
   four parts per million respectively on positive component
   intervals, including averages. Require full sign comparison
   as before. Use a separate longer series with exact rational
   arithmetic or outward rounding to check containment. Where
   a high-precision interval and a proposed bound are too close
   to order by interval arithmetic, mark that comparison unresolved
   unless an exact inequality or a common partial sum proves it.
   No inference about signed relative precision from unsigned
   bounds. This alternative has fixed series length after range
   reduction. Exponential cost of forming the alternating product
   for general $k$ remains an issue.
5. On each positive box, also compare the minimum single-width log
   upper bound to the new upper bounds with a rigorous enclosure.
   Keep inconclusive or equality cases. Report any case in which
   the single-width bound alone is better. Do not pick a comparison
   after seeing which method gives the best result.

Use exact rational arithmetic with positive denominators. Do not
describe all operations as positive, since subtraction occurs.
Record the origin of the uniform-mixture idea in the earlier
literature, the contribution of the critiques and the scope of any
new derivation. No application improvement is assumed. The existing
count-product algorithm remains the decisive exact sign comparison.
