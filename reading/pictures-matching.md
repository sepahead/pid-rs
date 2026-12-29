[All figures](figures.md) · [Results and definitions](../MATHEMATICAL_RESULTS_GUIDE_CURRENT.md)

# Which rows count as a match?

Match means equality to one fixed observation. Implication means that every case accepted by the first rule must also be accepted by the second. Test the same target value in each comparison.

An **input** is a reading. The **target** is the quantity to predict. Partial information decomposition (PID) separates information into contributions from groups of inputs. Here **MGW** names the categorical shared exclusions of [Makkeh, Gutknecht and Wibral](https://arxiv.org/abs/2002.03356v5). Match every input in at least one group. Count each matching case once. A **nat** uses natural logarithms. A **bit** as an information unit uses logarithms to base two. A **signed atom** is an individual contribution that may be negative. For an example see [one calculation in four cases](start.md).

## Can we use light or motion to decide if a room is occupied?

![On and quiet occurs in three of sixteen constructed cases. Two of these three include a person. Light on or no motion matches fourteen cases, five with a person. If a miss and a false alarm have the same cost, these two fractions give opposite decisions.](../assets/figures/room-match.png)

[![Zoom in](../assets/zoom.svg)](https://raw.githubusercontent.com/sepahead/pid-rs/main/assets/figures/room-match.png) On and quiet occurs in three of sixteen constructed cases. Two of these three include a person. Light on or no motion matches fourteen cases, five with a person. If a miss and a false alarm have the same cost, these two fractions give opposite decisions. [Original figure](../audit/research/result-map/figures/room-match.svg) · [Read the study](../audit/research/result-map/ROOM.md)

## Does one match imply another?

![A digit 1 means that an input equals its reference value. If both inputs match, at least one matches. Patterns 01 and 10 disprove the reverse implication.](../assets/figures/event-order.png)

[![Zoom in](../assets/zoom.svg)](https://raw.githubusercontent.com/sepahead/pid-rs/main/assets/figures/event-order.png) A digit 1 means that an input equals its reference value. If both inputs match, at least one matches. Patterns 01 and 10 disprove the reverse implication. [Original figure](../audit/formal/lean-sx-dnf-order/event-order.svg) · [Read the study](../audit/formal/lean-sx-dnf-order/EXPOSITION.md)

## When do two matches count once?

![There are 14 observations of three inputs and a target. Seven match both of the first two inputs. All 14 match at least one. Of the nine with the target value, only two match both inputs.](../assets/figures/counted-event-example.png)

[![Zoom in](../assets/zoom.svg)](https://raw.githubusercontent.com/sepahead/pid-rs/main/assets/figures/counted-event-example.png) There are 14 observations of three inputs and a target. Seven match both of the first two inputs. All 14 match at least one. Of the nine with the target value, only two match both inputs. [Original figure](../audit/research/categorical-counted-events/figures/counted-event-example.svg) · [Read the study](../audit/research/categorical-counted-events/README.md)

## Compare the same outcome first

![For target values 1, 2 and 3, matching both inputs gives counts 2, 1 and 1. Matching the first gives 3, 1 and 2. One rule implies the other on every row.](../assets/figures/count-order-chains.png)

[![Zoom in](../assets/zoom.svg)](https://raw.githubusercontent.com/sepahead/pid-rs/main/assets/figures/count-order-chains.png) For target values 1, 2 and 3, matching both inputs gives counts 2, 1 and 1. Matching the first gives 3, 1 and 2. One rule implies the other on every row. [Original figure](../audit/research/categorical-count-order/figures/count-order-chains.svg) · [Read the study](../audit/research/categorical-count-order/README.md)

## Why counts can hide a counterexample

![The first rule accepts fewer cases at each target value. Yet it accepts 011 and the second rule rejects it. A smaller total does not say which rows were counted.](../assets/figures/counts-and-implications.png)

[![Zoom in](../assets/zoom.svg)](https://raw.githubusercontent.com/sepahead/pid-rs/main/assets/figures/counts-and-implications.png) The first rule accepts fewer cases at each target value. Yet it accepts 011 and the second rule rejects it. A smaller total does not say which rows were counted. [Original figure](../audit/research/categorical-agreement-and-test-size/noisy-parity/figures/counts-and-implications.svg) · [Read the study](../audit/research/categorical-agreement-and-test-size/noisy-parity/README.md)

## What equality tests discard

![Inputs 100 and 200 both match the last two positions of 000. Only the first always gives target a. The reduced description combines a and b in equal numbers.](../assets/figures/query-agreement.png)

[![Zoom in](../assets/zoom.svg)](https://raw.githubusercontent.com/sepahead/pid-rs/main/assets/figures/query-agreement.png) Inputs 100 and 200 both match the last two positions of 000. Only the first always gives target a. The reduced description combines a and b in equal numbers. [Original figure](../audit/research/categorical-agreement-and-test-size/figures/query-agreement.svg) · [Read the study](../audit/research/categorical-agreement-and-test-size/README.md)

## What if target values are replaced?

![Replace each target independently from the specified distribution. At replacement probabilities 3/5, 3/4 and 1 the count test accepts 6, 24 and 60 false implications out of 195. The filled dot counts equality.](../assets/figures/replacement-thresholds.png)

[![Zoom in](../assets/zoom.svg)](https://raw.githubusercontent.com/sepahead/pid-rs/main/assets/figures/replacement-thresholds.png) Replace each target independently from the specified distribution. At replacement probabilities 3/5, 3/4 and 1 the count test accepts 6, 24 and 60 false implications out of 195. The filled dot counts equality. [Original figure](../audit/research/categorical-target-replacement/figures/replacement-thresholds.svg) · [Read the study](../audit/research/categorical-target-replacement/README.md)

## Independent variables can still mislead this test

![Each file has 256 observations. Within a file the three inputs and target are independent. Omitting any one of these files leaves 15 false implications among 324 comparisons.](../assets/figures/product-source-counts.png)

[![Zoom in](../assets/zoom.svg)](https://raw.githubusercontent.com/sepahead/pid-rs/main/assets/figures/product-source-counts.png) Each file has 256 observations. Within a file the three inputs and target are independent. Omitting any one of these files leaves 15 false implications among 324 comparisons. [Original figure](../audit/research/independent-categorical-order/figures/product-source-counts.svg) · [Read the study](../audit/research/independent-categorical-order/README.md)

## Keep all input counts fixed

![Two input values each have mass one half. Changing a constant target to a copy of the input changes the target-conditioned term. The term from the inputs alone stays fixed.](../assets/figures/source-cylinder-factorization.png)

[![Zoom in](../assets/zoom.svg)](https://raw.githubusercontent.com/sepahead/pid-rs/main/assets/figures/source-cylinder-factorization.png) Two input values each have mass one half. Changing a constant target to a copy of the input changes the target-conditioned term. The term from the inputs alone stays fixed. [Original figure](../audit/formal/latex/figures/sxpid3-source-marginal-and-bounded-audit/source-cylinder-factorization.svg) · [Read the study](../SXPID3_SOURCE_MARGINAL_AND_BOUNDED_AUDIT.md)

## Why a signed value need not increase

![A signed factor is a positive ratio whose logarithm gives a signed value. From matching either input, requiring X lowers the factor from 4/3 to 1. Requiring Y raises it to 2.](../assets/figures/signed-order.png)

[![Zoom in](../assets/zoom.svg)](https://raw.githubusercontent.com/sepahead/pid-rs/main/assets/figures/signed-order.png) A signed factor is a positive ratio whose logarithm gives a signed value. From matching either input, requiring X lowers the factor from 4/3 to 1. Requiring Y raises it to 2. [Original figure](../audit/research/three-source-supported-states/signed-order.svg) · [Read the study](../audit/research/three-source-supported-states/README.md)

## How far can synergy change?

![Move 49 of 200 counts from 000 to 010. The sum of the absolute changes in probability, divided by two, is 49/200. Compare three upper limits in nats. None is a measured change in synergy.](../assets/figures/support-bounds.png)

[![Zoom in](../assets/zoom.svg)](https://raw.githubusercontent.com/sepahead/pid-rs/main/assets/figures/support-bounds.png) Move 49 of 200 counts from 000 to 010. The sum of the absolute changes in probability, divided by two, is 49/200. Compare three upper limits in nats. None is a measured change in synergy. [Original figure](../audit/research/two-source-synergy-bound-example/support-bounds.svg) · [Read the study](../audit/research/two-source-synergy-bound-example/README.md)

[All figures](figures.md) · [Results and definitions](../MATHEMATICAL_RESULTS_GUIDE_CURRENT.md)
