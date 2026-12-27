# Can a recorded probability replace both input bits?

**Secondary analysis, 22 December 2026.** The primary protocols for the
[zebrafish](zebrafish/protocol-2.md) and [face task](face-task/plan2.md)
apply. This plan adds a storage check on all the same windows before
reading responses or scores. Trigger timing and the metadata were visible.
This is development, with shared data, open tests and model assistance.
The arithmetic analysis may explain the example. It cannot provide a
test on new measurements or a priority claim.

Suppose that an instrument reports the fitted probability of the positive
class among training cases that match either input bit. See the [decision
study](../sensor-decisions/EXTENSION.md) at the software revision
`9ccb3580bcafa63f6982a08f8669efddb6b0585a` for the question about storage.
A controller has access to a fixed lookup table. Compare three questions.

1. Does this number give a good probability **as printed**? Use the
   unrounded validation log loss in the primary plans. As an additional
   diagnostic, compare that loss with the best possible loss given
   the same reported value, fitted in hindsight on the evaluation rows.
   The latter is a lower bound for that table. It is not a forecast.
2. Can a lookup recover the two input bits? Record distinct exact values
   over all four queries and over occupied evaluation queries. Also
   round to each of zero through six decimal places, to nearest with
   ties to even. Interpret rounded values as codes only. Count collisions
   of unequal empirical target frequencies separately. Measure the loss
   of target information as the difference between the two optimal
   log losses on the evaluation table, before and after the recoding.
   Use exact products for all equalities and directions. A single
   decimal digit already allows eleven values from zero to one inclusive.
   Storing a probability is no general saving over two bits.
3. Before access to evaluation labels, can a fixed decoder recover the
   **fitted pair forecast**? Require equal fitted pair probabilities
   for every pair of queries that give the same code. Check all four
   queries even if one had no training rows. Use add-one smoothing in
   each case. Separately test recovery of the fitted action at one half,
   resolving equality both ways. Test whether a nondecreasing threshold
   of the code suffices for that action. Include both constant actions.
   This distinguishes unrestricted lookup from the order of the number.

For a matched one-bit budget include the two readings, either-match
thresholded at one half and a single bit that implements the fitted pair
decision. The last can answer only that prespecified decision. Compare all
eight partitions into at most two labels (complementary labels count
once), choosing by least training empirical conditional entropy with
an exact tie resolved by the lower three-bit mask. Give the first query
00 label zero and assign the low, middle and high mask bits to queries
01, 10 and 11. Fit a separate probability in each chosen label with
the same smoothing rule. Compare validation loss and both error counts
with the two uncompressed input bits and either single reading. Retain all
training ties, the chosen mask and all eight validation scores. Use no
validation information for choosing a mask. The decoder and training
tables also have a storage cost. Do not equate conditional optimality
on one finite table with improved prediction. No leaderboard, real-time
operation, anatomical or causal conclusion follows.

A refusal is required for a changed rounding rule, missing query or mask,
swapped labels, fitted lookup on the wrong rows, wrong sign, vacancy,
wrong tie or mismatch with direct counting. Use both execution modes.
These calculations use the same input tables as the main study.
No independent judge, additional acquisitions or timing study.
