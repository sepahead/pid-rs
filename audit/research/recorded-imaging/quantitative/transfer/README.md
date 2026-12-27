# Can an archive use one 7 tesla time map in place of another?

**Sepehr Mahmoudian · 26 December 2026 · Exploratory, recorded data**

**Keep the requested label.** Two acquisitions can name the same physical quantity but give very different rank labels in the supplied files. This is a test of the stored data and the stated coordinate lookup. It is not a test of tissue identity or scanner accuracy.

[Selection](selection.md) · [Plan](plan1.md) · [Extra checks](positions.md) · [Input register](images.json) · [Header fields](headers.json) · [Tables](tables.json) · [Errors and bounds](scores.json) · [Review](../REVIEW.md) · [Illustrated guide](../../../../../output/pdf/mathematical-results-guide-current.pdf) · [Software citation](../../../../../CITATION.cff)

## Can another acquisition supply the same time labels?

**Decision.** A laboratory has two maps of longitudinal relaxation time ($T_1$) from one visit. It needs the four-level label of a position in the first map. Can it recover that label from the second? The positions and the reference mask, a list of positions to keep, are available. The laboratory can compute the labels before removing any map. The test asks about files as supplied at 7 tesla. It cannot establish which map measures the true time more accurately.

**Two different inputs.** The reference map comes from the two inversion times of the MP2RAGE sequence. The uniform contrast image comes from that same acquisition. The second time map comes from multiparameter mapping (MPM) with separate multi-echo gradient echo data. [Voelker and colleagues, sections 2.2.2 and 2.2.5](https://doi.org/10.1016/j.neuroimage.2021.117910) describe the acquisitions. The [archive](https://doi.org/10.5281/zenodo.4590281) describes the MPM file `mpm_T1.nii.gz` in seconds. Use that time, not its reciprocal rate. Multiplying by a positive constant preserves ranks.

**Result.** With four bands the mean error on covered requests was 52.5372% for the other time map. Reversing the contrast labels from the same acquisition gave 0.0574% on the very same requests. Direct comparisons give both answers. The project tested whether its bound G2 could certify a low error from two informative means alone. It added no pass at any planned tolerance.

**Selection.** Of 29 visits, 13 lacked MPM and four lacked the first pair. Keep all 12 with both. Each person contributed one visit at each of five sites and a second at one site. Use equal weight per visit. These people recur in the 25 scans in the first study. Neither voxels nor visits are independent study participants.

---

## How to find a position in the other file

A voxel index has three integer coordinates, starting at zero. Each refers to a centre. The [NIfTI image header](https://nifti.nimh.nih.gov/nifti-1.html) can give two transforms. Each converts indices to coordinates in millimetres. Use the scanner transform (`sform` code 1) from each file. Let $F$ give the reference transform and $G$ the MPM transform. Include both offsets. For index $i$ compute $G^{-1}F(i)$. Add one half to each coordinate and round down to the next integer at or below it. An exact tie goes up. This selects an index box. A sheared grid need not give the nearest centre.

The MPM grid has 336 by 384 by 256 positions. Its axes point posteriorly, superiorly and to the right. The spacings are approximately 0.651, 0.651 and 0.700 mm. Do not copy the array index from the 0.75 mm reference grid. Across all covered requests, the largest distance between corresponding centres in header coordinates was 0.57647 mm. No exact tie occurred.

**What can go wrong?** The paper describes registering a proton-density-weighted echo to an inversion image and transferring region masks. This gives no guarantee of anatomical correspondence for the two exported maps. Both acquisitions can also share field corrections. Header agreement cannot rule out motion, distortion or common error.

**Arithmetic check.** Compute the transform between indices as rational numbers from the stored coefficients. Round each coefficient down in units of $10^{-12}$. With nonnegative indices, the resulting coordinate is low by less than one unit times $1+i_1+i_2+i_3$. If this interval touches a rounding boundary, resolve the coordinate exactly. Repeat with the decoded `qform` transforms as a sensitivity check. Their codes are 1 for the reference and 2 for MPM. Code 2 permits an aligned frame. These transforms changed 357 selected indices.

---

## Which values enter the ranks?

Use all reference positions with positive finite time and finite uniform contrast. Keep those original labels even when MPM fails. Let $n$ count requests in a visit. Let $m$ count those with a finite positive MPM value in the chosen voxel. Across visits, 41,250,413 of 41,329,843 requests were covered. All 79,430 failures were zero values. No chosen index lay outside the grid. Equal-visit mean coverage was 99.8035%.

Rank MPM values only on the $m$ covered requests of that visit. For $k$ bands numbered from zero, let $l$ values be smaller and $t$ values equal to the one in question. Assign the integer part of $k(2l+t)/(2m)$. This requires the reference mask. It differs from ranking the entire MPM volume.

**What has to be retained?** If the reference band alone matters, store it directly. It costs the same number of bits per position as the other band. Transferring a label is of interest when the second map already serves another purpose. A band cannot recover a numerical time.

**Loss.** A fixed rule uses the same band name for MPM. The uniform contrast rule reverses the order. Charge one error per wrong label. For $d$ errors on covered requests, compare $d/m$ on matching positions. For MPM also report $(d+n-m)/n$ on all requests. A common error is to drop $n-m$ silently.

**A limit from repeated requests.** Group requests by the MPM voxel chosen. A rule that sees only that voxel can get at most the largest reference-band count in its group correct. Sum the remaining counts to bound unavoidable errors from reuse. No MPM index repeated within a visit on these primary requests. That lower bound was zero and could explain none of the mismatch.

---

## What can a better translation fix?

The first person in Berlin had 3,284,501 requests. Here are all 3,264,736 covered pairs. Rows give the MPM band. Columns give the requested MP2RAGE time band. These are counts of positions.

| Band | 0 | 1 | 2 | 3 |
|---|---:|---:|---:|---:|
| 0 | 428618 | 218015 | 92187 | 77364 |
| 1 | 304089 | 306836 | 141799 | 63460 |
| 2 | 55194 | 223714 | 338968 | 198308 |
| 3 | 16976 | 70697 | 247177 | 481334 |

Keeping the names gives $428618+306836+338968+481334=1555756$ correct. The difference gives 1,708,980 errors. Add 19,765 uncovered requests for 1,728,745 total failures. By contrast, the reversed uniform image gave 1,855 errors on covered requests and 1,857 on all requests.

**Keep every name distinct.** A permutation must use each output once. Each diagonal entry above is largest in its row. Therefore identity is optimal here. Exhaustive assignment gave identity as the unique best permutation on all 12 four-band tables.

**Allow a merger.** For the second person in Berlin, row 1 contained 338,611, 281,850, 144,587 and 91,510 positions. Sending bands 0 and 1 to label 0 gave $338611-281850=56761$ more correct answers. This rule preserves order but discards a distinction. It reduced the errors from 1,977,128 to 1,920,367. Six visits benefited from this change. The remaining six had no gain. These are fits to each table and use the answers.

---

## How much changes with the number of bands?

Average the error percentage of each visit with equal weight. The first three rules use the second acquisition. The fourth uses the uniform image from the reference acquisition. All four use the same covered requests. The last column charges uncovered MPM requests as errors for the same-name rule.

| Bands | Same name | Permutation | Lookup | Contrast | All requests |
|---:|---:|---:|---:|---:|---:|
| 2 | 23.3033 | 23.3033 | 23.3033 | 0.0158 | 23.4531 |
| 4 | 52.5372 | 52.5372 | 52.0103 | 0.0574 | 52.6281 |
| 8 | 72.1621 | 71.9262 | 70.7926 | 0.1797 | 72.2165 |

The lookup takes the most frequent reference band in each row. Take the smallest label in a tie. The best nondecreasing MPM rule attained this minimum on all 36 tables. To reproduce it, list nondecreasing sequences of $k$ labels, one output per row. Minimise errors and take the first sequence in dictionary order among ties. For contrast use nonincreasing sequences. Reversal attained the row minimum on all 36 contrast tables.

With four bands, always giving the most frequent target would miss 74.9346%. Predicting MPM from the reference by column maxima missed 52.5372%. Exchanging the roles of the maps changes the lookup problem.

**Variation between visits.** The four-band same-name error on covered requests ranged from 44.0308% to 57.7056%. Person means were 50.0713% and 55.0032%. With failures included they were 50.2049% and 55.0513%. Two people cannot establish performance at new sites.

---

## Does the choice of coordinate matter?

Test the primary scanner rule, the alternate header rule and a one-index shift either way on each MPM axis. Keep the four-band cutoffs fixed at the primary values. For new values use the same smaller and equal counts against that original set. Cap the assigned band at 3. Use only the 41,061,391 positions covered under all eight choices to compare the common error. Average within each visit, then over visits. The last column uses every request and charges missing values. All numerical results in the table are percentages.

| MPM coordinate | Covered | Common error | All errors |
|---|---:|---:|---:|
| Scanner | 99.8035 | 52.6666 | 52.6281 |
| Alternate | 99.8035 | 52.6666 | 52.6281 |
| Posterior +1 | 99.7997 | 53.4380 | 53.4018 |
| Posterior −1 | 99.8075 | 54.3996 | 54.3454 |
| Superior +1 | 99.8086 | 51.4477 | 51.4180 |
| Superior −1 | 99.7987 | 55.4717 | 55.4166 |
| Right +1 | 99.7994 | 54.6261 | 54.5784 |
| Right −1 | 99.8060 | 53.8224 | 53.7743 |

Equal printed values in the first two rows conceal a change from 52.666591% to 52.666608% in common error. One index in the superior direction reduced it in nine visits. Selecting a shift after observing the answers cannot establish correct alignment. The result concerns the stated coordinate lookup. It cannot identify a tissue effect or the cause of the discrepancy.

---

## Which guarantees survive the change of acquisition?

G2 bounds the smallest fraction of mismatches under a permutation. It uses two mean informative contributions for categorical labels. It does not choose the rule. For the first Berlin table the two means were approximately 0.489563 and 0.489530 nats. Sum them and divide by $\ln4$. Multiply by 3,264,736 covered requests. With the unrounded values, at most 2,305,773 errors are necessary. The cell bound gave 2,090,154. Counting gave exactly 1,708,980.

**Why did the earlier comparison change?** On the same acquisition the inverse entropy bound had a tighter limit than G2, even after restricting to the 36 covered tables here. For MPM its small-error premise failed on all 36. For example, in the Berlin table the smaller conditional entropy exceeded 1.15 nats. The lower mass bound times $\ln 2$ was below 0.18. The cell bound was tighter than G2 on all 36 MPM tables. It needs the joint counts, which also give the answer directly.

**Decisions.** A uniformly random permutation gets an expected fraction $1/k$ correct. Some permutation does at least this well. Limit every error bound to $1-1/k$, multiply by the count and round down. Test 5%, 10%, 20%, 30% and 50%, including equality. G2 certified only the twelve two-band 50% passes, already guaranteed by this simple argument. Direct counts put all twelve below 30% and two four-band errors below 50%. No extra tolerance pass needed G2. Its value here is a guarantee when only the two informative means remain.

## Rust implementation and computational cost

The [calculation](measure.py) and [scoring program](score.py) use Python for coordinate conversion, ranking and assignment. For $n$ requests allow order $n\log n$ work and order $n$ extra storage beside the images for fixed $k\le8$. Score $k!$ permutations and check the subset recurrence. The Rust test of the first study does not cover this second calculation. There is no new Rust interface, runtime comparison or clinical conclusion.

## Which bounds are being compared?

For a positive cell of the probability table, let $c$ be its probability and $a,b$ the corresponding row and column probabilities. Divide all counts by the number of covered positions. The probability of either match is $u=a+b-c$. [Makkeh, Gutknecht and Wibral](https://arxiv.org/abs/2002.03356v5) define the categorical partial information decomposition (PID) used here. Take averages with weights $c$ over the positive cells. The informative unique contributions are $\ln(u/a)$ and $\ln(u/b)$ in nats. These are components before subtraction of the misinformative parts. We do not apply a continuous PID estimator to the images.

**G2.** Let $D$ be the sum of those two averages. The best mismatch fraction after renaming is at most $D/\ln4$. This project [proved the bound](../../../../../MATHEMATICAL_RESULTS_GUIDE_CURRENT.md#sharp-bound-on-disagreement-after-relabelling). The original definition supplies the two means. It gives no rule to translate the bands. A constant target leaves these informative quantities unchanged but makes the signed terms zero.

**Other summaries.** The variation of information $V$ is the average of $\ln(ab/c^2)$. The inequality $ab-uc=(a-c)(b-c)\ge0$ gives $D\le V$. Compare $V/\ln4$. Let $H$ be the average of $-\ln c$ and $p$ the largest label probability in either margin. For each cell assign weight $c/\max(a,b)$, zero for an empty cell. Row and column sums are at most one. These weights are averages of one-to-one partial matches, each extendible to a permutation. Some permutation attains at least the weighted mean match. Hence the error is at most $1-\sum c^2/\max(a,b)$. This cell bound cannot exceed $1-\exp(-H)/p$ because $\ln\sum c^2\ge\sum c\ln c$ by concavity.

**Inverse entropy.** Let $h$ be the smaller conditional entropy and $g$ the smaller marginal entropy. For $k$ labels, each marginal probability is at least $r=1/k-\sqrt{(\ln k-g)/2}$ by the total variation bound from relative entropy against uniform. Require $r>0$ and $h<r\ln2$. Choose the direction that gives $h$. In a row with conditional error $q$ from its most frequent label, the entropy is at least $q\ln4$. For $q\le1/2$ merge all other labels and use the chord of binary entropy. Otherwise each probability is at most $1-q$, so entropy is at least $-\ln(1-q)\ge q\ln4$. Average this bound over the rows. Then a maximum-probability lookup has error below $r/2$, so it cannot omit a target label. It is a permutation. For a row of probability $a$ and total error mass $w$ the entropy cost is at least $a H_2(w/a)$, where $H_2(x)=-x\ln x-(1-x)\ln(1-x)$, with $0\ln0=0$. This cost increases with $a$. Combining row errors by concavity gives the limit from $r H_2(d/(mr))\le h$ with $0\le d\le mr/2$. Here $m$ counts covered positions and $d$ counts errors. See the [complete derivation and small-error condition](../README.md#a-stronger-use-of-entropy). For MPM none of the 36 tables met these premises.

In the saved results, `means` gives outward endpoints multiplied by $10^{12}$. The order is informative shared, first unique, second unique, joint only, joint entropy, then $V$. `upper_limits` caps at probability one. `before_random_cap` gives integer limits before using the additional $1-1/k$ limit. `integer` uses both. A null value means no certificate from that calculation. The random bound is an existence result. No random samples enter the computation.

For 2, 4 and 8 bands respectively, the mean G2 error limits as percentages were 42.2311, 70.4427 and 83.9955. The cell limits were 35.7244, 63.7968 and 79.5187. The exponential limits were 41.9129, 68.4136 and 83.1488. The $V$ limits reached the random cap. The exponential calculation beat G2 on 6, 11 and 10 visits respectively. A better upper limit can still fail to settle a practical threshold.

## How to reproduce the measurements

Use the [pinned environment and original download instructions](../README.md). Run from this directory. `REF` is the original folder of 50 images. Use new paths for `EXTRA`, `CACHE` and `OUT`. Keep the range cache. The second download checks the archive directory and only the twelve selected files. Add `--offline` after saving the ranges.

```sh
set -eu
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1 MKL_NUM_THREADS=1
python -IB retrieve.py "$CACHE" "$EXTRA"
mkdir "$OUT"
for flag in IB OIB
do
  python -"$flag" controls.py
  python -"$flag" measure.py "$REF" "$EXTRA" "$OUT/count-$flag.json"
  cmp "$OUT/count-$flag.json" tables.json
  python -"$flag" cross.py "$REF" "$EXTRA" tables.json
  python -"$flag" positions.py "$REF" "$EXTRA"
  python -"${flag}S" score.py
  python -"$flag" validate.py
done
```

`covered` gives counts in order of uniform band, reference time band and MPM band. `missing` gives counts by the first two bands. `states` lists outside, nonfinite, negative, zero and positive counts. Retain the map headers with the compressed file lengths and hashes. The `mask` values are SHA-256 digests of packed indicator bits in array order with the last index changing fastest and the first bit most significant.

The table calculation requires only the standard library. The second check uses SciPy for assignment, separate optimisation for the ordered rules and 70-digit decimal arithmetic. [The image comparison](cross.py) reads the raw floats and constructs the scanner transform from header bytes. [The order comparison](positions.py) checks each index and assignment. Both use the same stored files and decoded alternate transforms. No fitted alignment, training procedure, extrapolation or statistical interval is involved.
