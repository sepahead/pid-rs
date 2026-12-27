# Which office comparisons survive averaging every injected report?

Sepehr Mahmoudian · 23 December 2026

## Question and test fixed before this calculation

Treat the recorded rows, training set, four levels, binary occupancy labels,
two test recordings and all forecast rules of experiment v3 as fixed.
Use the sources at commit `9ccb3580bcafa63f6982a08f8669efddb6b0585a`.
The original data, 20-seed estimates and code have been seen. The comparisons
are retrospective. The exact averages over injections have not been computed
in this review. A new run on these rows cannot serve as confirmation in a
different office. The first aim is to detect any change in the original
ordering. The second is to test how often a forecast that knows the fault
mechanism beats the compatibility rule. The third is to determine if the
smoothing changes a decision about which forecast to use.

Replicate the original binary64 quantizer on all 20,560 rows. Use the
four recorded fields, in their original order, for the primary analysis.
Repeat on the original five columns as a sensitivity check only. The fifth
field depends on two others. Altering it independently tests the computer
model. It does not show how a physical sensor fails.

For each recording and each limit 1 and 2, test the clean states and
the two original mechanisms (random replacement, stuck high) with 1 and 2
selected fields. Give all subsets of the stated size equal probability.
Given such a subset, give all changes to different levels the same
probability in the random model. Always set all selected fields to the
highest level in the other model. Distinct ways to obtain the same report
retain their full weight. For the worst case, maximize separately for each
forecast on each labelled input over all reports with at most as many
changes as the stated limit. Use all labelled rows with equal weight.
Score the probability assigned to the observed class by minus its natural
logarithm in nats. Compare the same eight rules as version 3 where applicable.
Compare the two channel forecasts only where the mechanism and actual
number selected are defined and positive. Record the empirical win count
against each rule separately. A tie is not a win.

The compatibility rule uses all training rows with at most the allowed
number of disagreements. The two exact-match baselines differ when no
row matches. One returns a half and one returns the smoothed training
prior. Include that prior, the mean of the individual forecasts and the
mean over all subsets of the sensors of size equal to the sensor count
minus the limit. Add one count per class before each division. For the two
additional forecasts weight training counts by the probability of the
report given the clean state. Add either one or the total weighted count
divided by the training row count per class. For zero total use one half
in the first case and the smoothed prior in the second.

## Routes and stopping conditions

1. Keep only the 20-seed results. Cheap, useful for history. Leaves simulation error unresolved.
2. Increase the seeds. Slower, still random. Use only if enumeration is impractical.
3. Resample time blocks. Useful for the recorded variability. Does not remove injection error.
4. Sample fault mechanisms from a prior. Requires a justified distribution over faults. None is given.
5. Maximize separately by forecast. Tests a stronger adversary. Keep as a separate outcome.
6. Use marginal fault rates only. Cheap but loses which faults can occur together. Reject.
7. Compute entropy only. Does not evaluate any fitted forecast. Reject.
8. Count every fault choice. Feasible here. This is the main calculation.
9. Count by the number and positions of changed fields. A separate derivation checks the multiplicities.
10. Use floating point throughout. Useful for checking the existing code. Risk near ties remains.
11. Use integer counts and rational predictions. Feasible with four levels. Choose this for the new calculation.
12. Compare exact probability products with multiplicities. More expensive than logs. Use for the signs of the primary differences.
13. Compare the old code on every report. Keep it as a separate check on the model definition, including impossible reports.
14. Collect new field failures. Required to assess applicability to real faults. Outside the recorded data.

Before accepting the result, check the hashes, row and sensor counts, all
possible reports, the sum of the probabilities and zero-mass conventions.
Use one independent formula for the number of ways to get each report
and one enumeration of the subsets and levels. Check the original Python
implementation on each applicable forecast at absolute tolerance 1e-12
on the probabilities. Use at least 40 decimal places for the new log
means and verify primary signs without logarithms. Count crossings of
the earlier empirical break-even thresholds separately. Check a tied
maximum, a zero-weight report, a selected but unchanged top field and
a compatible all-top row. Reject missing or duplicated records, an
unexplained discrepancy, or an arithmetic or scope error. Run controls
under ordinary and optimized Python. Aim for 30 minutes per execution,
4 GiB memory and one complete Cartesian product. A time or storage failure
does not qualify the run. Retain the previous results and the differences.
Do not transfer the old resampling intervals to the new means.

This plan records an exploratory calculation with visible inputs and
tests. The same model family can inspect both. There is no claim of
candidate isolation, a human check, statistical independence or priority.
The earlier derivations of the sign limits and validity under a tolerated
fault keep their own premises. No raw-data check proves those theorems.
