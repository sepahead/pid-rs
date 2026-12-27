[Previous · One face task and three recording methods](brain.md) · [Guide](../MATHEMATICAL_RESULTS_GUIDE_CURRENT.md) · [PDF pp. 147–166](../output/pdf/mathematical-results-guide-current.pdf) · [Next · Applications, faults and backup sensors](sensors.md)

# Can one brain image supply the labels of another?

Compare ranks at the same positions in a scan at seven tesla. Check the effect of changing the acquisition.

[Definitions and a worked example](start.md)

---

## Can one label replace another in a 7 tesla brain scan?

A laboratory already needs the image contrast at each voxel, a small volume in a three-dimensional grid. It wants to keep only one label per voxel. Could that label also recover a band of longitudinal relaxation time, $`T_1`$? Count one error for each wrong band. Use the same positions throughout one comparison.

**Result.** With four bands, reversing the band names gave a mean error of 0.0633% across 25 scans. No other permutation did better. Direct counts give this answer. In a separate test, a new bound in pid-rs gave an error limit from two saved information values. A later calculation from two classical entropy summaries gave a tighter limit in all 150 tables. Keep the error count and the rule if this is the only question.

**Why compare these images?** Magnetic resonance imaging (MRI) uses a pulse sequence to acquire signals. [Marques and colleagues](https://doi.org/10.1016/j.neuroimage.2009.10.002) combine two images at different inversion times. The sequence is magnetization-prepared two rapid gradient echoes (MP2RAGE). Its uniform image shows $`T_1`$-weighted contrast. A signal model gives a quantitative map of $`T_1`$. Both products use the same acquisition. This dependence can explain close agreement of ranks.

An order reversal of **bands** need not hold for every sequence or for the underlying values. [Ruijters, Lund and Vinding](https://doi.org/10.1002/mrm.30363) discuss ambiguous signal values and a second contrast in a different study at 3 tesla. Our comparison uses processed images at 7 tesla. It tests neither that correction nor the accuracy of $`T_1`$. The contrast bands are ranks within a scan. They carry no time unit and give no tissue diagnosis.

---

## Which observations enter the comparison?

Use Maximilian Völker's [Traveling Heads Quantitative MRI 7T Dataset, version 4590281](https://doi.org/10.5281/zenodo.4590281), under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). [Voelker and colleagues, section 2.2.2](https://doi.org/10.1016/j.neuroimage.2021.117910) describe the acquisition and transmit-field correction. The release identifies the uniform image and $`T_1`$ map after gradient distortion correction and brain extraction by the suffix `gdc_brain`. Use those files together. Do not mix in the separate `corr` files or the earlier one-visit release.

- The archive has 29 person-visit directories at ten sites. Both people lack the required pair in Leipzig and Vienna. The remaining 25 visits cover eight sites. One person contributed 13 visits and the other 12. Each scan means one such pair.
- Require the same grid, millimetre coordinates and 0.75 mm spacing along each axis. Check both active coordinate transforms for each image at all eight corners. The largest distance between corresponding corners was below 0.000024 mm. The tolerance was 0.01 mm. These checks cannot establish anatomical accuracy.
- All entries were finite and nonnegative. At 409,218,210 positions both values were zero. At 86,164,200 both were positive. At 745,590 only $`T_1`$ was positive. None had positive contrast alone.

**Primary mask.** Retain all 86,909,790 positions with positive $`T_1`$. The sender has both maps. The receiver needs the saved mask. Zero contrast alone cannot identify it. Repeat after excluding zero contrast and recompute both rankings. No coordinates are matched across visits. Voxels and repeat visits are dependent. Treat the results as descriptions of these files.

---

## How to label one voxel

Let $`n`$ be the number of retained positions in a scan. Use $`k=4`$ bands first. Also use $`k=2`$ and $`k=8`$. In each image separately, let $`l`$ be the number of values strictly below the current value. Let $`t`$ count all its ties, including itself. The band is

```math
 \left\lfloor \frac{k(2l+t)}{2n}\right\rfloor .
```

This places a group of ties at the midpoint of the fraction of positions it occupies. The floor takes the largest integer no greater than its argument. Labels run from zero through $`k-1`$. An exact cut enters the higher band. Bands need not have equal sizes.

**Why this matters.** Take five distinct values in increasing order and a second list in decreasing order. With four bands the lists give $`0,1,2,2,3`$ and $`3,2,2,1,0`$. The middle position has label 2 on both sides. Reversing names predicts 1 there. Even opposite orders can give a wrong label. No midpoint landed exactly on a cut in the measured comparisons.

Write $`X`$ for the contrast band and $`Y`$ for the time band. Add one to the cell for $`(X,Y)`$ at each position. Give each position probability $`1/n`$ within the scan. Count a correct prediction when the proposed time label equals $`Y`$. Fit and score any chosen translation on these same counts. There is no training split or forecast for a new subject.

**Storage.** Four names take two bits each, apart from the mask and coding instructions. If only time bands matter, store them directly. Keep both when exact recovery of both is required. The comparison presumes that the contrast band is already needed.

---

## An example with 3284501 positions

Use the first person in Berlin on 11 December 2018. Keep positive $`T_1`$. In each row, predict the column with the largest count. The column headings give the time bands.

| Contrast | 0 | 1 | 2 | 3 | Errors |
|---:|---:|---:|---:|---:|---:|
| 0 | 0 | 0 | 0 | 820688 | 0 |
| 1 | 0 | 68 | 820331 | 1386 | 1454 |
| 2 | 403 | 820284 | 0 | 0 | 403 |
| 3 | 821341 | 0 | 0 | 0 | 0 |

**The answer by inspection.** Reverse the names. The winning entry contains more than half of its row and more than half of its column. The four winners occupy different columns. Thus even a rule that could reuse a column would not help. The same argument applies from time to contrast. The optimum is unique. The errors by time band are 403, 68, 0 and 1,386.

The error is $`(68+1386+403)/3284501`$, or about 0.05654%. Unchanged names give only 68 correct entries. Always guessing the most frequent time band gives 822,074 correct entries and 2,462,427 errors. These baselines define very different tasks from recovering a physical time value.

**A single translation.** In all 150 tables the reversed entries have both strict majorities. Thus reversal works best for each person and for every positive weighted mean of the scan errors at fixed $`k`$. This conclusion needs a check. Two scans with balanced binary labels, one identical and one reversed, each allow perfect recovery. One common permutation makes 50% errors if they have equal weight.

---

## Why the errors occur at band boundaries

This check came after we saw the tables. Reverse the order of the time columns. Number the new rows and columns from 1 through $`k`$. Let $`A_i`$ count positions in the first $`i`$ rows and $`B_j`$ count positions in the first $`j`$ columns. Set $`A_0=B_0=0`$.

Suppose one list of positions puts both band labels in increasing order, with ties allowed. Then row $`i`$ occupies positions $`A_{i-1}+1`$ through $`A_i`$. Column $`j`$ occupies positions $`B_{j-1}+1`$ through $`B_j`$. Their overlap gives the count

```math
 \max\{0,\min(A_i,B_j)-\max(A_{i-1},B_{j-1})\}.
```

This is the classical common ordering of two variables. Conversely these counts construct such a list. A crossing would require two occupied cells with one row index increasing and its column index decreasing. Sorting by row and then column constructs the list whenever there is no crossing.

**Check the premise.** Every cell in all 150 tables matched. Each wrong pair was one band apart. At cut $`i`$ the first $`A_i`$ and $`B_i`$ positions are nested. Exactly $`|A_i-B_i|`$ cross the cut. In Berlin the three differences were 1,386, 68 and 403. They sum to 1,857. A two-band jump would count twice. The result concerns the band labels only.

The two sets of band sizes alone do not prove this order. A table with counts 2 on both diagonal cells and zero elsewhere has the same margins as a table of four ones. Their best errors are zero and one half. Even the best fixed-label lower bound from the margins, half the sum of absolute size differences, gave only 1,789 in Berlin. It counts only net excess per band.

---

## What did the new pid-rs result add?

Suppose only two informative means are available. Can a reader still limit the best error? [Makkeh, Gutknecht and Wibral](https://arxiv.org/abs/2002.03356v5) define the categorical shared exclusions of partial information decomposition (PID). At a positive cell of probability $`c`$, let $`a`$ and $`b`$ be its row and column probabilities. Matching either label has probability $`u=a+b-c`$. The two informative unique parts are $`\ln(u/a)`$ and $`\ln(u/b)`$. Use natural logarithms and nats. Average each part with weights $`c`$. Let $`D`$ be the sum of the two means.

**The added step is G2.** Write $`e`$ for the least fraction wrong after a permutation. The sharp matching bound proved earlier gives $`e\le D/\ln4`$. The definition alone gives no such inequality. A constant target suffices to compute these informative means. All signed terms would be zero with that target. The target conveys no tissue information.

In the Berlin table the cell of count 68 has row sum 821,785 and column sum 820,352. The union count is 1,642,069. Its first part is $`\ln(1642069/821785)`$. Multiply by $`68/3284501`$. Add the corresponding products for the other six occupied cells. The means for the two directions are approximately 0.00095662728 and 0.00095632200 nats.

Use the unrounded means. The number of errors is an integer. It is at most $`\lfloor nD/\ln4\rfloor=4532`$. This answers a question about the existence of a translation. It supplies neither its name nor a guarantee for a particular reversal. Direct counts gave both the rule and the 1,857 errors. No new theorem was required for that observation.

---

## Which simpler limits also apply?

Let $`H(X)`$ be the sum of $`-a\ln a`$ over positive row probabilities. Define $`H(Y)`$ using columns and $`H(X,Y)`$ using cells. All three are entropies in nats. Set $`H(Y\mid X)=H(X,Y)-H(X)`$ and exchange $`X,Y`$ for the other direction.

**Conditional entropies.** Their sum $`V`$ is the average of $`\ln(ab/c^2)`$. Since $`ab-uc=(a-c)(b-c)\ge0`$, we have $`u^2/(ab)\le ab/c^2`$. Thus $`D\le V`$. The bound $`V/\ln4`$ cannot improve on G2.

**Cell counts.** Give a positive cell weight $`c/\max(a,b)`$ and give every empty cell zero. A row sum is at most $`\sum c/a=1`$ for a positive row. The same holds for columns. By the matching argument in G2, a permutation retains at least the weighted sum of the cell probabilities. Therefore

```math
 e\le 1-\sum_{c>0}\frac{c^2}{\max(a,b)}
 \le 1-\frac{\sum c^2}{m}
 \le 1-\frac{\exp[-H(X,Y)]}{m},
```

where $`m`$ is the largest marginal probability. The middle inequality increases each denominator. For the last step use concavity of the logarithm with weights $`c`$. It gives $`\ln\sum c^2\ge\sum c\ln c`$. The last bound needs only the joint entropy and $`m`$. Equal band sizes cannot be assumed.

In Berlin these three upper limits on the count were 20,797 for $`V`$, 5,495 for the cells and 18,156 for the exponential formula. A complete table permits exact matching. These simple bounds also show why one must specify the summaries in any comparison.

---

## A stronger use of entropy

The first two entropy formulas were loose. After seeing the results, we tested another calculation. It uses two classical summaries and the known values $`k,n`$. Let $`g`$ be the smaller marginal entropy. Let $`h`$ be the smaller conditional entropy. Use a lower limit on $`g`$ and an upper limit on $`h`$ when rounding. The two minima need not come from the same direction.

**Step 1. Bound the smallest band.** For either label let $`p`$ be the mass of one band and set $`q=1/k`$. For fixed $`p`$, entropy is greatest when all remaining masses are equal. This follows by concavity of $`-x\ln x`$ with value zero at zero. Thus

```math
 \ln k-g\ \ge\
 p\ln(p/q)+(1-p)\ln((1-p)/(1-q))\ \ge\ 2(p-q)^2.
```

For the second inequality, subtract $`2(p-q)^2`$. The value and slope vanish at $`p=q`$. The second derivative $`1/[p(1-p)]-4`$ is nonnegative inside $`(0,1)`$. Take limits at the ends. This is the binary case of Pinsker's inequality. Each band has mass at least

```math
 L=1/k-\sqrt{(\ln k-g)/2}.
```

**Step 2. Bound a directional error.** Choose the direction that gives $`h`$. In each input row, choose the most frequent output. Write $`a_i`$ for the row probability, $`q_i`$ for its conditional error and $`d=\sum_i a_iq_i`$. For $`q_i\le1/2`$, the row entropy is at least the binary entropy $`b(q_i)=-q_i\ln q_i-(1-q_i)\ln(1-q_i)`$. Merging all errors into one category removes their internal entropy. The chord of $`b`$ gives $`b(q_i)\ge q_i\ln4`$.

---

## When can this rule recover both labels?

For $`q_i>1/2`$ each positive conditional probability is at most $`1-q_i`$. Thus row entropy is at least $`-\ln(1-q_i)`$. This equals $`q_i\ln4`$ at $`1/2`$ and has derivative at least $`2>\ln4`$ above it. Averaging proves $`d\le h/\ln4`$. See also [Hellman and Raviv, 1970](https://www-ee.stanford.edu/~hellman/publications/07.pdf).

**Step 3. Check before using the inverse.** Require $`L>0`$ and $`h<L\ln2`$. Then $`d<L/2`$. Every row has a strict majority since $`a_i q_i\le d<a_i/2`$. An unused output would cost at least $`L`$. Therefore all $`k`$ outputs occur among $`k`$ choices. The rule is a permutation and $`e=d`$. Without this test a constant output given a fair binary input has conditional entropy zero but best permutation error $`1/2`$.

**Step 4. Invert the small-error bound.** Write $`x_i=a_iq_i`$. For $`x>0`$ and $`a>x`$, the derivative of $`a\,b(x/a)`$ in $`a`$ is $`-\ln(1-x/a)>0`$. For $`x=0`$ the product is zero. Therefore

```math
 h\ \ge\ \sum_i a_i b(x_i/a_i)
 \ \ge\ L\sum_i b(x_i/L)\ \ge\ L b(e/L).
```

For $`e>0`$, concavity gives $`b(x_i/L)\ge(x_i/e)b(e/L)`$, since $`b(0)=0`$. Sum and use $`\sum x_i=e`$. At zero the result is immediate. The binary entropy increases on $`[0,1/2]`$. Find the largest integer $`j\le nL/2`$ with $`L b(j/(nL))\le h`$. This limits the error count. The project combined these steps for the comparison. No claim of priority or formal proof of this calculation is made.

---

## The answer across all scans

For Berlin the lower limits on $`g,L`$ were 1.386293895475 nats and 0.249517483217. The upper limit on $`h`$ was 0.004388771789 nats. The left side of $`L b(j/(nL))\le h`$ is about 0.004388057 at 2,064 and 0.004389878 at 2,065. The rule therefore gives 2,064. All tables passed both conditions. Even the smallest $`L`$ exceeded 0.1226 and the largest $`h`$ was below 0.0193 nats.

**Mean percentages.** For each scan turn each limit into an integer count first. Divide by the scan size. Give the 25 visits equal weight. Use positive $`T_1`$ throughout. Under **Both**, also require nonzero contrast and recompute the ranks. The inverse uses the stronger entropy calculation.

| Mask | Bands | Actual | G2 | Inverse | Cells | Exponential | $`V/\ln4`$ |
|---|---:|---:|---:|---:|---:|---:|---:|
| Primary | 4 | 0.0633 | 0.1544 | 0.0728 | 0.1780 | 0.6306 | 0.7109 |
| Primary | 2 | 0.0188 | 0.0459 | 0.0188 | 0.0563 | 0.2021 | 0.2312 |
| Primary | 8 | 0.1697 | 0.4134 | 0.2370 | 0.4695 | 1.6769 | 1.6762 |
| Both | 4 | 0.0714 | 0.1742 | 0.0836 | 0.1979 | 0.6991 | 0.7972 |
| Both | 2 | 0.0208 | 0.0509 | 0.0208 | 0.0625 | 0.2234 | 0.2583 |
| Both | 8 | 0.1734 | 0.4224 | 0.2437 | 0.4767 | 1.6734 | 1.7129 |

**What changed?** G2 beat both initial entropy formulas 150 times. The cell bound beat G2 twice. The inverse beat G2 every time and gave the exact count on all 50 binary tables. All five limits met all five planned tolerances of 5%, 10%, 20%, 30% and 50%. No planned decision changed.

---

## Which limit would change the decision?

![Berlin, person 1. Reversing four bands gives the fewest errors on 3,284,501 positions with positive relaxation time. The entropy and G2 limits apply to an optimal translation. Source data from Völker. Calculations in pid-rs.](../assets/figures/contrast-bands.png)

[![Zoom in](../assets/zoom.svg)](https://raw.githubusercontent.com/sepahead/pid-rs/main/assets/figures/contrast-bands.png) Berlin, person 1. Reversing four bands gives the fewest errors on 3,284,501 positions with positive relaxation time. The entropy and G2 limits apply to an optimal translation. Source data from Völker. Calculations in pid-rs. [Original figure](../audit/research/recorded-imaging/figures/contrast-bands.svg)

**Read panel A by row.** The time bands run from short to long across the page. The contrast bands run from low to high down the page. Each count gives the number of positions in both bands. Read the largest entries from the upper right to the lower left. Every other positive count is an error under reversal.

**Read panel B from the same zero.** The first bar gives observed errors. The next two give maximum counts guaranteed for a best permutation. The entropy limit needs sufficiently large bands and sufficiently low uncertainty. G2 needs only the two informative means in this finite problem.

For a tolerance of 2,064 through 4,531 errors the stronger entropy calculation certifies that a permutation suffices. G2 alone does not settle those cases. From 1,857 through 2,063, exact counting settles cases that both limits leave open. Below 1,857 the optimum itself rules out success. These intervals describe the measured example. We selected no new tolerance after the results.

**Source.** Völker, Traveling Heads, person 1 in Berlin. The project formed the bands and checked these limits. The figure concerns one acquisition and uses the positive relaxation-time mask.

---

## What to retain and how to check the result

**Practical choice.** Keep both measurements for any task that needs the values. If the task requires both labels exactly, even reversal loses information. If only one result may be stored, the best error count and the denominator decide every tolerance question for this fixed comparison. Add the winning permutation to decode. A higher bound than the tolerance is inconclusive.

For any one scan, a smaller bound certifies extra tolerances from that bound inclusive to the larger bound exclusive. In Berlin G2 certifies counts from 4,532 through 18,155 that neither initial entropy formula settles. The stronger entropy comparison already settles them. It also certifies 2,064 through 4,531. Only a separate comparison such as direct counting establishes that reversal itself suffices. The follow-up comparisons used the same exposed data.

**What changes with the mask?** With four bands the error ranged from about 0.0196% to 0.1224%. Removing zero contrast improved it in ten scans and worsened it in fifteen. The retained set and its ranks both change. The first person's mean was 0.0628% on the primary mask. The second person's was 0.0637%. Equal weight per person gives 0.0633%. These figures supply no population error interval.

**How to repeat the comparison.** See the [complete tables and instructions](../audit/research/recorded-imaging/quantitative/README.md), [inputs](../audit/research/recorded-imaging/quantitative/maps.json), [permutations](../audit/research/recorded-imaging/quantitative/results.json), [order check](../audit/research/recorded-imaging/quantitative/order.json) and [integer limits](../audit/research/recorded-imaging/quantitative/entropy.json). The cell formula won against G2 for the second person at ERL on 26 February 2019 and at ES on 13 August 2019, both with four bands and the primary mask. The 150 tables reuse 25 scan pairs from two people. There is no independent confirmation.

---

## How the error limits were calculated

Use rational arithmetic to enclose a logarithm with argument at least one. Divide by powers of two to give $`1\le r\le2`$. Put $`z=(r-1)/(r+1)`$. Integrate the geometric series for $`2/(1-z^2)`$ from zero to $`z`$ to obtain $`\ln r`$. Keep the terms $`2z^j/j`$ for odd $`j`$ through 53. Bound the omitted sum by $`2z^{55}/[55(1-z^2)]`$. Apply the same rule to $`\ln 2`$ and add back one copy per division.

For joint entropy $`H`$ we have $`0\le H\le\ln64<5`$. For $`\exp H`$ keep powers through 50 with their factorial denominators. Divide the first omitted term by $`1-H/52`$ to bound the tail. Round lower endpoints down and upper endpoints up. Take the square root in the mass bound upwards. Use intervals for the cost at every step of the integer search. Recheck the comparison with 65-digit decimal arithmetic. No interval straddled a needed decision.

## Rust implementation and computational cost

The [offline reader](../audit/research/recorded-imaging/quantitative/read.rs) expands the table into three integer columns. It uses the two band labels and a constant target. It calls `discrete_sxpid2_averaged_with_budget` in the default categorical interface. It checks the standard resource refusals before setting explicit study limits. No change to library defaults is required.

For $`n`$ positions and $`s`$ occupied pairs, each input has shape $`n`$ by one. Here $`n`$ ranged from 3,237,235 to 3,652,138 and $`s`$ was 3, 7 or 15. With the number of sources and dimensions fixed, allow order $`n\log n+s^2`$ work and order $`n+s`$ storage. Python sorts for ranking and scores $`k!`$ permutations in each table. No fitting of a signal model, resampling, timing claim or formal proof of the image reader is involved.

**Execution.** Each of 150 tables supplies 15 values. Compare the informative, misinformative and signed means at four atoms and three mutual information values. With a constant target the first two parts agree and every signed result is zero in exact arithmetic. The release build finished within 120 seconds per table. Five debug attempts timed out under that limit. A [separate debug run](../audit/research/recorded-imaging/quantitative/debug-plan.md) allowed 600 seconds per table. It finished within the same six-hour total limit. All 2,250 numbers agreed between builds. The largest difference from the decimal reference was below $`4.45\times10^{-16}`$ nats. The two builds share the inputs and library.

---

## Can another acquisition supply the same time labels?

**Decision.** A laboratory has two maps of longitudinal relaxation time ($`T_1`$) from one visit. It needs the four-level label of a position in the first map. Can it recover that label from the second? The positions and the reference mask, a list of positions to keep, are available. The laboratory can compute the labels before removing any map. The test asks about files as supplied at 7 tesla. It cannot establish which map measures the true time more accurately.

**Two different inputs.** The reference map comes from the two inversion times of the MP2RAGE sequence. The uniform contrast image comes from that same acquisition. The second time map comes from multiparameter mapping (MPM) with separate multi-echo gradient echo data. [Voelker and colleagues, sections 2.2.2 and 2.2.5](https://doi.org/10.1016/j.neuroimage.2021.117910) describe the acquisitions. The [archive](https://doi.org/10.5281/zenodo.4590281) describes the MPM file `mpm_T1.nii.gz` in seconds. Use that time, not its reciprocal rate. Multiplying by a positive constant preserves ranks.

**Result.** With four bands the mean error on covered requests was 52.5372% for the other time map. Reversing the contrast labels from the same acquisition gave 0.0574% on the very same requests. Direct comparisons give both answers. The project tested whether its bound G2 could certify a low error from two informative means alone. It added no pass at any planned tolerance.

**Selection.** Of 29 visits, 13 lacked MPM and four lacked the first pair. Keep all 12 with both. Each person contributed one visit at each of five sites and a second at one site. Use equal weight per visit. These people recur in the 25 scans in the first study. Neither voxels nor visits are independent study participants.

---

## How to find a position in the other file

A voxel index has three integer coordinates, starting at zero. Each refers to a centre. The [NIfTI image header](https://nifti.nimh.nih.gov/nifti-1.html) can give two transforms. Each converts indices to coordinates in millimetres. Use the scanner transform (`sform` code 1) from each file. Let $`F`$ give the reference transform and $`G`$ the MPM transform. Include both offsets. For index $`i`$ compute $`G^{-1}F(i)`$. Add one half to each coordinate and round down to the next integer at or below it. An exact tie goes up. This selects an index box. A sheared grid need not give the nearest centre.

The MPM grid has 336 by 384 by 256 positions. Its axes point posteriorly, superiorly and to the right. The spacings are approximately 0.651, 0.651 and 0.700 mm. Do not copy the array index from the 0.75 mm reference grid. Across all covered requests, the largest distance between corresponding centres in header coordinates was 0.57647 mm. No exact tie occurred.

**What can go wrong?** The paper describes registering a proton-density-weighted echo to an inversion image and transferring region masks. This gives no guarantee of anatomical correspondence for the two exported maps. Both acquisitions can also share field corrections. Header agreement cannot rule out motion, distortion or common error.

**Arithmetic check.** Compute the transform between indices as rational numbers from the stored coefficients. Round each coefficient down in units of $`10^{-12}`$. With nonnegative indices, the resulting coordinate is low by less than one unit times $`1+i_1+i_2+i_3`$. If this interval touches a rounding boundary, resolve the coordinate exactly. Repeat with the decoded `qform` transforms as a sensitivity check. Their codes are 1 for the reference and 2 for MPM. Code 2 permits an aligned frame. These transforms changed 357 selected indices.

---

## Which values enter the ranks?

Use all reference positions with positive finite time and finite uniform contrast. Keep those original labels even when MPM fails. Let $`n`$ count requests in a visit. Let $`m`$ count those with a finite positive MPM value in the chosen voxel. Across visits, 41,250,413 of 41,329,843 requests were covered. All 79,430 failures were zero values. No chosen index lay outside the grid. Equal-visit mean coverage was 99.8035%.

Rank MPM values only on the $`m`$ covered requests of that visit. For $`k`$ bands numbered from zero, let $`l`$ values be smaller and $`t`$ values equal to the one in question. Assign the integer part of $`k(2l+t)/(2m)`$. This requires the reference mask. It differs from ranking the entire MPM volume.

**What has to be retained?** If the reference band alone matters, store it directly. It costs the same number of bits per position as the other band. Transferring a label is of interest when the second map already serves another purpose. A band cannot recover a numerical time.

**Loss.** A fixed rule uses the same band name for MPM. The uniform contrast rule reverses the order. Charge one error per wrong label. For $`d`$ errors on covered requests, compare $`d/m`$ on matching positions. For MPM also report $`(d+n-m)/n`$ on all requests. A common error is to drop $`n-m`$ silently.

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

Keeping the names gives $`428618+306836+338968+481334=1555756`$ correct. The difference gives 1,708,980 errors. Add 19,765 uncovered requests for 1,728,745 total failures. By contrast, the reversed uniform image gave 1,855 errors on covered requests and 1,857 on all requests.

**Keep every name distinct.** A permutation must use each output once. Each diagonal entry above is largest in its row. Therefore identity is optimal here. Exhaustive assignment gave identity as the unique best permutation on all 12 four-band tables.

**Allow a merger.** For the second person in Berlin, row 1 contained 338,611, 281,850, 144,587 and 91,510 positions. Sending bands 0 and 1 to label 0 gave $`338611-281850=56761`$ more correct answers. This rule preserves order but discards a distinction. It reduced the errors from 1,977,128 to 1,920,367. Six visits benefited from this change. The remaining six had no gain. These are fits to each table and use the answers.

---

## How much changes with the number of bands?

Average the error percentage of each visit with equal weight. The first three rules use the second acquisition. The fourth uses the uniform image from the reference acquisition. All four use the same covered requests. The last column charges uncovered MPM requests as errors for the same-name rule.

| Bands | Same name | Permutation | Lookup | Contrast | All requests |
|---:|---:|---:|---:|---:|---:|
| 2 | 23.3033 | 23.3033 | 23.3033 | 0.0158 | 23.4531 |
| 4 | 52.5372 | 52.5372 | 52.0103 | 0.0574 | 52.6281 |
| 8 | 72.1621 | 71.9262 | 70.7926 | 0.1797 | 72.2165 |

The lookup takes the most frequent reference band in each row. Take the smallest label in a tie. The best nondecreasing MPM rule attained this minimum on all 36 tables. To reproduce it, list nondecreasing sequences of $`k`$ labels, one output per row. Minimise errors and take the first sequence in dictionary order among ties. For contrast use nonincreasing sequences. Reversal attained the row minimum on all 36 contrast tables.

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

G2 bounds the smallest fraction of mismatches under a permutation. It uses two mean informative contributions for categorical labels. It does not choose the rule. For the first Berlin table the two means were approximately 0.489563 and 0.489530 nats. Sum them and divide by $`\ln4`$. Multiply by 3,264,736 covered requests. With the unrounded values, at most 2,305,773 errors are necessary. The cell bound gave 2,090,154. Counting gave exactly 1,708,980.

**Why did the earlier comparison change?** On the same acquisition the inverse entropy bound had a tighter limit than G2, even after restricting to the 36 covered tables here. For MPM its small-error premise failed on all 36. For example, in the Berlin table the smaller conditional entropy exceeded 1.15 nats. The lower mass bound times $`\ln 2`$ was below 0.18. The cell bound was tighter than G2 on all 36 MPM tables. It needs the joint counts, which also give the answer directly.

**Decisions.** A uniformly random permutation gets an expected fraction $`1/k`$ correct. Some permutation does at least this well. Limit every error bound to $`1-1/k`$, multiply by the count and round down. Test 5%, 10%, 20%, 30% and 50%, including equality. G2 certified only the twelve two-band 50% passes, already guaranteed by this simple argument. Direct counts put all twelve below 30% and two four-band errors below 50%. No extra tolerance pass needed G2. Its value here is a guarantee when only the two informative means remain.

## Rust implementation and computational cost

The [reproduction files](../audit/research/recorded-imaging/quantitative/transfer/README.md) use Python for coordinate conversion, ranking and assignment. For $`n`$ requests allow order $`n\log n`$ work and order $`n`$ extra storage beside the images for fixed $`k\le8`$. Score $`k!`$ permutations and check the subset recurrence. The Rust test of the first study does not cover this second calculation. There is no new Rust interface, runtime comparison or clinical conclusion.

---

[Previous · One face task and three recording methods](brain.md) · [Guide](../MATHEMATICAL_RESULTS_GUIDE_CURRENT.md) · [PDF pp. 147–166](../output/pdf/mathematical-results-guide-current.pdf) · [Next · Applications, faults and backup sensors](sensors.md)
