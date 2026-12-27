# Can we attribute a loss difference to the added count alone?

Sepehr Mahmoudian · 26 December 2026

**Decision.** Is a mechanism-aware forecast on either side of the
consistency rule because of smoothing on observed reports, the choice
when a report has zero training weight, or both? Check a claim in the
draft of Section 7.8. The earlier forecasts compare two choices at once.
The primary [average study](AVERAGE-PLAN.md), training rows, outputs,
comparisons and advisory critiques are visible. A model review already
found a possible change on the later stuck case. This is a retrospective
correction with shared files and no held-out test.

**Inputs.** Use the four-field calculation in the exact version of
[average.py](python/average.py) with SHA-256
`8472cb78e3d7cf552977a18dbe0b72ee85e126d58f2e18bc6f2a8f24118f3faf`.
Validate the three recordings against their original hashes. The
[reference result](results/average.json) has SHA-256
`4759be1b569371ca5276bc949dbd3e125fbf79555fcd3c61dd4331d84ee8833e`.
No changes to the earlier predictions, levels, row weights, plans or
intervals. Keep both evaluation recordings and all recorded labels.
Count both mechanisms for each of one and two selected fields. Average
over the full conditional distribution. Require all eight cases.

**Test fixed before this comparison.** Let $W$ be the sum over training
rows of the probability of producing a given report under the specified
channel. Let $N$ be the number of training rows. Compare a count of one
or $W/N$ added for each label when $W>0$. When $W=0$ compare probability
$1/2$ of occupancy with the smoothed training fraction $1730/8145$.
Use all four combinations and the same consistency forecast as before.
Record total assignments, unsupported assignment counts by label,
all five mean losses, and all four comparisons with consistency. A tie
is neither a win nor a loss. If both rules cross consistency when the
fallback is held fixed, the smoothing change suffices for that fixed
fallback. If a change of fallback alone moves a rule across consistency,
it suffices for that added count. Neither result implies necessity across
both choices. No change of fallback may change a loss with no unsupported
assignments. A change of both ingredients alone cannot identify the cause.

Recompute report masses by forwarding the possible changes and checking
the alternative reverse count. Match earlier means to their numerical
precision and signs by exact integer products. Test all four signs also
by natural logarithms. Check the change of fallback by a calculation
using only unsupported counts. Include hostile changes to support,
fallback or smoothing and a row-count discrepancy. Require the exact
diagnostic and both execution modes. Reject an omitted case, error or
timeout. Allow up to two hours per run in the same pinned environment.
Preserve intermediate failures. The same files and setting give no
external confirmation.

**Reasons for the design.** Keep the original result to state the actual
two rules. Doing nothing leaves the attribution untested. Counting missing
reports gives frequency without loss. Looking only at the two original
forecasts leaves the changes coupled. A shared half fallback isolates one
comparison. A shared prior isolates another. A fixed count of one tests
the first fallback effect. A fixed scaled count tests the second. Use all
four because changing one factor can alter which other change matters.
A third fallback introduces another estimand. Dropping missing reports
changes the denominator. Analysing only the later recording would select
one visible outcome. Simulated draws add avoidable sampling variation.
Re-estimation on new sites is necessary for transfer but cannot correct
the recorded comparison. A new information functional cannot supply
the two missing counterfactual loss comparisons. Direct scoring suffices.
