# Earlier links and corrections

Sepehr Mahmoudian · Revised 29 December 2026

**[Open the current Mathematical results guide](MATHEMATICAL_RESULTS_GUIDE_CURRENT.md)** · **[Same text in print](output/pdf/mathematical-results-guide-current.pdf)**

Earlier reports and bookmarks point here. The section titles below preserve
those links. Use the current guide for the statements, examples and checks.
The [foundations](MATHEMATICAL_FOUNDATIONS_2026_11.md) give the definitions
and longer arguments for the first studies.

## 1. Reading conventions and semantic firewall

The earlier heading describes a precaution. A result about one mathematical
definition carries over to another only if an argument justifies that step.
[Compare the methods](reading/methods.md). For example, changing a name and
combining two distinct labels can have different consequences. [Check both
operations on a robot record](reading/robot.md).

![A merge loses a distinction. A split allows recovery in one direction. A change of names alone loses none of the four cases.](assets/figures/renaming.png)

[![Zoom in](assets/zoom.svg)](https://raw.githubusercontent.com/sepahead/pid-rs/main/assets/figures/renaming.png) A merge loses a distinction. A split allows recovery in one direction. A change of names alone loses none of the four cases. [Original figure](audit/research/partition-agreement/figures/renaming.svg)

### Lattice positions versus audit coordinates

A position is a rule for matching inputs. The order tells us which rules
imply others. The report stores six numbers per rule. It gives a cumulative
value and an individual contribution. For each it stores the informative
part, the misinformative part and their difference. Three inputs give
18 rules and 108 numbers. With four inputs start with 168 monotone
true or false functions. Remove the two constants to get 166 rules.

![Three inputs have 18 rules and six reported quantities per rule. Four inputs have 168 monotone rules before removing the two constant answers.](assets/figures/audit-coordinate-crosswalk.png)

[![Zoom in](assets/zoom.svg)](https://raw.githubusercontent.com/sepahead/pid-rs/main/assets/figures/audit-coordinate-crosswalk.png) Three inputs have 18 rules and six reported quantities per rule. Four inputs have 168 monotone rules before removing the two constant answers. [Original figure](audit/formal/latex/figures/sxpid3-source-marginal-and-bounded-audit/audit-coordinate-crosswalk.svg)

The [counting argument](MATHEMATICAL_FOUNDATIONS_2026_11.md#lattice-positions-versus-audit-coordinates) and [full example](reading/counts.md) explain why 108 is a report length and 166 is a number of rules. The [formal check](audit/formal/sxpid3-count-intervals/README.md) begins with count bytes and 108 mathematical items. A file containing those items still needs a correct reader. [What can fail](reading/precision.md)

## 2. Result map

- [Browse the mathematical questions](MATHEMATICAL_RESULTS_GUIDE_CURRENT.md) or [start with the room example](reading/room.md).
- [Find a proof and its scope](reading/scope.md) or [check the application comparisons](audit/research/result-map/APPLICATIONS.md).
- [Find an individual report](READING_INDEX.md) or [repeat a calculation](reading/reproduction.md).

### A proved population-level transfer, and why it stops there

A ball is a neighbourhood of a point with a specified radius. For two continuous sources, compare the probabilities of falling in either source ball with and without a target restriction. A shared point belongs to the union once. To replace the union by a sum at leading order, the argument must control both overlaps.

A bound on the joint density of the three variables near the tested triple only controls the overlap near that target. The unrestricted source overlap integrates over **all** target values. In the [worked counterexample](MATHEMATICAL_FOUNDATIONS_2026_11.md#a-proved-population-level-transfer-and-why-it-stops-there), the full density is bounded near the tested triple and diverges elsewhere. The source overlap can have the same order as one source ball. The resulting limit is different. This corrects the ambiguous scope in the earlier text. It gives no accuracy guarantee for a fitted estimator.

## Which edition should I cite?

- For current calculations cite the [revised foundations](output/pdf/mathematical-foundations-reader.pdf) and [current results](output/pdf/mathematical-results-guide-current.pdf). Include the exact repository revision. Cite the defining authors of each method. [Software citation](CITATION.cff)
- For the earlier wording see the [September print](output/pdf/mathematical-results-guide.pdf), [September input](MATHEMATICAL_RESULTS_GUIDE_2026_09.md.in) and [November input](MATHEMATICAL_FOUNDATIONS_2026_11.md.in). These earlier versions do not include the corrections above or the later checks of the 108 values.
