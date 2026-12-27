# Two calculations of the three-source categorical products

Sepehr Mahmoudian, 2026.

[Read the printable report](../../../output/pdf/categorical-decoded-product-checks.pdf)

<!-- body -->

Can two different orders of calculation recover the same signed contribution at the same source rule? This study gives executable examples for the finite categorical shared-exclusions measure of Makkeh, Gutknecht and Wibral (MGW). The tests can detect a change of source order, a reversed rule comparison, a lost observation count or a wrong sign. The evidence consists of twenty input files and two exact calculations. [Defining paper](https://arxiv.org/abs/2002.03356v5) · [Original questions and selection rule](original/field/TASK.md)

## What is counted

There are three named source variables and one target variable. Each takes values from a finite set of labels. An observation gives one value for each variable. Several observations can give the same four values. A frequency table has one entry for each distinct observed combination. Its positive integer count gives the number of those observations. Let $N$ be the sum of all counts. Give each observation probability $1/N$. This defines a probability distribution on the supplied table. The test needs no assumption about independence between observations. [Exact input files](original/field/words/)

Fix one observed combination of values. A source group matches when all its named source values agree with this combination. A rule specifies one or more alternative source groups. It accepts an observation when at least one entire group matches. Delete any group that contains another group of the same rule. This leaves 18 different rules for three sources. One rule lies below another when a match to the latter implies a match to the former. For each rule let $U$ be the number of matching observations, $n_t$ the number with the reference target value, and $V$ the number satisfying both requirements. The reference observation occurs in the table, so $U,n_t,V$ are positive.

The two local redundancy values use $\ln(N/U)$ and $\ln(n_t/V)$. MGW calls these the informative and misinformative parts. Their difference is the signed local value. At each rule subtract the contributions assigned to all strictly lower rules to obtain the contribution assigned to that rule alone, called its atom. The values before this subtraction are called cumulative here. Use natural logarithms throughout. An average in nats equals $\ln(Q)/N$ when $Q$ is the product of the ratios over all observations, with each repeated observation included. A product below one gives a negative average. The product is dimensionless.

<!-- page -->

## A calculation a reader can repeat

Use three observations. In two, all sources and the target are zero. In one, the first source and target are one and the other two sources are zero. For the rule that requires the first source to match, the two zeros each give the informative ratio $3/2$ and the one gives $3$. The product is $27/4$. The target equals the first source, so all three target-conditioned ratios are one. The signed cumulative mean at that rule is $\ln(27/4)/3$, about $0.6365$ nats. The signed atom there has the same value. Every other signed atom is zero on this table. Now keep the sources and give every observation the same target. The informative product remains $27/4$. Its misinformative counterpart also equals $27/4$. Their quotient is one and the signed mean is zero. The two target assignments have identical source margins. A source margin alone cannot establish a signed target contribution. [Copy target](original/field/words/asymmetric.json) · [Constant target](original/field/words/constant.json)

A separate input has three equally weighted observations. One of its signed atom products is $9/16$. Replacing that value by one loses a strictly negative contribution. Duplicating every observation in a table squares each product and doubles $N$. The normalized mean stays the same. For example, one observation at each value of a copied fair bit gives the bottom informative product four. Two observations at each value give sixteen. [Negative example](original/field/words/old-negative.json) · [One observation at each value](original/field/words/common.json)

![Each observation is used as a reference for the source-2-or-source-3 rule. The figure shows the counts that produce a negative atom.](figures/negative-atom.svg)

<a href="https://raw.githubusercontent.com/sepahead/pid-rs/main/assets/figures/negative-atom.png"><img src="../../../assets/zoom.svg" alt="Zoom in" width="100" height="28"></a>

<!-- page -->

## What the two programs check

The first program expands each count, tests each source rule on the observations, and obtains atoms by division at each reference observation. It then multiplies those local factors. The reference program counts matches on the grouped input, combines factors with their multiplicities and uses the integer inverse of the rule-order matrix. Both programs output reduced rational numbers. The rule names accompany the numbers. The two programs share the input panel and the mathematical definition. [First program](original/attempt/reader.py) · [Arithmetic reference](original/field/arithmetic.py) · [Names, rule order and output](original/field/PROTOCOL.md)

There are 18 rules, two kinds of value and three components (informative, misinformative and signed). This gives 108 coordinates per input. The two routes agreed on all **2,160 products**. The run also checked the 324 ordered rule comparisons on each input. It recomposed all 54 cumulative values on each file and checked the top signed product against the direct target–sources mutual information. Six stored input–certificate pairs supplied 648 original rational values. The inputs include all six source permutations of a multiple-token example, replication, relabeling, independent variables and a negative signed atom. Eight malformed input files were refused. Nine separate changes to a purported valid output were also refused. The historical ordinary and optimized runs retain every return status and output. All test inputs were fixed and visible. [File register](original/field/ROSTER.json) · [Ordinary result](original/attempt/ordinary/ACCEPTED.json) · [Optimized result](original/attempt/optimized/ACCEPTED.json)

## Run the check

From this directory use the system Python 3 interpreter and its standard library.

~~~
python3 -I -S -B check.py
python3 -I -S -B -O check.py
~~~

Both commands rerun the original reader and compare its output with the stored execution, a second mathematical calculation and the original six certificates. The replay uses the current interpreter and enforces ten seconds per reader call. The original execution also used a macOS process sandbox, a frozen interpreter and a separate memory limit. The portable check reproduces the arithmetic and input refusals. The original environment records describe the earlier execution. [Portable checker](check.py) · [Original environment and protected field](original/field/FROZEN.json)

<!-- page -->

## Rust implementation and computational cost

The input to this research reader contains at most 64 occupied combinations, at most 128 expanded observations and at most 65,536 bytes. There are three sources. Each state is a list of 1 to 64 tokens with 1 to 128 characters per token. Only the 52 unaccented English letters, ten digits, period, underscore, colon and hyphen are admitted. Each uses one byte in the ASCII character encoding. Positive counts are decimal strings and the four-value keys must be distinct and sorted. For a table with $N$ expanded observations the direct reader compares each reference observation with every observation at each of the 18 rules. Reading labels also depends on their lengths. Computing the atom factors can inspect 18 lower positions for each rule. Exact multiplication, raising to powers and division use arbitrary-size integers. Their cost depends on the bit lengths of the products. The expanded observation list uses space proportional to $N$ plus the stored labels and the 18-rule arrays. Each check runs offline. A malformed file returns status 2. A timeout stops the replay as a failure.

The default Rust function `pid_core::stable::categorical::discrete_sxpid3` takes four aligned categorical matrices and returns floating-point atoms in nats. These two Python routes are exact research references for the stated bounded inputs. This comparison makes no measurement of Rust elapsed time or rounding error. It supplies no calibration on new data, no check of a continuous estimator and no theorem for all possible files. The general stock-checked statement about the decoded rational products has its own proof and premises. [Rust categorical code](https://github.com/sepahead/pid-rs/blob/6a9f087be84bc21a89ff51e7da8e626e6883d73e/crates/pid-core/src/sxpid.rs) · [Implementation and cost](../../../RUST_IMPLEMENTATION_AND_COST.md)

Cite this contribution as Sepehr Mahmoudian, *Two calculations of the three-source categorical products* (2026). Include the exact repository commit or release. Cite Makkeh, Gutknecht and Wibral for the measure and use the software citation for pid-rs. [Original paper](https://doi.org/10.1103/PhysRevE.103.032149) · [Software citation](../../../CITATION.cff)
