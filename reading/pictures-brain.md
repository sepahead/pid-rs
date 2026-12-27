[All figures](figures.md) · [Results and definitions](../MATHEMATICAL_RESULTS_GUIDE_CURRENT.md)

# Which neural observations helped?

The first three figures use a simulation. The others use recorded measurements. A positive gain here means a fall in the average logarithmic loss on the same cases. A trace is the series of measurements at one recorded location.

An **input** is a reading. The **target** is the quantity to predict. Partial information decomposition (PID) separates information into contributions from groups of inputs. Here **MGW** names the categorical shared exclusions of [Makkeh, Gutknecht and Wibral](https://arxiv.org/abs/2002.03356v5). Match every input in at least one group. Count each matching case once. A **nat** uses natural logarithms. A **bit** as an information unit uses logarithms to base two. A **signed atom** is an individual contribution that may be negative. For an example see [one calculation in four cases](start.md).

## Which stimulus settings led to spikes?

![A simulated neuron was evaluated at 651 input pairs. Give each setting equal weight. The extra bit says whether the basal input count exceeds the tuft input count. The bit can vary inside a box of settings.](../assets/figures/stimulus-settings.png)

[![Zoom in](../assets/zoom.svg)](https://raw.githubusercontent.com/sepahead/pid-rs/main/assets/figures/stimulus-settings.png) A simulated neuron was evaluated at 651 input pairs. Give each setting equal weight. The extra bit says whether the basal input count exceeds the tuft input count. The bit can vary inside a box of settings. [Original figure](../audit/research/dendritic-stimulus-resolution/figures/stimulus-settings.svg) · [Read the study](../audit/research/dendritic-stimulus-resolution/README.md)

## Where the extra bit contributes

![Compare two definitions at the same grouping of stimulus counts. The five individual contributions differ. Their sums agree. Both with and without the bit, the best three-class decision is correct at 486 of 651 settings.](../assets/figures/five-contributions.png)

[![Zoom in](../assets/zoom.svg)](https://raw.githubusercontent.com/sepahead/pid-rs/main/assets/figures/five-contributions.png) Compare two definitions at the same grouping of stimulus counts. The five individual contributions differ. Their sums agree. Both with and without the bit, the best three-class decision is correct at 486 of 651 settings. [Original figure](../audit/research/dendritic-stimulus-resolution/figures/five-contributions.svg) · [Read the study](../audit/research/dendritic-stimulus-resolution/README.md)

## Will a held-out input level be easier to predict?

![Leave out one level at a time. Compare logarithmic loss on the same settings. The added bit helps at one grouping width, hurts at another and ties at the finest width shown.](../assets/figures/prediction-gain.png)

[![Zoom in](../assets/zoom.svg)](https://raw.githubusercontent.com/sepahead/pid-rs/main/assets/figures/prediction-gain.png) Leave out one level at a time. Compare logarithmic loss on the same settings. The added bit helps at one grouping width, hurts at another and ties at the finest width shown. [Original figure](../audit/research/dendritic-stimulus-resolution/figures/prediction-gain.svg) · [Read the study](../audit/research/dendritic-stimulus-resolution/README.md)

## Do two brain readings beat both singles?

![For each person subtract the fitted pair’s loss from each single loss. Both differences must be positive. This occurred for one of five people with electrical and magnetic readings and none with the two image regions.](../assets/figures/face-forecast.png)

[![Zoom in](../assets/zoom.svg)](https://raw.githubusercontent.com/sepahead/pid-rs/main/assets/figures/face-forecast.png) For each person subtract the fitted pair’s loss from each single loss. Both differences must be positive. This occurred for one of five people with electrical and magnetic readings and none with the two image regions. [Original figure](../audit/research/recorded-imaging/figures/face-forecast.svg) · [Read the study](../audit/research/recorded-imaging/README.md)

## When does an earlier reading help?

![In one fish, using both bits lowered loss in 42 of 64 comparisons. Pooling matches to either bit did so in 18. Each column represents 64 consecutive traces. The comparisons share recordings.](../assets/figures/trace-forecast.png)

[![Zoom in](../assets/zoom.svg)](https://raw.githubusercontent.com/sepahead/pid-rs/main/assets/figures/trace-forecast.png) In one fish, using both bits lowered loss in 42 of 64 comparisons. Pooling matches to either bit did so in 18. Each column represents 64 consecutive traces. The comparisons share recordings. [Original figure](../audit/research/recorded-imaging/figures/trace-forecast.svg) · [Read the study](../audit/research/recorded-imaging/README.md)

## Can an extra decimal place hide an action?

![Inputs 01 and 10 should give different actions. Their probabilities both round to 0.5 at one decimal place. A lookup can separate the two whole-number codes. If the sole aim is one fixed action, it can be stored directly.](../assets/figures/stored-action.png)

[![Zoom in](../assets/zoom.svg)](https://raw.githubusercontent.com/sepahead/pid-rs/main/assets/figures/stored-action.png) Inputs 01 and 10 should give different actions. Their probabilities both round to 0.5 at one decimal place. A lookup can separate the two whole-number codes. If the sole aim is one fixed action, it can be stored directly. [Original figure](../audit/research/recorded-imaging/figures/stored-action.svg) · [Read the study](../audit/research/recorded-imaging/README.md)

## Can the contrast order be reversed?

![One brain scan at seven tesla gives 3,284,501 paired positions. Reversing four bands makes 1,857 errors. Two summaries give an upper limit of 4,532. An entropy calculation gives 2,064. Neither bound identifies the reversal.](../assets/figures/contrast-bands.png)

[![Zoom in](../assets/zoom.svg)](https://raw.githubusercontent.com/sepahead/pid-rs/main/assets/figures/contrast-bands.png) One brain scan at seven tesla gives 3,284,501 paired positions. Reversing four bands makes 1,857 errors. Two summaries give an upper limit of 4,532. An entropy calculation gives 2,064. Neither bound identifies the reversal. [Original figure](../audit/research/recorded-imaging/figures/contrast-bands.svg) · [Read the study](../audit/research/recorded-imaging/quantitative/README.md)

[All figures](figures.md) · [Results and definitions](../MATHEMATICAL_RESULTS_GUIDE_CURRENT.md)
