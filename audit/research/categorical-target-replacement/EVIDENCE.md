# Exact checks and limits of the target-replacement study

**Sepehr Mahmoudian · 2026.** Cite the report and exact repository revision. [Study and definitions](README.md) · [Software citation](../../../CITATION.cff)

Run the following commands from the repository root. Python 3.14 with its standard library was used for the recorded runs. The reader saves temporary files in its own temporary directory. Its default time limit is 20 seconds per child. Failure, timeout or an interrupted child gives no successful decision.

```sh
python3 -I -S -B audit/research/categorical-target-replacement/replay.py
python3 -I -S -B -O audit/research/categorical-target-replacement/replay.py
```

The original 807-byte table has SHA-256 `56078de1c0d8a693c2e109e4df342e2110f235e361078d513edba8a393144849`. In a truth code, bit number 0 through 7 gives the decision for that match mask. Bit zero of the match mask denotes sensor 1, bit one denotes sensor 2 and bit two denotes sensor 3. For example, mask 3 means that the first two sensors match and the third differs. Each pair identifier gives the two decimal truth codes in the order of the proposed inclusion. [Literal rows](nine-rows.json) · [Complete 18-rule result](profiles.json)

**Raw target-intersection comparisons.** One procedure builds minimal rule branches and accumulates integer profiles. The second enumerates monotone truth tables, constructs the exact joint law by redrawing from the list of all nine target records and evaluates its true and false inclusions. Its rational intervals include every endpoint at which an individual target comparison can change sign. The independent margin check tests every intersection of the 13 distinct affine margins. Both runs returned `afc5e2a9627e04b3d4b4b7814ea0fa8764ecea3117faecff7333b3d74af0ee45`. The complete answer has SHA-256 `c99e0f6827bceede1c6114c14818aebc7333427b08a65a7fe048384ba3ac1045`. [Profile calculation](profiles.py) · [Second calculation](check.py) · [Exact return](exact-check.json)

**Recorded failures.** An original successful result was changed separately by delaying an equality, moving a loss earlier, deleting a rule, reversing logical order, changing the minimum margin or substituting the same rule twice for a separating pair. The reader refused each change for its specified reason in both Python modes. A seventh file changed a row multiplicity. The reader refused this altered input. These are checks on the listed finite statements. They cannot establish the soundness of every program that reads a valid source file. [Retained control receipts](controls.json)

**Sampling.** One small program directly tests all 19,683 independent choices of labels on the nine fixed original records. It counts the accepted assignments by the number of changed labels. The separate permutation-and-matching argument multiplies two integer polynomials. The coefficient of each of ten powers agrees. Independently drawn whole original records are counted by inclusion–exclusion and by a recurrence based on the number of distinct keys. The two exact outputs from normal and optimized Python have SHA-256 `05144b929c31742e2b97521812cb1fc7d739680671016d44eb711a6dca0c5c2e`. [Finite calculation](sampling.py) · [Integer and rational results](sampling.json)

**Known-component mixture.** On the exact observed 21-key support, the reader reconstructs candidate original laws at zero, an intermediate admissible rate and the upper admissible rate when this is below one. It verifies both marginals and every cell after applying the forward channel. A larger proposed rate produces a negative cell. Complete replacement retains its separate endpoint. The worked cell at 3/5 has mass 1/45. This is a finite application of the published mixture bound. [Finite inverse](inverse.py) · [Exact results](inverse.json) · [Scott, Proposition 2](https://proceedings.mlr.press/v38/scott15.pdf)

**Evidence boundaries.** The question, input and earlier order certificate were shared. Different model-assisted calculations reached the same thresholds through branch enumeration, truth tables, native integer profiles or independent sets of labelled patterns. The operator had seen the proposed change points before executing this specific reader. The checks have shared host, semantic and original-data dependencies. The mathematical arguments and finite exact tests are exploratory. No hidden confirmation data set, human scientific judgement, institutional independence, scientific priority claim, field measurements or new kernel theorem is implied.

For the PDF and vector plot, first run the calculation commands above. The plot binds both the entire checked profile record and all original input bytes. The figure generator uses Python, rsvg-convert and the two Source Sans Pro fonts in the repository. The builder generates both vector files from the checked integers and compares their bytes before it prints the figure. The publication builder uses Pandoc, LuaLaTeX and the repository's styles and fonts.

```sh
python3 audit/research/categorical-target-replacement/figures/generate.py --output-dir audit/research/categorical-target-replacement/figures
python3 audit/research/categorical-target-replacement/build.py --output output/pdf/categorical-target-replacement.pdf
```

Two separately written calculations use the original labels and a second naming of the same nine keys. Both programs reproduce their original returns with ordinary and optimized Python. The preserved first readings state which earlier results each reader had seen. [Joint-law reading](independent-readings/joint-law/FIRST.md) · [Fixed-record reading](independent-readings/random-records/FIRST.md) · [Review, assumptions and printing](REVIEW.md)

The printed figure is also checked against four changed inputs. Run the following commands from the repository root. Each refuses a changed count profile, a changed source row, a changed SVG label and a substituted PDF figure. They use the same source fonts as the native report.

```sh
python3 -I -S -B audit/research/categorical-target-replacement/publication-controls.py
python3 -I -S -B -O audit/research/categorical-target-replacement/publication-controls.py
```
