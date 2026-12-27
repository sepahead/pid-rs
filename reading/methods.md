[Previous · Neurons, robot records and numerical checks](records.md) · [Guide](../MATHEMATICAL_RESULTS_GUIDE_CURRENT.md) · [PDF pp. 19–30](../output/pdf/mathematical-results-guide-current.pdf) · [Next · From three inputs to 108 values](counts.md)

# Definitions, earlier work and project additions

Separate categorical matching from continuous estimation, sampling assumptions and numerical error.

[Definitions and a worked example](start.md)

---

## Published methods and the results established in pid-rs

**Earlier results, reviewed 27 December 2026.** These conclusions depend on the probability law specified in each case. Makkeh, Gutknecht and Wibral (MGW) defined the finite categorical shared-exclusions measure. An informative value measures how surprising a source match is. Its misinformative counterpart uses the probability of that match given the target. Their difference is signed. A **cumulative value** includes all contributions at and below a node. Its **atom** is what remains after subtracting the atoms strictly below it. Averaging weights each supported complete row by its probability. A supported row has positive joint probability. [MGW, version 5](https://arxiv.org/abs/2002.03356v5)

### Continuity when a category appears or disappears

MGW supplied the source events, the ordered nodes and the signs of the two component atoms. The pid-rs proof compares any two laws on one fixed finite alphabet, even when a cell has positive mass in only one law. It bounds changes in every averaged cumulative and atom, for all three components.

The proof separates probability that appears or disappears from changes on the shared support. At small total variation distance $`d`$, half the sum of absolute cell-probability differences, the worst change can have order $`d\ln(1/d)`$. A constructed signed atom attains leading coefficient two. The bound concerns averages. A local logarithm can diverge at a disappearing state. Selected supporting inequalities have Lean proofs. The complete bound is a written derivation. [Assumptions, proof and sharp examples](../SUPPORT_CHANGE_TOLERANT_AVERAGED_SXPID_CONTINUITY.md)

### Exact signs from a supplied two-source count table

MGW supplied the information coordinates. Logarithm rules turn products into sums, and the finite lattice gives integer coefficients. The project connects an actual two-source count function to all 24 averaged coordinates. They cover four nodes, two kinds of value and three components.

For total count $`N>0`$, each value is $`\ln(Q)/N`$ for a specified positive rational $`Q`$. Comparing $`Q`$ with one decides the sign, including exact cancellation. A Lean proof starts with supplied counts. A finite enumeration found 16 nontrivial exact zeros among 308,856 tested coordinates with at most eight rows on a binary alphabet. Reading raw bytes, Rust rounding and population inference need separate evidence. [Count-to-atom proof](../audit/formal/TWO_SOURCE_SXPID_COUNT_ATOM_BRIDGE.md) · [Exact-product search](../audit/formal/EXACT_LOG_PRODUCT_SXPID2_ASSURANCE.md)

---

### Approaching an atom with a finite row experiment

MGW defined the population atom. The project designed a statistic that takes one fresh categorical reference row followed by $`h`$ independent rows from the same law. Each complete row contains every source and the target. Its increments use source matches, target matches and their arrival ranks. The **prefix** consists of the rows seen so far. For a fixed node on a finite alphabet, the statistic's expectation approaches the signed atom as $`h`$ grows. For example, let $`q_z`$ be the probability that a new row matches the source event and target of a supported reference $`z`$. If all $`q_z`$ have a justified lower bound $`0<\eta\le1`$, the error in the mean is at most $`(1-\eta)^{h+1}/[(h+1)\eta]`$. Observed frequencies alone do not establish that floor.

The derivative of the finite expectation uses the classical probability-score rule and includes the score of the reference row as well as the comparison rows. Here a row's score is its probability derivative divided by its probability. The derivative assumptions include locally fixed positive support. Three local Lean targets address the mean, five the finite-horizon error and eleven the derivative study. A short-prefix mean can have the wrong sign. These bounds give neither the sampling error of an observed block nor the performance of a learner. [Mean experiment](../audit/formal/lean-prefix-mgw-mean/EXPOSITION.current.md) · [Finite-horizon bounds](../audit/formal/lean-prefix-mgw-bias/EXPOSITION.md) · [Derivative and sources](../audit/research/finite-prefix-mgw-gradient/EXPOSITION.md)

### Equal synergy and unequal gains in prediction

MGW defined the signed synergy atom. Shannon conditional mutual information (CMI) measures the information about a target added by a second observation given the first. For an ideal probability forecast, it equals the reduction in expected logarithmic loss, the negative log probability assigned to the label that occurs. The project compares the two quantities in one law. Let $`A,B,U`$ be independent fair bits, take the target $`(A,B)`$ and keep $`A`$ as the first source. Adding either $`U`$ or $`B`$ gives signed MGW synergy $`\ln(4/3)`$ nats. The respective CMIs are zero and $`\ln 2`$.

For a target that includes a copy of source one, the project derives the local synergy from the source law alone. If $`a`$ and $`c`$ are the two observed marginal probabilities and $`j>0`$ is their joint probability, it equals $`\ln(ac/[j(a+c-j)])`$. The fixed-world and target-copy packages have 21 and 11 local formal targets. On a later office recording, adding carbon dioxide to a fitted light predictor worsened mean log loss from 0.047443 to 0.050762 nats. That recording illustrates the need to evaluate the actual predictor. [Matched finite laws](../audit/evidence/mgw-fixed-world-added-information-2026-09-09.md) · [Target-copy identity](../audit/evidence/finite-target-copy-mgw-synergy.md) · [Office comparison](../audit/evidence/real-occupancy-sensors-example-2026-09-08.md)

---

### How recoding sources redistributes signed atoms

MGW supplies the atoms. Meilă's **variation of information** is the sum of the two conditional entropies of one labeling given the other. The project couples two equally indexed finite source tuples and their common target in one joint law. It bounds the sum of absolute changes in signed averaged atoms by a weighted sum of these entropy distances over source subsets. With three sources the weights are 22 for each singleton or pair and one for the full triple. Matching only the two source histograms does not supply the required coupling with the target.

For a direct check, let $`L`$ be the old joint mutual information minus the new one. Let $`R`$ be the total magnitude of the negative old-minus-new atom differences. The sum of absolute changes is $`L+2R`$, so a small change in total information can accompany redistribution. A separate lower bound uses the seven changes in subset mutual information. Its proof includes 48 exact dual certificates showing the bound obtainable from these linear data. The 30 archived numerical maxima still lack individual exact certificates. A bound on redistribution does not measure forecasting performance. [Meilă's distance](https://doi.org/10.1145/1102351.1102424) · [Project bounds and exact certificates](../audit/research/source-coupling-compression/EXPOSITION.md)

### From dependent observations to a bound on averaged atoms

Janson's concentration proof supplies a factor determined by the sizes of groups of independent observations. The project applies it first to frequencies of complete categorical rows and then to the MGW continuity bounds. Fix the groups before observing outcomes. Every row must have the same joint law, and complete rows within each group must be mutually independent. Dependence across groups is allowed. If group $`a`$ has $`n_a`$ rows, set $`V=(\sum_a\sqrt{n_a})^2`$. For $`n`$ rows, an alphabet of $`K\ge2`$ cells and a positive threshold $`e`$, the probability that the sum of absolute cell-frequency errors reaches $`e`$ is at most

```math
\min\{1,(2^K-2)\exp[-n^2e^2/(2V)]\}.
```

Ten independent fair bits give eight overlapping windows of length three. Starting the windows in three residue classes gives independent rows within groups of sizes 3, 3 and 2. Exact enumeration covers all 1,024 bit strings. A serial sensor recording needs its own justification for such a grouping. The finite-alphabet bound can exceed one before applying the trivial probability cap. [Janson's concentration result](https://doi.org/10.1002/rsa.20008) · [Project transfer and window calculation](../DEPENDENCY_COLORED_SXPID_CONCENTRATION.md)

---

### Five positions account for a third categorical source

MGW provided the lattice inversion and proved that informative and misinformative atoms are separately nonnegative. The project identifies the five positions in the full 18-node lattice outside the lower set of the first-pair node. Four use a single source group. The possibilities are $`\{3\}`$, $`\{1,3\}`$, $`\{2,3\}`$ or $`\{1,2,3\}`$. The fifth accepts a match on either $`\{1,3\}`$ or $`\{2,3\}`$. Subtracting the first-pair cumulative from the full cumulative cancels the other thirteen positions. Let $`A=H(S_3\mid S_1,S_2)`$ be the remaining uncertainty in source three after observing the first pair, and let $`B=H(S_3\mid S_1,S_2,T)`$ also condition on the target. The informative and misinformative averages on those five positions sum to $`A`$ and $`B`$.

Their signed sum is $`A-B`$, the added CMI. The sum of absolute averaged signed values lies between $`A-B`$ and $`A+B`$. If the first pair determines source three on positive support, all five local component pairs vanish. Zero added CMI alone does not give that conclusion. The project proof is an exact finite argument about one law. [Five positions, proof and counterexample](../output/RESEARCH_NOTES_2026_10_10.md)

### A continuous angular reference with a relative error bound

Ehrlich and coauthors defined continuous shared exclusions from sums of densities. The project chose a four-angle population law and bounded its averaged three-source top atom. In radians, let $`L=2\pi`$ and use product Lebesgue measure. For angles $`s_1,s_2,s_3,t`$ on the circle, the joint density is

```math
p(s_1,s_2,s_3,t)=L^{-4}[1+a\cos(t-s_1)+b\cos(t-s_1-s_2-s_3)].
```

For real $`a,b`$ with $`r=|a|+|b|<1`$ it is positive and normalized. The sources are independent and uniform, and the target is uniform. When source two is integrated out, the joint density of the retained sources and target keeps the first cosine. At $`b=0`$ and $`a\ne0`$ the extra sources give zero conditional information beyond source one, although the top atom is positive. The project proves that the top atom is at least $`a^2/8+b^2/4`$. For $`0<r\le1/2`$, eight even moments of the joint term give relative truncation error at most $`1/1{,}253{,}376`$. At the origin the absolute truncation error is zero and relative error is undefined. The hand derivation and exact rational checks concern this law, scale and reference measure. Parameter fits, estimator error and a general continuous implementation require other evidence. [Ehrlich et al., version 3](https://arxiv.org/abs/2311.06373v3) · [Derivation and rational checks](../audit/archive/angular-relative-bound-20261005/ARCHIVE.md)

The project also asks how large the radius can be when only **four even moments** are used. Let $`J`$ be the mutual information between all sources and the target. Seven proper nodes enter the top-atom formula. Each has only pair branches. If a fraction $`w`$ of its branches contain source one, write $`R(w)`$ for its averaged value. The top atom is $`J-R(1)-R(2/3)+2R(1/2)`$. The approximation keeps these three proper terms exact and replaces only $`J`$.

For every direction through $`r=583/2048`$, with $`r>0`$, the four-moment error is below one part per million. The point $`a=1197/4096`$, $`b=0`$ exceeds it. An exact scan of 2,048 radii gave these two bounds, separated by $`31/4096`$. [First four-moment study](../audit/research/angular-four-moment-radius/EXPOSITION.md) · [Report PDF](../output/pdf/angular-four-moment-radius.pdf) · [Exact certificate](../audit/research/angular-four-moment-radius/certificate.json)

Let $`M`$ be a positive integer. Keep the first $`M`$ even moments of the joint term. The proof shows that only the two first-harmonic directions $`(a,b)=(r,0),(-r,0)`$ give the largest relative error at each $`0<r<1`$. This largest error increases strictly with radius. With four moments it reaches one part per million at one radius, about 0.29203860877613. Below it every direction passes the strict test. At the threshold only the two first-harmonic directions reach equality. Above it those two directions fail. The population proof uses exact proper terms and no sampled angles. [Extremum proof](../audit/research/angular-truncation-extremum/EXPOSITION.md) · [Report PDF](../output/pdf/angular-truncation-extremum.pdf) · [Root certificate](../audit/research/angular-truncation-extremum/certificate.json)

---

### How many terms suffice when the density can reach zero?

In the four-angle law above, the radius is $`r=|a|+|b|`$. At $`r=1`$ the density can reach zero. A zero requires each cosine to equal $`-1`$ for a positive coefficient and $`+1`$ for a negative coefficient. A uniform phase reaches each specified extreme with probability zero. The population average weights a logarithm by its density. For a density factor $`z`$ between zero and two, $`z\log z`$ tends to zero as $`z`$ decreases to zero. The proper terms also have integrable weighted logarithms. The proof therefore gives the averaged top atom on the whole boundary. Its value at the origin is zero, where a relative error has no denominator.

For $`0<r\le1`$, only $`(a,b)=(\pm r,0)`$ give the largest relative error at fixed $`r`$. That error increases with $`r`$. Thus testing the first axis at $`r=1`$ decides whether a chosen number of moments is enough at every radius and direction. Let $`H`$ be its exact top atom there and $`T_M`$ the omitted joint tail in nats after $`M`$ even moments. The signed excess $`T_M-10^{-6}H`$ is negative exactly when the strict test passes. At $`M=7{,}277`$ it is strictly positive. At $`M=7{,}278`$ it is strictly negative. All tails decrease with $`M`$. Hence **7,278 is the least order** that gives relative truncation error below one part per million throughout the nonzero diamond. This result assumes exact proper terms. It gives a mathematical reference for an implementation. Sampling error and rounding need separate bounds. [Unit-amplitude proof](../audit/research/angular-unit-boundary/EXPOSITION.md) · [Numerical certificate](../audit/research/angular-unit-boundary/certificate.json) · [Illustrated report](../output/pdf/angular-unit-boundary.pdf)

Four moments also give a useful pair of test inputs. At $`(0.30,0)`$ the error exceeds one part per million. At $`(0,0.30)`$ it falls below that limit. The earlier sufficient bound showed that from $`0.39`$ through $`1`$ all directions fail. The next page gives the smaller threshold where this failure first holds in all directions. These cases concern known population laws in a common radian scale. [Recompute both directions](../audit/research/angular-unit-boundary/replay.py)

---

### Where four even moments pass and fail

Keep all three proper-source integrals exact in the four-angle law. For amplitudes $`a,b`$ put $`r=|a|+|b|`$. A direction fixes $`|a|/r`$ for $`r>0`$. The test is strict. The omitted joint tail divided by the exact top atom must be below one part per million. For every positive finite number of even moments this error increases on each fixed direction. The minimum over all directions increases as well. The proof bounds the radial growth of the positive atom and compares it with the growth of the omitted tail.

![Two angular thresholds and the three strict decisions](../assets/figures/angular-ray-thresholds.png)

[![Zoom in](../assets/zoom.svg)](https://raw.githubusercontent.com/sepahead/pid-rs/main/assets/figures/angular-ray-thresholds.png) Two angular thresholds and the three strict decisions [Original figure](../audit/research/angular-ray-monotonicity/figures/angular-ray-thresholds.svg)

The first threshold lies between $`0.292038608776134`$ and $`0.292038608776135`$. Up to this threshold, excluding both zero and the threshold, every direction passes. From the first threshold up to the second threshold, including the first and excluding the second, some directions pass and some fail. The second threshold lies between $`0.340315168725`$ and $`0.340315168726`$. From the second threshold through one, all directions fail. At zero the relative error is undefined. Above one the proposed density can be negative. Exact rational interval calculations and a separate polynomial root count certify the second bracket. Thus a simulated system at radius 0.33 can change the decision by changing the two amplitudes. At 0.35 no direction meets the tolerance. [Derivation and three exact checks](../audit/research/angular-ray-monotonicity/EXPOSITION.md) · [Nine-page report](../output/pdf/angular-ray-monotonicity.pdf)

A separate numerical check selected integer amplitude indices before converting their values to the 64-bit floating-point format. It covered 2,244 pairs for an atom lower bound and 1,860 for an eight-moment remainder bound. The earlier floating-point filter omitted eight pairs on the boundary of radius 0.90. The finite sums do not certify quadrature accuracy between tested points. [Selection rule, signed margins and worked inputs](../audit/research/angular-quadrature-grid/EXPOSITION.md) · [Grid figure and report](../output/pdf/angular-quadrature-grid.pdf)

---

### Plug-in convergence for categorical data and a frozen transform

A **plug-in estimate** replaces a probability in the formula by its empirical frequency. MGW supplied one categorical decomposition and Williams and Beer defined the distinct minimum-information decomposition. Classical large-sample laws supply frequency convergence for independent identically distributed rows or for strictly stationary ergodic rows. The project establishes a common finite-alphabet contract. If every approximating law stays within the population support and its cell probabilities converge, the supported pointwise coordinates and their averages converge simultaneously. Eventually every positive population cell appears.

For a fitted quantizer, condition on training and keep the map fixed during evaluation. The target is the resulting categorical law. Repeating one random fair bit indefinitely gives a stationary process whose empirical table is always a point mass. This limit result does not supply finite-sample interval coverage. [Williams and Beer, version 1](https://arxiv.org/abs/1004.2515v1) · [Project convergence theorem and frozen-map premises](../FINITE_ALPHABET_PLUGIN_CONVERGENCE.md)

### A report that keeps one true sensor reading

MGW described the event that at least one source statement is true. It identifies the set of states compatible with such a report. A forecast also needs a rule for how the report arose. In the project's exact binary game the target equals source one and a report preserves at least one true field. Each of the two matching source pairs has probability $`9/20`$ and each differing pair $`1/20`$. The fair constant forecast minimizes the worst permitted expected log loss, attaining $`\ln 2`$ nats. The forecast conditioned on the compatible set has worst-case loss $`0.9\ln(19/9)+0.1\ln 11`$, which exceeds $`\ln 2`$. With a known channel uniform among each state's three allowed reports, the same conditional forecast instead minimizes ordinary expected loss.

A separate simulation injected faults into two office recordings. Given the number of fields selected, the forecast based on compatible states won 39 of 40 point comparisons against five baselines under random or stuck faults. Eight intervals from 720-row blocks included zero. Two fitted forecasts using the mechanism won 9 of 16 comparisons. The count added per label decided three reversals. The fallback for unsupported reports decided two. In all four worst-case conditions the constant prior had lower loss. These were injected faults on previously examined recordings. [Finite game and reporting channel](../output/RESEARCH_NOTES_2026_10_10.md) · [Office simulation, baselines and limits](../audit/research/fault-tolerant-shared-exclusions/EXPOSITION.md)

---

### Fixed occupancy forecasts on 9,752 later rows

**Decision.** Is the probability forecast better when the controller also receives carbon dioxide? For one row use the negative natural logarithm of the probability given to its recorded occupancy bit. This is log loss in nats. Compare the same rows. Define gain as mean loss with light alone minus mean loss with both readings. Positive gain favours the pair.

**Training.** The [UCI office recordings](https://doi.org/10.24432/C5X01N) have rows about one minute apart. The target is occupancy from photographs. Fit four equal-width bins to each sensor on 8,143 training rows. Number them 0 to 3. An interior edge goes into the higher bin. Values outside the training range go in the nearest end bin. This choice retains one light and three carbon dioxide readings above the training maxima in the later file.

For an input $`x`$ (one bin or a pair), let $`m`$ count its training rows and $`r`$ its occupied rows. Assign occupancy probability $`(r+1)/(m+2)`$. Give the complement to absence. Six of 16 pairs have $`m=0`$. Both evaluation files contain two of these unseen pairs, $`(2,1)`$ and $`(3,1)`$. For the two later rows with pair $`(2,1)`$, both occupied, the probabilities are $`1/3`$ with light alone and $`1/2`$ with both readings. They contribute $`(2/9752)\ln(3/2)`$ nats to mean gain.

**Why can the total gain be negative?** Let $`p`$ be the recorded proportion of the observed outcome among later rows with the same input. Let $`q`$ be the probability from training. Both are positive at each scored observation. Split its loss into $`-\ln q=-\ln p+\ln(p/q)`$. Average with equal row weights. The first term gives empirical conditional entropy. The second measures the discrepancy of the forecast from the later frequencies.

The extra sensor reduces empirical conditional entropy by 0.001558012 nats. That is its conditional mutual information given light. But the discrepancy grows from 0.014359564 to 0.019236545 nats. The gain from unrounded counts is **−0.003318968** nats per row to nine decimal places. The three previously rounded terms add to −0.003318969. All files were already examined. This comparison uses no independence assumption and no new test sample. [Fixed predictors and original counts](../audit/evidence/occupancy-fixed-predictor-loss-decomposition-2026-09-10.md) · [Interval from integer counts](../audit/evidence/occupancy-fixed-predictor-loss-decomposition-2026-09-10/rounding-by-count.json)

A separate calculation replaces every carbon dioxide label by one constant. The sum of the four absolute changes in the mean signed MGW contributions is 0.911417033 nats to nine decimal places. Using the rounded published contributions gives 0.911417034 nats. [Measured contributions](../audit/evidence/real-occupancy-sensors-example-2026-09-08.md)

---

### Force and torque signs in five recorded robot tasks

The donors call the five learning problems LP1 to LP5. The instrument measures force and torque along three axes. Here axial means along its $`z`$ axis. Each task maps 15 axial force and torque samples to two least-squares slope signs. The target is its recorded class. There are 463 task records and 251 distinct complete sensor traces. LP2 and LP3 reuse the same 47 transfer cases. Their empirical source pairs give the same informative MGW redundancy. The two targets give different signed redundancies. In LP4, torque adds 0.038614 nat given force. Force adds 0.017518 nat given torque. Collision is the most frequent class at each occupied sign pair. The class prior, force alone, torque alone and both signs each give 72 correct labels in 117 records. Both conditional gains are positive in all five tasks. The signed force-unique atom in LP4 and torque-unique atom in LP5 are negative. In LP5, two labels occur on identical measurements. Performance on new trials needs a separate test. [Original experiment, p. 386](https://doi.org/10.1007/978-1-4615-5725-8_23) · [Trace comparison](../audit/research/robot-wrist-slope-signs/trace-provenance.json) · [UCI dataset](https://doi.org/10.24432/C5M89N) · [Robot study](../audit/research/robot-wrist-slope-signs/EXPOSITION.md) · [Report PDF](../output/pdf/robot-wrist-slope-signs.pdf) · [Exact certificate](../audit/research/robot-wrist-slope-signs/certificate.json)

**One pair of source signs.** In the 47 transfer records, 24 have a negative force slope, 18 have a negative torque slope, and nine have both. Thus $`24+18-9=33`$ records match at least one negative sign. This pair contributes $`(9/47)\ln(47/33)`$ nats to the informative redundancy. All five occupied sign pairs together give 0.284314 nat in either task. Subtracting the mean misinformative part uses each task's target. The resulting signed redundancies are 0.063624 nat for robot behaviour in LP2 and 0.014394 nat for part position in LP3. [Source-marginal factorization](../SXPID3_SOURCE_MARGINAL_AND_BOUNDED_AUDIT.md)

**What repeat measurements permit.** Joining the LP2 and LP4 files in order reproduces 163 of the 164 LP5 traces. Position 37 differs in 24 of its 90 integers. Within LP5, one group of identical traces has two different labels. Even a rule that memorises every complete trace and chooses its most frequent class can give at most 163 correct labels on this table. An estimate for new physical trials needs a test set where records from a common trial stay together. [Donor task comparison and limits](../audit/research/robot-wrist-slope-signs/EXPOSITION.md)

**Computation.** The default categorical Rust routes evaluate empirical MGW for two to four sources with machine counts and binary64 logarithms. The exact-count proofs, prefix experiments and angular bound have their own inputs and evidence. The angular endpoint checks run offline with exact bounds. The public Rust API has no continuous three-source evaluator for it. These studies give no measured Rust speed or floating-point guarantee. [Rust APIs and cost](../RUST_IMPLEMENTATION_AND_COST.md)

Model assistance supported source comparison, drafting and checking. Cite Sepehr Mahmoudian (2026), *Mathematical results guide for December 2026*, with the exact repository commit or release. [Software citation](../CITATION.cff)

---

### Which neighbours enter a local information estimate?

Consider $`n`$ real sample rows and an integer rank $`1\le k<n`$. Measure all differences from one row, the anchor. The scalar mutual information estimator of Kraskov and coauthors uses the absolute source and target differences. The continuous shared-exclusions estimator of Ehrlich and coauthors uses the smaller of two absolute source differences and a separate target difference. Each construction uses the larger of its source and target distances to find the joint radius. Assume that the $`k`$th joint distance is positive and belongs to exactly one neighbour.

Write $`x`$ and $`y`$ for one plus the numbers of other rows with source or target distance strictly below the radius. In either construction the possible pairs are exactly the integers with $`k\le x,y\le n`$ and $`x+y\le n+k`$. Every admitted pair except $`(k,k)`$ occurs on an open set, which means it persists under sufficiently small changes to all coordinates. At the exceptional pair, two absolute coordinate differences are equal. For signed differences that are distinct up to sign, each such equality gives at most two proper hyperplanes. Their finite union has zero probability when all sample coordinates have a joint density. Independent rows from any common density give positive probability to each open pair.

![Ten possible count pairs and the source and target distances of four neighbours from one row](../assets/figures/counts-and-distances.png)

[![Zoom in](../assets/zoom.svg)](https://raw.githubusercontent.com/sepahead/pid-rs/main/assets/figures/counts-and-distances.png) Ten possible count pairs and the source and target distances of four neighbours from one row [Original figure](../audit/research/strict-neighbour-count-geometry/figures/counts-and-distances.svg)

For three rows at rank one, the smallest local contribution is $`-1/2`$ nat. Its smallest possible mean over all three anchors is $`-1/3`$ nat. For one fixed five-row two-source example the exact mean is $`1/4`$ nat. The Rust report gave 0.25000000000000017 nat. The five Lean declarations cover integer distance triples. The real-coordinate and sample-mean proofs are separate written arguments. A count test alone does not identify the two population functionals. [Construction, open sets, sample means and exact examples](../audit/research/strict-neighbour-count-geometry/README.md) · [Illustrated report](../output/pdf/strict-neighbour-count-geometry.pdf) · [Kraskov, Stögbauer and Grassberger estimator](https://doi.org/10.1103/PhysRevE.69.066138) · [Continuous shared exclusions](https://doi.org/10.1103/PhysRevE.110.014115)

---

### Which numerical result has a finite interpretation?

**Fitting a probability.** Binary logistic regression fits a probability to an outcome with two possible labels. When a feature separates the two labels, an unpenalized fit can keep increasing its coefficients. A small gradient alone can then give a misleading signal that the fit is complete. The unpenalized solver checks how its fitted scores order the two classes. Its stopping rule checks the largest change in fitted log odds. It also checks a gradient and curvature measure called the Newton decrement. In the test panel it returned errors for six separated or weakly separated designs. It also fitted three finite cases with a ridge penalty and a distant observation. The checks describe those designs. They give no general test for the existence of an unpenalized optimum. [Solver and regression tests](../crates/pid-core/src/logistic.rs) · [Method and limits](../METHODS.md)

**A score that grows with sample size.** The experimental neighbour-count heuristic uses target counts inside two source-dependent radii. With the neighbour rank fixed, its lowest possible score grows as half the natural logarithm of the number of observations, up to a bounded term. Independent sources and target can attain positive scores. On four specified observations at rank two, the lower and upper endpoints are about 1.262 and 1.679 nats. The exact count bounds and the floating-point tests concern this project-defined heuristic. [Derivation and Rust comparison](../audit/evidence/heuristic-sketch-sample-size.md)

**What the recorded configuration means.** The uncertainty experiment chooses circular blocks of observations from a random starting position and samples blocks without replacement. Its run log now records that procedure. A separate exact binary64 sum keeps 34 unsigned 64-bit words for each sign on supported 32- and 64-bit systems, or 68 words in total. The normalized invariant report uses it for both a sum and a quotient. [Experiment and run-log test](../crates/pid-core/src/bin/exp0.rs) · [Arithmetic and storage](../NUMERICAL_ASSURANCE.md)

**When different distances have a small spread.** Chebyshev distance is the largest absolute coordinate difference. Let $`p=1-2^{-53}`$, the binary64 value immediately below one. The points $`(0,0),(p,0),(0,1)`$ have pairwise distances $`p,1,1`$. Their nearest-neighbour distances are $`p,p,1`$. For each list of three distances, divide the sum of the squared deviations from its mean by three and take the square root. Both standard deviations equal $`2^{-53}\sqrt{2}/3`$, about $`5.234\times10^{-17}`$. The original calculation reported zero for the pairwise spread in one row order. Exchanging the last two rows gave about $`6.410\times10^{-17}`$. Subtracting a common offset retains the difference between adjacent represented distances. On 102 specified inputs, the revised code passed all 990 numerical comparisons and returned the expected errors on 12 inputs. [Original readings, correction and Rust tests](../audit/evidence/geometry-distance-spread/README.md)

---

### What did the Linux logarithm checks establish?

**Two existing inequalities.** Lean is a proof checker. Mathlib is its mathematics library. Let $`x`$ be a series parameter with $`0 \leq x < 1`$. Two Mathlib statements use a finite sum of odd powers of $`x`$ to bound one half of the natural logarithm of $`(1+x)/(1-x)`$. A Linux run checked both statements and repeated the check in a fresh process. [Statements and original runs](../audit/formal/real-log-library-read/HOSTED-RESULTS.md)

**A sharper bound.** The remainder is this half-logarithm minus the finite sum. With $`n`$ terms, the sharper upper bound divides the existing bound on the remainder by the next odd exponent, $`2n+1`$. Four registered attempts failed. The later proof on page 62 is separate. The first text used a forbidden expression. On each of the next three attempts, Lean compiled the model and rejected the proposed proof. The records retain the original expressions and compiler messages. [Four proof attempts and their outcomes](../audit/formal/real-log-odd-tail/HOSTED-RESULTS.md)

**A type check for a count-table function.** Given a categorical count table, a rule and a component, Lean checked the expression that converts a rational factor to a real number and takes its natural logarithm. The first Linux run stopped at the joint import. After a source-header correction, the three fresh checks passed. Lean also rejected the deliberately incorrect request for a natural-number result at the intended line. The run checked 53 commands. That run left equality with an empirical information average open. The next page gives the later proof for the model that uses the same inverse matrix. [Original and corrected imports](../audit/formal/decoded-real-log-import/HOSTED-RESULTS.md) · [Recorded commands and compiler outputs](../audit/formal/decoded-real-log-import/history/two-linux-runs/README.md)

---

[Previous · Neurons, robot records and numerical checks](records.md) · [Guide](../MATHEMATICAL_RESULTS_GUIDE_CURRENT.md) · [PDF pp. 19–30](../output/pdf/mathematical-results-guide-current.pdf) · [Next · From three inputs to 108 values](counts.md)
