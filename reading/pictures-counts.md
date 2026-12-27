[All figures](figures.md) · [Results and definitions](../MATHEMATICAL_RESULTS_GUIDE_CURRENT.md)

# How do counts give individual contributions?

A cumulative value includes all weaker contributions. An atom is the remainder after removing them once each. Keep the signs. An exact sign for the observed table alone gives no error probability for a population.

An **input** is a reading. The **target** is the quantity to predict. Partial information decomposition (PID) separates information into contributions from groups of inputs. Here **MGW** names the categorical shared exclusions of [Makkeh, Gutknecht and Wibral](https://arxiv.org/abs/2002.03356v5). Match every input in at least one group. Count each matching case once. A **nat** uses natural logarithms. A **bit** as an information unit uses logarithms to base two. A **signed atom** is an individual contribution that may be negative. For an example see [one calculation in four cases](start.md).

## Why 168, 166 and 108 differ

![Four inputs give 168 yes or no rules that cannot reject an added match. Removing the two constant answers leaves 166. Three inputs give 18 such nonconstant rules and six reported quantities per rule.](../assets/figures/count-rules.png)

[![Zoom in](../assets/zoom.svg)](https://raw.githubusercontent.com/sepahead/pid-rs/main/assets/figures/count-rules.png) Four inputs give 168 yes or no rules that cannot reject an added match. Removing the two constant answers leaves 166. Three inputs give 18 such nonconstant rules and six reported quantities per rule. [Original figure](../audit/research/categorical-decoded-inversion/figures/count-rules.svg) · [Read the study](../audit/research/categorical-decoded-inversion/README.md)

## What the 108 entries contain

![For each of 18 rules, report the cumulative value and its individual contribution. Each has two nonnegative parts and their signed difference. These 108 entries cannot vary independently.](../assets/figures/audit-coordinate-crosswalk.png)

[![Zoom in](../assets/zoom.svg)](https://raw.githubusercontent.com/sepahead/pid-rs/main/assets/figures/audit-coordinate-crosswalk.png) For each of 18 rules, report the cumulative value and its individual contribution. Each has two nonnegative parts and their signed difference. These 108 entries cannot vary independently. [Original figure](../audit/formal/latex/figures/sxpid3-source-marginal-and-bounded-audit/audit-coordinate-crosswalk.svg) · [Read the study](../SXPID3_SOURCE_MARGINAL_AND_BOUNDED_AUDIT.md)

## A total can change while its atom stays zero

![In each file there are three observations. At the rule requiring inputs 1 and 2, the signed total changes from zero to about 0.6365 nats. The contribution left after subtracting weaker rules is zero in both files.](../assets/figures/count-products.png)

[![Zoom in](../assets/zoom.svg)](https://raw.githubusercontent.com/sepahead/pid-rs/main/assets/figures/count-products.png) In each file there are three observations. At the rule requiring inputs 1 and 2, the signed total changes from zero to about 0.6365 nats. The contribution left after subtracting weaker rules is zero in both files. [Original figure](../audit/research/categorical-decoded-inversion/figures/count-products.svg) · [Read the study](../audit/research/categorical-decoded-inversion/README.md)

## Where the common total occurs

![Five rules select the same observed cases. The contribution of input 2 alone accounts for the shared total. After removing it, each of the other four rules contributes zero.](../assets/figures/middle-source.png)

[![Zoom in](../assets/zoom.svg)](https://raw.githubusercontent.com/sepahead/pid-rs/main/assets/figures/middle-source.png) Five rules select the same observed cases. The contribution of input 2 alone accounts for the shared total. After removing it, each of the other four rules contributes zero. [Original figure](../audit/research/categorical-decoded-inversion/figures/middle-source.svg) · [Read the study](../audit/research/categorical-decoded-inversion/README.md)

## What a negative atom means

![Count a match to input 2 or 3 once per observation. The informative and misinformative products are 9/4 and 4. Their ratio 9/16 is below one. Its natural logarithm divided by three is about −0.19179 nats.](../assets/figures/negative-atom.png)

[![Zoom in](../assets/zoom.svg)](https://raw.githubusercontent.com/sepahead/pid-rs/main/assets/figures/negative-atom.png) Count a match to input 2 or 3 once per observation. The informative and misinformative products are 9/4 and 4. Their ratio 9/16 is below one. Its natural logarithm divided by three is about −0.19179 nats. [Original figure](../audit/research/categorical-decoded-product-checks/figures/negative-atom.svg) · [Read the study](../audit/research/categorical-decoded-product-checks/README.md)

## Why a tolerance cannot decide every sign

![One computed error at a true zero exceeds the magnitude of another table’s exact negative mean. Setting both small numbers to zero would erase a real effect in this arithmetic example.](../assets/figures/small-sign.png)

[![Zoom in](../assets/zoom.svg)](https://raw.githubusercontent.com/sepahead/pid-rs/main/assets/figures/small-sign.png) One computed error at a true zero exceeds the magnitude of another table’s exact negative mean. Setting both small numbers to zero would erase a real effect in this arithmetic example. [Original figure](../audit/research/categorical-decoded-inversion/figures/small-sign.svg) · [Read the study](../audit/research/categorical-decoded-inversion/README.md)

## What the entropies leave out

![Each table has four observations. The first input is the target and the middle input is constant. The same subset entropies allow two different sums of absolute contributions from the third input.](../assets/figures/copy-target-counts.png)

[![Zoom in](../assets/zoom.svg)](https://raw.githubusercontent.com/sepahead/pid-rs/main/assets/figures/copy-target-counts.png) Each table has four observations. The first input is the target and the middle input is constant. The same subset entropies allow two different sums of absolute contributions from the third input. [Original figure](../audit/research/categorical-third-source-budget-sharpness/figures/copy-target-counts.svg) · [Read the study](../audit/research/categorical-third-source-budget-sharpness/EXPOSITION.md)

## A lower limit when the third input varies

![For six observations, two occupied third labels and freely chosen other alphabets, the smallest strictly positive gap is the natural logarithm of 256/81 divided by six. Fixing another alphabet can change this minimum.](../assets/figures/positive-budget-gap.png)

[![Zoom in](../assets/zoom.svg)](https://raw.githubusercontent.com/sepahead/pid-rs/main/assets/figures/positive-budget-gap.png) For six observations, two occupied third labels and freely chosen other alphabets, the smallest strictly positive gap is the natural logarithm of 256/81 divided by six. Fixing another alphabet can change this minimum. [Original figure](../audit/research/categorical-third-source-budget-sharpness/figures/positive-budget-gap.svg) · [Read the study](../audit/research/categorical-third-source-budget-sharpness/EXPOSITION.md)

## Why extra labels affect a unique term

![Keep the target relationship fixed within each comparison. Vary how many values an independent label can take or how often they occur. The plotted mean contribution changes. The two vertical scales differ.](../assets/figures/label-gap.png)

[![Zoom in](../assets/zoom.svg)](https://raw.githubusercontent.com/sepahead/pid-rs/main/assets/figures/label-gap.png) Keep the target relationship fixed within each comparison. Vary how many values an independent label can take or how often they occur. The plotted mean contribution changes. The two vertical scales differ. [Original figure](../audit/research/independent-label-shared-exclusions/figures/label-gap.svg) · [Read the study](../audit/research/independent-label-shared-exclusions/README.md)

## What nested readings permit

![Group each three-bit reading by its first bit, then its first two bits, then the whole word. In this example only three of 18 positions can contribute. A product above one witnesses a failed map.](../assets/figures/partitions-and-margin.png)

[![Zoom in](../assets/zoom.svg)](https://raw.githubusercontent.com/sepahead/pid-rs/main/assets/figures/partitions-and-margin.png) Group each three-bit reading by its first bit, then its first two bits, then the whole word. In this example only three of 18 positions can contribute. A product above one witnesses a failed map. [Original figure](../audit/research/nested-categorical-sources/figures/partitions-and-margin.svg) · [Read the study](../audit/research/nested-categorical-sources/EXPOSITION.md)

[All figures](figures.md) · [Results and definitions](../MATHEMATICAL_RESULTS_GUIDE_CURRENT.md)
