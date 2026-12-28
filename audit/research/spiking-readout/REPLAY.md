# Reproduce the comparison of spike readouts

Sepehr Mahmoudian · 28 December 2026. Cite the exact project commit, [software](../../../CITATION.cff) and sources in [the study](RESULTS.md). Use a new directory for new recordings. Never replace a recorded input, failed trial or earlier executable digest.

A **readout** converts counts of simulated firings to actions. We tested fixed rules on common teacher paths and with their own feedback. Read the [design](PLAN.md) before interpreting the measurements. The [review](REVIEW.md) separates planned comparisons, later diagnostics, formal predicates and implementation tests.

The [complete calculation](../../../output/pdf/mathematical-results-guide-current.pdf#page=269) is on pages 269–305 of the current guide. The online article and those pages use the same source.

## Start with the numerical observations

Use the repository at the commit that contains these files. The replay program uses only the standard library for the retained data. Set `PY` to an absolute path to CPython 3.11.15. Run the following in a shell from the root of pid-rs. The recorded computer used macOS 26.5.1 on Arm hardware. Exact printed floating-point comparisons can depend on the platform and math library. Keep any difference.

```sh
set -eu
git rev-parse HEAD
PID_REPO=$(pwd -P)
cd audit/research/spiking-readout
work=$(mktemp -d)
work=$(cd "$work" && pwd -P)
printf '%s\n' "$work"
for flags in -IBS -OIBS
do
    "$PY" "$flags" check.py
done
```

`-I` isolates Python from user paths and environment variables, `-B` disables bytecode files and `-S` omits automatic site imports. `-O` enables optimization. An explicit error must still stop the run in the second mode. The [file list](files.sha256) binds the study data, plots, proof inputs, software and two package lists to [the check program](check.py). The program also changes each listed file separately in a temporary copy. It compares all training choices, fixed actions, kinematics, fitted error counts and figures. It checks the stored Rust and formal results. It does **not** launch a simulator, compiler or solver without additional steps.

### Read the public data

| File | Meaning |
|---|---|
| [Training observations](results/training.jsonl.xz) | 12 teacher episodes, each with 300 decisions |
| [Test observations](results/evaluation.jsonl.xz) | Three conditions, 13 policies and 12 starts, 468 episodes |
| [Training ranks](results/ranks.json) | All 224 settings, count tables, products by digest, printed scores, all tied permutations and error limits |
| [NEST 3.11 fit](results/frozen311.json) and [3.10 fit](results/frozen310.json) | Rules and majority lookup tables fixed before evaluation |
| [Numerical results](results/metrics.json) | All comparisons, per-start values, error matrices, key overlap and pairs with reversed order |
| [Counterexamples](results/adverse.json) | Fixed tables, test of cut points and rejection reasons |
| [Rust output](results/components.txt) | One line per table, with both target choices |
| [Original receipts](results/recordings.json) and [source repetition](results/replication.json) | Launch identities, ordered sessions, checks and digest of each corresponding numerical episode |

The compressed files contain one JavaScript Object Notation (JSON) object per line. Read them with `lzma` and `json`. The order is intentional. In the following snippet `e` is the first evaluation episode.

```sh
"$PY" -IBS - <<'PYTHON'
import json, lzma
with lzma.open("results/evaluation.jsonl.xz") as source:
    episodes = [json.loads(line) for line in source]
if len(episodes) != 468:
    raise ValueError("episode count")
e = episodes[0]
print(e["method"], e["condition"], e["x"], e["v"])
print(e["rows"][0], e["final"])
PYTHON
```

- `method` is the policy. `condition` is `clean`, `drop` or `mask` for no gap, sensor gap or controller gap. `x` and `v` are the initial east position in metres and velocity in metres per second. `rows` contains the 300 decisions in time order.
- In each row positions 0 and 1 are the estimate before the step in those units. Position 2 marks a newly created track with 0, a hidden prediction with −1 or no estimate with −2. At an ordinary update it gives the internal track number. An unavailable value is `null`. The first three entries of the observation are recorded before the controller masks anything. `final` gives these three entries after the last step.
- Position 3 contains eight spike counts in the scale and sign order in [the study](RESULTS.md#follow-one-command). Position 4 counts records seen but outside the completed window. Position 5 gives the requested acceleration in metres per second squared. Positions 6 and 7 give the true east position and velocity **after** the step. No controller reads these last two entries to make its choice.
- `events_sha256` identifies ordered sender and time pairs after a separate run of the same currents with a direct NEST recorder. It does not identify a complete stream sent by Engram. In the receipts the three session identifiers, request counts and transcript digests are in body, controller and neural order. Each `result` is the SHA-256 digest of one observation object serialized by [the canonical writer](model.py) with a final line break. SHA-256 is a file fingerprint. Byte comparisons assume that no collision occurred. They cannot establish the meaning of the bytes.
- In the scores, `bound`, `variation` and `pair` mean A, B and L of the study. `information` maximizes mutual information, `error` minimizes the best one-to-one error and `majority` allows repeated actions. `eight` looks up all counts. `mode` uses the most frequent teacher action. `zero`, `sign`, `observer`, `continuous` and `teacher` have their stated meanings in the [policy comparison](RESULTS.md#what-do-other-rules-do-on-the-same-starts). Each action matrix uses predicted rows and teacher columns, both in order −1, 0, +1. The array `nats` contains the sum of unique informative terms, variation of information and mutual information in that order. `products_sha256` uses the numerator and denominator of each reduced positive rational, written in lower-case hexadecimal and joined by one slash without a line break.
- `matched` uses only teacher trajectories. `physical` uses each policy's trajectories. `own_errors` compares a policy with the teacher evaluated on that policy's inputs. A continuous command has no three-action score. `skips` counts forced zeros, `with_spikes` the subset with counts, `carried_spikes` the sum of these counts. `rms` means root mean square position error per episode. In a pair comparison the first name comes first. `order` of −1, 0 or 1 means smaller, equal or larger loss. Mean error rates over classes give equal weight to all teacher classes present.

We retain one shared numerical projection only after comparing the bytes from the different runtimes. The separate session files, local paths and large work directories are outside this repository. For example, the original training and evaluation directories for NEST 3.11 contain 20,939,244 and 817,614,312 recorded episode bytes. The two compressed projections and receipts allow the scoring to be checked without those directories. To check the raw message sequence or individual innovations, create fresh recordings as described below. An innovation is measured position minus predicted position.

### Why the names of the tests matter

The [rejection record](receipt-controls.json) preserves a failure in an unpublished reader. Replace the first runtime's `checks.tests` by nineteen nulls. The old count was still 19. Replace the three lists of filter checks by objects with one dummy count each, 7, 31 and 7. The old totals still matched. Neither check established which changes the reader rejected. In another test a standalone routine accepted a different interpreter and repeated zero file identifiers after the internal summaries were recalculated. That demonstration used a synthetic copy. The full comparison also checked the session identifiers. A separate digest check would detect an edit of a fixed published file.

The [replacement checks](receipt_checks.py) require the named changes, rejection reasons, fields and types. They use the SHA-256 digest of each original interpreter, require all session identifiers and file digests to be distinct within and across campaigns and reject zero values. Each program recomputes the receipt summaries from the underlying entries. A new raw check also recounts the recorded file bytes. There are 24 altered cases for [the original recordings](projection.py) and 14 for [their comparison](comparison.py). Both use explicit failures even under `-O`. The [pre-correction differences](reader-changes.txt) and [list used during replication](campaign-inputs.txt) identify the earlier software. Use the corrected reader for any decision.

The original and repeated acquisitions used the same list of NEST versions. The launcher imports only that list from the original reader. It calls neither the old acceptance test nor its replacement. The numerical driver now reads the same originals with the added checks. With no raw files a well-formed record cannot establish that the programs ran, that a recorded identifier belongs to the right file, or that a declared error maximum is correct. The procedure below makes new files and checks them. It does not retrieve the old ones.

## Execute Rust and the proof tools

Prepare Rust and Cargo 1.91.1, the [pid-rs source](https://github.com/sepahead/pid-rs/tree/ffb2168bca9fc6683349d9621639403dee51800f), stock Lean 4.33.0 at commit `d8b18978322de05a8f3dba51ef03cf5461676c17`, Z3 4.16.0 and cvc5 1.4.2 at revision `282d5e0`. The last two programs decide satisfiability modulo theories (SMT) queries. The [recorded tools](../wrist-command/REPLAY.md#rebuild-the-clients-and-execute-the-formal-checks) are the same binaries. Set `LEAN_BIN` to the absolute directory holding `lean` and `leanchecker`. Set `Z3` and `CVC5` to the full executable paths. Use a shell without Rust compiler or flag overrides. Continue in the study directory with the variables set above.

```sh
export RUSTUP_TOOLCHAIN=1.91.1 CARGO_BUILD_JOBS=2 RAYON_NUM_THREADS=2
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1
export VECLIB_MAXIMUM_THREADS=1 NUMEXPR_NUM_THREADS=1
unset LEAN_PATH
base=ffb2168bca9fc6683349d9621639403dee51800f
mkdir "$work/library"
git -C "$PID_REPO" archive --format=tar "$base" > "$work/library.tar"
test "$(git get-tar-commit-id < "$work/library.tar")" = "$base"
tar -xf "$work/library.tar" -C "$work/library"
cargo fetch --locked --manifest-path "$work/library/Cargo.toml"
for flags in -IBS -OIBS
do
    "$PY" "$flags" check.py --compiled "$work/library" \
        --formal "$LEAN_BIN" "$Z3" "$CVC5"
done
```

The [Rust check](compiled.py) verifies the hash of a list of 112 source paths and the separate [client](../partition-agreement/read.rs). It builds `pid-core` offline in a new directory in release mode with default features. It reads Cargo's actual output paths. It recompiles the client and runs 236 cases with two targets each. It requires the complete output and tests missing rows, order and numerical changes. The test of binary64 calculations uses a different implementation and the same training data.

The [first driver](formal.py), [second driver](loss/replay.py) and [third driver](mix/replay.py) bind exact types, proof terms, axiom reports and rejection diagnostics. Each uses a fresh directory, no additional mathematical library, Lean with `--trust=0` and warnings as errors, and `leanchecker --fresh --verbose` on the combined imports. Each control pair has a true and a false statement. Every true statement must pass. Each false statement must fail because `decide` establishes its falsity. Require 19 responses in the first solver check, 19 in the second and 25 in the third. Check both solvers separately. Then repeat each file with one changed reversal count. The third check changes the number of opposite signs under the controller gap for the rule selected by the bound from ten to eleven. Number the questions from one. Answers 1–4, 17, 23 and 24 must change. The other answers must agree. See [the precise scope](RESULTS.md#what-did-the-proofs-check).

### What the kernel replay means

The installed [Lean checker](https://github.com/leanprover/lean4/blob/d8b18978322de05a8f3dba51ef03cf5461676c17/src/LeanChecker.lean#L36-L38) loads the combined module and its imports. It passes the resulting constant map to an empty environment. [Lean's replay program](https://github.com/leanprover/lean4/blob/d8b18978322de05a8f3dba51ef03cf5461676c17/src/Lean/Replay.lean#L176-L190) skips declarations marked unsafe or partial. It submits the remaining declarations in dependency order. A pre-existing theorem entry with the same name, type, universe parameters and declaration group can be skipped. An axiom is added as an axiom. Import loading and the software installation are trusted separately. The verbose line names a module. It does not count individual proofs.

The [six printed terms](Terms.txt), [four more terms](loss/Terms.txt) and [eleven on variable prices](mix/Terms.txt) have distinct names. Their [first](Axioms.txt), [second](loss/Axioms.txt) and [third](mix/Axioms.txt) axiom lists contain only the following dependencies where listed. `propext` identifies logically equivalent propositions, `Quot.sound` identifies equivalent representatives in a quotient and `Classical.choice` chooses a value from a nonempty type. The two direct finite theorems `tenRows` and `reversed` and the examples `edge` and `positiveExample` have empty lists. No bundle declares a new axiom. These checks do not prove that the formalized propositions capture every sentence in the article.

The [additional decision checks](../result-map/decisions/REPLAY.md) have a separate command. They connect the 224 settings to the two classes on the constructed inputs. They also check the effect of taking means with different denominators. They use the same definitions and data. Their replay does not run with `check.py`.

### Repeat the conditional price comparison

[The question](mix/plan.json) and [the extension](mix/extension.json) came after the error tables were known. The [fixed statement list](mix/protocol.json) names the exact [model](mix/MixModel.lean), [consumer](mix/MixChecks.lean) and [test cases](mix/controls.json). It imports [the original three-cost definitions](loss/Prices.lean). The proof of sufficiency uses positive integer scale factors to express fractions. Follow [the derivation for real prices](RESULTS.md#which-sensor-prices-allow-a-strict-win) before transferring the calculation.

```sh
for flags in -IBS -OIBS
do
    "$PY" "$flags" mix/calculate.py > "$work/prices$flags.json"
    cmp "$work/prices$flags.json" mix/calculation.json
    "$PY" "$flags" mix/units.py
    "$PY" "$flags" mix/replay.py --read-only
    "$PY" "$flags" mix/replay.py --execute "$LEAN_BIN" "$Z3" "$CVC5"
done
```

The [calculation](mix/calculate.py) takes the matrices in the [metrics](results/metrics.json), counts all off-diagonal cells and checks all nine triples against the solver coefficients. It reconstructs the lines, intersections and example totals in [the figure data](mix/calculation.json). The [separate denominator calculation](mix/units.py) uses one price for each individual cell in the same matrices. It checks the two orders and exact endpoints. It must reject swapped totals and the wrong number of available decisions. Changing the averaging convention changes the question. No evaluation or simulator is run by these four commands.

## Set up the simulators

Use three clean, local Git clones. Set `CREBAIN_REPO` to [CREBAIN](https://github.com/sepahead/crebain), `ENGRAM_REPO` to [Engram](https://github.com/sepahead/Paper2Brain) and `NCP_REPO` to [the Neuro-Cybernetic Protocol](https://github.com/sepahead/NCP). The Engram repository can still have its former name Paper2Brain. Use absolute paths. Access to these projects and to the named packages is necessary for new simulation. The retained checks above do not require these three clones.

Git 2.55.0 produced the input archives. Use the exact file lists. A change to a tar header can affect the digest even if file contents agree. The reference command for each export is `git archive --format=tar` without extra filters, attributes or path prefixes.

```sh
c=89ef72fe93ef155a39794dee6f580e0a23848308
e=a54cf5c52a4fb37fd046fc7c93c2e5f55ed22e06
p=52716db0f7448b1caf7ddc1bb9ddd788d34f69a0
git -C "$CREBAIN_REPO" archive --format=tar "$c" -- \
    AGENTS.md README.md docs/NATIVE_NCP_SIMULATION.md \
    docs/NATIVE_SIMULATION_KERNEL.md integrations/ncp2-nest-controller \
    integrations/ncp2-routes integrations/engram/managed-simulation \
    src-tauri/crates/ncp-simulation src-tauri/crates/managed-simulation \
    src-tauri/src/pid_observation.rs src-tauri/src/sensor_fusion.rs \
    rust-toolchain.toml > "$work/crebain.tar"
git -C "$ENGRAM_REPO" archive --format=tar "$e" -- \
    AGENTS.md README.md packages/ncp2-nest > "$work/engram.tar"
git -C "$NCP_REPO" archive --format=tar "$p" -- \
    python/ncp python/pyproject.toml spec/ncp2-rules.json > "$work/sdk.tar"
test "$(git get-tar-commit-id < "$work/crebain.tar")" = "$c"
test "$(git get-tar-commit-id < "$work/engram.tar")" = "$e"
test "$(git get-tar-commit-id < "$work/sdk.tar")" = "$p"
git clone --no-hardlinks --no-checkout "$NCP_REPO" "$work/protocol"
git -C "$work/protocol" checkout --detach "$p"
mkdir "$work/initial"
tar -xf "$work/crebain.tar" -C "$work/initial"
crate=src-tauri/crates/ncp-simulation
cargo fetch --locked --manifest-path "$work/initial/$crate/Cargo.toml"
```

The complete local checkout of the protocol supplies the Python software development kit. CREBAIN checks its Git object and selected working files. The [replication launcher](replicate.py) also compares the exported inputs with that checkout. No protocol change is needed.

Install the [NEST 3.10 conda packages](../wrist-command/nest310-macos-arm64.txt) and [NEST 3.11 wheels](../wrist-command/nest311-macos-arm64.txt) before launching. The first list fixes Python 3.14.10. The second uses the same CPython 3.11.15 as the numerical driver. Use a package mirror if necessary and match all digests. Network access can be needed to prepare the environments. All simulation communications use local pipes.

```sh
conda create -y --prefix "$work/310" --file ../wrist-command/nest310-macos-arm64.txt
"$PY" -m venv "$work/311"
mkdir "$work/wheels"
"$work/311/bin/python" -IB -m pip download --only-binary=:all: --require-hashes \
    --no-deps -r ../wrist-command/nest311-macos-arm64.txt --dest "$work/wheels"
"$work/311/bin/python" -IB -m pip install --only-binary=:all: --require-hashes \
    --no-index --find-links "$work/wheels" -r ../wrist-command/nest311-macos-arm64.txt
for flags in -IBS -OIBS
do
    "$PY" "$flags" packages.py "$work" "$work/wheels" > "$work/$flags-packages.json"
done
cmp "$work/-IBS-packages.json" "$work/-OIBS-packages.json"
export CARGO_NET_OFFLINE=true
"$PY" -IBS build.py "$work" "$work/first"
"$PY" -OIBS build.py "$work" "$work/elsewhere"
cmp "$work/first/build.json" "$work/elsewhere/build.json"
cmp "$work/first/build.json" build.json
for prog in crebain-ncp-loop crebain-ncp-simulation
do
    cmp "$work/first/target/release/$prog" "$work/elsewhere/target/release/$prog"
done
```

**Check what was installed.** The [package check](packages.py) requires a local conda cache with all 158 archives and their extracted directories. It compares each archive with the listed digest, 45,587 installed file entries with installation records and 1,577 symbolic link targets with the extracted cache. It maps platform-independent Python packages to the versioned directory. One installation script moves `pythonapp` to `python.app`. Another saves the original `nest-config` and rewrites the compiler path and OpenMP option. The check requires the original digest and reconstructs the installed bytes. It checks existence only for 1,312 generated Python bytecode entries and two generated launchers.

The check also compares 13 wheel archives to their recorded digests and 4,080 installed files to the hashes in their wheel manifests. It reports the installation tools separately. The observed environment contained pip 24.0 and setuptools 79.0.1. Both interpreter files must match the [campaign digests](receipt_checks.py). This additional check was developed after the original starts. We matched the wheels obtained again by hash with the installed files. We cannot infer that the installers ran at a particular time. This test assumes local installation records and cache paths are trustworthy. It does not check every unlisted file, the operating system, or which libraries a process actually loaded.

This is the separate [source replication](repeat.json). The [builder](build.py) checks 126, 23 and 21 exported files in the order above. Rust 1.91.1 on `aarch64-apple-darwin` used LLVM 21.1.2. The recorded application has macOS deployment target 11.0, system development kit 26.5 and linker 1267.0. These are platform-specific checks. A different toolchain can produce different executable bytes. Stop if a comparison fails. Preserve both results and create a separately reviewed study identity for another platform.

**Why there are two build records.** The original [revision](revision.json) pins the outputs of `cargo build --locked --release --bins` on the original CREBAIN archive. The programs contained local file names. We retained each original check. In the first portability test, changing paths at compilation still gave different library identifiers and executable bytes. Neither of those builds was used for a simulation in this study. The [second specification](workspace.json) also places both local crates in one Cargo workspace in a separate build copy. It compares all files, the enabled feature tree and the lock. Each build must pass the same 18 Rust tests. Both binaries must have the [recorded second identities](build.json). The two launch procedures reject each other's executables. Equal results do not turn one build into the other.

## Run the separate repetition

Continue with the same variables. Use ordinary and optimized Python for the appointed steps. The simulator subprocesses themselves use their selected Python with `-IB`. They do not inherit the optimization switch of the verification program. The extra initial step at 0.25 metres and zero speed checks startup. Its data never enter fitting or scoring.

```sh
mkdir "$work/campaign"
run_readout_stage() {
    tag=$1
    stage=$2
    case "$tag" in
        311) ver=3.11.0 ;;
        310) ver=3.10.0 ;;
        *) return 2 ;;
    esac
    case "$stage" in
        recheck|inspect|review|verify) flags=-OIBS ;;
        *) flags=-IBS ;;
    esac
    "$PY" "$flags" replicate.py --version "$ver" \
        --runtime "$work/$tag/bin/python" --archives "$work" \
        --build "$work/first" --sdk "$work/protocol" \
        --output "$work/campaign/$tag" "$stage"
}
for stages in "diagnose recheck" "train inspect" "evaluate review" "direct verify"
do
    for tag in 311 310
    do
        for stage in $stages
        do
            run_readout_stage "$tag" "$stage"
        done
    done
done
for tag in 311 310
do
    case "$tag" in
        311) ver=3.11.0 ;;
        310) ver=3.10.0 ;;
    esac
    root="$work/campaign/$tag"
    for flags in -IBS -OIBS
    do
        "$PY" "$flags" derive.py "$ver" "$root/training" \
            "$root/evaluation" "$root/$flags"
        cmp "$root/$flags/metrics.json" results/metrics.json
        cmp "$root/$flags/adverse.json" results/adverse.json
    done
done
for flags in -IBS -OIBS
do
    "$PY" "$flags" comparison.py "$work/campaign" "$work/$flags.json"
done
cmp "$work/-IBS.json" "$work/-OIBS.json"
```

The distinct session identifiers and file digests of a new campaign **should differ** from the archived ones. The comparison uses the unaltered numerical inputs and outputs, original model and timing checks, training order, controls, counts, actions, paired trajectories and recalculated losses. The [comparison program](comparison.py) checks the fresh recordings against its own receipts and the reduced results against the originals. Do not copy the new session receipts over the two published records.

To audit the original procedure with the original executables, use [the collector](collect.py), [the additional direct checks](reinforce.py) and [the original assembly](projection.py). The original invocation used the same CPython driver, version and runtime arguments, `--crebain` and `--engram` pointing to the two unpacked source archives, `--sdk` pointing to the clean protocol checkout and `--bin` to the original release directory. For each version use `collect.py` with a new training directory. Then run it with a new evaluation directory and `--training` plus `--frozen-sha` from [the evaluation record](evaluation.json). Add `--review` to recheck existing recordings. Run `challenge.py` on the training directory. Pass training, evaluation and a fresh output directory to `reinforce.py` with `fresh` for direct replay and `review` for readback. `--original` additionally demands the original training receipts. Fresh sessions cannot satisfy that predicate.

## Count the files separately from the tests

Each of two builds ran the same two NEST versions. Each version had 12 training and 468 evaluation episodes. There were 1,920 episodes of 300 steps. Each wrote three protocol recordings. A second calculation using only the standard Python library checked all 5,760 recording files against the individual receipts. They contained 3,118,360,928 bytes. The 5,760 session identifiers and 5,760 recording digests were all distinct. These facts help check file reuse. They give no evidence of independent trials. All four training projections matched. All four evaluation projections matched. One projection is the ordered numerical data without session metadata. The two versions and the two builds used **the same 12 evaluation starts**.

[The byte check](receipt_checks.py) counts all episode files, including supporting records. For each version the second build used 20,939,844 training bytes and 817,636,308 evaluation bytes. With both versions and both builds the total was 3,354,259,416. Without the directories the public driver checks the stored digests, the receipt structure and a positive integer below 40 gibibytes for each recorded phase. One gibibyte is 1,073,741,824 bytes. This check alone does not measure storage or bind a receipt to a recording.

Save this small independent calculation as `count.py` **outside** the study. Run it from the study directory with `"$PY" -IBS "$work/count.py" results/replication.json`. Repeat with `-OIBS`. Expect `1920 5760 5760 0`. The last number is zero because the command did not read raw files. For the new simulation above, give the two arguments `"$work/-IBS.json" "$work/campaign"` instead of `results/replication.json`. The last number then counts the bytes of the new 2,880 protocol recordings only. A new run cannot check the old raw bytes. This extra comparison supplements the required study drivers.

```python
from pathlib import Path
from hashlib import sha256
from uuid import UUID
import json
import sys

initial = json.loads(Path("results/recordings.json").read_bytes())
repeat = json.loads(Path(sys.argv[1]).read_bytes())
root = Path(sys.argv[2]) if len(sys.argv) == 3 else None
seen, hashes = set(), set()
episodes = raw_bytes = 0
for version, tag in [("3.11.0", "311"), ("3.10.0", "310")]:
    for stage, count in [("training", 12), ("evaluation", 468)]:
        a = initial[version][stage]["receipts"]
        b = repeat[version]["record"][stage]["receipts"]
        if len(a) != count or len(b) != count:
            raise ValueError("case count")
        if root:
            run = root / tag / stage
            data = run / "records.jsonl.xz"
            if data.read_bytes() != Path("results", stage + ".jsonl.xz").read_bytes():
                raise ValueError("reduced data")
        for i, (p, q) in enumerate(zip(a, b, strict=True)):
            if p["result"] != q["result"]:
                raise ValueError((version, stage, i))
            for receipt in (p, q):
                if receipt["requests"] != [304, 303, 304]:
                    raise ValueError("request counts")
                paths = ("run/world-0.ncpt", "run/controller-0.ncpt", "neural.ncpt")
                for name, session, digest in zip(paths, receipt["sessions"], receipt["sha256"], strict=True):
                    if UUID(session).version != 4 or session in seen or digest in hashes:
                        raise ValueError((i, name))
                    seen.add(session)
                    hashes.add(digest)
                    if root and receipt is q:
                        data = (run / f"{i:03d}" / name).read_bytes()
                        if not data or sha256(data).hexdigest() != digest:
                            raise ValueError((stage, i, name))
                        raw_bytes += len(data)
                episodes += 1
if (episodes, len(seen), len(hashes)) != (1920, 5760, 5760):
    raise ValueError("coverage")
print(episodes, len(seen), len(hashes), raw_bytes)
```

## Redraw the figures

Run `"$PY" -IBS figures/draw.py` to compare all seven drawings with their stored values. In an isolated copy use `--write` to regenerate the vector files. The [shared drawing code](../symmetric-response/figures/draw.py) fixes the palette and type sizes. The [publication procedure](../../../reading/reproduction.md) renders opaque web images and the print pages. Compare their labels and visible shapes. The script does not judge legibility.

| Figure | Direct input and calculation |
|---|---|
| [First command](figures/readout-step.svg) | First uninterrupted A run, frozen setting, currents, spike differences and position update |
| [Ranking](figures/readout-grid.svg) | All training rows and exact pairwise orders |
| [Restart](figures/readout-gap.svg) | Two teacher episodes from the same start, velocity and visibility by step |
| [Advance knowledge](figures/readout-availability.svg) | All nine matched matrices, the two sets of boundary lines and [exact coordinates](mix/calculation.json) |
| [Imitation and position](figures/readout-loss.svg) | Separate matched and feedback scores, all paired physical errors |
| [Motion](figures/readout-motion.svg) | Three 300-step episodes, command transitions and all positions |
| [Error prices](figures/readout-prices.svg) | Three matched matrices under sensor loss, equality lines and their intersection as rational numbers |
