# Recover and check the rational products

Run these commands from the study directory. Python 3.11 or later can read all retained evidence. A native replay requires the original official Lean 4.34.1 Apple Silicon distribution. Point the shell variable STOCK at its directory, the one that contains bin/lean. Choose a new output directory for each native run. The original judge checks the complete compiler installation and the 24 compiled input identities. [Official distribution](https://github.com/leanprover/lean4/releases/tag/v4.34.1)

~~~sh
python3 -I -S -B stock/replay.py read
python3 -I -S -B -O stock/replay.py read
python3 -I -S -B examples/check.py > actual-example-products.json
cmp actual-example-products.json examples/checked.json
python3 -I -S -B stock/replay.py prepare --toolchain "$STOCK" --output recovered
python3 -I -S -B stock/replay.py native --toolchain "$STOCK" --objects recovered/objects --output joined
python3 -I -S -B stock/replay.py compare --output joined
python3 -I -S -B -O stock/replay.py native --toolchain "$STOCK" --objects recovered/objects --output joined-optimized
python3 -I -S -B stock/replay.py compare --output joined-optimized
~~~

Preparation compiles and freshly rechecks each prerequisite. The native operation replaces the preparation process with the original judge. The 1 GiB limit in the recorded trials covers the resident memory of the whole process group. It is separate from the compiler's 690 MiB setting and the 200-second limit on a native call. [Stock inputs](stock/prerequisite/SOURCES.json) · [Original resource observations](stock/history/RESOURCES.json)

The example program reads the complete canonical bytes using the original Python reference reader, retains all positive observed counts, enumerates eight source-agreement patterns, removes lower atom products recursively, and checks all 108 numbers on each of four inputs against the original Lean controls. The figure generator checks the whole result before selecting two cases. The figures use the two included Source Sans Pro faces. The December reproduction used rsvg-convert 2.62.3, Cairo 1.18.4, Pango 1.57.1, HarfBuzz 14.2.1 and Fontconfig 2.18.1. The article used Pandoc 3.10.2, LuaHBTeX 1.18.0 from TeX Live 2024, the repository's styles and fonts and CPython 3.15.0. The figure and article generators fix the epoch at 1798243200. Recheck the four count diagrams with the instructions below.

~~~sh
python3 -I -S -B figures/generate.py --output fresh-figure
cmp fresh-figure/count-products.svg figures/count-products.svg
cmp fresh-figure/count-products.pdf figures/count-products.pdf
python3 -I -S -B build.py --output fresh-publication.pdf
cmp fresh-publication.pdf ../../../output/pdf/categorical-decoded-inversion.pdf
~~~

The original preliminary predicates are preserved by differences under stock/history. To recover either original field, start from stock/contract, keep the names in its historic FROZEN.json and replace the retained files with their historic counterparts. The seven mathematical statements, candidate bodies, negative scientific assertions and proof recorder are unchanged. The original two-field and cumulative-product archives preserve the judges, submissions, failures and full proof data from their own studies.

A second retrospective reader expanded the four small files into individual observations, rebuilt the 18 rules by enumerating incomparable source groups, and checked all 432 rational values. For the copy example it also gave sixteen as every informative cumulative product after duplicating each observation. Its self-contained input and output keep the original four-file exposure and author roles. [Independent calculation](examples/independent/independent_four_inputs.py) · [Recorded result](examples/independent/FOUR-INPUTS.json)

~~~sh
python3 -I -S -B examples/independent/independent_four_inputs.py examples > expanded.json
cmp expanded.json examples/independent/FOUR-INPUTS.json
~~~

The earlier printed versions of the copied-bit example, the sample-size correction and the interpretation of its bottom atom and cumulative products have a separate dated record. [Copy example across printings](stock/history/PRINT-CORRECTION.md)

An additional figure test changes the number of observations in a valid count file and, separately, reverses an unplotted signed ratio in the saved comparison. The source-selected figure rejects each alteration and reproduces both original vector files when the inputs are restored. [Checks on genuine altered inputs](examples/check_figure_inputs.py) · [Actual two-mode result](examples/figure-inputs-checked.json)

## Repeat the additional checks on labels and signs

Use a full Git checkout containing revision
`9ccb3580bcafa63f6982a08f8669efddb6b0585a`.
Set `OUT` to an absolute, new work directory outside the checkout.
Set `PY` to an absolute CPython 3.14.6 executable. The calculations
use its standard library. The numerical comparison needs Rust 1.99.1
for Apple Silicon and the locked crates in the Cargo cache.
For each build, keep the full trace until all comparisons finish.
Other platforms can change the last bits. A different trace needs
a new examination. Never change the reference to match the output.

~~~sh
set -eu
mkdir "$OUT"
"$PY" -IBS checks/launch.py "$OUT/trace"
for mode in IBS OIBS
do
    "$PY" "-$mode" checks/reference.py > "$OUT/matrix-$mode"
    cmp checks/matrices.json "$OUT/matrix-$mode"
    "$PY" "-$mode" checks/small.py > "$OUT/limit-$mode"
    cmp checks/small.json "$OUT/limit-$mode"
    for profile in release debug
    do
        trace="$OUT/trace/$profile.txt"
        "$PY" "-$mode" checks/check.py "$trace" > "$OUT/$mode-$profile"
        cmp checks/observations.json "$OUT/$mode-$profile"
        "$PY" "-$mode" checks/residue.py "$trace" > "$OUT/residue-$mode-$profile"
        cmp checks/residue.json "$OUT/residue-$mode-$profile"
    done
    "$PY" "-$mode" examples/check_figure_inputs.py > "$OUT/chart-$mode"
    cmp examples/figure-inputs-checked.json "$OUT/chart-$mode"
    "$PY" "-$mode" figures/draw.py
done
~~~

For a fresh kernel run use the `STOCK` variable defined above. Set
`ROOTPY` to an absolute CPython 3.13.7 executable for the seven,
six and 41 earlier statements. The additional position checks use
the same `PY` (3.14.6) as the data checks above. Set
`LIB` to the prepared Mathlib root specified by the [interval
checks](../../formal/sxpid3-count-intervals/README.md).
The [real means reader](../../formal/sxpid3-decoded-real-means/README.md)
needs a separate set of exactly 25 original compiled modules.
Keep the earlier commands and the new directories separate.

~~~sh
set -eu
formal="$(cd ../../formal && pwd -P)"
means="$formal/sxpid3-decoded-real-means"
bounds="$formal/sxpid3-count-intervals"
mkdir "$OUT/join"
for mode in IBS OIBS
do
    if test "$mode" = IBS; then name=ordinary; else name=optimized; fi
    work="$OUT/join"
    inputs="$work/inputs-$mode"
    result="$work/join-$mode"
    "$ROOTPY" "-$mode" stock/replay.py read
    "$ROOTPY" "-$mode" stock/replay.py prepare --toolchain "$STOCK" --output "$inputs"
    "$ROOTPY" "-$mode" stock/replay.py native --toolchain "$STOCK" \
        --objects "$inputs/objects" --output "$result"
    "$ROOTPY" "-$mode" stock/replay.py compare --output "$result"
    mkdir "$work/mac-$name"
    cp "$inputs/objects/"*.olean "$result/objects/JoinProof.olean" "$work/mac-$name/"
    "$ROOTPY" "-$mode" "$means/verify.py" --toolchain "$STOCK" --library "$LIB" \
        --objects "$work/mac-$name" --origin "$formal/decoded-real-log-import" \
        --candidate "$means/CoordinateProof.lean" --output "$work/real-$name"
    "$PY" "-$mode" checks/positions.py "$STOCK/bin" "$inputs/objects" "$OUT/positions-$mode"
    "$PY" "-$mode" checks/files.py "$STOCK/bin" "$inputs/objects" "$OUT/files-$mode"
    "$PY" "-$mode" checks/recheck.py "$STOCK/bin" "$OUT/positions-$mode" \
        "$OUT/files-$mode" "$OUT/verbose-$mode" > "$OUT/verbose-$mode.json"
done
for mode in IBS OIBS
do
    "$ROOTPY" "-$mode" "$means/evidence.py" --darwin "$OUT/join"
    "$ROOTPY" "-$mode" "$means/self_test.py"
    "$ROOTPY" "-$mode" "$bounds/self_test.py"
    "$ROOTPY" "-$mode" "$bounds/map.py" > "$OUT/map-$mode"
    cmp "$bounds/DEPENDENCIES.md" "$OUT/map-$mode"
    "$ROOTPY" "-$mode" "$bounds/replay.py" --bin "$STOCK/bin" --library "$LIB" \
        --out "$OUT/bounds-$mode"
    "$ROOTPY" "-$mode" "$bounds/basis.py" "$OUT/bounds-$mode/source"
    cmp "$bounds/terms.json" "$OUT/bounds-$mode/terms.json"
done
~~~

Check the [observed outcomes and limitations](checks/REVIEW.md).
The two calls to `evidence.py` validate saved outputs. They are
separate from the two compilations and kernel replays.
