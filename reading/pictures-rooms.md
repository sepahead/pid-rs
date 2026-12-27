[All figures](figures.md) · [Results and definitions](../MATHEMATICAL_RESULTS_GUIDE_CURRENT.md)

# What did the office and room sensors record?

These are different recordings. A bin is a set of readings given one label. Logarithmic loss is the negative natural logarithm of the probability a forecast assigns to the actual answer. Lower loss is better.

An **input** is a reading. The **target** is the quantity to predict. Partial information decomposition (PID) separates information into contributions from groups of inputs. Here **MGW** names the categorical shared exclusions of [Makkeh, Gutknecht and Wibral](https://arxiv.org/abs/2002.03356v5). Match every input in at least one group. Count each matching case once. A **nat** uses natural logarithms. A **bit** as an information unit uses logarithms to base two. A **signed atom** is an individual contribution that may be negative. For an example see [one calculation in four cases](start.md).

## Which office recording is for training?

![Fit the bins on the middle recording of 8,143 rows. Apply the same bins to the earlier and later recordings. Times in one recording are repeated measurements.](../assets/figures/recording-roles.png)

[![Zoom in](../assets/zoom.svg)](https://raw.githubusercontent.com/sepahead/pid-rs/main/assets/figures/recording-roles.png) Fit the bins on the middle recording of 8,143 rows. Apply the same bins to the earlier and later recordings. Times in one recording are repeated measurements. [Original figure](../audit/formal/latex/figures/real-occupancy-sensors/recording-roles.svg) · [Read the study](../audit/evidence/real-occupancy-sensors-example-2026-09-08.md)

## How one pair of readings selects training rows

![With both light and carbon dioxide known, select each training row matching either bin once. Add one count for each occupancy class before dividing. This forecast still needs both readings.](../assets/figures/or-event-pooling.png)

[![Zoom in](../assets/zoom.svg)](https://raw.githubusercontent.com/sepahead/pid-rs/main/assets/figures/or-event-pooling.png) With both light and carbon dioxide known, select each training row matching either bin once. Add one count for each occupancy class before dividing. This forecast still needs both readings. [Original figure](../audit/formal/latex/figures/real-occupancy-sensors/or-event-pooling.svg) · [Read the study](../audit/evidence/real-occupancy-sensors-example-2026-09-08.md)

## A small difference can hide two large terms

![On the later office recording, a negative contribution unique to carbon dioxide and a positive joint contribution almost cancel. About 0.00156 nats remain after light is known.](../assets/figures/signed-cancellation.png)

[![Zoom in](../assets/zoom.svg)](https://raw.githubusercontent.com/sepahead/pid-rs/main/assets/figures/signed-cancellation.png) On the later office recording, a negative contribution unique to carbon dioxide and a positive joint contribution almost cancel. About 0.00156 nats remain after light is known. [Original figure](../audit/formal/latex/figures/real-occupancy-sensors/signed-cancellation.svg) · [Read the study](../PID_SENSOR_PLACEMENT_AND_GALADRIEL_GUIDE.md)

## What changes on the later room dates?

![Four occupant counts are possible. With light and motion, the fitted rule gets 5,738 of the same 5,888 cases correct. With light alone it gets 5,594. These readings were taken at the time of the target.](../assets/figures/measured-light-and-motion.png)

[![Zoom in](../assets/zoom.svg)](https://raw.githubusercontent.com/sepahead/pid-rs/main/assets/figures/measured-light-and-motion.png) Four occupant counts are possible. With light and motion, the fitted rule gets 5,738 of the same 5,888 cases correct. With light alone it gets 5,594. These readings were taken at the time of the target. [Original figure](../audit/research/recorded-light-and-motion/figures/measured-light-and-motion.svg) · [Read the study](../audit/research/recorded-light-and-motion/README.md)

## What if both motion inputs are removed?

![Replace both motion bits by zero. Some signed contributions must decrease, even with the remaining input unspecified. The right panel separates attainable totals from an upper bound.](../assets/figures/motion-groups.png)

[![Zoom in](../assets/zoom.svg)](https://raw.githubusercontent.com/sepahead/pid-rs/main/assets/figures/motion-groups.png) Replace both motion bits by zero. Some signed contributions must decrease, even with the remaining input unspecified. The right panel separates attainable totals from an upper bound. [Original figure](../audit/research/signed-motion-marginal-envelopes/figures/motion-groups.svg) · [Read the study](../audit/research/signed-motion-marginal-envelopes/README.md)

## Why joint recovery is insufficient

![In the three-input office table the light bit stays fixed. The diagram shows only inputs two and three. The new second bit copies temperature. The two observed pairs remain distinguishable but the second bit is no longer constant.](../assets/figures/office-recoding.png)

[![Zoom in](../assets/zoom.svg)](https://raw.githubusercontent.com/sepahead/pid-rs/main/assets/figures/office-recoding.png) In the three-input office table the light bit stays fixed. The diagram shows only inputs two and three. The new second bit copies temperature. The two observed pairs remain distinguishable but the second bit is no longer constant. [Original figure](../audit/research/source-coupling-compression/figures/office-recoding.svg) · [Read the study](../audit/research/source-coupling-compression/EXPOSITION.md)

## An information change with no joint loss

![In the office comparison all observed pairs are recoverable. The sum of the absolute changes to the signed contributions still reaches about 0.582 nats. The room comparison uses different records.](../assets/figures/allocation-comparison.png)

[![Zoom in](../assets/zoom.svg)](https://raw.githubusercontent.com/sepahead/pid-rs/main/assets/figures/allocation-comparison.png) In the office comparison all observed pairs are recoverable. The sum of the absolute changes to the signed contributions still reaches about 0.582 nats. The room comparison uses different records. [Original figure](../audit/research/source-coupling-compression/figures/allocation-comparison.svg) · [Read the study](../audit/research/source-coupling-compression/EXPOSITION.md)

## Does a fitted predictor benefit?

![Compare logarithmic losses on the same test rows within each recording. Lower means that more probability was assigned to recorded outcomes on a geometric-mean basis. Fitting again and reusing a fixed predictor give different answers.](../assets/figures/prediction-comparison-v2.png)

[![Zoom in](../assets/zoom.svg)](https://raw.githubusercontent.com/sepahead/pid-rs/main/assets/figures/prediction-comparison-v2.png) Compare logarithmic losses on the same test rows within each recording. Lower means that more probability was assigned to recorded outcomes on a geometric-mean basis. Fitting again and reusing a fixed predictor give different answers. [Original figure](../audit/research/source-coupling-compression/figures/prediction-comparison-v2.svg) · [Read the study](../audit/research/source-coupling-compression/EXPOSITION.md)

## How precisely have we found the contribution?

![A calculation may settle the sign of a mean while its possible values still span a wide interval. The columns count different tasks. One compares 104 nonzero signed averages. The other compares 184 positive component means.](../assets/figures/component-precision.png)

[![Zoom in](../assets/zoom.svg)](https://raw.githubusercontent.com/sepahead/pid-rs/main/assets/figures/component-precision.png) A calculation may settle the sign of a mean while its possible values still span a wide interval. The columns count different tasks. One compares 104 nonzero signed averages. The other compares 184 positive component means. [Original figure](../audit/research/component-bounds/figures/component-precision.svg) · [Read the study](../audit/research/component-bounds/README.md)

[All figures](figures.md) · [Results and definitions](../MATHEMATICAL_RESULTS_GUIDE_CURRENT.md)
