# Can the right decision conceal an incorrect probability?

Sepehr Mahmoudian · January 2027. Cite the revision containing this
check and the [software](../../../CITATION.cff). The
[original room study](../recorded-light-and-motion/README.md)
uses records from Singh and Chaudhari, [Room Occupancy Estimation](https://doi.org/10.24432/C5P605).
The office experiment used another building, target and fitted rule.

## Why check the forecast separately?

A display reports three occupants. A controller also needs the chance
of three occupants. Two calculations can select the same number
and disagree on that chance. The earlier overview could be read as
adding one count per class in both experiments. The
[room program](../recorded-light-and-motion/recorded.py) added half a
count. The [office rule](../../../README.md#occupancy-in-an-office)
added one. The room result and its earlier loss table stand.
The project checked the effect of using the other rule on these same
rows. This is a retrospective check with known answers.

The count calculation needs no partial information decomposition (PID).
Makkeh, Gutknecht and Wibral's categorical shared exclusions explain how
the recorded variables share information about the target. That
definition does not choose the added count. The project compared
estimators using the outcomes they had to predict. The [two kinds of
evidence](APPLICATIONS.md) answer different questions.

## Reconstruct the forecasts

One row records a time and the number of people then present.
Let $t$ denote the recorded number, one of $0,1,2,3$.
Use all 4,241 rows of 22 and 23 December 2017 for fitting. Evaluate
on all 5,888 rows of 24, 25 and 26 December and 10 and 11 January 2018.
The split separates dates. Consecutive rows can belong to the same
visit. There is one room. No claim requires independent trials.

Choose one of three lists of inputs. Use none, only the first light
reading, or that reading with the sixth and seventh sensors, which
indicate motion. A light reading above zero lux gives one. Otherwise
it gives zero. The two motion readings are already binary. Keep this
order. A group $g$ contains the rows that agree on all chosen inputs.
With no inputs there is one group. There are two and eight possible
groups for the other two choices.

Write $n_{gt}$ for the training count with group $g$ and target $t$.
Put $n_g=\sum_{t=0}^3 n_{gt}$. Add the same positive amount $a$
to each of the four counts. The probability assigned to target $t$ is

$$
q_a(t\mid g)=\frac{n_{gt}+a}{n_g+4a}.
$$

The four numerators sum to the denominator. The rule selects the
smallest target with the largest probability. For any targets $s,t$,

$$
q_a(t\mid g)-q_a(s\mid g)=\frac{n_{gt}-n_{gs}}{n_g+4a}.
$$

The denominator is positive. All orderings and ties are unchanged
when $a$ changes. This argument needs the same amount in every class,
a fixed set of groups and the same tie rule. It does not cover a
controller with a fixed probability threshold or unequal error costs.

* With light on, the first motion signal off and the second on,
  the counts are $2,4,108,110$. Their sum is 224. The chance of three
  people is $110.5/226$ under the original $a=1/2$, and $111/228$
  under $a=1$. Both decide three. The two probabilities differ.
* With light off, first motion on and second off, all four training
  counts are zero. Both rules give $1/4$ to each class and decide
  zero. All three evaluation rows have zero occupants, so all three
  decisions are correct. Each still costs $\ln 4$ nats of log loss.

## Which numbers change?

Natural logarithms give nats. The loss of an evaluation row is
$-\ln q_a(t\mid g)$ at its recorded target. The table gives the sum
of those losses divided by 5,888, rounded to six decimal places.

| Inputs | Correct with either amount | Mean loss at half a count | Mean loss at one count |
|---|---:|---:|---:|
| None | 5,594 | 0.555726 | 0.555970 |
| Light | 5,594 | 0.367418 | 0.368029 |
| Light and both motion readings | 5,738 | 0.222496 | 0.223321 |

Changing the added count changed **no** decisions. Adding motion
to light changed **240** decisions. The light rule always chose zero.
Write the three inputs as digits in the order light, first motion
signal and second motion signal. The following four groups account
for every change of decision. In each row the first four counts give
the numbers of evaluation rows with each recorded number of occupants.

| Inputs | Zero | One | Two | Three | New choice | Newly correct | Newly wrong | Both wrong |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| 011 | 1 | 0 | 0 | 0 | 3 | 0 | 1 | 0 |
| 101 | 0 | 0 | 12 | 47 | 3 | 47 | 0 | 12 |
| 110 | 4 | 0 | 12 | 20 | 2 | 12 | 4 | 20 |
| 111 | 0 | 0 | 54 | 90 | 3 | 90 | 0 | 54 |

Thus 149 decisions became correct and five became wrong. Another 86
changed from one wrong answer to another. The number correct rose
from 5,594 to $5594+149-5=5738$. Both rules were correct on 5,589
rows and wrong on 145. Of those 145, the remaining 59 have inputs
100, where both rules chose zero for 15 rows with two people and
44 with three.
No evaluation row had target one. The number correct says nothing
about success on that class. All three losses rose at one count on
these rows. No result selects a universal value of $a$.

## How can the rounding be checked?

The original calculation formed an exact product and bounded its
logarithm. The [separate check](room_rule.py) reads the original
archive again. It bounds each row's loss before summing. The two
programs share data, assumptions and Python arithmetic.

Let $x=1/q_a(t\mid g)\ge1$. Divide $x$ by two until the result
$h$ satisfies $1\le h<2$. If this took $d$ divisions then
$\ln x=d\ln 2+\ln h$. To handle both logarithms let $b$ be $h$ or
$2$ and set $y=1-1/b$. Then $0\le y\le1/2$ and
$\ln b=-\ln(1-y)$. The finite geometric sum at $0\le v\le y$ gives

$$
\frac1{1-v}=\sum_{j=0}^{63} v^j+\frac{v^{64}}{1-v}.
$$

Integrate from zero to $y$. The remainder $R$ satisfies

$$
\ln b=\sum_{k=1}^{64}\frac{y^k}{k}+R,\qquad
0\le R\le \frac{y^{65}}{65(1-y)}\le \frac{2^{-64}}{65}.
$$

Use integer units of $2^{-96}$ nats. Round each term down for the
lower bound. Add 64 units and the remainder bound rounded up for
the upper bound. Zero is exact at $b=1$. Multiply the bounds for
$\ln 2$ by $d$, add those for $\ln h$ and sum over all rows.
Divide the sums by 5,888. To subtract two intervals, subtract the upper
endpoint of the second from the lower endpoint of the first, then
the lower from the upper. The check requires the computed endpoints
to lie strictly within the same interval of width $10^{-12}$ nats
on that decimal grid. For the original amount, the mean change
with motion lies between $-0.144921185799$ and $-0.144921185798$.
The intervals measure arithmetic error only.

## Replay and limits

From the repository root run both commands.

```sh
python3 -I -S -B audit/research/result-map/room_rule.py --self-test
python3 -O -I -S -B audit/research/result-map/room_rule.py --self-test
```

The program checks all dates, groups, decisions, totals and loss
intervals against the [saved forecasts](../recorded-light-and-motion/RESULT.json).
The tests changed 257 individual fields or types in this comparison.
They also used a different added count, lost and repeated rows, an
empty group, ties and invalid arguments. A successful replay refers
to the fixed archive. It cannot certify the sensor or the labels.

## Rust implementation and computational cost

The [categorical Rust library](../../../RUST_IMPLEMENTATION_AND_COST.md)
supplies separate information calculations. There is no Rust API or
feature switch for this check. It uses standard Python offline.
For $n$ rows the three models take a fixed number of passes. The
program keeps all $n$ rows and at most eight groups of four counts per
model. Each loss uses at most $1+d$ reduced logarithms with 64 terms
each, where multiplication replaces repeated addition of $\ln 2$.
The number of integer operations per logarithm is bounded. Integer
sizes depend on the input counts. The checker refuses changed input,
an unresolved rounding interval or a failed comparison. Interrupted
runs give no result. There is no resampling or timing claim.
