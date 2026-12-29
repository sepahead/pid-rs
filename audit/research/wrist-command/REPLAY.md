# Reproduce the command recovery study

Sepehr Mahmoudian · 29 December 2026. Cite the exact commit of this study. [Question, definitions and proofs](RESULTS.md) · [Review](REVIEW.md) · [Software citation](../../../CITATION.cff)

The study asks when a reduced table still determines a requested acceleration. Run the checks separately. A plot rebuilt from a table does not show that the simulator ran. A successful replay of saved proof text does not show that a theorem prover ran.

The [complete calculation](../../../output/pdf/mathematical-results-guide-current.pdf#page=246) is on pages 246–268 of the current guide. The online article and those pages use the same source. The [two-world study](FEEDBACK.md) has [separate replay instructions](#repeat-the-two-world-comparison).

## Start with the retained observations

Use this study directory as the working directory. Use CPython 3.11.15 for the driver. On a clean checkout the first two commands below need only its standard library. The flags isolate imports, disable bytecode output and omit site packages. The second command also removes Python assertions. No assertion is needed for acceptance.

```sh
python3 -IBS check.py
python3 -OIBS check.py
```

[The driver](check.py) reads [the file list](files.sha256) before and after the checks. It also checks the shared [drawing helper](../symmetric-response/figures/draw.py). The file hashes locate the inputs of this revision. They cannot establish provenance by themselves. Check the revision separately. The 61 study inputs and the separate drawing helper include the new partial recovery checks. The following table maps scientific questions to the programs and outputs. The driver requires the expected objects and rejection cases. It stops on a mismatch.

| Question | Program | Stored data for comparison |
|---|---|---|
| Which cells fired? | [Plan, run and transcript reader](runs.py) | [Study design](packet.json), [observations](observations.json) |
| Could the cell model give these times? | [Integer interval calculation](trains.py) | [Totals and timing boundaries](totals.json) |
| Can a report have two commands? | [Decoder and enumeration](decision.py) | [All methods](results.json), [Rust output](Rust.txt) |
| Can the reader reject or fill a missing value? | [Policy tests](practical.py) | [Design](practice.json), [checks](practical.json) |
| Can old entries alone cause a collision? | [Search](search.rs), [simulator controls](lag.py) | [Search plan](lag.json), [screen result](Screen.txt) |
| How much can the reader recover without extra bits? | [Second enumeration](boundary.py) and [boundary proof driver](limits.py) | [Scope](boundaries.json), [counts](boundary.json), [statements](BoundaryChecks.lean), [solver inputs](limits.smt2) |
| How small can the label be on these recordings? | [Graph calculation](scope.py), [second construction](certificates.py) | [Design](scope.json), [assignments](classes.json), [conflicting pairs](witnesses.json) |
| Did the recording reader keep the right rows? | [Export comparison](export_cost.py) | [Individual elapsed times](measurements.json) |
| What did the proof tools check? | [Proof driver](proof.py), [integer constraints](constraints.py) | [Declarations](ProjectionChecks.lean), [policies](PolicyChecks.lean), [negative examples](controls.json), [policy examples](policy-controls.json) |
| What values appear in the figures? | [Draw the diagrams](figures/draw.py) | [Record example](figures/wrist-record.svg), [label requirements](figures/wrist-labels.svg), [rejection counts](figures/wrist-rejection.svg) |

The driver recomputes 3,245,385 assignments for the 561 pairs, 1,535,988 for the 186 pairs and 198,192 for the 24 observed pairs. Each sum covers several labels or policies on the same inputs. Do not count them as independent observations. The default commands check the retained solver inputs, proof records, Rust output and timing arithmetic. The next steps run the external programs.

## Check the recovery code

The rule assumes a **complete** set of possible original rows and one changed group. Use [the corrected driver](check.py) on this revision. It runs [the report comparison](report_tests.py) with the same Python flags. To run just that comparison use `python3 -IBS report_tests.py` and `python3 -OIBS report_tests.py` here. Both commands must print the following two lines.

```text
186 491475 125796 6000
561 328450 271566 23255
```

Column one counts possible clean input pairs. Columns two to four count reports with zero, one and two possible commands. For each support the last three counts sum to 623,271. Generate every permitted change for every clean pair. At the position of each resulting report, mark the bit indexed by the original command. A repeated explanation of the same command sets the same bit. Compare these marks with the answers of the four-field reader and the five-field reader with label zero. Test the final command on each unique case. Demand the documented refusal in **each** impossible or ambiguous case. Count received tuples, not replacement assignments.

The two Python readers take a nonempty finite collection of original rows. A row is a list or tuple of four or five nonnegative integers. The field sizes in order are 51, 11, 11, 101 and the declared number of labels for the optional field. Each original row must have equal drive copies and the correct command. For a fixed input pair the label must be deterministic. The report to check is a tuple of the same size within these ranges. Its fields can disagree. `Decoder.recover` raises `ValueError` for ambiguity or impossibility. `Partial.choose` returns `None` for ambiguity and raises `ValueError` for impossibility. A malformed field is an error. Empty tables and empty collections of tests are errors. A test of the empty subset of fields is valid. It can determine the target only when the target is constant.

An iterator can deliver rows one at a time. A second traversal can then see no rows. The [earlier implementation](reader-attempts.json) could give a wrong command on this input. The [correction](reader-update.txt) copies each row on arrival. It also saves the groups of fields, including their contents. The input must terminate, fit memory and include every allowed pair. The reader cannot infer a missing case. The tests include lists, tuples, sets, reversed input, a generator, a filter, a reused buffer and an empty stream. Sets preserve possible answers but collapse duplicate rows. Use a sequence with repetitions for an empirical mean.

[The extra Lean checks](../result-map/decisions/REPLAY.md) have a separate driver. They cover the 31-label minimum when both inputs are available and the exact list tests for returning a command. They do not prove Python behavior. Run them in addition to the commands here.

### Reconstruct the rejected version for comparison

The [input](iterator-plan.md), [numerical](numeric-plan.md) and [return-value](return-plan.md) records describe the changes. The test scripts and pre-correction results are in [the earlier record](reader-attempts.json). To recover the earlier sources for inspection, copy `decision.py`, `boundary.py` and `reader-update.txt` to a new empty directory outside any repository. There run `git apply -R --unidiff-zero reader-update.txt`. The two file digests must match [the input record](iterator-plan.md). The earlier driver and input list are stored as text. No recorded failure is a current acceptance test. Do not mix the earlier files with the corrected study.

The first exploratory script stopped with a type error when it asked for the length of an iterator. The second caught this exception and completed the remaining checks. The fifth probe changes a return value temporarily. It is an adverse test, never a production implementation. To test the corrected code, [the current comparison](report_tests.py) injects a wrong value and a guess on an ambiguous input. It requires the two specified failures. It restores the real function in a `finally` block. The ordinary and altered cases are checked separately.

## How to read the data

Each key in `observations.json` starts with a NEST version. The final two digits 00 through 09 name the ten 64-step schedules. The single-step names instead give the desired normalized input pair. Each entry contains the following arrays.

- `currents_pa` lists base current in picoamperes for drive neurons 0 and 1, brake neurons 0 and 1, then trim neuron 0. `feedback_pa` gives the adjustments for the two neural simulators at each step. The first adjustment applies to both drive cells. The second covers brake and trim.
- `spike_steps` gives the completed spikes per cell, in the same order. Multiply each timestamp by 0.1 milliseconds. Count only those strictly after the previous completed endpoint and at or before the new one. The first endpoint is 19 milliseconds. The rest are 20 milliseconds apart.
- `ticks` gives the seven columns in order. The first three count the two drive cells separately and the two brake cells together. The next three give the limited negative contribution in tenths of a metre per second squared and the limited east and west counts of drive neuron 1. The last is the request in tenths of a metre per second squared plus 50. See the [ordered calculation](RESULTS.md#from-spikes-to-the-integer-in-the-table).

`limited`, `broad` and `observed` in `results.json` identify the cell model, the wider range and the ten long runs. `weighted_rows` includes repetitions. `distinct_pairs` omits them. `symbols` is the size allowed for an extra label. `used` counts labels actually occupied. `raw5` and `raw6` retain the lowest five and six bits. `rank31` and `rank32` keep the rank modulo 31 and 32. `reserve` uses a separate label for the maximum. `absent` uses a constant. `sign` encodes negative, zero or positive acceleration. `copy` retains the whole command. `mod51` takes a plain remainder, including at the maximum. `rank` retains every possible rank.

For each family of matches the file gives the number of conflicting queries and the mean informative, misinformative and shared values, target entropy and log loss in nats. The numerical labels use categorical shared exclusions of [Makkeh, Gutknecht and Wibral](https://arxiv.org/abs/2002.03356v5). A different family can give a different loss. `known_group` tests an identified location. `recover` tests an unknown location. `one_field` and `two_fields` allow replacement anywhere up to those field counts. `no_west` always removes the west field. `linked_request_and_label` also permits both copies to fail together. `replacements` counts assignments by the four named groups. `same_run_stale` copies a whole group from one earlier step. `mask` lists the working subsets of the original seven bits as integers. Bit zero denotes the least significant bit.

## Prepare immutable sources for the executable checks

Set `PID_REPO`, `CREBAIN_REPO` and `NCP_REPO` to absolute paths of local Git clones of [pid-rs](https://github.com/sepahead/pid-rs), [CREBAIN](https://github.com/sepahead/crebain) and the [Neuro-Cybernetic Protocol](https://github.com/sepahead/NCP). The following example uses a new directory. Keep the study itself at the revision you want to test. The separate pid-rs archive supplies the **library** at the time of the experiment.

```sh
set -eu
work=$(mktemp -d)
work=$(cd "$work" && pwd -P)
pid=ffb2168bca9fc6683349d9621639403dee51800f
sim=89ef72fe93ef155a39794dee6f580e0a23848308
reader=9e72281f0f6dd298504c757b8b61243d8f93b325
protocol=52716db0f7448b1caf7ddc1bb9ddd788d34f69a0
extract_revision() {
    mkdir "$work/$3"
    git -C "$1" archive --format=tar "$2" > "$work/$3.tar"
    test "$(git get-tar-commit-id < "$work/$3.tar")" = "$2"
    tar -xf "$work/$3.tar" -C "$work/$3"
}
extract_revision "$PID_REPO" "$pid" library
extract_revision "$CREBAIN_REPO" "$sim" simulation
extract_revision "$CREBAIN_REPO" "$reader" reader
git clone --no-checkout --no-local "$NCP_REPO" "$work/protocol"
git -C "$work/protocol" checkout --detach "$protocol"
export CREBAIN_NCP_PYTHON="$work/protocol/python"
export CARGO_BUILD_JOBS=2 RAYON_NUM_THREADS=2
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1
export VECLIB_MAXIMUM_THREADS=1 NUMEXPR_NUM_THREADS=1
export PYNEST_QUIET=1 PYTHONDONTWRITEBYTECODE=1 MPLBACKEND=Agg
```

The protocol's software development kit must be a clean checkout at the stated commit. The driver checks this separately. The simulation files and the export reader have their own digest checks. The protocol is a pinned input. It is not modified by these tests.

## Rebuild the clients and execute the formal checks

The replay used Rust and Cargo 1.91.1, the committed Cargo lockfile, Lean 4.33.0 with its standard library, Z3 4.16.0 and cvc5 1.4.2 (revision `282d5e0`). Use a prepared cache for Rust packages. Set `LEAN_BIN` to the absolute directory containing `lean` and `leanchecker`. Set `Z3` and `CVC5` to the absolute executable names. The driver requires the versions in [the proof script](proof.py) and rejects compiler overrides. On a fresh machine install those releases and load the Cargo cache **before** the offline checks.

```sh
export RUSTUP_TOOLCHAIN=1.91.1
cargo fetch --locked --manifest-path "$work/library/Cargo.toml"
unset LEAN_PATH
for flags in -IBS -OIBS
do
    python3 "$flags" check.py --compiled "$work/library" \
        --formal "$LEAN_BIN" "$Z3" "$CVC5"
done
```

- `--compiled` verifies 112 source paths in the pinned archive. It builds the library with no default features in a new target directory. It links [the comparison client](compare.rs) from the Cargo artifact messages. Each integer count must match. Every reported logarithmic value must be finite and within the tolerance in [the results](RESULTS.md#rust-implementation-and-computational-cost). The driver also reports whether the entire text matches. Binary64 means can vary in their last digits across platforms. Four tests of [the approximate search](search.rs) and the full search run with overflow checks enabled. The search must match the development trajectories for the checked counts, commands and feedback.
- `--formal` starts in a new directory. It builds the [definitions](ProjectionModel.lean), [proofs](ProjectionProof.lean) and [consumers of the exact types](ProjectionChecks.lean). It does the same for [the policy definitions](PolicyModel.lean), [proofs](PolicyProof.lean) and [consumers](PolicyChecks.lean). The stock Lean commands use `--trust=0` and treat warnings as errors. The driver compares printed terms and their transitive axiom reports with [13 terms](Terms.txt), [four policy terms](PolicyTerms.txt), [their dependencies](Axioms.txt) and [policy dependencies](PolicyAxioms.txt). Only propositional extensionality, classical choice and quotient soundness are allowed in the named results.
- There are 11 pairs of small true and false examples and four more for the policies. Positive examples must compile. Each negative one must fail for the specified reason at the expected line. Compare [the rejection diagnostics](Rejected.txt) and [policy rejections](PolicyRejected.txt). Missing diagnostics, extra errors or a timeout fail this check. These examples challenge definitions and boundaries. They do not prove the general statements.
- `leanchecker --fresh --verbose AllChecks` imports the joint module with the positive examples and both sets of type checks. The [stock loader](https://github.com/leanprover/lean4/blob/d8b18978322de05a8f3dba51ef03cf5461676c17/src/LeanChecker.lean#L36-L38) passes the imported constant map to replay in an empty environment. [Lean replay](https://github.com/leanprover/lean4/blob/d8b18978322de05a8f3dba51ef03cf5461676c17/src/Lean/Replay.lean) checks safe declarations, accepts axiom declarations as axioms and skips unsafe and partial definitions. The loader, compiled standard library, executable and kernel remain trusted. The axiom review concerns the named mathematical results. The command does not prove that the simulator implements these hypotheses.
- Z3 and cvc5 each solve 17 integer questions, including the time boundaries, two support choices and a joint error. A second run includes the previously excluded left endpoint. Six spaced spikes can then fit at positions 0, 40, 80, 120, 160 and 200. Only this one expected answer may change. The [second graph construction](certificates.py) makes nine further decisions per solver. For each of three graphs, one fewer label must fail, the supplied labeling must work, and merging two conflicting labels must fail. The two solvers share their input formulas. Their decisions do not certify the translation into those formulas.

The [boundary checks](limits.py) add seven named statements. They cover the two tests for a possible command, exact selection when one answer remains, the simpler rule using unequal copies, a two-input construction and lower bound, a witness that its label cannot depend on the command alone, and a witness for the integer envelope. They use the same imported model, [the additional definitions](BoundaryModel.lean), [proofs](BoundaryProof.lean) and [type consumers](BoundaryChecks.lean). Check their [terms](BoundaryTerms.txt), [axiom lists](BoundaryAxioms.txt), [seven extra pairs](boundary-controls.json) and [false diagnostics](BoundaryRejected.txt). A separate command replays the combined boundary module and positive examples from an empty environment. In addition, both solvers run [seven further queries](limits.smt2). Reducing the first label modulus from 51 to 50 must make the first conflict attainable and leave the six other answers unchanged.

In total these are 24 named Lean statements and 22 pairs of small examples. The two solvers each answer 33 main questions plus the modified controls. These counts describe work on this example. They are separate from the number of entries in the project reading guide. Source identities and exact outputs in the drivers prevent an earlier or incomplete proof log from satisfying the full run.

The formal tools used on macOS with an Arm processor had these SHA-256 file digests. A different platform can require different executables. Record that distinction even if its mathematical results match.

| File | SHA-256 |
|---|---|
| Lean | `1b370cfcbf44e80d1b004ab1b1ab9a4c73951f9f7c242140bcff9bc577576554` |
| Lean checker | `257f505f8241ab595c6b557d661fd832dbdace6839ab35d9d1600b3dcbce5880` |
| Z3 | `edae32f9e37ea4b5bb35310d72f0e352d0dc07626cac4e9e30bc1ea9a5bc8efb` |
| cvc5 | `74a9c8ab076ed0dbced2aef27de675846e4a8937e3f3d49125721f2d91bdcf4d` |

## Recreate the recordings

NEST is the neural simulator. CREBAIN supplies the simulated bodies. The versions are paired executions of the same schedules. Each uses two local NEST processes with one thread per kernel, simulation resolution 0.1 milliseconds and kernel seed 1. There are two route workers. All sessions use pipes. There is no physical command output.

The recorded package lists are for macOS on Arm. The NEST 3.10.0 installation used [these conda-forge packages](nest310-macos-arm64.txt) with Python 3.14.10. For NEST 3.11.0 use [these wheel hashes](nest311-macos-arm64.txt) with a fresh virtual environment from CPython 3.11.15. Set `PY311` to that base interpreter. Record any change of installation. A fresh setup may need network access for the listed packages. The runs use local files only.

```sh
conda create -y --prefix "$work/310" --file nest310-macos-arm64.txt
"$PY311" -IB -m venv "$work/311"
p310="$work/310/bin/python"
p311="$work/311/bin/python"
"$p311" -IB -m pip install --only-binary=:all: --require-hashes \
    -r nest311-macos-arm64.txt
app="$work/simulation"
export CARGO_TARGET_DIR="$work/body-build"
cargo build --manifest-path "$app/src-tauri/crates/ncp-simulation/Cargo.toml" \
    --locked --release --bins
body="$CARGO_TARGET_DIR/release/crebain-ncp-simulation"
shasum -a 256 "$body"
"$p311" -IB runs.py run "$app" "$work/live" --body "$body" \
    --engines "$p310" "$p311" > "$work/observations.json"
cmp observations.json "$work/observations.json"
"$p311" -OIB runs.py read "$app" "$work/live" > "$work/reread.json"
cmp observations.json "$work/reread.json"
```

Compare the executable digest with `body_sha256` in [the input record](packet.json). The live driver prints the observed digest. A different binary makes a new implementation comparison. The driver checks the expected Python and NEST versions and defaults. It validates each recording, checks the roles and step count, recounts the spikes by source and compares each reduction with the body request and journal. It requires the complete roster and distinct session identifiers. It then compares each pair of versions. Recording identifiers and file digests can change. The stable observations exclude them. For the original 392-run recording set the sorted file table digest printed by the driver was `26be6309e9136bf05caed57e2330c486699e381d9d57326331972dfa95bdb4a8`. The [repeat protocol](repeat.json) specifies what must agree in a fresh installation. On repeating with the two newly installed environments, the file table digest was `9cec77b77553508c060c123018902395e449d95b560e43f85a91dad29349db84`. The projection had the same bytes in both experiments and on optimized readback. Its SHA-256 digest was `311e6cbcb83478faee1050baa56e8e155e71eb3472faa762d136836af02cb0ce`.

The first five long schedules use the five current vectors in `packet.json`. For each of the next five, construct a separate Python `random.Random` instance with seed 20261228 through 20261232. Take five successive equally spaced draws from 0 through 2000 in steps of 100 picoamperes. The integers are seeds, not calendar dates. The [second implementation](trains.py) draws from 0 through 20 first and then multiplies by 100. It checks all planned currents, counts and spike times by integer intervals. A threshold inside an uncertain interval fails the comparison. The single-step plans are a complete enumeration, without sampling. Do not remove a failed case or replace a seed.

## Try the adverse cases and check the table

Use new output directories. The supplementary simulations are separate from the 392 main ones. The first pair below repeats five long control schedules per version. The next tests change the first source response after decoding in the test process and the second journal entry of a separate saved run. No physical or remote system receives a command.

```sh
"$p311" -IB lag.py run "$work/control" --app "$app" --body "$body" \
    --engines "$p310" "$p311"
"$p311" -OIB lag.py read "$work/control" --app "$app"
for flags in -IB -OIB
do
    "$p311" "$flags" practical.py live "$app" "$work/step310$flags" \
        "$p310" "$body" 3.10.0
    "$p311" "$flags" practical.py live "$app" "$work/step311$flags" \
        "$p311" "$body" 3.11.0
    "$p311" "$flags" export_cost.py all "$work/reader" "$work/live" \
        > "$work/rows$flags.json"
done
cmp "$work/rows-IB.json" "$work/rows-OIB.json"
"$p311" -IBS - "$work/rows-IB.json" <<'PY'
import json
from pathlib import Path
import sys
actual = json.loads(Path(sys.argv[1]).read_bytes())
expected = {"tables": 392, "ticks": 1652, "rows": 8260,
            "contributions": 16520, "clips": 1494}
if actual != expected:
    raise ValueError(actual)
print(actual)
PY
```

Require the exact counts in [the repeat protocol](repeat.json). The original run of the export check used the published reader on the initial recordings. The reader does not launch a new simulation. For elapsed times, reserve the machine and run the following separately from other tests.

```sh
"$p311" -IB export_cost.py measure "$work/reader" "$work/live" \
    > "$work/new-times.json"
"$p311" -IBS export_cost.py read "$work/new-times.json"
"$p311" -OIBS export_cost.py read measurements.json
```

For the first schedule in each release the script makes an extra unmeasured pass. It checks all files against their complete reports. The timer wraps each function call and uses the monotonic performance clock in nanoseconds. The operation order cycles through six permutations by release index, run index and repetition. Five timed repetitions cannot cover all six orders for one file. Divide the sum of the 50 observations per operation and release by 50 and by one million to get milliseconds. The checks reject impossible times, a missing repetition and a changed order. Exact times are not expected to repeat.

## Recreate each diagram

The three command-recovery diagrams use [one script](figures/draw.py) and the standard library. Run `python3 -IBS figures/draw.py` to compare the drawings with the stored files. Use `python3 -IBS figures/draw.py --write` in a copy to redraw them. Then follow the [reader rendering procedure](../../../reading/reproduction.md) for the web images and the print edition.

- `wrist-record.svg` takes the first three steps from both releases in the [observation file](observations.json). It constructs the alternatives and compares them with the [command table](classes.json). A [separate check](practical.json) records the same example.
- `wrist-labels.svg` computes both command examples and their ranks from the [single-step observations](observations.json). It also uses the [trajectory labels](classes.json), [pair totals](totals.json) and [code comparisons](results.json). The proof of the two general minima is in [the article](RESULTS.md#exactly-how-many-labels) and [the Lean source](ProjectionProof.lean).

- `wrist-rejection.svg` uses [the decision comparison](boundary.json) and checks the minima against [the original lag results](results.json). Each bar divides the number of rejected assignments by the total number of assignments in that column.

A match of the vector image bytes does not check the installed fonts, the light and dark web views or the legibility of printed text. Inspect each output. Record the command, versions, exit status, any missing data and the exact revision with new results. Preserve different observations as a new calculation.

## Repeat the two-world comparison

[Read the full result](FEEDBACK.md) · [Guide pages 306–325](../../../output/pdf/mathematical-results-guide-current.pdf#page=306) · [Study decisions](REVIEW.md#two-worlds) · [Answer table](worlds.json)

Use the commands in [the source setup](#prepare-immutable-sources-for-the-executable-checks)
and [the simulation setup](#recreate-the-recordings). Work from the directory
containing this document. Keep the script and [file list](files.sha256) from
the same publication revision. For new calculations use the local executable
paths `p310`, `p311` and `body` defined above. Use empty output directories.
The input data need no additional Python packages. The current list has 78 inputs, including the 61 earlier ones. From a clean checkout run

```sh
python3 -IBS worlds.py --check
python3 -OIBS worlds.py --check
python3 -IBS test_worlds.py
python3 -OIBS test_worlds.py
python3 -IBS figures/draw_worlds.py
python3 -OIBS figures/draw_worlds.py
```

[The validation program](histories.py) reads the [3.10](returns-3.10.0.json)
and [3.11](returns-3.11.0.json) projections. Files are in sorted key order.
The key is the version, a two-digit input number and two switch digits.
Digit one keeps or drops east feedback and digit two does so for west.
A 1 means present. Each record contains the plan digest, five lists of
absolute spike times in tenths of a millisecond and 64 ordered rows.
The seven fields of each row are as follows.

1. Step from 1 to 64.
2. Five integer spike counts in drive, drive, brake, brake, trim order.
3. Nine requested accelerations in integer millimetres per second squared.
   Use alpha, bravo, charlie, each with axes x, y and z. Named fields are
   positions 0, 1, 3, 4 and 8, counting from zero.
4. Two current corrections in picoamperes, drive first. A numerical zero
   can come from either a disabled or an active return.
5. The new velocity estimates in metres per second on alpha x and charlie z.
6. Nine applied accelerations in metres per second squared, in request order.
7. Three true or false saturation indicators, one per drone.

The program checks time windows, sender order, individual and population
counts in recording replay, units, feedback, route identity, all additions
and unused axes. For the unmodified plan compare every event and command
projection with [the earlier study](observations.json). The input responses,
currents and commands are preserved without the transcript identifiers.
Run [the recorder](record_returns.py) for the full check of the actual
message fields, order, requests, replies and closed transcripts. A comparison
of stored numbers cannot replace that check.

```sh
extract_revision "$PID_REPO" c03972a37d57e4793e75eb251c0c9c32673d981b library-feedback
"$p311" -IB record_returns.py run "$app" "$work/switches" \
    --body "$body" --engines "$p310" "$p311" > "$work/recorded.json"
for opt in -IB -OIB
do
    "$p311" "$opt" record_returns.py read "$app" "$work/switches" > "$work/read.json"
    cmp "$work/recorded.json" "$work/read.json"
done
for opt in -IBS -OIBS
do
    "$p311" "$opt" split_returns.py "$work/recorded.json" "$work/files$opt"
    for version in 3.10.0 3.11.0
    do
        cmp "returns-$version.json" "$work/files$opt/returns-$version.json"
    done
    "$p311" "$opt" check.py --compiled "$work/library-feedback"
done
```

Use a distinct directory if the files exist. A changed binary, release or
projection needs a separate record. The original source, plan and observation
hashes are checked before the campaign. The program refuses a different
body binary in this exact comparison. To test a different build, record
the changed configuration and the corresponding test in a new revision.
Keep the existing observations. Recording identifiers can change. Matching
identifiers are not the test. The complete file-table digest of the local
80-run campaign was
`94fca729bdba2a6c04b5af97c658653302b56a1e6338f603f642954c63e64da4`.
The [two validated projections](split_returns.py) combine to the stable
canonical output of the run and both reads, SHA-256
`bf855cf47a5a1d1636d90c8072ed56741e49441902a24f870d2381cddda0a6c2`.
The compact public files are sufficient for the finite analysis. The
private transcripts are not included. Running the simulations creates
new transcripts.

**Optional earlier recording check.** With either complete parent
campaign supplied as `parent`, run
`"$p311" -IB record_returns.py parent "$app" "$parent"` and repeat
with `-OIB`. It checks all twenty 64-step runs in the supplied directory
and skips the separate single-step controls. Compare [the parent
driver](runs.py) on the full supplied campaign before using its subset.
The projection of twenty runs in the original comparison had SHA-256
`49752021554ab320fdf0afdb6985717c797aa0b2ebcf905fee9a377a3bb3e267`.

**How to read the output.** Each entry under `builds` in
[worlds.json](worlds.json) contains three tables.

* [destinations](destinations.py) groups the scheduled queries by the
  surviving fields. It compares all conflicting pairs with a direct lookup.
* [returns](changes.py) gives changes per input and the first step of
  a change in the other world. Rows under `traces` use the first five
  fields defined above. Changes in spike time, count, command and applied
  acceleration are different tests. `other-1` means the opposite link
  stays enabled. `other-0` means it stays disabled.
* [switches](switches.py) gives ordered triples of distinct records,
  wrong guesses and refusals. Use east, west and the two together.
  A history is the sequence of named requests through the given step.
  The six pairs are 11/01, 11/10, 11/00, 01/10, 01/00 and 10/00.
  `null` in a comparison means no difference through step 64. Products
  are numerator and denominator. For the cumulative quantities the order
  is east, west, joint, either. For the atoms it is shared, unique east,
  unique west, synergy. Take the natural log of a product, then divide by
  the number of cases, four for one input and forty for all ten.
  `E` and `W` in a choice give the world to record on inputs 00 to 09.

[The Rust client](histories.rs) processes one history at a time for each
of four settings. Its two constructed controls follow the 1,280 measured
tables. [The reader](rust_history.py) compares every labelled local value,
average and mutual information with the products, using decimal logarithms
with 60 significant figures and the [declared tolerance](rust-history-plan.md).
In the reference run the ordered client input and output had respective
SHA-256 values `9214787cc9f69eec6e0d46d0083ad338bc05f984dcdf59e7d3e111ad66e928f3`
and `4ffa2e15a97533754e7eaa66201a30a8ab16cf330c4f424c20602e440fb682cd`.
The binary64 text can depend on the platform. Keep the numerical checks.
The ordinary and optimized checks have the same acceptance tests.

**Figures.** [The drawing program](figures/draw_worlds.py) reads only
the two validated projections, plans and calculation with their local
dependencies. Add `--out PATH` to create three drawings in a new folder.
Compare them with [the feedback paths](figures/world-returns.svg),
[the settings](figures/switch-histories.svg) and [the first differing
commands](figures/earliest-fields.svg). Use the [publication instructions](../../../reading/reproduction.md)
for the web and print formats.
