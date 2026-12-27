[All figures](figures.md) · [Results and definitions](../MATHEMATICAL_RESULTS_GUIDE_CURRENT.md)

# Which errors can an exact calculation rule out?

A byte is an integer from 0 to 255. Files record symbols by their byte values. An interval bounds a number from below and above. Follow decoding and arithmetic separately.

An **input** is a reading. The **target** is the quantity to predict. Partial information decomposition (PID) separates information into contributions from groups of inputs. Here **MGW** names the categorical shared exclusions of [Makkeh, Gutknecht and Wibral](https://arxiv.org/abs/2002.03356v5). Match every input in at least one group. Count each matching case once. A **nat** uses natural logarithms. A **bit** as an information unit uses logarithms to base two. A **signed atom** is an individual contribution that may be negative. For an example see [one calculation in four cases](start.md).

## How many labels exist?

![A possible code, a code that the fitted program can produce and a code seen in the data answer three different questions. None alone identifies the values that have positive population probability.](../assets/figures/quantizer-cardinality.png)

[![Zoom in](../assets/zoom.svg)](https://raw.githubusercontent.com/sepahead/pid-rs/main/assets/figures/quantizer-cardinality.png) A possible code, a code that the fitted program can produce and a code seen in the data answer three different questions. None alone identifies the values that have positive population probability. [Original figure](../audit/formal/latex/figures/numerical-assurance/quantizer-cardinality.svg) · [Read the study](../NUMERICAL_ASSURANCE.md)

## When is an exact sum exact?

![For a fixed list of finite stored floating-point numbers the accumulator can add exactly before rounding once. Errors already present in those stored numbers remain.](../assets/figures/represented-sum-boundary.png)

[![Zoom in](../assets/zoom.svg)](https://raw.githubusercontent.com/sepahead/pid-rs/main/assets/figures/represented-sum-boundary.png) For a fixed list of finite stored floating-point numbers the accumulator can add exactly before rounding once. Errors already present in those stored numbers remain. [Original figure](../audit/formal/latex/figures/numerical-assurance/represented-sum-boundary.svg) · [Read the study](../NUMERICAL_ASSURANCE.md)

## Where does one word end?

![The byte with value 34 is a quotation mark. The byte with value 44 is a comma. The comma is allowed after a closing quote. It cannot replace that quote.](../assets/figures/quoted-token-boundaries.png)

[![Zoom in](../assets/zoom.svg)](https://raw.githubusercontent.com/sepahead/pid-rs/main/assets/figures/quoted-token-boundaries.png) The byte with value 34 is a quotation mark. The byte with value 44 is a comma. The comma is allowed after a closing quote. It cannot replace that quote. [Original figure](../audit/research/categorical-state-token/figures/quoted-token-boundaries.svg) · [Read the study](../audit/research/categorical-state-token/README.md)

## Which bytes belong to one state?

![The closing bracket ends the state after nine bytes. The next two bytes remain unread. The line plot gives the smallest and largest byte counts for a state with a specified number of words.](../assets/figures/state-array-bytes.png)

[![Zoom in](../assets/zoom.svg)](https://raw.githubusercontent.com/sepahead/pid-rs/main/assets/figures/state-array-bytes.png) The closing bracket ends the state after nine bytes. The next two bytes remain unread. The line plot gives the smallest and largest byte counts for a state with a specified number of words. [Original figure](../audit/research/categorical-state-arrays/figures/state-array-bytes.svg) · [Read the study](../audit/research/categorical-state-arrays/README.md)

## The same probability can have different encodings

![A single observed combination has empirical probability one whether it occurs once or nine times. Both smallest files take 239 bytes in the specified format. Their count bytes differ.](../assets/figures/count-input-boundaries.png)

[![Zoom in](../assets/zoom.svg)](https://raw.githubusercontent.com/sepahead/pid-rs/main/assets/figures/count-input-boundaries.png) A single observed combination has empirical probability one whether it occurs once or nine times. Both smallest files take 239 bytes in the specified format. Their count bytes differ. [Original figure](../audit/research/categorical-whole-count-input/figures/count-input-boundaries.svg) · [Read the study](../audit/research/categorical-whole-count-input/README.md)

## How much rounding is safe?

![Round down for a lower limit and up for an upper limit. A wide interval can contain the true answer yet extend beyond the interval produced by a second correct calculation.](../assets/figures/intervals.png)

[![Zoom in](../assets/zoom.svg)](https://raw.githubusercontent.com/sepahead/pid-rs/main/assets/figures/intervals.png) Round down for a lower limit and up for an upper limit. A wide interval can contain the true answer yet extend beyond the interval produced by a second correct calculation. [Original figure](../audit/research/signed-log-certificate-enclosure/figures/intervals.svg) · [Read the study](../audit/research/signed-log-certificate-enclosure/EXPOSITION.md)

## Why one more term matters

![For the same logarithm error, one additional series term reduces the interval width from 1/324 to 1/4,860 before rounding. Both intervals include the error.](../assets/figures/remainder-bounds.png)

[![Zoom in](../assets/zoom.svg)](https://raw.githubusercontent.com/sepahead/pid-rs/main/assets/figures/remainder-bounds.png) For the same logarithm error, one additional series term reduces the interval width from 1/324 to 1/4,860 before rounding. Both intervals include the error. [Original figure](../audit/research/signed-log-certificate-enclosure/figures/remainder-bounds.svg) · [Read the study](../audit/research/signed-log-certificate-enclosure/EXPOSITION.md)

[All figures](figures.md) · [Results and definitions](../MATHEMATICAL_RESULTS_GUIDE_CURRENT.md)
