# Can a contrast label replace a relaxation-time label?

26 December 2026. Plan 1. Sepehr Mahmoudian. This is exploratory. The
papers, archive listing, publication history, site roster, file sizes
and preliminary design were visible. No voxel data, histograms, masks,
errors or results were used to set these rules. This plan records the
intended test. It is not a registration with an external judge. The
implementation and its checks share an author and workspace. No clinical
threshold or independent confirmation is claimed.

## What is the question?

An image export groups values into four rank bands in each scan. It
keeps one label per voxel and a support mask. If it keeps the contrast
labels, can a one-to-one translation reproduce the relaxation-time
labels for that scan? One error is one unequal label at one retained
index. All such indices have equal weight within a scan. If band names
have a required physical order, a freely chosen translation can be too
generous. Also score the original order, reversal and simpler rules.
The exercise concerns stored labels. A scanner measures signals and a
model gives a relaxation time. Labels cannot replace either source for
purposes outside this question.

Compare all available paired gradient-distortion-corrected, brain-only
files in [version 4590281](https://doi.org/10.5281/zenodo.4590281) of
the Traveling Heads Quantitative MRI 7T Dataset, Maximilian Völker,
CC BY 4.0. Use the complete release `TH2_alldata.zip`, length
19,141,339,200 bytes. The release gives MD5
`0435ee8df196a29f5ea6e2e90ae59a23`. Record SHA-256 for each downloaded
member. A range download checks the archive directory and selected
members only. Never credit it with verifying the entire archive. Do
not replace these files with the earlier one-visit review package.
[Voelker et al., NeuroImage, 2021](https://doi.org/10.1016/j.neuroimage.2021.117910),
section 2.2.2, describe the sequence and correction. The uniform image
and the derived map of longitudinal relaxation time ($T_1$) come from
one acquisition. They are dependent. Neither is an independent measure
of tissue class or a reference for physical accuracy.

## Input and stop rules

Use the directory and filename, ignoring ASCII letter case only in
the filename. Require one `mp2rage_uni_gdc_brain.nii.gz` and one
`mp2rage_T1_gdc_brain.nii.gz` per eligible subject and acquisition.
Use both people, including repeat visits. Account for all 29 visit
directories in the archive. Expect 25 pairs. Keep omissions visible.
Never search for a different file that gives a better result. No
registered common coordinate system across visits is required. Do
not realign, interpolate or use the indices of different visits as
matched observations.

Use the Python 3.13.7 [environment](../face-task/lock1.txt) with
NiBabel 5.4.2 and NumPy 2.4.6. Inspect header metadata first. Require
each pair to have matching three-dimensional shapes and spatial units,
a finite nonsingular geometry, finite positive voxel spacing, consistent
orientation and corresponding coordinates. Count voxels from zero. At
the eight corners of the index grid, bound the distance between all
active transforms within each file and between the files by 0.01 mm.
Require a declared metric and at least one active transform. Stop on
any ambiguity. The tolerance allows for header rounding. Matching
headers alone cannot prove anatomical alignment. Save the headers,
data types and scale factors. If a premise fails, retain the diagnostic
and write a new plan before using that pair. Do not waive a failed check.

Apply the file scale and intercept. Count nonfinite, zero and negative
values by image. Record their intersection and differences. Use the
saved mask of finite pairs with positive $T_1$, even when the contrast
is zero. A decoder cannot infer that mask from contrast alone. This
is a condition on an export for which the sender already has both
images. A sensitivity calculation requires nonzero contrast as well.
Recompute ranks under the changed support. If two masks coincide,
report that agreement once. Empty support is an error.

Use increasing ranks of stored values within the same mask. For $n$
values, let $l$ count values strictly smaller than a given value and
$t$ count equal ones including the given value. The band for $k$
labels is $\lfloor k(2l+t)/(2n)\rfloor$, numbered from zero. All
equal values stay together. An exact boundary enters the higher
band. Count ties and boundary cases. A reversed ordering does not
necessarily reverse a boundary label. Check $k=4$ first. Report
$k=2,8$ as sensitivity analyses with the same rule. A tied group can
leave a band empty. Store the complete $k$ by $k$ count table, contrast
on rows and time on columns. Do not assign a tissue name to a band.

## Comparisons

For every table enumerate every permutation. Minimize the number
of errors. Break ties in lexicographic order and count tied optima.
Also compute the optimum using a subset recurrence. Compare all
of the following. Preserve a reason to reject each alternative.

1. Keep both fields. This is the default when exact labels are needed.
2. Keep the requested time label alone. It uses the same fixed number
   of bits and reconstructs itself. The replacement question only
   arises if a contrast label is already required.
3. Guess one fixed target band by its frequency. This ignores contrast.
4. Use the same name. The ordering may run the other way.
5. Reverse all names. It preserves an assumed decreasing relation.
6. Fit an arbitrary permutation within each table. This is an upper
   limit on attainable agreement with this code. It may change meaning.
7. Fit the best directional lookup separately in both directions. Each
   input chooses a most frequent partner. Multiple inputs can share it.
   Use the lowest label at a tie. Neither error can exceed the best
   permutation error. Report per-band errors and empty bands.
8. Fit one common permutation on the mean of the per-visit proportions,
   first within a person, then weighting people equally. This requires
   complete tables. The mean of minima can be strictly smaller. There
   is no out-of-sample test or independent-site assumption.
9. Store only the optimal mismatch count. Given the denominator this
   settles any error tolerance for the fitted choice. It does not give
   the translation. A table of $k$ names gives the translation.
10. Use the sharp linear bound G2 with the two informative means from
    [categorical MGW](https://arxiv.org/abs/2002.03356v5). Their sum
    in nats divided by $\ln4$ limits the best permutation error. Signed
    values with a constant target are zero. This argument gives no
    guarantee about the decoder in option 8 or either fixed order.
11. Compare the sum of the two conditional entropies divided by $\ln4$.
    It uses classical information summaries. It need not be the best
    simple bound.
12. Compare a stronger entropy bound and a bound from the whole table.
    For cell masses $c$, row and column masses $a,b$ and largest
    marginal mass $m$, test $1-\exp[-H(X,Y)]/m$ and
    $1-\sum_{c>0}c^2/\max(a,b)$, where $X,Y$ are the two labels and
    $H$ is joint entropy in nats. The matrices $c/m$ and
    $c/\max(a,b)$ have row and column sums at most one. A convex
    combination of partial matchings attains their expected retained
    mass. Jensen's inequality gives $\sum c^2\ge\exp[-H(X,Y)]$.
    Do not assume exactly uniform margins.

For each upper bound cap at one. Give the range of tolerances in
which G2 certifies success and the entropy comparisons do not, and
vice versa. Also give 5%, 10%, 20%, 30% and 50% as illustrative
tolerances, with equality accepted. Do not search for a winner by
moving a threshold. A bound above a tolerance is inconclusive.
A claim of an advantage must use the same labels, support and
question. Report all ties, including ties with fixed reversal.
No speed, storage, state-of-the-art or signal-quality claim.

## Independent calculations and stopping

Use integer counts and products or outward bounds on logs. Check
the exact matches and threshold decisions before rounding. Cross-check
the classifications from raw values and counted levels. Apply the
existing public Rust categorical calculation with a constant target
and verify the informative contributions at $10^{-11}$ nats absolute
tolerance, the same as the relabelling study. Do not treat this as
a certified numerical bound. Keep estimator, coarsening, masks and
arithmetic separate. Target one complete pass plus reproduction
in normal and optimized Python. Record every failure. Include
negative tests for changed input, label, roster, support, orientation,
cutoff, omitted computation and wrong assertion. Include constant,
balanced independent, tied, empty-band and reversed fixtures.

Use at most 50 map files, 64 million voxels per file, 8 million
retained indices per table, eight labels and 150 measured tables.
Process one pair at a time. Stop if a limit is exceeded or a refusal
is unexplained. Store only masks' counts and fingerprints, summary
statistics, metadata and tables. Do not redistribute the images.
Use no random numbers. Budget six hours of local computation for an
attempt. Resumption after an interruption must check all input hashes.
No execution credit for an incomplete run. Reopen only under a dated
new plan for a changed premise. Use the original outputs to label
every retrospective decision. Data release, geometry, analysis,
implementation and publication are separate evidence.
