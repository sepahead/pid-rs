# Which upper bounds need to be evaluated?

Sepehr Mahmoudian · 26 December 2026

This additional deterministic question arose during first review of
[the original plan](PLAN.md) (SHA-256
`751f9623d8cccd00a31056c1d99882ba4db6d92e7d369f074face1fbc0e6422c`).
Use the same original sources, exact component, strict positivity,
assumptions, toolchain, axioms, allowed files and execution limits.
Keep both plans. This is a separate, retrospective analysis. An
advisory model critique proposed a stronger comparison before this
plan. The construction and examples are visible to the implementing
reviewer. No blind or independent confirmation is claimed.

Consider three upper bounds on a local informative or misinformative
component. In addition to the second-order and paired fourth-order
upper bounds use the upper bound obtained by replacing the integrand
by its maximum on the box. Is one of these three redundant in the
minimum? Test whether keeping the rectangle and the paired fourth
alone always suffices for this purpose. The initial plan compared
only two orders and separately proposed intersecting intervals.
The advice to retain second order when it beats fourth order needs
this additional check.

Let $p=k+2$, $B=k(k+1)v/(2\mu^2)$ and let $G$ denote the rectangle
upper bound, including $u^{-k}$. Assume $k\ge1$ and all $k$ widths
positive. Test the implication $U_{4s}\ge U_2\Rightarrow U_2>G$
for these moments. Check $m\le v\mu^2$ and $m\le3v^2$ from the
actual auxiliary distributions, the sharper one-width relation
and every integer endpoint. Challenge the implication without the
moment assumptions. Check the first comparison directly and by
division by $G$. In particular test $U_2/G=(1+d)^{-k}+Bd^2$.
Do not infer a comparison of lower endpoints or a speed benefit.
Do not suppress the simpler one-width bound or a direct evaluation.

In addition to the checks in the original plan, test shape changes
at fixed $k=2,d=5/3$, using two equal widths and both ratios 1:9
and 1:4. Use a scalar tie constructed by equality only as a check
of the scalar formula. Include positive-width examples where each
of the two proposed remaining rules is necessary, an example
where a simpler log bound helps and a case with a zero width.
Bind the grid at 3, 108 and 39,366 node and law pairs. Include
rejection of a missing factor of two, wrong exponent or a scaled
test applied before excluding zero widths. Use a separate Lean
module `Envelope` for the minimum argument. Use additional modules
for moment identities and order estimates if needed. Retain all
controls, development attempts and unresolved correspondence
questions. A proof of conditional algebra alone leaves moment,
integral and event premises to be checked separately.

The comparison uses the original twelve alternatives. In addition
consider omitting the second upper bound only when the implication
has been proved. A direct rational minimum needs no bisection. A
root bracket helps explain the change of order to a reader. A
minimum over three upper endpoints need not be the best possible
bound and need not be the least costly. Reject the new simplification
if a premise or inequality fails. Revisit the rule if other bounds,
costs, an approximation budget or a different integral are specified.
