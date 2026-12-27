[Previous · What can a robot or simulator discard?](robot.md) · [Guide](../MATHEMATICAL_RESULTS_GUIDE_CURRENT.md) · [PDF pp. 119–131](../output/pdf/mathematical-results-guide-current.pdf) · [Next · One face task and three recording methods](brain.md)

# Zebrafish signals and stored forecasts

Test the second reading and the effect of rounding. An extra decimal place can change what a controller can do.

[Definitions and a worked example](start.md)

---

## Does a second reading improve a forecast?

A recorder measures fluorescence in a fish. It has a recent reading and an older one. A second recorder measures the response of a person to a picture. It has two readings from the same visit. **Which observations should each recorder keep?** There are three different decisions.

1. Does a forecast that uses both readings have lower loss on later observations than a forecast that uses only one?
2. Can a single number preserve both inputs? If it can, is that number also a good probability?
3. If the receiver makes one decision with fixed costs, could the sender transmit just that decision?

**The answers can differ on the same recordings.** In one fish, the pair beat the recent reading in 42 of 64 comparisons. In 32 of those 42, the pooled forecast failed to beat the recent reading. Yet in every one of these 32 comparisons the receiver could have recovered both input bits from that probability. In the human recordings a positive average shared information occurred even when the pair lost to both single readings.

**What did we add?** [Makkeh, Gutknecht and Wibral](https://arxiv.org/abs/2002.03356v5) define the categorical matching event and its signed information. Their definition already supplies the information calculation below. The project relates this number to the loss of a forecast, tests which actions survive storage and checks those distinctions on these recordings. The training rules, tests on later runs and rounding analysis are project choices. Direct counts give every comparison here.

These are two small exploratory studies. They do not compare the best available imaging systems. The measured signals are real-valued. The information calculations concern **binary readings obtained after a threshold**. No continuous density, differential entropy or continuous PID estimator occurs here. The threshold removes differences within each bin. We did not test how much these differences could help predict the target.

---

## How to read one row

Use a separate table for each fish condition and trace group, or for each person, pair of signals, time window and choice of images. A row is one eligible observation. All rows in a table have equal weight. Use the same rows for the methods being compared.

Let $`X`$ and $`Y`$ be the first and second binary readings. A bit is 1 above a cutoff and 0 otherwise. Let $`T`$ be a binary target. The target is high fluorescence on the next volume, or an intact face in the picture that was shown. Use the order $`00,01,10,11`$ for the input pairs. At each pair give the number of zeros of $`T`$ first and then the number of ones. For instance, the following training counts refer to the first trace group in the gain condition of the fish study.

| Observed pair | 00 | 01 | 10 | 11 |
|:--------------|---:|---:|---:|---:|
| Target 0 | 143 | 34 | 11 | 39 |
| Target 1 | 29 | 12 | 31 | 147 |

For a query $`(x,y)`$ select the rows that qualify. The **pair** rule requires both inputs to match. The **either** rule requires $`X=x`$ or $`Y=y`$. Count a row that satisfies both conditions once. The single rules match only one specified input. The rate rule uses all rows. For each rule let $`m`$ be its selected training count and $`h`$ the number of target ones in it. Estimate the probability of 1 by $`(h+1)/(m+2)`$. This adds one case of each target value. An empty group gives $`1/2`$.

For query 01, the pair gives $`13/48`$. Matching either input excludes only 10. The selected total is $`446-42=404`$ and the selected ones number $`219-31=188`$. The result is $`189/406=27/58`$. The two calculations answer different questions. Neither uses the outcome to select rows.

---

## What does a better forecast mean?

Let $`p`$ be the probability reported for target 1. Put $`b=p`$ when the observed target is 1 and $`b=1-p`$ otherwise. Log loss is $`-\ln b`$ nats. The squared error is $`(p-t)^2`$ for the actual target $`t`$. A smaller mean is better. Every fitted probability above is strictly between zero and one.

For $`n`$ later rows, number the four input pairs by $`i=0,1,2,3`$ in the order on the previous page. Let $`u_i`$ and $`v_i`$ count zeros and ones of the target on these rows. Let $`p_i`$ denote the fitted probability at pair $`i`$. The mean log loss $`L`$ and the probability product $`Q`$ satisfy

```math
Q=\prod_{i=0}^3(1-p_i)^{u_i}p_i^{v_i},\qquad
L=-\frac{\ln Q}{n},\qquad n=\sum_{i=0}^3(u_i+v_i).
```

A larger $`Q`$ gives a smaller loss on the same rows. The comparison uses exact fractions. It is an arithmetic identity. It assumes no statistical independence. A printed mean across tables gives each table the same weight. In contrast, the reported total numbers of errors add the actual counts.

**One action.** Predict 1 if $`p>1/2`$. Count a false alarm for predicting 1 on a zero and a miss for predicting 0 on a one. This threshold minimizes expected mistakes if $`p`$ is the true conditional probability and mistakes cost the same. A fitted probability need not have this property. Compare both constant actions. Also count ties as ones in a separate calculation.

An increasing threshold must give an action at least as large for a higher report. A lookup can use any order. Both must give the same action for equal reports. A single bit can always store one fixed action if the sender sees both inputs. A later change of costs can require more information.

---

## Which part of the comparison comes from PID?

For this page only, use the empirical distribution of **one** table. Use no added counts. For a positive row type $`(x,y,t)`$ write $`A`$ for the event $`X=x`$ and $`B`$ for $`Y=y`$. Write $`C=A\cup B`$. Let $`P`$ denote the relative frequency in the table. Let $`r_E(t)=P(T=t\mid E)`$ for $`E=A,B,C,A\cap B`$. Every denominator and every probability of the observed outcome is positive. Define $`r_0(t)=P(T=t)`$. Omit unobserved row types.

For any of these rules, write $`L_E`$ for the mean of $`-\ln r_E(t)`$ over the actual queries and outcomes. Write $`L_0`$ for the corresponding loss at $`r_0`$. An expectation below means this same average. In [categorical shared exclusions, equations 6–8 and 13](https://arxiv.org/abs/2002.03356v5), the signed average shared term $`R`$ in nats is

```math
R=\mathbb E\ln\frac{r_C(t)}{r_0(t)}=L_0-L_C.
```

Put $`I_X=L_0-L_A`$, $`I_Y=L_0-L_B`$ and $`I_{XY}=L_0-L_{A\cap B}`$. These are the empirical mutual informations with the target. For two inputs subtract $`R`$ from $`I_X`$ and $`I_Y`$ to get the signed unique terms $`U_X,U_Y`$. The remaining term $`S=I_{XY}-R-U_X-U_Y`$ is the signed synergy. Thus

```math
L_A-L_{A\cap B}=I_{XY}-I_X=U_Y+S,\qquad
L_A-L_C=R-I_X=-U_X.
```

The first difference is the conditional mutual information of $`Y`$ with $`T`$ given $`X`$. It cannot be negative. The second can have either sign. These equalities concern the same empirical table. They supply **no ordering of fitted losses on later rows**. In particular, $`R>0`$ only compares the empirical either rule with the empirical target rate.

---

## When is it safe to discard the inputs?

Fix the training table. Let $`q_i`$ be the fitted either probability at pair $`i`$. For a chosen precision let $`d_i`$ be the value sent. It can be $`q_i`$ itself. The decoder knows the table and the rounding rule. The cost comparison counts only the message. It omits measurement, training, table identity and decoder storage.

A decoder can reproduce a desired value $`a_i`$ on **all four inputs** exactly when $`d_i=d_j`$ implies $`a_i=a_j`$ for every $`i,j`$. Necessity follows because the decoder sees one value. For sufficiency, store the common answer for each value. Test the pair forecast and each pair action separately.

A different test asks what can be learned from the observed evaluation rows. Put $`n_i=u_i+v_i`$ and use only $`n_i>0`$. Let $`s_i=v_i/n_i`$. For a message $`d`$, define $`\bar s(d)`$ by adding the ones and totals over its inputs before dividing. Write $`H(w)=-w\ln w-(1-w)\ln(1-w)`$, with $`0\ln0=0`$.

At any frequency $`w`$ the mean log loss of reporting $`z`$ is $`-w\ln z-(1-w)\ln(1-z)`$. Its derivative for $`0<z<1`$ is $`(z-w)/[z(1-z)]`$. Hence the minimum is $`H(w)`$ at $`z=w`$, including the two constant cases by limits. A zero probability for an observed event gives infinite loss.

The smallest loss with the message minus the smallest loss with both inputs is therefore

```math
\frac1n\sum_{i:n_i>0} n_i[H(\bar s(d_i))-H(s_i)].
```

It is nonnegative. The pair decoder can use the best message decoder. Equality requires identical frequencies within each occupied group because each minimum is unique. The difference between the **literal** loss and the message minimum measures a separate cost. Both minima use evaluation outcomes. Neither is a forecast that was available in advance.

---

## The calcium recording and the time split

[Lueckmann and colleagues](https://arxiv.org/abs/2503.02618v1) recorded calcium fluorescence in a larval zebrafish. Use their [released traces](https://zapbench-release.storage.googleapis.com/volumes/README.html) from 30 September 2024 under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). The original array has 7,879 volumes at intervals of 914 milliseconds and 71,721 traces. A trace represents a segmented region thought to contain a cell body. Its value measures a dimensionless change relative to baseline. It is not a spike count.

Take the first 512 columns in stored order. For each integer $`j=0,\ldots,7`$, average columns $`64j`$ through $`64j+63`$ at each time. These groups have no assigned anatomical meaning. This analysis changes the task. The original benchmark predicts many traces over 32 time steps.

Follow the [release boundaries](https://github.com/google-research/zapbench/blob/7347b3b21a3f332e281b774c945f1505dd966abf/zapbench/constants.py), starting at zero. The first indices of the nine conditions, followed by the end, are

```math
0,\ 649,\ 2422,\ 3078,\ 3735,\ 5047,\ 5638,\ 6623,\ 7279,\ 7879.
```

Skip condition 3, reserved by the benchmark. For each other condition remove its first and last volume. If $`b`$ volumes remain, leave the last $`\lfloor b/5\rfloor`$ aside. Use the preceding $`\lfloor b/10\rfloor`$ for evaluation and the rest for training. The floor is the greatest integer at most its argument.

For the first condition, gain, $`b=649-2=647`$. Leave 129 aside. This gives 454 training and 64 evaluation volumes. Start a fresh history of eight volumes within **each** part. Thus this condition gives 446 training and 56 evaluation targets per group. No earlier training volume supplies an input to an evaluation window.

---

## A prediction one volume ahead

For one group and condition let $`z_t`$ be its mean at volume index $`t`$. Let $`c`$ be the median of all training values in this series. For an even number of values take the mean of the two middle entries in sorted order. For each eligible $`t`$ use the indicator $`1\{E\}`$, which equals one when $`E`$ holds and zero otherwise.

```math
X_t=1\left\{\sum_{i=1}^{4}z_{t-i}>4c\right\},\qquad
Y_t=1\left\{\sum_{i=5}^{8}z_{t-i}>4c\right\},\qquad T_t=1\{z_t>c\}.
```

Thus $`X_t`$ is recent, $`Y_t`$ is older and $`T_t`$ concerns the next volume. A further single input uses $`1\{z_{t-1}>c\}`$. Every step advances by one volume.

| Condition | Training targets | Later targets |
|:----------|-----------------:|--------------:|
| Gain | 446 | 56 |
| Dots | 1,232 | 169 |
| Flash | 451 | 57 |
| Turning | 909 | 123 |
| Position | 406 | 50 |
| Open loop | 681 | 90 |
| Rotation | 451 | 57 |
| Dark | 412 | 51 |
| Total per group | 4,988 | 653 |

The eight groups give 39,904 training and 5,224 evaluation windows. There are only 653 distinct evaluation times. Adjacent windows share eight volumes. The [original processing, Appendix B](https://arxiv.org/abs/2503.02618v1) uses a 128-step median filter for registration offsets and a 400-step baseline calculation. A split of the released traces cannot ensure separate raw inputs or availability in real time. This is an offline comparison on one animal. No estimate of sampling variation or effect of an intervention follows.

---

## A literal forecast can waste an intact code

![Which forecasts beat the recent bit on the same observations? Both forecasts use the two readings. The pair requires both to match. The pooled rule accepts either. Each cell represents one condition and trace group.](../assets/figures/trace-forecast.png)

[![Zoom in](../assets/zoom.svg)](https://raw.githubusercontent.com/sepahead/pid-rs/main/assets/figures/trace-forecast.png) Which forecasts beat the recent bit on the same observations? Both forecasts use the two readings. The pair requires both to match. The pooled rule accepts either. Each cell represents one condition and trace group. [Original figure](../audit/research/recorded-imaging/figures/trace-forecast.svg)

**Read a row.** The turning condition gave eight wins for the pair over the recent bit. In all eight cases the either forecast was worse than the recent forecast. In the rotation condition both forecasts won in four groups. There was no tie with the recent forecast in these 64 comparisons.

**What did we lose?** In all 32 cases marked P the four exact either probabilities were distinct. The decoder could identify the two input bits and recover their fitted forecast from a table. Treating the number as a probability imposed a cost that a different lookup could avoid. Distinct numbers do not have to occur in the right order for a threshold rule. A full table of counts and the fitted rule suffice for this test.

---

## A gain can disappear in either direction

Use group 0 in the turning condition. The columns below are ordered input pairs, recent bit first.

| Sample and target | 00 | 01 | 10 | 11 |
|:------------------|---:|---:|---:|---:|
| Training 0 | 362 | 53 | 2 | 34 |
| Training 1 | 37 | 2 | 57 | 362 |
| Evaluation 0 | 55 | 8 | 0 | 3 |
| Evaluation 1 | 6 | 0 | 8 | 43 |

For 01 the pair predicts $`(2+1)/(53+2+2)=1/19`$. Recent alone gives $`(37+2+1)/(362+53+37+2+2)=5/57`$. Matching either drops 10 and gives $`(37+2+362+1)/(909-59+2)=67/142`$. All eight later outcomes at 01 are zero. The three contributions to total log loss there are $`-8\ln(18/19)`$, $`-8\ln(52/57)`$ and $`-8\ln(75/142)`$, respectively.

Use all four columns in the probability product. Mean loss is 0.257735 for the pair, 0.262055 for recent alone and 0.367074 for either match. On the evaluation table itself, shared information is 0.325357 nats. The older unique term is $`-0.139766`$ and synergy is 0.150108 nats. Their sum gives approximately 0.010342 nats of conditional information. This is different from the fitted gain $`0.262055-0.257735=0.004320`$.

**A counterexample.** For gain, group 0, the later zero counts are $`(37,4,0,2)`$ and the one counts are $`(4,0,4,5)`$. The training counts appeared earlier. Conditional information is 0.025331 nats. Yet pair loss is 0.372534 against 0.367468 for recent alone. Of the 52 positive conditional values, 30 accompanied a gain and 22 a loss.

---

## A fitted gain with no variation in the readings

In the other 12 comparisons, only one input pair occurred during evaluation. In dots, group 0, all 169 later inputs were 11. The target was zero 4 times and one 165 times. All mutual informations and signed atoms were zero. There was no variation in the inputs with which to distinguish the two outcomes.

The two training rules gave different probabilities even for this one pair. At 11 the pair gave $`469/549`$ and recent alone gave $`509/621`$. To compare, substitute each value for $`p`$ in

```math
-\frac{4\ln(1-p)+165\ln p}{169}.
```

Both probabilities are below $`165/169`$. The derivative on the earlier loss page is negative below that value. The larger forecast, from the pair, therefore did better. In all 12 one-pair cases the pair won. This cannot show that the extra input separated any two evaluation outcomes within those cases.

**A different failure.** In open loop, group 5, the either forecasts for 01 and 10 were both $`1/2`$. Yet the pair forecasts were $`29/67`$ and $`3/7`$. They are different but both give action zero. A lookup can recover all four actions. It cannot recover both fitted probabilities at the shared value.

For these same two inputs the later counts were $`(7,4)`$ and $`(4,7)`$ in zero, one order. Pooling them gives a rate of $`11/22`$. Of 90 evaluation rows, 22 are in this group. The resulting increase in minimum mean loss is

```math
(22/90)\,[\ln 2-H(4/11)]=0.009207\ \text{nats per row, approximately}.
```

The literal either forecast nevertheless beat the fitted pair, 0.607681 against 0.639882. A limitation of the best possible lookup and the performance of two fitted forecasts answer different questions.

---

## Rounding need not preserve an action

![The sender rounds a probability that pools either matching input. Each receiver knows the training table. Check whether it can recover the action from the pair forecast on all four queries.](../assets/figures/stored-action.png)

[![Zoom in](../assets/zoom.svg)](https://raw.githubusercontent.com/sepahead/pid-rs/main/assets/figures/stored-action.png) The sender rounds a probability that pools either matching input. Each receiver knows the training table. Check whether it can recover the action from the pair forecast on all four queries. [Original figure](../audit/research/recorded-imaging/figures/stored-action.svg)

For the first group in gain the two middle pair forecasts are $`13/48`$ and $`8/11`$. They require opposite actions. The two corresponding either reports, $`27/58`$ and $`104/201`$, lie on opposite sides of one half but inside $`(0.45,0.55)`$. One decimal place merges them. Whole-number rounding separates them. Count all four inputs even if one does not occur during evaluation. Round directly from each exact fraction to the nearest value, taking an even last digit at equality.

This is possible because these two partitions of the interval are **not nested**. The bin for 0.5 crosses the whole-number boundary. Under a genuine refinement, the coarser value is a function of the finer one. Then every decision based on the coarser value remains available by composition. The 51 examples above concern these two particular rounding rules and one fixed action. No claim concerns arbitrary encoders or an optimal compression rate.

---

## When the extra decimal place helps

Check the converse on the same 64 fish comparisons. In each, a receiver knows the four input pairs and the complete fitted table. It needs one action for each stored report. Take the action to be one when the fitted pair probability exceeds one half and zero otherwise.

| Which precision allows a lookup for every input? | Comparisons |
|:-----------------------------------------------|------------:|
| Only whole numbers | 51 |
| Only tenths | 3 |
| Both | 4 |
| Neither | 6 |

In the first row, 40 of the 51 comparisons still contain a conflicting pair when restricted to the inputs that occurred in validation. The other 11 conflicts concern possible inputs that did not all appear together. The number 51 does not count new errors on the validation rows.

**A counterexample in the other direction.** Use `z57`, the eighth group in the position condition. These are the [four queries](../audit/research/recorded-imaging/zebrafish/counts.json).

| Input | Required action | Either forecast | Whole | Tenths | Later rows |
|:------|----------------:|----------------:|------:|-------:|-----------:|
| 00 | 0 | $`59/242`$ | 0 | 0.2 | 12 |
| 01 | 1 | $`177/376`$ | 0 | 0.5 | 6 |
| 10 | 1 | $`91/188`$ | 0 | 0.5 | 9 |
| 11 | 1 | $`183/232`$ | 1 | 0.8 | 23 |

Here the whole-number code zero would have to give both actions. Tenths work because the two inputs merged at 0.5 both need action one. This is the same check in both directions. The original matching definition gives a probability. The extra calculation tests whether its rounded code still identifies the requested action.

---

## The result depends on the loss

The table gives equally weighted means over 64 comparisons. Log loss is in nats per target. The last two columns add errors over 5,224 rows. A tie predicts zero.

| Forecast | Log loss | Squared error | False alarms | Misses |
|:---------|---------:|--------------:|-------------:|-------:|
| Fitted rate | 0.693543 | 0.250198 | 743 | 2,313 |
| Last bit | 0.483692 | 0.154192 | 417 | 418 |
| Recent | 0.471142 | 0.148191 | 394 | 397 |
| Older | 0.548837 | 0.182280 | 548 | 564 |
| Pair | 0.461758 | 0.145139 | 388 | 407 |
| Either | 0.496455 | 0.158504 | 369 | 433 |
| Fitted bit | 0.469280 | 0.147620 | 395 | 400 |

**One stored bit.** Consider all assignments of the four queries to two values. Swapping the values leaves the forecasts unchanged after a refit. Fix 00 at zero. Number the eight remaining choices from 0 to 7, with weights 1, 2 and 4 for setting 01, 10 and 11 to one. Minimize empirical log loss on training with no added counts. Break ties by the smallest index. Then fit with one count added to each target in each bin. Against recent alone this won 5 times, tied 57 and lost twice on later rows.

The pair beat both individual intervals in 39 cases. Yet it made $`388+407=795`$ mistakes against 791 for recent. Calling the 18 ties ones gives $`394+395=789`$. Always reporting zero or one makes 3,010 or 2,214 mistakes.

**A real-valued target.** For absolute error in $`z_t`$ the recent four-volume mean gave 0.003271, the last value 0.003569 and the overall training median 0.006186. Training medians by recent bit or by pair gave 0.004562 or 0.004445. Use training target rows with a complete history and the overall median for a missing bin. Keeping a real number helps in this comparison.

---

[Previous · What can a robot or simulator discard?](robot.md) · [Guide](../MATHEMATICAL_RESULTS_GUIDE_CURRENT.md) · [PDF pp. 119–131](../output/pdf/mathematical-results-guide-current.pdf) · [Next · One face task and three recording methods](brain.md)
