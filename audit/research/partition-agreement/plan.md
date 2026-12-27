# Can two sensor records be made interchangeable by renaming their labels?

**Task 1, 22 December 2026. Exploratory, with an exposed proof idea.**
A model suggested a candidate bound by considering duplicated streams
and the known NEST event mismatch. The same researcher can edit the
argument and its checks. No independent judge, confirmation sample,
blind selection, general scientific priority or human review is claimed.

## Exact question and rejection rule

Let two categorical sources have a joint law on two finite alphabets.
Retain only labels of positive mass. Denote a cell mass by $c$, its row
and column masses by $a,b$ and the mass of either match by $u=a+b-c$.
Use natural logarithms. For each positive cell add the two informative
unique atoms from [Makkeh, Gutknecht and Wibral, 2021](https://arxiv.org/abs/2002.03356v5),
equations (6) to (8), (13) and (15). Average with the original cell
masses. Call the resulting mean $D$. It equals the sum of
$c\ln(u^2/(ab))$ over positive cells and is independent of the target.
Let $e$ be one minus the largest total cell mass of a partial matching
of rows to columns. A matching uses each row and column at most once.
The proposed universal inequality is $D\ge (\ln4)e$.
Check equality and optimality of the constant, including a constant
source paired with a fair bit. Reject the claim on a single valid
counterexample or an unclosed step. Keep the limits of each check visible.

The proposed proof assigns cell weight
$\max(0,1-\ln(u^2/(ab))/\ln4)$ on positive cells and zero elsewhere.
Check both sums at most one by minimising the logarithm at fixed cell
and row mass. Test the case of one large cell and arbitrarily many
small cells. Then justify the step from fractional to ordinary
matchings for rectangular alphabets, zeros and irrational masses.
Check the formula separately against the published definition.
Compare a different bound from variation of information, direct matching
and exact label agreement. Test whether a bound using only the signed
unique atoms can hold for all targets. Try to separate the new input
from the subset entropies with matched distributions. Keep any examples
labelled by the selection that found them. This is a new project
argument if it survives. Review the literature before any stronger claim.

## Scope of verification

Fixed reference software `9ccb3580bcafa63f6982a08f8669efddb6b0585a`.
The paper PDF has SHA-256
`5939ce0f4c727f1998040421c07a1689af1b8d9a35a0ee3c83fe25cd85263dc6`.
Use the categorical two-source API on repeated rows, one column per
variable. Check all nonempty integer tables of sizes 2 by 2, 2 by 3
and 3 by 3 of total at most 9, including zeros. Compare both components
against counts, independently check the best matching, and decide the
bound exactly by products before taking logarithms. Check both constant
and full-pair targets. Reject any discrepancy above $10^{-11}$ nats for
this finite Rust test. Challenge the stronger coefficient and signed
substitution and preserve failures. Require all cases and both execution
modes. This is no formal refinement. A later formal attempt needs a
separate statement and verification plan before use.

A proposed application uses the NEST runs in the [MUSIC comparison](https://github.com/sepahead/NCP/tree/479ae410bc30695eb531def32239f5ed33eb0a09/benchmarks/nest-campaign/music-threads).
No NCP code runs on that link. The pattern of repeated trains was known.
Use the stored 64 event records of eight seeds, four thread counts and
two connection forms, checking both forms without counting them as new
observations. The loss is the fraction of mislabelled observations after
one fixed bijection between the observed categories, with dummy labels
if needed. This is not a physiological estimate or a test of real-time
control. Record integrity, input grouping, decision rule and scoring in
a separate plan before forming application tables. Reuse the published
inputs only if content and exact source identities are verified.

Permitted outputs are this research record, proof, local programs,
tables and current publications. Keep attempts outside production code.
Use Python standard library, the locked safe Rust library and, separately,
established mathematical results with their hypotheses checked. Limit the
enumeration to the stated tables, one set of real application records,
one proof question and explicitly scoped follow-ups. No benchmark or
selection claims. Keep the original plans and all material failures.
