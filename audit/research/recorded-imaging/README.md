# Does it help to keep a second reading?

**Sepehr Mahmoudian · 22 December 2026 · Exploratory study**

**Sometimes.** We tested one processed calcium recording from a fish and two separate visits for each of five people. In 32 of 64 comparisons from one fish, a forecast from two readings beat the recent reading alone while pooling either match did not. All four pooled probabilities in each of these 32 comparisons still identified the four inputs. In ten human comparisons the shared information was positive. The pair beat both single forecasts in only one. Direct scoring suffices to decide these contests. There is no comparison with the best available imaging systems.

**A separate question about quantitative scans.** Can contrast labels
stand in for relaxation-time labels in the same brain scan? In
[a different study at 7 tesla](quantitative/README.md), reversing
the order was optimal on all 25 paired scans. The proof G2 bounds
the best disagreement from two summaries. Direct counts identify
the reversal. A stronger entropy calculation gave a tighter limit on
every table from the same acquisition. On a [second acquisition](quantitative/transfer/README.md)
the error rose to 52.5372% for four bands on the covered positions.
The small-error condition for the inverse entropy method failed.
These people, images and tasks are separate
from the picture experiment below.

[Derivations, time windows, counts and limitations](../../../MATHEMATICAL_RESULTS_GUIDE_CURRENT.md#does-a-second-reading-improve-a-forecast) · [Illustrated PDF, from page 119](../../../output/pdf/mathematical-results-guide-current.pdf) · [Scope and corrections](REVIEW.md) · [Software citation](../../../CITATION.cff). Cite the exact study revision and both original data sources separately.

## What required the extra work?

[Makkeh, Gutknecht and Wibral, equations 6–8 and 13](https://arxiv.org/abs/2002.03356v5) define the categorical shared exclusions of partial information decomposition (PID). At a given pair of inputs, pool every row that matches the first input **or** the second, counting a double match once. The mean signed shared information is the log loss at the overall target rate minus the log loss of the pooled probability. This equality uses the same unsmoothed empirical distribution for both calculations. A positive value compares these two rules only.

The project separated that identity from three tests. Fit predictions using earlier observations. Score all rules on the same later observations. Then check whether a stored probability, used as a code, preserves the desired forecast or action. The [mathematical argument](../sensor-decisions/EXTENSION.md) concerns fixed distributions. The present analysis tests a use of the method and gives recorded counterexamples. These computations use binary readings after a training cutoff. They neither estimate continuous PID nor test the continuous method of Ehrlich and colleagues.

Use the natural logarithm. A probability $p$ assigned to the observed outcome costs $-\ln p$ nats. Compare products of exact fractions before taking logarithms. A gain is the baseline mean loss minus the new mean loss on the same observations. In the action test give a false alarm and a miss cost one each. Predict one above one half. Repeat with equality assigned to one. The receiver knows the training table, the code and the tie rule. The storage comparison counts only the payload.

### One larval zebrafish

![What helped on the next volume in the ZAPBench recording](figures/trace-forecast.svg)

<a href="https://raw.githubusercontent.com/sepahead/pid-rs/main/assets/figures/trace-forecast.png"><img src="../../../assets/zoom.svg" alt="Zoom in" width="100" height="28"></a>

We used the first 512 traces in groups of 64 under each of eight conditions. Compare the next volume with the training median. The inputs are a recent four-volume mean and the preceding four-volume mean, each compared with the same median. For each of the four queries, use the number of positive training outcomes plus one divided by the number of selected rows plus two. Select both matches for the pair forecast. Select either match for the pooled forecast. Compare the recent bit, the older bit, the last bit, the fitted rate, the pair, the pooled rule and a one-bit grouping selected on training only.

- The pair won against recent in 42 of 64 comparisons. The pooled forecast won in 18. In 10 both won. The four exact pooled forecasts were distinct in 63 comparisons. In all 32 cases marked P the receiver could have recovered the pair and used its fitted probability instead.
- In the 12 evaluation tables with a single input pair all empirical information values were zero. Nevertheless the pair gave lower loss than recent alone in all 12. The training forecasts for that input differed. In 22 other comparisons, positive conditional information accompanied worse loss.
- Mean log loss fell from 0.471142 to 0.461758 nats with the extra bit. Across 5,224 later windows the number of equal-cost errors rose from 791 to 795. Assigning ties to one instead gave 789 pair errors. For absolute error on the original signal, the real-valued recent mean won among the tested predictors.
- There were 653 later times. The eight groups reused them. The 64 cells share a single animal and the original processing. There is no estimate of variation across animals, no online test and no claim about neural memory.

![A case where storing an extra decimal place merges the two reports that need different actions](figures/stored-action.svg)

<a href="https://raw.githubusercontent.com/sepahead/pid-rs/main/assets/figures/stored-action.png"><img src="../../../assets/zoom.svg" alt="Zoom in" width="100" height="28"></a>

The middle reports in the example are $27/58$ and $104/201$. They straddle one half. Nearest-integer rounding separates them. Both round to 0.5 at one decimal place. The bins at the two precisions are not nested. Compare all four inputs. If a single fixed action is the entire task, send that bit directly.

The [64 comparisons](zebrafish/results.json) use all four possible inputs. Ties in the fitted pair decision give zero. Round directly to nearest, taking an even last digit at equality. Whole numbers alone preserved the required actions in 51 comparisons, tenths alone in three, both in four and neither in six. In 40 of the 51, inputs with conflicting actions also appeared in the validation rows. Neither number counts extra forecast errors.

For the reverse case `z57`, the pair actions in order 00, 01, 10, 11 are 0, 1, 1, 1. The four either reports are $59/242,177/376,91/188,183/232$. Nearest integers give $0,0,0,1$. Tenths give $0.2,0.5,0.5,0.8$. All four inputs occurred during validation. An extra digit can help or hurt because these bins cross. If each fine bin lies inside a single coarse bin, a lookup can always restore the coarse action.

### Classifying pictures from human recordings

![Electrical and magnetic readings, then two boxes in functional magnetic resonance images. The shared term alone does not establish a gain on later runs.](figures/face-forecast.svg)

<a href="https://raw.githubusercontent.com/sepahead/pid-rs/main/assets/figures/face-forecast.png"><img src="../../../assets/zoom.svg" alt="Zoom in" width="100" height="28"></a>

We compared intact faces with scrambled pictures. The participant's task was to judge symmetry. Our classifier has access to signals after the stimulus. Use both signals from the same visit. Each participant has separate training and evaluation runs.

- **Electroencephalography (EEG) and magnetoencephalography (MEG).** With all eligible pictures, the pair beat EEG alone for 01, 04 and 05. It beat MEG alone for 02, 03 and 04. Only 04 appears in both lists. Mean log losses in nats were 0.635123, 0.622270 and 0.621546 for EEG, MEG and the pair. The pair made 421 false alarms and 68 misses. Always calling intact gave 491 false alarms and no misses. A change at equality erased the two-error saving.
- **Functional magnetic resonance imaging (fMRI).** Two fixed boxes gave losses of 0.637780 and 0.637411 alone. Using both gave 0.639817. No participant showed an improvement over both single forecasts. Every primary rule in the comparison called every later picture intact. The different probabilities gave the same decisions. The boxes do not label anatomical areas.
- **Structural magnetic resonance imaging (MRI).** A person's structural grid size is constant across the trials. The exact pair with that input gives the same forecast as the other reading alone. Matching either returns every row. This is a check on constant inputs. No anatomical signal was tested between people.

For participant 04 the pair outputs at electrical and magnetic queries 00 and 10 were $1/2$ and $31/51$. At equality assigned to zero, the actions were 0 and 1. The either outputs were $141/224>69/110$ in that order. No increasing threshold on those outputs works. A lookup does. The [full calculation](../../../MATHEMATICAL_RESULTS_GUIDE_CURRENT.md#one-person-and-two-decisions) includes all four inputs, the loss and both error counts. A useful follow-up would fix the measurement and rule before observing new people. These examples establish no diagnosis, localization or clinical benefit.

## Read the data files

The fish [counts](zebrafish/counts.json) and [results](zebrafish/results.json) use `z`, the zero-based condition number and the zero-based group number. Thus `z40` means turning, group 0. The human [counts](face-task/counts.json) and [results](face-task/results.json) use four characters. The first is `e` for EEG and MEG or `f` for the two fMRI boxes. The second is the person number. The third is `r` for response or `p` for the earlier period. The last is `a` for all presentations or `i` for initial presentations. The primary panels use `ra`. [Timing](face-task/triggers.json) records use person number followed by run. [Image metadata and exclusions](face-task/geometry.json) use person and run as nested keys.

| Field | Order and meaning |
|---|---|
| `train`, `test` | Eight counts from 000 to 111. First bit, second bit, target. The later part called `test` in this program uses **validation**, never the official fish test split. |
| `train_last`, `test_last` | Last bit replaces the recent bit. Retain the older bit and target. Fit on the last bit alone. |
| `*_ties` | Equalities to the cutoff. Fish order is recent, older, target, last. Human order is the two readings. |
| `scores` | `base` is the fitted rate. `first`, `second`, `pair` and `either` select training matches. `bit` is the one-bit training choice. Reported probabilities follow 00, 01, 10, 11. |
| `false_miss` | False alarms and misses. First row assigns equality to zero. Second assigns equality to one. `constants` gives the same two counts for always zero and always one. |
| `directions` | For A minus B, signs of differences of log loss and squared error. Positive favours B. Group counts in `gain` follow positive, zero, negative. |
| `mi`, `atoms`, `contrasts` | Empirical mutual information of first, second and pair with target. Then informative, misinformative and signed means for shared, first unique, second unique and synergy. Finally pair minus first, pair minus second, shared minus first and shared minus second. All in nats. `signs` follows this 19-entry order. |
| `codes` | Exact either report, then 0 through 6 decimal places. `loss` is the increase of optimal empirical loss from storing that code. `excess` compares the exact literal forecast with its optimal lookup. `lookup` and `threshold` test both pair actions on all four queries. |
| `one_bit` | Training choices 0 to 7, all ties, all eight refits and direct actions. Hold 00 at zero. Set bits of weights 1, 2 and 4 for queries 01, 10 and 11. Complement every output when `flip` is 1. |
| `mae` | Mean absolute errors on the fish signal in order last value, recent mean, overall median, median by recent bit, median by pair. |
| `first_change`, `sensitivity` | Separate electrical and magnetic timing comparison, using the first nonzero sample at a pulse instead of the full code. |

In `groups` the means weight the component tables equally. Error counts add rows. The order for a forecast is mean log loss, mean squared error, pooled error counts and number of ties. For a code, the order is numbers of tables with four distinct reports, distinct occupied reports, no change of optimal loss, recoverable pair probabilities, then counts by tie rule for action lookup and threshold, and the mean change in optimal loss. The two entries of `beats_singles` require a win over both singles and then over both and the rate. For `pair_gain_lost` require a win over the stated baseline and then either a tie or loss under pooling in the first entry and a strict loss under pooling in the second.

## Which distinctions survive storage?

**What the MRI test can show.** [Wakeman and Henson, MRI acquisition](https://doi.org/10.1038/sdata.2015.1) used a three-tesla scanner. We checked the [metadata for 45 functional runs and five structural scans](face-task/INPUTS.sha256). Functional echo-planar imaging gave one volume every two seconds, with a 30 ms echo time. The two readings summarize different boxes **in the same acquisition**. They do not compare two pulse sequences. The structural scan used magnetization-prepared rapid gradient echo (MPRAGE). Only its grid size entered the constant-input control. The original paper also describes multi-echo acquisitions. We did not fit a tissue parameter such as the longitudinal relaxation time $T_1$. This experiment gives no result about quantitative mapping or seven-tesla imaging.

**What did pid-rs enable?** No new theorem was required to fit or rank these forecasts. [MGW](https://arxiv.org/abs/2002.03356v5) supplies the event that matches either input. Adding one count per outcome is a separate choice. [G3 and G4](../../../MATHEMATICAL_RESULTS_GUIDE_CURRENT.md#what-does-an-extra-observation-buy) give the classical log-loss comparison. [G13](../../../README.md#2-what-must-a-controller-retain) shows in constructed populations why a detailed list of local contributions can fail to determine decision cost when outcome names are missing. It directs attention to which inputs share a code. The comparison below keeps the outcome names and tests the actual codes. No assumption that the constructed populations describe these people is needed.

**An example with all the counts.** Use functional MRI for person 04. Read the [row labelled `f4ra`](face-task/counts.json). In the order 00, 01, 10, 11 the training counts (scrambled, intact) are $(84,170),(8,11),(8,11),(78,175)$. Both middle inputs give the fitted pair probability $(11+1)/(8+11+2)=4/7$. Matching either input omits only the opposite input. Both middle reports therefore give $(170+11+175+1)/(254+19+253+2)=119/176$. The outer reports are $193/294$ and $198/293$. A lookup can recover all four fitted probabilities.

On the same ordered inputs, the later counts are $(49,84),(2,7),(4,6),(35,83)$. The middle rates are now $7/9$ and $6/10$. The best single rate for the merged group is $13/19$. Replacing two rates by one increases the minimum mean log loss over the 270 later presentations by

$$
\frac{2\ln[(2/9)/(6/19)]+7\ln[(7/9)/(13/19)]
+4\ln[(4/10)/(6/19)]+6\ln[(6/10)/(13/19)]}{270}
\approx 0.001304\ \text{nats}.
$$

This calculation fits and scores each rate on the same later counts. It measures the distinctions retained on that table. It cannot estimate a gain on a new visit. The fitted forecast, the later rates and the binary actions answer three separate questions.

**The comparison changes with the predictor.** Give each person weight one fifth. Use later runs, the response window and all eligible presentations. Count a win only for strictly smaller mean log loss. The fitted pair pools exact matches. The either rule counts a row once when one or both readings match.

| Visit | Pair beats both singles | Either beats both singles | Either beats pair | Either beats all five alternatives |
|---|---|---|---|---|
| EEG and MEG | 04 | 02, 03 | 02, 03 | 02, 03 |
| Functional MRI | None | 02, 03, 05 | All five | 02, 05 |

The other rules use the rate, the first reading, the second reading, the exact pair and the fitted bit. The last rule selects one of eight partitions by its training likelihood. In functional MRI the either rule gave mean loss 0.637363 nats. The better single averaged 0.637411 and the exact pair 0.639817. All six rules nevertheless made the same 454 errors in 1,356 presentations. In EEG and MEG the pair had the smaller mean loss, 0.621546 against 0.624495. The same people contributed to both visits. These are exploratory comparisons of fitted rules. They give no evidence of a universal advantage for a PID or a scanner.

## How much does that conclusion depend on the comparison?

Count people for whom the pair had lower log loss than each single reading
separately. For each column, use the same time and inclusion rule for fitting
and scoring. There are five people in each entry. The four columns reuse
those people. They do not give four independent replications.

| Visit | Response, all | Response, first presentation | Earlier, all | Earlier, first presentation |
|---|---:|---:|---:|---:|
| EEG and MEG | 1 | 3 | 0 | 1 |
| Functional MRI | 0 | 0 | 1 | 1 |

The last one is person 02. The mean across people does not tell us who
won. In that column, the pair has **higher** loss on average than either
single. For person 02 the pair has **lower** loss, about 0.630433 against
0.630933 and 0.634279 nats per presentation. The
[correction](REVIEW.md#checking-the-printed-wins) explains how a zero
entered a draft. The main comparison uses the first column.

Run `python3 -IBS audit/research/recorded-imaging/printed.py` from the
project root and repeat with `-OIBS`. The [calculation](printed.py)
checks all eight rows in the [results guide](../../../MATHEMATICAL_RESULTS_GUIDE_CURRENT.md#what-changes-with-time-or-repeated-pictures)
and the fish counts. It uses exact products to decide wins before rounding.
Moving to the first nonzero sample in the EEG and MEG recordings changes
the last count in that row from one to two. The response counts are stable
under that change. These controls matter because a difference in prediction
loss before a picture need not reflect a response to that picture.

## Rust implementation and computational cost

These scripts are for offline analysis. They add no estimator to the public API. The [safe Rust reader](read.rs) calls the stable categorical `discrete_sxpid2` in `pid_core` with default features on three binary integer columns with $n$ equal-weight rows. The study caps $n$ at 5,000. The client rejects larger or empty tables and nonbinary labels in the output. The library sorts the expanded rows in order $n\log(n+1)$ comparisons. Event scans take at most order $s^2$ work for $s\le8$ occupied triples here. Storage for the columns is linear in $n$. The comparison process stops on timeout after 180 seconds and on incomplete output. No library runtime measurement is claimed.

[Python](compare.py) fits each rule from counts, calculates exact probability products, checks the empirical identities and compares the three mutual informations and every occupied local and mean component with Rust. The tolerance for the latter is $10^{-11}$ nats. The numerator and denominator sizes in the exact comparison can grow with sample size. [A second implementation](direct.py) expands the rows and compares probabilities, products, scores, identities, code classes, signs and group totals. Both use the same recordings. There are no independent new measurements here. The cost of the analysis includes the raw data. Memory for the human signals grows with the largest selected run, the selected channel count and the number of samples. The fish extraction reads 16 data chunks. No resampling, fitted density or online control loop occurs.

## Repeat the comparisons without downloading scans

Start in a complete clone of pid-rs at the exact study revision. Use a new absolute directory path `OUT` with an existing parent. Use CPython 3.13.7 and the standard library, Git, tar and Rust 1.99.1. The recorded machine used 64-bit Apple silicon. The Cargo cache must already have the locked dependencies of `pid-core`. If necessary use `cargo fetch --locked` in a separate export of the specified library revision. Rust must select the recorded toolchain in the shell. The [build procedure](../partition-agreement/build-readers.py) checks the source archive of `9ccb3580bcafa63f6982a08f8669efddb6b0585a`, its lockfile, the Cargo profile and the actual library file. It compiles the library and four clients in the new directory. It does not install a package.

```sh
set -eu
S="$PWD/audit/research/recorded-imaging"
python3 -IBS "$S/../partition-agreement/build-readers.py" "$PWD" "$OUT"
for mode in IBS OIBS
do
    profile=debug
    if test "$mode" = OIBS
    then profile=release
    fi
    reader="$OUT/recorded-imaging-$profile"
    for study in zebrafish face-task
    do
        python3 -"$mode" "$S/compare.py" "$study" --rust "$reader"
        python3 -"$mode" "$S/direct.py" "$study" "$S/$study/results.json"
    done
    python3 -"$mode" "$S/check.py" --rust "$reader"
    python3 -"$mode" "$S/figures/draw.py"
done
```

Expect 64 fish comparisons and 40 human comparisons. The additional timing fits and constant controls give 128 and 180 tables in total for fish and human, respectively. Expect 897 and 1,199 occupied cells. The [negative tests](check.py) require 105 specific rejections, including seven from each compiled reader tested. The [figure check](figures/draw.py) reads the corresponding two counts and two results files. It checks fitted probabilities and recomputes the signed averages and gains from counts before comparing the actual SVG bytes. A redraw does not extract new recordings. The [coverage review](REVIEW.md#what-a-successful-comparison-missed) explains why an earlier check could skip a table and still reproduce the scores.

## Repeat from recorded data

**Zebrafish.** Credit Jan-Matthis Lueckmann and colleagues, [ZAPBench](https://arxiv.org/abs/2503.02618v1), [traces release](https://zapbench-release.storage.googleapis.com/volumes/README.html), [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Changes include averaging groups of 64, splitting time, thresholding, selecting histories and computing forecasts, counts, scores and diagrams. This is a different task from their benchmark. See the [first plan](zebrafish/protocol.md), [amendment](zebrafish/protocol-2.md) and [input hashes](zebrafish/INPUTS.sha256). Continue in the same shell after the local comparison above. Use curl and shasum. Each download pass reads about 16 MiB. Stop if a source changes.

```sh
link=https://zapbench-release.storage.googleapis.com/volumes/20240930/traces
for pass in a b
do
    folder="$OUT/raw-$pass"
    mkdir "$folder"
    for i in zarr.json 0 1 2 3 4 5 6 7 8 9 10 11 12 13 14 15
    do
        part=c/$i/0
        if test "$i" = zarr.json
        then part=$i
        fi
        mkdir -p "$folder/$(dirname "$part")"
        curl -fsSL --retry 2 --max-time 60 "$link/$part" -o "$folder/$part"
    done
    (cd "$folder" && shasum -a 256 -c "$S/zebrafish/INPUTS.sha256")
done
for mode in IBS OIBS
do
    python3 -"$mode" "$S/zebrafish/recount.py" "$OUT/raw-a" "$OUT/raw-b" > "$OUT/fish-$mode"
    cmp "$OUT/fish-$mode" "$S/zebrafish/counts.json"
done
```

**Human recordings.** Credit Daniel G. Wakeman and Richard N. Henson, [original study](https://doi.org/10.1038/sdata.2015.1) and [OpenNeuro ds000117 version 2.0.0](https://doi.org/10.18112/openneuro.ds000117.v2.0.0), CC0. We selected five participant identifiers and derived trial counts, timing checks, geometric summaries and evaluation scores. The [retrieval program](face-task/fetch.py) reads metadata from [this revision](https://github.com/OpenNeuroDatasets/ds000117/tree/74fb8db3352f0cf425f11ebeba6c7a2aa1974c0e), resolves the file references and checks [all 300 files](face-task/INPUTS.sha256). Allow about 26 GB plus working space. Use local storage suitable for participant data. Keep the recordings outside this repository.

The version list [req.in](face-task/req.in) names direct dependencies. The [hash lock](face-task/lock1.txt) covers the installations used for extraction. Use uv 0.11.28 and Python 3.13.7. No random generator is involved. Keep the numerical libraries on one thread. Use a fresh output directory for each extraction. A failed transfer may leave a partial file. Verify against the manifest and fetch that file again in a clean location. Never change the expected hash to accept a different input.

```sh
F="$S/face-task"
uv venv --python 3.13.7 "$OUT/env"
E="$OUT/env/bin/python"
uv pip sync --python "$E" --require-hashes "$F/lock1.txt"
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1
"$E" -IB "$F/fetch.py" download "$OUT/store" > "$OUT/fetched"
cmp "$F/INPUTS.sha256" "$OUT/fetched"
for mode in IB OIB
do
    "$E" -"$mode" "$F/fetch.py" verify "$OUT/store" > "$OUT/verified-$mode"
    cmp "$F/INPUTS.sha256" "$OUT/verified-$mode"
    "$E" -"$mode" "$F/check.py" --history "$OUT/store"
    "$E" -"$mode" "$F/triggers.py" "$OUT/store" > "$OUT/timing-$mode"
    cmp "$F/triggers.json" "$OUT/timing-$mode"
    "$E" -"$mode" "$F/extract.py" "$OUT/store" "$OUT/scan-$mode"
    cmp "$F/counts.json" "$OUT/scan-$mode/counts.json"
    cmp "$F/geometry.json" "$OUT/scan-$mode/geometry.json"
done
```

The [timing and extraction controls](face-task/check.py) require 42 rejections and 8,450 cutoff comparisons in each mode. They also test the original failed rule on actual data when `--history` is supplied. [Review the sequence of changes](REVIEW.md) before interpreting the results. Library, platform or data changes call for a new comparison with full diagnostics. Keep the earlier files and rerun the analysis under a new revision before updating any number.
