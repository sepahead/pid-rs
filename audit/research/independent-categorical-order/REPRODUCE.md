# Reproduce the positive product tables

Use Python 3.11 or later from this directory. The numerical programs use only its standard library. The file names in the tables directory follow the three chains in the [mathematical report](README.md). The first finite check uses the complete stored output of 108 calls to the original count reader. The second check uses two constructions for two, three and four sources. The third uses a separately written calculation and the original byte codec. Perform the commands successively.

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

The original reference numbers its 18 event rules from zero. The seven columns of the native output give the input-file index, rule index, target value, total count, source-event count, target count and joint count. Its combinatorial and numerical scopes are distinct. The stock calls check these three byte words. The mathematical lower bound also permits arbitrary real scalar coordinates.

The two general finite checks share the earlier three explicit chain covers. Their finite observation counts overlap. A printed comparison over 27,896 ordered pairs in each construction does not describe 55,792 distinct ordered pairs. The two investigators chose different positive product probabilities. All exact ranks and counts in the study are deterministic.

## Regenerate the illustration

The chart checks five files before it draws any marks: the three 256-observation words, the complete native count record and the full numerical verdict. Use a new output directory for each command.

```sh
python3 -I -S -B figures/generate.py --output rendered-figure
python3 -I -S -B figures/check.py
python3 -I -S -B -O figures/check.py
```

The negative controls include a change to four joint counts that preserves every plotted singleton mark. It still changes a joint source event and breaks the product assumption. The generator refuses that changed input before writing an illustration. To build the standalone report from the repository, run `python3 -I -S -B build.py --output report.pdf`. The build uses Pandoc, LuaLaTeX, the repository styles and local fonts. It compares the generated equation body with the tracked TeX. The vector figure needs rsvg-convert. [Study evidence](EVIDENCE.md)
