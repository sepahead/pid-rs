# Can another reading make a decision safer?

Sepehr Mahmoudian · 12 December 2026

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
