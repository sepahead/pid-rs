# Can we repair a recording by renaming its labels?

Sepehr Mahmoudian · December 2026

A **label** names a group of cases. The groups might be the cell
clusters found by two programs. A case must be the same cell in the
two records. A **renaming** is one dictionary of label pairs for the
whole table. Each label on either side gets at most one partner. Score
one error for every case outside the chosen pairs, including labels
without a partner. Keep case identities fixed. To recover one label from the other, give
one answer per input label. Different inputs can now have the same
answer. A rule with access to the whole count table can select a
largest count in each input row. A tie gives the same number correct
whichever of the tied labels it selects.

![Changing names, merging groups and splitting a group on the same four cases.](figures/renaming.svg)

<a href="https://raw.githubusercontent.com/sepahead/pid-rs/main/assets/figures/renaming.png"><img src="../../../assets/zoom.svg" alt="Zoom in" width="100" height="28"></a>

**An example.** Record A, A, B, C as 7, 7, 9, 9. Use 7 for A and
9 for B. The last case fails. Giving 9 to C instead loses the third
case. The best error is one in four. Now record 7, 8, 9, 4.
A one-to-one pairing can use only one of 7 and 8 for A. The best
error remains one in four. Allowing 7 and 8 both to mean A
recovers all four originals in this second example.

**Where this question arises.** [Lin and colleagues](https://doi.org/10.1038/s41374-021-00639-w)
used the best one-to-one agreement to score clusters of single cells.
Their data included worm neurons. A recording system with fixed
electrode identities has a different task. Compare the literal
readings at the assigned electrodes. The matching test can give
perfect agreement when every physical channel is wrong.

**Project result.** The **sharp bound on disagreement after relabelling** converts two informative components of categorical shared exclusions into an upper limit on this error. A four-observation example separates that limit from all marginal and joint entropies of the two sources. The full counts give the exact answer directly. In the network application the identity of the affected channels still matters.

[Proof, equality cases and applications](../../../MATHEMATICAL_RESULTS_GUIDE_CURRENT.md#can-two-records-agree-after-relabelling) · [Illustrated guide, pages 99–118](../../../output/pdf/mathematical-results-guide-current.pdf) · [Review, alternatives and failures](REVIEW.md) · [Software citation](../../../CITATION.cff). Cite the exact study commit and the original methods separately.

## What was already known?

A **partition** groups cases with the same label. A **matching** pairs values of the first label with values of the second, using each value at most once. Error is the unmatched probability mass. [Meilă, 2005, equations 5 and 13](https://doi.org/10.1145/1102351.1102424) gives variation of information and classification error between partitions. A matching can change every literal name. Keep the names if a device needs their original meanings.

[Makkeh, Gutknecht and Wibral (MGW), equations 6–8, 13 and 15](https://arxiv.org/abs/2002.03356v5) define the categorical shared-exclusions method of partial information decomposition (PID). At a given pair of label values, the informative shared part is the negative log probability of either value matching. [Varley and colleagues, equations 3, 4 and 20](https://doi.org/10.1073/pnas.2300888120) use this union for entropy decomposition. Use natural logarithms and nats. The following comparison uses only these **informative** terms.

Let the two finite-valued labels $X,Y$ have any joint probability distribution. In each positive cell let $c$ be its probability, $a$ its row probability, $b$ its column probability, and $u=a+b-c$ the probability of either match. The informative unique parts are $-\ln a+\ln u$ and $-\ln b+\ln u$. Their sum averaged over the cells is $D$. Let $e$ be the smallest error over matchings. Write $V$ for the sum of the two conditional entropies. Then

$$
 (\ln4)e\le D=\sum c\ln\frac{u^2}{ab}
 \le V=\sum c\ln\frac{ab}{c^2}.
$$

Omit zero cells. No sampling or independence assumption is needed. A constant target gives zero **signed** terms for any such table. Using the signed terms in the first inequality therefore fails. The inequality does not concern a continuous functional, an estimator, a learning objective or a different PID.

## Why did we need a proof?

The definition supplies a number in nats. It does not choose distinct partners for competing rows. The [project proof](../../../MATHEMATICAL_RESULTS_GUIDE_CURRENT.md#sharp-bound-on-disagreement-after-relabelling) assigns each cell a weight from its informative cost, proves the row and column sums are at most one, then converts fractions into actual matchings. A constant label paired with a fair bit gives error one half at $D=\ln2$. A larger universal coefficient is impossible.

![The two four-case tables and a best matching for each.](figures/matching.svg)

<a href="https://raw.githubusercontent.com/sepahead/pid-rs/main/assets/figures/matching.png"><img src="../../../assets/zoom.svg" alt="Zoom in" width="100" height="28"></a>

In both tables above, the row counts and the column counts are 1, 1 and 2, and all four occupied cells have count one. The entropies alone cannot certify a tolerance of two errors per five cases. In the second table the four ratios inside the logarithm have product 9, so its upper limit is $\ln(9)/(4\ln4)$. It is strictly below two fifths because $9^5<4^8$. In the first table two cases must fail. A large upper limit alone cannot prove failure.

**Limits of the result.** The direct matching uses the table and wins on precision. If the task is to guess one input from the other, a many-to-one guess can outperform every permutation. Even both unique means together need not determine $e$. The [examples](../../../MATHEMATICAL_RESULTS_GUIDE_CURRENT.md#what-remains-unknown-from-the-two-unique-parts) show the remaining ambiguity and how close to equality one can come as alphabet sizes increase. The contribution here is the relationship and its analysis. No first-in-literature, new PID definition or speed record is claimed.

## Can one label replace another in a robot log?

The [original experiment](https://sweet.ua.pt/lsl/pubs/CLI-1998-a-kluwer.pdf#page=8)
gives the transfer event and the position of the part for the same
47 cases. One-to-one matching still leaves 16 errors. Allowing
several events to indicate one position leaves 11 errors. Both
results follow by counting. Keeping the two informative means instead
certifies a maximum of 21 errors in the one-to-one task. The
conditional entropy comparison gives 37, a calculation with cell
counts gives 18 and direct matching gives the exact answer. The
[calculation and checks](robot/RESULTS.md) show why the five extra
errors arise and why this does not establish a future error rate.

![A best one-to-one dictionary uses four cells. A separate position guess in each row can keep five more cases.](figures/robot-labels.svg)

<a href="https://raw.githubusercontent.com/sepahead/pid-rs/main/assets/figures/robot-labels.png"><img src="../../../assets/zoom.svg" alt="Zoom in" width="100" height="28"></a>

## Application to spike delivery

The [archived NEST and MUSIC study](https://github.com/sepahead/NCP/tree/479ae410bc30695eb531def32239f5ed33eb0a09/benchmarks/nest-campaign/music-threads) already detected a copy pattern in one software configuration. The simulator used a Brunel network with 1,000 cells. Its own recorder is the reference for that exchange. The peer received events through MUSIC. NCP software did not carry them. The 64 records cover eight seeds, four thread counts and two connection forms. The separate forms agreed in every paired comparison. They share inputs. The [new secondary analysis](observed.json) includes every run.

![Whole-train errors, activity bit errors and misses of active intervals in the same NEST run.](figures/spike-agreement.svg)

<a href="https://raw.githubusercontent.com/sepahead/pid-rs/main/assets/figures/spike-agreement.png"><img src="../../../assets/zoom.svg" alt="Zoom in" width="100" height="28"></a>

- Hold each channel fixed. Its labels are its two entire sequences of spike times, one at each end. Assign a common label to two equal lists. A translation can give zero errors even if every list changed. All that is needed for zero error is that two channels have equal lists at one end exactly when they do at the other. Compare channel identities, times and multiplicities separately.
- For complete spike trains the error after the best relabelling was 0%, 50%, 75% and 87.5% at one, two, four and eight threads. Counting distinct received trains suffices because every local train was unique in each run. With $G$ channels sharing a received train at a uniformly selected channel, $D$ is the mean of $\ln G$. The upper limit under these extra assumptions $1-\exp(-D)$ holds here and is exact because every group has the same size within each run. The general upper limit gives no useful restriction at four and eight threads.
- The exponential expression can be larger than the general bound. Take four distinct inputs and output groups of sizes 2, 1, 1. Then $D=(\ln 2)/2$. The actual error and $D/\ln4$ are $1/4$. The other expression is $1-1/\sqrt2$, about 29.29%. Strict concavity puts $1-\exp(-D)$ above the line $D/\ln4$ between their intersections at zero and $\ln2$, and below it for $D>\ln2$.
- For one bit of activity per channel per millisecond, the new information bound was tighter than the variation bound whenever there were errors. Neither gave the number of missed active bins. At four threads the mean miss fraction was 70.23%, even though the mean fraction of errors among **all** bins was only 8.20%. With equal costs a constant silent answer beat the received bit on every run with four or eight threads. This describes the consequences of the class frequencies. It is no recommendation to discard active signals.
- At four threads and seed 20261025, passing the received bit made 81,770 false alarms and 81,740 misses. Silence made no false alarms and 116,858 misses. With a unit cost per false alarm, the received bit beats silence for miss costs above $81770/(116858-81740)$. Equality gives a tie. The exact count comparison supplies that decision.

The results file stores per-run values and summary arrays in order of mean, sample standard deviation with divisor seven, median, minimum and maximum. Indices 0 through 3 in `cells` are the recorder–receiver pairs 00, 01, 10 and 11. `duplicates` counts events beyond the first in each occupied bin on either side. `observed` records event totals, missing and extra events by channel and time, missing and extra events by time alone and the number of intact channels. No physiological inference, estimate of an independent failure probability, speed comparison or attribution of a fault to a particular component follows.

**Does this always beat classical summaries?** No. In the
[7 tesla study](../recorded-imaging/quantitative/README.md),
the bound was tighter on 150 tables than two basic entropy formulas.
An extra calculation with a small-error condition made the entropy
bound tighter on all 150. Direct counts gave the exact errors and
the actual translation. On [a different acquisition](../recorded-imaging/quantitative/transfer/README.md)
the small-error premise failed on all 36 tables. The cell bound
was tighter than G2 on those same tables. The four-observation example in the guide
answers a different question about what an entropy summary can miss.

## Rust implementation and computational cost

[read.rs](read.rs) calls the stable categorical `discrete_sxpid2` API in [pid-core](../../../crates/pid-core/src/sxpid.rs) with default features. Each source and target is an integer column with $n$ rows. A target is constant or identifies the input pair. Compare every informative, misinformative and signed component, every mean and all three mutual informations to counts with absolute tolerance $10^{-11}$ nats. The theorem and matching calculation are separate from that API.

With fixed column widths the ordered histograms take at most order $n\log(n+1)$ comparisons. With $s$ occupied triples the event scans here take at most order $s^2$ work. Row expansion takes linear space in $n$. Pointwise storage is linear in $s$. In the small grid $n\le9$. For complete trains $n=s=1000$. Activity tables have two million rows but at most four positive cells. [Two resource refusals](application-plan-4.md) occurred in development. The client must reproduce both before it uses `discrete_sxpid2_with_budget` for this one shape. It leaves the library defaults unchanged. Stop on any other refusal or incomplete result.

[check.py](check.py) enumerates tiny tables and compares a permutation search with a second search for a partial matching. Factorial search is unsuitable for large alphabets. Exact products use integers whose bit lengths grow with row count. The train analysis uses the distinct-label condition instead of enumeration. For each run it sorts and counts the events, then builds both the occupied-bin sets and a direct binary table. There is no fitting, resampling, online deadline or performance claim. A cancellation supplies no result. See the [general cost reference](../../../RUST_IMPLEMENTATION_AND_COST.md).

## Repeat the checks

Use a complete pid-rs Git clone. Check out the exact study commit. Commands start from the repository root in a POSIX shell. Use a new absolute path `OUT` with an existing parent. Set `NCP` to a local clone of [the source repository](https://github.com/sepahead/NCP) containing the fixed study revision. No NEST installation is required to read these records.

Use Python 3.13.7 with its standard library, Git, tar, a SHA-256 tool and Rust 1.99.1 on 64-bit Apple silicon for the recorded route. The default Rust toolchain for the shell must select that version. Populate Cargo's cache from the pinned source's lock file before the offline build. In a separate checkout at that exact revision the command is `cargo fetch --locked`. If using rustup set `RUSTUP_TOOLCHAIN=1.99.1` in the environment. The two build clients use the same code in both studies.

```sh
set -eu
S=audit/research/partition-agreement
python3 -IBS "$S/build-readers.py" "$PWD" "$OUT"
git -C "$NCP" archive 479ae410bc30695eb531def32239f5ed33eb0a09 \
  benchmarks/nest-campaign/music-threads benchmarks/nest-campaign/harness > "$OUT/ncp.tar"
echo "19692dcfd94bf9f9cbf92c84dfae40316681f7ae780bc8cd11fbce719d7bf87a  $OUT/ncp.tar" | shasum -a 256 -c -
tar -C "$OUT" -xf "$OUT/ncp.tar"
data="$OUT/benchmarks/nest-campaign"
(cd "$data" && shasum -a 256 -c music-threads/replay.sha256)
for mode in IBS OIBS
do
    profile=debug
    if test "$mode" = OIBS
    then profile=release
    fi
    reader="$OUT/partition-agreement-$profile"
    python3 -"$mode" "$S/check.py" "$reader"
    python3 -"$mode" "$S/trains.py" "$data/music-threads" "$reader"
    python3 -"$mode" "$S/figures/draw.py"
    python3 -"$mode" "$S/replay.py"
done
```

The [build program](build-readers.py) checks the source archive of `9ccb3580bcafa63f6982a08f8669efddb6b0585a` and its `Cargo.lock`. It compiles the library once per profile under a fresh target path and resolves the compiled library and its search paths from Cargo's output. `-C lto=thin` links the optimized client with the release library. No dependency update is part of replay. To regenerate the SVGs run `python3 -IBS "$S/figures/draw.py" --write`. Compare with the originals before publishing.

**Proof check.** The last command in the loop reads the stored packet. It does not execute Lean. For the live check, use a stock [Lean 4.34.1 release](https://github.com/leanprover/lean4/releases/tag/v4.34.1) and the [pinned Mathlib checkout](https://github.com/leanprover-community/mathlib4/tree/d13f23b723b8a846827a245b89c10fc7d3f11612) with its locked dependencies. Set `BIN` to the absolute path of the release's `bin` directory and `LIB` to the Mathlib root. Use a fresh checkout, with access to the project cache for this preparation step.

```sh
test "$(git -C "$LIB" rev-parse HEAD)" = d13f23b723b8a846827a245b89c10fc7d3f11612
(cd "$LIB" && "$BIN/lake" exe cache get Mathlib.Analysis.Convex.Birkhoff \
  Mathlib.Analysis.Convex.SpecificFunctions.Basic Mathlib.Analysis.SpecialFunctions.Log.Deriv \
  Mathlib.Tactic.Linarith Mathlib.Tactic.FieldSimp Mathlib.Tactic.Ring \
  Mathlib.Tactic.Positivity Mathlib.Tactic.GCongr)
for mode in IBS OIBS
do
    python3 -"$mode" "$S/replay.py" --execute "$BIN" "$LIB"
done
```

The checker compares the exact [types and terms](Terms.txt), [axiom lists](Axioms.txt), three adversarial controls and the output of `leanchecker -v --fresh PartitionChecks`. The [log](development/kernel.txt) gives the observed tool identities and outcomes. See the [review](REVIEW.md) for what the kernel replays, how the statement relates to the proof and what remains open.
