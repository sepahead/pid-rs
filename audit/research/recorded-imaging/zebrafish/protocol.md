# Can an older part of a calcium trace help with the next image?

## Plan 1, 22 December 2026

**Exploratory analysis.** We fixed this question after reading the paper,
processing code, data layout and the original project suggestion. We have
not yet read the trace values for this study. Model training exposure is
unknown. The researcher can access all of the data and change the code.
This is no blind benchmark or preregistration. Keep later corrections and
all negative results. No promotion to a performance claim.

**Question.** A recorder has one bit that describes recent fluorescence.
Would a second bit about an earlier interval help assign probability to a
high reading on the next image? Can one see the benefit in the complete
table but lose it by reporting a pooled probability? Test whether the sign
of the signed shared information agrees with the extra information and
with the change in loss on different times. These are three different
quantities. We predict no sign in advance.

### Input

Use the [traces](https://zapbench-release.storage.googleapis.com/volumes/README.html)
of Lueckmann and colleagues, [ZAPBench](https://arxiv.org/abs/2503.02618v1),
sections 2 and 3 and Appendix B.3. Cite the creators and credit the
[CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) data. Use the
`20240930/traces` release and [configuration](https://github.com/google-research/zapbench/blob/7347b3b21a3f332e281b774c945f1505dd966abf/zapbench/constants.py)
and [split code](https://github.com/google-research/zapbench/blob/7347b3b21a3f332e281b774c945f1505dd966abf/zapbench/data_utils.py)
at `7347b3b21a3f332e281b774c945f1505dd966abf`. The metadata file
`zarr.json` has SHA-256 `2643b7b7438686514d91d1ed26cb00a37653cbb9c26a885a47510a60e462be2d`.
Reject wrong shape, nonfinite selected entries, missing chunks, changed
bytes on replay, wrong codecs or a different release. Inspect and bind the
first download before analysis. No random seed, model fitting service or
other data set. Budget 16 data chunks, 2 reads for verification, 64 primary
tables on each part and no search for a winning subset. Stop on failure
and keep the reason. A change of question requires a new plan.

The stored array has 7,879 times and 71,721 columns. Read the first block
of 512 columns. Use eight consecutive sets of 64, in stored order, with
no omission. These are index groups for a small, reproducible calculation.
They have no assumed anatomical meaning. This is a sample from one fish.
We make no claim about other neurons, other fish, human brains or medical
use. Compare the same groups and times throughout.

Use each of the eight training conditions, indices 0, 1, 2, 4, 5, 6, 7, 8.
Skip TAXIS (3). The index boundaries before removing the ends are
0, 649, 2422, 3078, 3735, 5047, 5638, 6623, 7279 and 7879. Use indices
from the left boundary through one less than the right. Remove the first
and last image of each condition. From the remaining $n$ images set aside
the last $\lfloor n/5\rfloor$ images. Use the preceding $\lfloor n/10\rfloor$
for evaluation and the rest for training. Check agreement with the code
at the stated pin. Use no test rows. A downloaded chunk can contain other
frames. The processing of the original images estimated baseline fluorescence
over 400 steps. The splits cannot establish causal availability of the
processed signals or freedom from shared raw measurements. This is an
offline analysis of a released array.

### Construction and checks

For each condition and group, take the mean of the 64 released values
at each image. These are dimensionless changes relative to baseline.
Use the median of these image means on training as the cutoff. For an
even number use the mean of the middle two. In each part separately,
use every nine-image window in increasing time order with stride one.
The first four images give the older mean, the next four the recent mean
and the last the target. For each of these three quantities code one only
if it exceeds the fixed cutoff. Use exact comparisons of the stored binary
numbers. No history crosses a boundary. Rows overlap and stimulus patterns
can repeat. The unit is a window of the chosen group in one condition.
The rows are dependent. Report each group and condition, the mean with
equal weight per table, the number of favorable, equal and unfavorable
comparisons and the total number of windows. No sampling interval,
independence claim, post-selection inference or population ranking.

1. For the empirical law within each part, count recent bit first, older
   bit second and target last. Use natural logarithms. Compare target
   mutual information for each bit and for both, and conditional
   information for the older bit given the recent bit. Compute all four
   signed categorical shared-exclusions terms of Makkeh, Gutknecht and
   Wibral (2021, equations 6–8, 13–15). Count a match to either bit
   once. Omit zero-count terms. Compare the pooled log loss against the
   empirical target frequencies, the recent and the full reports. Check
   the pid-rs log score identity and the sum of unique and joint terms.
   Determine the signs of shared and conditional information by exact
   products. Verify all cells and terms by a second calculation and the
   default safe Rust categorical implementation from `9ccb3580bcafa63f6982a08f8669efddb6b0585a`.
   Reject a discrepancy above $10^{-11}$ nats for this finite comparison.
2. Fit each probability from training counts only. With $h$ high targets
   in $m$ matching windows use $(h+1)/(m+2)$. Compare the overall, recent,
   older, exact pair and either-bit match. Score log loss and squared
   probability error on evaluation. Count false alarms and misses at
   threshold one half for both tie choices. Call a score gain positive if
   recent alone loses more than the pair. Compare exact products for log
   loss differences and rational sums for squared differences.
3. For the original group mean at the next image compare mean absolute
   error of the last value, four-image recent mean, overall training
   median and training medians in the recent and paired bins. For a
   missing bin use the overall median. Compare by exact arithmetic.
   This changes the question from a binary target to a real one.
4. Save the table inputs, results, commands, environment and source
   digests. Require all fits, windows and comparisons. Check changed
   counts, boundary, bit order, ties, unseen cells, score sign, labels
   and missing comparisons in ordinary and optimized execution. Keep
   access and limits explicit. Report performance costs on this small
   task separately from proof checks.

Direct scoring is sufficient for prediction. The decomposition adds
a signed account of the pooling rule. It cannot establish that the rule
improves forecasting, decoding or control. We do not run the benchmark's
full 32-step forecast, compare with its leaderboard, reconstruct spikes
or separate delayed activity from stimulation and slow calcium dynamics.
