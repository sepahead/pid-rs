# Reproduce the positive product tables

Use Python 3.11 or later from this directory. For the 21 December extension the main repeat used CPython 3.14.9 and both Python modes. The separate integer checks also ran on CPython 3.15.0. Use the exact source revision of this report. Both tests read stored native results. The native run below must be separate. The numerical programs use only its standard library. The file names in the tables directory follow the three chains in the [mathematical report](README.md). The replay regenerates six files. It compares all 108 native records per design and the earlier finite returns. It checks two general constructions for two, three and four sources. It also checks the smaller constructions, the two small searches and the refusals in [the evidence record](EVIDENCE.md). Perform the commands successively.

```sh
python3 -I -S -B replay.py
python3 -I -S -B -O replay.py
```

To repeat the native calls, first follow the [decoded-event stock instructions](../categorical-counted-events/stock/README.md). The original stock package uses the specified Apple Silicon Lean 4.34.1 distribution and a fresh directory for its checked objects. Keep the path of that fresh output directory in the shell variable FRESH. Set LEAN_ROOT to the extracted Lean 4.34.1 distribution. Then run the commands below from this study directory. These commands redirect the local numeric return into a new file named actual-counts.txt. Compare that file with the complete stored return.

```sh
LEAN_PATH="$FRESH/objects" "$LEAN_ROOT/bin/lean" -j1 -M600 --run native/ReadProducts.lean tables/chain-1.json tables/chain-2.json tables/chain-3.json > actual-counts.txt
cmp actual-counts.txt observed/stock-108.txt
python3 -I -S -B reference/judge.py tables actual-counts.txt
```

For the 48-observation study, use the same caller and the other three files. Start with new output paths. From the same directory run the following in a shell that stops on error.

```sh
set -eu
work=$(mktemp -d "${TMPDIR:-/tmp}/product-counts.XXXXXXXX")
printf 'Results saved under %s\n' "$work"
python3 -IBS compact.py "$work/compact"
for i in 1 2 3
do
  cmp "$work/compact/chain-$i.json" "compact/chain-$i.json"
done
LEAN_PATH="$FRESH/objects" "$LEAN_ROOT/bin/lean" -j1 -M600 --run native/ReadProducts.lean "$work"/compact/chain-1.json "$work"/compact/chain-2.json "$work"/compact/chain-3.json > "$work/actual-small.txt"
cmp "$work/actual-small.txt" observed/compact-108.txt
for mode in -IBS -OIBS
do
  python3 "$mode" check_sizes.py > "$work/$mode.txt"
  cmp "$work/$mode.txt" observed/size-checks.txt
done
python3 -IBS -c 'from pathlib import Path
import sys
src = Path("compact/chain-1.json").read_bytes()
if not src.endswith(b"\n"): raise ValueError("missing final newline before test")
Path(sys.argv[1]).write_bytes(src[:-1])' "$work/short.json"
status=0
LEAN_PATH="$FRESH/objects" "$LEAN_ROOT/bin/lean" -j1 -M600 --run native/ReadProducts.lean "$work/short.json" > "$work/out" 2> "$work/err" || status=$?
test "$status" -eq 1
test ! -s "$work/out"
printf '%s\n' 'uncaught exception: original decoded count function returned none' > "$work/expected"
cmp "$work/expected" "$work/err"
```

The check requires that exact refusal. A parser error in the caller, a missing runtime and silence give no rejection credit. Use a fresh directory for each repeat. [Source for smaller inputs](compact.py) · [Independent integer splits](independent/size/verify.py) · [Marginal enumeration and count check](check_sizes.py)

The original reference numbers its 18 event rules from zero. The seven columns of the native output give the input-file index, rule index, target value, total count, source-event count, target count and joint count. Its combinatorial and numerical scopes are distinct. Each stock run checks three byte words. The mathematical lower bound also permits arbitrary real scalar coordinates.

The two general finite checks share the earlier three explicit chain covers. Their finite observation counts overlap. A printed comparison over 27,896 ordered pairs in each construction does not describe 55,792 distinct ordered pairs. The two investigators chose different positive product probabilities. All exact ranks and counts in the study are deterministic.

## Regenerate the illustration

The chart checks five files before it draws any marks: the three 256-observation words, the complete native count record and the full numerical verdict. Use a new output directory for each command.

```sh
python3 -I -S -B figures/generate.py --output rendered-figure
python3 -I -S -B figures/check.py
python3 -I -S -B -O figures/check.py
```

The negative controls include a change to four joint counts that preserves every plotted singleton mark. It still changes a joint source event and breaks the product assumption. The generator refuses that changed input before writing an illustration. To build the standalone report from the repository, run `python3 -I -S -B build.py --output report.pdf`. The build uses Pandoc, LuaLaTeX, the repository styles and local fonts. It compares the generated equation body with the tracked TeX. The vector figure needs rsvg-convert. [Study evidence](EVIDENCE.md)
