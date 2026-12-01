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

The example program reads the complete canonical bytes using the original Python reference reader, retains all positive observed counts, enumerates eight source-agreement patterns, removes lower atom products recursively, and checks all 108 numbers on each of four inputs against the original Lean controls. The figure generator checks the whole result before selecting two cases. The figure requires librsvg with rsvg-convert and DejaVu Sans. The article uses Pandoc, LuaLaTeX and the repository's styles and fonts.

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
