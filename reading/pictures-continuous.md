[All figures](figures.md) · [Results and definitions](../MATHEMATICAL_RESULTS_GUIDE_CURRENT.md)

# When can a continuous approximation fail?

The first drawings concern small neighbourhoods and counted neighbours. The last five use a separate angular model with two cosine terms. Their amplitudes are the two multipliers. A moment is an average of a power. The approximation uses a finite number of these averages.

An **input** is a reading. The **target** is the quantity to predict. Partial information decomposition (PID) separates information into contributions from groups of inputs. Here **MGW** names the categorical shared exclusions of [Makkeh, Gutknecht and Wibral](https://arxiv.org/abs/2002.03356v5). Match every input in at least one group. Count each matching case once. A **nat** uses natural logarithms. A **bit** as an information unit uses logarithms to base two. A **signed atom** is an individual contribution that may be negative. For an example see [one calculation in four cases](start.md).

## When a continuous approximation can work

![Use the same radius for both source regions. The probability of their overlap must be negligible on the indicated scale, both with and without the target restriction, for this argument to discard those overlaps.](../assets/figures/common-radius-small-ball-bridge.png)

[![Zoom in](../assets/zoom.svg)](https://raw.githubusercontent.com/sepahead/pid-rs/main/assets/figures/common-radius-small-ball-bridge.png) Use the same radius for both source regions. The probability of their overlap must be negligible on the indicated scale, both with and without the target restriction, for this argument to discard those overlaps. [Original figure](../audit/formal/latex/figures/mathematical-results-guide/common-radius-small-ball-bridge.svg) · [Read the study](../MATHEMATICAL_FOUNDATIONS_2026_11.md)

## Which neighbour counts are possible?

![Five observations include the reference. At rank two the displayed strict counts are three and four. Points exactly on a boundary do not enter its strict count. That choice affects the local term.](../assets/figures/counts-and-distances.png)

[![Zoom in](../assets/zoom.svg)](https://raw.githubusercontent.com/sepahead/pid-rs/main/assets/figures/counts-and-distances.png) Five observations include the reference. At rank two the displayed strict counts are three and four. Points exactly on a boundary do not enter its strict count. That choice affects the local term. [Original figure](../audit/research/strict-neighbour-count-geometry/figures/counts-and-distances.svg) · [Read the study](../audit/research/strict-neighbour-count-geometry/README.md)

## Count the grid before testing it

![The larger diamond contains 2,244 integer amplitude pairs outside the origin. The smaller contains 1,860. The marked boundary omissions concerned the numerical grid.](../assets/figures/angular-grid-coverage.png)

[![Zoom in](../assets/zoom.svg)](https://raw.githubusercontent.com/sepahead/pid-rs/main/assets/figures/angular-grid-coverage.png) The larger diamond contains 2,244 integer amplitude pairs outside the origin. The smaller contains 1,860. The marked boundary omissions concerned the numerical grid. [Original figure](../audit/research/angular-quadrature-grid/figures/angular-grid-coverage.svg) · [Read the study](../audit/research/angular-quadrature-grid/EXPOSITION.md)

## What can four even moments guarantee?

![The radius is the sum of the two absolute amplitudes. Every direction passes through radius 583/2048, excluding zero. One direction fails by 1197/4096. This is a bound for one specified angular model.](../assets/figures/radius-bracket.png)

[![Zoom in](../assets/zoom.svg)](https://raw.githubusercontent.com/sepahead/pid-rs/main/assets/figures/radius-bracket.png) The radius is the sum of the two absolute amplitudes. Every direction passes through radius 583/2048, excluding zero. One direction fails by 1197/4096. This is a bound for one specified angular model. [Original figure](../audit/research/angular-four-moment-radius/figures/radius-bracket.svg) · [Read the study](../audit/research/angular-four-moment-radius/EXPOSITION.md)

## Can one direction be worst for both errors?

![At radius 0.30 the left panel divides each error by its own maximum. The scales differ. The right panel shows relative error when only the first harmonic varies.](../assets/figures/angular-truncation-directions.png)

[![Zoom in](../assets/zoom.svg)](https://raw.githubusercontent.com/sepahead/pid-rs/main/assets/figures/angular-truncation-directions.png) At radius 0.30 the left panel divides each error by its own maximum. The scales differ. The right panel shows relative error when only the first harmonic varies. [Original figure](../audit/research/angular-truncation-extremum/figures/angular-truncation-directions.svg) · [Read the study](../audit/research/angular-truncation-extremum/EXPOSITION.md)

## Where does the strict tolerance fail?

![Four even moments are retained. The relative error must be below one part in a million. Filled and open endpoints distinguish equality from strict inequality as the amplitude changes.](../assets/figures/angular-ray-thresholds.png)

[![Zoom in](../assets/zoom.svg)](https://raw.githubusercontent.com/sepahead/pid-rs/main/assets/figures/angular-ray-thresholds.png) Four even moments are retained. The relative error must be below one part in a million. Filled and open endpoints distinguish equality from strict inequality as the amplitude changes. [Original figure](../audit/research/angular-ray-monotonicity/figures/angular-ray-thresholds.svg) · [Read the study](../audit/research/angular-ray-monotonicity/EXPOSITION.md)

## What happens at the edge of the model?

![At radius 0.30 the two axes give different decisions. At unit radius on the specified first axis, 7,277 even moments fail and 7,278 pass. The small signed excesses measure distance from the tolerance.](../assets/figures/angular-boundary-decisions.png)

[![Zoom in](../assets/zoom.svg)](https://raw.githubusercontent.com/sepahead/pid-rs/main/assets/figures/angular-boundary-decisions.png) At radius 0.30 the two axes give different decisions. At unit radius on the specified first axis, 7,277 even moments fail and 7,278 pass. The small signed excesses measure distance from the tolerance. [Original figure](../audit/research/angular-unit-boundary/figures/angular-boundary-decisions.svg) · [Read the study](../audit/research/angular-unit-boundary/EXPOSITION.md)

[All figures](figures.md) · [Results and definitions](../MATHEMATICAL_RESULTS_GUIDE_CURRENT.md)
