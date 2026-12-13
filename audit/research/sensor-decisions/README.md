# Can another reading make a decision safer?

Sepehr Mahmoudian · 13 December 2026

## Which number should the controller keep?

Consider a gripper that can store only one number per observation. Both
touch and motor current are available when it creates that number.
Contact is measured separately. Should the gripper use the number as
a probability, store a table of actions or simply compare it with a
threshold? The same sensor can rank first or second depending on this
choice.

The [published definition](https://arxiv.org/abs/2002.03356v5) uses cases
matching either reading, counting a double match once. The project
constructed two populations, P and Q, each with 102 equally likely cases.
There are 45 contacts in each. For every input pair the pool has 68
cases. Its contact count gives the report. Divide by 68 for the forecast.
With a probability of at least one half as the rule for reporting contact,
both systems make 44 errors. P misses 19 contacts and Q misses 36.

| Question and units | P | Q |
|---|---:|---:|
| Mean log loss saved against the overall frequency, nats per case | −0.000650 | +0.000680 |
| Mutual information of the retained number with contact, nats per case | 0.171332 | 0.166253 |
| Minimum cost with both readings available | 56 | 56 |
| Minimum cost with a separate action for each report | 72 | 78 |
| Minimum cost with one increasing threshold | 89 | 85 |
| Cost if the pooled probability is used directly at two fifths | 120 | 131 |
| Cost of always reporting contact | 114 | 114 |

The costs use three units per miss and two per false alarm. Correct
decisions cost zero. Each total covers all 102 cases. For the probability
rule compare twice the probability of no contact with three times the
probability of contact. The first is smaller or equal from two fifths
upwards. Both direct uses lose to always reporting contact.

**Why P can do better.** For report 35 in P only one of 17 cases has
contact. For report 19 the rate is eight of 17. A lookup can act on 19
and stay silent at 35. An increasing threshold cannot. Converting
reports 19 and 28 to 28, 34 to 43, 35 to 26 and 36 to 27 reproduces
every report and target count in Q. Thus P can imitate every decision
based only on Q's report. The conversion changes the order. The
[proof and range of costs](../../../MATHEMATICAL_RESULTS_GUIDE_CURRENT.md#a-worse-forecast-can-retain-more-information)
show exactly when the two comparisons disagree.

**What corroborates this result?** The [joint count check](decoding.py)
expands all cases. It rejects a conversion that preserves report
frequencies but associates them with the wrong targets. The
[compiled comparison](compiled.py) uses the stable Rust implementation
to check the signed values and the information retained. The mathematical
tools come from [Blackwell's order](https://arxiv.org/abs/1701.07602)
and [Bröcker's analysis of forecast scores](https://arxiv.org/abs/0806.0813).
The project adds this exact comparison on the pooled reports. In a
[separate office study](../../evidence/occupancy-fixed-predictor-loss-decomposition-2026-09-10.md)
the additional information in carbon dioxide could not offset extra
error in a fitted forecast on the later recording. That data set does
not test the gripper or its report conversion.

**Use in a device.** For a programmable controller, keep the target counts
at each distinct report and check them on new episodes. For a comparator
that can only switch above a threshold, test the ordered cuts. If both
readings can be retained, include their joint forecast as a baseline.
Changing resolution can split equal reports. Repeat the test at the
precision of the actual device. The [review](REVIEW.md#decision-rules-on-13-december)
gives the limitations. No experiment on a physical gripper is claimed.

## Which third sensor can resolve an error?

A device has two sensors that copy the binary state of a contact.
What should the third sensor measure? Consider another copy or an
independent fair bit. Assume that both contact states are possible.
Any one field can report a wrong value. The receiver cannot see which
field changed. Each row of the chart gives the contact states that can
produce each of the eight reports. Each sensor has two possible readings.

![Two copies leave four ambiguous reports. With three, the majority always identifies the contact state.](reports.svg)

Every pair of intact readings determines the answer in both designs.
Only the third copy permits recovery after any one unknown replacement.
For example, both 000 and 110 can give 010 when the third bit varies
freely. With three copies the only explanation is a true zero. This
conclusion needs a complete list of possible inputs and fault paths.
A common failure of several copies would change the problem.

The [worked comparisons and proofs](../../../MATHEMATICAL_RESULTS_GUIDE_CURRENT.md#when-optimal-prediction-cannot-rank-two-pooling-rules)
and [printed guide, pages 42–51](../../../output/pdf/mathematical-results-guide-current.pdf)
answer three separate questions.

| Question | Calculation | What remains unknown |
|---|---|---|
| Does pooling matches reduce logarithmic loss? | Compare two exact products with one. Their signs relative to one differ despite equal optimal risks and equal subset entropies. | Performance of a learned system on future data |
| Can a changed field hide the target? | Check whether two surviving groups can agree on their intersection at different targets. | Which field changed, why it changed and how often |
| Can rounding reverse the claimed sign? | Use the exact product and [check the typed report](../../formal/sxpid3-count-intervals/README.md). | The full file reader for reports and the production implementation |

## Repeat the comparisons

Use Python 3.11 or later at the repository root. The first two checks need
only the standard library. The third uses NumPy and the installed Rust
extension. Build the stable extension with the locked dependencies before
that comparison. Run each check again with `-O` after `python3`.

```sh
study=audit/research/sensor-decisions
python3 -I -S -B "$study/check.py"
python3 -I -S -B "$study/recordings.py"
python3 -I -B "$study/compiled.py"
```

[check.py](check.py) uses fractions for the products and tests the displayed
bounds before taking any floating-point logarithm. It enumerates report
sets for every nonempty family of incomparable nonempty groups on one
through four binary sensors. [recordings.py](recordings.py) reads
[recorded loss summaries](../fault-tolerant-shared-exclusions/results/experiment-v3.json).
[compiled.py](compiled.py) compares the four worked distributions with the
stable categorical Rust functions. [search.py](search.py) is the original
exploratory search. It ranks restricted integer examples in floating point.
It cannot prove minimality. The [review](REVIEW.md) gives alternatives,
assumptions, negative results and sources.

Cite Sepehr Mahmoudian (2026), *Can another reading make a decision safer?*,
with the exact revision and [software citation](../../../CITATION.cff).

## Can 30,000 observations settle the sign?

Suppose a recording has two binary inputs and a binary response.
Can we conclude that the population synergy is positive? This is a
worked calculation with hypothetical counts. The sampling design
changes the answer that one sufficient bound gives.

**Published definition.** [Makkeh, Gutknecht and Wibral](https://arxiv.org/pdf/2002.03356v5)
define the categorical shared-exclusion measure. The signed value of
a match is the natural logarithm of the probability of the observed
response given that match, divided inside the logarithm by its
unconditional probability. A nat is the unit for this logarithm.
Use the match on either input to compute redundancy.

**Observed table.** Read the first two bits as the ordered inputs and
the third as the response. Suppose each of 000, 011, 101 and 110 occurs
7,500 times. The other four triples are absent. A match on either
input includes three of the four observed triples. Only one gives the
observed response. Its frequency rises from one third among matches to
one half if we instead use the entire table. The signed redundancy is
therefore $\ln[(1/3)/(1/2)]=\ln(2/3)$. Either input alone leaves both
responses equally likely. The pair determines the response on the table.
Synergy equals the information of the pair minus both individual
informations plus redundancy. The result is
$\ln 2-0-0+\ln(2/3)=\ln(4/3)$, about 0.287682 nats.
The counting argument is exact. The population may also generate the
four unobserved triples.

**What pid-rs contributes.** [Janson](https://doi.org/10.1002/rsa.20008)
gives the probability argument for dependent sums. The project applies
it to [cell frequencies](../../../DEPENDENCY_COLORED_SXPID_CONCENTRATION.md)
and bounds how the [averaged atoms change](../../../SUPPORT_CHANGE_TOLERANT_AVERAGED_SXPID_CONTINUITY.md)
even when some cells become empty. Equations 36–38 and the following
table in the latter source give the ingredients below.

Fix the number of rows $n=30000$, the coding and the groups before
data collection. Each row has the same unknown distribution. Use $g$
equal groups. Require mutual independence within each group. Dependence
between groups is allowed. The sum of the square roots of the group
sizes, squared, is $(g\sqrt{n/g})^2=gn$.
Total variation distance is half the sum of absolute cell errors.
Let $d$ be a candidate distance. There are $2^8-2=254$ nonempty proper
subsets of eight cells. Substituting $2d$ for the sum of absolute errors
in the frequency bound gives a tail bound of
$254\exp[-n^2(2d)^2/(2gn)]$. Set it equal to 0.05. Taking logs gives
$d=\sqrt{g\ln(254/0.05)/(2n)}$. At a fixed sample size this procedure
covers the true distribution with probability at least 0.95.

For synergy the four coefficients above have absolute value one.
The three single-group rules and one two-group rule contribute
$1+1+1+2=5$ groups, and the coefficients sum to zero. The radius
for the population synergy in nats is therefore

$$
b=d[2+\ln(16/d^2)]+(2\cdot5+0)d=d[12+\ln(16/d^2)].
$$

Here $16$ is the greatest product of two nonnegative integer sizes
with sum at most eight, attained at four and four. Subtract and add
$b$ to the observed synergy. The displayed intervals round outwards.

| Sampling design | Distance $d$ to six decimals | Radius $b$ in nats to six decimals | Interval in nats |
|---|---:|---:|---:|
| 30,000 independent trials | 0.011926 | 0.281809 | [0.0058, 0.5695] |
| 10,000 independent trials each stored three times | 0.020656 | 0.465414 | [−0.1778, 0.7531] |

In the second design put one copy of each trial in each group.
The same empirical sign now has an interval that includes zero.
This bound alone leaves the sign unresolved. More copies cannot
supply new independent trials. Neither interval allows stopping when
a sign first appears or choosing a coding after seeing the results.
For actual time bins, independent trials or such groups need evidence.
This example makes no claim that the bound is the smallest possible.

The [calculation](check.py) uses rational arithmetic for the event
probabilities and rounded logarithms for the displayed intervals.
It is an offline illustration of the two published project bounds.
No new estimator, public Rust interface or calibration experiment is involved.
