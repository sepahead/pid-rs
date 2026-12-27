[All figures](figures.md) · [Results and definitions](../MATHEMATICAL_RESULTS_GUIDE_CURRENT.md)

# What can a short sample tell us?

A prefix is the initial part of a sequence. A retained row passes the target test. Its rank counts retained rows through that step. A score in the last figure means the derivative of the logarithm of one row’s probability.

An **input** is a reading. The **target** is the quantity to predict. Partial information decomposition (PID) separates information into contributions from groups of inputs. Here **MGW** names the categorical shared exclusions of [Makkeh, Gutknecht and Wibral](https://arxiv.org/abs/2002.03356v5). Match every input in at least one group. Count each matching case once. A **nat** uses natural logarithms. A **bit** as an information unit uses logarithms to base two. A **signed atom** is an individual contribution that may be negative. For an example see [one calculation in four cases](start.md).

## Which rows are independent?

![Each row uses three successive independent inputs. Neighbouring rows share inputs. Taking every third row gives three groups, each independent within itself. The probability bound also uses the group sizes.](../assets/figures/width-three-color-chain.png)

[![Zoom in](../assets/zoom.svg)](https://raw.githubusercontent.com/sepahead/pid-rs/main/assets/figures/width-three-color-chain.png) Each row uses three successive independent inputs. Neighbouring rows share inputs. Taking every third row gives three groups, each independent within itself. The probability bound also uses the group sizes. [Original figure](../audit/formal/latex/figures/dependency-colored-sxpid/width-three-color-chain.svg) · [Read the study](../DEPENDENCY_COLORED_SXPID_CONCENTRATION.md)

## Which clock counts a retained row?

![The target first matches on raw step two. This gives it rank one among retained rows. The third step has rank two. The three signed increments sum to one third in this single example.](../assets/figures/retained-rank.png)

[![Zoom in](../assets/zoom.svg)](https://raw.githubusercontent.com/sepahead/pid-rs/main/assets/figures/retained-rank.png) The target first matches on raw step two. This gives it rank one among retained rows. The third step has rank two. The three signed increments sum to one third in this single example. [Original figure](../audit/formal/lean-prefix-mgw-mean/retained-rank.svg) · [Read the study](../audit/formal/lean-prefix-mgw-mean/EXPOSITION.current.md)

## Can a finite calculation suggest dependence?

![With independent fair input and target bits, one fresh comparison has mean signed value 1/4 while the full mutual information is zero. This is a calculation of bias.](../assets/figures/independence-horizon-one.png)

[![Zoom in](../assets/zoom.svg)](https://raw.githubusercontent.com/sepahead/pid-rs/main/assets/figures/independence-horizon-one.png) With independent fair input and target bits, one fresh comparison has mean signed value 1/4 while the full mutual information is zero. This is a calculation of bias. [Original figure](../audit/formal/lean-prefix-mgw-bias/figures/independence-horizon-one.svg) · [Read the study](../audit/formal/lean-prefix-mgw-bias/EXPOSITION.md)

## Why a set of matches need not be a partition

![For two independent fair bits each reference accepts three of four pairs. Different references select overlapping sets. The average inverse match probability is 4/3.](../assets/figures/overlapping-query-moment.png)

[![Zoom in](../assets/zoom.svg)](https://raw.githubusercontent.com/sepahead/pid-rs/main/assets/figures/overlapping-query-moment.png) For two independent fair bits each reference accepts three of four pairs. Different references select overlapping sets. The average inverse match probability is 4/3. [Original figure](../audit/formal/lean-prefix-mgw-bias/figures/overlapping-query-moment.svg) · [Read the study](../audit/formal/lean-prefix-mgw-bias/EXPOSITION.md)

## How to bound the omitted signed contribution

![The two omitted parts are nonnegative. Subtract them before bounding their difference. An expected error limit does not give a confidence interval for one observed sequence.](../assets/figures/signed-tail-envelope.png)

[![Zoom in](../assets/zoom.svg)](https://raw.githubusercontent.com/sepahead/pid-rs/main/assets/figures/signed-tail-envelope.png) The two omitted parts are nonnegative. Subtract them before bounding their difference. An expected error limit does not give a confidence interval for one observed sequence. [Original figure](../audit/formal/lean-prefix-mgw-bias/figures/signed-tail-envelope.svg) · [Read the study](../audit/formal/lean-prefix-mgw-bias/EXPOSITION.md)

## When the complete row returns

![The first example gives two misses followed by a hit with probability 0.096. The second shows why seeing the entire reference row makes both later contributions vanish, with no sampling assumption needed for this step.](../assets/figures/first-hit-and-prefix-return.png)

[![Zoom in](../assets/zoom.svg)](https://raw.githubusercontent.com/sepahead/pid-rs/main/assets/figures/first-hit-and-prefix-return.png) The first example gives two misses followed by a hit with probability 0.096. The second shows why seeing the entire reference row makes both later contributions vanish, with no sampling assumption needed for this step. [Original figure](../audit/formal/lean-stopped-prefix-probability/figures/first-hit-and-prefix-return.svg) · [Read the study](../audit/formal/lean-stopped-prefix-probability/EXPOSITION.md)

## What must change when differentiating a mean?

![The probability law supplies both the reference and the comparison rows. The derivative includes the score of every draw, including the reference. A separate bound compares the finite calculation with the limiting derivative.](../assets/figures/prefix-score-experiment.png)

[![Zoom in](../assets/zoom.svg)](https://raw.githubusercontent.com/sepahead/pid-rs/main/assets/figures/prefix-score-experiment.png) The probability law supplies both the reference and the comparison rows. The derivative includes the score of every draw, including the reference. A separate bound compares the finite calculation with the limiting derivative. [Original figure](../audit/research/finite-prefix-mgw-gradient/figures/prefix-score-experiment.svg) · [Read the study](../audit/research/finite-prefix-mgw-gradient/EXPOSITION.md)

[All figures](figures.md) · [Results and definitions](../MATHEMATICAL_RESULTS_GUIDE_CURRENT.md)
