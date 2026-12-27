# Can we transfer a band across two acquisitions?

26 December 2026. Sepehr Mahmoudian. Exploratory analysis plan 1.
The original [single-acquisition analysis](../README.md) and its outcomes,
the paper, the directory, new header fields and two advisory critiques
were visible. The second set of images was downloaded for header
inspection. No new voxel values, counts or outcomes had been examined
when choosing these tests. The two people and all comparison visits
overlap with earlier work. No inaccessible test set, externally
registered plan, independent custodian or new people.

## Decision and scope

A lab wants to retrieve one saved four-level rank label of longitudinal
relaxation time ($T_1$) at an index in a reference scan. The lab has a
mask of the requested positions and keeps another acquisition with its
coordinates. Can it recover the label from a rank label in that second
map? If the second map does not cover the position, the request fails.
Assume the sender can compute the labels before the transfer.

Keep the reference positions and labels fixed at the original 25-scan
study's primary definition, restricted to the eligible visits. The
reference is the MP2RAGE time map. The alternative acquisition is the
multiparameter map (MPM), file `mpm_T1.nii.gz`, which the release
describes in seconds. MP2RAGE uses two inversion times. MPM uses
separate multi-echo gradient echo data. [Voelker et al., sections
2.2.2 and 2.2.5](https://doi.org/10.1016/j.neuroimage.2021.117910)
describe the separate methods, including field corrections. They
registered a proton-density-weighted echo to an inversion image and
transferred region masks. The exported time maps have no such guarantee.
There can be motion, distortion or common inputs. Test the files as
delivered. Do not assign a physical cause to a difference. A successful
cell lookup supplies no anatomical ground truth. Keep the two original
maps for any quantitative or clinical decision.

## Data and registration

Of 29 visits in Zenodo version 4590281, 25 have the original pair and
16 have MPM. Use all 12 with both, 6 per person at 5 sites. List all
omissions. Use the same input register as before and the new MPM
register. Check each known length and SHA-256. Do not store images,
voxel values, individual position lists or masks in this repository.
Require the [image](images.json) and [header](headers.json) registers
with SHA-256 digests `52d7f45884160a10fcd391b0e720fa6354311d59db6efb1a1276bf9d583fe7c2`
and `93db7fe2a2e3c06e935c5075cf80964a57613dbd9190efb47018d8725407758f`,
respectively. The [selection](selection.md) was fixed before that
download. A separate blind release or a phantom would answer different questions.

Use the index order and units defined by [NIfTI](https://nifti.nimh.nih.gov/nifti-1.html).
Integer indices are voxel centres. First check finite, invertible
transforms. For this data the MPM `sform` is coded as scanner coordinates.
The `qform` code 2 describes an aligned frame. These codes alone do
not justify treating their anatomical frames as interchangeable.
Require millimetres, known units for spacing, positive scales,
and the two numerical maps in a file to agree to 0.01 mm at all eight
corners. Reject any other transform pattern. Require MP2RAGE transform codes 1 and 1, MPM codes 1 and 2, in
`sform` then `qform` order. The MPM grid has dimensions 336 by 384
by 256, coordinates in posterior, superior and right directions, a
negative spatial determinant and spacing near 0.651, 0.651 and
0.700 mm. Its two transform versions differ by less than 0.000016 mm
at the corners. The MP2RAGE directions may depend on the visit.
Check the recorded directions and preserve handedness. Opposite array directions alone do not rule out a comparison.

Let $F$ and $G$ be the two scanner-coordinate transforms from the
reference and MPM indices, including the offset. Apply $G^{-1} F$
to each reference centre. Round each of the three coordinates down
after adding $1/2$. This identifies an index box. It need not minimize
Euclidean distance for an oblique grid with shear. Check the calculation
against exact rational rounding of the stored transform coefficients
using integer enclosures and direct resolution of any ambiguous centre.
Count exact ties. Report the largest centre distance for retained
requests. Do not treat header arithmetic as proof of registration.
Repeat the coordinate lookup with both `qform` matrices, as an arithmetic
sensitivity check only. Count changes to the chosen MPM indices.

## Labels and comparisons

For each visit count reference requests $n$ on the primary mask,
outside-grid indices, nonfinite, zero and negative sampled values,
and available positions $m$ with finite positive MPM time. Report
loss among those covered, their fraction of all requests and overall
loss with one error per unavailable request. If the count of errors
among covered requests is $d$, the latter loss is $(d+n-m)/n$.
Compute each fraction per visit. Average the 12 fractions with equal
visit weights. This also weights both people equally. Give per-person
means and visit ranges. These observations cannot support independence,
confidence intervals or site generalization.

Use the original primary labels on the full reference mask for both
MP2RAGE products, including zero contrast. Require byte agreement of
the original count tables. Rank MPM times on the sampled, covered
positions. Count repeats with multiplicity. For $k$ bands, put a value
with $l$ smaller and $t$ equal values into band
$\lfloor k(2l+t)/(2m)\rfloor$. Use $k=4$ and repeat with $k=2,8$ as
sensitivity analyses. Count displaced and repeated samples. Save
the exact joint counts of all three labels, the unavailable rows
by reference band and by contrast band and the error counts by band.
Never infer the positive time mask from the contrast image.

Evaluate all of these alternatives, with the same observations for
the two candidate sources on each covered comparison.

1. Keep the target label. It is exact and costs the same per position.
2. Keep no measurement. Report the best fixed label on the same positions.
3. For MPM use the same band name. This is the required ordered rule.
4. For the uniform image use the opposite band. This is the original
   comparison restricted to the same requests. Also give both other
   orders and the full reference result for the uniform image.
5. The best nondecreasing MPM lookup may merge bands. Also fit a
   nonincreasing one for the uniform image. Break ties in lexicographic
   order. These comparisons describe what can be fitted on the table.
6. Fit the best permutation, and count and check all tied optima.
7. Fit the best arbitrary directional lookup. Take the smallest
   maximizing label. Give the opposite direction separately.
8. Group all requests by the identity of the selected MPM voxel.
   Count correct outputs if a lookup knows this identity and can
   choose one most frequent target label for it. No rule based only
   on that voxel's band can do better. The lower limit concerns this
   sampling policy only. It can be zero.
9. Compare the coverable permutation errors with G2, variation of
   information, exponential and cell bounds and the later inverse
   entropy method. As before, test 5%, 10%, 20%, 30% and 50%, counting
   equality as success. Also test the universal error cap $1-1/k$
   from a uniformly random permutation in expectation. Round upper
   counts down before testing. If a method's premise fails, report
   no certificate. Keep any inconclusive rounding visible. A certificate
   does not establish a specified translation. An error count and
   rule are the cheapest direct answer for the actual stored task.
10. Apply the alternative header mapping and six shifts, one index in
    either direction along each MPM axis. Use the same four-band code
    and same-name rule. Compare errors on the common covered positions
    of all eight versions, including the primary rule. Preserve the
    original cutoffs. The numerator for an unseen value has $t=0$. For a value absent from the primary fit, apply
    the rank formula with the original counts and cap at $k-1$ above
    the last value. Report full availability and loss per variant.
    These shifts are stress tests, not estimates of actual motion.

Reject raw intensity interpolation for the fixed lookup question. It
requires different stored data and would alter the quantity. Reject
subject-specific rigid, affine and nonlinear alignment fits here.
They are important for an anatomical comparison but change the stated
archive operation. A same-grid simulation checks code, not registration.
Individual tables are used for estimation and scoring. No out-of-sample
loss, improvement over imaging systems or empirical proof of G2.

## Execution

Use [the original lock](../../face-task/lock1.txt), CPython 3.13.7 and deterministic single-thread
settings. Require all 12 header pairs, all 36 measured three-way
tables, comparisons in both directions and all shift cases. Check
the raw array values through two readers, coordinate arithmetic,
the coverage identities and the directional errors. Use the earlier
rational intervals, exhaustive permutations and subset recursion.
Also check the counts and bounds by another implementation. Stop on
any missing file, coordinate conflict, nonpositive denominator,
order contradiction or mismatch. Keep each diagnostic. Change the
plan first if a premise needs revision. Use the finite retained
tables for the plan's arithmetic, without changing the estimator.
The earlier Rust test concerns the original study. No transfer of
its execution credit. No changes to the public API.

Include controls for a shifted index, missing position, tie, duplicate
voxel, changed mask, swapped label or coordinate, zero input, constant
field, empty class and wrong assignment. Require all declared work
and a diagnostic for each refusal in both Python modes. Budget six
hours per attempt, no more than 64 million positions per map, eight
million retained positions per case and 12 new files. Reproduction
may reuse the same files after checking all hashes. The study is
retrospective with shared code and data. Human scientific disposition,
clinical utility and external confirmation remain open.
