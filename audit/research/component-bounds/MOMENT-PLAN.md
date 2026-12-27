# Can two moments improve the sign decision?

Sepehr Mahmoudian · 26 December 2026

## Question and limits

A local informative or misinformative component of categorical shared
exclusions can be small. Which components can be enclosed to four parts
per million using only positive rational arithmetic after the possible
agreement patterns and their masses are known? Can the difference of the
two intervals decide the sign without high powers of counts? Direct
integer products already decide the exact sign. This work asks what a
less detailed description of the integral can guarantee. It cannot
establish a gain in prediction or in measurement precision.

This is retrospective. The fourteen archived tables, their reference
atoms, the second-order results, failures of a raw and a paired fourth
order and a simpler upper bound are known. Fix this additional method
and the comparison before computing its results. Use the original
[plan](PLAN.md) and [upper endpoint plan](ENVELOPE-PLAN.md), the same
sources, auxiliary distributions, supported references, limits,
toolchain, evidence policy and scope. No statistical, prospective,
independent, priority, performance, library or operational claim.
No result depends on counting an extra observation.

## Proposed construction

For a supported row put $u>0$ equal to the probability covered at
the node. A zero mass for any maximal uncovered pattern gives a
zero component. Otherwise $k$ masses $w_i$ are positive. Take
independent integration uniforms on the respective intervals
$[0,w_i]$, with sum $Z$, mean $\mu$ and central moments $v$ and
$m$ of orders two and four. Write $q=(Z-\mu)^2/\mu^2\in[0,1]$.
Its mean is $a=v/\mu^2$ and second moment $b=m/\mu^4$.
Set $r=\mu/(u+\mu)$ and $J=(k-1)!\prod_i w_i/(u+\mu)^k$.
Pair the two equal-density signs of the centred offset.
The mean to enclose is $J$ times the expectation of the function

$$F(q)=\tfrac12[(1-r\sqrt q)^{-k}+(1+r\sqrt q)^{-k}].$$

This function should have a power series with positive coefficients
in $q$ up to and including $q=1$. Evaluate it on rationals without
square roots by adding the two numerators over the common denominator.
Check the full formula and derivative signs including zero.
Use the classical theorem of Denuit, Lefèvre and Shaked,
[The s-convex orders among real random variables, with applications,
Theorem 5.2, p. 601](https://files.ele-math.com/articles/mia-01-56.pdf#page=17)
(1998, paper SHA-256 `c84ce84e2c9dcb01728e808d19693bd53612fe3c1df7145a0d7d0e907daea2cc`).
It concerns random variables on a bounded interval with a prescribed
mean and second moment. For a function with nonnegative third
derivative use the two distributions matching these moments on
$\{0,b/a\}$ and $\{(a-b)/(1-a),1\}$. Derive the weights.
Independently prove the lower and upper inequalities by quadratic
interpolation with a double interior node. Treat equalities and
degenerate moments explicitly. The endpoints can only be called
sharp over the enlarged moment class. A two-point distribution of
the squared offset need not arise from sums of uniforms. Their
arbitrary symmetric lifts still validate Taylor comparisons which
use only these moments, symmetry and support. Check the direction
of both endpoints against second order, paired fourth order and
the upper chord of the original integrand. Stronger assumptions on
the actual distribution may yield still better bounds. Do not
attribute the classical extremal theorem to this project.

## Fixed evaluation

At `9ccb3580bcafa63f6982a08f8669efddb6b0585a` use
`audit/archive/retained-worktree-fragments-20261113/payload/shared-pending-v1/output/data/component-bound-screen-20261011/input-analysis.json.txt`
with SHA-256 `b9061eb4c84ff9d3a5372ce359df5b78524cb23b44e89177e4947ce7bfba633c`.
Keep the entire file inert. Read only the JSON as data, never execute
archived payloads or transfer authority. Use a separate input copy
extracted by a reader with this digest and a full row and node check.
Every recorded reference with positive count enters, each component
and node once. Use ordinary inversion as an independent test and a
directed enclosure for every nonzero value. In both Python modes
require the original 3,924 local and 504 averaged component intervals,
2,085 and 184 positive, and the published second-order counts at
one per cent and four parts per million. Use the arithmetic midpoint
guarantee $(U-L)/(2L)$ for $L>0$. Report both thresholds for the new
interval alone. Compare signed averages by subtracting endpoints
in the correct order. Require 252 exact-product signs and all
earlier 45, 4, 148 and 55 dispositions before the comparison. Reject
any incorrect newly resolved sign. Report the total for each sign and
all unresolved cases, including no improvement. No average of log
arguments and no relative error at zero. These dependent tables are
a census of one known collection, not a resampling exercise.

Apply both formulations to every case in the preregistered small
grid in the previous plans, with exact comparisons and a direct
product check including ties. For fixed small inputs test negative
cases including an incorrect moment, an omitted weight, a support
error, a sign swap, lost multiplicity, integer and Boolean confusion,
an invalid domain and a false improvement claim. Record all changed
algorithms and controls before using them on the tables. Keep all
development failures and full inputs in the ledger. Add `Moment`,
`Quadratic` and `MomentApplication` as possible Lean routes to the
algebraic claims. A conditional result about monomials or an
expansion has to be identified as such. It cannot establish the
whole analytic or executable claim. Apply the same stock replays,
negative checks and trust boundary as the earlier plan.

## Choices

| Alternative | Decision and reason for reconsideration |
|---|---|
| Keep the current calculation | Baseline. Appropriate when its intervals settle the question. |
| Direct count products | Required sign comparator. Large integers can be expensive. |
| Direct directed logarithms | Independent check with explicit precision. Prefer when the exact magnitude matters. |
| Evaluate the two-source closed form | Recommended on a four-cell table. Does not scale directly to many widths. |
| Single-width logarithm | Can be much stronger at large width. Use when available. |
| Maximum and minimum over the box | Cheap comparison. Ignores where the mass lies. |
| Average the endpoint chord | Strictly better upper endpoint for positive widths by convexity. Check this too. |
| Second-order Taylor | Required baseline. Ignores fourth moment information. |
| Paired fourth order | Compare explicitly. Its behaviour changes with shape. |
| More terms of the central series | May be necessary. A fixed length need not resolve all ratios. |
| Quadrature on sampled box points | Useful for exploration. Reject without a rigorous error calculation. |
| Use the first two moments of the squared offset | Chosen for positive rational evaluation and a provable domain. Test it against all simple endpoints above. |
| Use the full density of the sum | Can improve the moment bounds. A different cost and proof. Reconsider when two moments are inadequate. |

The initial proposal and cited theorem were visible to the implementing
reviewer. Request separate first critiques before testing the proposal.
No search for a different threshold or favourable subset after inspection.
