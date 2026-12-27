[Previous · Zebrafish signals and stored forecasts](fish.md) · [Guide](../MATHEMATICAL_RESULTS_GUIDE_CURRENT.md) · [PDF pp. 132–146](../output/pdf/mathematical-results-guide-current.pdf) · [Next · Can one brain image supply the labels of another?](scans.md)

# One face task and three recording methods

Compare two brain signals on the same trials. Keep repeated pictures and the five people distinct.

[Definitions and a worked example](start.md)

---

## Does a second measurement help identify an intact face?

[Wakeman and Henson](https://doi.org/10.1038/sdata.2015.1) recorded responses to familiar faces, unfamiliar faces and scrambled images. The participants judged symmetry. Here the task is different. Given the recorded signals after a presentation, estimate the probability that the picture was intact. Use $`T=1`$ for both types of intact face and $`T=0`$ for a scrambled picture. This is classification after the picture, with no inference about identity, recognition, diagnosis or learning.

Use the first five identifiers, 01 through 05, in [OpenNeuro ds000117, version 2.0.0](https://github.com/OpenNeuroDatasets/ds000117/tree/74fb8db3352f0cf425f11ebeba6c7a2aa1974c0e). The release retained 16 of 19 people. This is a fixed small sample. The participants had separate visits for the two recording methods. The visits can use different photographs of the same people. Never pair trials across visits.

**First visit type.** Use simultaneous electroencephalography (EEG), the electrical recording, and magnetoencephalography (MEG), the magnetic recording. Fit on runs 1–4. Evaluate on runs 5–6. There are 2,947 training presentations and 1,478 later ones in all.

**Second visit type.** Use two regions of the same functional magnetic resonance imaging (fMRI) volume. Fit on runs 1–6. Evaluate on runs 7–9. Use the structural magnetic resonance imaging (MRI) scan in a separate check. Neither visit label specifies which visit came first.

For each person, recording method and time window compute one scalar per source and trial. Fit the median of each scalar on training presentations. Code the scalar as 1 only above its own median. Analyse all initial, immediate repeat and delayed repeat presentations together. Also repeat the entire fit and evaluation on initial presentations alone. Exclude button events. Never fit one person with data from another.

---

## Which sample starts a trial?

At 1,100 samples per second a one-sample timing error is about 0.91 milliseconds. The electrical and magnetic recordings have a digital channel called STI101. Index samples from zero in each file. Retain the low eight bits of the channel. The two permitted button flags have values 256 and 4,096. They can coincide with a stimulus. The codes in the order initial, immediate repeat and delayed repeat are 5, 6, 7 for familiar, 13, 14, 15 for unfamiliar and 17, 18, 19 for scrambled images.

**First failure.** In person 01, run 1, the first event record gives 26,627. Code 13 starts at 26,590. Their difference of 37 samples is about 33.64 milliseconds. This is close to the 34 millisecond delay in the paper. We required exactly 37 on every event. This tests the relation between the event table and the channel. It cannot establish optical onset.

**Second failure.** Counting every change to a nonzero code as a new onset failed on 12 of 30 runs. For example, in person 02, run 3, a value 5 occurred for one sample at index 490,011 between 13 and 0. Code 5 is itself legal. Dropping only unfamiliar codes would not help.

**Revised check.** Require zero on both sides of each pulse. Within it require a constant code for 825 to 1,210 samples. At either edge allow at most one other nonzero sample. Its set bits must be a strict subset of the sustained code. Use the first full code as the start for timing. Starts must differ by at least 2,750 samples. These limits are study choices after inspecting timing, with no guarantee about the instrument.

All 4,425 presentations matched in order with the 37-sample shift. Nine starts coincided with buttons. The check found seven leading and eight trailing exceptions. It cannot distinguish an extra one-sample message from a partial transition.

---

## How to measure a response

Each run had 70 good electrical channels in volts and 102 good magnetometer channels in tesla. Keep each modality separate. Match the names, units and status with the recording. Exclude the channels for eyes and heart, other sensor types and the digital channel. Use the released calibration. Apply no extra time filter or fitted correction.

Call the full-code onset $`g`$. Use offsets from $`g`$. The interval $`[a,b)`$ contains samples $`g+a`$ through $`g+b-1`$. For a channel $`j`$ take the mean of its 88 values on $`[181,269)`$ minus the mean of its 110 values on $`[-110,0)`$. Write this difference as $`d_j`$. Relative to the **event table**, subtract 37 from both endpoints of both windows. The first window becomes $`[144,232)`$, about 131 to 211 milliseconds after the listed event. Do not shift it again.

Let $`m`$ be the channel count for one modality. Compute

```math
\bar d=\frac1m\sum_{j=1}^m d_j,\qquad
v=\sqrt{\frac1m\sum_{j=1}^m(d_j-\bar d)^2}.
```

This measures variation across channels in their changes. Adding the same change to all channels leaves $`v`$ unchanged. It retains the original units. The first bit $`X`$ comes from the electrical $`v`$ and the second $`Y`$ from the magnetic $`v`$. The signals can include movement, eye activity and other sources. The statistic does not identify a brain region or a particular waveform.

**Earlier comparison.** Use $`[-220,-132)`$ minus $`[-330,-220)`$ with the same calculation and a fresh training median. **Timing comparison.** Repeat using the first nonzero sample in place of $`g`$. Only the seven leading exceptions can move a window. A change to a training value can also move the median for other trials. Refit each table before comparing labels.

---

## Two boxes in a functional MRI volume

For each run use the 208 stored volumes of the blood oxygen level dependent recording. The conversion already removed two volumes. Use stored indices from zero. The grid has $`64`$ by $`64`$ by $`33`$ voxels. Reorder the first axis to increase toward the right. The next axes increase toward the front of the head and upward. Keep the header orientation and tilt without interpolation. We do not register this grid to an anatomical template or correct movement.

For a zero-based index $`i`$ along an axis with $`m`$ entries, its centre fraction is $`(i+1/2)/m`$. Keep centre fractions in $`[0.10,0.35)`$ along the second axis and $`[0.25,0.75)`$ along the third. Along the first use $`[0.20,0.50)`$ for box 1 and $`[0.50,0.80)`$ for box 2. Thus each box has $`19\cdot16\cdot17=5168`$ voxels. Take their mean recorded intensity in scanner units.

In the original stored array the first-axis index ranges are $`[32,51)`$ for box 1 and $`[13,32)`$ for box 2. Reverse each range to compare with the reoriented readings. Use $`[6,22)`$ and $`[8,25)`$ on the remaining axes. Both calculations give the same voxels and means.

**Same indices need not mean the same anatomy.** The header gives 3 millimetres on both in-plane axes. The spacing on the third axis is 3.75 millimetres for 01 and 05 and approximately 3.90 for 02, 03 and 04. Neither an equal voxel count nor the header direction ensures equal physical coverage or the presence of brain tissue in every voxel. Responses in these boxes do not locate the source of a signal.

---

## Which four MRI volumes enter the comparison?

Let $`a`$ be a listed onset in seconds from the start of the stored series. Volumes start two seconds apart. Write $`s=a/2`$ and let $`k=\lfloor s\rfloor`$. Use exact decimal times. For each box use the following differences of mean intensities.

- For the response subtract volume $`k`$ from the volume starting nearest to $`a+6`$ seconds. The latter index is $`\lceil s+5/2\rceil`$, where the ceiling is the smallest integer at least its argument. This rounds $`s+3`$ to the nearest integer with ties to the earlier index.
- For the earlier comparison subtract volume $`k-4`$ from volume $`k-1`$. This uses the last complete two-second interval by onset. A volume that has started can still be in progress.

Require all four indices to be in the same run and between 0 and 207 inclusive. For $`a=7`$ seconds, $`k=3`$. The nearest starts to 13 seconds are 12 and 14. Select index 6. The earlier indices are 2 and $`-1`$, so exclude that presentation from both comparisons.

Of 4,204 presentations in 45 runs, 135 fell outside this common range. They comprised 49 familiar, 46 unfamiliar and 40 scrambled pictures. This left 2,713 training and 1,356 later presentations. Use the bit from box 1 first and box 2 second.

**Dependence matters.** The 4,069 presentations used $`4\cdot4069=16276`$ volume references but only 7,747 different run and volume combinations. Slices started at different times up to about 1.95 seconds after a volume started. The onset volume can contain post-onset samples. Responses to neighbouring pictures can overlap. A six-second offset cannot isolate the effect of one stimulus.

---

## The result for each person

![The two gains in each panel compare log losses on the same later presentations. The pair must have both gains positive to beat the two single forecasts. Shared is the signed categorical average from matching either input on the evaluation data.](../assets/figures/face-forecast.png)

[![Zoom in](../assets/zoom.svg)](https://raw.githubusercontent.com/sepahead/pid-rs/main/assets/figures/face-forecast.png) The two gains in each panel compare log losses on the same later presentations. The pair must have both gains positive to beat the two single forecasts. Shared is the signed categorical average from matching either input on the evaluation data. [Original figure](../audit/research/recorded-imaging/figures/face-forecast.svg)

The pair beat EEG alone for 01, 04 and 05. It beat MEG alone for 02, 03 and 04. These lists share **only 04**. Counting three wins in each column does not imply three wins over both. With the MRI boxes the one win in each column occurred for a different person.

Signed shared information and both conditional mutual informations were positive on all ten evaluation tables. Still, the pair lost to both single forecasts in three MRI comparisons. Direct scores already establish this. The additional information calculation identifies exactly which comparison the positive number does support.

---

## One person and two decisions

For person 04 in the electrical and magnetic visit, the counts were as follows.

| Sample and target | 00 | 01 | 10 | 11 |
|:------------------|---:|---:|---:|---:|
| Training scrambled | 72 | 34 | 59 | 32 |
| Training intact | 72 | 117 | 92 | 111 |
| Later scrambled | 37 | 25 | 27 | 11 |
| Later intact | 35 | 65 | 42 | 53 |

The pair forecasts are $`73/146=1/2`$, $`118/153`$, $`93/153=31/51`$ and $`112/145`$. For example, the probability of the 72 observed outcomes at 00 has product $`(1/2)^{72}`$. Multiply by $`(35/153)^{25}(118/153)^{65}`$ for 01, $`(20/51)^{27}(31/51)^{42}`$ for 10 and $`(33/145)^{11}(112/145)^{53}`$ for 11. Take minus the natural logarithm and divide by 295. This gives 0.609561 nats per presentation.

**The decision at equality matters.** If the tie gives zero, the pair gives 63 false alarms and 35 misses. Always calling intact gives 100 false alarms and no misses. The saving is only two mistakes. Calling the tie intact removes it.

**The order matters too.** At 00 the either probability is $`(72+117+92+1)/(144+151+151+2)=141/224`$. At 10 it is $`(72+92+111+1)/(144+151+143+2)=69/110`$. The first is higher, but its desired action is zero and the second requires one. No increasing threshold works for this tie rule. The other reports, $`301/440`$ and $`107/149`$, differ from these and each other. A lookup can recover the pair. This ordering effect was invisible in the mean losses.

---

## Which comparison actually needed a new result?

**Test the forecast first.** No new decomposition is required to count prediction errors or compare mean log losses. Both the exact pair and the either rule use two readings. The former uses the exact input combination. The latter uses the union of the two match events defined by Makkeh, Gutknecht and Wibral. In both rules the project adds one training count for each target value. Count a win only when the mean log loss on the same later presentations is strictly smaller. Use all eligible pictures and the response window.

| Rule and comparator | EEG and MEG | Functional MRI |
|:--------------------|:------------|:---------------|
| Exact pair beats both separate readings | 04 | None |
| Either beats both separate readings | 02, 03 | 02, 03, 05 |
| Either beats exact pair | 02, 03 | All five |
| Either beats all five alternatives | 02, 03 | 02, 05 |

The entries identify people. The five alternatives are the fitted rate, the two separate readings, the exact pair and the fitted bit. In functional MRI the either rule has the lowest mean loss, by about 0.000048 nats relative to the better single reading. It does not save a single decision error. In EEG and MEG the pair has lower mean loss than the either rule. These results concern six fitted forecasts in five people. They establish no advantage for every use of both measurements.

**What did pid-rs add?** G13 gives a counterexample to inferring the cost of storage from local information values when the target name is absent. It does not predict the result on these records. Here we retain the names. The project tests the actual groups of inputs formed by the codes. A direct count suffices. This test can show a loss that vanishes when only the fitted actions are compared.

---

## How much did the merged code lose?

Use functional MRI for person 04. Each column gives the two input bits. The [counts](../audit/research/recorded-imaging/face-task/counts.json) use the identifier `f4ra`.

| Sample and target | 00 | 01 | 10 | 11 |
|:------------------|---:|---:|---:|---:|
| Training scrambled | 84 | 8 | 8 | 78 |
| Training intact | 170 | 11 | 11 | 175 |
| Later scrambled | 49 | 2 | 4 | 35 |
| Later intact | 84 | 7 | 6 | 83 |

The two middle columns both give the fitted pair probability $`(11+1)/(8+11+2)=4/7`$. Matching either reading omits only the opposite input. Both reports therefore give $`(170+11+175+1)/(254+19+253+2)=119/176`$. The outer reports $`193/294`$ and $`198/293`$ are distinct. A lookup can give the fitted pair probability at all four inputs.

The later middle rates are $`7/9`$ and $`6/10`$. The best merged rate is $`13/19`$. Define $`h(s,t)=(s+t)\ln(s+t)-s\ln s-t\ln t`$ for positive counts $`s`$ of scrambled and $`t`$ of intact pictures. This is the total log loss after fitting the rate $`t/(s+t)`$ on those counts. The two outer columns are unchanged. The increase per presentation over the 270 later rows is

```math
\frac{h(6,13)-h(2,7)-h(4,6)}{270}\ \approx\ 0.001304\ \text{nats}.
```

The fitted decision remains the same. The best forecasts based on the later counts differ. The last calculation uses the later rows both to fit and to score the rates. It measures the empirical distinction lost in merging these two columns. It cannot estimate a gain on a new visit.

---

## What did the average hide?

Give each person weight $`1/5`$ in the losses. The columns count errors over presentations, with equality assigned to zero. The fitted bit uses the eight training choices described earlier.

| Forecast | EEG and MEG loss | False, missed | MRI loss | False, missed |
|:---------|-----------------:|--------------:|---------:|--------------:|
| Fitted rate | 0.635747 | 491, 0 | 0.637685 | 454, 0 |
| First only | 0.635123 | 491, 0 | 0.637780 | 454, 0 |
| Second only | 0.622270 | 491, 0 | 0.637411 | 454, 0 |
| Pair | 0.621546 | 421, 68 | 0.639817 | 454, 0 |
| Either | 0.624495 | 491, 0 | 0.637363 | 454, 0 |
| Fitted bit | 0.623917 | 458, 33 | 0.639954 | 454, 0 |

All losses are in nats per presentation. A false alarm calls a scrambled picture intact. A miss calls an intact picture scrambled. Always calling scrambled misses 987 and 902 intact pictures in the two visits. The errors of always calling intact equal those of the rate forecast. Calling the 72 pair ties intact in the first visit gives 458 false alarms and 33 misses. There were no pair ties in the second.

---

## What changes with time or repeated pictures?

Refit every model with the same inclusion rule as its evaluation. The entries below are mean log losses in nats per presentation. Initial means the first presentation of a picture. Earlier means the earlier windows of the same trials. The final column counts people with strictly lower pair loss than **both** single losses.

| Visit and choice | First | Second | Pair | Either | Both |
|:-----------------|------:|-------:|-----:|-------:|-----:|
| EEG and MEG, all | 0.63512 | 0.62227 | 0.62155 | 0.62449 | 1 |
| Initial only | 0.63456 | 0.61949 | 0.61672 | 0.62250 | 3 |
| Earlier, all | 0.63560 | 0.63641 | 0.63712 | 0.63557 | 0 |
| Earlier, initial | 0.63808 | 0.63794 | 0.64043 | 0.63733 | 1 |
| MRI, all | 0.63778 | 0.63741 | 0.63982 | 0.63736 | 0 |
| Initial only | 0.63867 | 0.63670 | 0.64052 | 0.63745 | 0 |
| Earlier, all | 0.63905 | 0.63981 | 0.64310 | 0.63887 | 1 |
| Earlier, initial | 0.64006 | 0.64018 | 0.64918 | 0.63939 | 1 |

In the last row, the average pair loss exceeds both single losses. Yet for person 02 the pair loss is 0.630433, below 0.630933 and 0.634279 for the single readings. Compare forecasts within each person before counting wins. [Counts and exact check](../audit/research/recorded-imaging/REVIEW.md)

Initial-only counts for training and evaluation were 1,500 and 750 for EEG and MEG, and 1,374 and 689 for MRI. No stimulus file name crossed a training boundary within a person and visit. The later samples nevertheless contained 728 and 650 presentations beyond the first occurrence of a file there. Different photographs can also show the same person.

**Timing check.** With the first nonzero sample, the all-picture EEG and MEG mean pair loss became 0.62171. For EEG and MEG, the earlier, initial-only win count changed from one to two. The response win counts did not change. The earlier comparisons warn against attributing every difference to the picture.

---

## Which magnetic resonance sequences did we use?

[Wakeman and Henson, MRI acquisition](https://doi.org/10.1038/sdata.2015.1) report a field of three tesla. The [metadata](../audit/research/recorded-imaging/face-task/INPUTS.sha256) for all 45 functional runs and five structural images agree.

- The functional acquisition used echo-planar imaging. A volume started every two seconds. The echo time was 30 milliseconds. The flip angle was 78 degrees. The two boxes measure signal changes within that same acquisition.
- The structural image used magnetization-prepared rapid gradient echo (MPRAGE). The repetition time was 2.25 seconds, the echo time 2.98 milliseconds and the inversion time 0.9 seconds. We used the image dimensions as a constant for each person.
- The original study also acquired multi-echo images. We used none of those echoes to estimate a tissue parameter.

A weighted image shows contrast that depends on both tissue and sequence settings. A quantitative map assigns estimates of a specified physical quantity to spatial locations. One example is the longitudinal relaxation time, written $`T_1`$. See the [quantitative magnetic resonance recommendations](https://doi.org/10.1002/mrm.29084). The face study compares predictors on three-tesla measurements. It gives no comparison of pulse sequences, fitted relaxation times or field strengths.

**Why the constant matters.** A constant can supply no extra information about the varying pictures within a person. Yet pooling either match with a constant reading admits every training row. This is a direct consequence of the published event definition. The project used the constant as a check of the code. No new mathematical result is necessary for that check.

---

## What a structural scan can add here

The structural scan for each person was a T1-weighted image with a $`192`$ by $`256`$ by $`256`$ grid and one millimetre spacing on each axis. T1 refers to longitudinal magnetic relaxation. We used the **voxel count** as a deliberate constant control. This equals 12,582,912 on every trial. This experiment used no anatomical classifier.

More generally, hold one person fixed. Let $`X`$ be one of the recorded binary features. Suppose a second input $`Y`$ has the same value on all trials. Every query at that value matches the second input in every row. Then matching both returns exactly the rows of $`X`$. Matching either returns all rows. These set identities hold both before and after the fitting operation that adds one count per target.

Consequently, the pair and first feature agree on their fitted forecasts, losses and actions. On either empirical table, $`I_{XY}=I_X`$ and $`R=I_Y=0`$. Hence $`U_X=I_X`$, $`U_Y=0`$ and $`S=0`$. We checked each original feature in turn against the constant in the primary comparisons. There were no changed pair predictions.

This calculation does not test the value of anatomy between people, anatomical registration, or an interaction between anatomy and another measurement across people. Measuring that would require variation in a specified anatomical feature and a design that keeps evaluation people out of preprocessing, selection and training.

**Practical conclusion.** Check which readings can vary for the person, event or time point of interest. Check a forecast with new rows before using it. If the receiver needs one action, compare a direct bit. If the receiver will apply other costs, check which probabilities or inputs the code preserves. A shared information value alone settles none of these design choices.

---

## How were signs, comparisons and thresholds checked?

**Exact counts.** Each empirical information term in these two studies is a mean of logarithms of positive fractions on occupied cells. Counts, action errors and squared losses need different calculations. Write $`c_j`$ for a positive cell count and $`r_j`$ for its ratio. The mean is $`\ln(\prod_j r_j^{c_j})/\sum_j c_j`$. Its sign comes from comparing the product with one. To subtract means on the same table divide their products. To compare fitted forecasts use the product $`Q`$ defined earlier. None of these tests needs rounded logarithms.

**Recorded signals.** Check the release files first. The fish values are binary32 numbers. Multiplication by $`2^{149}`$ makes each finite value an integer. Sum 64 integers before forming a group mean. A second calculation uses exact fractions for the same stored values. For the MRI boxes subtract sums of 16-bit integers and divide by 5,168. This gives exact comparisons in stored units.

For EEG and MEG use the calibrated binary64 samples. On the observed windows each sample multiplied by $`2^{256}`$ is a finite integer. The lengths 88 and 110 both divide 440. Use denominator $`440\cdot2^{256}`$ for each difference of means. Compute $`v^2=\sum_j d_j^2/m-\bar d^2`$ exactly. A second calculation checks the square root in floating-point arithmetic.

If $`a,b`$ are the squares of the two middle training values, compare a nonnegative test value $`v`$ with $`(\sqrt a+\sqrt b)/2`$. For an odd sample use $`b=a`$. Squaring both nonnegative sides reduces the comparison to $`w=4v^2-a-b`$ against $`2\sqrt{ab}`$. A negative $`w`$ is below. Otherwise compare $`w^2`$ with $`4ab`$. Equality stays in the lower bin. This avoids replacing a median of roots by the root of their mean.

All these checks concern stored or calibrated values. They give no guarantee about the original physical signals.

---

## Rust implementation and computational cost

These are offline [project studies](../audit/research/recorded-imaging/README.md). [The Rust reader](../audit/research/recorded-imaging/read.rs) calls `discrete_sxpid2` with the default features of `pid_core`. Its public module is `stable::categorical`. Each table becomes three integer columns of shape $`n`$ by one with binary entries. The study caps $`n`$ at 5,000. The observed joint support contains at most eight triples. No new public estimator, imaging interface or trained model is part of the library.

Reading and sorting expanded rows costs order $`n\log(n+1)`$ comparisons and linear storage. Scanning matching events on $`s`$ occupied triples costs order $`s^2`$ here. The [comparison program](../audit/research/recorded-imaging/compare.py) fits four queries by adding counts over at most eight cells. It compares all eight one-bit partitions and eight precisions including the exact report. The integers in the exact probability products grow with $`n`$. An expanded-row [second calculation](../audit/research/recorded-imaging/direct.py) uses the same counts, different selection code and checks the group totals.

The fish comparison covers 128 tables with 897 occupied cells. The human comparison covers 180 tables with 1,199 occupied cells. These include training and evaluation, timing checks and the structural controls. Compare all local and mean informative, misinformative and signed atoms with the Rust outputs to an absolute tolerance of $`10^{-11}`$ nats. Compare all three mutual informations at the mean. Decimal summaries use 60 digits of working precision. No uniform error bound follows.

Reading the raw data dominates storage. The fish reader uses 16 blocks of 512 by 512 values. The human analysis processes runs separately. It holds the selected channels or the volume series for one run and computes responses over the specified windows. There is no resampling, search across cutoffs, online latency test or timing claim. Stop on missing files, inconsistent clocks, incomplete tables, command failure or a comparison outside tolerance. [Study record and limitations](../audit/research/recorded-imaging/REVIEW.md)

---

[Previous · Zebrafish signals and stored forecasts](fish.md) · [Guide](../MATHEMATICAL_RESULTS_GUIDE_CURRENT.md) · [PDF pp. 132–146](../output/pdf/mathematical-results-guide-current.pdf) · [Next · Can one brain image supply the labels of another?](scans.md)
