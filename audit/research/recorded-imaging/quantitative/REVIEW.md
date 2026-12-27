# Can we discard a label after measuring both images?

Sepehr Mahmoudian · December 2026. Cite the revision containing these files.

**Keep the label if even one wrong answer matters.** A visit supplies a
pair of processed images. Even the best renaming makes errors. Reversing
four names gives a mean error of 0.0633% in 25 visits for two images of
the same acquisition. A time label from another acquisition is a much
poorer substitute. The [first comparison](README.md) and [second comparison](transfer/README.md)
state the physical inputs, counts, losses and restrictions.

## What was measured

Both analyses use the [7 tesla archive of Völker](https://doi.org/10.5281/zenodo.4590281)
and the accompanying [acquisition and processing paper](https://doi.org/10.1016/j.neuroimage.2021.117910).
They ask about labels of stored images. They cannot establish accuracy
against a physical relaxation time, diagnose a participant or justify
omitting a pulse sequence. The related 3 tesla publication discusses a
different acquisition problem. Keep the two studies separate.

Use the [first plan](plan1.md), [additional checks](recheck.md), [order comparison](order-plan.md),
[selection of common visits](transfer/selection.md), [second plan](transfer/plan1.md)
and [position comparison](transfer/positions.md). Separate model reviews
challenged the decision, the non-PID comparisons and the interpretation
before adopting the designs. Later readings had access to the results.
One challenged the use of aggregate tables as evidence that the same voxel
was compared. Another found a misleading name for limits before the
random-permutation comparison. These led to a position comparison and
a corrected field name. Arithmetic, data source, design and research
setting remain shared. There was no held-out test of a selected hypothesis.

**Unit and denominator.** A voxel is a small volume at an image grid
position. One position in one visit makes one request. Repeated positions,
visits and derived maps do not give independent participants. The sample
has two people. A mean of visit percentages gives each visit equal weight.
It is different from pooling all position counts or weighting the two
people equally. The selection rule keeps all visits with the required data.
There is no training set and no new-patient prediction.

## How to challenge the apparent success

1. **Match the grids.** Check [the 50 headers](headers.json). In the
   first comparison the largest corner discrepancy was below 0.000024 mm.
   The primary set has 86,909,790 positions with positive time, including
   745,590 with zero contrast. The contrast file alone cannot identify
   that set. Requiring both values positive gives 86,164,200 positions.
   Recompute ranks for this second question. Use the reference labels
   without refitting them on covered positions for the second acquisition.
2. **Count the ties.** Assign equal values the same band by the midpoint
   rule. Weight each position once. The second raw reader uses the sorted
   cut locations. The 25 visits, two masks and three choices of band
   count give 150 tables. The [checks](challenge.py) cover 4,284 small
   ranking cases and 17 deliberate changes. The counts agree in ordinary
   and optimized Python. [Independent formula for the cuts](cuts.py).
3. **Choose the comparison before interpreting the sign.** Exact counts
   show which permutation minimizes error. Reversal has strict majorities
   in both directions in all 150 tables. An order argument explains why
   errors concentrate at boundaries. A result about these band labels
   does not establish a monotone rule for unprocessed intensities.
   The [permutation check](verify.py) solves a linear assignment and
   recalculates the informative values at 65 decimal digits. The
   [separate rational calculation](compare.py) encloses the logarithms.
4. **Give the alternative the right inputs.** Result G2 bounds the best
   mismatch fraction from two informative means of categorical partial
   information decomposition (PID). It supplies no choice of permutation.
   A saved joint table gives the actual answer. A later inverse bound
   uses marginal and conditional entropies instead. It beat G2 on all
   150 tables and recovered the count exactly in all 50 binary cases.
   This was a stronger retrospective comparison. All five bounds met
   every originally proposed tolerance in this study. No application
   decision required G2.
5. **Use a case where the distinction matters.** In the first Berlin
   four-band example, direct counting gives 1,857 errors. The inverse
   calculation permits at most 2,064 and G2 permits at most 4,532. At a
   tolerance of 2,000 only the count certifies the decision. At 3,000
   either the inverse or the count works. These two examples were chosen
   *after* examining the results. They are explanatory cutoffs.
6. **Change the acquisition.** The second acquisition has another grid.
   Use [the coordinate and rounding rules](transfer/README.md#how-to-find-a-position-in-the-other-file).
   The [ordered comparison](transfer/positions.py) included 41,329,843
   reference positions in 12 visits under eight coordinate choices.
   It checked masks, chosen indices and band assignments in order, in both
   interpreter modes. Shared quaternion decoding and array software remain
   possible common errors. A matching index is no anatomical ground truth.
7. **Count uncovered requests.** On covered requests the second time map
   gives 52.5372% mean error with four names. The same-acquisition
   contrast gives 0.0574% on that subset. With a failure for each missing
   answer, the second time map gives 52.6281%. Merging labels changes
   the permitted action and brings the covered error down to 52.0103%.
   The inverse premise fails on all 36 comparisons for the second time
   map. G2 adds no pass beyond a random-permutation argument at the
   planned tolerances. It still supplies an upper bound from its two
   inputs. The bound using individual joint cells is tighter in all 36
   cases. The [recorded scores](transfer/scores.json) distinguish these
   cases and the matched same-acquisition controls.

## Reproduction and failures

Use the [primary instructions](README.md#how-to-reproduce-the-measurements)
and [second acquisition instructions](transfer/README.md#how-to-reproduce-the-measurements)
with the [environment lock](../face-task/lock1.txt).
The calculations used CPython 3.13.7, NumPy 2.4.6, SciPy 1.17.1 and
NiBabel 5.4.2. The two paths read the same archive members. Extraction
from retained byte ranges reproduced the original 50 and 12 files.
A further test removed the directory range and one image range from
the first cache and one image range from the second. The download
program restored the missing ranges, and the two caches and the
extracted members matched their originals. No test read every byte
of the 19,141,339,200-byte archive.

| Saved input or result | SHA-256 |
|---|---|
| [First plan](plan1.md) | `f4efb14d8148134250df86201179d02cd22aa4c13f75de428ede316fd7a85082` |
| [First tables](tables.json) | `9318f8283b867b7537739f50f74e268790df2c4e874199e281ebfa78487fd189` |
| [First results](results.json) | `d8cff2776a33f1f7fe5c3b35fd1aac6a1512a6e842719986e2d4474ba0b67353` |
| [Second plan](transfer/plan1.md) | `29ac734f0bfdf924fb6fd8c0f5f1ba136fc72d7f14888c1214dfac809e8446f6` |
| [Second scores](transfer/scores.json) | `65d38f3e8139709149924be3e56e435f8e4407de58839e82779e04d8d6c6bc18` |

- The first synthetic test of the second calculation missed ties at
  an integer lower endpoint. It reported zero instead of seven. The
  selected labels were unchanged. The revised checks tested 2,142
  cut rules with nine queries each before using the images.
- A comparison after writing and reading the second results rejected
  an array because Python used a list after reading and a tuple before
  writing. The corrected test uses the serialized data and rejects a
  changed label. The field `before_random_cap` identifies values already
  limited to probability one but before the random-permutation bound.
  The final comparison checked 72 paired cases and six printed tables.
- The [Rust reader](read.rs) uses the declared pid-core revision and
  calls the actual categorical routine with a constant target. It checks
  both resource refusals before specifying larger limits. It measures
  neither time as a continuous source nor retained information about a
  biological target. The two builds gave identical lines on all 150
  distinct inputs, including 2,250 numerical fields. The largest
  absolute difference from the decimal reference was below
  `4.45 × 10⁻¹⁶` nats. The release build met the original 120 seconds
  per table. Five debug attempts timed out. A [separate attempt](debug-plan.md)
  allowed 600 seconds per table for debug only. It passed under the
  original six-hour total limit. The earlier attempts remain failed.
  The exercise gives no timing comparison or new default allowance.

The [combined review](../../../evidence/december-review-2026-12-26.md)
lists the checks common to these studies. The measured result concerns
data retention and the limits of summary statistics. A physical comparison
would need a specified tissue reference, a registration assessment and
separate participants for evaluating a chosen rule.
