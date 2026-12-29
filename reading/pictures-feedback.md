[All figures](figures.md) · [Results and definitions](../MATHEMATICAL_RESULTS_GUIDE_CURRENT.md)

# Can a good copy make a poor controller?

CREBAIN simulates a drone. The NEST simulator supplies spikes, the firing events of model neurons. Recover a requested acceleration from a table. Trace how two simulated worlds can affect each other through a controller. Then train a rule to copy commands. A correct record, a close copy and a small position error are three different objectives.

An **input** is a reading. The **target** is the quantity to predict. Partial information decomposition (PID) separates information into contributions from groups of inputs. Here **MGW** names the categorical shared exclusions of [Makkeh, Gutknecht and Wibral](https://arxiv.org/abs/2002.03356v5). Match every input in at least one group. Count each matching case once. A **nat** uses natural logarithms. A **bit** as an information unit uses logarithms to base two. A **signed atom** is an individual contribution that may be negative. For an example see [one calculation in four cases](start.md).

## Can two histories leave the same report?

![In a drone simulation one old field can turn two different requests into the same report. The correct accelerations are −1 and −2 metres per second squared. The substitutions are test inputs, not observed faults.](../assets/figures/wrist-record.png)

[![Zoom in](../assets/zoom.svg)](https://raw.githubusercontent.com/sepahead/pid-rs/main/assets/figures/wrist-record.png) In a drone simulation one old field can turn two different requests into the same report. The correct accelerations are −1 and −2 metres per second squared. The substitutions are test inputs, not observed faults. [Original figure](../audit/research/wrist-command/figures/wrist-record.svg) · [Read the study](../audit/research/wrist-command/RESULTS.md)

## How many extra labels are necessary?

![Allow a change in at most one group of fields. A label computed only from the clean command must distinguish every pair of commands that could explain one reading. The allowed replacements and cell counts change the answer.](../assets/figures/wrist-labels.png)

[![Zoom in](../assets/zoom.svg)](https://raw.githubusercontent.com/sepahead/pid-rs/main/assets/figures/wrist-labels.png) Allow a change in at most one group of fields. A label computed only from the clean command must distinguish every pair of commands that could explain one reading. The allowed replacements and cell counts change the answer. [Original figure](../audit/research/wrist-command/figures/wrist-labels.svg) · [Read the study](../audit/research/wrist-command/RESULTS.md)

## Which requests can we recover without adding a field?

![Try each of four groups at 630 transitions. A copy can leave the values unchanged. Comparing two commands rejects 1,062 cases. Checking all possible explanations in the cell model rejects 728. Restricting the possibilities to the preceding values in these runs rejects 564. No count estimates a fault rate.](../assets/figures/wrist-rejection.png)

[![Zoom in](../assets/zoom.svg)](https://raw.githubusercontent.com/sepahead/pid-rs/main/assets/figures/wrist-rejection.png) Try each of four groups at 630 transitions. A copy can leave the values unchanged. Comparing two commands rejects 1,062 cases. Checking all possible explanations in the cell model rejects 728. Restricting the possibilities to the preceding values in these runs rejects 564. No count estimates a fault rate. [Original figure](../audit/research/wrist-command/figures/wrist-rejection.svg) · [Read the study](../audit/research/wrist-command/RESULTS.md)

## Can two separate simulations affect one another?

![In this CREBAIN configuration the two simulated worlds send velocities to the same neural controller. Remove one feedback path at a time. Compare requests on the other side at 64 steps for each of ten inputs. Both builds of the neural simulator gave the same counts.](../assets/figures/world-returns.png)

[![Zoom in](../assets/zoom.svg)](https://raw.githubusercontent.com/sepahead/pid-rs/main/assets/figures/world-returns.png) In this CREBAIN configuration the two simulated worlds send velocities to the same neural controller. Remove one feedback path at a time. Compare requests on the other side at 64 steps for each of ten inputs. Both builds of the neural simulator gave the same counts. [Original figure](../audit/research/wrist-command/figures/world-returns.svg) · [Read the study](../audit/research/wrist-command/FEEDBACK.md)

## Can the records identify the feedback settings?

![Each group of four letters compares the command histories for four equally weighted settings. Identical letters in a group mean identical histories. For each of ten known inputs, choose one answer per letter. Even using both sides forces ten errors in forty cases. Decline all ambiguous cases to avoid a wrong answer.](../assets/figures/switch-histories.png)

[![Zoom in](../assets/zoom.svg)](https://raw.githubusercontent.com/sepahead/pid-rs/main/assets/figures/switch-histories.png) Each group of four letters compares the command histories for four equally weighted settings. Identical letters in a group mean identical histories. For each of ten known inputs, choose one answer per letter. Even using both sides forces ten errors in forty cases. Decline all ambiguous cases to avoid a wrong answer. [Original figure](../audit/research/wrist-command/figures/switch-histories.svg) · [Read the study](../audit/research/wrist-command/FEEDBACK.md)

## Which commands preserve the first sign of a difference?

![Each pair of rows switches west feedback on and off at the same input. East feedback stays on. Compare all five commands at the first difference. The east elbow and west lift preserve every distinction by the end. Include the west wrist to preserve when each first appears. All three are needed among fixed choices of fields in these runs.](../assets/figures/earliest-fields.png)

[![Zoom in](../assets/zoom.svg)](https://raw.githubusercontent.com/sepahead/pid-rs/main/assets/figures/earliest-fields.png) Each pair of rows switches west feedback on and off at the same input. East feedback stays on. Compare all five commands at the first difference. The east elbow and west lift preserve every distinction by the end. Include the west wrist to preserve when each first appears. All three are needed among fixed choices of fields in these runs. [Original figure](../audit/research/wrist-command/figures/earliest-fields.svg) · [Read the study](../audit/research/wrist-command/FEEDBACK.md)

## How can a drone move west while it accelerates east?

![A rule trained on other starts reads spikes from eight simulated neurons. In this example the two differences are 10 and 4. The eastward acceleration slows the drone. It does not reverse its velocity in one step.](../assets/figures/readout-step.png)

[![Zoom in](../assets/zoom.svg)](https://raw.githubusercontent.com/sepahead/pid-rs/main/assets/figures/readout-step.png) A rule trained on other starts reads spikes from eight simulated neurons. In this example the two differences are 10 and 4. The eastward acceleration slows the drone. It does not reverse its velocity in one step. [Original figure](../audit/research/spiking-readout/figures/readout-step.svg) · [Read the study](../audit/research/spiking-readout/RESULTS.md)

## Does a smaller error bound mean fewer mistakes?

![The 224 rules are settings for converting spikes to commands. On the same teacher data, setting 84 has a smaller upper bound than 45 but makes 564 mistakes against 560. Both the bound and direct counting select setting 85.](../assets/figures/readout-grid.png)

[![Zoom in](../assets/zoom.svg)](https://raw.githubusercontent.com/sepahead/pid-rs/main/assets/figures/readout-grid.png) The 224 rules are settings for converting spikes to commands. On the same teacher data, setting 84 has a smaller upper bound than 45 but makes 564 mistakes against 560. Both the bound and direct counting select setting 85. [Original figure](../audit/research/spiking-readout/figures/readout-grid.svg) · [Read the study](../audit/research/spiking-readout/RESULTS.md)

## What happens after ten missing readings?

![In the first gap, withhold ten readings. With sensor loss the filter starts a new track and takes the true simulated velocity. When only the controller misses readings the filter continues to estimate velocity from position. The estimates differ after the gap.](../assets/figures/readout-gap.png)

[![Zoom in](../assets/zoom.svg)](https://raw.githubusercontent.com/sepahead/pid-rs/main/assets/figures/readout-gap.png) In the first gap, withhold ten readings. With sensor loss the filter starts a new track and takes the true simulated velocity. When only the controller misses readings the filter continues to estimate velocity from position. The estimates differ after the gap. [Original figure](../audit/research/spiking-readout/figures/readout-gap.svg) · [Read the study](../audit/research/spiking-readout/RESULTS.md)

## Can different error costs change the choice?

![Count missed, extra and reversed commands on the simulated teacher paths with sensor loss. The rule chosen by the bound beats both displayed alternatives only in a narrow price range. Reversing a command must cost less than missing it.](../assets/figures/readout-prices.png)

[![Zoom in](../assets/zoom.svg)](https://raw.githubusercontent.com/sepahead/pid-rs/main/assets/figures/readout-prices.png) Count missed, extra and reversed commands on the simulated teacher paths with sensor loss. The rule chosen by the bound beats both displayed alternatives only in a narrow price range. Reversing a command must cost less than missing it. [Original figure](../audit/research/spiking-readout/figures/readout-prices.svg) · [Read the study](../audit/research/spiking-readout/RESULTS.md)

## Does advance warning of sensor loss change the choice?

![A uses the bound. B uses variation of information. L uses the pair of spike differences. Prices give the cost of each error in copying the teacher. The shaded regions show when A can cost less for some choice of prices in the other two tests. With advance knowledge of sensor loss, B and L can take turns. Only the thin triangle remains. The listed totals use illustrative prices.](../assets/figures/readout-availability.png)

[![Zoom in](../assets/zoom.svg)](https://raw.githubusercontent.com/sepahead/pid-rs/main/assets/figures/readout-availability.png) A uses the bound. B uses variation of information. L uses the pair of spike differences. Prices give the cost of each error in copying the teacher. The shaded regions show when A can cost less for some choice of prices in the other two tests. With advance knowledge of sensor loss, B and L can take turns. Only the thin triangle remains. The listed totals use illustrative prices. [Original figure](../audit/research/spiking-readout/figures/readout-availability.svg) · [Read the study](../audit/research/spiking-readout/RESULTS.md)

## Which rule copies the teacher and which holds position?

![Compare the rule selected by the bound with the rule selected by variation of information. In both tests with gaps the first makes fewer imitation errors in total. The second keeps the simulated drone closer to the desired position on average at each of twelve starts.](../assets/figures/readout-loss.png)

[![Zoom in](../assets/zoom.svg)](https://raw.githubusercontent.com/sepahead/pid-rs/main/assets/figures/readout-loss.png) Compare the rule selected by the bound with the rule selected by variation of information. In both tests with gaps the first makes fewer imitation errors in total. The second keeps the simulated drone closer to the desired position on average at each of twelve starts. [Original figure](../audit/research/spiking-readout/figures/readout-loss.svg) · [Read the study](../audit/research/spiking-readout/RESULTS.md)

## Can two similar position errors conceal different commands?

![Each rule controls the drone on its own path for 300 steps. The simple sign rule changes acceleration often. One path shows the commands. A separate comparison uses all twelve starts.](../assets/figures/readout-motion.png)

[![Zoom in](../assets/zoom.svg)](https://raw.githubusercontent.com/sepahead/pid-rs/main/assets/figures/readout-motion.png) Each rule controls the drone on its own path for 300 steps. The simple sign rule changes acceleration often. One path shows the commands. A separate comparison uses all twelve starts. [Original figure](../audit/research/spiking-readout/figures/readout-motion.svg) · [Read the study](../audit/research/spiking-readout/RESULTS.md)

[All figures](figures.md) · [Results and definitions](../MATHEMATICAL_RESULTS_GUIDE_CURRENT.md)
