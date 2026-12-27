# When two source rules give the same target distribution

Sepehr Mahmoudian, 2026.

[Printable supplement](../../../../output/pdf/categorical-agreement-noisy-parity.pdf)

<!-- body -->

A software test counts how often selected sources match a reference at each target label. Can its counts make one source rule appear to imply another? This supplement gives a simple reason for a false acceptance. It identifies all 42 false directed comparisons on two fully specified inputs. The companion study gives the minimum size of a table that can recover the complete order when its source coordinates are independent. [Companion study](../README.md) · [Printable companion](../../../../output/pdf/categorical-agreement-and-test-size.pdf)

## The test and its mathematical limit

An observation has a vector of categorical source labels and one target label. Select one reference source vector. A branch names one or more source positions and accepts an observation when every named position matches the reference. A rule accepts when any of its branches accepts. Count an observation once, even if several branches match. These are the events used in the finite categorical shared-exclusions measure of Makkeh, Gutknecht and Wibral. The order here is logical implication of events, with the narrower event on the left. [Defining measure](https://doi.org/10.1103/PhysRevE.103.032149) · [Logical order](https://doi.org/10.1098/rspa.2021.0110)

Write $U_F$ for the number of observations accepted by rule $F$, and $V_F(t)$ for the number it accepts at target label $t$. If every possible source vector accepted by $F$ is also accepted by $G$, the counts satisfy $V_F(t)\le V_G(t)$ at every target. Each accepted observation on the left also contributes once on the right.

Suppose instead that neither rule implies the other, both events have positive counts, and their conditional target probabilities agree at every target. Call the common distribution $q$. The two joint-count vectors are $U_F q$ and $U_G q$. At least one total is no greater than the other, and every component of $q$ is nonnegative. The count test therefore accepts at least one false direction. Equal totals give two false directions. The same argument applies to a finite population by using event probabilities in place of counts.

<!-- page -->

## A positive table with noisy parity

Use each of the eight binary source triples four times. Give three observations target one if the first two bits differ, and target zero if they agree. Give the fourth the other label. This constructs 32 observations on all 16 possible joint keys. Each source triple has count four, so the three source bits are mutually independent and fair. The global target counts are 16 and 16. The construction fixes frequencies and involves no random sampling. [Canonical 1,304-byte input](parity-counts.json)

At reference 000 each singleton rule has target counts (8, 8). Matching source 1 and matching source 2 produce identical counts, although each accepts a source vector that the other rejects. The vector 011 supplies one direction and 101 the other. The full-match rule gives (3, 1). Divide the conditional target probabilities (3/4, 1/4) by the marginal probabilities (1/2, 1/2). The two arguments of its signed local logarithms are 3/2 and 1/2. The first has positive natural logarithm and the second negative. These are signed cumulative values before inversion into atoms. The first two bits change the target probabilities through their parity. Changing the third bit alone has no effect.

![At reference 000, the first rule has lower counts at both targets. Sources 011 and 100 refute the two implication directions.](figures/counts-and-implications.svg)

<a href="https://raw.githubusercontent.com/sepahead/pid-rs/main/assets/figures/counts-and-implications.png"><img src="../../../../assets/zoom.svg" alt="Zoom in" width="100" height="28"></a>

**Figure 1.** Each horizontal bar counts observations accepted by its rule at one target. Rule F alone accepts source triple 011. Rule G alone accepts 100.

There are 18 distinct nonconstant rules and 324 ordered pairs, including the 18 comparisons of a rule with itself. The count test accepts the 129 valid implications. Of the 195 invalid implications it accepts 42 and rejects 153. Equal conditional distributions are sufficient for a failure. Unequal distributions can also yield the wrong comparison. Matching source 1 alone gives (8, 8). Matching source 2, or matching sources 1 and 3 together, gives (9, 11). The former counts are smaller at both targets, although 011 matches the first rule only. The conditional distributions are (1/2, 1/2) and (9/20, 11/20). [Counts, ratios and every failing pair](expected.json)

<!-- page -->

## The same error with three target labels

The original example has two target labels. Complete three-source order recovery requires at least three target-count coordinates. The following refinement meets that necessary condition. Make two copies of each observation. Keep label zero on both copies of an original zero. Give one copy of every original one label one and the other label two. All three targets occur at the reference. Any old vector $(a,b)$ becomes $(2a,b,b)$, which preserves and reflects every componentwise inequality. The 64 observations occupy 24 keys. Singleton counts become (16, 8, 8), the full match gives (6, 1, 1), and the same 42 directions fail. [Canonical 1,872-byte input](three-target-counts.json) · [Three-target results](three-target-expected.json)

The count-table example answers a question about one observation design. It gives a counterexample to the claim that full joint support and statistical dependence between the target and the source tuple suffice for that design to distinguish all the rules. In these two full-support tables every invalid implication has an observed distinguishing source vector. The complete two-target record lists all these vectors for the 42 false directions that the count test accepts. No estimator, held-out outcome or uncertainty calculation is needed for this finite comparison.

## Reproduce the results

Run these commands from this directory with Python 3.10 or later. The ordinary and optimized modes use the same checks. They only read the supplied inputs.

```
python3 -I -S -B replay.py
python3 -I -S -B -O replay.py
```

The main calculation decodes and re-encodes the canonical input with the original count-table reader. It sums the weights of matching keys and tests implications using the minimal branches. The second calculation expands the 32 observations and compares sets of accepted source vectors. It constructs the registry from the 256 possible truth tables on eight patterns. It compares every rational factor, truth value and failing witness. In the JavaScript Object Notation (JSON) records, `13` means “match sources 1 and 3” and `2/13` means “match source 2, or match sources 1 and 3”. The matrix gives both the row and column order in `name_order`. The characters `T`, `F`, `-` and `!` mean a correctly accepted implication, a false acceptance, a correct rejection and a false rejection, respectively. [Branch calculation](check.py) · [Truth-table check](audit.py) · [Three-target check](refinement.py) · [Expected replay summary](replay-expected.json)

The original exploratory argument and two earlier arithmetic programs already used the noisy-parity example. Both original programs and their outputs are included. The first original judge required at least one false acceptance. It accepts a deliberate change from 42 to 41. Its original printed output says 42. The current check rejects the altered total, an omitted pair, a substituted pair with unchanged total, a false pattern witness and the other changes listed in the replay summary. The common question, original example and existing conclusions were known in advance. The new pair-level and three-target checks provide deterministic finite evidence. The general implication uses the elementary derivation above. A model-assisted source reading and repeated computations took place on the same host. Historical priority and independent human review remain open. [Original positive-count check](history/target/judge.py) · [Altered 41 record](history/target/controls/altered-41.json) · [Original five-table calculation](history/five-tables/check_agreement_patterns.py) · [Source identities and computational record](provenance.json)

<!-- page -->

## Rust implementation and computational cost

The default Rust function `pid_core::stable::categorical::discrete_sxpid3` takes four aligned categorical matrices and computes empirical information quantities using floating-point arithmetic in nats. This test indexes positive integer joint counts. Its exact rational output measures the finite counting and implication statements above. No new Rust function or runtime measurement is claimed. [Pinned Rust source](https://github.com/sepahead/pid-rs/blob/6a9f087be84bc21a89ff51e7da8e626e6883d73e/crates/pid-core/src/sxpid.rs) · [Engineering cost reference](../../../../RUST_IMPLEMENTATION_AND_COST.md)

The two inputs have three binary sources, two or three targets, and 16 or 24 occupied keys. The observation-based calculations expand at most 64 units. They check 36 positive signed logarithm arguments on the first input and 54 on the second. The first check also compares all 36 conditional target probabilities. For an existing list of rules, the direct calculation scans the occupied keys once per rule and target, with at most three source matches per branch in these examples. It compares a target count for each target and each ordered pair. The stored failure list gives the actual distinguishing source triples. Work and storage increase with the number of rules, comparisons, target labels, observations and integer bits. In an ordinary Python 3.15 run on an ARM64 Mac, the separate direct 32-observation process took 0.035 seconds and the truth-table check took 0.025 seconds, including process startup. These offline replays use the Python standard library. A failed check raises an exception and leaves input files intact. The full replay sets a 30-second timeout for each child process. There is no fitting, simulation, resampling or inference to a sampled population. [Measured runs](provenance.json)

To rebuild the artwork, run `python3 -I -S -B figures/draw.py --output figures`. It checks every reported count comparison before drawing the two bars for each target and the two source examples. The vector PDF uses `rsvg-convert`. To build the paper from a complete repository checkout, run `python3 -I -S -B build.py --output categorical-agreement-noisy-parity.pdf`. The build checks the native body against this Markdown, then uses Pandoc, LuaLaTeX, the shared report styles and the repository fonts. The data calculations run separately from rendering. [Figure source](figures/draw.py) · [Vector PDF](figures/counts-and-implications.pdf)

Cite Sepehr Mahmoudian, *When two source rules give the same target distribution* (2026), with the exact repository commit or release. Cite the defining authors for the original functional and the project citation for the software. [Software citation](../../../../CITATION.cff)
