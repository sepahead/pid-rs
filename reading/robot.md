[Previous · Which errors can a change of names repair?](labels.md) · [Guide](../MATHEMATICAL_RESULTS_GUIDE_CURRENT.md) · [PDF pp. 110–118](../output/pdf/mathematical-results-guide-current.pdf) · [Next · Zebrafish signals and stored forecasts](fish.md)

# What can a robot or simulator discard?

Count the errors on 47 transfers. Then check changes to the identity and timing of spikes in a simulation.

[Definitions and a worked example](start.md)

---

## Can one robot record replace the other?

A robot transfers a part. Does the type of collision identify where the part ended up? [Seabra Lopes and Camarinha-Matos](https://sweet.ua.pt/lsl/pubs/CLI-1998-a-kluwer.pdf) report 47 transfer cases on pages 380–381 and 386. Learning problem 2 (LP2) records the event. Problem 3 (LP3) records the position class. These labels describe different facts. A one-to-one pairing of labels tests whether they separate the same cases. It cannot turn a collision direction into a position measurement.

![A one-to-one pairing keeps 31 transfers. Allowing several events to predict the same position keeps 36. Each dot counts one transfer.](../assets/figures/robot-labels.png)

[![Zoom in](../assets/zoom.svg)](https://raw.githubusercontent.com/sepahead/pid-rs/main/assets/figures/robot-labels.png) A one-to-one pairing keeps 31 transfers. Allowing several events to predict the same position keeps 36. Each dot counts one transfer. [Original figure](../audit/research/partition-agreement/figures/robot-labels.svg)

**Check that the files describe the same transfers.** Each [file](https://doi.org/10.24432/C5M89N) contains 15 samples per record. Each sample has three force and three torque readings. All $`47\times15\times6=4{,}230`$ integers agree in order. Rows 45 and 46 are identical within each file. Both have a back collision and a slightly moved part. Interchanging them leaves the counts unchanged. The shared cases and equal measurements were already reported [elsewhere](https://www.mdpi.com/2076-3417/16/21/10719). There are no independent trial identifiers. Keep both records. Never use these two files as independent tests.

---

## Which information should the robot log?

**One-to-one dictionary.** Select at most one cell per row and column of the preceding table. All counts are nonnegative, so any partial choice can be extended to four cells without losing a success. There are $`5\times4\times3\times2=120`$ full choices. In column order the largest counts are $`20,5,4,2`$. They sum to 31, an upper limit. OK needs normal, slight movement needs left and lost needs front. Of the three rows with four moved parts, only back remains. Thus exactly one pairing reaches 31. The next best keeps 30. The minimum error count is $`47-31=16`$. The pairing assigns a front collision to a lost part so that a back collision can use the moved column. This is a way to maximise total agreement. It is a poor account of a front collision considered alone.

**Position from event.** Allow the same answer in several rows. Take each row maximum. This keeps $`20+4+4+3+5=36`$. The error count falls to 11. The front row gains four transfers with position moved and loses two with position lost. The right row gains three. Front, back and right all use moved.

**Event from position.** Select the largest count in each column. This keeps $`20+5+4+2=31`$. The moved column ties at four for front, back and left. The one-to-one optimum uses back. A fixed guess without the other field keeps 20 in either direction. All these rules cost one per wrong case. A different cost for losing a part requires a different calculation.

**How much does normal operation hide?** All 20 normal transfers have position OK, and no collision has that label. In the 27 collision records alone the one-to-one rule still misses 16. Taking the largest count in each row still misses 11. This subgroup was examined after inspecting the full table. Both rules were chosen and scored on these records. These are minimum errors on the table, with no estimate of future accuracy. No sensor signal was used to predict a future transfer.

**Implication.** If both descriptions are needed, preserve both. The labels alone establish this conclusion by counting. The [new calculation](../audit/research/partition-agreement/robot/counts.json) tests a different use of the information bound on the next page.

---

## What does the new bound add on these transfers?

Write $`N=47`$. Let $`r,s,k`$ be a row, column and positive cell count. The count of cases with either label is $`w=r+s-k`$. For the cell with a front collision and a moved part, $`r=6`$, $`s=15`$, $`k=4`$ and $`w=17`$. Its four occurrences multiply the informative product by $`(17^2/(6\cdot15))^4`$. Form the product $`P`$ of $`(w^2/(rs))^k`$ over the positive cells. For the conditional entropy comparison form the product $`Q`$ of $`(rs/k^2)^k`$. Then

```math
 D=\frac{\ln P}{N}\simeq0.621096,\qquad
 V=\frac{\ln Q}{N}\simeq1.098104\quad\text{nats}.
```

The project bound (statement G2) gives $`Ne\le\ln P/\ln4`$. For an integer error count, compare the rational products to integer powers. Here $`4^{21}\le P<4^{22}`$ and $`4^{37}\le Q<4^{38}`$. Thus G2 guarantees at most **21 errors**. The sum of conditional entropies guarantees at most **37** by this comparison. For every tolerance from 21 to 36 errors, only G2 of these two guarantees suffices. Neither tells us the dictionary.

**Use counts when possible.** The sorted row totals are $`20,9,7,6,5`$. The column totals, padded with zero, are $`20,15,9,3,0`$. Each pairing keeps at most the smaller total. At each integer height the number of pairs reaching that height is at most the smaller number of margins reaching it. Pairing in sorted order attains these separate limits. Thus the margins alone allow at most $`20+9+7+3+0=39`$ correct. This gives a lower limit of eight errors. For an upper limit, give each cell weight $`k/\max(r,s)`$. Row and column sums are at most one. The matching argument above gives a pairing that keeps at least $`\sum k^2/\max(r,s)=2969/105>28`$ cases. It keeps at least 29, so at most 18 errors remain. Direct enumeration gives exactly 16. Both calculations need more data than G2.

**Rust implementation and computational cost.** The [client](../audit/research/partition-agreement/read.rs) checks categorical shared exclusions with the two recorded columns. The error calculation uses small tables and exact products offline. [Inputs, alternatives and replay](../audit/research/partition-agreement/robot/RESULTS.md). No runtime comparison is claimed.

---

## Did the simulator preserve each spike train?

A **spike train** is an ordered list of firing times, including repeated times. A controller may respond differently to spikes from different cells. A correct total count cannot check the channel assignments. The [NEST and MUSIC study](https://github.com/sepahead/NCP/tree/479ae410bc30695eb531def32239f5ed33eb0a09/benchmarks/nest-campaign/music-threads) already compared complete trains in each simulation. We now compare what two smaller summaries reveal. This is a new analysis of the same records.

The [Brunel network implementation](https://github.com/sepahead/NCP/blob/479ae410bc30695eb531def32239f5ed33eb0a09/benchmarks/nest-campaign/harness/networks.py) uses 800 excitatory and 200 inhibitory integrate-and-fire cells. Each cell receives 80 excitatory and 20 inhibitory recurrent connections plus a Poisson drive. NEST 3.10.0 simulated two seconds in steps of 0.1 milliseconds. MUSIC 1.2.1 transferred events at one millisecond intervals. This exchange used no NCP messages.

For each of 1, 2, 4 and 8 threads, use eight simulator seeds from 20261025 to 20261032. Connect the cells separately or with one list. The two forms gave equal records for each setting. Keep all 64 records. Do not count the two forms as independent evidence. Changes in thread count can change the simulated activity. Compare the receiver only with the recorder in the same run.

**Example.** Seed 20261025 with four threads gave 116,858 recorded spikes and 116,888 received. Match equal times on the same channel up to the smaller multiplicity. Only 29,833 match. There are 87,025 missing and 87,055 extra. Their difference is just 30.

Number channels from zero through 999. In all records with $`t`$ threads the train received on channel $`i`$ was the local train on channel

```math
 t\lfloor i/t\rfloor+t-1 .
```

Here $`\lfloor\cdot\rfloor`$ rounds down. Thus for $`t=4`$ the first four channels all carried the local train of channel 3. This describes the observed pattern. It does not identify a fault in a particular component.

---

## Which summary detects the loss of whole trains?

Choose one channel uniformly. Its local and received trains define the categorical variables $`X`$ and $`Y`$. The 1,000 local trains are distinct in every run. Let $`G`$ count channels with the same received train as the chosen channel. Then $`a=c=1/1000`$, $`b=u=G/1000`$. Write $`\mathbb E`$ for the average over channels. The local unique terms are $`\ln G`$ and zero. One matching can keep exactly one label per receiver group. A group of size $`g`$ contributes $`g`$ copies of $`1/g`$ to the sum of those reciprocals. Hence

```math
 D=\mathbb E[\ln G],\qquad e=1-\mathbb E[1/G]\le1-\exp(-D).
```

Indeed $`x\mapsto\exp(-x)`$ is convex. Its mean at $`\ln G`$ is at least its value at the mean. This bound uses the distinctness of the local trains. Here all groups have the same size $`t`$, so equality holds. Each row of the following table applies to all eight seeds and to both connection forms. The variation $`V`$ equals $`D`$ because each row has just one positive cell.

| Threads | Different trains received | $`D`$ in nats | General $`D/\ln4`$ | Actual $`e=1-1/t`$ |
|---:|---:|---:|---:|---:|
| 1 | 1,000 | $`0`$ | 0 | 0 |
| 2 | 500 | $`\ln2`$ | 1/2 | 1/2 |
| 4 | 250 | $`\ln4`$ | 1 | 3/4 |
| 8 | 125 | $`\ln8`$ | 3/2 | 7/8 |

**Neither expression is always smaller.** The curve $`1-\exp(-D)`$ is strictly concave. It meets the line $`D/\ln4`$ at zero and $`\ln2`$. It lies above that line between the two points and below it for larger $`D`$. With four distinct inputs and group sizes 2, 1, 1 the actual error and G2 limit are $`1/4`$. The exponential limit is $`1-1/\sqrt2`$, about 29.29%.

The general bound gives no useful restriction at four or eight threads. Counting distinct trains suffices here. Even $`e=0`$ guarantees only a translation. Rotate an intact list by one position. All 1,000 channel assignments are then wrong, yet each train has a unique partner and $`D=e=0`$. Preserve literal channel identifiers when the controller depends on them.

---

## Silence can win even when the channel has information

Take a uniformly chosen channel and one of 2,000 successive one millisecond intervals. Include the right endpoint and exclude the left. Set $`X=1`$ for any recorded spike and $`Y=1`$ for any received spike in this interval. Otherwise use zero. At four threads and seed 20261025 the two million pairs give the counts below. The [table calculation](../audit/research/partition-agreement/trains.py) checks bins in two ways. Time and multiplicity within a bin are lost.

| Recorder | Received zero | Received one | Total |
|---|---:|---:|---:|
| Zero | 1,801,372 | 81,770 | 1,883,142 |
| One | 81,740 | 35,118 | 116,858 |

**Two choices of rule.** To reproduce the recorded bit using a one-to-one translation, keep the bit or reverse it. These make 163,510 and 1,836,490 errors respectively. With no translation constraint we can also always output zero or always output one. These make 116,858 and 1,883,142 errors. The constant zero rule wins for equal costs, despite missing every active bin.

**Why the cost matters.** A received one raises the fraction of active bins from $`116858/2000000`$ overall to $`35118/116888`$. Even so, fewer than half are active. Charge one unit for each false alarm and $`d\ge0`$ for each missed active bin. Passing the received bit costs $`81770+81740d`$. Silence costs $`116858d`$. Thus passing the bit beats silence exactly when

```math
 d>81770/35118\ \simeq\ 2.33 .
```

At equality these two choices tie. This is a comparison of two fixed rules. For a large enough miss cost it pays to call even a received zero active. The threshold for that change is $`1801372/81740`$. The cells alone give both thresholds. No controller was trained or tested on a future run.

---

## What changes across the eight seeds?

For a uniform channel and interval, the better permutation always keeps the activity bit. Reversing the bit makes errors on more than half of all pairs. The best unrestricted binary rule keeps the bit at one and two threads. It always predicts silence at four and eight. These preferences hold separately in every run at equal error costs.

![Two resolutions of spike delivery. The ranges give the lowest and highest miss fractions over eight seeds at each setting with errors.](../assets/figures/spike-agreement.png)

[![Zoom in](../assets/zoom.svg)](https://raw.githubusercontent.com/sepahead/pid-rs/main/assets/figures/spike-agreement.png) Two resolutions of spike delivery. The ranges give the lowest and highest miss fractions over eight seeds at each setting with errors. [Original figure](../audit/research/partition-agreement/figures/spike-agreement.svg)

| Threads | False alarms | Misses | Active bins missed | $`e`$ | $`D/\ln4`$ | $`V/\ln4`$ |
|---:|---:|---:|-------:|---:|---:|---:|
| 1 | 0 | 0 | 0% | 0 | 0 | 0 |
| 2 | 54,687 | 54,702 | 46.80% | 0.05469 | 0.16721 | 0.23676 |
| 4 | 82,032 | 82,049 | 70.23% | 0.08204 | 0.23544 | 0.29462 |
| 8 | 95,766 | 95,771 | 81.97% | 0.09577 | 0.26664 | 0.31284 |

These are arithmetic means of eight run values for either connection form. Counts are rounded to the nearest integer. The miss fraction uses active bins. The error $`e`$ uses all bins. The [records](../audit/research/partition-agreement/observed.json) give each value, sample standard deviation, median and range. They describe the runs. Bins and channels are dependent.

The sharper general bound improves on $`V/\ln4`$ in the three settings with errors. Both bounds exceed the observed loss. Neither measures the risk of missing an active interval.

---

## Which parts did the checks establish?

**All finite alphabets.** The [fixed statement](../audit/research/partition-agreement/PartitionModel.lean) quantifies over finite row and column types with decidable equality. It uses nonnegative real weights summing to one. For each table it states the existence of a permutation of the disjoint union of those types. Retain the edges that go from a row to a column. This is a matching. If its mass is $`m`$, the program checks $`K(1-m)\le D`$. Maximizing the retained mass can only reduce the left side.

[Lean 4.34.1](../audit/research/partition-agreement/replay.py) rechecked the local proof modules. The 15 named theorems include intermediate steps, a fair-bit obstruction to every larger coefficient and the zero table that fails without normalization. The proof terms use propositional extensionality, classical choice and the quotient axiom. An added axiom failed the reader's test even though Lean accepted the declaration. This proof does not test data or certify floating-point arithmetic. The interpretation of the informative terms and classification of all equality cases are written arguments.

**A separate finite calculation.** For integer counts with total $`n>0`$, write $`k`$ for a positive cell count, $`a,b`$ for its marginal counts here, and $`m`$ for the largest number of matched observations. Then $`e=1-m/n`$. Multiply by $`n`$ and exponentiate the bound to obtain the equivalent test

```math
 \prod_{\text{positive cells}}\left(\frac{(a+b-k)^2}{ab}\right)^k
 \ \ge\ 4^{n-m}.
```

The [exact comparison](../audit/research/partition-agreement/check.py) uses fractions. It keeps all tables with totals 1 through 9, including zero cells. The shapes $`2\times2`$, $`2\times3`$ and $`3\times3`$ give 714, 5,004 and 48,619 tables. The counts at equality were 124, 402 and 1,935. Each agreed with the classification. The grid also checks the comparison with $`V`$. Enumeration cannot supply the general proof.

---

## Rust implementation and computational cost

The [study client](../audit/research/partition-agreement/read.rs) expands a table to three integer columns of shape $`n`$ by one. It calls `pid_core::stable::categorical::discrete_sxpid2`. No experimental feature is required. The small grid uses a constant target and then the joint label. The train and activity comparisons use a constant target. They check the informative parts and require the signed parts to vanish to tolerance. These are checks on the [categorical implementation](../crates/pid-core/src/sxpid.rs). The matching bound and optimization are separate from that API.

With fixed column widths, input storage is linear in $`n`$. Ordered counting takes at most order $`n\log(n+1)`$ comparisons. If $`s`$ distinct triples occur, the event scans for two sources take at most order $`s^2`$ work. Pointwise storage is linear in $`s`$. For the train labels $`n=s=1000`$. For the bits $`n=2000000`$ and $`s\le4`$. The API estimates work before finding $`s`$, allowing $`s=n`$.

**Two refusals.** The bit comparison first exceeded the default byte ceiling. Raising just that ceiling left the operation limit in force. The offline client requires both refusals, then uses `discrete_sxpid2_with_budget` with the exact estimates for these inputs. It permits 2,256,004,800 bytes and 128,001,498,001,088 operation units. These are conservative estimates. The test stops on any further refusal, timeout or incomplete result. No timing is reported.

The grid compares all 238,788 occupied cells per target and the means. The absolute tolerance is $`10^{-11}`$ nats. A mathematically zero informative synergy rounded to about $`-1.39\cdot10^{-17}`$ nats in one mean. No sign was clipped. The exact product test avoids that decision error. This evidence does not establish rounding guarantees, performance on other networks or a better method of transmission. [Study and replay](../audit/research/partition-agreement/README.md) · [Review](../audit/research/partition-agreement/REVIEW.md)

---

[Previous · Which errors can a change of names repair?](labels.md) · [Guide](../MATHEMATICAL_RESULTS_GUIDE_CURRENT.md) · [PDF pp. 110–118](../output/pdf/mathematical-results-guide-current.pdf) · [Next · Zebrafish signals and stored forecasts](fish.md)
