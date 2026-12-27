[All figures](figures.md) · [Results and definitions](../MATHEMATICAL_RESULTS_GUIDE_CURRENT.md)

# Would another reading help?

A bit as an input is a choice between two values. These examples compare extra information after a first reading, information available only from a combination and the cost of a wrong action. Each needs its own calculation.

An **input** is a reading. The **target** is the quantity to predict. Partial information decomposition (PID) separates information into contributions from groups of inputs. Here **MGW** names the categorical shared exclusions of [Makkeh, Gutknecht and Wibral](https://arxiv.org/abs/2002.03356v5). Match every input in at least one group. Count each matching case once. A **nat** uses natural logarithms. A **bit** as an information unit uses logarithms to base two. A **signed atom** is an individual contribution that may be negative. For an example see [one calculation in four cases](start.md).

## The same starting population

![Three independent fair bits give eight equally likely outcomes. The target consists of the first two bits. After reading the first, add either the unrelated third bit or the missing second bit.](../assets/figures/observation-maps.png)

[![Zoom in](../assets/zoom.svg)](https://raw.githubusercontent.com/sepahead/pid-rs/main/assets/figures/observation-maps.png) Three independent fair bits give eight equally likely outcomes. The target consists of the first two bits. After reading the first, add either the unrelated third bit or the missing second bit. [Original figure](../audit/formal/latex/figures/mgw-fixed-world/observation-maps.svg) · [Read the study](../audit/evidence/mgw-fixed-world-added-information-2026-09-09.md)

## Count the matching outcomes

![At the highlighted observation, either choice of second input matches six of eight outcomes under the rule that accepts either match. Both outcomes with the required target are among the six.](../assets/figures/shared-exclusion-events.png)

[![Zoom in](../assets/zoom.svg)](https://raw.githubusercontent.com/sepahead/pid-rs/main/assets/figures/shared-exclusion-events.png) At the highlighted observation, either choice of second input matches six of eight outcomes under the rule that accepts either match. Both outcomes with the required target are among the six. [Original figure](../audit/formal/latex/figures/mgw-fixed-world/shared-exclusion-events.svg) · [Read the study](../audit/evidence/mgw-fixed-world-added-information-2026-09-09.md)

## Equal synergy, different added information

![Both choices give synergy equal to the natural logarithm of 4/3 in nats. Adding the unrelated bit gives no extra information. Adding the missing bit gives the natural logarithm of two. Direct conditional information also distinguishes them.](../assets/figures/mgw-matched-comparison.png)

[![Zoom in](../assets/zoom.svg)](https://raw.githubusercontent.com/sepahead/pid-rs/main/assets/figures/mgw-matched-comparison.png) Both choices give synergy equal to the natural logarithm of 4/3 in nats. Adding the unrelated bit gives no extra information. Adding the missing bit gives the natural logarithm of two. Direct conditional information also distinguishes them. [Original figure](../audit/formal/latex/figures/mgw-fixed-world/mgw-matched-comparison.svg) · [Read the study](../audit/evidence/mgw-fixed-world-added-information-2026-09-09.md)

## If the target contains both inputs

![The two diagonal cells have probability 3/8 each. The two other cells have probability 1/8 each. Matching either input has probability 5/8 on the diagonal and 7/8 off it. Average the two local synergies with weights 3/4 and 1/4.](../assets/figures/event-union.png)

[![Zoom in](../assets/zoom.svg)](https://raw.githubusercontent.com/sepahead/pid-rs/main/assets/figures/event-union.png) The two diagonal cells have probability 3/8 each. The two other cells have probability 1/8 each. Matching either input has probability 5/8 on the diagonal and 7/8 off it. Average the two local synergies with weights 3/4 and 1/4. [Original figure](../audit/formal/latex/figures/mgw-target-copy/event-union.svg) · [Read the study](../audit/evidence/finite-target-copy-mgw-synergy.md)

## Can a spare reading help?

![An unrelated bit and the missing target bit have the same synergy. A copy of the baseline can still help if the baseline is sometimes unavailable. The example uses masks independent of the readings and target.](../assets/figures/signed-atoms-and-sensor-value.png)

[![Zoom in](../assets/zoom.svg)](https://raw.githubusercontent.com/sepahead/pid-rs/main/assets/figures/signed-atoms-and-sensor-value.png) An unrelated bit and the missing target bit have the same synergy. A copy of the baseline can still help if the baseline is sometimes unavailable. The example uses masks independent of the readings and target. [Original figure](../audit/research/embodied-sensor-utility/figures/signed-atoms-and-sensor-value.svg) · [Read the study](../audit/research/embodied-sensor-utility/EXPOSITION.md)

## When each sensor is available

![Only a working candidate can add information. If the baseline works too, use information conditional on it. If the baseline fails, use the candidate alone. The simple product weights require independent availability events.](../assets/figures/availability-weighted-gain.png)

[![Zoom in](../assets/zoom.svg)](https://raw.githubusercontent.com/sepahead/pid-rs/main/assets/figures/availability-weighted-gain.png) Only a working candidate can add information. If the baseline works too, use information conditional on it. If the baseline fails, use the candidate alone. The simple product weights require independent availability events. [Original figure](../audit/research/embodied-sensor-utility/figures/availability-weighted-gain.svg) · [Read the study](../audit/research/embodied-sensor-utility/EXPOSITION.md)

## The difference between information and model loss

![An ideal forecast uses the actual conditional probabilities. Fitted forecasts can have extra logarithmic loss. Worse prediction after adding an input is possible even when the ideal gain is positive.](../assets/figures/loss-gap.png)

[![Zoom in](../assets/zoom.svg)](https://raw.githubusercontent.com/sepahead/pid-rs/main/assets/figures/loss-gap.png) An ideal forecast uses the actual conditional probabilities. Fitted forecasts can have extra logarithmic loss. Worse prediction after adding an input is possible even when the ideal gain is positive. [Original figure](../audit/research/embodied-sensor-utility/figures/loss-gap.svg) · [Read the study](../audit/research/embodied-sensor-utility/EXPOSITION.md)

## Where an alarm changes

![A false alarm costs four units. A miss costs one. Sound the alarm above probability 4/5. Only one interval lies above this threshold in the second population, despite equal joint information.](../assets/figures/contextual-cost.png)

[![Zoom in](../assets/zoom.svg)](https://raw.githubusercontent.com/sepahead/pid-rs/main/assets/figures/contextual-cost.png) A false alarm costs four units. A miss costs one. Sound the alarm above probability 4/5. Only one interval lies above this threshold in the second population, despite equal joint information. [Original figure](../audit/research/symmetric-response/figures/contextual-cost.svg) · [Read the study](../audit/research/symmetric-response/README.md)

## Would the second reading pay for itself?

![Across 64 cases the two readings save six units in population A and zero in B. They have the same average information in both populations. A price of four units leads to different purchases.](../assets/figures/equal-information.png)

[![Zoom in](../assets/zoom.svg)](https://raw.githubusercontent.com/sepahead/pid-rs/main/assets/figures/equal-information.png) Across 64 cases the two readings save six units in population A and zero in B. They have the same average information in both populations. A price of four units leads to different purchases. [Original figure](../audit/research/symmetric-response/figures/equal-information.svg) · [Read the study](../audit/research/symmetric-response/README.md)

## What depends on the definition?

![For fair binary inputs and response with the stated symmetry, the comparison based on optimizing the joint law gives the smaller single-input information. Shared exclusions can give a larger value. With equal error costs the pair ties the better single input.](../assets/figures/symmetric-response.png)

[![Zoom in](../assets/zoom.svg)](https://raw.githubusercontent.com/sepahead/pid-rs/main/assets/figures/symmetric-response.png) For fair binary inputs and response with the stated symmetry, the comparison based on optimizing the joint law gives the smaller single-input information. Shared exclusions can give a larger value. With equal error costs the pair ties the better single input. [Original figure](../audit/research/symmetric-response/figures/symmetric-response.svg) · [Read the study](../audit/research/symmetric-response/README.md)

[All figures](figures.md) · [Results and definitions](../MATHEMATICAL_RESULTS_GUIDE_CURRENT.md)
