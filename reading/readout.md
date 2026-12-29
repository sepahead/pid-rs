[Previous · Can a reduced command record survive a stale field?](recovery.md) · [Guide](../MATHEMATICAL_RESULTS_GUIDE_CURRENT.md) · [PDF pp. 269–305](../output/pdf/mathematical-results-guide-current.pdf) · [Next · Which simulation changed the command?](worlds.md)

# Can a disagreement bound train a useful controller?

Compare two ways to fit a rule to spikes. Check imitation and position separately, with and without gaps in the observations.

[Definitions and a worked example](start.md)

---

## Can a bound on disagreement train a useful controller?

Sepehr Mahmoudian · 29 December 2026. Cite the exact study commit and the [software](../CITATION.cff).

**If the aim is to hold position, test position with feedback.** We trained a small rule to read eight simulated neurons. We let the rule control a simulated drone. In a test with missing sensor readings, it copied the teacher more often in total than an alternative. It made fewer errors at six starts, more at four and the same number at two. Yet its position error was larger at every tested start.

**If the aim is to copy the teacher, count the errors.** The new pid-rs bound and direct counting selected exactly the same rule here. A lookup using the same two inputs made fewer errors on the teacher's test paths. It stored 299 feature-to-action entries and a default. We show exactly which prices for three types of error can change this comparison. In one example, the small rule is cheaper on all the available decisions taken together. Giving each test equal weight makes the lookup cheaper. Knowing which test will have sensor loss changes the choice again.

**What did pid-rs enable?** The project turned the mean sum of two informative unique contributions from categorical shared exclusions into a guarantee about changing names. This gave a reason to try that quantity as a training objective. The guarantee holds on the table used to compute it. We found a ten-case counterexample to using it as a substitute for the number of errors. The experiment also shows why the choice of a training objective and the choice of a control test need separate checks. We found no performance advantage specific to partial information decomposition.

**Scope.** This is an exploratory simulation. The primary comparison used uninterrupted observations. Two further comparisons withheld observations. NEST 3.11.0 and 3.10.0 gave byte-identical numerical recordings after removal of session details, with the same ranks and scores. A second build reproduced the same values. Across both builds and releases we checked 5,760 files for 1,920 episodes. Repetition gave no new test starts. The project controlled both collection and testing. An artificial intelligence assistant developed the comparison and checked the evidence. There is no independent human confirmation or claim of improved flight performance. CREBAIN and the Neuro-Cybernetic Protocol software are evolving research tools and may contain bugs. The readout chooses commands. It does not [model their consequences](https://github.com/sepahead/pid-rs/blob/main/audit/research/wrist-command/FEEDBACK.md#does-this-experiment-use-a-learned-world-model).

[Study plan](../audit/research/spiking-readout/PLAN.md) · [Reproduce the results](../audit/research/spiking-readout/REPLAY.md) · [Review, choices and failures](../audit/research/spiking-readout/REVIEW.md) · [Training results](../audit/research/spiking-readout/results/ranks.json) · [Test results](../audit/research/spiking-readout/results/metrics.json) · [Formal scope](https://github.com/sepahead/pid-rs/blob/main/audit/research/spiking-readout/RESULTS.md#what-did-the-proofs-check)

---

## What is the decision?

At each step the controller can request acceleration east, acceleration west or zero acceleration. Velocity can be nonzero when acceleration is zero. A **teacher** is a specified rule that gives an action from a measurement. A **readout** is a rule that uses the numbers of spikes, or firings of neurons, to select an action. Here we trained only the readout. A **closed loop** feeds the measured response back into the next decision.

There are two questions. Does the readout give the same action as the teacher on the same input? Does it keep the body close to the target when it controls the body itself? In the first test, we compare the commands against the same teacher paths. Some rules use fewer inputs. The observer uses only its initial estimate and its own commands. In the second, a rule can change the next observation. Even perfect imitation of a poor teacher could be poor control.

### Terms, measurements and sources

- [CREBAIN](https://github.com/sepahead/crebain/tree/89ef72fe93ef155a39794dee6f580e0a23848308) simulates one body. [Engram](https://github.com/sepahead/Paper2Brain/tree/a54cf5c52a4fb37fd046fc7c93c2e5f55ed22e06/packages/ncp2-nest) runs the NEST neural simulator. The [Neuro-Cybernetic Protocol (NCP), version 2.0, release candidate 8](https://github.com/sepahead/NCP/tree/52716db0f7448b1caf7ddc1bb9ddd788d34f69a0) carries local messages. A start fixes the initial position and velocity. An episode is one run from one start.
- An **alphabet** is the list of possible symbols. A **partition** groups cases with the same symbol. A **permutation** uses each output name exactly once. A name can stay unchanged. It makes sense before output names are fixed. An issued acceleration already has physical meaning.
- [Meilă, equations 5 and 13](https://doi.org/10.1145/1102351.1102424) gives the variation of information and classification error between partitions. [Makkeh, Gutknecht and Wibral (MGW), equations 6–8, 13 and 15 and Appendix A](https://arxiv.org/abs/2002.03356v5) define categorical shared exclusions in partial information decomposition (PID). This method separates information into contributions from individual and combined sources. [Varley and colleagues, equations 3, 4 and 20](https://doi.org/10.1073/pnas.2300888120) use the same event union to decompose entropy.
- [Project statement G2](../audit/research/partition-agreement/README.md) is the sharp upper limit on error after the best change of names. The study uses its [fixed source revision](https://github.com/sepahead/pid-rs/blob/ffb2168bca9fc6683349d9621639403dee51800f/reading/labels.md). Its number is a reference in the project register. The study adds the training question, the recordings, counterexamples and cost comparisons. No priority claim is made.

Use metres for position, seconds for time and positive signs for east. The target east position is zero. Let $`x`$ and $`v`$ denote the **reported** east position and velocity, in metres and metres per second. Let $`s`$ denote a desired acceleration in metres per second squared. The position gain is one per second squared. The velocity gain is two per second. Thus the numerical value is $`s=-x-2v`$. This is a proportional and derivative controller.

For an available reading, encode the teacher action by $`Y`$ in the ordered alphabet $`(-1,0,1)`$. Use $`-1`$ below $`s=-1`$, $`1`$ above $`s=1`$ and zero otherwise. The two endpoints give zero. Each action requests twice its value in metres per second squared. There are no observations at the cut points on the recorded teacher paths. We tested the two ties and their adjacent representable values separately.

---

## Follow one command

A simulation step is 20 milliseconds. At the start of a step the controller receives the previous estimate. It sends eight currents to eight uncoupled neurons. Each group of four neurons uses a different scale. Let $`b`$ be a base current in picoamperes. Let $`g`$ convert a numerical position in metres to picoamperes. The velocity coefficient converts velocity using two seconds. Use $`(b,g)=(600,180)`$ and then $`(1000,350)`$ in these units. The four numerical currents at either scale are

```math
 b-gx,\quad b+gx,\quad b-2gv,\quad b+2gv .
```

Limit each current to the interval from 0 to 2,500 picoamperes. Keep the neuronal state across steps. Each neuron accumulates input, leaks charge, emits a spike at threshold and resets. The [model settings](../audit/research/spiking-readout/direct.py) use NEST's `iaf_psc_alpha`, a 0.1 millisecond time grid, one thread and seed 42. The membrane capacitance is 250 picofarads. The membrane time constant is 10 milliseconds. The refractory period is 2 milliseconds. Both synaptic time constants are 2 milliseconds. Rest, reset and initial voltage are −70 millivolts. The threshold is −55 millivolts. There is no sampled noise or input from other neurons. The encoding includes the teacher's relative gain of two. This is a favourable design for imitation.

---

## How do spikes become an acceleration?

The first count includes spike times after 0 through 19 milliseconds. The next includes times after 19 through 39. The recorder uses a one millisecond delay. The last window ends at 5,999 milliseconds. The last millisecond is outside the score. Counts can include a response to an earlier drive. They do not identify each spike time.

For each group subtract the second count from the first and the fourth from the third. Let $`p`$ be the sum of the two first differences. Let $`q`$ be the sum of the two other differences. These integers are the position and velocity features. The two groups together give one pair per decision.

Let $`i,j`$ be nonnegative integer weights and $`h`$ a nonnegative integer threshold. Form $`z=ip+jq`$. The raw symbol $`X`$ is the sign of $`z`$ when $`|z|>h`$ and zero otherwise. Apply the permutation fixed in training. Let **A** denote the rule selected by the pid-rs objective below. It uses $`(i,j,h)=(3,1,18)`$ and leaves the symbols unchanged.

Start at −8 metres, moving west at 0.5 metres per second. The first estimate equals the initial state. The currents are 2,040, 0, 780, 420, 2,500, 0, 1,350 and 650 picoamperes. The counts are 5, 0, 2, 0, 5, 0, 3 and 1. Thus $`p=10`$, $`q=4`$ and $`z=34>18`$. A requests +2 metres per second squared. The teacher requests the same value because $`s=9`$.

Let $`x_0,v_0`$ be the true state at the start of one step. Let $`a`$ be the applied acceleration and $`x_1,v_1`$ the true state at the end. Use the same units as above. With constant acceleration over the step, the velocity changes by $`0.02a`$. Signed displacement equals time times the mean velocity. Therefore

```math
\begin{aligned}
 v_1&=v_0+0.02a=-0.5+0.04=-0.46,\\
 x_1&=x_0+0.01(v_0+v_1)=-8+0.01(-0.96)=-8.0096.
\end{aligned}
```

The drone still moves west. Even the correct acceleration need not reduce the next position error.

---

## Which cells fired at the first decision?

![Eight spike counts give the features 10 and 4. A requests positive acceleration. The body still moves west.](../assets/figures/readout-step.png)

[![Zoom in](../assets/zoom.svg)](https://raw.githubusercontent.com/sepahead/pid-rs/main/assets/figures/readout-step.png) Eight spike counts give the features 10 and 4. A requests positive acceleration. The body still moves west. [Original figure](../audit/research/spiking-readout/figures/readout-step.svg)

For one simulated start, the pid-rs study traces the first decision of the trained rule. NEST supplies the spikes and CREBAIN computes the body state. The current unit pA means picoamperes. A command controls acceleration, not velocity. [Values](../audit/research/spiking-readout/results/evaluation.jsonl.xz) · [Drawing](../audit/research/spiking-readout/figures/draw.py)

---

## What did we minimize?

Here the **sources** in the MGW calculation are the raw readout symbol $`X`$ and the teacher symbol $`Y`$. They are not the two spike features. For each threshold rule, group available decisions by this pair. Give every decision the same weight. The resulting empirical distribution is the count in each cell divided by the total number $`n>0`$ of available decisions. All probabilities in the training calculation refer to these cases.

In this calculation only, let $`c>0`$ count one occupied cell, $`a`$ its row and $`b`$ its column. The cases that match either symbol number $`u=a+b-c`$ because the cell belongs to both. Use the natural logarithm $`\ln`$ and the information unit nat. A local value concerns the observed symbols in one case. The **informative** shared part is $`-\ln(u/n)`$. Subtract it from the two individual values $`-\ln(a/n)`$ and $`-\ln(b/n)`$. This gives two informative unique parts $`\ln(u/a)`$ and $`\ln(u/b)`$.

A signed MGW contribution also subtracts a **misinformative** part. That part repeats the calculation conditional on an observed target. If the target is a copy of the complete pair, both observed source events are certain given this target. The conditional terms vanish. With a constant target they equal the informative terms and all signed terms vanish. The study uses only the informative terms. Both choices of target give the same training criterion.

Let $`D`$ be the mean sum of the two informative unique parts. Let $`V`$ be variation of information, the sum of the two mean conditional surprises $`-\ln(c/a)`$ and $`-\ln(c/b)`$. Let $`I`$ be mutual information, the mean logarithm of the joint probability divided by the product of the marginal probabilities. Sum over occupied cells only. Empty cells make no contribution.

```math
\begin{aligned}
 nD &=\sum c\ln\frac{u^2}{ab},\\
 nV &=\sum c\ln\frac{ab}{c^2},\\
 nI &=\sum c\ln\frac{nc}{ab}.
\end{aligned}
```

A device can initially assign a different action to each raw symbol. There are six permutations. Let $`E`$ be the smallest number of disagreements with the teacher over these six assignments. To find it directly, add the three counts for the matches in each assignment. Subtract the largest such sum from $`n`$. Unused symbols have zero weight.

---

## What changes when G2 is available?

The [G2 proof](https://github.com/sepahead/pid-rs/blob/main/reading/labels.md#sharp-bound-on-disagreement-after-relabelling) gives $`E\ln4\le nD`$. This bounds the number of remaining disagreements **after the best assignment on the same table**. It gives no such guarantee for any fixed assignment on a different table. Also $`ab-uc=(a-c)(b-c)\ge0`$ so $`u^2/(ab)\le ab/c^2`$. Hence $`D\le V`$. Either distance gives an upper limit but the one from $`D`$ can be smaller.

A short way to follow the first inequality is to assign a weight to each occupied cell. Write $`K=\ln4`$, $`\ell=\ln(u^2/(ab))`$ and $`w=\max(0,1-\ell/K)`$. Give empty cells weight zero. These weights sum to at most one on each row and column. To see the row bound set $`p=c/a`$ and $`s=b/a`$ locally, with $`s\ge p`$. The ratio in the logarithm is $`R=(1-p+s)^2/s`$. Expand

```math
 s(R-4(1-p))=(s-1+p)^2,\quad
 ps(R-1/p)=(s-p)\{p(s-p)+2p-1\}.
```

For $`p\le1/2`$ the first identity gives $`w\le-\ln(1-p)/K\le p`$. The last function before $`p`$ is convex and lies below the line through its endpoints. For $`p>1/2`$ the second identity gives $`w\le1+\ln p/K`$. Such a cell is unique in its row. The remaining shares $`q`$ sum to $`1-p`$. Their factors $`1-q`$ have product at least $`p`$, by repeated use of $`(1-a')(1-b')\ge1-a'-b'`$ for any nonnegative shares $`a',b'`$ with sum at most one. Their weights therefore sum to at most $`-\ln p/K`$. Interchange row and column to obtain the other bound.

Complete this square array of weights to row and column sums of one. Repeatedly add the smaller of one row deficit and one column deficit to their intersection. The total deficits on each side agree. At least one deficit vanishes at each step. The completed array is a convex combination of permutation matrices by the [Birkhoff–von Neumann theorem](https://arxiv.org/abs/1711.06818v1). At least one permutation keeps at least its average number of matches, hence at least $`\sum cw`$. Since $`1-w\le\ell/K`$, the remaining count is at most $`\sum c\ell/K=nD/K`$. The [project proof with references](../reading/labels.md) also gives the equality cases.

**Why optimize it?** A smaller bound might favour a rule that imitates well without depending on the initial symbol names. The published definition did not say how many errors to allow. The project limit answers that question on a single table. It leaves open whether the ordering of limits predicts the ordering of errors. Direct matching already answers the training question exactly if the full table is available.

---

## Keep rounding out of selection

Exponentiate each sum of logarithms. For instance, let $`P=\exp(nD)`$. Then

```math
 P=\prod (u^2/(ab))^c.
```

Compare the positive fractions exactly by cross multiplication. Use the other two ratios above for the products associated with $`V`$ and $`I`$. The unrounded product determines the order. The largest integer $`k`$ such that $`4^k\le P`$ is the integer upper limit on $`E`$ supplied by G2. Test $`P<4^{k+1}`$ too. Each cell matches in two permutations, so an average permutation matches a third of all cases. Cap the limit at $`\lfloor2n/3\rfloor`$. The cap and the integer rounding are separate from optimization.

For the first occupied training cell of A, $`a=278`$, $`b=488`$ and $`c=248`$. Thus $`u=518`$ and this cell contributes $`(518^2/(278\cdot488))^{248}`$ to $`P`$. The full training counts for A, in symbol order $`(-1,0,1)`$ on both axes with the teacher in columns, are

```math
 \begin{pmatrix}248&28&2\\238&2568&238\\2&28&248\end{pmatrix}.
```

The diagonal keeps $`248+2568+248=3064`$ actions. These are row maxima in different columns, so no permutation can keep more. Subtract from 3,600 to get **536 disagreements**. The product test gives $`4^{1371}\le P<4^{1372}`$. An upper limit of 1,371 improves on 2,400 from the simple cap and 2,065 from $`V`$. It is still much larger than 536.

---

## How did we fit and test the rules?

We used 12 starts to train on teacher paths. The test used 12 other starts. Each row of the next table uses every position with every velocity. North position stays at zero and height at ten metres. Neither changes. Starts are chosen, with no sampling distribution.

| Purpose | Initial east positions in metres | Initial east velocities in metres per second |
|---|---|---|
| Fit | −6, −2, 2, 6 | −1, 0, 1 |
| Test | −8, −4, −1, 1, 4, 8 | −0.5, 0.5 |

Use 300 steps per episode. The 3,600 available training cases contain 488 negative, 2,624 zero and 488 positive requests. No calibration set or fitted probability is involved. No starting pair appears in both sets. Many individual spike readings recur. The cases within a run depend on the past. Each start has a mirror with signs reversed. We checked all six mirror pairs for the teacher in training and all 13 rules in each test condition. The position errors of mirror starts have the same magnitude. These are descriptive results for these grids. Treating every step or every start as an independent trial would give unjustified precision.

Number the settings from zero. The first is constant zero. For the other settings, take $`i,j`$ from 0 through 4 with greatest common divisor one. This includes a single feature with unit weight. For each pair include $`h`$ from zero through $`6\max(i,j)`$. Sort by $`(i+j,i,j,h)`$. The grid contains 224 settings. For each, consider all six permutations. There are 1,344 choices and 1,341 distinct action sequences on the training data.

---

## Which settings did training select?

Minimize the training errors over permutations for each setting. If there is a tie, prefer the identity, then the first in dictionary order of the three outputs for inputs −1, 0, +1. For example, the constant setting ties under the identity and the sign reversal because the middle symbol is the only one used. At setting 15 the two best assignments are $`(-1,1,0)`$ and $`(0,-1,1)`$. Each has 1,915 errors. Use the first. For a tie between settings choose the lowest index.

| Training criterion | Index and weights with threshold | Errors | Integer limit from G2 |
|---|---|---:|---:|
| Minimum $`D`$, called A | 85, (3, 1, 18) | 536 | 1,371 |
| Minimum $`V`$, called B | 46, (2, 1, 11) | 570 | 1,452 |
| Maximum $`I`$ | 85, (3, 1, 18) | 536 | 1,371 |
| Minimum $`E`$ | 85, (3, 1, 18) | 536 | 1,371 |

All four have unique winning settings and use the identity. Both before and after the simple cap the minimum integer limit also occurs only at 85. The values of $`D,V,I`$ in nats, rounded to six decimals, are 0.528177, 0.795534, 0.257070 for A and 0.559271, 0.727841, 0.242013 for B. Allowing different raw symbols to select the same action still gives the same winning rule as A. We checked all 27 maps from three symbols to three actions at every setting.

**This settles the primary comparison.** Once fitted, A and the rule that minimizes exact errors are the same function. Their action sequences, errors and paths agree at all starts in all three tests. This is a useful implementation check. Their agreement cannot test whether the two criteria would predict the same order for two different rules.

---

## The two orders can disagree

Compare all $`224\times223/2=24{,}976`$ unordered pairs of settings on training. Use the capped integer bound and the exact error after a best assignment. There are 17,975 strict agreements, 546 strict reversals, 6,436 ties only in the bound, 11 only in error and 8 in both. These comparisons reuse the same data. The count of reversals is not a probability on future tasks.

Look at settings 84 and 45. Each uses the identity. Their limits are 1,400 and 1,429 respectively, both below the cap. The first makes $`216+216+51+51+15+15=564`$ errors. The second makes $`257+257+23+23=560`$. The first sends 30 commands with the opposite sign. The second sends none. This is a retrospective example from the complete comparison.

![All 224 settings and a strict reversal between settings 84 and 45.](../assets/figures/readout-grid.png)

[![Zoom in](../assets/zoom.svg)](https://raw.githubusercontent.com/sepahead/pid-rs/main/assets/figures/readout-grid.png) All 224 settings and a strict reversal between settings 84 and 45. [Original figure](../audit/research/spiking-readout/figures/readout-grid.svg)

The horizontal axis counts training disagreements after the best assignment. The vertical axis gives the upper limit from project result G2, rounded down and capped. Repeated points can coincide. A reversed sign is an acceleration opposite to the teacher’s request. A reversal of order compares two settings. [Values](../audit/research/spiking-readout/results/ranks.json) · [Drawing](../audit/research/spiking-readout/figures/draw.py)

---

## Why a smaller upper limit can give a worse optimum

This constructed example tests a general inference. It is separate from the simulated data. Take ten decisions with the two feature pairs $`(p,q)=(-1,0)`$ and $`(1,0)`$. One spike in the second or first cell, respectively, and zero elsewhere gives these inputs. We need no assumption that the simulated controller produced them.

| First feature | Negative teacher | Zero teacher | Positive teacher |
|---|---:|---:|---:|
| −1 | 2 | 0 | 1 |
| +1 | 2 | 0 | 5 |

If $`i\le h`$ the raw rule is constant zero. Otherwise the raw symbols are −1 and +1. Direct enumeration gives 198 constant and 26 separating settings. Alternatively, each allowed pair $`(i,j)`$ contributes exactly $`i`$ separating thresholds. For $`i=1,2,3,4`$ there are respectively 5, 2, 3 and 2 choices of $`j`$. This gives $`5+4+9+8=26`$. The constant zero rule is counted only in the first group.

**The assignment matters.** A constant zero would miss all ten teacher actions. Assign its one used symbol to +1. This keeps six and gives the wrong sign four times. Assigning the two separate rows to −1 and +1 keeps $`2+5=7`$, hence three errors. No row could contribute more. Over all settings with their six possible assignments, each constant pair of final labels occurs $`198\times2=396`$ times. Each of the six ordered pairs of different labels occurs 26 times. These are exactly the nine label pairs in the finite proof.

For a constant, the row count is ten. The two positive column totals are four and six. Each union has count ten. Thus

```math
 P_{\rm constant}=(10/4)^4(10/6)^6
 =9765625/11664,\qquad 4^4\le P_{\rm constant}<4^5 .
```

For a split, the row counts are three and seven. In row order the occupied cells have union counts $`3+4-2=5`$, $`3+6-1=8`$, $`7+4-2=9`$ and $`7+6-5=8`$. Substitute them to obtain

```math
\begin{aligned}
 P_{\rm split}&=(25/12)^2(64/18)(81/28)^2(64/42)^5\\
              &=2621440000/2470629,\qquad 4^5\le P_{\rm split}<4^6 .
\end{aligned}
```

The simple cap is six. The smaller product and the smaller integer limit both select a constant. It makes **four errors instead of three**. Both limits are valid. A looser guarantee for one rule can hide its better actual performance.

---

## When can a rounding step or a label change hide errors?

Two further cases identify different mistakes. In the first, replace the rows of negative and positive counts by (2,1) and (1,2). The constant and split products are $`64`$ and $`(6400/729)^2`$. They follow from row and column totals three in the split, with union counts four on the diagonal and five elsewhere. The products give the same integer limit of three, while the actual errors are three and two. Thus rounding can also hide a strict difference in the products.

In the second case, the two nonzero labels agree perfectly on three cases each. Swap the teacher signs on another six cases. A newly chosen assignment fits every case in each table, so $`D=0`$ in both. The assignment learned on the first table gets every new case wrong. The [three calculations](../audit/research/spiking-readout/results/adverse.json) exclude a guarantee for frozen labels on new cases with familiar symbols but a changed relation between labels.

---

## What changes during a gap?

We tested three conditions separately. Decision 1 uses the initial reading at step 0. In general decision $`t`$, from 1 through 300, uses the observation at step $`t-1`$. Score the body at the end of step $`t`$. There is no delay in simulated body time while the controller computes.

1. With **no gap**, all 300 decisions use the reported position and velocity.
2. With a **sensor gap**, the sensor withholds measurements at steps 40–49, 110–119 and 180–189, endpoints included. A filter that estimates the state predicts through the first four missing readings. We hide these predictions from every rule. The fifth miss deletes the track. The next measurement after each block starts a new track.
3. With a **controller gap**, the sensor and filter continue as usual. The controller hides the same 30 readings internally before the policy and the neural encoder can use them.

Both gaps force zero current and zero acceleration on decisions 41–50, 111–120 and 181–190. Keep the neural state. The body coasts. Even during forced zero input, the neural counts can be positive. On A's own paths, 24 of 360 skipped decisions in the sensor test and 26 of 360 in the controller test reported spikes. Each test recorded 28 spikes on those steps. The program computes the features, then forces zero instead of using those features to choose an acceleration. The previous stimulation can still affect later spikes. We include all steps in position loss. We exclude only these forced decisions from imitation.

---

## Why these are different tests

The sensor supplies the exact simulated state on available steps. No offset or noise is drawn. The [CREBAIN filter](https://github.com/sepahead/crebain/blob/89ef72fe93ef155a39794dee6f580e0a23848308/src-tauri/src/sensor_fusion.rs) uses a specified position variance of 0.01 square metres as a weight. An ordinary update uses position only. Starting a track **also supplies the exact current velocity**. The assigned initial velocity variance is 400 squared metres per squared second. These filter settings are not measured sensor errors.

Here is the scalar check for east motion. North and vertical residuals are zero. Let $`x,v`$ be the state estimate. Let $`A_x`$ be the position variance, $`C`$ the covariance of position and velocity and $`A_v`$ the velocity variance in the filter. They use square metres, square metres per second and square metres per second squared, respectively. Initialize them to $`0.01,0,400`$. Let $`\delta=0.02`$ seconds. Use a constant-velocity prediction. Variance of the sum of position and time times velocity gives the first entry below. Add the configured process variances 0.002 and 0.02 to the two diagonal entries. Superscript $`-`$ denotes a prediction before the new measurement.

```math
\begin{aligned}
 x^-&=x+\delta v,\qquad v^-=v,\\
 A_x^-&=A_x+2\delta C+\delta^2 A_v+0.002,\\
 C^-&=C+\delta A_v,\qquad A_v^-=A_v+0.02.
\end{aligned}
```

For an accepted measured position $`y`$, the residual is $`e=y-x^-`$. Its assigned variance is $`S=A_x^-+0.01`$. The two corrections multiply $`e`$ by the corresponding covariance divided by $`S`$. Subtract the outer product of those covariances divided by $`S`$ from the predicted covariance matrix. For example $`A_x^--(A_x^-)^2/S=0.01 A_x^-/S`$. The new entries are

```math
\begin{aligned}
 x&=x^-+A_x^-e/S,\quad v=v^-+C^-e/S,\\
 A_x&=0.01 A_x^-/S,\quad C=0.01 C^-/S,\quad A_v=A_v^--(C^-)^2/S .
\end{aligned}
```

The [separate calculation](../audit/research/spiking-readout/filter_check.py) checks each accepted update, including $`e^2/S<11.345`$ in this run. The two inactive axes still contribute their variances but zero residual. The threshold is part of this filter. These deterministic paths give no probability of a false alarm.

---

## Why does the velocity estimate change?

For the teacher starting at −8 metres and −0.5 metres per second, the first prediction is −8.01 metres. The measurement is −8.0096. Thus $`e=0.0004`$ metres and $`S=0.01+0.02^2\times400+0.002+0.01=0.182`$ square metres. This illustrates why reported velocity can differ from true velocity after acceleration.

At step 39 the true velocity is 1.06 metres per second and the reported velocity is about 0.480. Step 40 still applies the previous decision. At step 50 both gap tests have the same true state. The new track after sensor loss reports the true velocity 1.10. The uninterrupted filter under the controller gap reports about 0.786. Decision 51 can use the different estimates. The teacher commands in this example first differ at decision 98.

![The two tests withhold the same ten inputs but use different velocity estimates after the first gap.](../assets/figures/readout-gap.png)

[![Zoom in](../assets/zoom.svg)](https://raw.githubusercontent.com/sepahead/pid-rs/main/assets/figures/readout-gap.png) The two tests withhold the same ten inputs but use different velocity estimates after the first gap. [Original figure](../audit/research/spiking-readout/figures/readout-gap.svg)

The teacher controls both CREBAIN paths. Positive velocity is east. Neither rule sees any of the ten withheld observations. The new track at step 50 uses both true components in this simulator. A fresh velocity estimate changes the comparison. The plotted example comes from the pid-rs study. [Values](../audit/research/spiking-readout/results/evaluation.jsonl.xz) · [Drawing](../audit/research/spiking-readout/figures/draw.py)

The contrast includes the loss of measurements, the filter restart and its exact velocity input. These data cannot isolate a benefit from deletion alone. The tests impose missing observations. They provide no information about wireless packet loss, the frequency of sensor failures or a real sensor's ability to supply exact velocity.

---

## What do other rules do on the same starts?

We fitted the rules on the complete training grid before evaluation. Besides A and B, use the following comparisons.

- **Lookup L** stores the most frequent teacher action for each pair of spike differences. **Eight** uses all eight counts as the key. Both give the overall training mode, zero, for unseen keys. Resolve all majority ties in the order 0, −1, +1. The unrestricted three-symbol mapping uses the same convention.
- **Sign** uses the sign of the sum of the two differences, with zero at equality. **Zero** always sends zero. The training mode also gives zero, so those two policies agree.
- The **teacher** reads the estimates directly. The **continuous rule** clips the teacher's unrounded acceleration to the interval from −2 to +2 metres per second squared. This allows other accelerations. It has no three-action imitation score.
- The **observer** starts with the reported state and uses the known equations of motion to update its own prediction from its own commands, even during gaps. It uses the teacher thresholds on that prediction. On teacher recordings, its prediction can differ from the actual body. Its extra knowledge and memory are part of the comparison.

We executed all 13 rules. Repeated policies do not provide independent observations. For clarity we show one row for A and the other three policies that implement it. We also show one row for zero and the training mode.

---

## Imitation on matched teacher paths

The denominator for the uninterrupted test is $`12\times300=3600`$. Each gap test has $`12\times270=3240`$ available decisions. We do not change the learned labels. As a diagnostic, we also optimized a single permutation on the combined available test rows for each condition. All four permutation-trained rules still prefer the identity in all three conditions. The G2 limits for A are 1,538, 1,370 and 1,409 in the order below. They apply after reassignment. Here the identity attains that optimum.

| Rule | Fit errors | No gap | Sensor gap | Controller gap |
|---|---:|---:|---:|---:|
| A, also exact error, mutual information and unrestricted label map | 536 | 628 | 552 | 576 |
| B | 570 | 626 | 580 | 618 |
| Lookup L | 394 | 594 | 530 | 530 |
| Eight | 342 | 704 | 614 | 666 |
| Sign | 2,474 | 2,488 | 2,202 | 2,222 |
| Zero, also training mode | 976 | 1,008 | 900 | 954 |
| Teacher | 0 | 0 | 0 | 0 |
| Observer | 728 | 724 | 564 | 646 |

A and B disagree with each other at 156, 152 and 140 decisions, respectively. A has fewer errors than B at 4, 6 and 8 starts. They tie at two starts per condition. A difference of two errors on the uninterrupted test does not mean only two commands changed.

---

## How do constant and richer alternatives compare?

**Class imbalance matters.** Without gaps there are 504 negative, 2,592 zero and 504 positive teacher actions. A makes 284, 60 and 284 errors by class. B makes 313, 0 and 313. The average of the three class error rates for A is $`(284/504+60/2592+284/504)/3=0.3834`$ to four decimals. For B it is 0.4140. With equal weight per decision B wins by two errors. With equal weight per class A wins. Neither choice fixes the costs of actual motion.

**More inputs can give a worse estimate.** L stores 299 keys, 62 seen once. Eight stores 918, 430 seen once. The longer key helps on training but hurts on all three tests. On the uninterrupted test L makes 512 errors in 3,462 cases with familiar keys and 82 in 138 cases with new keys. Eight makes 460 in 3,098 and 244 in 502 respectively. Their familiar subsets differ. These numbers establish the effect of using the two complete rules, without isolating one cause of the change. The eight counts as inputs contain enough data to compute L. The stored majority actions alone need not. This comparison tests a fitting rule with a default for sparse data. It cannot show that retaining more information is harmful in general.

| Teacher paths | Distinct pair keys, new keys | Cases with new pair | Distinct eight-count keys, new keys | Cases with new eight-count key |
|---|---:|---:|---:|---:|
| No gap | 269, 46 | 138 | 901, 344 | 502 |
| Sensor gap | 259, 44 | 106 | 827, 312 | 452 |
| Controller gap | 267, 48 | 128 | 884, 349 | 498 |

---

## What if a wrong sign costs more?

This calculation is retrospective. Use only commands on matched teacher paths. A **miss** requests zero instead of a nonzero acceleration. An **extra command** requests a nonzero acceleration instead of zero. A **wrong sign** means both commands are nonzero and point in opposite directions. A correct action has zero cost. These definitions concern accelerations, even if the body is already moving.

The next table lists the three counts in that order. For example, with no gaps, A has 271 misses in each direction, 30 extra commands of each sign and 13 commands of each wrong sign. The total is $`542+60+26=628`$.

| Condition | A | B | Lookup L |
|---|---:|---:|---:|
| No gap | 542, 60, 26 | 626, 0, 0 | 484, 98, 12 |
| Sensor gap | 482, 58, 12 | 572, 8, 0 | 434, 86, 10 |
| Controller gap | 522, 44, 10 | 612, 6, 0 | 454, 68, 8 |

Let $`m,f,r`$ be the respective nonnegative real costs of a miss, an extra command and a wrong sign. Assume these add over decisions. They can differ by condition but must be common to the rules being compared. This model omits the sequence of errors, the current speed and any later consequences. The simulator does not tell us the correct prices.

### First give misses and extra commands unit cost

When $`m=f=1`$, A and B cost $`602+26r`$ and 626 without gaps. They tie when $`26r=24`$, or $`r=12/13`$. Similarly $`540+12r=580`$ gives $`10/3`$ in the sensor test, and $`566+10r=618`$ gives $`26/5`$ in the controller test. A costs less than B only below the corresponding threshold.

Lookup L costs $`582+12r`$, $`520+10r`$ and $`522+8r`$. Its constant and slope are both smaller than A's in each test. It beats A at **every nonnegative wrong-sign price in this comparison**. This depends on the equal prices for the first two errors. For example, without gaps L issues 98 extra commands and A issues 60.

---

## A result that does not require equal prices

**Project result for the three observed tables.** Assume $`r\ge m`$ and at least one price is positive. For any one of the three conditions, at least one of B and L costs strictly less than A. The same holds for any weighted sum of the conditions with nonnegative weights, if at least one positively weighted condition has a nonzero price. Each condition must use its full set of starts with the stated equal case weights.

**Proof.** Denote the three costs by $`C_A,C_B,C_L`$. Multiply each of the three counts by its price and add. Let $`d=r-m\ge0`$. We can use the same test in every condition. Calculate $`18C_A-7C_B-11C_L`$. The coefficients 7 and 11 are convenient integers, not observed frequencies. Here is how to obtain them. Give L a fraction $`w`$ of an arithmetic average of L and B. The remaining fraction $`1-w`$ belongs to B. To make the average cheaper than A for all permitted prices, it suffices to make each coefficient of $`m,f,d`$ smaller. Compare these coefficients after writing $`r=m+d`$.

For example, the sensor test requires $`572(1-w)+444w<494`$ for the coefficient of $`m`$. Thus $`w>78/128=39/64`$. The no-gap test requires $`98w<60`$ for $`f`$, hence $`w<30/49`$. The fraction $`11/18`$ lies strictly inside these two limits. Substitution checks all nine requirements.

| Condition | Coefficient of $`m`$ | Coefficient of $`f`$ | Coefficient of $`d`$ |
|---|---:|---:|---:|
| No gap | 386 | 2 | 336 |
| Sensor gap | 4 | 42 | 106 |
| Controller gap | 210 | 2 | 92 |

For the smallest sensor-test coefficient, $`18(482+12)-7(572)-11(434+10)=4`$. Every entry is strictly positive. Therefore $`18C_A>7C_B+11C_L`$. If both alternatives cost at least $`C_A`$, the right side would be at least $`18C_A`$, a contradiction. Adding the strict inequalities with the stated weights proves the pooled claim. Dividing each table by its number of cases simply changes these weights. The averaging step proves an inequality. There is no need to switch rules at random.

The cheaper alternative need not be the same in each condition. The conclusion also permits unequal prices for the two directions of each error if we use their arithmetic mean and those means satisfy the assumptions. This follows because every corresponding pair of counts has equal size in these complete tables. The [count check](../audit/research/spiking-readout/loss/compare.py) tests that symmetry explicitly.

---

## When the conclusion fails

- **One start.** At −4 metres and −0.5 metres per second with the controller gap, equal prices give 47 errors for A, 48 for B and 51 for L out of 270. At −4 metres and +0.5 metres per second without gaps, prices $`(3,2,4)`$ give costs 151, 153 and 159. Arbitrary weights on starts can therefore invalidate the result.
- **An inexpensive wrong sign.** In the sensor test the two strict comparisons for A are $`482m+58f+12r<434m+86f+10r`$ and $`482m+58f+12r<572m+8f`$. Rearrangement gives

```math
 \frac{48m+2r}{28}< f <\frac{90m-12r}{50}.
```

There is such an $`f`$ exactly when $`2400m+100r<2520m-336r`$, or $`109r<30m`$. At prices $`(8,14,1)`$, A, B and L cost 4,680, 4,688 and 4,686. At $`(109,189,30)`$ all three tie. This is a mathematical exception. We know of no physical reason here to value an opposite acceleration at only one eighth of a miss.

![Three regions of lowest imitation cost during sensor loss. The rule selected by the bound wins only in a narrow region.](../assets/figures/readout-prices.png)

[![Zoom in](../assets/zoom.svg)](https://raw.githubusercontent.com/sepahead/pid-rs/main/assets/figures/readout-prices.png) Three regions of lowest imitation cost during sensor loss. The rule selected by the bound wins only in a narrow region. [Original figure](../audit/research/spiking-readout/figures/readout-prices.svg)

The pid-rs comparison fixes one missed acceleration at unit cost and varies two other prices. It uses 3,240 teacher decisions. A minimizes the training sum of the two informative unique parts. B minimizes variation of information. L uses the pair lookup. The open circle divides prices (8, 14, 1) by eight. The filled circle marks the three-way tie. These prices have no measured physical unit. [Values](../audit/research/spiking-readout/results/metrics.json) · [Drawing](../audit/research/spiking-readout/figures/draw.py)

---

## How far can we weaken the price assumption?

For fixed prices across all conditions, the same threshold $`109r<30m`$ is necessary for A to be strictly cheapest in **any** nonempty nonnegative combination of these conditions. It is also sufficient for some combination and some $`f`$, since the sensor condition alone then works. This second statement concerns existence. It does not assert a strict win for a given $`f`$.

To check necessity, use nonnegative weights $`w_1,w_2,w_3`$ in table order, with at least one positive. Write $`C_A-C_L=U-Tf`$ and $`C_A-C_B=Sf-G`$ for the pooled differences. Define $`U,T,S,G`$ by summing the following entries after multiplying each row by its weight.

| Condition | $`U`$ | $`T`$ | $`S`$ | $`G`$ |
|---|---:|---:|---:|---:|
| No gap | $`58m+14r`$ | 38 | 60 | $`84m-26r`$ |
| Sensor gap | $`48m+2r`$ | 28 | 50 | $`90m-12r`$ |
| Controller gap | $`68m+2r`$ | 24 | 38 | $`90m-10r`$ |

Both $`T`$ and $`S`$ are positive. Two strict wins require $`U/T<f<G/S`$. Hence $`US-GT<0`$. Expand by weights. The coefficient of $`w_1^2`$ is $`60(58m+14r)-38(84m-26r)=288m+1828r`$. For a mixed product use both orders. For instance the coefficient of $`w_1w_2`$ is

```math
 50(58m+14r)+60(48m+2r)-28(84m-26r)-38(90m-12r)=8m+2004r.
```

Here are all six coefficients, checked by [a second expansion from the action counts](../audit/research/spiking-readout/limits.py).

| Weight product | Coefficient of $`m`$ | Coefficient of $`r`$ |
|---|---:|---:|
| $`w_1^2`$ | 288 | 1,828 |
| $`w_2^2`$ | −120 | 436 |
| $`w_3^2`$ | 424 | 316 |
| $`w_1w_2`$ | 8 | 2,004 |
| $`w_1w_3`$ | 848 | 1,656 |
| $`w_2w_3`$ | 544 | 744 |

The only possibly negative term is $`w_2^2(436r-120m)`$. It is negative only for positive sensor weight and $`109r<30m`$. This proves necessity. Neither a real flight cost nor a causal benefit follows from this arithmetic.

---

## Can the choice change if an outage changes the price of an error?

**Yes. What a competitor knows also matters.** So far an error has had either a common price across conditions or a wrong-sign price at least as large as the miss price. Suppose a missed acceleration is particularly costly when the sensor fails. Suppose an extra command matters more in normal operation. Would A now be the cheapest rule over the three conditions together? Can it still win if a competitor can prepare for a known outage?

This is a new calculation in pid-rs on the same nine measured error triples. It is an analysis of possible prices after the test. The simulation provided counts. It supplied no physical prices, frequency of outages or warning system.

### One fixed rule for all three conditions

In each condition, an error price multiplies the number of errors of that kind on the matched teacher paths. Give the same price to the same error for all methods. Add costs across conditions. Keep equal weights on the starts within a condition. Let the following triples be nonnegative real numbers in the same cost unit. Read each triple in the order miss, extra acceleration, opposite sign.

- $`(a,b,c)`$ applies without gaps.
- $`(m,f,r)`$ applies during the sensor-gap test, including all its scored steps.
- $`(u,v,w)`$ applies during the controller-gap test.

The notation here is local to this calculation. Include any condition weight **once** in its three prices. In particular, if the aim is the sum of three mean costs, divide the three triples by 3,600, 3,240 and 3,240 respectively before using them here. The cost of the same error may then differ between conditions even when the underlying price is the same. A condition with weight zero has a zero effective price triple.

---

## Who pays less at the stated prices?

Use $`X`$ for the total cost of A minus the total cost of B. Use $`Y`$ for A minus L. A beats both fixed alternatives strictly when $`X<0`$ and $`Y<0`$. Subtract the counts in the [table of errors](https://github.com/sepahead/pid-rs/blob/main/audit/research/spiking-readout/RESULTS.md#what-if-a-wrong-sign-costs-more).

| Contribution | To $`X`$ | To $`Y`$ |
|---|---:|---:|
| No gap | $`-84a+60b+26c`$ | $`58a-38b+14c`$ |
| Sensor gap | $`-90m+50f+12r`$ | $`48m-28f+2r`$ |
| Controller gap | $`-90u+38v+10w`$ | $`68u-24v+2w`$ |

**An example.** Use the three triples $`(1,22,1),(15,1,5),(1,1,1)`$. Each price is positive. For example, on the sensor test A costs $`482\cdot15+58\cdot1+12\cdot5=7348`$. Here are all the totals.

| Test | A | B | L |
|---|---:|---:|---:|
| No gap | 1,888 | 626 | 2,652 |
| Sensor gap | 7,348 | 8,588 | 6,646 |
| Controller gap | 576 | 618 | 530 |
| Sum | **9,812** | 9,832 | 9,828 |

A loses to at least one alternative in **every** condition. Yet it beats each fixed alternative in total. The price choices are part of the example. With the earlier proposed prices $`(1,28,1),(20,1,10),(1,1,1)`$ the totals are 12,642, 12,692 and 12,636. The claim of a win for A there was a calculation error. L is cheaper by six. Both examples are in the [checks](../audit/research/spiking-readout/mix/controls.json).

---

## Why the denominator can change the answer

Use the same prices and choose **one rule**. Is each recorded decision equally important, or is each test equally important regardless of how many decisions were available?

- **All available decisions together.** Divide each sum by the common total $`3600+3240+3240=10080`$. A is cheapest.
- **An equal chance of each test, then an equal chance of each available decision in it.** Divide each row by its own number of decisions. Add the three means and divide by three. To compare the answers without rounding, multiply all three results by $`3\cdot32400`$. This multiplies the first row by nine and each other row by ten. The comparison becomes $`9\cdot1888+10(7348+576)=96232`$ for A, 97,694 for B and 95,628 for L. **L is cheapest.** Both comparisons omit the 30 forced actions per gap episode.

Here is the whole interval for this example. Give both gap tests weight one on their totals. Let $`h\ge0`$ be the weight on the uninterrupted total. The differences become $`X=1262h-1282`$ and $`Y=748-764h`$. The two must be negative, so A wins exactly when

```math
 \frac{748}{764}=\frac{187}{191}< h <\frac{641}{631}=\frac{1282}{1262}.
```

At the left endpoint A ties L. At the right endpoint A ties B. Adding totals gives $`h=1`$. Giving equal weight to the three means gives $`h=3240/3600=9/10`$. Both questions are meaningful. Decide which one the task requires before examining the answer. The simulation does not estimate how often each condition will occur. [Check both calculations from the nine tables](../audit/research/spiking-readout/mix/units.py)

---

## Which sensor prices allow a strict win?

**Exact test when the other prices are free.** Fix the three effective sensor prices $`m,f,r`$. There exist some nonnegative effective prices in the two other conditions for which A beats both fixed alternatives if and only if

```math
 110f+288r<270m,\qquad 274f+432r<594m.
```

This is an existence result. For specified prices in **all** conditions, simply add the two columns of differences. The existence test by itself does not predict the result at those prices.

**Proof of necessity.** We need two negative sums. Any positive combination of them must be negative too. Choose one combination that removes the price $`b`$ of an extra command without gaps. Its coefficients are 60 and −38. Since $`19\cdot60=30\cdot38`$, use 19 and 30. Next remove the miss price $`a`$. Since $`29\cdot84=42\cdot58`$, use 29 and 42. Direct substitution gives

```math
\begin{aligned}
19X+30Y={}&144a+914c-270m+110f+288r\\
          &+330u+2v+250w,\\
29X+42Y={}&144b+1342c-594m+274f+432r\\
          &+246u+94v+374w .
\end{aligned}
```

Only sensor terms can make either expression negative. Their two strict inequalities are exactly the stated test.

**Proof of sufficiency.** Let $`d=-90m+50f+12r`$ and $`e=48m-28f+2r`$ be the two sensor contributions. The test says $`19d+30e<0`$ and $`29d+42e<0`$. Set all remaining prices to zero, except as follows.

1. If both $`d,e`$ are negative, stop. The sensor condition alone gives a strict win.
2. If $`d\ge0`$, then $`e<0`$. Choose the no-gap miss price $`a`$ strictly between $`d/84`$ and $`-e/58`$. This interval exists because $`58d+84e<0`$. Then $`X=d-84a<0`$ and $`Y=e+58a<0`$.
3. If $`e\ge0`$, then $`d<0`$. Choose the no-gap extra price $`b`$ strictly between $`e/38`$ and $`-d/60`$. This interval exists because $`38d+60e<0`$. Then $`X=d+60b<0`$ and $`Y=e-38b<0`$.

These cases exhaust the possibilities. The midpoints in cases 2 and 3 have denominators $`2\cdot84\cdot58=9744`$ and $`2\cdot38\cdot60=4560`$ before reduction for integer inputs. This explains the two scale factors in the [formal construction](../audit/research/spiking-readout/mix/MixProof.lean). A zero sensor weight or a zero miss price precludes a strict win.

---

## How expensive can reversal be?

If $`16r\ge15m`$, the first expression for $`19X+30Y`$ is nonnegative, since $`288r-270m=18(16r-15m)`$. A cannot strictly beat both. If it is at least as good as both, $`X,Y\le0`$ force $`X=Y=0`$ and every nonnegative term must vanish. Only $`b,m,r`$ may be nonzero. We must have $`16r=15m`$. Inserting this in $`60b-90m+12r=0`$ gives $`16b=21m`$. Conversely these values give equality of all three costs. This includes all prices zero. The prices above already include any weights. For equal weights on condition means the corresponding original no-gap extra price must instead be $`(21/16)(3600/3240)=35/24`$ times the original sensor miss price.

The ratio $`15/16`$ is exact when $`f`$ and the other prices are free. For $`16r<15m`$, set $`b=21m/16`$, with all prices except $`b,m,r`$ zero. The positive gap $`\delta=15m/16-r`$ gives $`X=-12\delta`$ and $`Y=-2\delta`$. For instance, $`b=21,m=16,r=14`$ gives totals 9,140, 9,152 and 9,142. Changing 14 to 15 makes all three totals 9,152. If $`r>0`$ and all prices must be positive, add the same small $`\epsilon>0`$ to each of $`a,c,f,u,v,w`$. The two differences change by $`-50\epsilon`$ and $`90\epsilon`$. Choose $`\epsilon<\delta/45`$ to keep both negative.

**Another useful restriction.** Can a wrong sign reasonably cost less than an extra command? If it costs at least as much in each condition, A cannot beat both fixed alternatives. In fact the weaker lower bound of $`28/55`$ times the extra price suffices. Cancel the coefficient of $`m`$ by using $`8\cdot90=15\cdot48`$. This gives

```math
 8X+15Y=198a-90b+418c-20f+126r+300u-56v+110w.
```

The three ratios sufficient to make the price pairs nonnegative are $`90/418,20/126,56/110`$. Their maximum is $`28/55`$. The common lower bound is sharp if we impose **only** this restriction. Take $`m=79,v=165,w=84`$ and all other prices zero. The costs all equal 46,178. A smaller $`w`$ reduces A by ten units per unit decrease, B by zero and L by eight. Thus A wins for every smaller nonnegative $`w`$ on this line. Meeting neither of the two lower bounds does not ensure a win. The full test still applies.

---

## What changes with advance knowledge of sensor loss?

Suppose a competitor can choose between B and L before each test according to whether the **whole run** will have sensor loss. The choice can differ between the sensor condition and the other two combined. It cannot change from step to step. In the example the competitor uses L when the sensor will fail, B otherwise. The total is $`6646+626+618=7890`$. If it knows all three conditions, it can also use L in the controller test and pay $`6646+626+530=7802`$.

**Why the smaller threshold returns.** Apply the expression for $`19X+30Y`$ to just the no-gap and controller conditions. Every coefficient is nonnegative. At least one of B and L costs no more than A on those conditions together. Thus to beat the best competitor with advance knowledge, A must strictly beat both on the sensor test. This requires $`d<0`$ and $`e<0`$ in the notation above. Equivalently,

```math
 (48m+2r)/28 < f < (90m-12r)/50 .
```

The interval exists only if $`109r<30m`$. Conversely, if $`f`$ is in the interval, choose zero prices elsewhere. This proves sufficiency **for some other prices**. This calculation allows different prices by condition. The earlier argument with a common price vector used a different assumption and gave the same numerical threshold. For example, with equal weights on the three totals and common prices, the six coefficients sum to $`1992m+6984r\ge0`$. A strict win is then impossible.

---

## How much does advance knowledge change the answer?

![A can beat both fixed alternatives for some other prices inside the large region. Advance knowledge of the sensor condition reduces the possible region to a thin triangle.](../assets/figures/readout-availability.png)

[![Zoom in](../assets/zoom.svg)](https://raw.githubusercontent.com/sepahead/pid-rs/main/assets/figures/readout-availability.png) A can beat both fixed alternatives for some other prices inside the large region. Advance knowledge of the sensor condition reduces the possible region to a thin triangle. [Original figure](../audit/research/spiking-readout/figures/readout-availability.svg)

A uses the pid-rs bound, B uses variation of information and L looks up the two spike differences. Both axes give sensor-test prices in units of one sensor-test miss. A sloping edge excludes a strict win for the corresponding comparison. The origin in the larger region has positive miss price. The dot uses wrong-sign cost 5/15 and extra cost 1/15. The table uses the original units. The analysis uses the same simulated teacher paths. [Calculation](../audit/research/spiking-readout/mix/calculate.py) · [Exact coordinates and totals](../audit/research/spiking-readout/mix/calculation.json) · [Drawing](../audit/research/spiking-readout/figures/draw.py)

**Implication.** State which failures a device can know before it chooses a rule. Having such a signal changes the alternatives even when it supplies no new neural feature. Taking the cheaper option after scoring the test data gives a lower bound for this class. It does not show that a device can anticipate failures or select that rule on new recordings. These comparisons concern imitation alone. Direct training on error produced exactly A. The price calculation therefore cannot establish a performance advantage from using a PID.

---

## What happens when the learned rule takes control?

For each episode let $`x_t`$ be the true east position in metres after step $`t`$, with $`t=1,\ldots,300`$. The target is zero. Compute the **root mean square error** by taking the square root of the mean of the 300 squared errors. Then average the 12 episode values with equal weight. If $`R_j`$ is this error for start $`j`$, using positions $`x_{j,t}`$, report

```math
 R_j=\sqrt{\frac{1}{300}\sum_{t=1}^{300} x_{j,t}^{\,2}},
 \qquad \overline R=\frac{1}{12}\sum_{j=1}^{12}R_j .
```

This quantity measures position throughout the run. It is not the final distance. The tests use the same starts across policies. Each policy now receives the estimates for its own path. Compare unrounded errors. Differences up to $`10^{-10}`$ metres count as ties.

| Policy | No gap (m) | Sensor gap (m) | Controller gap (m) |
|---|---:|---:|---:|
| A and its three identical rules | 2.509 | 2.561 | 2.572 |
| B | 2.418 | 2.472 | 2.462 |
| Lookup L | 2.438 | 2.493 | 2.489 |
| Eight | 2.696 | 2.822 | 2.802 |
| Sign | 2.217 | 2.257 | 2.246 |
| Zero and training mode | 4.661 | 4.661 | 4.661 |
| Teacher | 2.209 | 2.252 | 2.239 |
| Observer | 2.304 | 2.337 | 2.337 |
| Continuous rule | 2.192 | 2.226 | 2.220 |

---

## What happens at the twelve starts?

Without a gap, B has two fewer matched errors in total. It imitates better than A at six starts, worse at four and equally well at two. In the feedback test B has smaller position error than A at 10 of 12 starts. With either gap, A has fewer matched errors overall but B has lower position error at all 12 starts. Even the question “did the readout copy the teacher?” depends on the path. On the uninterrupted teacher paths A and L have 628 and 594 disagreements. Comparing each command with what the teacher would have requested on **that policy's own observations** instead gives 1,346 and 2,066. This second comparison uses different inputs for the two rules.

![Rule A has fewer disagreements than B in both gap tests. B has lower position error in all 12 starts in both tests.](../assets/figures/readout-loss.png)

[![Zoom in](../assets/zoom.svg)](https://raw.githubusercontent.com/sepahead/pid-rs/main/assets/figures/readout-loss.png) Rule A has fewer disagreements than B in both gap tests. B has lower position error in all 12 starts in both tests. [Original figure](../audit/research/spiking-readout/figures/readout-loss.svg)

A minimizes the project G2 limit before rounding. B minimizes variation of information. Each row compares two tests. Imitation uses 3,600 available commands with no gap or 3,240 with a gap. Position uses 300 steps per start including coasting. B wins counts the starts on which B has smaller root mean square position error. The lower panel shows all sensor-gap differences. [Values](../audit/research/spiking-readout/results/metrics.json) · [Drawing](../audit/research/spiking-readout/figures/draw.py)

---

## Why a low position error is not sufficient either

The sign rule needs no training. Without gaps it disagrees on 2,488 of 3,600 teacher decisions. Yet its mean position error of 2.217 metres is close to the teacher's 2.209. The time series reveals frequent changes of acceleration. The next table uses only uninterrupted feedback runs. For each episode, count different commands on successive steps, excluding any change before step 1. Average absolute acceleration over 300 steps. Take the absolute values of final position and velocity. Average each result over 12 starts.

| Policy | Changes | Mean absolute acceleration (m/s²) | Final distance (m) | Final speed (m/s) |
|---|---:|---:|---:|---:|
| A | 39.50 | 0.728 | 1.519 | 0.747 |
| B | 34.00 | 0.514 | 1.066 | 0.360 |
| Lookup L | 73.83 | 0.487 | 0.637 | 0.387 |
| Eight | 79.00 | 0.412 | 0.804 | 0.553 |
| Sign | 176.33 | 1.476 | 0.334 | 0.160 |
| Zero | 0.00 | 0.000 | 5.000 | 0.500 |
| Teacher | 6.17 | 0.560 | 0.362 | 0.187 |
| Observer | 58.17 | 0.440 | 0.529 | 0.213 |
| Continuous rule | 265.50 | 0.577 | 0.255 | 0.131 |

Changes count any unequal successive commands. A small continuous adjustment counts as one change, just like a switch from −2 to +2. This count does not measure work, energy, wear or safety. No motor model supports those inferences. The [full scores](../audit/research/spiking-readout/results/metrics.json) include the peak absolute position and every start.

---

## How often does the acceleration change?

![Position and command sequence on a single simulated episode for the teacher, the rule selected by the bound and the sign rule.](../assets/figures/readout-motion.png)

[![Zoom in](../assets/zoom.svg)](https://raw.githubusercontent.com/sepahead/pid-rs/main/assets/figures/readout-motion.png) Position and command sequence on a single simulated episode for the teacher, the rule selected by the bound and the sign rule. [Original figure](../audit/research/spiking-readout/figures/readout-motion.svg)

No gaps. The label G2 rule means A, also selected by exact error. The simple sign rule uses the sum of the two spike differences. Each strip records 300 accelerations. A change in sign need not reverse the velocity. This is one path per rule in the pid-rs comparison. [Values](../audit/research/spiking-readout/results/evaluation.jsonl.xz) · [Drawing](../audit/research/spiking-readout/figures/draw.py)

**Recommendation.** Decide whether the application needs a particular action, a position, low command variation or some combination. Compare that outcome with feedback. For copying labels on a known table, solve the matching directly. For a small implementation, test the threshold rule selected for the actual cost and compare a sign rule. If memory permits, test a lookup with an explicit default. No result here establishes the best rule for new initial states or an actual aircraft.

---

## What did the proofs check?

The calculations are deliberately separate.

- The [G2 argument](https://github.com/sepahead/pid-rs/blob/main/reading/labels.md#sharp-bound-on-disagreement-after-relabelling) supplies the general inequality. The new checks here concern other claims.
- The [first Lean statements](../audit/research/spiking-readout/ReadoutChecks.lean) check the nine label pairs in the ten-case example, their ordering, the opposite optima and the three cost thresholds when misses and extra commands cost one. The integer cost expressions also make sense with zero as a multiplier. A ratio with denominator zero does not.
- The [second Lean statements](../audit/research/spiking-readout/loss/LossChecks.lean) check the common weighted inequality, its implication for the cheaper alternative, a necessary condition for a strict win in one condition, the exception and the three-way tie. These use nonnegative integers. Multiplying rational prices by a common positive denominator leaves the order unchanged.
- The [third group](../audit/research/spiking-readout/mix/MixChecks.lean) checks the expansion for common prices, necessary inequalities, explicit choices after scaling, the tie family, the comparison with advance knowledge and the two examples. These statements use nonnegative integers. The [real arithmetic queries](../audit/research/spiking-readout/mix/costs.smt2) check linear conditions separately. They do not prove the expansion in products of varying weights. The [comparison of means](../audit/research/spiking-readout/mix/units.py) uses the recorded tables and exact fractions.
- [Integer queries](../audit/research/spiking-readout/costs.smt2) and [real queries](../audit/research/spiking-readout/loss/costs.smt2) give separate tests for Z3 and cvc5. The displayed expansions prove the pooled claims for real prices. The [finite check](../audit/research/spiking-readout/limits.py) connects the 224 settings to the nine label pairs and checks polynomial coefficients. [Additional Lean checks](../audit/research/result-map/decisions/REPLAY.md) prove the grid counts, both classes of settings at these two inputs, their opposite optima and the averaging example. The logarithm step, full sorting procedure and multiplicities of renamed outputs remain outside these proofs.
- No proof establishes the simulator, Python implementation, physical utility, fitted ranking on unseen states or fidelity to biology. The steps that turn recordings into counts and assign a meaning to each error remain scientific and software assumptions. See [the review](../audit/research/spiking-readout/REVIEW.md).

---

## Rust implementation and computational cost

This is an offline study. [The training program](../audit/research/spiking-readout/train.py) and [the control rule](../audit/research/spiking-readout/model.py) use Python. CREBAIN supplies Rust simulation programs. The [pid-rs Rust client](../audit/research/partition-agreement/read.rs) checks categorical MGW values after collection. It is not part of a live command path. There is no public pid-rs controller trainer or real-time scheduling guarantee.

At [the pinned release build source](https://github.com/sepahead/pid-rs/tree/ffb2168bca9fc6683349d9621639403dee51800f/crates/pid-core) we used `pid_core::stable::categorical::discrete_sxpid2` with default features and no additional feature gate. For each case the client expands integer counts to three one-column arrays with $`n`$ rows each. The two sources have three possible symbols each. The target is constant in one check. In the other it assigns a distinct integer to every occupied pair. The occupied support contains 3, 5, 7 or 9 triples here. A uses nine and B uses seven on the training data. Compare the informative shared, first unique, second unique and combined-only parts. For an occupied cell their logarithm arguments are $`n/u,u/a,u/b,ab/(cu)`$, respectively. The last follows by removing the other three terms from $`-\ln(c/n)`$.

There are 224 training tables and four diagnostic tables per test condition, including repeats. For all 236, check counts, support, labels and both targets. The [compiled results](../audit/research/spiking-readout/results/components.txt) agree with a [separate decimal calculation](../audit/research/spiking-readout/compiled.py) to within the specified $`10^{-11}`$ nats. The largest absolute difference for a single informative component compared with the decimal calculation was about $`2.22\times10^{-16}`$ nats. The largest observed absolute difference when also comparing the sum of unique terms with the training program's floating-point value was about $`3.33\times10^{-16}`$ nats. This is a finite comparison in binary64, the usual 64-bit floating-point format. It is not a certified bound on other tables.

---

## What must be stored during and after training?

For fixed widths, count expansion needs storage and time proportional to $`n`$. With $`s`$ occupied triples, ordered counting takes at most order $`n\log(n+1)`$ comparisons and the event scans at most order $`s^2`$ work. This study uses only 3,600 or 3,240 rows per table. See the [resource reference](../RUST_IMPLEMENTATION_AND_COST.md) for the public limits. The client rejects empty input and duplicate identifiers. The Python check requires all 236 cases in order. A failed check or timeout stops the corresponding attempt. The [external record](../audit/research/spiking-readout/REVIEW.md) accounts for total time and storage separately. It has no statistical early stopping or resampling.

Let $`g`$ denote the number of grid settings in this cost calculation. Counting $`n`$ commands at each setting requires at most order $`gn`$ small-integer operations. Each table has nine cells, six assignments and 27 unrestricted maps. Integer powers have up to order $`n\log(n+1)`$ bits before reduction because each count ratio has numerator and denominator at most $`n^2`$ and the exponents sum to $`n`$. Integer multiplication, comparison and reduction therefore have variable cost. The driver retains observations, ranks and per-start results. The 224 settings and 3,600 commands are small enough here to compare exact products without approximating the objectives.

For use after training, A or B requires the eight counts, two differences summed across scales, three rule integers and a fixed action map. L stores 299 entries and a default. Only 158 entries are nonzero. Reflection of both features reverses the action in this table, so 79 pairs of nonzero entries can also be represented by one entry each and a reflection rule. This is a storage observation, not a measured optimized implementation. No comparison matches an exact byte budget. No inference-time or latency measurement is reported.

---

[Previous · Can a reduced command record survive a stale field?](recovery.md) · [Guide](../MATHEMATICAL_RESULTS_GUIDE_CURRENT.md) · [PDF pp. 269–305](../output/pdf/mathematical-results-guide-current.pdf) · [Next · Which simulation changed the command?](worlds.md)
