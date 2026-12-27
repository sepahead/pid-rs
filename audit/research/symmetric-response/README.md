# Can positive synergy justify a second reading?

Sepehr Mahmoudian · December 2026

A recorder can read a neuron's input and a second signal from its surroundings. The response is either positive or negative. Does a positive synergy show that the cell needs both inputs? Should an alarm system pay for both readings?

**No single average settles either question.** Suppose the first input predicts the response perfectly. The second input is an independent fair sign. For each observed pair, three of the four possible pairs match at least one reading. Two of those three have the observed response. Its probability rises from one half to two thirds under that match rule. The ratio is four thirds. The shared information is its base-two logarithm, about 0.415 bits.

Here partial information decomposition (PID) assigns four contributions to the information in the pair. They are redundancy, the two unique contributions and synergy. Each single input gives redundancy plus its unique contribution. The second input has no information alone. Its unique contribution is therefore about −0.415 bits. Its gain given the first input is its unique contribution plus synergy, which must sum to zero. This gives **positive synergy with no error left to prevent**.

[Calculation and proofs](../../../MATHEMATICAL_RESULTS_GUIDE_CURRENT.md#does-more-synergy-mean-fewer-mistakes) · [Illustrated guide, pages 87–98](../../../output/pdf/mathematical-results-guide-current.pdf) · [Review and failures](REVIEW.md) · [Software citation](../../../CITATION.cff). Cite the exact commit used.

## What changes with the definition?

[Makkeh, Gutknecht and Wibral (MGW), equations 6–8](https://arxiv.org/abs/2002.03356v5), define the categorical union of match events. Score the observed response at the actual pair. Count a row that matches both inputs once. [Finn and Lizier, Figure 6](https://doi.org/10.3390/e20040297), use a second input with error probability one quarter and a different decomposition. MGW use that distribution in Table III. The independent sign above has error probability one half.

[Williams and Beer](https://arxiv.org/abs/1004.2515v1) take the smaller specific information at each response. [Bertschinger, Rauh, Olbrich, Jost and Ay (BROJA)](https://arxiv.org/abs/1311.2852v2) keep each input–response table fixed and optimize over joint distributions. [Kay and Graham, Theorems 1 and 2](https://arxiv.org/abs/2610.05360v1), give earlier binary results. For fair signs the last two definitions give the smaller single-input information. A noisy copy of the stronger input attains the BROJA minimum joint information. This comparison need not hold for other alphabets or biased signs.

**Added in pid-rs.** The copy example leaves the sign, maximum and direction of change unresolved for an uncertain response. Take binary signs for the input, context and response. Suppose that reversing all three signs preserves the joint distribution. The inputs must sometimes agree and sometimes differ. Within each group, measure how closely the response follows the first input. Take the absolute difference between the probabilities of a match and of a mismatch.

At fixed group frequencies, MGW redundancy minus BROJA redundancy increases strictly with either of those two magnitudes when the other stays fixed. The same change applies to synergy because the single and joint information stay fixed when the **definition** changes on the same table. The difference vanishes exactly at independence of the response from the pair. It reaches its maximum for a copy or a reversed copy of either input. Across all group frequencies the largest difference is the base-two logarithm of four thirds. If either group is absent the difference is always zero.

![Increase in bits at 25 settings and the error probabilities for the best single input and the pair](figures/symmetric-response.svg)

<a href="https://raw.githubusercontent.com/sepahead/pid-rs/main/assets/figures/symmetric-response.png"><img src="../../../assets/zoom.svg" alt="Zoom in" width="100" height="28"></a>

With one unit per error the best single input ties the pair throughout this family. This compares the minimum number of mistakes. Ties in a row can still change which mistakes occur. A probability forecast is a different task. The union usually moves probabilities toward one half. Scoring those probabilities can give a loss even when the most likely answer stays the same.

## When does the second reading pay?

Suppose a false alarm costs four units, a miss one and a correct decision zero. If the probability of a positive response is 0.8, each action costs 0.8 in expectation. Above that probability, sound the alarm. Choose silence at equality. Pay for the second input before either reading. Assume known distributions and no effect of buying on the response.

1. **If a report keeps both input–response tables and the joint information**, two different populations can give the same report. In the example below, only the second population justifies a price of 0.003 per observation. The signed MGW redundancy distinguishes these two alternatives. So does one simpler number, the fraction of cases in which the inputs agree. Denote that fraction by *q*. The second value is specified by the equal-information equation on page 93. Its interval is a mathematical enclosure, with no sampling claim.

![Pair forecasts at four observed pairs, with one alarm in the second population](figures/contextual-cost.svg)

<a href="https://raw.githubusercontent.com/sepahead/pid-rs/main/assets/figures/contextual-cost.png"><img src="../../../assets/zoom.svg" alt="Zoom in" width="100" height="28"></a>

2. **If the symmetry assumption fails**, even all three pairwise tables and all four averaged contributions under each of these three definitions can agree across populations. Reverse every sign in population A to obtain B. The positive label still means the same event, with the same cost for a miss. Either single input gives 32 units of loss. In A only the first row calls for an alarm. The two false alarms and 18 misses cost 26. In B no row calls for an alarm. Buying the second reading for four units across the 64 cases leaves a net saving of two units in A and adds four units to the cost in B.

![All outcomes of two 64-case populations with identical averaged decompositions and different purchase decisions](figures/equal-information.svg)

<a href="https://raw.githubusercontent.com/sepahead/pid-rs/main/assets/figures/equal-information.png"><img src="../../../assets/zoom.svg" alt="Zoom in" width="100" height="28"></a>

**What to keep.** For these decisions the full counts suffice. For fair signs with fixed pairwise tables, one further number also suffices. Average the product of all three signs. Here that average is one eighth in A and minus one eighth in B. Page 96 derives the probability of every cell from the pairwise tables and this number. For a real alarm, establish the label, price, sampling scheme and error costs before testing on new episodes. These constructed distributions give no evidence of a learned response, a causal influence or a deployment gain.

## Rust implementation and computational cost

The input consists of three aligned integer columns with one element per observation. The first two columns are the two inputs in order. The last is the response. Encode each negative sign as zero and each positive sign as one. There are at most eight occupied triples. The counts specify the distributions exactly. The largest table has 4,000 observations. No fitted model, preprocessing beyond sign coding, training or resampling enters the comparison.

The stable functions in `pid_core` are [`stable::categorical::discrete_sxpid2`](../../../crates/pid-core/src/sxpid.rs) and [`stable::imin::imin_pid2`](../../../crates/pid-core/src/discrete_pid.rs). Their [Python bindings](../../../crates/pid-python/src/v1.rs) are `compute_categorical_sxpid2` and `compute_categorical_imin_pid2` in `pid_core_rs`. No experimental feature is required. Both supply empirical averages in nats. Divide by the natural logarithm of two for bits. This comparison uses the analytic BROJA solution. It does not run a BROJA optimizer.

With these fixed alphabets, counting takes linear time in the number of rows. The number of count cells is bounded. The expanded columns and their copies require linear space. Integer products in the reference calculation can grow in bit length with the number of rows. The [resource checks](../../../RUST_IMPLEMENTATION_AND_COST.md) can refuse larger problems. Treat cancellation, refusal, an unavailable dependency, or an incomplete check as no result. This is an offline comparison. No runtime, real-time guarantee or bound for other floating-point inputs is claimed.

## Repeat the checks

Use a clean checkout at the cited commit. From the repository root run the following in a shell. The first block needs Python 3.11 or later and the standard library only.

```sh
set -eu
d=audit/research/symmetric-response
for opt in '' -O; do
  python3 $opt -I -S -B "$d/check.py"
  python3 $opt -I -S -B "$d/replay.py" --read-only
  python3 $opt -I -S -B audit/research/result-map/register.py
  python3 $opt -I -S -B audit/research/result-map/counts.py --self-test
done
```

[The counting program](check.py) enumerates 1,819 tables, including 180 with an absent group. It keeps proportional duplicates. It checks 300 adjacent comparisons per direction. Three tables enclose the equal-information example, two specify the purchase example and 13 vary the product of three signs. The total is 1,837 table checks. The sign comparisons use exact fractions. Six printed decimals have rational enclosures. The [drawing program](figures/draw.py) regenerates the first and third figures in memory. The reader also checks numerical labels and mark positions in the middle figure from independent count calculations. The [guide builder](../../../scripts/build-current-mathematical-results-guide.py) renders all three from the checked SVG files.

To test a fresh compiled binding use Rust 1.99.1, the committed Cargo lockfile and the following environment. Keep the environment outside the checkout. The command uses the single wheel it just built. The package version alone cannot identify its source.

```sh
set -eu
work="$(mktemp -d)"
export CARGO_TARGET_DIR="$work/target"
export RUSTUP_TOOLCHAIN=1.99.1
uv venv --python 3.13.7 "$work/env"
. "$work/env/bin/activate"
uv pip install maturin==1.14.1 numpy==2.5.1
maturin build --release --locked --manifest-path crates/pid-python/Cargo.toml --out "$work/dist"
uv pip install --no-index "$work"/dist/*.whl
uv pip check
for opt in '' -O; do
  python $opt -I -B audit/research/symmetric-response/check.py --compiled
done
```

For the **proof replay**, use the [pinned setup and module list](../../../.github/workflows/reader-guide.yml). Set `BIN` to the absolute path of the stock Lean 4.34.1 binary directory and `MATHLIB` to the absolute path of the built Mathlib checkout at `d13f23b723b8a846827a245b89c10fc7d3f11612`. The [source list](sources.json) fixes the proof inputs and reference responses. The read-only command above does not launch Lean.

```sh
set -eu
for opt in '' -O; do
  python3 $opt -I -S -B audit/research/symmetric-response/replay.py \
    --lean-bin "$BIN" --mathlib "$MATHLIB"
done
```

Read the [definitions](SymmetricModel.lean), [proof](SymmetricProof.lean), [four checked types](SymmetricChecks.lean) and [terms](Terms.txt) together. The analytic result uses natural logarithms. A positive scale change preserves the ordering. The [separate finite-alphabet register](../result-map/LEAN.md) links 339 declarations, including 246 named theorems. Neither the formal comparison nor this supplementary replay changes the [Lean 4.33 baseline](../../formal/LEAN_4_33_FREEZE_AND_REPLAY.md).
