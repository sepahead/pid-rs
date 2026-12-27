[All figures](figures.md) · [Results and definitions](../MATHEMATICAL_RESULTS_GUIDE_CURRENT.md)

# Can a controller recover a label?

Keep the same cases in both tables. In a one-to-one pairing a name has at most one partner on the other side. A prediction can reuse an answer. The last four diagrams explain how to plan a placement study.

An **input** is a reading. The **target** is the quantity to predict. Partial information decomposition (PID) separates information into contributions from groups of inputs. Here **MGW** names the categorical shared exclusions of [Makkeh, Gutknecht and Wibral](https://arxiv.org/abs/2002.03356v5). Match every input in at least one group. Count each matching case once. A **nat** uses natural logarithms. A **bit** as an information unit uses logarithms to base two. A **signed atom** is an individual contribution that may be negative. For an example see [one calculation in four cases](start.md).

## Which differences are just new names?

![Use one dictionary for all four cases. Each label can have at most one partner. A merge loses a distinction. A split allows recovery in only one direction. Permuting names alone loses no cases.](../assets/figures/renaming.png)

[![Zoom in](../assets/zoom.svg)](https://raw.githubusercontent.com/sepahead/pid-rs/main/assets/figures/renaming.png) Use one dictionary for all four cases. Each label can have at most one partner. A merge loses a distinction. A split allows recovery in only one direction. Permuting names alone loses no cases. [Original figure](../audit/research/partition-agreement/figures/renaming.svg) · [Read the study](../audit/research/partition-agreement/README.md)

## When a bound answers the question

![Keep at most one marked cell per row and per column. Keeping two of four cases fails the 40 percent error limit. Keeping three passes. In the second table one upper bound also proves that it passes.](../assets/figures/matching.png)

[![Zoom in](../assets/zoom.svg)](https://raw.githubusercontent.com/sepahead/pid-rs/main/assets/figures/matching.png) Keep at most one marked cell per row and per column. Keeping two of four cases fails the 40 percent error limit. Keeping three passes. In the second table one upper bound also proves that it passes. [Original figure](../audit/research/partition-agreement/figures/matching.svg) · [Read the study](../audit/research/partition-agreement/README.md)

## What the robot event tells us

![Among 47 transfers a one-to-one pairing keeps 31 cases. Choosing the most frequent result separately for each event keeps 36. This permits several events to predict the same result. Both rules were selected and scored on these transfers.](../assets/figures/robot-labels.png)

[![Zoom in](../assets/zoom.svg)](https://raw.githubusercontent.com/sepahead/pid-rs/main/assets/figures/robot-labels.png) Among 47 transfers a one-to-one pairing keeps 31 cases. Choosing the most frequent result separately for each event keeps 36. This permits several events to predict the same result. Both rules were selected and scored on these transfers. [Original figure](../audit/research/partition-agreement/figures/robot-labels.svg) · [Read the study](../audit/research/partition-agreement/README.md)

## What a total spike count can hide

![Match complete trains by a one-to-one assignment of names. A perfect pairing can still hide changed times. Separately compare the activity of the same channel in the same millisecond. Misses use only originally active entries as the denominator. Bars average eight seeds.](../assets/figures/spike-agreement.png)

[![Zoom in](../assets/zoom.svg)](https://raw.githubusercontent.com/sepahead/pid-rs/main/assets/figures/spike-agreement.png) Match complete trains by a one-to-one assignment of names. A perfect pairing can still hide changed times. Separately compare the activity of the same channel in the same millisecond. Misses use only originally active entries as the denominator. Bars average eight seeds. [Original figure](../audit/research/partition-agreement/figures/spike-agreement.svg) · [Read the study](../audit/research/partition-agreement/README.md)

## A deliberately copied force label

![In 117 wrist episodes the target is the recorded force trend itself. Torque adds no conditional information. Its unique mean and the joint mean cancel. This control cannot test detection of an independent fault.](../assets/figures/force-copy-atoms.png)

[![Zoom in](../assets/zoom.svg)](https://raw.githubusercontent.com/sepahead/pid-rs/main/assets/figures/force-copy-atoms.png) In 117 wrist episodes the target is the recorded force trend itself. Torque adds no conditional information. Its unique mean and the joint mean cancel. This control cannot test detection of an independent fault. [Original figure](../audit/research/robot-wrist-copied-target/figures/force-copy-atoms.svg) · [Read the study](../audit/research/robot-wrist-copied-target/README.md)

## Five robot classification tasks

![Use the signs of changes in force and torque on the vertical axis. Both conditional information gains are positive in each task. On the fourth task one sign and both signs each give 72 correct labels out of 117 on the same records.](../assets/figures/information-and-decisions.png)

[![Zoom in](../assets/zoom.svg)](https://raw.githubusercontent.com/sepahead/pid-rs/main/assets/figures/information-and-decisions.png) Use the signs of changes in force and torque on the vertical axis. Both conditional information gains are positive in each task. On the fourth task one sign and both signs each give 72 correct labels out of 117 on the same records. [Original figure](../audit/research/robot-wrist-slope-signs/figures/information-and-decisions.svg) · [Read the study](../audit/research/robot-wrist-slope-signs/EXPOSITION.md)

## What if one reading can change?

![Two copies of the contact state and one unrelated bit leave four ambiguous reports. With three copies the majority identifies the state after at most one replacement. No fault likelihood is assumed.](../assets/figures/reports.png)

[![Zoom in](../assets/zoom.svg)](https://raw.githubusercontent.com/sepahead/pid-rs/main/assets/figures/reports.png) Two copies of the contact state and one unrelated bit leave four ambiguous reports. With three copies the majority identifies the state after at most one replacement. No fault likelihood is assumed. [Original figure](../audit/research/sensor-decisions/reports.svg) · [Read the study](../audit/research/sensor-decisions/README.md)

## From camera or microphone to a test

![Choose what each sensor records, when it records and how the target is obtained. Fix the encoding and time alignment before evaluation. The diagram describes a possible study.](../assets/figures/sensor-data-to-evidence.png)

[![Zoom in](../assets/zoom.svg)](https://raw.githubusercontent.com/sepahead/pid-rs/main/assets/figures/sensor-data-to-evidence.png) Choose what each sensor records, when it records and how the target is obtained. Fix the encoding and time alignment before evaluation. The diagram describes a possible study. [Original figure](../audit/research/embodied-sensor-utility/figures/sensor-data-to-evidence.svg) · [Read the study](../audit/research/embodied-sensor-utility/EXPOSITION.md)

## What the Galadriel study tested

![The upper path shows the offline studies at the cited software revision. The lower path proposes choosing sensor locations. The proposal supplies no result on new missions.](../assets/figures/current-versus-proposed.png)

[![Zoom in](../assets/zoom.svg)](https://raw.githubusercontent.com/sepahead/pid-rs/main/assets/figures/current-versus-proposed.png) The upper path shows the offline studies at the cited software revision. The lower path proposes choosing sensor locations. The proposal supplies no result on new missions. [Original figure](../audit/formal/latex/figures/pid-sensor-placement-and-galadriel-guide/current-versus-proposed.svg) · [Read the study](../PID_SENSOR_PLACEMENT_AND_GALADRIEL_GUIDE.md)

## When a physical reading becomes an input

![A reading needs a time window, a rule for absent values and a fixed set of labels. A change to this encoding changes the quantity being studied.](../assets/figures/measurement-to-estimand.png)

[![Zoom in](../assets/zoom.svg)](https://raw.githubusercontent.com/sepahead/pid-rs/main/assets/figures/measurement-to-estimand.png) A reading needs a time window, a rule for absent values and a fixed set of labels. A change to this encoding changes the quantity being studied. [Original figure](../audit/formal/latex/figures/pid-sensor-placement-and-galadriel-guide/measurement-to-estimand.svg) · [Read the study](../PID_SENSOR_PLACEMENT_AND_GALADRIEL_GUIDE.md)

## When to use a decomposition for placement

![Compare placements on the actual task first. Test the extra analysis against simple placement rules on unused missions. Retain the decomposition for explanation alone if it does not improve the decision.](../assets/figures/placement-evidence-funnel.png)

[![Zoom in](../assets/zoom.svg)](https://raw.githubusercontent.com/sepahead/pid-rs/main/assets/figures/placement-evidence-funnel.png) Compare placements on the actual task first. Test the extra analysis against simple placement rules on unused missions. Retain the decomposition for explanation alone if it does not improve the decision. [Original figure](../audit/formal/latex/figures/pid-sensor-placement-and-galadriel-guide/placement-evidence-funnel.svg) · [Read the study](../PID_SENSOR_PLACEMENT_AND_GALADRIEL_GUIDE.md)

[All figures](figures.md) · [Results and definitions](../MATHEMATICAL_RESULTS_GUIDE_CURRENT.md)
