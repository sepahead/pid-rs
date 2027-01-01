<p align="center"><picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/logo-dark.svg">
  <img alt="pid-rs logo" src="assets/logo-light.svg" width="200">
</picture></p>

<h1 align="center">pid-rs</h1>

Author: **Sepehr Mahmoudian**. See [authorship and citation](AUTHORSHIP.md).

**Which measurements can a system discard and still make the right decision?** A room has sensors for light and motion. Each can help detect whether someone is there. Partial information decomposition (PID) asks how much information the sensors share, how much each supplies alone and how much becomes available only when the system reads them together. **pid-rs** is a safe Rust library with Python bindings. It computes these quantities and mutual information. The studies here test when the distinction matters.

**Which work does pid-rs extend?** The main mathematical work builds on categorical shared exclusions by [Makkeh, Gutknecht and Wibral](https://doi.org/10.1103/PhysRevE.103.032149). The [continuous methods](reading/methods.md) have separate definitions and assumptions. Two other choices appear for comparison. Williams and Beer take the least information the inputs give about each target value and then average. Bertschinger, Rauh, Olbrich, Jost and Ay (BROJA) optimise over distributions that preserve each input's joint table with the target. Direct counts, forecasts and errors test what the additional mathematics changes in practice.

**[Ten applications, ranked](#ten-applications-in-order-of-practical-importance)** · [PID](#what-did-pid-contribute) · [The Wibral method](#what-did-the-wibral-method-contribute) · [New in pid-rs](#what-did-pid-rs-add) · [Why the extra work was needed](#why-add-mathematics-statistics-and-software) · [Other tests](#other-recorded-data-and-simulations) · [Ten mathematical results](#ten-mathematical-results-and-the-decisions-they-support) · [Results guide](MATHEMATICAL_RESULTS_GUIDE_CURRENT.md) · [Rust](#run-the-examples-from-this-revision) · [Python](#python)

- **[Keep the original command record.](#recovering-a-flight-command)** Two different requests can leave the same shortened record. A pid-rs test informed a check on records exported from the CREBAIN simulator. The study introduced the faults after recording. [Two simulated worlds](#how-can-actions-in-one-simulation-affect-another) show why either fixed history can lose distinctions, even with zero information assigned only to the pair. A recorder that knows the input can choose which history to keep.
- **[Test steering after training.](#teaching-a-drone-to-hold-position)** One rule copied a controller with fewer errors. Yet its average position error in the drone simulation was larger at all 12 starts with gaps in sensor readings. A pid-rs bound and direct counting selected that same rule.
- **[Check what a stored forecast preserves.](#rounding-a-forecast-of-neural-activity)** On one zebrafish recording, whole numbers preserved the decision when tenths failed in 51 of 64 comparisons. The reverse happened in three. The pid-rs study traced which inputs became indistinguishable.

**What has been checked?** A formal check may cover one step of a result. An execution checks specific inputs. [What was checked for each statement](audit/research/result-map/SCOPE.md) · [What the counts mean](#what-the-counts-mean)

- **103 selected statements** include 37 theorems, 50 propositions, 5 lemmas and 11 corollaries.
- **87 have a project derivation without a prior-result label**. They include 29 theorems, 44 propositions, 4 lemmas and 10 corollaries. This count does not establish priority.
- **37 carry a formal-check label, 37 carry an execution label and 16 carry both**. The finite-alphabet Lean project separately contains 246 named theorems among 339 declarations, including intermediate steps.

**Is 103 the total?** It is the entire selection. **99 have a project derivation**. Of these, 87 have no prior-result label and 12 also credit earlier work. Of the remaining 4, three are prior results and one is a counterexample about overlapping observations. **The total of distinct results across all reports is unknown.** Several proofs can establish one result. A single theorem can give several bounds. [What else was counted](audit/research/result-map/README.md#how-to-count-the-results) · [Meaning and limits of each claim](audit/research/result-map/SCOPE.md)

[Start with one observation](reading/start.md) · [Foundations](MATHEMATICAL_FOUNDATIONS_2026_11.md) · [All figures and full-size views](reading/figures.md) · [Exact signs](#4-can-a-reader-check-a-reported-sign) · [Continuous data](#continuous-quickstart)

## What worked in applications?

### Ten applications in order of practical importance

Start with the problem in the first column. Follow **How it works** for an example, a comparison and a limit. The question links to the study. A letter and number such as G2 identify a [mathematical statement](audit/research/result-map/README.md). The [light and motion example](#what-does-matching-a-reading-mean) illustrates the method. The [47 robot transfers](#a-worked-example-with-47-robot-transfers) at rank six give a short calculation from real data.

#### What did PID contribute?

Suppose light and motion help a controller detect an occupant. The two readings are **sources**. Occupancy is the **target**, the quantity to explain. **Mutual information** measures how much the readings reduce uncertainty about the target on average.

**Entropy** measures uncertainty before the readings. **Conditional entropy** measures the average uncertainty left after observing them. Their difference is the mutual information.

**Partial information decomposition** asks how to divide that total. For two inputs it has four parts, called **atoms**. One part is shared. Each input has one of its own. The fourth, called **synergy**, is assigned to their joint use. [Williams and Beer](https://arxiv.org/abs/1004.2515v1) gave this framework. Their minimum is one choice for the shared part. The framework alone leaves the four numbers undetermined.

#### What did the Wibral method contribute?

The ten studies draw on the **categorical shared-exclusions method** of [Makkeh, Gutknecht and Wibral (MGW), equations 6–8, 13 and 15](https://arxiv.org/pdf/2002.03356v5). A category is one of a finite set of labels here. A group matches an observation if **all** its readings agree with it. MGW counts a row once if **at least one** group matches.

Take light and motion as separate groups. The light is on and the motion sensor is quiet. In [sixteen constructed cases](#what-does-matching-a-reading-mean), two of the three exact matches have an occupant. Matching either reading gives five occupied cases in fourteen. The two fractions are on opposite sides of one half.

The **surprise** of a match is minus the natural logarithm of its probability, in **nats**. MGW uses the surprise among all rows for the **informative part**. For the **misinformative part**, restrict the calculation to rows with the observed target. For each part, subtract the atoms already assigned to less restrictive match rules. The informative atom minus the misinformative atom is a **signed atom**. It can be negative.

Some studies use only the event to select rows. Studies 2, 5 and 6 use only informative parts to compare two sets of labels. Those parts need no separate target. Other studies use signed atoms. Each row says which step matters.

#### What did pid-rs add?

- **Mathematics.** The project proved a general limit on translation errors from two informative averages. On [47 robot transfers](#a-worked-example-with-47-robot-transfers), the best one-to-one pairing of names misses at most 21 cases. The full table gives 16. The proof matters when only the averages survive.
- **Statistics.** The project compared fitted rules on the same evaluation cases. In the [office fault study](#allowing-faulty-office-sensors) it also averaged over every allowed fault choice. A separate calculation used groups of consecutive readings to examine uncertainty.
- **Software engineering.** The [command recovery test](#recovering-a-flight-command) informed a check against the original simulation log. Separate [arithmetic checks](#checking-a-number-close-to-zero) distinguished four exact zeros from tiny numbers left by rounding. A [four-row example](audit/evidence/workflow-reference-checks-2027-01-01.md) shows how several tests can agree on the wrong sign. Checking the group labels separately left all 930 exact comparisons unchanged. [What does a complete search decide?](#how-do-the-tests-know-the-right-answer)

In each row, **PID** identifies the question, **MGW** identifies the part actually used, and **pid-rs** identifies the project contribution. Some decisions need only a count. **Log loss** is the surprise of the observed outcome under a forecast. A forecast that gives it zero probability incurs infinite loss. Lower mean loss need not mean fewer wrong actions. “New in pid-rs” describes work done here. Scientific priority and a performance record each need separate evidence.

**Limits of the simulations.** [CREBAIN](https://github.com/sepahead/crebain/tree/89ef72fe93ef155a39794dee6f580e0a23848308) simulated the bodies in studies 1 and 2. The [Neuro-Cybernetic Protocol (NCP) software, 2.0 release candidate 8](https://github.com/sepahead/NCP/tree/52716db0f7448b1caf7ddc1bb9ddd788d34f69a0) carried local messages. Both are evolving research software and may contain bugs. The results apply to the stated revisions and tests. No study establishes a general performance record. A repeat with the same code can repeat the same defect. Study 5 used a different connection.

| Problem and inputs | What did the comparison show? | How did PID, MGW and pid-rs contribute? |
|---|---|---|
| **1. [Can a reader recover a requested acceleration?](audit/research/wrist-command/RESULTS.md)** One field in a saved simulator row may be old. A separate test asks which feedback links were active. [How it works](#recovering-a-flight-command) | **Keep complete records.** In 2,520 tests with a possible stale field, a simple check refused 1,062 cases. Checking for unequal copies reduced refusals to 749. Listing all possible requests under the fault model refused 728. In the feedback test, both histories or one side chosen by input gave 10 errors in 40 cases. One fixed side gave 12 or 14. | **PID.** When do readings give the whole answer?<br>**MGW.** Pool records matching any one group of fields. For feedback, measure synergy.<br>**pid-rs.** [J6](audit/research/result-map/SCOPE.md#j6) compares what two explanations must both preserve. [J7](audit/research/result-map/SCOPE.md#j7) gives a minimum code. [J8](audit/research/result-map/SCOPE.md#j8) tests refusal. [G8](audit/evidence/finite-target-copy-mgw-synergy.md) explains zero synergy in the separate feedback test. |
| **2. [Does a better imitation steer better?](audit/research/spiking-readout/RESULTS.md)** Eight simulated neurons help a drone stay near a fixed position. A rule learns to copy a teacher. [How it works](#teaching-a-drone-to-hold-position) | **Better copying, worse steering.** With sensor gaps the rule trained with the pid-rs limit made 552 errors in 3,240 decisions. A rule trained with ordinary entropies made 580. In separate flights their position errors averaged 2.561 versus 2.472 metres. | **PID.** Which distinctions do the teacher and the trained rule share?<br>**MGW.** Use the informative part unique to each set of labels.<br>**pid-rs.** [G2](#1-can-a-reader-recover-the-labels) turns the means into an error limit for training. [G14](audit/research/result-map/SCOPE.md#g14) tests the ranking. [G15](audit/research/result-map/SCOPE.md#g15) compares error costs. Counting selected the same rule here. |
| **3. [What must a sensor send?](audit/research/recorded-imaging/README.md#one-larval-zebrafish)** From two recent readings of brain activity in a fish, predict whether the next signal will be high. [How it works](#rounding-a-forecast-of-neural-activity) | **An extra digit can lose an action.** In 51 of 64 tests, only whole numbers kept the right action for all four pairs. In three, only tenths did. | **PID.** What do the two readings share about the next high signal?<br>**MGW.** The event that matches either reading selects training rows for the stored estimate.<br>**pid-rs.** The study added one count per outcome, rounded the estimate and tested each pair's action. [G13](#2-what-must-a-controller-retain) gives a separate reason to test storage. The fish counts give the result. |
| **4. [How should a controller handle faulty readings?](audit/research/fault-tolerant-shared-exclusions/EXPOSITION.md)** Predict whether anyone is in an office when some of four readings may be wrong. [How it works](#allowing-faulty-office-sensors) | **Better in 39 of 40 tests** of mean log loss against five simple forecasts with imposed faults. Rules using the fault model beat the tested rule in 9 of 16 tests. | **PID.** What can different groups of sensors report in common?<br>**MGW.** Use the union of matches on triples or pairs.<br>**pid-rs.** [J2](#7-which-readings-could-be-genuine) identifies all rows within the allowed number of changes. [J3](MATHEMATICAL_RESULTS_GUIDE_CURRENT.md#how-much-information-does-that-rule-cost) gives the mean gain in log score on clean rows. The project scored fitted forecasts under faults separately. |
| **5. [Did a simulator preserve the spike trains?](audit/research/partition-agreement/README.md)** A simulator sent the firing times of 1,000 cells. Did each channel keep a distinct sequence? [How it works](#checking-the-arrival-of-neural-spikes) | **Many copies, similar totals.** In one four-thread run the totals differed by 30 events. Only 250 different sequences arrived. | **PID.** Do the sent and received records group cases alike?<br>**MGW.** Compare the informative parts for whole sequences or for one millisecond of activity.<br>**pid-rs.** [G2 limits errors after renaming](#1-can-a-reader-recover-the-labels). It improved the limit for activity bits. At four threads it gave no useful limit for whole sequences. Counting exposed the copies. |
| **6. [Can a robot log replace one label with another?](audit/research/partition-agreement/robot/RESULTS.md)** A robot log records what happened and where a part ended up. Can the log omit one field? [How it works](#a-worked-example-with-47-robot-transfers) | **Keep both.** Pairing names one to one missed 16 of 47 transfers. Letting several events predict the same position missed 11. | **PID.** Which distinctions in event and position labels overlap?<br>**MGW.** Measure each label’s surprise beyond that of matching either label.<br>**pid-rs.** [G2](#1-can-a-reader-recover-the-labels) guarantees at most 21 errors after one-to-one pairing. A bound from conditional entropies gives 37. The table gives 16. |
| **7. [Could a displayed tiny number be zero?](audit/research/component-bounds/README.md#recorded-tables-and-results)** Are tiny contributions from light, carbon dioxide and temperature genuine or caused by rounding? [How it works](#checking-a-number-close-to-zero) | **All four disputed values were exactly zero.** They came from room data. The study also checked all 252 signed mean atoms in 12 room and two office tables. | **PID.** Which part of the total might vanish?<br>**MGW.** Subtract one nonnegative part from the other for each atom.<br>**pid-rs.** Counts give an exact test. [C5](#4-can-a-reader-check-a-reported-sign) proves the file case. [A13](#5-when-do-shorter-calculations-decide-the-sign) gives bounds. Three disputed numbers were parts of atoms. One was a signed mean. |
| **8. [Neuron simulation by Shai and colleagues](audit/research/dendritic-stimulus-resolution/README.md)** A simulated neuron receives two groups of inputs. Save their ranges. Does it help to store which group had more inputs? [How it works](#recording-one-more-stimulus-bit) | **It depends on the ranges.** At width 100, the best rule on the full table stayed at 486 correct out of 651. Fitted log loss improved in both tests at that width and worsened in both at width 50. | **PID.** Where does the extra information about firing appear?<br>**MGW.** For ranges 100 inputs wide, four positive terms outweigh the negative one for the bit alone.<br>**pid-rs.** [E2](#6-what-does-an-extra-stimulus-bit-add) bounds the sum of the five absolute values. The project tested prediction by holding out whole input levels. Counts alone give the class scores. |
| **9. [Does an extra sensor improve the forecast?](#occupancy-in-an-office)** Use carbon dioxide with light to detect office occupancy. In a separate room, use motion with light to count people. [How it works](#deciding-whether-to-add-a-sensor) | **The office result reversed.** Adding carbon dioxide to light reduced log loss on an earlier file and raised it on a later one. In the room, motion corrected 149 answers and spoiled five. | **PID.** What do carbon dioxide and motion add to light?<br>**MGW.** In the later office file the carbon dioxide term and synergy nearly cancel.<br>**pid-rs.** [G4](MATHEMATICAL_RESULTS_GUIDE_CURRENT.md#what-does-an-extra-observation-buy) on ideal gain and [G3](MATHEMATICAL_RESULTS_GUIDE_CURRENT.md#what-does-an-extra-observation-buy) on fitting error are classical. The project compared fitted losses. [G5](#does-equal-synergy-imply-equal-value) shows why synergy alone cannot rank sensors. |
| **10. [Storing fewer sensor values](audit/research/source-coupling-compression/EXPOSITION.md)** Keep light and replace two more yes-or-no readings with one bit. Fit a new probability table. [How it works](#reducing-storage-for-a-sensor-pair) | **Check each class.** Mean log loss improved in the office and worsened in the room. Even in the office the loss rose when people were present. | **PID.** Can a fixed total hide a change in its parts?<br>**MGW.** Compare the 18 signed means at the same three input positions before and after decoding.<br>**pid-rs.** [F7](#9-did-recoding-change-the-explanation) bounds the sum of absolute changes from below. The project also compared costs and refitted forecasts. [G3](MATHEMATICAL_RESULTS_GUIDE_CURRENT.md#what-does-an-extra-observation-buy) explains the fitting effect. |

**Why this order?** The first study changed how a working program checks exported commands. The second tested a training objective by letting the trained rule steer a simulated drone. The next studies ask what to store, when a forecast can fail and what to check after transmission. The ranking gives more weight to a repeatable comparison on the same inputs than to a large difference on one recording. It reflects a judgement about practical use. It does not measure statistical significance. [Selection, checks and limits](audit/research/result-map/APPLICATIONS.md)

#### What does matching a reading mean?

<a href="audit/research/result-map/figures/room-match.svg">
<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/figures/dark/room-match-dark.svg">
  <img alt="Light on and no motion gives two occupied cases out of three. Matching at least one of the readings gives five out of fourteen." src="audit/research/result-map/figures/room-match.svg">
</picture>
</a>

<a href="https://raw.githubusercontent.com/sepahead/pid-rs/main/assets/figures/room-match.png"><img src="assets/zoom.svg" alt="Zoom in" width="100" height="28"></a> **One constructed example.** The light is on. The motion sensor is quiet. Two of three exact matches have an occupant. Five of fourteen matches under the MGW rule have one. Call the room occupied above one half and the two answers differ. If missing an occupant costs twice as much as a false alarm, the threshold falls to one third. Now both answers are occupied.

A single bit that says “light on or motion detected” can also give the minimum cost at **both** prices on this table. It cannot recover all four probabilities. [Count all sixteen cases](audit/research/result-map/ROOM.md) and check what happens on a tie.

### Recovering a flight command

**Why keep the original message?** Imagine merging two streams into one spreadsheet. At one instant a column could still contain the previous value. Two copies of the same signal can both be old. A repeated value could also be correct. In this CREBAIN test the name *wrist* denotes one acceleration channel of a simulated drone. The question concerns the requested acceleration before the body responds. There is no moving wrist joint in this test.

**One ambiguity.** A spike is a firing event in a model neuron. On the first three steps of one run only one of the two drive cells fired. Each step lasted 20 milliseconds. In steps 2 and 3 the brake count was five. The contributing drive count fell from four to three. Subtracting the brake count gave requests of −1 and −2 metres per second squared in this example. In step 2 substitute the drive count of three from step 1 for both copies of four. Or in step 3 replace −2 with the request of −1 from step 2. Either edit leaves **5, 3, 3, −1**. Both changes copy values from the preceding step. The test introduced these substitutions after recording. These examples show why the shortened table alone can leave two answers.

**Why the shared event must change.** On clean rows the request alone gives the answer. The inputs needed to compute it also give the answer. An MGW match on either group can therefore give full information on clean rows. That test misses the conflict above.

**What pid-rs added.** Allow arbitrary replacement in at most one specified group. For each pair of possible fault locations, keep the fields that **both** must preserve. Include each location paired with itself. If two originals agree there, each can produce the same report. For any other field, at most one explanation constrains its value. Conversely, producing the same report requires agreement on those common fields.

The recovery theorem J6 uses these intersections as the MGW groups. Every allowed report identifies the request exactly when each match has the same request as the query. Give every possible original positive probability. The average shared information then equals the initial entropy of the request if and only if recovery holds. Near equality can miss a conflict. Checking all pairs gives the exact answer without logarithms.

**Which fields enter the general test?** Both drive cells can fire. The first field now combines the brake count and the first drive cell's count. The next two fields hold the second drive cell's count twice. The last field codes the request as an integer.

To reproduce the code, start with ten times the brake count. Add the first drive count and cap the result at 50. Subtract this first field from 50. Add ten times the second drive count, limited to ten spikes. Cap the result at 100. Subtract 50 and divide by ten to recover the acceleration in metres per second squared. Applying only the final limit gave 256 wrong answers in 640 steps per release.

**What changed.** The simulator now has an [offline export check](https://github.com/sepahead/crebain/blob/9e72281f0f6dd298504c757b8b61243d8f93b325/docs/NATIVE_NCP_SIMULATION.md#export-complete-rows-for-analysis) against the original records. No mixed steps were found there. For a separate design question, suppose only the reduced table and an extra label computed from the request survive. Allow arbitrary replacement in one group. The four choices are the first two fields together, both copies together, the request, or the label. For the specified model neurons, 186 pairs of the first two fields are possible across stimulus plans. Keeping the last five bits of the command number leaves 48 conflicting pairs of rows. Instead, sort the possible command numbers and number them from zero. Keep the remainder when dividing the position by 31. This five-bit code separates different requests in every such pair with 31 labels. Fewer labels cannot suffice. Changing the neuron model or the allowed simultaneous faults requires a new calculation.

**Without a label**, return a request only if every possible explanation agrees. For each of two releases of the neural simulator, the study tried four choices at each of 63 steps on each of ten recorded runs. The fourth choice, to replace only the extra label, leaves the four recorded fields intact. Other substitutions can also write back identical values. Of 2,520 attempts, 1,073 changed a value and 369 changed the requested acceleration. The attempts produced only 120 distinct reports.

On these attempts the simple rule checked agreement with the recomputed request. The second rule also used unequal copies of the drive count to identify an intact request. Listing all possible requests avoided 21 more refusals. Each of these 21 corrections replaced a wrong request. Restricting the possible originals and substitutions to the ten recorded runs and preceding steps reduces 728 refusals to 564. That extra knowledge can fail on a new run. These counts give no estimate of field failure rates. [Commands, codes and counterexamples](audit/research/wrist-command/RESULTS.md) · [Inputs and replay](audit/research/wrist-command/REPLAY.md)

#### How can actions in one simulation affect another?

A **world** here is a simulation with its own bodies and state history. Several bodies in one world suffice to test addresses. The two worlds reuse the same local name. They also provide a test of whether a shared controller can transmit an effect between worlds without physical interaction. In this experiment a speed estimate with direction changes the input to model neurons. Some of those neurons also send commands to the other world.

<a href="audit/research/wrist-command/figures/world-returns.svg">
<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/figures/dark/world-returns-dark.svg">
  <img alt="The east and west simulations have different wrist commands. Removing east feedback changes west requests on eight of ten inputs. Removing west feedback changes east requests on five." src="audit/research/wrist-command/figures/world-returns.svg">
</picture>
</a>

<a href="https://raw.githubusercontent.com/sepahead/pid-rs/main/assets/figures/world-returns.png"><img src="assets/zoom.svg" alt="Zoom in" width="100" height="28"></a> **Trace the path.** A link returns an estimated velocity to the neural controller. With both links active as the reference, disabling the east link changed at least one west request at 114 of 640 steps. Disabling the west link changed east requests at 79. Each pair of bars shows the counts on one input. Each input lasts 64 steps. Two NEST simulator versions agreed. The steps in a run are dependent.

**What to log.** Two trusted on or off settings identify the active links. If only commands remain, can a reader infer both settings? The test gives the reader the input, the simulator version and every possible command history for that input. Give each of ten inputs and four settings per input equal weight. Count one error for a wrong pair of settings.

<a href="audit/research/wrist-command/figures/switch-histories.svg">
<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/figures/dark/switch-histories-dark.svg">
  <img alt="The command histories alone identify all four settings on six inputs. On inputs 01 and 09 even the combined record cannot distinguish any setting." src="audit/research/wrist-command/figures/switch-histories.svg">
</picture>
</a>

<a href="https://raw.githubusercontent.com/sepahead/pid-rs/main/assets/figures/switch-histories.png"><img src="assets/zoom.svg" alt="Zoom in" width="100" height="28"></a> **Read across a row.** The letters compare histories within one group of four. On input 00 use east. On input 03 use west. In 40 cases the best rule using only east gets 12 wrong. West gives 14 errors. Keeping both reduces the minimum to 10. A recorder can choose the side from the input before recording. Among the 1,024 possible tables of such choices, 128 also attain 10. Recording the two trusted switch settings directly gives zero errors.

**Why does PID give zero for information available only together?** In each observed case the settings that match one history form a subset of those matching the other, or the sets coincide. The direction can change. In this table the setting determines each history once the input is fixed. Use the east history and the setting, in that order, as a new target. It gives the same target matches as the setting alone. This satisfies the premise of the [pid-rs identity G8](audit/research/result-map/SCOPE.md#g8) for a target that includes a copy of an input. It explains why **every local MGW synergy is zero**, even though no fixed side preserves all distinctions. Direct counts give the error totals.

**A smaller log.** Two of five commands preserve all distinctions available at the end. Three are needed to see each as soon as possible. [See which fields matter, the negative controls and why this differs from a learned world model](audit/research/wrist-command/FEEDBACK.md). These are tests of a chosen simulation. They give no evidence of improved physical control or learning in imagined environments.

### Teaching a drone to hold position

**Problem.** A teacher uses position and velocity to choose between accelerating east, coasting and accelerating west. Eight simulated neurons receive currents based on the estimates. A **readout** converts their spike counts to one of the three commands. The study trained the readout. The neurons stayed fixed.

**Which part of PID?** Before assigning a command to each output name, compare two lists on the same steps. One list contains the readout symbols and one contains the teacher commands. MGW's **informative** terms measure the surprise of matches without conditioning on a separate target. For each list, subtract the surprise of a match on either list from the surprise of a match on that list alone. Average each difference over steps. The pid-rs bound G2 uses both averages. It limits the fewest disagreements after pairing names one to one. It need not pick the rule with the fewest errors. [G14 gives a ten-observation counterexample](audit/research/result-map/SCOPE.md#g14).

**Test.** On twelve training starts the bound, direct error counting and mutual information all selected the same rule. It made 536 errors in 3,600 training decisions. The bound allowed up to 1,371. A second rule minimized **variation of information**, the sum of the uncertainty remaining about each list after reading the other. On twelve other starts the sensor missed 30 of 300 readings per start. The study scored both rules against the teacher on the same 270 available steps per start. On the other 30 the controller had to coast. The first made 28 fewer errors in total. A lookup fitted to the two spike-count summaries made only 530 errors, fewer than either rule. Missing a command, adding an unnecessary command and choosing the opposite direction can have different costs. A different cost or averaging rule can reverse the ranking.

**Why run the controller?** Each command changes the next position and hence the next input. Each rule controlled its own flight. For each start, the study squared the 300 position errors, averaged them and took the square root. It then averaged this distance over starts. The first rule did worse at every start. A simpler rule using only the sign of a sum of opposing spike counts gave 2.257 metres on average. Its frequent changes of acceleration matter if smooth motion is required. These are deterministic simulations with shared starts. They establish no advantage for PID training. [Rules, errors and paths](audit/research/spiking-readout/RESULTS.md) · [Inputs and replay](audit/research/spiking-readout/REPLAY.md)

### Rounding a forecast of neural activity

**Problem.** In one larval zebrafish recording, compare each of two successive averages, each over four image volumes, with a training median. These two yes-or-no readings give four input pairs. Predict whether the signal in the next image volume will exceed that median. Each image volume records activity across the brain. The receiver gets only a rounded forecast.

**Two different uses of the same training rows.** For the action, use rows that match both readings. For the number to store, use the MGW event that matches either reading. In each set add one count for each possible outcome before computing the fraction of high outcomes. Choose high only if the first fraction exceeds one half. This is a fitted rule. The added counts change the raw frequencies.

**What pid-rs tested.** Can a table that assigns one action to each stored number recover the first rule for all four pairs? Write the recent result first, the older second, and use one for above the median. At 01, 12 of 46 training outcomes were high. At 10, 31 of 42 were high. Even after adding one count per outcome the two decisions differ. Matching either reading instead gives reports of 27/58 and 104/201. Rounding directly to whole numbers gives 0 and 1. Rounding directly to tenths gives 0.5 twice. The latter merges inputs on opposite sides of one half. At a halfway tie the rule chooses the even last digit. The two sets of rounding intervals cross. Neither precision must always win.

Across eight trace groups and eight conditions, both precisions worked in four comparisons and neither worked in six. The other 54 divide as in the table. These are checks of possible decisions on one animal. They are not counts of extra forecast errors. If the action is fixed and is all the receiver needs, send that bit. G13 gives a separate impossibility example for stored information summaries. The [fish calculation](audit/research/recorded-imaging/README.md#one-larval-zebrafish) requires its own counts.

### Allowing faulty office sensors

**Problem.** Temperature, relative humidity, light and carbon dioxide each give one of four levels. Estimate the probability that a room is occupied, even when some instruments give the wrong level. The test imposed changes on recorded office readings. The receiver knew how many fields had been selected for possible change, without knowing which ones.

**How the rule works.** Allow one changed reading for illustration. A possible original row must match at least three readings. Take the union of the four possible matches on triples. A row matching all four contributes once. This is the MGW event for those groups. J2 proves the equivalence to counting differences. J3 describes a clean information score. To predict occupancy, the project instead counted training outcomes in the allowed rows and added one count for each outcome.

**Where it failed.** One test set each selected field to a different random level. Another set all selected fields high. A level already high could stay high. The match rule can include impossible originals. For example, random replacement of exactly one field cannot leave all four unchanged. A rule that knows the fault mechanism can also weight the possible rows differently.

The study scored two recordings, two numbers of selected fields and two ways to replace values. Across these eight conditions it compared five simple rules and two that used the mechanism. Averaging over all allowed choices gave the 39 wins in 40 and 9 losses in 16 above. These comparisons reuse rows. In the earlier test with 20 draws per row, eight of the 40 intervals computed with blocks of 720 rows included zero difference in mean log loss. A constant forecast beat the pooling rule in all four worst-case comparisons. [Faults, comparison rules and uncertainty](audit/research/fault-tolerant-shared-exclusions/EXPOSITION.md)

### Checking the arrival of neural spikes

**Problem.** The Neural Simulation Tool (NEST) recorded firing times for 1,000 model neurons. A second program received the events through the Multi-Simulation Coordinator (MUSIC). The local recorder provides the reference for this exchange. The connection did not use NCP.

**What can a total hide?** In one four-thread run the local recorder saw 1,000 different sequences. The receiver saw 250. Changing channel names can match at most one original sequence per received sequence, so at least 750 must remain unmatched. The original study already found copies. Counting is conclusive here. For these complete sequences the general G2 limit allows 100% error at four threads. Even perfect agreement after changing names would not prove that the correct cell fired at the correct time.

**Where the pid-rs bound helps.** Now mark each cell and millisecond active or silent. Use the same informative MGW averages as for training in study 2. When errors occurred, G2 gave a tighter limit after the best one-to-one pairing of names than the comparison from variation of information. With four threads and the starting value 20261025 for the random generator, the two limits were 23.48% and 29.42%. Keeping the literal meanings of the bits gave 81,740 misses and 81,770 false alarms. Always answering silent gave fewer total errors at equal cost. It missed every active interval. Across the four-thread recordings, errors averaged 8.20% of all intervals, yet 70.23% of active intervals were missed on average. The denominator changes the conclusion. [All 64 archived runs and the limits of the test](audit/research/partition-agreement/README.md)

### A worked example with 47 robot transfers

This example illustrates the distinction between changing names and predicting a position. It ranks sixth for practical use. A simple count already settles the question when the whole table survives.

**Can a robot discard a field from its log?** A record of a transfer
names the event, such as a front collision. A second record of the
**same transfer** says where the part ended up. Keep both fields if
both facts matter. Even the best rule for recovering position from
event makes 11 errors in [47 transfers](https://sweet.ua.pt/lsl/pubs/CLI-1998-a-kluwer.pdf#page=8).
In reverse, the minimum is 16. Both rules use these same records to
choose and score their answers.

**Two ways to count.** Fix the transfers in place. To test whether only
the names changed, pair each event with at most one position. Each
position can have at most one event. Count a transfer as correct only
if its two labels form a selected pair. To recover position alone,
choose the most common position in each event row. Now several rows
can give the same answer. The first rule keeps 31 cases. The second
keeps 36. No decomposition is needed to count them.

<a href="audit/research/partition-agreement/figures/robot-labels.svg">
<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/figures/dark/robot-labels-dark.svg">
  <img alt="Of the same 47 robot transfers, 31 agree after a one-to-one pairing and 36 have the most common position in their event row." src="audit/research/partition-agreement/figures/robot-labels.svg">
</picture>
</a>

<a href="https://raw.githubusercontent.com/sepahead/pid-rs/main/assets/figures/robot-labels.png"><img src="assets/zoom.svg" alt="Zoom in" width="100" height="28"></a>

**Read the dots.** A front collision left the part moved in four
cases and lost in two. A rule for each event can answer “moved” for
front, back and right collisions. A one-to-one change of names can
use that answer only once. Changing the front answer from lost to
moved gains four cases and loses two. The right row adds three
successes. This accounts for all five extra correct answers. [Full calculation and code](audit/research/partition-agreement/robot/RESULTS.md)

**What pid-rs added.** Direct counts give the exact 16 errors under
one-to-one pairing. Suppose only the two informative MGW averages from the label comparison in study 2 remain.
The [new bound on disagreement after renaming](#1-can-a-reader-recover-the-labels)
guarantees at most 21 errors here. A comparison based on the sum
of the two conditional entropies guarantees at most 37. The proof
covers all finite label tables. Neither summary tells the robot
which answer to give. No study here establishes a state-of-the-art
predictor or a better deployed controller.

### Checking a number close to zero

**Problem.** Light, carbon dioxide and temperature were grouped into levels. The target indicated occupancy or the number of people. If software prints a very small negative contribution, does that establish that one combination of sensors gave misleading information?

**Why extra arithmetic?** For categorical MGW, ask how surprising a match is, first among all observations and then among those with the observed target. Surprise is minus the logarithm of the match probability. The first quantity is the **informative part**. The second is the **misinformative part**. Subtract the second from the first to obtain the signed value. The same subtraction applies to their atoms. A negative mean compares magnitudes. It does not count how often a forecast was wrong.

Even when the counts are exact, two rounded logarithms can leave a small difference. For a positive product and a positive count, the sign of the logarithm divided by the count is the sign of the product minus one. [C11](audit/research/result-map/SCOPE.md#c11) proves this general identity. [C5 for decoded counts](#4-can-a-reader-check-a-reported-sign) also proves the sign for values from an accepted three-source count file. For example, twice the logarithm of two minus the logarithm of four is exactly zero because twice multiplying by two gives four. For three sources the check distinguishes 18 rules for matching, three quantities per rule and two stages, before and after removing earlier contributions. This gives 108 positions.

**What changed.** In the [recorded tables](audit/research/component-bounds/README.md#recorded-tables-and-results) one informative, two misinformative and one signed mean were zero despite printed residues of magnitude 10⁻⁸⁰ nats. The earlier exact sign decisions stood. [A14](audit/research/result-map/SCOPE.md#a14) gives the ratios used in one exact check. Take an exact pattern of agreements with the query that fails the rule but passes if any other input agrees too. Its probability is a **width**. These tables need at most three widths per calculation. A separate calculation using A13 settled all 252 signs of signed mean atoms across 14 tables. It used the basic interval for a single positive width and zero if any width vanished. A shorter approximation left 55 open. Eight tables each contained just one distinct combination of inputs and target. These checks start from counts. A proof about their arithmetic cannot check how a device measured a room or how a file reader prepared the counts.

### Recording one more stimulus bit

**Problem.** In the [published neuron simulation](audit/research/dendritic-stimulus-resolution/README.md), two regions of a cell receive inputs. One group reaches the basal branches near the cell body. The other reaches the apical tuft farther away. Group each input count into ranges. Before discarding the exact counts, also record whether the basal count is larger. Can it help distinguish three response classes? The classes comprise no spike, one or two spikes, and three or four spikes.

**Check one range.** Consider the 100 settings with both counts between 100 and 190 in steps of ten. Seventy gave three or four spikes. Among the 55 settings where the basal count was no larger, 31 gave that response. In the other 45, 39 did. The probabilities changed, yet the same class remained most common on both sides. Simply counting gives this result.

**What the decomposition adds.** Shai and colleagues provided the simulation. [Kay, Schulz and Phillips](https://doi.org/10.3390/e24081021) already compared two-input decompositions on its outputs. The pid-rs study tested a third input after grouping the counts.

Give each of the 651 settings equal weight. E2 splits the extra information about the response into five signed MGW atoms. At range width 100, the term for the bit alone was −0.059624 nats. Four positive terms brought the sum to +0.011554 nats. The [Williams and Beer definition](https://arxiv.org/abs/1004.2515) assigns the same total gain to the joint use of all three inputs. Attribution depends on the definition.

**Prediction is a second test.** Withhold one basal level at a time, fit on the others and repeat with the tuft levels. At width 100 and ties going to the lowest class, the bit reduced correct predictions from 465 to 464 in one test and from 461 to 454 in the other. The probabilities scored better under log loss in both. The settings come from one simulation table. They supply no measurements on new neurons.

### Deciding whether to add a sensor

**Problem.** Before paying for a sensor, test whether it improves the intended task. In the [office](#occupancy-in-an-office) the target is absence or presence. In the [separate room study](#how-many-people-are-in-a-room) it is the number of people, from zero to three. One prediction concerns one measurement time. Nearby rows can depend on one another.

**Why ideal information is insufficient.** With the true probabilities and unrestricted forecasts, an extra input can only improve or preserve the best mean log loss. The old rule can always ignore it. G4 identifies the ideal gain with the extra information. G3 accounts for the cost of using fitted probabilities. Both results predate pid-rs. The project compares these terms on the same observations. It also constructs cases in G5 where the MGW information attributed to joint use alone stays fixed while the ideal gain changes. The extra input can also contribute on its own.

**What the signed values explain.** On the later office file the contribution assigned to carbon dioxide alone was −0.178691 nats. Synergy was +0.180249 nats. Their sum gives only about 0.001558 nats of extra information on that table. These values use the observed counts.

**Office forecasts.** Add one count for each of the two outcomes to the matching training rows. Matching both readings gave four extra correct calls on the later office file. This required calling ties occupied. Matching either reading gave worse log loss than light alone on all three office files.

**Room forecasts.** Add half a count for each possible number of people, from zero to three. Choose the smaller number in a tie. Adding two motion readings to light changed 240 decisions on 5,888 later rows. Of these, 149 became correct, five became wrong and 86 changed to a different wrong answer. The total correct rose from 5,594 to 5,738. None had exactly one person. The test cannot assess that class.

**Why the distinction matters.** A group with fitting counts 2, 4, 108 and 110 gives three people probability 110.5/226. Adding one per class instead gives 111/228. Both rules predict three. With light and both motion readings, the [second calculation](audit/research/result-map/ROOM-FORECAST.md) gave the same decisions but a different mean log loss, 0.223321 instead of 0.222496 nats per row. Counting and scoring the forecasts establish the gains and losses. PID explains the allocation of information under a specified definition.

### Reducing storage for a sensor pair

**Problem.** Suppose a recorder can keep the light reading and one more bit. The other two readings are carbon dioxide and temperature in the office, and two motion signals in the room. First turn each reading into a yes-or-no value using the study's training rules. The two most frequent pairs were both low and both high. Keep these and replace either mixed pair with both low. Fit a new probability table on the recoded training rows.

**An apparent paradox.** On the office test days the carbon dioxide bit was always high. The only pairs were high-low and high-high. They became low-low and high-high, respectively. The stored pair identified the original pair on every such row. The total information about occupancy therefore stayed fixed. Yet the new first bit now copied temperature. Its individual meaning changed. The PID can show this even when the total cannot. F7 puts a lower limit on the sum of absolute changes in the atoms from the changes in information for each subset. On the office test days this lower limit was 0.291415 nats. A simpler calculation gave the same limit. The full table gave an actual sum of 0.582280 nats. These comparisons use the same three positions after decoding.

**How much space did the change save?** On this file, fixed storage took 3,949 bytes. A code that preserves both original pairs took 2,721 bytes. The proposed code took 2,718. Keeping the original values and doing the recoding for prediction after reading would cost only three more bytes here.

**Check the task separately.** After recoding and refitting, mean log loss in nats per row fell from 0.312825 to 0.267742 in the office and rose from 0.204922 to 0.258447 in the room. The loss on occupied office rows rose from 0.148113 to 0.188528. These comparisons reuse the recordings from study 9 with different splits and thresholds. Training rows need not admit the same recovery as later rows. [Recoding, byte costs and all losses](audit/research/source-coupling-compression/EXPOSITION.md)

### Why add mathematics, statistics and software?

A definition alone cannot say what a stored summary retains, whether a sample is large enough or whether a computer rounded away the answer. The [contribution review](audit/evidence/application-contributions-2027-01-01.md) gives the checks for all 21 cases. The [machine-readable register](audit/research/result-map/applications.json) records the three answers, the relevant statements and their links.

- **A guarantee from a summary.** Two labels can split the same cases into different groups. The informative MGW averages describe these groups. They give no error count by themselves. The pid-rs proof in [G2](#1-can-a-reader-recover-the-labels) converts them to a limit on disagreement. When the complete table is available, count directly.
- **A decision after storage.** Information about the observed target can survive even if the name of the right action is lost. [G13](#2-what-must-a-controller-retain) supplies two examples that the retained information cannot distinguish. A direct table of inputs, actions and losses can distinguish them.
- **A number from limited data.** The **population distribution** assigns probabilities to the cases of interest. An **estimate** uses observations to approximate an unknown quantity. A rare case can have positive probability and no recorded examples. [D6](#10-what-if-a-rare-case-is-missing) bounds the effect of changes in a finite table. A separate sampling argument must cover the way the rows depend on one another.
- **A sign near zero.** A computer rounds logarithms. A small display alone cannot distinguish an exact zero from a small nonzero number. [C5 on integer products](#4-can-a-reader-check-a-reported-sign) and [A13 on intervals](#5-when-do-shorter-calculations-decide-the-sign) supply checks with different inputs and costs.
- **A result someone else can check.** The Rust library calculates the specified quantities. Separate study programs count decisions, reproduce examples and compare alternatives. A **solver** tests whether a written set of constraints has a solution. A **proof assistant** checks a mathematical proof of a stated proposition. Neither checks an unstated premise. [Proofs, executions and their limits](audit/research/result-map/SCOPE.md)

[Schick-Poland and colleagues](https://arxiv.org/abs/2106.12393) give a more general definition using measure theory. [Ehrlich and colleagues](https://doi.org/10.1103/PhysRevE.110.014115) give a continuous quantity and an estimator. Counting identical values is usually uninformative for continuous measurements. A density calculation needs the reference measure and scales. The library separates [these methods, estimators and unsupported cases](METHODS.md). The ten studies above give no guarantee for a continuous estimator.

**When other summaries cannot decide.** On [two 102-case gripper models](#what-pid-rs-adds-to-shared-exclusions), signed MGW redundancy tells whether the pooled forecast beats the overall rate. All subset entropies and both comparison decompositions, by Williams and Beer and by Bertschinger and colleagues, agree across models. The new examples establish what these summaries miss. The MGW formula itself gives the log loss difference. Even the local MGW terms can miss a difference in action cost if the target name is omitted. See [G13 and its separate 24-case pair](#2-what-must-a-controller-retain). Full counts settle both questions without PID.

### Other recorded data and simulations

| Question and evidence | What improved or failed? | How did PID, MGW and pid-rs contribute? |
|---|---|---|
| [Do two brain measurements beat each one alone?](audit/research/recorded-imaging/README.md#classifying-pictures-from-human-recordings) | **It depends on the rule.** For intact versus scrambled faces, the fitted pair beat both singles on later runs in 1 of 5 people with electrical and magnetic recordings and 0 of 5 with functional magnetic resonance imaging at 3 tesla. Pooling either match beat both singles in 2 and 3 people respectively. | **PID.** What do two signals share about the picture?<br>**MGW.** The shared mean was positive in every primary test table. The project also used the matching event to fit a forecast.<br>**pid-rs.** It scored the same pictures within each visit. [G3](MATHEMATICAL_RESULTS_GUIDE_CURRENT.md#what-does-an-extra-observation-buy) separates fitting error. [G9](MATHEMATICAL_RESULTS_GUIDE_CURRENT.md#what-does-an-extra-observation-buy) explains why fixed image dimensions add nothing within one person. Direct scores give the wins. The [storage test](audit/research/recorded-imaging/README.md#which-distinctions-survive-storage) asks what can be recovered. |
| [Can a brain scan retain just one set of rank labels?](audit/research/recorded-imaging/quantitative/README.md) | **Reversing the names worked best within one acquisition.** The mean four-band error across 25 visits at 7 tesla was 0.0633%. [Another acquisition](audit/research/recorded-imaging/quantitative/transfer/README.md) gave 52.5372% on covered positions across 12 visits. On those same positions the first rule gave 0.0574%. Two people contributed all scans. | **PID.** Do two images group the same positions together?<br>**MGW.** Compare the informative parts for rank labels, without a separate target.<br>**pid-rs.** [G2 bounds the best error](#1-can-a-reader-recover-the-labels) from two means. Direct counts gave the translation. A different bound from entropies was tighter on all 150 original tables. Its small-error condition failed on all 36 tables for the other acquisition. G2 added no pass at a planned tolerance. This tests labels, with no measure of scanner accuracy. |
| [Forecast the next calcium measurement](audit/research/recorded-imaging/README.md#one-larval-zebrafish) | **Lower log loss, four more errors.** Mean log loss fell from 0.471142 to 0.461758 nats with an older reading. With ties called low, errors rose from 791 to 795. | **PID.** What does an older reading add?<br>**MGW.** In 12 test tables with only one input pair, all empirical information values vanished.<br>**pid-rs.** The pair still improved loss on all 12 because the training probabilities differed. [G3](MATHEMATICAL_RESULTS_GUIDE_CURRENT.md#what-does-an-extra-observation-buy) explains the fitting effect. [G4](MATHEMATICAL_RESULTS_GUIDE_CURRENT.md#what-does-an-extra-observation-buy) concerns ideal forecasts. The 5,224 test windows reuse 653 times from one animal. Calling ties high gave 789 pair errors. |
| [Robot wrist forces and torques](audit/research/robot-wrist-slope-signs/EXPOSITION.md) | **Three gains and two ties** in correct answers on the same records against the better single trend. No new robot trials. | **PID.** What does each trend tell a reader about the event?<br>**MGW.** The signed terms can cancel. A separate test [copies one input into the target](audit/research/robot-wrist-copied-target/README.md).<br>**pid-rs.** [C11](MATHEMATICAL_RESULTS_GUIDE_CURRENT.md#exact-signs-from-a-supplied-two-source-count-table) tests the signs. Exact products showed that probabilities changed on all five tasks. [G8](audit/evidence/finite-target-copy-mgw-synergy.md) handles two inputs with a copy. [E5](audit/research/categorical-third-source-budget-sharpness/README.md#a-copied-target-and-two-matched-tables) explains the cancellation with a constant middle input. |

**Which findings required new mathematics?** The letters and numbers below
are [statement references](audit/research/result-map/README.md).
“New in pid-rs” identifies the contribution made here. Establishing
priority would require a separate comparison with earlier work.

- **A guarantee from two numbers.** The [sharp disagreement bound, G2](#1-can-a-reader-recover-the-labels),
  turns two informative shared-exclusion averages into an upper limit
  on errors after one-to-one relabelling. The published definition
  supplies the averages. The pid-rs proof supplies the limit.
  In a four-case example, one table passes a 40% limit. The usual
  marginal and joint entropies cannot distinguish it from a failing table.
- **An exact sign from counts.** The [count and sign result, C5](#4-can-a-reader-check-a-reported-sign),
  connects each of 108 three-source report positions to an exact product.
  In a [recount of room data](audit/research/component-bounds/README.md#recorded-tables-and-results),
  one informative, two misinformative and one signed mean were exactly
  zero despite tiny stored decimals. The earlier sign decisions stood.
  This used the product identity on tables. It did not test a file reader.
  A [worked counterexample](audit/research/categorical-decoded-inversion/README.md#can-one-small-number-cutoff-preserve-the-right-sign)
  explains why a single cutoff can also erase a genuine negative sign.
- **A limit on controller design.** The [decision example, G13](#2-what-must-a-controller-retain),
  gives two populations with the same local information after removing
  target names. With the same loss, the best stored-report rule costs
  10 units in one population and eight in the other, per 24 cases.
  The example rules out recovering this cost from those summaries alone.

**What did the measurements add?** Direct counting identifies the robot
errors and the spike-train copies. It also implements the office fault
rule. The new proofs explain what a stored summary can guarantee.
The separate comparisons above test particular rules on particular data.

**Start with four cases.** A **target copy** puts one of the inputs in the answer on purpose. Take two independent fair switches. All four settings are equally likely. Let the first switch be the target. Reading the second after the first saves no errors. Yet two contributions from [categorical shared exclusions](https://doi.org/10.1103/PhysRevE.103.032149) cancel. With either switch matching, two of three cases have the observed target. The **shared atom** is the natural logarithm of $(2/3)/(1/2)$, or $\ln(4/3)$ nats. An **atom** is what remains after subtracting contributions already counted below a rule. The second switch alone gives zero information. Subtraction gives it $-\ln(4/3)$, while the pair-only term is $+\ln(4/3)$. A check of their sum would accept two wrong zeros. [What changes if the target contains further data](audit/formal/lean-mgw-target-copy/PUBLICATION.md) · [How to check a sign exactly](#4-can-a-reader-check-a-reported-sign)

The [Mathematical Results Guide](MATHEMATICAL_RESULTS_GUIDE_CURRENT.md) ([PDF](output/pdf/mathematical-results-guide-current.pdf)) and [technical reports](READING_INDEX.md) connect proofs to [simulated neural responses](#simulated-neural-responses-and-recorded-movement), [recorded sensor data](#how-many-people-are-in-a-room) and [proposed tests for embodied agents](audit/research/embodied-sensor-utility/OVERVIEW.md).

<a name="can-we-trust-the-numbers"></a>

### Which checks support the numbers?

A **test oracle** is a rule that supplies an expected answer.
A **complete separation oracle** checks whether a stated claim can
fail anywhere in its specified domain. It must return a counterexample
or justify why none exists. For example, can two commands give the
same surviving fields? Comparing every allowed pair of states settles
this for a finite command model. The answer applies to a simulator
only if its possible states, exports and faults satisfy that model.

The [ten results and their proof steps](audit/research/result-map/DEPENDENCIES.md)
and [ten applications and their checks](audit/research/result-map/DEPENDENCIES.md#what-supports-each-application)
say where such a check was possible. See [the worked examples](#how-do-the-tests-know-the-right-answer)
and the [four rows](audit/evidence/workflow-reference-checks-2027-01-01.md#what-supplies-the-expected-answer)
that distinguish three ways to count matches.

| Question | What the check showed | How did PID, MGW and pid-rs contribute? |
|---|---|---|
| [Do repeated rows count as new trials?](audit/research/sensor-decisions/README.md#can-30000-observations-settle-the-sign) | With the same hypothetical counts, a lower bound was positive for independent trials. With repeated trials the interval included zero. | **PID.** Is population synergy positive?<br>**MGW.** The empirical signed atom stays the same if every trial is copied equally often.<br>**pid-rs.** [D6](#10-what-if-a-rare-case-is-missing) bounds the change in the mean. [D7](MATHEMATICAL_RESULTS_GUIDE_CURRENT.md#from-dependent-observations-to-a-bound-on-averaged-atoms) uses a sampling model. Counts alone cannot distinguish 30,000 independent trials from 10,000 trials stored three times each. |

### What the mathematical examples establish

| Decision | Result and comparison | How did PID, MGW and pid-rs contribute? |
|---|---|---|
| [Should a neuron or an alarm use a second signal?](audit/research/symmetric-response/README.md) | **It depends on the cost.** If reversing all binary signs preserves the law and each error costs one, the best single signal ties the pair. Outside this family, equal mean atoms can hide opposite buying decisions. | **PID.** Does synergy justify a second signal?<br>**MGW.** The shared event can give positive synergy even when the first input predicts perfectly.<br>**pid-rs.** [G1](#8-how-much-does-the-definition-matter) bounds the difference from the BROJA comparison for binary signs when reversing all signs preserves probabilities. Direct losses give the purchase decision. |
| [Which three sensors should the system use?](PID_SENSOR_PLACEMENT_AND_GALADRIEL_GUIDE.md#42-when-can-greedy-selection-miss-the-best-sensors) | **Choosing one at a time lost.** Taking the largest immediate gain made 12 false alarms and 12 misses in 64 constructed cases. Another triple made none. | **PID.** Can the most useful group include weak inputs?<br>**MGW.** No MGW calculation is needed for this decision.<br>**pid-rs.** The project [checked each subset](audit/evidence/placement-and-editions-2026-12-21.md). [G9](MATHEMATICAL_RESULTS_GUIDE_CURRENT.md#what-does-an-extra-observation-buy) gives the ideal gain at one step. All six greedy orders missed the [triple that determines the target](PID_SENSOR_PLACEMENT_AND_GALADRIEL_GUIDE.md#42-when-can-greedy-selection-miss-the-best-sensors). |
| [Does audio help a simulated drone?](PID_SENSOR_PLACEMENT_AND_GALADRIEL_GUIDE.md) | **Only for one of two targets.** With equal costs and ties called no entry, adding audio removed eight misses in 64 cases for the three-dimensional target. It added nothing for the horizontal target. | **PID.** How does audio help in combination with vision and radar?<br>**MGW.** Five terms account for the gain about entry into a volume. The audio term alone misses part of it.<br>**pid-rs.** The project compared targets on the same 64 simulated cases. [G9](MATHEMATICAL_RESULTS_GUIDE_CURRENT.md#what-does-an-extra-observation-buy) needs one fixed target per comparison. Direct counts give the eight misses. These are offline tests. |
| [Can a spare sensor repair a false reading?](audit/research/sensor-decisions/README.md#which-third-sensor-can-resolve-an-error) | **Yes in the copy example.** A third copy adds no information on clean rows but permits recovery from one unknown replacement. | **PID.** Is a redundant sensor useless?<br>**MGW.** Pool records that match any pair of sensors.<br>**pid-rs.** [J1](MATHEMATICAL_RESULTS_GUIDE_CURRENT.md#a-missing-value-differs-from-a-wrong-value) lists possibilities. [J2](#7-which-readings-could-be-genuine) handles one bad field here. [J6](audit/research/result-map/SCOPE.md#j6) tests whether two answers can give the same report. Majority vote works here. A joint failure can defeat it. |
| [Does pooling help with a parity target?](MATHEMATICAL_RESULTS_GUIDE_CURRENT.md#which-part-of-the-match-rule-sets-the-direction) | **The gain changes sign.** For independent fair bits the target records whether the number of ones is odd. Matching any one input hurts the mean log score with two bits and helps with three. | **PID.** Can sharing make the observed answer less likely?<br>**MGW.** The sign of the shared term compares the pooled forecast with the overall rate.<br>**pid-rs.** [G10](#3-can-the-matching-rule-predict-the-sign) classifies families of rules if removing any input leaves the target independent of all remaining inputs together. Direct counts solve each case. |
| [Two cameras and sound](audit/research/embodied-sensor-utility/OVERVIEW.md) | **A direct calculation suffices.** When the joint delivery pattern is independent of the complete data, seven subset information values determine the stated best log loss. | **PID.** Which information survives missing deliveries?<br>**MGW.** A pooled forecast needs a separate calculation. The best forecast on each received subset needs no PID.<br>**pid-rs.** [J5](#is-a-backup-worth-buying) and its [extension to groups](MATHEMATICAL_RESULTS_GUIDE_CURRENT.md#the-total-and-the-increment-have-different-weights) weight the available information by delivery probabilities. No control gain was measured. |

[Five simulated spike windows](output/RESEARCH_NOTES_2026_10_10.md#what-the-captured-simulation-table-does-and-does-not-show) illustrate a proposed command, without proving that the agent acted. [Other proposals](output/RESEARCH_NOTES_2026_10_10.md#useful-application-proposals-retained-but-not-run) include drone flights, slip detection and imaging tasks beyond the two recording studies above. [Learning and control baselines](PID_ALTERNATIVES_AND_INCREMENTAL_VALUE.md) describe tests still needed. The [full reading index](READING_INDEX.md) separates experiments, proofs, arithmetic checks and earlier attempts.

[Proof register](audit/research/result-map/LEAN.md) · [Limits of the evidence](KNOWN_LIMITATIONS.md)

[Start from source](#run-the-examples-from-this-revision) · [Run the categorical example](#categorical-data-is-not-numeric-data) · [Use Python](#python) · [Choose an estimator](#capabilities) · [Check assumptions](#scientific-cautions) · [Find a proof or data set](#read-use-or-continue-the-project) · [All reports by question](READING_INDEX.md) · [Resume work](SESSION_HANDOFF.md)

<a name="ten-mathematical-results-and-what-they-let-us-decide"></a>

## Ten mathematical results and the decisions they support

**Why this order?** A result ranks higher if it changes a decision,
has a close comparison on the same inputs and applies to several examples.
A calculation also carries weight if it can detect an error in later work. The [reasons for this order](audit/research/result-map/RANKING.md)
include the strongest alternatives. The order measures neither
scientific priority nor statistical significance. The [ten applications](#what-worked-in-applications)
above rank experiments and uses. Several statements can serve one application.

**Which other results matter?** The [proof map](audit/research/result-map/DEPENDENCIES.md)
identifies twelve other entries used at the first step of these ten
arguments. In the reverse direction, four other main arguments use
the result on a third input. Thus the ten and these four account for
14 of the 103 entries. The two rankings together name 20 entries.
Including the suggested reading, first steps and comparisons gives 42.
The [scope of each check](audit/research/result-map/DEPENDENCIES.md#which-formal-checks-count)
explains why this number cannot measure proof coverage.
[Tables for programs and steps to repeat the count](audit/research/result-map/DEPENDENCIES.md#how-to-recount)

| Rank | Statement and practical question | What the evidence shows | What still needs a test |
|---:|---|---|---|
| 1 | [G2. Can a reader recover the labels?](#1-can-a-reader-recover-the-labels) | A sharp limit distinguishes tables with identical entropy summaries. | Failure rates in a new recording system. |
| 2 | [G13. What must a controller retain?](#2-what-must-a-controller-retain) | The same local information can conceal different decision costs. | Whether a revised code improves a physical controller. |
| 3 | [G10. Can the matching rule predict the sign?](#3-can-the-matching-rule-predict-the-sign) | A known integer sets the direction in some cases. For every rule above the cutoff either sign occurs. | Evidence for the required independence after deleting each input. |
| 4 | [C5. Can a reader check a reported sign?](#4-can-a-reader-check-a-reported-sign) | Exact arithmetic on counts gives a reference for 108 values. | A proof that a particular executable implements the entire calculation. |
| 5 | [A13. When do shorter calculations decide the sign?](#5-when-do-shorter-calculations-decide-the-sign) | The mixture settled 55 more signs than second order and eight more than the basic two-moment method. | Which calculation costs less on a given device. |
| 6 | [E2. What does an extra stimulus bit add?](#6-what-does-an-extra-stimulus-bit-add) | Five terms expose cancellation that the total gain hides. | Whether the pattern holds in repeated neural recordings. |
| 7 | [J2. Which readings could be genuine?](#7-which-readings-could-be-genuine) | A counting rule identifies every possible clean input under a field limit. | The actual fault mechanism and its frequency. |
| 8 | [G1. How much does the definition matter?](#8-how-much-does-the-definition-matter) | A sharp limit for symmetric binary responses separates two definitions. | Whether the symmetry is appropriate for a particular neuron. |
| 9 | [F7. Did recoding change the explanation?](#9-did-recoding-change-the-explanation) | A lower bound can rule out preservation from a few summaries. | The full change and the effect on the end task. |
| 10 | [D6. What if a rare case is missing?](#10-what-if-a-rare-case-is-missing) | A bound on average change allows previously absent combinations. | A sampling model that makes a population conclusion valid. |

### How to read the evidence

Each code gives a topic and the position in that topic in the
[statement register](audit/research/result-map/README.md). In this edition
G2 and C5 here are statement numbers. They do not refer to software
versions, data files or verification attempts. G2 is the matching
bound. Earlier editions numbered the later G entries
one place lower. **Project contribution** means a derivation, implementation
or test in pid-rs. A comparable result could have appeared elsewhere.
[What each count covers](#what-the-counts-mean) explains the different inventories.

**Where the definition came from.** For a finite set of labels,
[Makkeh, Gutknecht and Wibral (MGW), equations 6–8, 13 and 15](https://arxiv.org/abs/2002.03356v5)
consider an observed input and target. A rule lists alternative groups
of readings. A row matches if it agrees on every reading in at least
one group. Count the row once even when several groups match. Use the
given probability of each row. For counts, divide by the total count.
Use only queries of positive probability.

The **informative part** is minus the logarithm of the match probability.
The **misinformative part** uses the probability of the same match among
cases with the observed target. Subtract the second part from the first
to get signed information. These are cumulative values. Subtract the
contributions of all less restrictive rules below a rule, once each, to
get its own contribution or **atom**. For two inputs the four atoms are
shared information, two unique contributions and synergy. A local value
concerns one observation. An average weights each observation by its
probability. A natural logarithm, written $\ln$, gives nats. A base-two
logarithm gives bits. A negative signed atom can be correct.

**What a proof checks.** Lean checks the specified mathematical statement
from definitions and assumptions. An arithmetic solver tests only the
formula submitted to it. An exhaustive calculation needs a stated finite
set of cases. A test on recorded observations measures what happened in
those observations. None of these by itself establishes better performance
in a new setting. Use the links below to see where each check stops.

**How to choose a starting point.** Start with G2 or G13 for a small
counterexample. Use G10 for a guarantee about a whole class of rules.
C5 and A13 compare ways to establish a sign. E2 and G1 show what the
choice of decomposition changes in a neural example. J2 concerns
faults, F7 recoding and D6 sampling. Each **Explain first** paragraph
separates the inputs to the proof from other useful results. Two more
[decision examples](#two-shorter-decision-examples) explain why
synergy can mislead and a perfect copy can still pay.

<a name="1-can-we-recover-the-labels"></a>

### 1. Can a reader recover the labels?

**Starting point and gap.** The two informative unique parts of categorical MGW use only the two label lists. No separate target is needed. Their sum measures surprise in nats. The new question is how many cases can remain wrongly matched. The proof turns that sum into a sharp upper limit on the error fraction.

**Application.** See the [simulation of spike delivery](#ten-applications-in-order-of-practical-importance). Counting exposed the fault. The theorem limits the possible error after a change of names.

**Explain first.** Show an example of a split label. Count the largest
set of cases one can keep when no label can have two partners.
[A8](audit/research/result-map/SCOPE.md#a8) explains why the informative
parts use only the two labels. Compute the terms from the two margins and
the joint probability of each occupied pair. Its proof assigns fractional weights to
cells, proves each row and column has total weight at most one, then
finds a matching worth at least the fractional allocation.

**G2. Sharp bound on disagreement after relabelling.** Keep the cases
in order. Choose one dictionary of label pairs for the whole record.
Each label on either side gets at most one partner. Count every
occurrence of a selected pair as correct. All other cases count as
errors, including labels without a partner. Let $e$ be the smallest
possible fraction of errors. The theorem guarantees that a suitable
dictionary exists. Finding it is a separate task.

<a href="audit/research/partition-agreement/figures/renaming.svg">
<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/figures/dark/renaming-dark.svg">
  <img alt="After a split, two different codes can both stand for A. After a merge, one code cannot identify both B and C." src="audit/research/partition-agreement/figures/renaming.svg">
</picture>
</a>

<a href="https://raw.githubusercontent.com/sepahead/pid-rs/main/assets/figures/renaming.png"><img src="assets/zoom.svg" alt="Zoom in" width="100" height="28"></a>

For A, A, B, C recorded as 7, 7, 9, 9, translate 7 to A. Either
choice of B or C for 9 loses one of the four cases. On the right
of the figure, 7 and 8 would both have to mean A. A lookup can
do that. A one-to-one dictionary cannot. [Lin and colleagues](https://doi.org/10.1038/s41374-021-00639-w)
used the best one-to-one agreement to score cell clusters. This
is a real use of relabelling. It does not show how often only
two information summaries survive.

For a positive cell of the two-label table, call its probability $c$,
its row and column probabilities $a$ and $b$, and the probability of
either match $u=a+b-c$. The two **informative unique** contributions
are $\ln(u/a)$ and $\ln(u/b)$. Let $D$ be their sum averaged over the
table. The project proves $e\le D/\ln4$. No smaller universal multiplier
of $D$ works. Using signed terms instead would fail. With a constant
target all signed terms vanish even if labels disagree.

**Try four observations.** Each row below gives the three counts for
one label value. A 1 contributes one observation. All row totals and
column totals are 1, 1 and 2, and all four occupied cells have count 1.
Thus the individual and joint entropies are the same in A and B.

| Row | A | B |
|---:|---|---|
| 1 | 0, 0, 1 | 0, 0, 1 |
| 2 | 0, 0, 1 | 0, 1, 0 |
| 3 | 1, 1, 0 | 1, 0, 1 |

Multiplying $u^2/(ab)$ over the four cells gives $2^4=16$ in A and
$2\cdot1\cdot2\cdot(9/4)=9$ in B. Divide each log product by four.
The resulting limits on error are 50% and about 39.62%. For a 40%
limit, B passes from this summary alone. A needs more evidence.
Direct matching keeps two cases in A and three in B, giving errors
of 50% and 25%. A attains the bound. The complete table gives the
exact answer. The sum of the two conditional entropies measures the uncertainty
about each label given the other, added in both directions. Dividing
this sum by $\ln4$ gives 50% for both tables. This ties the new
bound for A and is looser for B. Indeed $ab-uc=(a-c)(b-c)\ge0$.
Thus $u^2/(ab)\le ab/c^2$. The average logarithm on the right is
the sum of the two conditional entropies.

**A robot transfer.** [The original study](https://sweet.ua.pt/lsl/pubs/CLI-1998-a-kluwer.pdf)
classified 47 transfers by both the event and the final position of
the part. The unique best pairing still misses 16 cases. A lookup
from event to position misses 11. Keep both descriptions if both
matter. G2 guarantees at most 21 errors in one-to-one matching.
The conditional entropy comparison gives 37, a calculation with
cell counts gives 18 and direct matching gives exactly 16.
[Data, assumptions and checks](audit/research/partition-agreement/robot/RESULTS.md)

**Application and limit.** A previous simulator test detected repeated
spike trains. The project measured how much relabelling could repair.
In one four-thread setting only 250 different trains arrived for 1,000
distinct input trains. Direct counting gives 75% error. The general
bound gives 100%, which says nothing useful here. A calculation for equal groups gives the exact answer. With distinct inputs of equal probability and groups
of four sent to the same output, $D=\ln4$. Each group keeps one of
four labels, giving $1-\exp(-D)=75\%$ error. For a separate
question about activity in one-millisecond intervals, the four-thread
mean bound over eight seeds was 23.54%, compared with 29.46% from the
entropy bound. Mean disagreement was 8.20%, yet the receiver missed
70.23% of active intervals. Silence dominates the table. Each case in the whole-train test is a fixed channel. Its label
is its complete list of spike times. If all lists on each side are
distinct, renaming can give zero errors even if every list changed.
Check the actual channel, times and multiplicities for delivery.

**A test on quantitative magnetic resonance images.** In [the first
four-band scan](audit/research/recorded-imaging/quantitative/README.md#an-example-with-3284501-positions),
a simple reversal made 1,857 errors. No permutation could do better.
The full table shows this directly. G2 guarantees at most 4,532 errors
from the informative means. Two original entropy bounds gave 20,797
and 18,156. A later calculation for sufficiently even bands and
small errors used two other numbers. They describe the minimum
uncertainty of either label and the minimum remaining uncertainty
when given the other label. That calculation reduced the limit to
2,064. The four-observation example shows why entropy alone can
miss a distinction. On the original 150 tables the stronger entropy calculation
won every comparison with G2. On [a different acquisition](audit/research/recorded-imaging/quantitative/transfer/README.md)
the inverse calculation could give no certificate. All 36 tables gave
a tighter limit from full cell counts than from G2. Keep the error
count and the rule if this is the only question.

[Earlier work and proof](audit/research/partition-agreement/README.md) ·
[Worked examples](MATHEMATICAL_RESULTS_GUIDE_CURRENT.md#sharp-bound-on-disagreement-after-relabelling) ·
[Lean definition](audit/research/partition-agreement/PartitionModel.lean) ·
[Bound](audit/research/partition-agreement/PartitionProof.lean) ·
[Limits](audit/research/partition-agreement/PartitionLimit.lean) ·
[Replay and failures](audit/research/partition-agreement/REVIEW.md) ·
[54,337 small tables](audit/research/partition-agreement/check.py) ·
[64 simulation records](audit/research/partition-agreement/observed.json).
The formal result concerns finite probability tables. The assignment
of recorded spikes to a table is a separate calculation.

### 2. What must a controller retain?

**Starting point and gap.** Local categorical MGW scores depend on the probability of the target that occurred. A controller needs to know which named action to take. Two constructed tables show why even the full distribution of those scores, with target names removed, can fail to determine decision cost.

**Application.** See the [storage in a neural recording](#ten-applications-in-order-of-practical-importance). The two examples ask what each stored value preserves. The experiment requires its own counts.

**Explain first.** Distinguish the probability of the outcome that
occurred from the probability of contact. Count outcomes with each
report and minimize cost within each count table. This proof uses
the MGW definition and direct counting. It needs no other ranked
theorem. [G11](audit/research/result-map/SCOPE.md#g11) asks a different
question about taking the stored probability literally.

**G13. Matching local information and different costs.** A gripper sees
touch and current. It keeps only the fraction of cases with contact
among cases that match either reading. Does the complete distribution
of local MGW terms determine the lowest possible decision cost after this step?

**No.** The project constructed two populations of 24 equally likely
cases. They agree on all subset entropies. Each pair of inputs has the
same frequency in both populations. Pairing cases also preserves their
local informative, misinformative and signed atoms with their inputs,
**if the target name is omitted**. Interchanging the names of contact
and no contact in selected columns preserves the probability of the
outcome that occurred. A controller needs the probability of one named
outcome before it occurs.

Charge one unit per miss and four per false alarm. Correct calls cost
zero. At a given report, let $s$ count contacts and $t$ count noncontacts.
Silence costs $s$ and calling contact costs $4t$. In population A the same
report, $7/16$, represents two contacts in two cases and four in six.
Keeping the inputs separate costs $0+4=4$. Merging them costs
$\min(6,8)=6$. In B every distinct report identifies one contact rate.

| Minimum total cost over 24 cases | A | B |
|---|---:|---:|
| Both original readings | 8 | 8 |
| Any lookup on the stored report | 10 | 8 |
| One increasing threshold, including constant actions | 12 | 12 |

**Use.** Check which inputs share a code and whether they require the
same action. One extra bit that separates the two groups repairs A. If the
decision and costs are fixed and the sender can decide, send the action
bit. In a separate test on **one fish**, whole-number rounding kept
the fitted binary action for every one of four input pairs, while
rounding to tenths lost it in 51 of 64 comparisons. The receiver knew
the fitted table. An action tie meant low. For example, fitted pair probabilities $13/48$
and $8/11$ require opposite actions at one half. The corresponding pooled
reports $27/58$ and $104/201$ round to 0 and 1 as integers and both round
to 0.5 in tenths. In three comparisons only tenths worked. Both worked
in four and neither in six. Of the 51 integer-only successes, 40 still
showed a conflict with tenths on inputs present in the later rows.
These are tests of whether the fitted action can be recovered. They
are not counts of prediction errors. The fish test checks
storage. It does not show that the two constructed populations occur
in nature.

[Both count tables and proof](MATHEMATICAL_RESULTS_GUIDE_CURRENT.md#two-controllers-with-identical-signed-information) ·
[Exact check of the construction](audit/research/sensor-decisions/matched.py) ·
[Assumptions and counterexamples](audit/research/sensor-decisions/EXTENSION.md) ·
[Recorded comparison](audit/research/recorded-imaging/README.md#one-larval-zebrafish) ·
[Storage tests](audit/research/recorded-imaging/compare.py).
The written argument and the finite checks are the evidence for G13.
The decision proofs below do not verify these two tables. The
[102-case example](#what-pid-rs-adds-to-shared-exclusions) asks a
different question.

### 3. Can the matching rule predict the sign?

**Starting point and gap.** The signed cumulative value in categorical MGW gives a gain in log score for one distribution. It need not always be positive. The project asks when the groups of matching inputs and an independence premise determine the direction for every admissible distribution.

**Application.** See the [parity test](#what-the-mathematical-examples-establish). It shows when pooling lowers the mean log score of the observed outcomes, even with exact population probabilities.

**Explain first.** Define the prior as the target distribution before
seeing any input. A group matches if every reading in it matches.
Use inclusion and exclusion to count a union. [A1](audit/research/result-map/SCOPE.md#a1)
gives the nonnegativity of relative entropy. The proof also needs
a separate convexity argument at the coefficient two. Neither a
lattice inversion nor a decision theorem is necessary.

**G10. Sign of the mean gain for a fixed family.** Which way will
pooling move the log score? Suppose that deleting any one input
leaves a vector independent of the target. For three or more inputs,
checking each input alone is insufficient. For example, take three
independent fair bits. Whether the first two differ is independent
of each bit, yet the first two together determine the answer.

Take a fixed nonempty list of nonempty groups. No group contains
another. A **cover** is a selection of groups that together include
every input. Let $K$ count covers with an odd number of groups
minus covers with an even number. This coefficient was already
known in [reliability theory](https://arxiv.org/abs/1401.0803v2).
The project uses it to classify the mean log gain for the MGW
match event, before subtracting lower contributions.

For an observed input with probability $w>0$, let $u$ be the
probability of a match. For one target label let $\pi,p,q$ be its
probabilities before seeing the input, given the full input and given a
match. Inclusion and exclusion cancel every term whose groups leave
out an input. Each cover contributes $w(p-\pi)$ with its sign.
Thus $q-\pi=K(w/u)(p-\pi)$. Score the probability of the label
that actually occurs. The gain is the mean of $\ln(q/\pi)$ in nats.

| Coefficient | Mean gain over the prior if the complete input and target are dependent |
|---|---|
| Negative | Strictly negative |
| Zero | Zero |
| One or two | Strictly positive |
| Three or more | For each such rule there are distributions giving each strict sign. |

**Try it.** For independent fair bits let the target say whether
the number of ones is odd. Accept any one matching bit. With two
inputs one of three matches gives the correct target. With three
inputs four of seven do. The prior is one half in both. The gains
are $\ln(2/3)$ and $\ln(8/7)$ nats. The only cover uses all groups,
so $K$ changes from $-1$ to $1$. A full count solves either example.
The theorem predicts the sign without the full table once its
independence condition holds. The sign of an atom or the cost of
a particular action is a different question.

[Proof](MATHEMATICAL_RESULTS_GUIDE_CURRENT.md#which-part-of-the-match-rule-sets-the-direction) ·
[Why two is special](MATHEMATICAL_RESULTS_GUIDE_CURRENT.md#the-exact-sign-rule) ·
[Both signs for three or more](MATHEMATICAL_RESULTS_GUIDE_CURRENT.md#when-can-the-mean-gain-change-sign) ·
[Count tests](audit/research/sensor-decisions/groups.py) ·
[Sources and limits](audit/research/sensor-decisions/EXTENSION.md#source-comparisons).
The general proof is written. The finite tests cover selected examples.

<a name="4-can-we-check-a-reported-sign"></a>

### 4. Can a reader check a reported sign?

**Starting point and gap.** Categorical MGW defines a real number. A program usually returns a rounded number. The project connects three-source counts to all informative, misinformative and signed values, then replaces a comparison of rounded logarithms by an exact integer comparison.

**Application.** See the [office and room sign check](#ten-applications-in-order-of-practical-importance). Product arithmetic gave the reference signs. The comparison started with tables, after the file-reading step.

**Explain first.** For the arithmetic start with
[C4](audit/research/result-map/SCOPE.md#c4), which counts matches on
observed rows. To start from a file, first use
[C1](audit/research/result-map/SCOPE.md#c1) and
[C2](audit/research/result-map/SCOPE.md#c2) to relate the bytes to the
table. Subtraction on the ordered rules becomes division of products.
[C11](audit/research/result-map/SCOPE.md#c11) is a general sign identity
also used in a two-source check.

**C5. Exact products and real information means from a decoded count
table.** A tiny positive number on a screen can be zero in exact
arithmetic. Three categorical sources give 18 MGW match rules. For each
rule check three components at two stages, before and after the
subtraction of lower contributions. That gives $18\times3\times2=108$
positions. The project connects the mathematical reader of a count file
to a positive rational product at each position.

**Which count is which?** Three sources have 18 signed atoms. The 108
entries include both components, their difference and both stages.
With **four** sources there are 168 rules in which accepting a match
also means accepting any larger set of matches. Remove the two constant
rules. The remaining 166 give 166 signed atoms. The proof here covers the
three-source report. [Count the rules](MATHEMATICAL_RESULTS_GUIDE_CURRENT.md#from-a-count-file-to-108-real-information-values)

**Calculate one product.** For a query let $N$ be the sample size, $U$
the number of matches, $T$ the number with its target and $V$ the number
with both. The informative factor is $N/U$. The misinformative factor
is $T/V$. All counts are positive for an observed query. Multiply
each factor once per occurrence of its query. Divide the informative
product by the misinformative product to get the signed product.
Division of products also implements subtraction of lower terms.
If the resulting product is $P$, the mean is $\ln(P)/N$ nats. Compare
the numerator and denominator of $P$ to decide the sign of the mean. The mean is negative for $P<1$, exactly zero for $P=1$ and
positive for $P>1$.

Take the observations 000, 000 and 010 in that source order. Match
the first two inputs together. The informative product is
$(3/2)^2\cdot3=27/4$. For a constant target the other product is also
$27/4$, so the signed mean is zero. For a target that copies the
middle input every match already has the query target, and all rows
with the target match. The other product is one. The mean is now
$\ln(27/4)/3$, about 0.6365 nats.

**Same total, different contributions.** For that second target, matching
source 2 alone selects the same rows as matching sources 1 and 2
together. The two rules have equal cumulative means. Every rule
strictly below source 2 accepts a group made only of constant sources,
so it always matches. Each lower mean and atom is zero. Source 2 alone
therefore gets the full 0.6365 nats after rounding. Requiring both
sources adds zero. The [worked correction](MATHEMATICAL_RESULTS_GUIDE_CURRENT.md#from-a-count-file-to-108-real-information-values)
explains the five equal cumulative values and the one nonzero signed atom.
The [four exact tables](audit/research/categorical-decoded-inversion/examples/checked.json)
show the difference for each source group.
[Lean checks of all 432 labels and products](audit/research/categorical-decoded-inversion/checks/FILES.md)
also reject swapping two labels that have the same number.

**Why check the product before rounding?** In one three-observation
test, a constant target makes every signed atom zero. The Rust
calculation returned about $-4.16\times10^{-17}$ nats at the rule
requiring both sources 2 and 3. In a separate constructed table the
rule accepting source 2 or 3 gives an exact product of $9/16$.
At $3(1+10^{17})$ observations the true negative mean is much closer
to zero. A common cutoff large enough to remove the first error
would remove the second value even with perfect arithmetic.

<a href="audit/research/categorical-decoded-inversion/figures/small-sign.svg">
<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/figures/dark/small-sign-dark.svg">
  <img alt="Two different count tables. The error at zero exceeds the magnitude of the real negative mean." src="audit/research/categorical-decoded-inversion/figures/small-sign.svg">
</picture>
</a>

<a href="https://raw.githubusercontent.com/sepahead/pid-rs/main/assets/figures/small-sign.png"><img src="assets/zoom.svg" alt="Zoom in" width="100" height="28"></a>

[Follow both calculations](audit/research/categorical-decoded-inversion/README.md#can-one-small-number-cutoff-preserve-the-right-sign) ·
[Check the four exact cases](audit/research/categorical-decoded-inversion/checks/SMALL.md) ·
[Recheck the Rust comparisons](audit/research/categorical-decoded-inversion/checks/REVIEW.md)

**Use.** Ordinary counts and logarithms suffice for the three-row example.
The proof covers every input accepted by the mathematical reader and
all positions with their assigned labels. It gives a reference against
which to check different orders of calculation. It gives no confidence
interval for the population. Rational products may need large integers.

[Paper](output/pdf/categorical-decoded-inversion.pdf) ·
[Input examples](audit/research/categorical-decoded-inversion/README.md) ·
[Lean product proof](audit/research/categorical-decoded-inversion/stock/JoinProof.lean) ·
[Real means and signs](audit/formal/sxpid3-decoded-real-means/CoordinateProof.lean) ·
[Exact targets and replay](audit/formal/sxpid3-decoded-real-means/README.md) ·
[Two orders of calculation](audit/research/categorical-decoded-product-checks/README.md).
The compiled Rust code, its file handling and its rounding need separate tests.

### 5. When do shorter calculations decide the sign?

**Starting point and gap.** Exact products for categorical MGW can require large integers. The project bounds the same signed value using probability masses for exact patterns of agreement. When the resulting interval includes both signs, the test leaves the sign open.

**Application.** See the [test on small contributions](#ten-applications-in-order-of-practical-importance). The mixture decided eight more signs than the basic two-moment interval. Exact products had decided them already.

**Explain first.** [A9](audit/research/result-map/SCOPE.md#a9) writes one
nonnegative contribution as an integral over a box. Start there.
[A11](audit/research/result-map/SCOPE.md#a11) and
[A12](audit/research/result-map/SCOPE.md#a12) give simpler comparisons.
[C5](#4-can-a-reader-check-a-reported-sign) supplies a check for three inputs.
The new bound does not require the count file or its decoder.

**A13. Tighter bounds from two moments.** Suppose a nonnegative
informative part and a nonnegative misinformative part are nearly
equal. Subtracting two rounded values can give the wrong sign.
An interval gives a lower and an upper limit. For a signed value,
subtract the second upper limit from the first lower limit. Subtract
the second lower limit from the first upper limit. If these two new
limits lie strictly on the same side of zero, the sign is certain.
The interval $[0,0]$ proves zero. Otherwise the interval alone can
leave the sign open.

**How the proof works.** For one observed query list the patterns
of agreement with the query. A pattern records exactly which input
positions agree. Keep the largest patterns, under set inclusion,
that still fail the rule. Use every such pattern, even a pattern
whose probability is zero. Their probabilities are the widths in
an integral for the atom. Any zero width makes that component zero.
Use the original law for the informative part and the law conditional
on the observed target for the other part.

For positive widths, imagine choosing a point uniformly on each
interval from zero to that width. The choices are independent for
this calculation. They make no assumption about dependence between
sensors. Centre the sum of the points by subtracting its mean, divide
by that mean and square. The **two moments** are the average of this
number and the average of its square. [Denuit, Lefèvre and Shaked,
Theorem 5.2](https://files.ele-math.com/articles/mia-01-56.pdf#page=17)
give the classical comparison with two-point distributions.
The project uses the particular integral for MGW, then uses the shape
of the distribution of the sum to obtain a still narrower interval.
The latter method uses a mixture of uniform distributions. Both
limits move strictly inwards for at least two positive widths and
no zero width. With one positive width alone use the basic comparison.
For rational masses all these endpoints are rational. Lean checks the
[strict inequalities](audit/research/component-bounds/Nested.lean#L59)
for a positive component with at least two widths. This says nothing
about a relative error for the difference between two components.

**What changed on the office and room tables?** The same 14 overlapping
tables give 18 signed means each, or 252. The two accuracy columns
count positive components for which the relative error of the
midpoint is certified to be at most four parts per million.
The sign column concerns signed means. A bound on the parts need
not give a small relative error after subtraction.

| Calculation | Signs still open out of 252 | Local parts within tolerance out of 2,085 | Average parts within tolerance out of 184 |
|---|---:|---:|---:|
| Earlier second-order approximation with bounds | 55 | 313 | 0 |
| Convexity using one moment | 17 | 622 | 6 |
| Basic two-moment rule | 8 | 1,019 | 23 |
| Two moments with the mixture | **0** | 1,195 | 29 |
| Exact ratio, then two terms for the logarithm | **0** | 1,284 | 49 |
| Exact ratio, then five terms for the logarithm | **0** | **2,085** | **184** |

Exact products and an earlier high-precision interval calculation
already gave 89 positive, 15 negative and 148 zero signs. The advance
is smaller than the total suggests. Eight tables each have one
occupied cell, giving 144 immediate zeros. Every method settled all
148 zeros. Among the **104 nonzero signs**, the earlier second-order
method settled 49, the basic two-moment method 96, and the mixture
and both logarithm methods all 104.

For tight relative accuracy the five-term calculation wins here.
[A14](audit/research/result-map/SCOPE.md#a14) recovers the exact
logarithm argument from summaries already available for up to three
widths. [A15](audit/research/result-map/SCOPE.md#a15) bounds the
relative error after reduction by powers of two. Four values near
$10^{-80}$ on the room tables in a decimal reference should be exactly
zero. These are arithmetic checks on overlapping tables, with no
claim about new independent data, universal sign resolution or speed.

[Derivation and comparison](audit/research/component-bounds/README.md) ·
[Lean bounds for a local value](audit/research/component-bounds/MomentApplication.lean) ·
[Strict narrowing](audit/research/component-bounds/Nested.lean) ·
[Averages and sign](audit/research/component-bounds/MixtureApplication.lean) ·
[Exact ratios](audit/research/component-bounds/SmallWidth.lean) ·
[Logarithm accuracy](audit/research/component-bounds/LogGuarantee.lean) ·
[Solver scope](audit/research/component-bounds/smt/PLAN.md) ·
[Counts](audit/research/component-bounds/results.json) ·
[Second calculation](audit/research/component-bounds/recount.py).
The Lean proof compares integrals directly. It does not need a
numerical integration or a fitted distribution of sensor errors.

### 6. What does an extra stimulus bit add?

**Starting point and gap.** An ordinary information difference gives the total gain from a third reading. It hides cancellation. The project groups the five relevant three-source MGW atoms and tracks positive and negative contributions separately. A different PID can divide the same total differently.

**Application.** See the [neuron simulation](#ten-applications-in-order-of-practical-importance). The five contributions explain the cancellation. Predicting an omitted stimulus level is a separate test.

**Explain first.** [A2](audit/research/result-map/SCOPE.md#a2) gives the
sum of the contributions. [E1](audit/research/result-map/SCOPE.md#e1)
lists the five positions missing from the sum for the first two
readings. Subtract that sum from the sum for all three. Use
[A9](audit/research/result-map/SCOPE.md#a9) or the published component
nonnegativity result for the bounds. The subtraction alone needs
no sign assumption.

**E2. The budget of a third source.** Keep two input ranges.
How much can a third input change the explanation? Only five
of the 18 three-input MGW positions remain after removing all
terms for the original pair. Their mean informative parts sum to the
uncertainty in the third input given the pair. Call this conditional
entropy $A$. Their mean misinformative parts sum to the uncertainty
left when the target is also known. Call that $B$. Each part is
nonnegative. The five signed contributions sum to $A-B$. The sum
of their magnitudes lies between $A-B$ and $A+B$. First average each signed term over observations. Then take its absolute value.

**Check on one archived simulation.** Give the 651 settings of
the model of [Shai and colleagues](https://doi.org/10.1371/journal.pcbi.1004090)
equal weight. The first two readings group the requested basal
and tuft input counts into ranges of width 100, starting at zero.
Set the extra bit to one if the original basal count exceeds the
original tuft count. Set it to zero otherwise, including at a tie. The target distinguishes no spikes, one or two, and three
or four.

| Position | Signed categorical MGW contribution in nats |
|---|---:|
| Extra bit alone | −0.059624 |
| Basal range with bit | +0.032757 |
| Tuft range with bit | +0.002725 |
| Shared by those last two pairs | +0.014511 |
| All three together | +0.021187 |

The sum is 0.011556 using these rounded numbers and 0.011554 from
the original counts. The [Williams–Beer minimum](https://arxiv.org/abs/1004.2515)
puts the entire gain at the last position in this example. Conditional
mutual information gives the total. Neither total specifies those
opposing MGW terms. This is a distinction between definitions.
It does not establish a biological mechanism.

**How useful was the bit?** With the full table, choosing the most
frequent class in each group gave 486 correct out of 651 either way.
For each test, withhold one basal level or one tuft level in turn.
Add one training count per class. Predict the most probable class,
taking the lowest class at a tie. An empty training group has three
equal counts after the addition. At width 100 the mean log loss fell
in both tests, but correct calls fell from 465 to 464 and from 461
to 454. At width 50 both losses rose. Additional information on the
full grid does not guarantee a better fitted rule on an omitted level.

[Five positions](MATHEMATICAL_RESULTS_GUIDE_CURRENT.md#five-positions-account-for-a-third-categorical-source) ·
[Derivation](audit/research/categorical-third-source-budget-sharpness/README.md) ·
[Proof in print](output/pdf/categorical-third-source-budget-sharpness.pdf) ·
[Simulation inputs and counts](audit/research/dendritic-stimulus-resolution/README.md) ·
[Prediction results](audit/research/dendritic-stimulus-resolution/README.md#performance-when-an-input-level-is-withheld) ·
[Study in print](output/pdf/dendritic-stimulus-resolution.pdf).
The identities have a written proof. Agreement on this grid cannot
establish a population law for repeated trials.

### 7. Which readings could be genuine?

**Starting point and gap.** Categorical MGW specifies which rows match a group of readings. A fault model instead specifies which fields can change. The project shows when the two descriptions select the same rows. That equivalence cannot supply probabilities for faults.

**Application.** See the [office fault experiment](#ten-applications-in-order-of-practical-importance). The threshold specifies which rows to pool. The comparison of forecasts required a separate experiment.

**Explain first.** [J1](audit/research/result-map/SCOPE.md#j1) identifies
the permitted sets of unchanged fields. Count the other fields.
This also gives a direct proof. [J3](audit/research/result-map/SCOPE.md#j3)
concerns information cost and [J4](audit/research/result-map/SCOPE.md#j4)
concerns possible targets. Neither proves which forecast will win.

**J2. Threshold antichains give Hamming balls.** A message contains
four sensor readings. At most one field could be wrong. The clean
input must agree on some three fields. Conversely, if it agrees on
some three, at most one substitution can explain the message.
For $m$ fields and an integer limit $0\le f<m$, take every group
of $m-f$ fields. No such group contains another. This is an
**antichain**. The union of the MGW matches is exactly the set
of inputs differing in at most $f$ places. That set is called a
**Hamming ball**. A field may be replaced by its own value.

**Why use this fact?** Counting differences already tests membership.
The project identifies the matching rule that has this meaning.
A clean row that agrees in all four fields belongs to four matching
triples. It must contribute its count only once. The result gives
a set of possibilities. It cannot say which is most likely.

**Test on recordings.** Fit a forecast on 8,143 rows from one office.
Each of temperature, relative humidity, light and carbon dioxide
takes one of four levels. Pool training rows within the allowed
distance of each report. Add one count for each possible occupancy
label. For example, number each field from 0 to 3 in the order above.
For report $(3,3,0,3)$ and one selected field the rule finds 18 empty
and 13 occupied rows. It gives $14/33$ for occupancy. If the selected
field is set to high, counting all four choices for every training
row gives 18 ways to see this report with no occupant and four with
an occupant. Divide each count by four before adding one per label.
The forecast is now $(4/4+1)/(22/4+2)=4/15$. Compare on the same earlier 2,665 and later 9,752 rows.
Select one or two fields uniformly for each row. Replace each selected
level by a uniformly chosen different level or set all selected fields
to high. A field already high may stay high. The rule knows **how
many fields were selected**, without knowing which ones. Requiring
every selected field to change gives exactly that many differences.
The ball then also includes closer rows that the channel cannot produce.

There are two recordings, two selection sizes, two replacement
rules and five simple comparisons. The alternatives match the full
report, use the training prior for unseen reports, average forecasts
for subsets, average single-field forecasts or always use the prior. The consistency forecast had
lower mean log loss in 39 of 40. Averaging over all allowed
replacements and the earlier test with 20 draws per row gave the
same win count. Eight of the earlier intervals using 720-row blocks
included zero. Forecasts using the actual mechanism did better in
9 of 16 comparisons. The two fitted rules ranked on opposite sides of
consistency in five of eight conditions. They differed in the count added
to each label and in the forecast for reports with zero training weight.
[Testing both choices separately](audit/research/fault-tolerant-shared-exclusions/EXPOSITION.md#79-why-does-the-winning-rule-change)
traces three reversals to the count and two to the fallback. In four separate
worst-case tests, each forecast faced its own most damaging allowed
report. The constant won all four. These are simulated changes on
recorded rows. No measured field failure rate follows.

[Paper and assumptions](audit/research/fault-tolerant-shared-exclusions/EXPOSITION.md) ·
[PDF](output/pdf/fault-tolerant-shared-exclusions.pdf) ·
[Lean proof of the event](audit/research/fault-tolerant-shared-exclusions/lean/FaultTolerantInformation.lean) ·
[Earlier draws](audit/research/fault-tolerant-shared-exclusions/results/experiment-v3.json) ·
[All replacements](audit/research/fault-tolerant-shared-exclusions/python/average.py) ·
[Original two rules](audit/research/fault-tolerant-shared-exclusions/results/average.json) ·
[Four matched combinations](audit/research/fault-tolerant-shared-exclusions/results/fallback.json).
The forecast, smoothing and performance are separate project choices
and observations. The set identity does not prove a forecasting advantage.

### 8. How much does the definition matter?

**Starting point and gap.** This compares two distinct definitions. One is categorical MGW. The other optimizes over probability tables with prescribed margins. Neither definition alone bounds how far apart the two answers can be. The project gives the sharp range under a stated sign symmetry.

**Application.** See the [neuron and alarm comparison](#what-the-mathematical-examples-establish). The sign of a contribution depends on the definition. The useful action depends on the costs.

**Explain first.** For two inputs, subtract the shared term from each
single-input information value. [A2](audit/research/result-map/SCOPE.md#a2)
explains how the four terms sum. For the comparison also define the
joint distributions allowed by BROJA. They keep each input together
with the target distributed as before. Reduce both definitions under
the symmetry before comparing them. The decision result needs a
separate count of errors.

**G1. Sharp bounds for a symmetric response.** Represent an input,
a context and a response by signs, each positive or negative. Suppose
simultaneously reversing all three signs preserves the probability
of every triple. Compare categorical MGW with the optimization of
[Bertschinger, Rauh, Olbrich, Jost and Ay (BROJA)](https://arxiv.org/abs/1311.2852v2).
Here the unit is **bits**. Subtract BROJA redundancy from MGW
redundancy. The same difference applies to synergy because the
single-input and joint information values are fixed. The project
bounds this difference between zero and $\log_2(4/3)$, about 0.415
bits. Both limits are attainable.

**Example.** Let the input and context be independent fair signs
and let the response copy the input. Of the three equally likely
pairs matching either sign, two give the observed response.
Its probability rises from $1/2$ to $2/3$. MGW redundancy is
$\log_2(4/3)$. BROJA redundancy is zero since the context carries no
information alone and this decomposition is nonnegative. This example
attains the upper limit while leaving no error for the context to fix.

**Why it matters.** Under this symmetry, with one unit per mistake
and zero otherwise, the best single reading ties the pair for the
minimum error rate. Either action is optimal at a tie. A particular
weaker reading can do worse. A probability forecast asks a different
question. Test symmetry and compare conditional response frequencies
before interpreting a neural experiment. Neither the example nor
the proof demonstrates learning, recall or a causal role for context.

[Definition, literature and proof](MATHEMATICAL_RESULTS_GUIDE_CURRENT.md#sharp-bounds-for-a-symmetric-response) ·
[Error calculation](MATHEMATICAL_RESULTS_GUIDE_CURRENT.md#count-mistakes-before-interpreting-synergy) ·
[Lean analytic proof](audit/research/symmetric-response/SymmetricProof.lean) ·
[Four checked statements](audit/research/symmetric-response/SymmetricChecks.lean) ·
[Calculations and limits](audit/research/symmetric-response/README.md).
The formal calculation checks the analytic comparison for an agreement
probability strictly between zero and one. The reduction from
the two PID definitions and the endpoint cases have separate arguments.

### 9. Did recoding change the explanation?

**Starting point and gap.** In a finite PID with the usual ordering of source groups, each subset information is a sum of atoms. Categorical MGW is one example. The project asks how much those atoms must have moved after a change of code, even when only subset totals remain.

**Application.** See the [test of stored sensor values](#ten-applications-in-order-of-practical-importance). This calculation detects a changed explanation. Scoring the recoded observations tests a different claim.

**Explain first.** [F6](audit/research/result-map/SCOPE.md#f6) gives
one sum of changes per subset. Draw one order of adding readings.
Use the triangle inequality at each step. This proves the lower
bound. Showing that no stronger bound follows from the same
equations needs an additional construction.

**F7. The best lower bound from the information changes.** Compare
two encodings with the same target and the same labelled input
positions. Total information can stay almost unchanged while large
positive and negative changes cancel. Measure movement by adding the
absolute changes of the signed average atoms. Suppose a report retains only
the change in information about the target for each subset of inputs.

Start with zero for the empty subset. Add one input at a time until
all are present. At each step take the absolute difference between
the changes for the new and previous subsets. Add those distances.
Repeat for each input order and keep the largest sum. For example,
if one order gives changes $0,0.2,0.1,0.3$ nats, its sum is
$0.2+0.1+0.2=0.5$ nats. Looking only at the end gives 0.3.
This arithmetic example illustrates the rule.

**Why the bound holds.** Along an order each atom starts contributing
as soon as one of its groups is complete. It enters once. The absolute
change at that step cannot exceed the sum of the absolute changes
of those entering atoms. The project proves that no larger lower limit
follows from just these linear identities. To prove optimality, assign to each subset the largest total decrease
along a path to it. Adding this function to the observed changes makes
them nondecreasing. Express each of the two nondecreasing functions
by the first subsets that reach each level. Subtract the resulting
weights to attain the bound. Whether actual probability laws can attain
that minimum is a separate question.

**Test on tables.** With three sources there are seven nonempty subsets
and six orders. In 30 comparisons the result improved an earlier
bound in six and tied it in 24. For the 6 February office table the
bound increased from 0.068741 to 0.119510 nats. Actual movement was
0.568537 nats. A tolerance of 0.1 nats illustrates the consequence.
The second bound rules out preservation within tolerance. The first
leaves it open. With the full tables compute the movement directly.
Neither bound predicts how well a classifier will work after retraining.

[Proof and tables](audit/research/source-coupling-compression/EXPOSITION.md) ·
[PDF](output/pdf/source-coupling-compression.pdf) ·
[Exact check of 48 signed inequalities](audit/research/source-coupling-compression/verification/chain_lower_certificate.py) ·
[Related solver inputs](audit/research/source-coupling-compression/evidence/algebra/coalition-cuts.smt2).
The solver inputs check a related lower bound. They do not prove
the general minimum over all orders.

### 10. What if a rare case is missing?

**Starting point and gap.** Categorical MGW scores a local observation only when it has positive probability. If an observation disappears, its second local score is undefined. The project bounds the change in the average over the respective supported observations. This still requires a separate sampling argument for statistical use.

**Application.** See the [test of repeated rows](#which-checks-support-the-numbers). A second result on dependence is needed to choose the sampling error.

**Explain first.** [D4](audit/research/result-map/SCOPE.md#d4) separates
the change on common cases from the remaining mass.
[D5](audit/research/result-map/SCOPE.md#d5) handles unions of matches.
Sum the resulting errors with the absolute coefficients used to obtain
an atom. Only then add [D7](audit/research/result-map/SCOPE.md#d7) if
the question concerns repeated sampling.

**D6. Averaged atom bounds.** A possible observation can have zero
count in a sample. Keep the finite set of possible values, the matching
rules and their order fixed. Let two probability tables differ by
a distance equal to half the sum of the absolute cell differences.
The project bounds how much an average atom can change, including
when a zero cell becomes positive. It uses the probability common to
the two tables and accounts separately for the mass left over in
each. It never needs a local logarithm for an absent observation.

**What else is required?** A bound on changes between tables does
not supply a sampling probability. To draw a conclusion about a
population, combine D6 with a sampling result such as D7. The
[dependence argument](DEPENDENCY_COLORED_SXPID_CONCENTRATION.md)
uses [Janson's concentration method](https://doi.org/10.1002/rsa.20008).
Fix the coding, sample size and groups before collection. Each row
has the same distribution. Rows within each group must be mutually
independent. Groups may depend on each other.

**Worked design.** Two binary inputs differ on exactly the rows
with response 1. The four input pairs occur equally often. The
observed signed MGW synergy is $\ln(4/3)$ nats. The same 30,000
stored rows can arise from two different designs. The following
95% intervals round outwards.

| Hypothetical sampling plan | Interval for population synergy in nats | Is positivity certified? |
|---|---:|---|
| 30,000 independent trials | 0.0058 to 0.5695 | Yes |
| 10,000 independent trials stored three times each | −0.1778 to 0.7531 | Unresolved |

Put one copy per trial in each of three groups in the second design.
The extra copies give no new independent trials. Direct counting
recovers the observed value in either case. It cannot identify the
sampling plan. Neither interval allows selecting the coding after
looking at the data or stopping as soon as the sign looks favourable.

[Full proof](SUPPORT_CHANGE_TOLERANT_AVERAGED_SXPID_CONTINUITY.md) ·
[PDF](output/pdf/support-change-tolerant-averaged-sxpid-continuity.pdf) ·
[Worked interval calculation](audit/research/sensor-decisions/README.md#can-30000-observations-settle-the-sign) ·
[Lean ingredients](audit/formal/lean/PidFiniteConvergence/SupportChangeContinuity.lean) ·
[Exact scope](audit/research/result-map/LEAN.md#supportchangecontinuity) ·
[Counterexamples](claims/SX-SUPPORT-FREE-CONTINUITY-001/failures/exact-counterexamples.md).
The formal ingredients include residual bounds. They do not certify
that rows in a recording are independent or that a study followed its plan.

## Two shorter decision examples

These two results use familiar rules for predicting and pricing a reading.
They show when a decomposition is optional. [G5](#does-equal-synergy-imply-equal-value)
keeps both sensors available. [J5](#is-a-backup-worth-buying) changes
which readings arrive.

### Does equal synergy imply equal value?

**Use.** See the [test of an extra sensor](#ten-applications-in-order-of-practical-importance). This pair of distributions explains why the study scored the extra reading directly.

**Explain first.** Start with the four contributions in
[A2](audit/research/result-map/SCOPE.md#a2). Use the chain rule for
mutual information to subtract the first reading's contribution
from the total. [G4](audit/research/result-map/SCOPE.md#g4) explains
why the difference measures the ideal log-loss saving.

**G5. Same synergy, different conditional information.** Take three
independent fair bits $A,B,U$. Each of their eight triples is equally
likely. The target is the pair $(A,B)$. Keep the first reading $A$
fixed. Choose either the unrelated $U$ or the missing $B$ as the
second reading. All readings here are available and correct.

For either choice, four cases match the first reading and four
match the second. Two match both. The union has six cases, two
with the actual target. The target's probability thus rises from
$2/8$ to $2/6$. The shared term is $\ln(4/3)$ nats.

**The two choices.** The extra information given the first reading
is called conditional mutual information. It is the second unique
term plus synergy. The second unique term is the information in the
second reading alone minus the shared term.

| Second reading | Information alone | Extra given the first | MGW synergy |
|---|---:|---:|---:|
| Unrelated bit | 0 | 0 | $\ln(4/3)$ |
| Missing bit | $\ln2$ | $\ln2$ | $\ln(4/3)$ |

One bit is $\ln2$ nats. The unrelated reading has a negative unique
term that cancels its positive synergy. The project keeps the same
population, first reading and target while changing only the added
reading. This disproves selection by synergy alone. Conditional
mutual information already answers the ideal log-loss question.
For a fitted rule, compare actual losses on the same unused cases.

[Worked table](MATHEMATICAL_RESULTS_GUIDE_CURRENT.md#equal-synergy-can-conceal-a-useless-reading) ·
[Report and scope](audit/formal/lean-mgw-fixed-world/PUBLICATION.md) ·
[21 Lean targets](audit/formal/lean-mgw-fixed-world/PidMgwFixedWorld/RawTargets.lean) ·
[Proof](audit/formal/lean-mgw-fixed-world/PidMgwFixedWorld/Candidate.lean) ·
[Replay record](audit/formal/lean-mgw-fixed-world/LATER_EXECUTION.json).
The formal comparison includes both synergies and both conditional
information values. It gives no general ranking of sensors.

### Is a backup worth buying?

**Use.** See the [cameras and sound](#what-the-mathematical-examples-establish). The formula prices failures when the delivery pattern is observed.

**Explain first.** Use [G4](audit/research/result-map/SCOPE.md#g4)
within each observed pattern of delivered readings. For the extra
interpretation in terms of atoms use the sums in
[A2](audit/research/result-map/SCOPE.md#a2).
[G5](#does-equal-synergy-imply-equal-value) is a useful warning.
It is not a premise.

**J5. Availability-weighted gain.** A second sensor copies the first
perfectly. It can still help if the first fails to arrive. Define a pair
of delivery bits. A 1 means that the corresponding reading arrives.
Let $p_{01}$ be the probability that only the second arrives and
$p_{11}$ the probability that both arrive. Both ideal predictors
see the full pair of delivery bits, even before adding the second
reading. The pair of bits must be independent of the complete data,
including the target. The two bits may depend on **each other**.

For the known finite population, let $I$ be the target information in
the second reading alone. Let $J$ be its extra information given the
first. Average over the four delivery patterns. Without the second
reading there is no change. With only the second, the saving is $I$.
With both, it is $J$. Thus the mean reduction in natural log loss is
$p_{01} I+p_{11} J$ nats. The project connects these weights to
the actual categorical MGW atoms. A shared bit matters when the
first reading is absent. A contribution that requires both matters
only when both arrive.

**Worked price.** Suppose each sensor gives the same fair target
bit. Then $I=\ln2$ and $J=0$. If the delivery rates are 0.8 and
0.9, the probability of delivery only by the second can be as low
as $0.9-0.8=0.1$ or as high as $1-0.8=0.2$. Both cases are possible.
Suppose the application values the price at $0.15\ln2$ nats per
prediction. Buy only for a strictly greater saving. At the first
endpoint do not buy. At the second buy. Independent deliveries give
$0.2\times0.9=0.18$ and the decision is to buy.

**Limit.** Direct averaging over delivery patterns suffices. For a
real installation measure joint outages. If the missing data themselves
carry information about the target, calculate the distribution within each pattern. Using
the unconditional values above can then give the wrong answer.

[Proof](MATHEMATICAL_RESULTS_GUIDE_CURRENT.md#the-added-value-of-a-second-reading) ·
[Price comparison](MATHEMATICAL_RESULTS_GUIDE_CURRENT.md#is-a-backup-worth-the-price) ·
[Lean model](audit/research/statement-proofs/Availability.lean) ·
[Actual union and increment](audit/research/statement-proofs/extensions/PairOrder.lean) ·
[More than two sources](audit/research/statement-proofs/extensions/AvailabilityOrder.lean) ·
[Failures of weaker assumptions](audit/research/statement-proofs/extensions/MaskChecks.lean) ·
[Finite enumeration](audit/research/statement-proofs/smt/enumerate.py).
An identity using an arbitrary shared term would also work for the
wrong match rule. The separate union check is essential.

## What pid-rs adds to shared exclusions

**A gripper stores one number. What can its controller do with it?** For each pair of touch and motor current readings, select all cases that match either reading. Count each case once. The stored number is the fraction of these cases with contact. This is the probability used by the categorical shared exclusions of [Makkeh, Gutknecht and Wibral (MGW)](https://arxiv.org/abs/2002.03356v5).

The project constructed two populations, P and Q. In each, 102 cases have equal probability. Touch has two states and current has three levels. Each of six input pairs occurs 17 times. List all three current levels for the first touch state, then repeat for the second state. The contact counts are `9, 8, 1, 16, 1, 10` in P and `16, 1, 1, 9, 8, 10` in Q. Each matching pool has 51 cases with the same touch plus 34 with the same current, less 17 counted twice. For example, the first report in P is `(9 + 8 + 1 + 16) / 68 = 1/2`.

The numbers of contacts per pair are the same up to a change of order. A controller that sees the pair can therefore attain the same minimum cost in both populations for any common finite set of actions and any finite cost that depends only on action and contact.

**Once the controller keeps only the number, the choice of rule matters.** Charge three units for missing contact, two for a false alarm and zero for a correct decision. Each controller knows its own population. The table gives total cost over 102 cases. Lower is better.

| Information available | Rule | P | Q |
|---|---|---:|---:|
| No reading | Always report contact | 114 | 114 |
| Touch alone | Best action for each touch value | 102 | 102 |
| Motor current alone | Best action at each current level | 78 | 78 |
| Both readings | Best action for each pair | 56 | 56 |
| Stored number | Act as if it were the true probability. Report contact at or above 2/5 | 120 | 131 |
| Stored number | Choose the best single increasing threshold | 89 | **85** |
| Stored number | Choose the best action for each distinct number | **72** | 78 |

A simple comparison matters here. Current alone costs 78. That beats both increasing thresholds and ties the lookup for Q. If the interface permits any number, the full probability of contact has only five possible values in either model and attains 56. The cost of the restriction comes from **which** number is stored.

Why does the ranking change? In P, the smaller report 19/68 has contact rate 8/17. The larger report 35/68 has contact rate only 1/17. A lookup can report contact for the smaller number alone. An increasing threshold cannot. Let $p$ be the probability of contact given the information used. Reporting contact costs $2(1-p)$ in expectation. Silence costs $3p$. Thus the cutoff is $2/5$, with a tie resolved in favour of reporting contact.

**The distinction also matters for information.** Log loss is the negative natural logarithm of the probability assigned to the actual outcome. The average saving over the overall contact rate is signed MGW redundancy when the controller uses the stored probability directly. It is mutual information when the controller uses the actual contact rate at each stored number. Values below are in nats per case.

| Mean saving relative to the prior | P | Q |
|---|---:|---:|
| Use the stored probability | −0.000650 | +0.000680 |
| Use the contact rate for each number | 0.171332 | 0.166253 |
| Loss due to the discrepancy between these two probabilities | 0.171982 | 0.165573 |

P gives a worse probability forecast but retains more information. In fact, a conversion of P's numbers reproduces Q's joint distribution of reports and contact without seeing the contact label. The conversion changes the order of the numbers. This explains why choosing an action separately at each reported value can do at least as well in P, even when a threshold does worse.

Blackwell's comparison of experiments, as given by [Rauh and colleagues, Theorem 1](https://arxiv.org/pdf/1701.07602v3#page=2), and [Bröcker's decomposition of forecast scores](https://arxiv.org/abs/0806.0813v2) supply the general principles. **The project adds the conversion, the exact cost ranges and a test of rounding** for these pooled forecasts. The [calculation](audit/research/sensor-decisions/decoding.py) tries all 32 and 16 lookup rules and all six and five increasing thresholds. The [Rust comparison](audit/research/sensor-decisions/compiled.py) checks the information values. The [direct calculation](scripts/check-reader-examples.py) recalculates both tables from labelled cases. Direct scoring also answers the cost question. These are models. Test a fitted controller on new episodes at the precision of the device.

[Counts and derivation](audit/research/sensor-decisions/README.md#which-number-should-the-controller-keep) · [Illustrated guide, pages 54–60 and 64–67](output/pdf/mathematical-results-guide-current.pdf) · [Checks and adverse examples](audit/research/sensor-decisions/REVIEW.md#decision-rules-on-13-december)

### Why the new mathematics and statistics matter

A labelled table identifies the least costly actions **on that table**. It leaves three questions open. Which details of the table matter? Does a rule work for an entire class of systems? Does an observed difference hold for the population?

**Which details matter?** The two models above have the same entropies for every subset of variables and the same two-source results under both Williams–Beer and the optimization of Bertschinger and colleagues. The project examples prove that these summaries cannot determine the sign of the log saving for this particular matching rule. The MGW definition gives that saving directly.

A second pair of [24-case models](audit/research/sensor-decisions/README.md#which-decision-survives-storage) shows the limit. Even all four mean MGW atoms agree. Now charge **one unit for a miss and four for a false alarm**. The new threshold is $4/5$. The full pair costs 8 in each model. The best lookup costs 10 in A and 8 in B. In A, one report mixes two contacts in two cases with four contacts in six. Separate decisions cost 0 plus 4. A common decision costs at least 6. With the earlier costs of three and two, the pair and the lookup each cost 9 in both models. Check the loss and the contact rate at each stored value.

**When does matching help?** The [project proof](MATHEMATICAL_RESULTS_GUIDE_CURRENT.md#how-many-readings-must-match) uses a known coefficient. Select groups of inputs so that together they cover all inputs. Count the selections with an odd number of groups and subtract the count with an even number. Suppose that the target is independent of each vector obtained by deleting one input. A negative coefficient gives a negative average log saving if the full input is informative. Zero gives zero. One and two give positive savings for an informative full input. At three or above either sign is possible. This is the cumulative MGW value at the matching rule. For two inputs and a binary target, an increasing threshold on the probability from either match then cannot beat the best constant. With four independent fair bits and their parity as target, requiring at least one, two, three or four matches makes majority prediction wrong, right, wrong and right. The proof also explains how a better logarithmic score can increase decision cost.

**Can a smaller decomposition bound a larger one?** [Ehrlich and colleagues (2023)](https://arxiv.org/abs/2209.10438v2) weight each atom by the smallest number of inputs in one of its groups. This gives a measure called representational complexity after division by the total information. In the [new examples and proof](MATHEMATICAL_RESULTS_GUIDE_CURRENT.md#how-many-neural-readings-must-be-kept-together), the inputs are grouped into tuples without losing a value. Total mutual information is positive. Both published comparisons can fail with signed categorical MGW atoms. Four equiprobable cases give 0.939614 against a proposed lower bound of 1. Fourteen give 2.155317 against an upper bound of 2. The replacement uses the informative and misinformative parts separately. It can settle a question or leave it open. This [version-specific analysis](audit/research/sensor-decisions/EXTENSION.md) has no recorded confirmation from the authors or publisher. It does not reassess their network measurements.

**What can a sample establish?** The [statistical argument](#categorical-sxpid-under-a-dependency-coloring-new-project-analysis) combines a frequency bound for dependent observations with the project's estimate of how the atoms change when probabilities move. In the same 30,000-row example it distinguishes independent trials from repeated copies. The sign guarantee depends on the sampling plan. The exact table alone cannot supply it.

The proofs and [replay](audit/research/sensor-decisions/EXTENSION.md) use the stable two- through four-source Rust calculation as a check. The new rules and bounds are offline derivations. They add no estimator or public interface. [What pid-rs enabled and what still needs measurement](MATHEMATICAL_RESULTS_GUIDE_CURRENT.md#what-did-the-additional-mathematics-change)

### Other decisions that need different tests

| Question | What the project adds | Why it matters |
|---|---|---|
| Does a higher synergy value mean better prediction? | [Sharp bounds for a symmetric response](audit/research/symmetric-response/README.md) with an exact proof of how the difference changes | The two definitions can differ by about 0.415 bits while the best single input predicts as accurately as the pair. Even identical averaged decompositions can hide different costs. |
| Can a controller pool trials matching either input? | [A sign reversal with as few as five occupied pairs](audit/research/sensor-decisions/README.md). The minimum assumes a binary target, equal pairwise distributions and equal optimal full-input risks for every finite loss on actions and target labels. | The Williams–Beer minimum and the optimization of Bertschinger, Rauh, Olbrich, Jost and Ay agree across populations. Signed MGW redundancy shows that pooling reduces mean logarithmic loss in one and increases it in the other. Direct scoring also decides this question. |
| Is the sign reliable beyond the observed table? | [A worked finite-sample bound](audit/research/sensor-decisions/README.md#can-30000-observations-settle-the-sign) that allows empty cells and specified dependence | A positive MGW synergy passes the fixed 95% sign check for 30,000 independent binary trials. Storing 10,000 trials three times gives the same table and leaves the sign unresolved under this bound. |
| Can a rare event or rounding hide a contribution? | [Exact products and a proof for every entry of a three-source report](audit/formal/sxpid3-count-intervals/README.md) | Check the sign on the supplied counts, even when terms nearly cancel. The proof does not certify the compiled program or settle sampling error. |
| Where should another sensor go? | [A recovery test using intersections of surviving sensor groups](audit/research/sensor-decisions/README.md) | A third copy can correct a hidden error while adding zero clean information. The conclusion needs a justified set of possible readings and faults. |

## How the mathematical results fit together

Start with the quantity to explain, the observations and the decision. The first map groups 103 selected mathematical statements, including prior results. The letters carry over to the applications. Each arrow gives a reading direction. The [topic register and sources](audit/research/result-map/README.md) explain the scope. The [formal dependency graph](audit/formal/sxpid3-count-intervals/DEPENDENCIES.md) gives proof dependencies for the count and interval work.

<a href="audit/research/result-map/research-routes.svg">
<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/figures/dark/research-routes-dark.svg">
  <img alt="From categorical matches or continuous reference measures to ten groups of mathematical results" src="audit/research/result-map/research-routes.svg">
</picture>
</a>

<a href="https://raw.githubusercontent.com/sepahead/pid-rs/main/assets/figures/research-routes.png"><img src="assets/zoom.svg" alt="Zoom in" width="100" height="28"></a>

<a href="audit/research/result-map/research-decisions.svg">
<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/figures/dark/research-decisions-dark.svg">
  <img alt="How neural trials, robot measurements, sensor placement, control and continuous signals use the results" src="audit/research/result-map/research-decisions.svg">
</picture>
</a>

<a href="https://raw.githubusercontent.com/sepahead/pid-rs/main/assets/figures/research-decisions.png"><img src="assets/zoom.svg" alt="Zoom in" width="100" height="28"></a>

### What the counts mean

The [register](audit/research/result-map/topics.json) selects one title for each statement. A theorem states a main result. A proposition states another result. A lemma is a step used in a proof. A corollary follows from another result. A title can have several [evidence labels](audit/research/result-map/README.md).

| Selection in this revision | Theorems | Propositions | Lemmas | Corollaries | Total |
|---|---:|---:|---:|---:|---:|
| All selected statements, including prior work | 37 | 50 | 5 | 11 | 103 |
| Project derivation without a prior-result label | 29 | 44 | 4 | 10 | 87 |
| With the formal-check label L | 14 | 17 | 2 | 4 | 37 |
| With the execution label E | 12 | 20 | 0 | 5 | 37 |

Read each row separately. The last two rows share 16 statements. L can cover one step of a proof. E can cover one set of inputs. The [statement review](audit/research/result-map/SCOPE.md) also points to relevant formal steps outside the labels. The 37 entries with L are 35.9% of this selection. The percentage measures entries with that label. It cannot measure how much of each proof a computer has checked. Of the 15 entries marked as prior results, the project also derives 12. One further entry records a bounded counterexample. Seven entries in all carry the counterexample label. A project derivation can prove a known fact again. A proof in Lean covers the stated mathematical model. Tests of a program and checks with a logical solver have their own scope.

One [Lean project on finite alphabets](audit/formal/LEAN_4_33_FREEZE_AND_REPLAY.md#replay-and-nonclaims) has **246 named theorems** in eight modules. They are part of [339 declarations](audit/research/result-map/LEAN.md), which also include 84 definitions, 7 inductive types, a structure and an abbreviation. They include steps in longer proofs. A separate [Lean proof about relabelling](audit/research/partition-agreement/README.md) uses 15 named theorems for one entry in the first table. Two of those theorems test what fails under a larger constant or a missing assumption. The [detailed count](audit/research/result-map/README.md#how-to-count-the-results) separates these steps, named bounds, counterexamples and solver checks.

Three [connected sets of proofs](audit/research/statement-proofs/README.md) cover parts of 23 titles. They have **393 named theorems among 568 declarations**. This includes 12 theorems from the earlier fault model. The [last set](audit/research/component-bounds/README.md) proves the new comparisons for small contributions. The 79 checked uses of the results and their 79 altered versions test whether particular assumptions and conclusions match. The [evidence by statement](audit/research/result-map/SCOPE.md) distinguishes a complete argument from a formal step and records further relevant proofs outside the selected labels. These numbers must stay separate. No count is a count of discoveries.

**What can these results check?**

- [Matching rules](audit/formal/lean-sx-dnf-order/EXPOSITION.md) specify when one pattern of sensor matches implies another. [Forecasts and decisions](audit/research/sensor-decisions/README.md) separate a gain in logarithmic score from a reduction in the least expected cost.
- [Bounds for categorical data](READING_INDEX.md#which-conclusions-survive-sampling) allow a previously empty cell to acquire probability. A separate sampling bound allows dependence when the rows can be divided into specified groups of independent observations.
- [Exact integer products](audit/formal/EXACT_LOG_PRODUCT_SXPID2_ASSURANCE.md) can settle a sign on an observed count table. For [selected sums](MATHEMATICAL_FOUNDATIONS_2026_11.md#52-represented-binary64-and-quantizer-assurance), the code adds the stored 64-bit floating-point inputs exactly in any order, then rounds once. The inputs can already contain error.
- [Continuous examples](READING_INDEX.md#when-the-inputs-are-continuous) require a choice of scale and reference measure. The [hyperbolic result](MATHEMATICAL_FOUNDATIONS_2026_11.md#a-proved-population-level-transfer-and-why-it-stops-there) gives a limit as neighbourhoods shrink under stated density assumptions. The experimental hyperbolic estimator measures pairwise mutual information only.

## Method provenance and claim boundary

**New in pid-rs** identifies a derivation, example, test, implementation or measurement made here. Establishing scientific priority requires a separate study of earlier work. The [method catalog](METHODS.md) and [machine-readable version](method-catalog.json) distinguish published definitions, combinations of methods, project tools, external comparisons and unsupported requests.

The Rust core uses natural logarithms. A unit of information is a nat. Python calls the same core. Choose the model from the measurement process.

- **Categorical shared exclusions (SxPID).** One observation records all source states and the target
  together. A distinct joint tuple is a key. Its count divided by the number of observations
  gives its empirical probability mass. These masses form the probability mass function (PMF).
  Choose a query and a collection of source groups. An observation matches if it agrees with the query
  on every source in at least one group. At an observed complete state, the informative term is
  minus the natural logarithm of the fraction of matching rows. For the misinformative term, use
  the matching fraction among rows with the observed target. Subtract the second term from the
  first to obtain the signed shared information. [Four observations worked by hand](TERMINOLOGY.md#from-four-observations-to-one-information-value) · [Shared exclusions, Williams–Beer and direct class choices on the same robot records](audit/research/robot-wrist-slope-signs/EXPOSITION.md#what-changes-with-a-different-definition-of-shared-information) · [Makkeh, Gutknecht and Wibral (2021)](https://doi.org/10.1103/PhysRevE.103.032149)
- **Continuous shared exclusions.** The experimental estimator counts nearby rows in the union of
  source neighbourhoods. The relative source scales affect the quantity. State those scales and
  the population support assumptions before use. The feature is off by default.
  [Ehrlich et al. (2024)](https://doi.org/10.1103/PhysRevE.110.014115)

Mutual information (MI) measures dependence between two variables. The separate estimator of
Kraskov, Stögbauer and Grassberger (KSG) selects nearby rows by distance. The stable report uses
Chebyshev distance, the largest absolute coordinate difference. In the two-source continuous
decomposition (PID2), three KSG estimates pair the target with source 1, source 2 and the two
sources together. The redundancy estimate comes from the continuous shared-exclusions estimator.
[Kraskov et al. (2004)](https://doi.org/10.1103/PhysRevE.69.066138) ·
[Method definitions](METHODS.md)

[Schick-Poland and colleagues](https://arxiv.org/abs/2106.12393) give a more general formulation using measures. This library supplies no general estimator for arbitrary mixtures of labels, real values and singular distributions. Williams and Beer's minimum specific information and the [optimization of Bertschinger, Rauh, Olbrich, Jost and Ay (BROJA)](https://doi.org/10.3390/e16042161) answer different questions. Do not mix their contributions with MGW values.

For two sources $S_1,S_2$ and target $T$, write $I$ for mutual information. The four signed contributions, or **atoms**, are redundancy $\mathrm{Red}$, two unique contributions $\mathrm{Unq}$ and synergy $\mathrm{Syn}$. For a fixed categorical distribution they satisfy

$$
I(S_1,S_2;T)=\mathrm{Red}+\mathrm{Unq}(S_1)+\mathrm{Unq}(S_2)+\mathrm{Syn}.
$$

A `SxPointwiseAtom` belongs to one occupied complete state and one position in the decomposition. A position specifies a collection of alternative source groups. An `SxAveragedAtom` weights each pointwise value by that state's relative frequency. Repeated rows affect the weights. Unseen states have weight zero. This calculation applies no correction for sampling bias.

Both types store the informative and misinformative parts. Each is nonnegative in exact arithmetic. The method `net_nats()` subtracts the second from the first. A negative mean says which part is larger in magnitude. It does not count misleading events or identify a fault. Keep the signs. For near cancellation, check numerical error before interpreting the sign.

Keep the position, the complete state for a pointwise value and the exact supported `SxAtomInterpretation` revision. Record source order, target, units, array sizes and input hashes. A lone number cannot supply these details. The categorical calculations use 4, 18 and 166 positions for two, three and four sources. [Lyu, Clark and Raviv (2026)](https://doi.org/10.1103/8rzp-w5z1) discuss separate limits on consistency across subsystems.

## Run the examples from this revision

Use one checkout for the examples, library and Python bindings. Record the commit and any local changes before running them. The workspace requires Rust 1.89 or later.

**Select the source as well as the name.** In this repository `pid-core` means
[partial information decomposition](crates/pid-core/README.md).
The [registry entry with the same name](https://crates.io/crates/pid-core)
implements a feedback controller. [Use a specific Git revision](#source-use-and-registry-status).

```bash
git rev-parse HEAD
git status --short
cargo run --locked --release -p pid-core --example discrete_sxpid
```

To use the Rust snippets in another project, set the dependency revision to that full commit ID as shown in [source use](#source-use-and-registry-status). An ID alone cannot reproduce uncommitted changes. The [July review tag](https://github.com/sepahead/pid-rs/blob/a9a275157237999c8da6ab813130d74f6113dec9/README.md) has its own instructions. It predates the `net_nats()` method, the office example and Python's `software_identity()`.

## What the signed categorical results add

The two grippers have equal source–target tables for each sensor. Williams–Beer and BROJA therefore tie across these populations. The MGW value distinguishes the log losses of the specified pooling rule. This application explains **which probability** the signed quantity scores. It gives no general ranking of decompositions.

### Simulated neural responses and recorded movement

- **Simulated neuron.** In 651 stimulus settings, record basal and tuft input counts in groups of 100. Add one bit to say whether the original basal count was larger. The most frequent spike class in each group gives 486 correct labels with or without the bit. The bit adds 0.011554 nats per setting. MGW assigns −0.059624 nats to the bit alone. Four positive terms offset this value. Williams–Beer assigns the gain to all three inputs together. On withheld levels the bit improved log loss for both splits at width 100 and worsened it at width 50. [Counts and predictions](audit/research/dendritic-stimulus-resolution/README.md)
- **Recorded robot wrist motion.** For task LP4, the most frequent label gives 72 correct out of 117 with neither, either or both trend signs. Given torque, force adds 0.017518 nats per episode. The unique contribution of force is zero under Williams–Beer and −0.000415 nats under MGW. A larger joint contribution offsets the negative value. These are counts from the same episodes. [All five tasks](audit/research/robot-wrist-slope-signs/EXPOSITION.md)
- **A test with a known answer.** Use the force trend itself as target and first source. Keep a constant middle source and torque trend last. Force now predicts all 117 labels. Torque adds zero conditional mutual information. Yet two MGW terms are −0.244337 and +0.244337 nats. A program that replaces every term by zero fails this test. [Exact count check](audit/research/robot-wrist-copied-target/README.md) · [Earlier noisy-copy example, section VI.C](https://arxiv.org/pdf/2002.03356v5#page=11) · [When all five terms vanish](audit/research/categorical-third-source-budget-sharpness/independent/copy-target/COPY-TARGET.md)

### How many people are in a room?

The [room study](audit/research/recorded-light-and-motion/README.md) uses 10,129 timestamped rows from [Singh and Chaudhari](https://doi.org/10.24432/C5P605). The light bit is one above zero lux. Keep both passive infrared readings as separate bits. The target has four possible occupant counts, from zero to three. Each model starts with half a count per class at each input. Fit on the first two dates. Compare the most likely class on each of the 5,888 later rows, with ties going to the smaller count. Light alone gets 5,594 right. Light and two motion bits get 5,738 right. Mean log loss falls by 0.144921 nats per row. No later row has exactly one occupant. These are simultaneous classifications, with no test of that class on the later dates.

Direct scoring measures this change. The [companion calculation](audit/research/signed-motion-marginal-envelopes/README.md) asks what can be proved **without** the third reading. The two motion bits and the target alone bound how much the signed allocation must change if both bits are replaced by constants. The bound is sharp if any third reading is allowed. The two studies reuse one recording.

### Occupancy in an office

The [recorded office-sensor example](audit/evidence/real-occupancy-sensors-example-2026-09-08.md)
([standalone PDF](output/pdf/recorded-office-sensors.pdf))
uses 20,560 measurements from the University of California, Irvine repository. It fits light and CO₂ bins on training data, calculates categorical
MGW atoms, and compares MI, conditional mutual information (CMI) and fixed prediction scores. Its worked count calculation shows
why signed contributions matter and why positive synergy alone cannot justify another sensor.
The binary occupancy target produces an explicit refusal from the continuous estimator. On the later 9,752 rows, sampled about once a minute, adding CO₂ to light increased mean log loss. The gain rounded from the counts is **−0.003318968 nats per row**. Adding the three rounded terms printed in the original display gives −0.003318969. A different calculation sets every carbon dioxide label to a constant. The sum of the four absolute changes in the signed contributions rounds to 0.911417033 nats from the counts and 0.911417034 from the previously printed contributions. [Count calculation and prediction rules](audit/evidence/occupancy-fixed-predictor-loss-decomposition-2026-09-10.md)
A reproduced follow-up uses MGW's source-matching union as a forecast. It has worse log loss
and Brier score than light alone and joint matching on all three inspected recordings.
The report retains the five-rule comparison and portable calculator; no predictive advantage
from PID is established.

For the [Rust office example](crates/pid-core/examples/occupancy_sensors.rs), follow the [source instructions](#run-the-examples-from-this-revision). Download the three files from [UCI Occupancy Detection](https://doi.org/10.24432/C5X01N), then run:

```bash
cargo run --locked --release -p pid-core --features experimental-continuous \
  --example occupancy_sensors -- DATA_DIRECTORY
```

## Capabilities

| Area | Implemented surface |
|---|---|
| Continuous MI | KSG mutual information with exact Chebyshev neighbour queries and strict-radius marginal counts. |
| Continuous shared exclusions | Default-off experimental $I_\cap^{\mathrm{sx}}$ redundancy and PID2; partial/full continuous PID3 are separately labelled research surfaces. |
| Empirical categorical SxPID | `discrete_sxpid2`, `discrete_sxpid3`, and `discrete_sxpid_n` (2–4 sources), with direct empirical-PMF pointwise and averaged signed atoms. |
| Explicit quantization | Reusable fitted equal-width quantization followed by categorical SxPID or $I_{\min}$ for a declared quantized estimand. |
| Alternative discrete PID | Williams–Beer $I_{\min}$ via explicit empirical-PMF APIs. This is a different measure; do not pool its atoms with $I_\cap^{\mathrm{sx}}$. |
| Screening and diagnostics | Shannon invariants with typed defined/undefined normalized-ratio states, intrinsic dimension, distance concentration, sampled four-point delta summaries, and the `exp0` diagnostic program. |
| Preprocessing | Explicit constant-column policies, fitted-state/training hashes, standardization, principal component analysis (PCA), CountSketch projection, seeded observation-noise sensitivity, and supervised partial least squares (PLS). |
| Observation-noise provenance | Experimental typed Rust declarations and application reports for added Gaussian noise. No Python or run-log schema 2 exposure exists. |
| Resampling/inference | Declared moving-block resampling distributions, random-origin nearest-neighbour (kNN) subsample diagnostics, typed permutation/surrogate nulls, complete failure outcomes, and records of the Benjamini–Hochberg and Benjamini–Yekutieli adjustments. |
| Reproducibility | Seeded random number generation, serial/parallel identity tests, structured estimator reports, typed package-safe software identity, and bounded `pid-runlog` replay/consistency checks. |
| Python | A maturin/PyO3 module with a stable default namespace and an explicit experimental build feature. |

## Categorical data is not numeric data

The categorical SxPID entry points take `DiscreteMatRef` labels. They evaluate the empirical PMF
directly in binary64; this is not a claim of population-exact atoms. Only equality of complete
rows matters;
`0`, `1`, and `100` are three categories, not points on a number line. Sparse, negative (after
Python-side dense encoding), and non-monotone labels therefore do not change the mathematical
result under a bijective relabeling.

```rust
use pid_core::stable::categorical::discrete_sxpid2;
use pid_core::DiscreteMatRef;

fn main() -> Result<(), pid_core::PidError> {
    let s1_data = [0, 0, 1, 1];
    let s2_data = [0, 1, 0, 1];
    let t_data  = [0, 1, 1, 0]; // XOR
    let s1 = DiscreteMatRef::new(&s1_data, 4, 1)?;
    let s2 = DiscreteMatRef::new(&s2_data, 4, 1)?;
    let t = DiscreteMatRef::new(&t_data, 4, 1)?;
    let pid = discrete_sxpid2(s1, s2, t)?;
    assert!((pid.red.net_nats() - (2.0_f64 / 3.0).ln()).abs() < 1e-14);
    assert!((pid.syn.net_nats() - (4.0_f64 / 3.0).ln()).abs() < 1e-14);
    println!("Red={:.4} Syn={:.4}", pid.red.net_nats(), pid.syn.net_nats());
    Ok(())
}
```

On this exclusive-or (XOR) table the target is one exactly when the bits differ. At each query three rows match at least one bit. Only one of those rows has the observed target, whose prior probability is one half. Thus the mean redundancy is $\ln(2/3)$ nats. Each input alone gives zero information about the target. Each unique term cancels the redundancy. The pair supplies $\ln 2$ nats, so synergy is $\ln 2+\ln(2/3)=\ln(4/3)$ nats. The example prints `Red=-0.4055 Syn=0.2877`.

The distinction from $I_{\min}$ is concrete on the two-bit COPY of independent fair sources,
$T=(S_1,S_2)$: categorical SxPID assigns redundancy $\ln(4/3)$ nats, while $I_{\min}$ assigns
$\ln 2$
nats. The identity axiom of
[Harder, Salge & Polani (2013)](https://doi.org/10.1103/PhysRevE.87.012130) instead requires
redundancy equal to $I(S_1;S_2)$, which is zero for these independent sources. This tests that named
axiom, not every PID axiom; properties established for a functional in its defining paper and
broader PID desiderata should be stated separately.

A physical rule can turn a measured quantity into categorical states. For example, the sign of
a force trend gives the three states negative, zero and positive. The direct categorical function
takes those labels. Its atoms describe the encoded readings. Record the rule, its boundary
cases and any data used to choose it. [Worked sensor example](audit/research/robot-wrist-slope-signs/EXPOSITION.md)

If the readings are numerical, fitting a binning rule changes the question. Here
each column has separate training endpoints 0 and 1. Two equal bins put values
below 0.5 in the first bin and above 0.5 in the second. None of the four new
rows meets the boundary. Their **labels** give the same XOR table. The calculation
therefore recovers the categorical redundancy. It gives no continuous PID estimate.

```rust
use pid_core::stable::quantized::{
    fitted_quantized_sxpid2, EqualWidthQuantizer, QuantizerConfig,
};
use pid_core::MatRef;

fn main() -> Result<(), pid_core::PidError> {
    let endpoints = [0.0, 1.0];
    let fit = || EqualWidthQuantizer::fit(
        MatRef::new(&endpoints, 2, 1)?, 2, QuantizerConfig::default(),
    );
    let (a, b, t) = (fit()?, fit()?, fit()?);
    let s1 = a.transform_with_report(MatRef::new(&[0.1, 0.2, 0.8, 0.9], 4, 1)?)?;
    let s2 = b.transform_with_report(MatRef::new(&[0.2, 0.7, 0.3, 0.8], 4, 1)?)?;
    let target = t.transform_with_report(MatRef::new(&[0.3, 0.9, 0.6, 0.1], 4, 1)?)?;
    let result = fitted_quantized_sxpid2(&s1, &s2, &target)?;
    assert!((result.pid.red.net_nats() - (2.0_f64 / 3.0).ln()).abs() < 1e-14);
    Ok(())
}
```

Quantized results depend on the bin count and numeric scaling. The composed result embeds all three
quantization reports—including exact edges, separate domain-tagged training-input,
transform-input, and categorical-output hashes, out-of-range policy, and occupancy—alongside the
PID and observed cardinalities.

Each report separates requested nominal labels, labels with at least one finite-binary64 preimage
under the fitted map, and labels actually observed in this transform call. Structural collapse and
reachable-but-unobserved cells are reported separately; map reachability is not population support,
positive probability, or evidence that the bin count is scientifically adequate. Interior edges
are overflow-safe, finite, in range, and nondecreasing, but adjacent representable endpoints can
still collapse nominal bins.

For categorical shared exclusions the program rounds each weighted product.
It adds the represented products exactly within each component. It rounds
each sum to binary64, nearest with ties to even. It then subtracts the two
rounded sums. Pointwise Möbius inversion still uses compensated summation.
The separate two-source Williams–Beer and continuous PID2 synergy calculations
each reduce four represented operands in one sum. The order guarantee
requires the same operands. The [three-row test](audit/research/sensor-decisions/EXTENSION.md#what-does-exact-mean-for-a-signed-average)
gives zero synergy in the empirical law and a small negative software result.
Use an exact sign calculation before interpreting such a residual.

The complete bit-width and rounding derivations, scoped counterexamples, rejected
transfers of local results and of $I_{\min}$ to the three-source method, cost model, limits of the reference calculation, practical examples, and migration
guidance are documented in the [numerical-assurance note](NUMERICAL_ASSURANCE.md) and its checked
[PDF projection](output/pdf/numerical-assurance.pdf).

Those SHA-256 preimages are reproducible outside Rust. Their NUL-terminated domains are
`pid-rs/quantizer/training-input/f64-bits-le/v1\0`,
`pid-rs/quantizer/transform-input/f64-bits-le/v1\0`, and
`pid-rs/quantizer/categorical-output/u128-le/v1\0`. Append `nrows` then `ncols` as little-endian
`u128`; append input matrices as row-major `f64` bit patterns in little-endian `u64`, or categorical
labels as row-major little-endian `u128`. The final `\0` denotes one zero byte, and no other
separator or text encoding is present. The canonical contract and fixed vectors are in the
[`pid-core` README](crates/pid-core/README.md).

## Continuous quickstart

Suppose that an input has a density and the target adds independent noise
with a density. For example, take independent uniform variables on the
intervals from zero to one and from −0.05 to 0.05. Add the second to the
first to get the target. The pair has a two-dimensional density. The eight
fixed rows below illustrate the call with values in those ranges. They
are not a random draw or a calibration check.

```rust
use pid_core::stable::continuous::{ksg_mi_report, KsgConfig, KsgProvenance};
use pid_core::MatRef;

fn main() -> Result<(), pid_core::PidError> {
    // This is a tiny API example, not enough data for a scientific estimate.
    let s1_data = [0.03, 0.97, 0.14, 0.86, 0.22, 0.78, 0.35, 0.65];
    // This example adds fixed values and records a caller-declared observation model.
    // It does not prove finite mutual information.
    let noise = [0.03, -0.02, 0.01, -0.04, 0.02, -0.01, 0.04, -0.03];
    let t_data: Vec<f64> = (0..8).map(|i| s1_data[i] + noise[i]).collect();
    let s1 = MatRef::new(&s1_data, 8, 1)?;
    let t = MatRef::new(&t_data, 8, 1)?;

    // This is a population-law assertion, not something a finite sample can prove.
    let config = KsgConfig::assume_regular_full_dimensional();
    let provenance = KsgProvenance::new(
        "raw scalar measurements; no fitted preprocessing",
        "additive continuous observation noise",
        None,
    )?;
    let report = ksg_mi_report(s1, t, &config, &provenance)?;
    assert!(report.estimate_nats.is_finite());
    println!("MI={:.3} nats", report.estimate_nats);
    Ok(())
}
```

The [continuous example](crates/pid-core/examples/ksg_and_pid.rs) uses 500
synthetic rows. It prints the estimated joint information and the sum of
the four atom estimates separately. Both can display as 1.8695 nats even
when they differ in binary64. Adding the four displayed decimals gives
1.8696 nats. The [categorical example](crates/pid-core/examples/discrete_sxpid.rs)
does the same comparison on three finite laws. See the [rounding analysis](audit/research/sensor-decisions/EXTENSION.md#what-do-the-examples-print).

```bash
cargo run --locked --release -p pid-core --features experimental-continuous --example ksg_and_pid
cargo run --locked --release -p pid-core --example discrete_sxpid
```

## Python

The Python extension supports CPython 3.11 or newer. The distribution name is `pid-core-rs`. The
import name is `pid_core_rs`. No 0.9.0 wheel or source distribution is
published to PyPI. Use a single active Python environment. Deactivate Conda before activating a virtual environment. From the [same checkout](#run-the-examples-from-this-revision), build and test the default extension locally.

```bash
python -m pip install maturin numpy pytest
maturin develop --release --locked -m crates/pid-python/Cargo.toml
pytest crates/pid-python/tests -q
```

For an installable archive, [check the wheel and its local Rust dependency](scripts/README.md#check-a-python-wheel) before installation. The component list identifies the declared dependency. It cannot certify the binary.

`compute_mi_report` and continuous diagnostics accept finite two-dimensional `float64` arrays.
`compute_categorical_sxpid2/3` and `compute_categorical_sxpid` accept two-dimensional `int64`
arrays and dense-encode complete signed-label rows without treating their magnitude as meaningful.
`EqualWidthQuantizer.fit(...)` and `compute_fitted_quantized_sxpid2(...)` preserve fitted edges and
occupancy in typed result objects. These stable functions accept read-only arrays and views that
skip memory locations. They copy values in logical row and column order before a long calculation
releases Python’s global interpreter lock. A default wheel built locally from this source contains no continuous-PID, hyperbolic,
heuristic, hierarchy, or same-sample PLS entry points; pre-1.0 compatibility functions exist only
in an explicitly experimental source build under `pid_core_rs.experimental.migration`.

In that migration namespace, both `compute_mi` and `compute_mi_report` require C-contiguous
`float64` inputs. A C-contiguous matrix stores each row in consecutive memory locations, followed
by the next row. Use `numpy.ascontiguousarray(x)` to convert a sliced or transposed view.

That migration namespace also contains same-sample quantization adapters with a deliberately weaker
contract. `compute_discrete_pid2/3` apply Williams–Beer `I_min`, whereas
`compute_quantized_sxpid2/3/n` apply categorical Makkeh–Gutknecht–Wibral shared exclusions; these
are different functionals with no mapping theorem here. Both families compute per-column ranges on
the rows they evaluate and select bins with an exact binary64-significand rule, thereby changing the
variables and estimand. They materialize no fitted edge vector and are not binary64-equivalent to
the stable fitted-edge `EqualWidthQuantizer` at every rounded boundary. Their flat dictionaries
discard the Rust same-sample wrapper's bin-count provenance and, for SxPID, typed atom
interpretation. Three-source `I_min` and MGW dictionaries even share the same antichain-key shape;
output shape cannot identify the functional, so callers must retain the function/method identity.
Both Rust routes enforce the same aggregate estimator resource preflight as their categorical
counterparts before quantization. Deprecated Python additionally retains a conservative legacy
preflight proportional to `columns * (num_bins + 1)` before it enters Rust, so it can reject very
large bin counts accepted by the Rust transform; admitted calls share the Rust bin semantics, but
the accepted input domains are not identical. They are exploratory migration aids, not automatic
fallbacks when a continuous estimator fails.

## Finite-alphabet plug-in convergence (new project analysis)

Fix the possible labels, source groups and order on these groups. Estimate their probabilities by relative frequencies. For independent identically distributed rows, or for a strictly stationary ergodic sequence, the estimates converge almost surely. The [proof](FINITE_ALPHABET_PLUGIN_CONVERGENCE.md) covers categorical MGW with two to four sources, Williams–Beer with two or three, and the specified Shannon quantities in exact arithmetic. A normalized ratio also needs a positive population denominator.

For a fitted coding, fix the map after training. Each evaluation row must give a valid label with probability one. The conditional result requires independent and identically distributed evaluation rows given training. It does not allow fitting on the evaluation data. Convergence alone gives no error bound at a chosen sample size.

### Support-change-tolerant averaged SxPID continuity (new project analysis)

A possible state can be absent from a sample. The [continuity proof](SUPPORT_CHANGE_TOLERANT_AVERAGED_SXPID_CONTINUITY.md) bounds how far the **averaged** terms can move when cells gain or lose probability. It keeps the complete finite alphabet, events and order fixed. It needs no positive minimum cell probability. It gives no value for an absent pointwise observation.

For probability tables $p,q$, let $\eta$ be half the sum of the absolute cell differences. As $\eta$ tends to zero, the leading term of the bound is $\eta\ln(1/\eta)$ for each component and twice this for signed atoms. The remaining terms are at most a fixed system-dependent multiple of $\eta$ for small $\eta$. The leading constants are needed in the worst case across the systems studied. [Counterexamples to stronger bounds](claims/SX-SUPPORT-FREE-CONTINUITY-001/failures/exact-counterexamples.md) · [Worked comparison of two bounds](audit/research/two-source-synergy-bound-example/README.md)

### Categorical SxPID under a dependency coloring (new project analysis)

Can 30,000 observations settle the sign of a synergy? In the [binary example](audit/research/sensor-decisions/README.md#can-30000-observations-settle-the-sign) the answer depends on how the rows were acquired. Both tables give the same MGW value. Under the specified fixed-sample bound at 95% confidence, the interval rounded outwards is 0.0058 to 0.5695 nats for 30,000 independent trials. With 10,000 independent trials each stored three times it is −0.1778 to 0.7531 nats. The second interval includes zero.

The [sampling proof](DEPENDENCY_COLORED_SXPID_CONCENTRATION.md) groups complete observations in advance. Each row has the same distribution. Inside each group the rows are mutually independent. Across groups they can depend on one another. Put one copy of each trial in each of three groups. Let $n$ be the row count and $n_j$ the number of rows in group $j$. The quantity used in the bound is $V_n=(\sum_j\sqrt{n_j})^2$. One independent group gives 30,000. Three equal groups give 90,000. This explains the wider interval.

Use the averaged bound above if cells can disappear. The local bound needs a known positive lower bound on supported probabilities and the specified support containment. Repeated looks, a changing distribution and selection after inspection need their own error analysis. [Exact calculations and numerical checks](scripts/generate-dependency-colored-sxpid-oracle.py) · [Rust comparisons](crates/pid-core/tests/dependency_colored_sxpid_oracle.rs)

### Which statements were checked in Lean?

The [two-source proof](audit/formal/TWO_SOURCE_SXPID_COUNT_ATOM_BRIDGE.md) starts with exact counts of positive total. It checks all 24 cumulative and atom coordinates. For three sources the [product proof](audit/formal/sxpid3-decoded-real-means/README.md) connects exact products to mean information. A product of $9/16$ from three observations gives $\ln(9/16)/3<0$ nats. Comparing the product with one fixes the sign before numerical rounding.

[Checking the proof evidence](audit/formal/sxpid3-decoded-real-means/README.md#which-evidence-establishes-a-replay)
requires all six declarations and the complete failed sign comparison. Two empty summaries
could satisfy the earlier comparison. Both original archives contain the six proofs.
The [December verification record](audit/evidence/verification-readers-2026-12-18.md)
also describes how to distinguish an actual report build from a simulated check.

The [interval proof](audit/formal/sxpid3-count-intervals/README.md) covers 18 positions, three components and two forms. This gives 108 entries in a typed report. See the [dependencies of the 41 statements](audit/formal/sxpid3-count-intervals/DEPENDENCIES.md) and [critical assumptions of the two-source numerical reference](audit/tools/certified-sxpid/README.md). The mathematical input reader decodes the count bytes. The proof assumes that the 108 report items already have their declared types. Parsing submitted report files, agreement with Rust and statistical validity need separate checks. The [corrected evidence readers](audit/formal/sxpid3-count-intervals/README.md#checking-the-evidence-readers) test the stored proof records. The sensor decision comparison has a written proof and finite tests.

## Scientific cautions

These estimators are not interchangeable with ground truth.

- Continuous estimators fail closed when their support contract is `Unspecified`. The ordinary
  ambient-coordinate Chebyshev/L∞ path requires an explicit
  `AssumeRegularFullDimensional` assertion covering every
  marginal and joint law used by the call—not merely numeric input types. Exact per-coordinate
  ties are incompatible with ideal i.i.d., unrounded continuous-sample conditions and are rejected,
  but they do not identify their cause or population support. Their absence does not prove
  continuity, full-dimensional support, finite MI, or compatible reference measures. Use
  `continuous_input_diagnostics` to inspect exact multiplicities and marginal k-th-shell/radius
  summaries before choosing an estimator. Prefer `ksg_mi_report` (Python: `compute_mi_report`) when
  a result leaves local scope: it carries these diagnostics together with support, preprocessing,
  observation-model, and geometry provenance.
- Two-source shared-exclusions and the PID2 atom reconstruction implement the cited Ehrlich-et-al.
  construction in its restricted domain. pid-rs adds report, split-sample, and cross-fit wrappers;
  neither paper provenance nor those wrappers supply a crate-level general consistency theorem. The
  default-off `pid2_isx_report` (Python
  experimental migration namespace: `compute_pid2_report`) retains all three signed KSG reports,
  the complete ISX source-union/radius/count/scaling/overlap report, atom/term values, provenance,
  warnings, and aligned local-contribution covariance/conditioning diagnostics. The covariance is
  descriptive local-contribution covariance—not calibrated sampling covariance. Split-sample and
  cross-fit helpers require explicit split identities and never pool independently fitted fold
  coordinates.
- The supported population-estimation interpretation of standard KSG and the Ehrlich continuous
  estimator requires i.i.d. rows from one fixed joint law under the declared density and geometry
  premises. Subsampling and dependence-aware uncertainty methods may be reported as diagnostics or
  inference procedures; neither proves estimator consistency for dependent rows without a separate
  theorem naming the dependence conditions and rates.
- Continuous kNN formulas require an unambiguous k-th-neighbor shell. Zero radii and positive
  boundary ties are rejected with structured errors; quantized data needs a scientifically
  justified discrete model, not a silent tie convention. Jitter changes the estimated distribution:
  use it only under an explicit observation-noise model or in a seeded, reported noise-scale
  sensitivity analysis; otherwise select a scientifically suitable support-matched method outside
  pid-rs or a declared discrete/quantized estimand. pid-rs provides no general arbitrary
  mixed-support estimator.
- `GaussianNoiseTransform` is experimental project-defined software that is new in pid-rs. It is
  not a new estimator or a claim of scientific novelty. It has no defining method paper.
- The typed contract separates the ideal kernel, scientific declaration, stream, input binding,
  and generated report. It requires $\sigma>0$. A declared resampling context does not prove that
  the declared indices produced the input matrix.
- Under the ideal model, Gaussian convolution gives a smooth positive density with full support in
  the ambient Euclidean space. For a fixed seed, the generated binary64 matrix is deterministic.
  It is not a population law. The contract does not establish finite MI, i.i.d. rows, KSG
  validity, calibrated uncertainty, or PID-atom monotonicity. Separate matrix reports do not
  establish one joint noise model for all sources and the target. `Jitter` remains an unreported
  migration primitive.
- KSG returns signed finite-sample estimates by default. `NegativeHandling::ClampToZero` is an
  opt-in presentation transform. Keep it out of inferential calculations. PID2 uses the raw
  estimates. Clamping a negative marginal
  redistributes its unique and synergy atoms. Their exact-real total with the other two atoms still
  equals the supplied joint coordinate. [Signed-coordinate example](audit/evidence/pid2-signed-input-reconstruction-2026-11-18.md).
- High intrinsic dimension and distance concentration can invalidate nearest-neighbour geometry.
- For real random vectors $X,Y$ of positive dimensions with $Y=f(X)$ almost surely and
  measurable $f$, a non-atomic target law (no point masses) gives infinite mutual information: the
  joint law is concentrated on the graph of $f$, which has zero mass under the product of the
  marginals. This follows from the relative-entropy definition of MI
  ([Gray, Sections 5.2 and 5.5](https://ee.stanford.edu/~gray/it.pdf)).
  Determinism alone is insufficient: a finite-valued deterministic target has $I(X;Y)=H(Y)$,
  including zero for a constant target. These joint laws still fail this continuous path's
  full-dimensional density premise. These are population quantities in nats; the identities need
  no moment assumptions and provide no finite-sample accuracy bound. An explicit observation-noise
  model changes the population law; finite MI remains a separate assumption. Near-deterministic
  dependence can still require prohibitive sample sizes even in low dimension.
- A practical general estimator for arbitrary combinations of discrete, continuous, singular, and
  mixed support remains absent. [Barà et al. (2025)](https://doi.org/10.1103/58bg-5n9s) provide a
  nearest-neighbour method for a discrete target with continuous sources. It uses the
  [Williams–Beer minimum of specific information](https://arxiv.org/pdf/2409.13506#page=2).
  This is a separate definition of redundancy. The method is unavailable here.
- For continuous $I_\cap^{\mathrm{sx}}$, the relative units and preprocessing of the separate source
  variables
  determine how source neighborhoods are compared and are therefore part of the estimand, not an
  innocuous implementation detail. Record the full scaling/projection scheme and do not compare or
  pool atoms obtained under different schemes.
- Two-source continuous $I_\cap^{\mathrm{sx}}$ requires equal ambient source column counts because
  its
  small-ball disjunction compares raw source-neighborhood radii. Equality is necessary but does not
  prove equal intrinsic dimensions, compatible reference measures, or comparable neighborhood
  geometry.
- The full continuous PID3 lattice necessarily contains singleton-vs-pair branches, so it compares
  source neighborhoods with different ambient dimensions. It is absent from default builds and
  requires the `research-mixed-dimension-pid3` Cargo feature (or an explicitly experimental Python
  build). That compile-time opt-in is for reference reproduction and labelled diagnostics; it does
  not validate the atoms as mixed-dimensional scientific estimates. Full results carry
  support/dimension/experimental status and deterministic warnings alongside the values.
  `pid3_isx_report` and the experimental Python migration surface
  additionally require and return caller-declared per-variable preprocessing and observation-model
  provenance, structurally checked only for nonemptiness.
  Prefer `incomplete_pid3_report` (experimental Python migration namespace:
  `compute_pid3_partial`), which requires the same provenance and reports every node/atom's
  dynamic availability instead of returning suspect numbers. For equal-dimensional sources
  specifically, 15 redundancy nodes and 8 atoms are available.
  A finite-union small-ball bound now makes the obstruction precise. If branch masses scale as
  $c_jr^{d_j}+o(r^{d_j})$ in one raw radius, the union has the smallest exponent. Branches with
  larger exponents have vanishing relative mass. This is a standard mathematical consequence and
  a new pid-rs limitation analysis, not a new estimator or scientific-novelty claim. It establishes
  branch-weight collapse, not estimator inconsistency. See [Known
  limitations](KNOWN_LIMITATIONS.md#finite-union-small-ball-bound) for the proof, counterexample,
  and missing estimator-specific obligations.
- Hyperbolic/Lorentz KSG remains standalone pairwise-MI-only and experimental, and is available
  only through the structured report that requires embedding-training provenance. Its
  smooth-manifold support assertion, fixed curvature `-1`, and use of Lorentz geodesic distance do
  not constitute a manifold-KSG consistency theorem; scalar/local APIs, concatenated invariants, and
  shared exclusions reject it. Lorentz KSG and geometry diagnostics use typed entry points under
  `experimental::hyperbolic`; enabling that feature does not add variants or fields to stable
  types. The [mathematical results guide](MATHEMATICAL_FOUNDATIONS_2026_11.md#a-proved-population-level-transfer-and-why-it-stops-there)
  proves only a conditional common-radius population representation of Ehrlich's local formula.
  It does not provide the missing estimator, product-manifold kernel, or PID implementation.
- `sampled_four_point_delta_summary` reports a distribution over sampled quadruples. Its mean and
  quantiles are descriptive, and even its sampled maximum is only a lower bound on the
  sup-over-all-quadruples Gromov constant.
- `pid2_isx` combines three KSG estimates with an estimate of the continuous
  redundancy $I_\cap^{\mathrm{sx}}$. These estimates use the same rows.
  Their errors can be dependent and their biases can differ. A small
  near-zero atom may be estimator error.
- The default-off `pls_project_then_*` research wrappers fit supervised PLS and evaluate PID on the
  same rows, so they are exploratory and require an explicit acknowledgement. For inference, fit the
  variable-specific projectors and select every hyperparameter on training data, then keep each
  fitted transform fixed while evaluating held-out rows; do not mix independently rotated foldwise
  coordinates in one kNN sample. Fitted standardizers, PCA, and PLS projectors expose deterministic
  training and parameter hashes. The standardizer records a column origin and a mean offset so a
  center between adjacent binary64 values can be used on held-out rows. Its parameter hash uses
  the v2 domain. Choose a constant-column policy at fit time. [Numerical example](audit/evidence/centered-binary64-moments-2026-11-18.md).
- For finite-PMF MGW categorical SxPID, the exact-real informative and misinformative Möbius-
  component atoms are separately non-negative, while their signed-net atoms may be negative and are
  never clamped (Makkeh et al. 2021, Theorem IV.3). Binary64 output needs its own error bound or
  tolerance; the exact-real theorem does not make represented values exact. The same semantic
  statement applies to fitted-quantized MGW output only conditional on its realized frozen finite
  transform. The theorem is not evidence about Ehrlich continuous estimates, KSG mutual
  information, Williams--Beer $I_{\min}$, heuristics, or PID2 wrappers. A negative MGW net atom
  states only that its misinformative component exceeds its informative component at that lattice
  coordinate; it is not an intent, causal, fault, or responsibility finding.
- A row or fixed-block permutation moves only the selected matrix. The null must preserve the
  joint distribution of the transformed statistics under every allowed rearrangement, while the other
  matrices stay fixed. Independent and identically distributed aligned observations alone do not ensure this property. Fixed blocks
  preserve internal order and must divide the row count exactly. The reference Monte Carlo test
  includes the identity and draws independent uniform group elements independently of the data.
  SplitMix64 produces a reproducible schedule for the recorded seed.
- Choose the signed tail before inspection. Upper and lower counts include ties. Every requested
  transform must succeed and be finite for a tail fraction to be reported. The tail fraction tests
  alignment under the declared null. Testing that a PID atom equals zero requires additional
  justification. Restricted circular shifts return stationary-surrogate scores.
  [Null, source and seeded-execution limits](audit/evidence/selected-matrix-permutation-null-2026-11-18.md).
- Generic resampling calls require a typed dependence and block-length-selection declaration,
  preserve every requested replicate/fold failure, and return raw empirical spread/percentiles only
  when the complete predeclared set succeeds. With-replacement block bootstrap can duplicate rows
  and collapse kNN radii. Adding jitter changes
  the resampled distribution and still distorts local-density statistics; use it only under the
  explicit noise-model/sensitivity-analysis contract above. Prefer `RowResampleScheme::Subsample`
  for KSG-based diagnostics and report the smaller subsample size; its raw m-sample quantiles are
  not calibrated confidence intervals for the full n-row estimate.
  In a four-row categorical copy study, the nominal 95% raw bootstrap range covered the
  population redundancy with exact probability 64/81 at Seed 7. All sixteen samples returned
  complete ranges. [Finite coverage study](FINITE_COPY_BOOTSTRAP_COVERAGE.md).
- Atom × source × window searches are multiple-testing problems. Use Benjamini–Hochberg only under
  its independence/positive-dependence assumptions; `benjamini_yekutieli` is the more conservative
  option when dependence within the predeclared family is unknown.

The exact Chebyshev kd-tree is an acceleration, not a complexity guarantee. Queries are typically
sublinear in low dimension but can degrade to a scan; the full estimator is worst-case quadratic.
Other metrics, small samples, and high-dimensional joints use the brute-force path directly.

## Validation

### How do the tests know the right answer?

A **test oracle** is a rule that supplies the expected result for a
specific input. The [mathematical workflow](MATHEMATICAL_PROBLEM_SOLVING_WORKFLOW.md)
asks which error could affect both the program and the reference.
The [printed guide to the workflow](output/pdf/mathematical-problem-solving-workflow.pdf)
illustrates this risk with five hypothetical test suites.

Here is what the project actually checked.

- **A value.** The [four rows](audit/evidence/workflow-reference-checks-2027-01-01.md#what-supplies-the-expected-answer)
  give a negative local value for categorical shared exclusions.
  Counting an overlap twice gives zero. Requiring both matches gives
  a positive value. A separate calculation checked 930 exact products
  from 18 study tables. A test using row numbers also checked 54,240
  products on all 1,132 binary count tables with two or three inputs,
  one binary target and one to three rows.
- **A logical implication.** A **complete separation oracle** must
  finish and give a checkable answer for every case in a specified
  domain. Does matching at least one of two inputs imply matching
  both? Matching only the first refutes this. In reverse, matching
  both guarantees a match of the first. The [complete search](audit/evidence/workflow-reference-checks-2027-01-01.md#which-answer-can-be-proved-by-a-complete-search)
  returned reasons for all 340 ordered pairs of rules on two or three
  inputs. Of these, 138 implications hold. The remaining 202 have
  counterexamples. A particular table can omit the distinguishing row.
- **A forecast.** One [sensor comparison](audit/research/fault-tolerant-shared-exclusions/EXPOSITION.md)
  gives a predictor the simulated failure mechanism and the number
  of fields selected. The study calls it an oracle. Its probabilities
  still depend on training counts. It can predict the wrong outcome.

[Gutknecht, Wibral and Makkeh](https://arxiv.org/pdf/2008.09535v2)
give the logical order. The [pid-rs formalization](audit/formal/lean-sx-dnf-order/EXPOSITION.md)
proves the logical relation. The project adds the [tests](audit/research/result-map/attribution_tables.py)
and [one checkable reason for each pair](audit/research/result-map/match-implications.tsv).
The ordering tells the calculation which terms to subtract. A correct
order alone cannot establish that the program used the right numbers,
or that a simulation represents the intended physical system.

### Numerical and implementation checks

Start with the [independent formulas and implementation comparisons](audit/evidence/cross-implementation-reverification-2026-09-26.md). The checks below refer to specific examples and software versions.

- For a nonsingular scalar Gaussian pair with correlation $\rho$, the reference mutual information is $-\tfrac12\ln(1-\rho^2)$ nats.
- For the integer KSG calculation, the 80-digit decimal comparison uses
  6,920 exhaustive rectangular-arithmetic outer-box tuples through 16
  samples plus 1,278 fixed stress tuples through one million samples. The outer box is not
  asserted to equal the runtime unique-shell image. The test includes combinations of counts that the estimator need not produce. The greatest difference from the stored reference after conversion to binary64 is eight times machine epsilon in nats. The bound against the exact rational value is below 9.761311 times machine epsilon in nats. These comparisons test the arithmetic only. [Revision 4](claims/KSG-INTEGER-HARMONIC-001/claim-v4.md) · [Why the two references differ](claims/KSG-INTEGER-HARMONIC-001/failures/decimal-reference-metric-conflation-v4.md) · [Integration and publication remain NO-GO](claims/KSG-INTEGER-HARMONIC-001/revision-index.md)
- Two-source continuous $I_\cap^{\mathrm{sx}}$, plus the explicitly research-gated three-source
  reproduction, against the authors' public
  [`csxpid`](https://gitlab.gwdg.de/wibral/continuouspidestimator) implementation at pinned commit
  `7bb984611a422cf7944ece68993fe3a27e2eadec`; all redundancy/atom values on the committed fixture
  agree within `1e-12` nats after the recorded bit-to-nat conversion. The
  [generator](scripts/generate-csxpid-reference.py) records the backend and environment, and the
  [SHA-256 sidecar](crates/pid-core/tests/fixtures/csxpid_reference.json.sha256) covers its output.
- Continuous $I_\cap^{\mathrm{sx}}$ against a fixed-sample semi-analytic comparison: pointwise
  Gaussian terms
  are closed form, while the expectation and its ordinary Monte Carlo standard error are evaluated
  on the same seeded finite sample. This is a bounded estimator check, not population ground truth.
- Discrete SxPID against separate hard-coded fixtures from pinned Abzinger/SxPID and IDTxl
  `pid_goettingen` paths, after converting bits to nats; all compared values agree within `1e-12`.
  Those fixtures have no checked-in generator or environment lock and are not complete external
  reproduction bundles.
- Two-source categorical SxPID against a standard-library-only, 80-digit decimal reference calculation that
  directly evaluates the published event-probability definition. The committed corpus exhausts
  all 494 nonempty binary count tables with at most four samples; every Rust atom component and MI
  term agrees within four binary64 epsilons. This finite implementation-path cross-check is not an
  external review, a proof for larger alphabets/lattices, or a population-validity claim.

- MGW Theorems IV.2 and IV.3, categorical relabeling invariance, all source-subset
  self-redundancy identities, and reconstruction on the 4-, 18-, and 166-node lattices.
- Williams–Beer $I_{\min}$, co-information, O-information, bootstrap/permutation semantics, and
  serial/parallel equality against hand-derived or deterministic fixtures.

**Did the calculation finish and did it pass the scientific check?**
These are separate questions. The `exp0` program can complete its default
sweep and still report `NO-GO`. For example, with `--seeds 1` the local
repeat produced 12 cases. Three of the 24 single-source comparisons
failed. Only three cases reached the minimum joint estimate of 0.05 nats
for testing the two ratios. One of those three failed. The nine skipped
cases supply no evidence that the ratios met the limits.
[Individual cases and calculation](audit/evidence/verification-and-packages-2026-12-30.md#which-cases-contributed-to-the-failures)

Either type of failure suffices for
`NO-GO` in this mutual information check. A separate `PIVOT` warning
concerns geometry. It does not decide the result.
Atom-measure validation remains `not_adjudicated` and atom-estimator
validation remains `blocked`. [Inputs, failures and repeat](audit/evidence/verification-and-packages-2026-12-30.md#what-a-successful-command-means)
Unavailable optional estimates and diagnostics carry machine-readable produced/abstained/
not-requested states and reason codes without numeric placeholders. `--strict-gate` enforces `GO`
only on a separately scoped curated one-dimensional Gaussian band with analytic MI values.

```bash
cargo run --locked -p pid-core --all-features --bin exp0 -- --seeds 4 --summary-json summary.json --runlog run.jsonl
cargo run --locked -p pid-runlog --bin pid-runlog-replay -- --validate run.jsonl
```

This example uses four seeds. Use new file names in a trusted directory.
With both outputs, the program checks the closed log and the digest of
the original summary. Keep the three [replay file names](crates/pid-runlog/README.md#durable-sidecars-and-external-anchors)
free. A later `--validate` checks the log only. A changed or missing
external file can leave that check green.
[One-seed command and failure tests](scripts/check-exp0-outputs.py)

## Software identity

Rust `pid_core::software_identity()` and Python `pid_core_rs.software_identity()` return the same format-1 record. It identifies the public Rust declarations, available source revision, build settings and reference file hashes. The Rust declaration signature identifies an interface version. It supplies no cryptographic signature. Format 1 supplies no attestation.

A Git status in this record refers to `crates/pid-core` at build time. Keep the files stable during the check. Unsupported repository settings or a Git version before 2.45 can give `unknown`. A matching digest helps identify the same bytes. It cannot certify mathematical validity, origin or the executing binary. See the [core documentation](crates/pid-core/README.md).

## Run-log guarantees

`pid-runlog` schema 2 records versioned JSONL events, typed scientific PID provenance, explicit
hash-algorithm/revision identities, order-sensitive trace hashes, and optional manifests/anchors.
Readers stream under `RunLogLimits` rather than loading unbounded files, and schema-2 canonical JSON
hashes preserve integer identity instead of silently converting arbitrary integers through
binary64. Schema 1 remains deliberately readable and has a golden migration into schema 2.
Validation checks schema, ordering, lifecycle, causality, finite/lossless values, paths, and internal
hash consistency. Replay makes recorded state inspectable and comparable; it does not recompute an
estimator without the original inputs and build.

The experimental `pid_runlog::experimental::schema3` module contains project-defined Rust types
for a possible future scientific-outcome contract. The types record analysis plans, request
ledgers, data lineage, split declarations, separate gates, named values, and content identities.
An experimental typed validator checks exact terminal-outcome coverage for request ledgers with at
most 1,024 entries. It keeps support, preflight, and computation counts separate. This coverage is
not statistical interval coverage. Public encoders implement the supported matrix and split hash
contracts. This module adds no PID measure or estimator. The active event and sidecar schema
remains version 2. No schema 3 event, reader, replay path, sidecar, CLI path, or migration exists.

These hashes are not authentication on their own. A log and colocated sidecar can be replaced
together. Tamper evidence requires storing the digest in a trusted external or signed anchor.

## Proposed 1.0 scientific status (0.9 review surface)

A future 1.0 version would promise API and software compatibility for the approved default stable
surface. The 0.9 review release makes no such 1.x promise, and no version number turns an estimator
into a theorem or makes it valid outside its declared assumptions. Default builds exclude the
research families; opt-in features do not change their scientific status.

| Family | 1.0 status | Meaning |
|---|---|---|
| Empirical categorical SxPID (2–4 sources) | Stable | Direct binary64 evaluation on the empirical categorical PMF. |
| Fitted quantized categorical PID | Stable quantized estimands | SxPID or $I_{\min}$ of variables transformed by declared, reusable bin edges; neither path is continuous PID. |
| Williams–Beer $I_{\min}$ | Stable legacy comparator | A different redundancy definition; never pool these atoms with SxPID atoms. |
| Pairwise KSG MI report | Stable | Uses Chebyshev distance on real coordinates. The caller must declare a regular, full-dimensional continuous law with finite mutual information. |
| Continuous two-source shared exclusions and PID2 | Experimental | Paper-defined Ehrlich-et-al. redundancy and PID2 atom construction; algebraic reconstruction does not remove finite-sample error in separately estimated terms. |
| Partial continuous PID3 | Experimental incomplete diagnostic | Dynamically available coordinates are not a complete PID. |
| Full continuous PID3 | Research-only | Mixed-dimensional branches lack a general consistency result. |
| Hyperbolic pairwise KSG | Research-only | Correct geodesic distance code does not establish estimator consistency. |
| Hyperbolic shared exclusions/PID | Unsupported | No product/disjunction estimator is provided. A conditional population small-ball bridge does not change implementation status. |
| Generic kNN bootstrap confidence intervals | Unsupported | Subsample percentiles are diagnostics, not calibrated confidence intervals. |
| Train-split supervised PLS→held-out PID | Exploratory | Fit/select on training data and estimate on held-out evaluation data. |
| Added Gaussian-noise provenance | Experimental project-defined software | Local Rust code exists. Python and run-log schema 2 do not expose it. It has no defining method paper. |

See [Known limitations](KNOWN_LIMITATIONS.md) before using a result in publication or a
consequential decision. The feature boundary and 0.4→1.0 source changes are listed in the
[migration guide](MIGRATION.md).

> **Release status: GITHUB-ONLY SOURCE-REVIEW PRERELEASE.** Version `0.9.0` is the first public
> source-review prerelease. It provides the exact source offered for review, proposed-1.0 scope
> records, release provenance, and checksums for reviewer feedback. `Source review` names the
> prerelease's purpose, not a completed review. The later 186-row tag-file inventory records every
> file as `UNASSIGNED` and `INVENTORIED_NOT_REVIEWED`. It is identity/coverage metadata only, not
> evidence of completed line, model, human, formal, or scientific review. Model review is advisory
> and is not independent human or institutional review. The immutable `v0.9.0` tag preserves its
> original wording; this correction does not rewrite tag history. The prerelease contains no
> registry packages, wheels, binaries, software bills of materials (SBOMs), or docs.rs publication.

Distribution is GitHub-only: crates.io and PyPI are not published for this 0.9.0 review prerelease.
This 0.9.0 review prerelease makes no 1.x compatibility promise.

Author and maintainer: **Sepehr Mahmoudian**. The 0.9 review release has no software DOI or Zenodo
record; those identifiers are intentionally deferred until after review.

Earlier pre-review tag refs were retired during repository cleanup. Their peeled commits remain in
Git history and the changelog links to immutable commit IDs; no earlier GitHub Releases existed.

<p align="center">
  <a href="https://github.com/sepahead/pid-rs/actions/workflows/ci.yml"><img src="https://github.com/sepahead/pid-rs/actions/workflows/ci.yml/badge.svg" alt="CI"></a>
  <a href="#license"><img src="https://img.shields.io/badge/license-MIT%20OR%20Apache--2.0-blue.svg" alt="License: MIT OR Apache-2.0"></a>
  <img src="https://img.shields.io/badge/rustc-1.89%2B-orange.svg" alt="MSRV 1.89">
  <img src="https://img.shields.io/badge/pid--core-unsafe%20forbidden-success.svg" alt="pid-core: unsafe forbidden">
</p>

## Source use and registry status

The 0.9 review prerelease is distributed only through GitHub as source, scope records, provenance,
and checksum manifests. Version 0.9.0 is not published to crates.io or PyPI, and docs.rs does not
host 0.9.0 documentation. Do not treat registry installation commands for 0.9.0 as
available.

The package name alone is ambiguous. A proportional–integral–derivative controller
also uses the abbreviation PID. Its [published package](https://docs.rs/crate/pid-core/0.1.0)
has different authors and a different purpose. Local Cargo builds resolve the workspace
library by path. The current final-release workflow stops before any upload.
The [verification record](audit/evidence/verification-and-packages-2026-12-30.md) explains the collision,
two failed study checks and their corrections.

**Which source will compile an existing program?** The tag `v0.9.0` and
later code both declare version `0.9.0`. The later code distinguishes a
contribution at one observation from its average. It replaced `SxAtom`
and renamed three `prob` fields. Use the [migration steps](MIGRATION.md#same-version-different-source)
and specify the exact commit. An earlier compatibility job skipped
all 253 rules. The [check of both libraries](audit/evidence/interface-and-merge-checks-2026-12-31.md)
explains the 223 active rules, the 30 omitted by the tool and the
known change that the check must find.

To reproduce the prerelease, use the checksum-verified source archive or its peeled commit.
For the examples on this page, replace the placeholder below with the full commit ID of
[the checkout being read](#run-the-examples-from-this-revision). These can be different revisions.

```toml
[dependencies]
pid-core = { git = "https://github.com/sepahead/pid-rs", rev = "<40-character commit SHA>" }
```

The `v0.9.0` review tag is annotated but deliberately unsigned under repository policy.
The attached source, scope, and provenance files are covered by SHA-256 and SHA-512 manifests; see
[release reproduction](RELEASE_REPRODUCTION.md). Checksums establish byte integrity, not signer
identity, and neither a tag nor a checksum substitutes for reviewing the estimator's scientific
assumptions. GitHub release immutability locks this prerelease's tag and six attached files and
automatically generates a cryptographically verifiable GitHub release attestation for the
tag, commit, and assets. The prerelease is not marked as the latest production release. Separate
build-provenance attestations, signed human review, SBOMs, and registry publication are reserved for
a later qualified release.

## Ecosystem use

The published `v0.9.0` GitHub-only source-review prerelease and the proposed core `pid-rs` 1.0
boundary are standalone. pid-rs is a protocol-neutral library and tooling project, not an NCP
peer, provider, or consumer. It receives no NCP role receipt. Any NCP-facing integration belongs
to a downstream, consumer-owned optional adapter; no downstream service is a build or runtime
dependency of pid-rs, and no PID result or run log grants identity, capability, permission, or
authority.

Compatibility with Prisoma, Galadriel, Crebain, Haldir, external-authority adapters, and full-stack
deployment profiles is **not claimed** by this published `v0.9.0` review prerelease. An NCP
candidate or release has its own authorization and qualification boundary: it neither changes
pid-rs release status nor turns pid-rs into an NCP role subject.

## Workspace

| Crate | Purpose |
|---|---|
| [`pid-core`](crates/pid-core) | Estimators, PID lattices, invariants, diagnostics, preprocessing, and `exp0`. |
| [`pid-runlog`](crates/pid-runlog) | Versioned run-log schema plus replay/validate/compare CLI. |
| [`pid-python`](crates/pid-python) | PyO3/maturin bindings exposed as `pid_core_rs`. |

The minimum supported Rust version (MSRV) is 1.89. Continuous integration (CI)
checks it. The [core](crates/pid-core/src/lib.rs) forbids unsafe Rust in its own code.
This keeps the count and estimation code within Rust's checked memory rules.
It does not cover all dependencies, the Python boundary, numerical errors or
scientific assumptions. The optional `parallel` feature must remain
bit-identical to the serial estimator path.

## Read, use, or continue the project

The [complete reading index](READING_INDEX.md) pairs each installed standalone report with its source. For each edition check which PDF the readers inspected. A [bias paper example](audit/evidence/reader-guide-2026-12-20.md#which-pdf-did-the-readers-see) shows why the PDF and both reader records must agree. The [report checks](audit/evidence/reader-guide-2026-12-20.md#what-changed-in-the-installed-files) explain how to verify the sources, the installed files and the observations separately. The index also links the current decisions, failed attempts, executable tools and earlier editions. The [categorical study list](audit/research/categorical-studies-index.md) follows the argument from a reading to an exact count.

The [results guide](MATHEMATICAL_RESULTS_GUIDE_CURRENT.md) connects the results to the questions they answer. The [foundation guide](MATHEMATICAL_FOUNDATIONS_2026_11.md) gives the underlying mathematics. Use the [prior methods and baselines](PID_ALTERNATIVES_AND_INCREMENTAL_VALUE.md) to decide when a simpler calculation suffices. The [correction record](audit/evidence/corrections-and-counterexamples.md) preserves negative results.

### Research index

| Task | Start here | Contents |
|---|---|---|
| Run a categorical example | [Categorical quickstart](#categorical-data-is-not-numeric-data), [pid-core guide](crates/pid-core/README.md) | Empirical-PMF inputs, typed atoms, and explicit fitted quantization |
| Assess continuous data | [Continuous quickstart](#continuous-quickstart), [scientific cautions](#scientific-cautions) | Support declarations, reports, geometry limits, and experimental PID boundaries |
| Choose a method or API | [Methods summary](METHODS_SUMMARY.md), [full catalog](METHODS.md) | Defining sources, repository compositions, input domains, feature gates, and limitations |
| Assess implementation and compute cost | [Rust implementation and cost](RUST_IMPLEMENTATION_AND_COST.md) | Current APIs, source-derived time and memory costs, resource limits, and unimplemented research routes |
| Decide when four moments give the requested accuracy | [Two threshold proofs](audit/research/angular-ray-monotonicity/EXPOSITION.md) · [PDF](output/pdf/angular-ray-monotonicity.pdf) · [Earlier extremum](audit/research/angular-truncation-extremum/EXPOSITION.md) · [Unit-amplitude result](audit/research/angular-unit-boundary/EXPOSITION.md) · [Finite grid](audit/research/angular-quadrature-grid/EXPOSITION.md) | For one four-angle population law in a fixed radian scale, keep the three lower-order terms exact. At radius 0.29 every direction passes the strict one-part-per-million test. At 0.33 some pass. At 0.35 none pass. A total of 7,278 even joint moments is necessary and sufficient to pass at every positive radius through one. The model uses the continuous shared exclusions of Ehrlich and coauthors. |
| Calculate which neighbours enter an estimate | [Count and distance geometry](audit/research/strict-neighbour-count-geometry/README.md) · [Illustrated PDF](output/pdf/strict-neighbour-count-geometry.pdf) | A strict-count triangle applies separately to scalar KSG mutual information and two-source continuous shared exclusions. With three rows and rank one, the lowest local value is −1/2 nat and the lowest three-row mean is −1/3 nat. The five-row example also checks the actual two-source Rust report. |
| Read a complete categorical count table | [Token](audit/research/categorical-state-token/README.md) · [State array](audit/research/categorical-state-arrays/README.md) · [Complete input and worked example](audit/research/categorical-whole-count-input/README.md) · [PDF](output/pdf/categorical-whole-count-input.pdf) | For up to 1,024 occupied keys and four mebibytes, two admissible files are equal exactly when their integer counts agree at every key. The stock proofs distinguish a prefix from a complete file. A separate size proof reaches the four-mebibyte limit first at 117 rows, or 125 with counts fixed at one. The output certificate has a separate specification. |
| Count source and target events in a decoded three-source table | [Worked question and proof](audit/research/categorical-counted-events/README.md) · [Paper](output/pdf/categorical-counted-events.pdf) · [Evidence and failed controls](audit/research/categorical-counted-events/EVIDENCE.md) | Stock Lean checked 21 statements connecting the decoded table to four weighted totals at each of its 18 registered rules. Write $V$ for the count in both the source event and the target event. Both local logarithms are finite exactly when $V>0$. Even an unoccupied full query can meet this condition. The empirical mean uses occupied keys and their positive relative counts. |
| Recover the order of the 18 categorical source rules | [Nine-row example and proof](audit/research/categorical-count-order/README.md) · [Illustrated paper](output/pdf/categorical-count-order.pdf) · [Exact checks](audit/research/categorical-count-order/EVIDENCE.md) | Three target counts at one occupied source query recover all 324 ordered comparisons on the designed table. The signed scores of any unequal pair can change order between two target labels. |
| Test the effect of a wrong target label | [Worked nine-record example](audit/research/categorical-target-replacement/README.md) · [Illustrated paper](output/pdf/categorical-target-replacement.pdf) | Keep each source row. With probability $e$, independently redraw its outcome from the original label distribution. In the exact law of this example the count test first accepts six false inclusions at $e=3/5$. A single set of randomly relabelled records has a separate success probability. |
| Design independent categorical test tables | [Construct the independent tables](audit/research/independent-categorical-order/README.md) · [Illustrated paper](output/pdf/independent-categorical-order.pdf) | At a common source query, three tables are necessary and sufficient when the three binary sources and the target are mutually independent within each table. The test compares all 324 ordered rule pairs. With all 16 keys occupied, 48 observations per table suffice and are necessary for three tables. Reducing the original 256 to 48 cuts the smallest decisive count difference from 40 to one. Each omission admits 15 false inclusions. Only 14 coincide across designs. |
| Decide whether to record which stimulus setting is larger | [Shai simulation data](https://modeldb.science/180373) · [Study and simpler comparisons](audit/research/dendritic-stimulus-resolution/README.md) · [Illustrated report](output/pdf/dendritic-stimulus-resolution.pdf) | With settings recorded in ranges of 100 inputs, the bit leaves 486 of 651 class decisions correct and changes their probabilities. The signed shared-exclusions and Williams–Beer definitions allocate the same 0.01155 nats differently. |
| Compare recorded robot wrist trends | [Donor experiment](https://doi.org/10.1007/978-1-4615-5725-8_23) · [UCI data](https://doi.org/10.24432/C5M89N) · [Study](audit/research/robot-wrist-slope-signs/EXPOSITION.md) · [PDF](output/pdf/robot-wrist-slope-signs.pdf) · [Trace comparison](audit/research/robot-wrist-slope-signs/trace-provenance.json) | Five task tables use 463 records. LP2 and LP3 assign different targets to the same 47 transfer cases. An extra trend can reduce same-table log loss even when the most frequent class stays the same. |
| Trace corrections and counterexamples | [Public findings index](audit/evidence/corrections-and-counterexamples.md) · [Changelog](CHANGELOG.md) | Exact assumptions, adverse examples, source revisions and current results |
| Study the mathematics | [Current results guide](MATHEMATICAL_RESULTS_GUIDE_CURRENT.md) · [PDF](output/pdf/mathematical-results-guide-current.pdf) · [Foundation guide](MATHEMATICAL_FOUNDATIONS_2026_11.md) | Finite categorical results, continuous angular accuracy, neighbour counts, worked examples and the source and limits of each check |
| Recompute the November 2026 finite results | [Dependent-window counterexample](DEPENDENCY_COLORED_SXPID_CONCENTRATION.md), [registry controls](audit/research/finite-three-source-controls/README.md) and [three-source weighted counts](audit/research/three-source-alphabet-counts/README.md) ([PDF](output/pdf/three-source-alphabet-counts.pdf)) | Exact counting for 300 overlapping triples, twelve finite-registry controls and 22 Lean theorems for heterogeneous labels and finite row weights. A [separate stock proof](audit/research/three-source-w02/README.md) checks both assertions of the original eighteen-family test. |
| Find the supported states of three categorical sources and a target | [Proof and examples](audit/research/three-source-supported-states/README.md), [PDF](output/pdf/three-source-supported-states.pdf) and [22 weighted-count statements](audit/research/three-source-supported-states/LEDGER.md) | The weight of a complete state determines where all 18 local shared-exclusion calculations are finite. An eight-row parity example tests what happens at an absent state. |
| Recompute two target-conditioned information ratios | [Definitions and numerical examples](audit/research/normalized-shannon-arithmetic/README.md) · [PDF](output/pdf/normalized-shannon-arithmetic.pdf) | Exact rounding from supplied binary64 inputs, including the comparison of 184 Rust reports with two reference calculations |
| Analyze coarse, middle and fine categorical readings | [Structural proof and count examples](audit/research/nested-categorical-sources/EXPOSITION.md) · [PDF](output/pdf/nested-categorical-sources.pdf) | When every finer label determines the next coarser label on the support, only three of 18 atom nodes can carry information about the chosen target. A separate count product tests this relation. Its smallest failing value depends on the total count and the number of occupied fine labels. |
| Check what Lean verified about real logarithms | [Two library bounds](audit/formal/real-log-library-read/HOSTED-RESULTS.md) · [Four proof attempts](audit/formal/real-log-odd-tail/HOSTED-RESULTS.md) · [Two import runs](audit/formal/decoded-real-log-import/HOSTED-RESULTS.md) | Two existing inequalities and a joint library import passed. Four registered attempts at the sharper bound failed. A [later proof](audit/formal/sxpid3-count-intervals/README.md) passed separately. |
| Bound rounding in finite categorical information | [Signed logarithm proof](audit/research/signed-log-certificate-enclosure/EXPOSITION.md) · [PDF](output/pdf/signed-log-certificate-enclosure.pdf) | For a returned coordinate from an admitted three-source table with up to 1,024 occupied rows, the interval is at most two output grid units wide. Two occupied rows attain the bound at each scheduled precision. A worked example gives a narrower real bound after one more term. |
| Interpret a zero source-match value | [Agreement patterns and minimum test sizes](audit/research/categorical-agreement-and-test-size/README.md) · [Illustrated report](output/pdf/categorical-agreement-and-test-size.pdf) | Four observations give zero at all 18 rules and both targets, while the original labels carry half a bit of mutual information. A complete count-order test for three independent, nonconstant source bits needs ten occupied keys and sixteen observations when all three target labels occur at one reference. |
| Check all three-source information products | [Proof for every admitted mathematical input](audit/research/categorical-decoded-inversion/README.md) · [Products and empirical means](output/pdf/categorical-decoded-inversion.pdf) · [Later proof about typed reports](audit/formal/sxpid3-count-intervals/README.md) · [Open obligations for the complete certificate](claims/SX-CERTIFIED-AVERAGED-PID3-001/evidence-adjudication-index.md) · [Two calculations on 20 inputs](audit/research/categorical-decoded-product-checks/README.md) | Each file gives 108 positive rational products. At each rule, multiply the atom products at that rule and all strictly lower rules to recover its cumulative product. The corresponding means add. Two exact calculations agreed on 2,160 entries, including the 648 from six earlier certificates. |
| Read six three-source categorical certificates | [Count tables, outputs and worked examples](audit/research/three-source-six-certificate-observations/README.md) · [PDF](output/pdf/three-source-six-certificate-observations.pdf) | The six tables supply 648 coordinate values and 360 checked relations, including a negative signed atom. |
| Recover useful archived findings | [Current research notes in output](output/RESEARCH_NOTES_2026_10_10.md), [10 October map](RESEARCH_RESULTS_2026_10_10.md) | Categorical entropy bounds, signed-cancellation and predictor examples, stopped-gradient cost and uncertainty, fault-game controls, event logic, useful failures and unrun application plans; current qualified PDF remains open |
| Study finite-prefix MGW means | [Standalone mean bridge](audit/formal/lean-prefix-mgw-mean/PUBLICATION.md), [PDF](output/pdf/prefix-mgw-mean.pdf) | Three separately verified formal results for a project-defined categorical statistic; no new estimator API or finite-sample coverage claim |
| Bound finite-prefix MGW approximation error | [Bias overview](audit/formal/lean-prefix-mgw-bias/SUMMARY.md), [summary PDF](output/pdf/prefix-mgw-bias-summary.pdf), [full proof guide](audit/formal/lean-prefix-mgw-bias/EXPOSITION.md) | Five locally verified bias/support result families for finite categorical laws and IID complete rows; sampling uncertainty remains separate |
| Differentiate finite-prefix MGW means | [Gradient overview](audit/formal/lean-prefix-mgw-gradient/PUBLICATION.md), [complete paper](audit/research/finite-prefix-mgw-gradient/EXPOSITION.md), [PDF](output/pdf/finite-prefix-mgw-gradient.pdf) | Eleven locally verified families for the full-row score, derivative bias, finite encoders and IID second moments; useful training remains to test |
| Study finite first-hit laws and prefix cancellation | [Overview](audit/formal/lean-stopped-prefix-probability/PUBLICATION.md), [complete proof guide](audit/formal/lean-stopped-prefix-probability/EXPOSITION.md), [PDF](output/pdf/stopped-prefix-probability.pdf) | Three locally accepted finite results; a complete-anchor return makes both defined prefix terms zero. Stopped-gradient and implementation results remain open |
| Check a derivative argument at changing support | [MI cusp derivation](audit/research/support-change-mi-cusp/EXPOSITION.md), [PDF](output/pdf/support-change-mi-cusp.pdf) | A handwritten counterexample: zero cell tangents do not imply a zero information derivative; explicit-path formal verification remains open |
| Study finite MGW comparisons | [Finite comparison and derivation](audit/formal/lean-mgw-fixed-world/PUBLICATION.md), [PDF](output/pdf/mgw-fixed-world-added-information.pdf) | Equal synergy with different added information under a fixed target and baseline; corrected citation and preserved 21-target evidence, with public replay qualification open |
| Understand target-copy models | [Standalone note](audit/evidence/finite-target-copy-mgw-synergy.md), [PDF](output/pdf/finite-target-copy-mgw-synergy.pdf) | Exact categorical MGW identities, named-PID comparisons and signed cancellation; eleven local Lean targets, with complete replay qualification open |
| Read a three-source categorical count table | [Encoding, inverse and finite check](audit/research/categorical-count-table-encoding/README.md), [PDF](output/pdf/canonical-count-tables.pdf) | The written proof gives a two-sided inverse for the original grammar. The Python reference reproduces the bytes of 29,403 tables. Compiled-parser refinement and resource admission remain open. |
| Check a claim | [Assurance registry](audit/evidence/assurance-registry.json), [known limitations](KNOWN_LIMITATIONS.md) | Scoped evidence and open obligations; follow each claim's current decision |
| Re-check the estimators | [Cross-implementation re-verification](audit/evidence/cross-implementation-reverification-2026-09-26.md), [PDF](output/pdf/cross-implementation-reverification.pdf) | Finite estimator comparisons, the expected reason for each of 17 rejected inputs, a four-noise-level Gaussian comparison and a review of the formal statements |
| Assess an application | [Ecosystem capabilities](ECOSYSTEM_CAPABILITIES.md), [sensor and Galadriel guide](PID_SENSOR_PLACEMENT_AND_GALADRIEL_GUIDE.md) | Physical inputs, alphabets, targets, simpler comparators, resource limits, and qualification gaps |
| Tolerate faulty sensors | [Fault-tolerance note](audit/research/fault-tolerant-shared-exclusions/EXPOSITION.md), [PDF](output/pdf/fault-tolerant-shared-exclusions.pdf) | MGW events as fault-consistency sets, a Lean-checked validity bound, exact non-monotone examples and a fault-injection test with negative worst-case and wrong-budget results; development evidence only |
| Compare source representations | [Source-partition report](audit/research/source-coupling-compression/EXPOSITION.md), [PDF](output/pdf/source-coupling-compression.pdf) | Bounds on the total change of the MGW atoms when sources are recoded: a coupling bound with exact three-source weights, lower bounds from mutual information with a closed-form best bound, a recoverable-tuple counterexample and exact checks on two public occupancy recordings; in the [30 retained comparisons](audit/research/source-coupling-compression/summary.csv) the range bound is smaller on all 21 distributions with a nonzero change and on four of the other nine. See the [outward rounding correction](audit/evidence/source-partition-bounds-correction-2026-11-18.md) and [sign constraints](audit/evidence/source-partition-sign-margin-2026-11-19.md). The records include pooled rows from the same recordings |
| Plan an embodied sensor study | [Sensor overview](audit/research/embodied-sensor-utility/OVERVIEW.md), [overview PDF](output/pdf/embodied-sensor-overview.pdf), [full derivation](audit/research/embodied-sensor-utility/EXPOSITION.md) | Availability, signed MGW allocations and predictive loss; proposed offline evaluation against task loss, MI/CMI and masking baselines |
| Develop or review a result | [Mathematical workflow](MATHEMATICAL_PROBLEM_SOLVING_WORKFLOW.md), [discovery and durability blueprint](PID_DISCOVERY_VERIFICATION_AND_DURABILITY_BLUEPRINT.md) | Proof routes, counterexamples, failed attempts, formal checks, councils, and evidence preservation |
| Understand the AI-assisted process | [Reader contract](RESEARCH_READER_AND_VERIFICATION_CONTRACT.md), [evidence report](RESEARCH_PROCESS_EVIDENCE_2026_10_10.md), [10 October map](RESEARCH_RESULTS_2026_10_10.md) | Actual strategy, selection, review dependencies, checked examples, diagrams and open gaps; no measured workflow-superiority claim |
| Resume unfinished work | [Session handoff](SESSION_HANDOFF.md), [agent instructions](AGENTS.md), [maintainer reference](MAINTAINER_REFERENCE.md) | Current evidence, remaining work and replay commands |

The recovery record lists the 38 categorical checks and 20 application checks. A separate [count-table supplement](audit/research/categorical-agreement-and-test-size/noisy-parity/README.md) works through 42 false implications on each of two tables. [Recovered proofs, recorded sensor examples and original print editions](audit/evidence/categorical-proofs-and-print-editions-2026-12-01.md)

The [revised foundations](MATHEMATICAL_FOUNDATIONS_2026_11.md) and [print edition](output/pdf/mathematical-foundations-reader.pdf) define all steps of the row experiment. They distinguish a density bound near the tested point from a global bound. The [earlier edition guide](MATHEMATICAL_RESULTS_GUIDE.md) explains the changes. See the [print comparison](audit/evidence/placement-and-editions-2026-12-21.md), [original November print inputs](https://github.com/sepahead/pid-rs/tree/7d129069df6e649a04a1c81770061526c01d0f40), [earlier November file](MATHEMATICAL_FOUNDATIONS_2026_11.md.in) and [September printing](output/pdf/mathematical-results-guide.pdf). Those inputs retain their original scope.

## References

This short list covers the principal PID/MI lineage. The exhaustive method-by-method bibliography,
including diagnostics, preprocessing, geometry, resampling, multiple testing, external code, and
entries with no dedicated paper, is in [`METHODS.md`](METHODS.md).

| Component | Reference |
|---|---|
| KSG mutual information | Kraskov, Stögbauer & Grassberger (2004), *Physical Review E* 69, 066138 |
| Discrete shared exclusions | Makkeh, Gutknecht & Wibral (2021). [Defining paper](https://doi.org/10.1103/PhysRevE.103.032149) · [Reference implementation](https://github.com/Abzinger/SxPID) |
| PID parthood foundation | Gutknecht, Wibral & Makkeh (2021). [Published paper](https://doi.org/10.1098/rspa.2021.0110) · [Preprint v2](https://arxiv.org/abs/2008.09535v2) |
| Continuous shared exclusions | Ehrlich et al. (2024), [Physical Review E 110, 014115](https://doi.org/10.1103/PhysRevE.110.014115) · [Authors’ estimator code](https://gitlab.gwdg.de/wibral/continuouspidestimator) |
| $I_{\min}$ PID | Williams & Beer (2010). [Defining preprint, v1](https://arxiv.org/abs/1004.2515v1) |
| $\bar r$ and $\bar v$ | Gutknecht et al. called the degrees *Shannon invariants* in 2025. The November 2026 revision calls them *Shannon observables*. [2025 definitions, v1](https://arxiv.org/abs/2504.15779v1) · [2026 revision, v2](https://arxiv.org/abs/2504.15779v2). The [source-only ratios](audit/research/normalized-shannon-arithmetic/README.md) agree in exact arithmetic when the target is the complete source tuple with positive entropy. |
| O-information | Rosas et al. (2019), [Physical Review E 100, 032305](https://doi.org/10.1103/PhysRevE.100.032305) |
| kNN sample complexity | Gao, Ver Steeg & Galstyan (2015). [Published paper](https://proceedings.mlr.press/v38/gao15.html) |

For academic use, cite the specific method papers identified in
[`METHODS.md`](METHODS.md) and the software metadata in [`CITATION.cff`](CITATION.cff).

## Contributing and security

See [CONTRIBUTING.md](CONTRIBUTING.md), the new project-defined
[mathematical claim and blind-benchmark workflow](MATHEMATICAL_PROBLEM_SOLVING_WORKFLOW.md), and
[CODE_OF_CONDUCT.md](CODE_OF_CONDUCT.md). The workflow describes the process. Each scientific claim needs its own
evidence. Report security issues privately as specified in [SECURITY.md](SECURITY.md).

## License

Project-authored material is licensed under either [MIT](LICENSE-MIT) or
[Apache-2.0](LICENSE-APACHE), at the recipient's option. The three renamed compatibility Works in
`audit/formal/latex/mathematical-results-guide/` are separate: `tagpdf-openaction-compat.tex`,
`hgeneric-uri-contents-compat.tex`, and `l3pdffile-filespec-f-compat.tex`. Each Work is licensed
under [LPPL 1.3c or later](LICENSE-LPPL-1.3c), as its SPDX and exact upstream-provenance header
records. These compatibility Works are not part of a published Cargo package.

Third-party font material retains its applicable terms and notices. Seven tracked static figure
PDFs are used across the mathematical results guide, the separate SxPID3 source-marginal audit,
and the numerical-assurance note. The guide uses four, the SxPID3 paper uses two, the numerical
note uses two, and the crosswalk is shared by the first two documents. They contain embedded
subsets of Source Sans Pro, Latin Modern Sans, or both; see
[THIRD_PARTY_NOTICES.md](THIRD_PARTY_NOTICES.md). The five complete input font files are
digest-selected during bounded regeneration and are not stored in this repository.
Exact local copies of the observed Source Sans OFL file, GUST Font License, and Latin Modern v2.004
manifest are retained and digest-bound. They are provenance records, not authentication or legal
determinations.

The source-specific mathematical-results-guide Pandoc TeX normalizer is distributed under the BSD
3-Clause license. It embeds exact Pandoc 3.1.3 and 3.10.2 template fragments. The retained upstream
notice, exact tag and commit locators, and transfer boundaries are in
[THIRD_PARTY_NOTICES.md](THIRD_PARTY_NOTICES.md). The normalizer is repository tooling and is not
part of a published Cargo package.
