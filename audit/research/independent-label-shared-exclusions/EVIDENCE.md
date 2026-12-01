# Evidence for the independent-label bound

Sepehr Mahmoudian, 2026. Cite *How an independent label changes shared information* with the exact repository revision. The report uses the categorical signed shared-exclusions functional, originally defined by Makkeh, Gutknecht and Wibral. The finite inequalities and support cases have a written proof in the [mathematical report](README.md). The code below checks exact predicates on synthetic tables. [Software citation](../../../CITATION.cff)

## Reproduce the finite record

From this directory run the standard-library checker with Python 3.10 or later. Each command reconstructs the data from the relative label masses and the complete source–target tables. It compares all 238,403 bytes of the received JSON with the newly encoded output. A separate folder is sufficient for the figure and report build.

~~~sh
python3 -I -S -B check.py --self-test
python3 -O -I -S -B check.py --self-test
python3 -I -S -B verify.py
python3 -O -I -S -B verify.py
study_output=$(mktemp -d)
python3 -I -S -B check.py --emit > "$study_output/result.json"
python3 -O -I -S -B check.py --check "$study_output/result.json"
python3 -I -S -B draw.py "$study_output/figure"
python3 -I -S -B build.py --output "$study_output/paper.pdf" --log-dir "$study_output/tex-logs"
~~~

The last invocation uses the two fonts-and-style directories in the repository, the stored vector figure, the Markdown report and its checked TeX body. It converts the Markdown into TeX again and requires equality with the stored body. Rebuilding the figure requires the librsvg program `rsvg-convert`. Building the paper requires Pandoc and LuaLaTeX. The three-pass native build requires the last two rendered outputs to agree and refuses protruding TeX boxes, missing glyphs or unresolved references. It checks that the resulting PDF version can include the actual figure and scans each engine log for warnings about the included PDF version, including wrapped warnings. The optional log directory keeps the complete native output.

The JSON holds 426 table/label pairs, then five growing-label examples and one separate exclusive-or example. Within each case, `N` is the total count after label replication. The baseline distribution P(R,T) does not change under that replication. `coefficients` gives the two lower coefficients followed in meaning by the two upper coefficients. Their key names identify the power of the label mass. `s2` and `s3` give the two power sums. `bound` gives their exact lower and upper combinations. Each `products` entry contains the count-cleared factor. Taking its natural logarithm and dividing by the case's total count gives the mean. `means` contains the lower and upper integer endpoints after multiplication by two to the power eighty. The five keys denote the mutual information of the reading with the target, the shared atom, both unique atoms, and synergy.

The JSON SHA-256 digest is `c261f0c9e3a88ade536b2189939fed01e64d3e51db25e60361f37c08a6361761`. The two interpreter modes returned identical bytes. The case checker tests both exact products and outward-rounded logarithms. An exact unit product sets both endpoints to zero even if local logarithms have different signs. Changing an endpoint, ratio, coefficient, observation count, label order or comparison domain in the received JSON makes the byte comparison fail. Label reordering can preserve the mathematical mean. The source-identity check still distinguishes the two files.

The adverse controls also exercise seven invalid input conditions, pairwise independence without joint independence, and affirmative contrasts in which uniform and unequal label weights give different means, the linear coefficient distinguishes missing support and the quadratic coefficient remains positive for the dependent table on common support. Conditional counts accept zero cells away from occupied source–target pairs. A completely empty table has no probability distribution and is refused. The [additional refusal test](verify.py) invokes the actual public commands on altered coefficients, products, case membership, nested weights and the exclusive-or result. It also supplies a changed scientific record to the figure generator and checks the native inclusion rule on three adverse inputs.

## What was checked separately

The general proof uses the second derivative of the finite skew divergence and the full support of its denominator on the summation domain. General input sizes, irrational probabilities and limiting sequences rely on that proof. The 426 arithmetic cases contain 246 independent cases, 174 missing-support cases and six dependent cases on full support. The largest has 160 observations after replication. The five nested examples end at 17 labels, 64 observations and 34 occupied triples.

A separate program evaluated the frozen inputs directly from their matching events and bounded logarithms on a finer 120-bit grid. It independently compared all five count-cleared factors in the 426 tables, five fixed-half examples and the pairwise-only example, for 2,160 products across 2,592 occupied case cells. Ordinary and optimized replays reached the same conclusions. Fourteen deliberately changed scientific values or inputs were rejected. The results concern these configured finite tables. Both implementations share the source definition, host and project account. They do not provide independent observations or a human scientific review.

The result about the largest label probability, the nested heavy-label example and a separate finite derivative argument existed before the prospective finite check. The joint condition was fixed before this reader calculated competing outputs. Retrospective examples and previously known proof routes do not acquire independent-discovery or empirical confirmation status through rerunning them.

## Two corrections to the displayed explanation

The five half-fixed tables form a nested refinement. Equal-weight designs with two, three, five, nine and 17 labels are separately defined. A two-label category of mass one half contains no integer number of cells of mass one third. The earlier panel heading described both series as ways to split a label. The corrected heading and caption identify the two different designs. The plotted points have the same values.

In a draft proof, a sentence placed every derivative denominator between one and the target ratio. The factor in the denominator satisfies that bound. The second derivative uses its square. For example, take joint counts $(1,3)$ and $(3,1)$ in the two rows, and one constant added label. At the upper-left cell the conditional target probability is one quarter, the marginal target probability is one half and their ratio in marginal-over-conditional order is two. The mixing weight is one, the factor is two and its square is four. The correct displayed derivative and the finite bounds use the square. The original finite arithmetic record retains its initial scope.

## Sources and assumptions

The [source record](SOURCES.json) identifies the three scientific definitions, the separate Williams–Beer comparison and the earlier journal volume. In the [published 1951 scan](https://archive.org/details/sim_annals-of-mathematical-statistics_1951-03_22_1/page/79/mode/1up), printed pp. 79–86 correspond to physical PDF pages 81–88. Printed p. 80 gives the mean log likelihood ratio.

| Source | Use in this study |
|---|---|
| [Abdullah Makkeh, Aaron J. Gutknecht and Michael Wibral, *Introducing a differentiable measure of pointwise shared information*, arXiv:2002.03356v5](https://arxiv.org/pdf/2002.03356v5) | The union of matching source events and inversion of cumulative values define the finite signed functional. |
| [Solomon Kullback and Richard A. Leibler, *On Information and Sufficiency*, 1951](https://doi.org/10.1214/aoms/1177729694) | Relative entropy supplies the mean comparison between the actual conditional distribution and the distribution selected by a matching event. |
| [Lillian Lee, *Measures of Distributional Similarity*, 1999, §4](https://aclanthology.org/P99-1004.pdf) and [*On the Effectiveness of the Skew Divergence for Statistical Language Analysis*, 2001, Table 1](https://proceedings.mlr.press/r3/lee01a/lee01a.pdf) | The published directed skew divergence has the target marginal as its first argument, the conditional target distribution as its second and the derived mixing weight as its parameter. |
| [Paul L. Williams and Randall D. Beer, *Nonnegative Decomposition of Multivariate Information*, arXiv:1004.2515v1](https://arxiv.org/pdf/1004.2515v1) | Distinct nonnegative redundancy functional used to explain sensitivity to the functional. |
| [Earlier project fixed-world comparison](https://github.com/sepahead/pid-rs/blob/6a9f087be84bc21a89ff51e7da8e626e6883d73e/audit/evidence/mgw-fixed-world-added-information-2026-09-09.md) | For a target consisting of two fair bits, adding an independent fair bit or the missing target bit produced the same signed synergy and different conditional information. |
| [Two-source categorical implementation](https://github.com/sepahead/pid-rs/blob/6a9f087be84bc21a89ff51e7da8e626e6883d73e/crates/pid-core/src/sxpid.rs) | Public stable averaged route, original XOR example, input and numerical contracts. This study's exact reader uses Python rational arithmetic. |

## Rust implementation and computational cost

The report describes the current stable two-source categorical averaged Rust entry and the budget-and-cancellation variant. There is no optional feature or training phase. At fixed input widths the histogram event scans are quadratic in occupied triples. The implementation also keeps row state vectors and metadata. Its numerical result uses rounded floating-point logarithms. No Rust operation was timed in this study. The two small Python finite-record runs each took about one second on a single Apple silicon host under a 150-second and one-gibibyte process-group limit. One gibibyte is 1,073,741,824 bytes. Resource sampling at one-second separation gives no reliable peak-memory estimate for such short runs.

To audit a synthetic nuisance label, the required scientific assumption is independence of the third variable from the pair, verified in each complete empirical table by cross multiplication of integer counts. No held-out dataset, random sampling, fitted predictor or resampling intervention was used. Conditional mutual information or expected prediction loss answers whether adding this label improves an ideal forecast. The signed term here answers how a named decomposition allocates that information.
