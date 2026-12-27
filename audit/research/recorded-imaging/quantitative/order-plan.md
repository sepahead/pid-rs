# Can we explain the errors from the two sets of band sizes?

26 December 2026. Sepehr Mahmoudian. Exploratory check after plan 1.
The observed opposite order, the number of positive cells, the first
count table and all the earlier comparisons were visible. No separate
data, independent judge, human review or claim of priority. This check
can identify a simpler explanation on the same tables. A failed
identity remains a result. It cannot change the inputs, the winning
permutation, the tolerances or any comparison specified in plan 1.

Use all 150 tables in `tables.json` at SHA-256
`9318f8283b867b7537739f50f74e268790df2c4e874199e281ebfa78487fd189`.
Use the same labels and inner weights. Reverse the time columns once.
Is every resulting table the overlap of two consecutive partitions of
the same list? Calculate intersection lengths from row and column sums.
Check for crossed positive cells separately. Check agreement of the two
tests. Report the exact number of successes and every exception. If a
table has this property, its two marginals plus this premise suffice to
reconstruct it. Check the sums of absolute differences of cumulative
counts at cuts, half the sum of absolute differences of label totals,
the latter after sorting those totals, and the count of errors under
reversal. Test which equalities require an extra premise. Check the
difference between certifying a fixed order and finding an arbitrary
permutation. Neither a small error nor the number of positive cells
proves an order premise.

Retain the simpler alternatives in plan 1. Include at least two tables
with the same margins and different optimal error, a crossed table, an
ordered example with an error that passes two cuts and an example where
a boundary affects strict reversal. Use a second derivation. Check all
2 by 2 and 3 by 3 tables of nonnegative integer counts with totals 1
through 6, including empty bands. No floating point. Test a changed
cell, missing visit, swapped label or faulty assumption. Use ordinary
and optimized isolated Python 3.13.7 with its standard library. One
hour per attempt. Publish all exceptions. No new MRI files, changes to
the core library, empirical confirmation or claim about order among
unbinned values.
## Further comparisons after the two separate critiques

Before the margin calculation. Test the integer consequence of each
bound. Multiply its clipped interval by the table total and round down
to the next possible integer on that side. Also cap at the error of a
random permutation in expectation. Require both interval endpoints to
give the same integer or record the unresolved comparison. Check when
strict reversal follows from the mass of the smallest two rows alone
and a known reversal error.

The comparison by linear entropy and the exponential entropy bound
may miss a much better use of classical summaries. Test a further
classical comparison before making a claim about G2. Use the same
two marginal entropies, the joint entropy and the known alphabet
size, with no margin counts for this calculation. No change to plan 1.
For the small reported errors, we expect the new comparison to
improve on the two entropy formulas. It might beat G2. Count every
success, failure, tie and inconclusive case out of 150.

For each direction first use the linear conditional entropy bound for
the most frequent output given the input. Verify the small-error
premise that makes this rule a permutation and makes each row majority
strict. For each marginal entropy use a lower bound on every mass
from the entropy deficit from uniformity. Test the sharper entropy
cost of concentrating errors in one row. Use rational enclosures for
each comparison and test against an independent decimal calculation
from the probabilities. Enclose possible differences before rounding.
Give small counterexamples when the assumptions fail, a proof, the
information needed and an explicit comparison with storing the exact
error. Report all results as retrospective. The formal G2 result,
its label and its proof obligations do not transfer to this calculation.
Budget one additional hour per attempt. Retain all other rules.
