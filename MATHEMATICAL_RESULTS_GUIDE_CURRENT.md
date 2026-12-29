# Mathematical results guide for December 2026

**Sepehr Mahmoudian · 29 December 2026**

**How much must we record?** A simulated controller sends commands to two worlds. Given the input, can we infer which feedback paths were active? The best rule with one fixed record gets at least 12 of 40 cases wrong. Both records together reduce this to 10. [Why can the joint contribution still be zero?](reading/worlds.md)

**Three practical tests.** [Recover a command after export](reading/recovery.md) · [Find out if better imitation improves control](reading/readout.md) · [Test the decisions left by rounding a neural forecast](reading/fish.md)

**Start small.** [Find out if a room is occupied](reading/room.md). One calculation with light and motion separates a change in probability from a change in action or cost.

![On and quiet occurs in three of sixteen constructed cases. Two of these three include a person. Light on or no motion matches fourteen cases, five with a person. If a miss and a false alarm have the same cost, these two fractions give opposite decisions.](assets/figures/room-match.png)

[![Zoom in](assets/zoom.svg)](https://raw.githubusercontent.com/sepahead/pid-rs/main/assets/figures/room-match.png) On and quiet occurs in three of sixteen constructed cases. Two of these three include a person. Light on or no motion matches fourteen cases, five with a person. If a miss and a false alarm have the same cost, these two fractions give opposite decisions. [Original figure](audit/research/result-map/figures/room-match.svg)

Can the event in a robot log tell us where the part ended up? Four of six front collisions moved it. In two cases the part was lost. [Count the errors in all 47 transfers](reading/robot.md). If you have the full table, counting suffices. [What can two averages tell you if the table is gone?](reading/labels.md)

**[Read from the beginning](reading/start.md)** · **[Complete PDF](output/pdf/mathematical-results-guide-current.pdf)** · [All figures](reading/figures.md) · [Earlier links and corrections](MATHEMATICAL_RESULTS_GUIDE.md)

The web chapters follow the printed text in order. Page numbers refer to the PDF. Choose **Zoom in** under a figure to open the full image. Use your browser’s zoom control to enlarge a detail.

## Choose a question

![Among 47 transfers a one-to-one pairing keeps 31 cases. Choosing the most frequent result separately for each event keeps 36. This permits several events to predict the same result. Both rules were selected and scored on these transfers.](assets/figures/robot-labels.png)

[![Zoom in](assets/zoom.svg)](https://raw.githubusercontent.com/sepahead/pid-rs/main/assets/figures/robot-labels.png) Among 47 transfers a one-to-one pairing keeps 31 cases. Choosing the most frequent result separately for each event keeps 36. This permits several events to predict the same result. Both rules were selected and scored on these transfers. [Original figure](audit/research/partition-agreement/figures/robot-labels.svg)

**[Start with one observation](reading/start.md)** · pp. 1–6

Work through four equally likely switch settings. Find the two contributions that cancel.

**[Neurons, robot records and numerical checks](reading/records.md)** · pp. 7–18

Compare correct answers and probability forecasts. See why a count and a real probability need different checks.

**[Definitions, earlier work and project additions](reading/methods.md)** · pp. 19–30

Separate categorical matching from continuous estimation, sampling assumptions and numerical error.

**[From three inputs to 108 values](reading/counts.md)** · pp. 31–37

Count the rules, recover the individual contributions and test their signs. See where 168 and 166 enter for four inputs.

**[Which rows enter the calculation?](reading/events.md)** · pp. 38–45

Follow one input file through decoding. Find false implications by changing an outcome label.

**[What changes if the recording changes?](reading/measurement.md)** · pp. 46–53

Distinguish a missing label, a new label and a new sample. Compare measured light with a later decision.

**[When does the best action change?](reading/decisions.md)** · pp. 54–67

Check which information survives storage. Count both kinds of error before comparing the totals.

**[How many readings must match?](reading/thresholds.md)** · pp. 68–78

Compare accepting either input with requiring both. Check whether a threshold can reproduce the desired action.

**[How many neural inputs must stay together?](reading/neurons.md)** · pp. 79–86

Work through the grouping argument, a failed bound and its replacement.

**[The same contributions can lead to different alarms](reading/synergy.md)** · pp. 87–98

Check the assumptions behind the symmetry result and test the loss of each action.

**[Which errors can a change of names repair?](reading/labels.md)** · pp. 99–109

Compare two ways of grouping the same cases. Derive a limit on the best one-to-one pairing.

**[What can a robot or simulator discard?](reading/robot.md)** · pp. 110–118

Count the errors on 47 transfers. Then check changes to the identity and timing of spikes in a simulation.

**[Zebrafish signals and stored forecasts](reading/fish.md)** · pp. 119–131

Test the second reading and the effect of rounding. An extra decimal place can change what a controller can do.

**[One face task and three recording methods](reading/brain.md)** · pp. 132–146

Compare two brain signals on the same trials. Keep repeated pictures and the five people distinct.

**[Can one brain image supply the labels of another?](reading/scans.md)** · pp. 147–166

Compare ranks at the same positions in a scan at seven tesla. Check the effect of changing the acquisition.

**[Applications, faults and backup sensors](reading/sensors.md)** · pp. 167–183

Compare additional readings at the same cost. Separate absent measurements from wrong measurements.

**[Can we trust the sign of a very small value?](reading/precision.md)** · pp. 184–208

Separate exact zero, uncertainty about rounding and the error from a finite sample.

**[Which parts of 103 statements were checked?](reading/scope.md)** · pp. 209–237

Use each letter and number to find the argument, its evidence and its limits. A letter is a topic, not a proof rating.

**[What happens when an input stops varying?](reading/binary.md)** · pp. 238–245

Compute bounds for four contributions. Distinguish a binary input from one with more labels.

**[Can a reduced command record survive a stale field?](reading/recovery.md)** · pp. 246–268

Count every possible explanation. Find the smallest label that preserves the requested acceleration, or return only certain answers.

**[Can a disagreement bound train a useful controller?](reading/readout.md)** · pp. 269–305

Compare two ways to fit a rule to spikes. Check imitation and position separately, with and without gaps in the observations.

**[Which simulation changed the command?](reading/worlds.md)** · pp. 306–325

Disable one feedback path at a time. Find which commands distinguish the settings and when the first difference appears.

**[Can we tell whether the room is occupied?](reading/room.md)** · pp. 326–330

Count matches for one light and motion reading. Compare a change in probability, an action and the cost of a mistake.

## Find a calculation by its printed heading

### Exact signs from a supplied two-source count table

[Read the calculation on page 19](reading/methods.md#exact-signs-from-a-supplied-two-source-count-table)

### From dependent observations to a bound on averaged atoms

[Read the calculation on page 21](reading/methods.md#from-dependent-observations-to-a-bound-on-averaged-atoms)

### Five positions account for a third categorical source

[Read the calculation on page 22](reading/methods.md#five-positions-account-for-a-third-categorical-source)

### From a count file to 108 real information values

[Read the calculation on page 31](reading/counts.md#from-a-count-file-to-108-real-information-values)

### Which positions get positive weight after taking a logarithm?

[Read the calculation on page 53](reading/measurement.md#which-positions-get-positive-weight-after-taking-a-logarithm)

### When optimal prediction cannot rank two pooling rules

[Read the calculation on page 54](reading/decisions.md#when-optimal-prediction-cannot-rank-two-pooling-rules)

### When can the target survive a false reading?

[Read the calculation on page 59](reading/decisions.md#when-can-the-target-survive-a-false-reading)

### A worse forecast can retain more information

[Read the calculation on page 64](reading/decisions.md#a-worse-forecast-can-retain-more-information)

### How many readings must match?

[Read the calculation on page 68](reading/thresholds.md#how-many-readings-must-match)

### Which part of the match rule sets the direction?

[Read the calculation on page 69](reading/thresholds.md#which-part-of-the-match-rule-sets-the-direction)

### The exact sign rule

[Read the calculation on page 71](reading/thresholds.md#the-exact-sign-rule)

### When can the mean gain change sign?

[Read the calculation on page 74](reading/thresholds.md#when-can-the-mean-gain-change-sign)

### Two controllers with identical signed information

[Read the calculation on page 76](reading/thresholds.md#two-controllers-with-identical-signed-information)

### Six report values can preserve less than five

[Read the calculation on page 78](reading/thresholds.md#six-report-values-can-preserve-less-than-five)

### How many neural readings must be kept together?

[Read the calculation on page 79](reading/neurons.md#how-many-neural-readings-must-be-kept-together)

### What did the additional mathematics change?

[Read the calculation on page 86](reading/neurons.md#what-did-the-additional-mathematics-change)

### Does more synergy mean fewer mistakes?

[Read the calculation on page 87](reading/synergy.md#does-more-synergy-mean-fewer-mistakes)

### Sharp bounds for a symmetric response

[Read the calculation on page 88](reading/synergy.md#sharp-bounds-for-a-symmetric-response)

### Count mistakes before interpreting synergy

[Read the calculation on page 92](reading/synergy.md#count-mistakes-before-interpreting-synergy)

### Can two records agree after relabelling?

[Read the calculation on page 101](reading/labels.md#can-two-records-agree-after-relabelling)

### Sharp bound on disagreement after relabelling

[Read the calculation on page 103](reading/labels.md#sharp-bound-on-disagreement-after-relabelling)

### What remains unknown from the two unique parts?

[Read the calculation on page 109](reading/labels.md#what-remains-unknown-from-the-two-unique-parts)

### Does a second reading improve a forecast?

[Read the calculation on page 119](reading/fish.md#does-a-second-reading-improve-a-forecast)

### Which part of the comparison comes from PID?

[Read the calculation on page 122](reading/fish.md#which-part-of-the-comparison-comes-from-pid)

### One person and two decisions

[Read the calculation on page 138](reading/brain.md#one-person-and-two-decisions)

### What changes with time or repeated pictures?

[Read the calculation on page 142](reading/brain.md#what-changes-with-time-or-repeated-pictures)

### What does an extra observation buy?

[Read the calculation on page 170](reading/sensors.md#what-does-an-extra-observation-buy)

### A missing value differs from a wrong value

[Read the calculation on page 174](reading/sensors.md#a-missing-value-differs-from-a-wrong-value)

### How much information does that rule cost?

[Read the calculation on page 175](reading/sensors.md#how-much-information-does-that-rule-cost)

### The added value of a second reading

[Read the calculation on page 176](reading/sensors.md#the-added-value-of-a-second-reading)

### Equal synergy can conceal a useless reading

[Read the calculation on page 177](reading/sensors.md#equal-synergy-can-conceal-a-useless-reading)

### Is a backup worth the price?

[Read the calculation on page 178](reading/sensors.md#is-a-backup-worth-the-price)

### The total and the increment have different weights

[Read the calculation on page 180](reading/sensors.md#the-total-and-the-increment-have-different-weights)

### How far can four atoms move when one input stops varying?

[Read the calculation on page 238](reading/binary.md#how-far-can-four-atoms-move-when-one-input-stops-varying)
