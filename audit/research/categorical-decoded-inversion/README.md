# Exact information products from a three-source count file

Sepehr Mahmoudian, 26 November 2026. Revised 1 December 2026. Cite *Exact information products from a three-source count file* (2026) with the repository commit or release. [Software citation](../../../CITATION.cff) · [Printed report](../../../output/pdf/categorical-decoded-inversion.pdf)

<!-- body -->

## Which part of the calculation can be checked exactly?

Three categorical sources and one target produce one joint outcome per observation. A categorical variable takes one of a set of labels. A count file stores each distinct observed combination once and gives the number of observations with that combination. Can these counts determine the arguments of all 108 logarithms in the specified three-source decomposition?

They can for every file that the mathematical reader accepts. The 108 positions name 18 rules for matching sources, three information components and two stages of the calculation. Multiplying the contributions assigned to each lower rule, including the current rule once, recovers the original cumulative product. A reader can thus check the order, signs and weights before evaluating a floating-point logarithm. [Seven formal statements](stock/contract/JoinProof.template)

A **source rule** lists alternative groups of sources. It accepts an observation when every source in at least one group agrees with the query. Each group is nonempty. No group contains another. A **cumulative** value includes contributions from lower rules. An **atom** is the contribution assigned to one rule after accounting for those lower contributions. The **informative** component measures how much the source match restricts the whole sample. The **misinformative** component measures how much it restricts the observations with the given target. Subtracting the second information value from the first gives signed information. The finite categorical measure is due to Makkeh, Gutknecht and Wibral. Möbius inversion on a partially ordered set is classical. This study proves a project-specific connection between an input reader and rational products. [Defining paper, sections II–IV](https://arxiv.org/abs/2002.03356v5) · [Rota, 1964](https://doi.org/10.1007/BF00531932)

<!-- page -->

## The same source observations with two different targets

Suppose that the source triple 000 occurs twice and 010 occurs once. In file A the target is always zero. In file B it equals the middle source value. Each query uses the source values and target of an observation. Consider the rule that requires sources 1 and 2 both to match. It selects two observations for the first triple and one for the second.

![Two three-observation files, their counts, and their different signed information products.](figures/count-products.svg)

Let $N$ denote the number of observations, $U$ the number that match the source rule, $T$ the number with the query target, and $V$ the number satisfying both conditions. The informative factor is $N/U$. Multiplying it once per observation gives $(3/2)^2(3/1)=27/4$ in both files. File A has $T=N$ and $V=U$ at both outcomes. The misinformative product is also $27/4$, so the signed quotient is one. In file B, $T=V$ at both outcomes. The misinformative product is one and the signed quotient is $27/4$.

Taking the natural logarithm of each signed product and dividing by three gives the respective empirical means, zero and about 0.6365 nats. The natural logarithm explains why multiplication of factors represents addition of the corresponding information values. [File A](examples/uneven.json) · [File B](examples/revealing.json) · [All exact values in four worked files](examples/checked.json)

<!-- page -->

## Exact decoded products for all 18 rules

Index the distinct observed outcomes by $z$, with positive integer counts $c_z$ and total $N=\sum_z c_z$. For a rule $i$, let $U_i(z)$ and $V_i(z)$ be the source and intersection counts defined on page 2. Write $T(z)$ for the target count. The observation itself matches every admitted rule. Thus $V_i(z)\geq c_z>0$, and every denominator below is positive. The three dimensionless cumulative products are

$$
C_i^+=\prod_z \left(\frac{N}{U_i(z)}\right)^{c_z},\qquad
C_i^-=\prod_z \left(\frac{T(z)}{V_i(z)}\right)^{c_z},\qquad
C_i^{\rm s}=\frac{C_i^+}{C_i^-}.
$$

Write $j\preceq i$ when every source-agreement pattern accepted by $i$ is also accepted by $j$. A lower rule can accept more patterns. This order uses logical inclusion on all eight patterns of three bits. Two rules can select the same observations in a particular file. Such an equality on one sample leaves their logical order intact.

**Decoded rational inversion.** For every byte string the mathematical reader accepts, the 108 entries have the expected stage, component, source rule and positive rational value. Let $P_i^c$ be the atom product at rule $i$ for component $c$ (informative, misinformative or signed). Then

$$
C_i^c=\prod_{j\preceq i} P_j^c,\qquad P_i^{\rm s}=P_i^+/P_i^- .
$$

Each lower term occurs exactly once. Inversion commutes with multiplying the per-outcome factors raised to their observed counts. If the input reader rejects the file, the 54-entry cumulative reader and the 108-entry reader both return no result. The integer pairs returned by the former reader can retain common factors. The comparison uses equality of rational values. [Reader and grouping](stock/prerequisite/A1Model.lean) · [Stages and positions](stock/prerequisite/A2Model.lean)

<!-- page -->

## Why the inverse recovers the cumulative products

At an occupied outcome the prior count proof equates the computed source match and target intersection to their defining sums. Multiplying over the returned observations gives the cumulative factors. Repeating every observation $k$ times raises each full product to its $k$th power and multiplies $N$ by $k$. For positive integer $k$, the normalized logarithmic mean therefore stays the same. A second count file must still meet the input limits.

For the 18 rules form the matrix with entry one precisely when $j\preceq i$, and zero otherwise. Reading a row as instructions to multiply gives the product of the lower atoms. The Möbius matrix is its integer inverse. Reading a positive coefficient as a repeated factor and a negative coefficient as a repeated reciprocal gives a rational operation for each inverse row. The stock proof checks both matrix compositions. In each row, cancelling factors with opposite exponents leaves one copy of the original variable. Either composition thus gives the input on every vector of positive rationals. Finite multiplication and integer powers commute with componentwise quotients and with multiplication over observations weighted by their counts. This proves the claims for the decoded positive factors. [Both inverse identities](stock/prerequisite/A2Proof.lean) · [Multiplicity of every lower entry](stock/prerequisite/CountProof.lean)

In a two-observation file, one zero bit and one one bit are each copied to all three sources and the target. Its informative cumulative product is four at every rule. With two copies of each observation the product is sixteen. The bottom informative atom has product four in the first file and sixteen in the second. Every other informative atom has product one in both files. Transposing the order uses the wrong interval. In another file, the three outcomes 1011, 1101 and 1110 each have count one. For the rule “source 2 or source 3 matches,” the informative and misinformative atom products are $9/4$ and $4$. Their quotient $9/16$ is positive and its logarithm is negative. Reversing that quotient changes the sign. [Copy example](examples/copy.json) · [Negative example](examples/negative.json)

<!-- page -->

## What the executions establish

The number 108 counts outputs. The original 19 cumulative-product declarations connect the byte reader to the counted factors. A separate group of 38 algebraic declarations checks the inverse, weighting and six labeled groups of 18 positions. Two further declarations establish the exact multiplicity of each lower rule. Seven joined declarations use these original proofs and derive positivity from a successful decode. [Original cumulative evidence](stock/preceding/cumulative-products.tar.gz) · [Original inversion and multiplicity evidence](stock/preceding/algebra-and-multiplicity.tar.gz) · [Joined proof](stock/JoinProof.lean)

Stock Lean 4.34.1 compiled the joined proof and replayed its complete loaded constants map in a fresh environment at trust zero. The official replay checks eligible definitions and theorems, admits permitted axioms as declarations, and skips unsafe and partial declarations. A separate expression reader loaded compiled modules at trust level 1,025 and checked all seven transitive dependency sets and each complete statement and proof. Each uses only propositional extensionality, quotient soundness and classical choice as axioms. The compiler and kernel remain trusted. [Complete native streams](stock/observed/native-streams.tar.gz) · [Ordinary return](stock/observed/ordinary.json) · [Optimized return](stock/observed/optimized.json)

The first preliminary run lacked a required compiled module. A second compiled the examples but exceeded the host memory limit during their combined fresh check with the three proof imports. The final field separately replayed the example module and the complete joint proof imports. It then replayed the proof and audit modules. Each of two runs executed 19 native commands. The seven statement and proof records contain 1,596 expression nodes. Three false numerical or domain assertions failed, as did a request for an unregistered theorem name. Both runs gave identical complete outputs. The proof candidate existed before this operational split. No empirical holdout or independent human review was used. [Original measurements](stock/history/RESOURCES.json) · [Joined scope](stock/contract/TASK.md)

<!-- page -->

## Rust implementation and computational cost

The stable default-feature averaged categorical function accepts two to four categorical source matrices, a categorical target and explicit resource and cancellation controls. On observed data it computes empirical shared-exclusions atoms in nats. At three sources this study supplies an exact rational reference for comparing a specified Rust output under a declared tolerance and label order. The entry is `discrete_sxpid_n_averaged_with_budget_and_cancellation`. Some mathematically admitted files would be impractical to evaluate with bounded time or memory. [Rust function and resource controls](../../../crates/pid-core/src/sxpid.rs) · [Method catalog](../../../METHODS.md)

Let $K$ count distinct observed joint outcomes, $N$ observations and $D$ categorical columns. For the fixed 18 rules, a direct scan visits $O(18K^2)$ pairs of outcomes, with up to $O(D)$ comparisons per pair. Counted input avoids expanding all $N$ observations. The 18-node inversion uses a fixed number of rational products and divisions. Integer operand sizes grow with the counts. The input grammar admits 1 to 1,024 distinct joint outcomes, at most four mebibytes (one mebibyte is $2^{20}$ bytes) including the final line feed, and at most 8,192 binary digits in the positive total. There is no fitting or resampling.

A separate finite reader recovered 2,160 rational products on 20 inputs, compared 648 reported quantities on six archived outputs, and rejected eight malformed files. The four worked files in this study were read by separate integer arithmetic and checked against 432 original Lean fixture values. These inputs share the formal definitions. The original rational proof stops at the argument of the logarithm. Page seven gives the later exact-real theorem. Certificate serialization, floating-point logarithm evaluation in Rust and Python, and outward rounding for all outputs remain open. A sensor decision still needs a target, a test distribution and application loss. [Twenty-input result](examples/independent-finite.json) · [Worked comparison](examples/check.py) · [Reproduction commands](REPLAY.md)

AI-assisted work proposed proof bodies and reviewed them under a fixed mathematical predicate. The native kernel and exact arithmetic checks supply the evidence. In the two selected joined runs, peak resident process-group memory was about 1.014 and 1.016 billion bytes. These are proof-checking measurements on the retained Apple Silicon installation. No estimator latency was measured. Cite Sepehr Mahmoudian, *Exact information products from a three-source count file* (2026), with the repository commit or release. [Software citation](../../../CITATION.cff)

<!-- page -->

## From the returned product to an empirical mean

Let $z$ run over the occupied source and target combinations, $c_z$ be the count of $z$, and $N=\sum_z c_z>0$ the observation count. For a matching rule $i$, let $q_i(z)>0$ be the informative, misinformative or signed factor at that row. Repeated observations contribute repeated factors. A natural logarithm converts the product to a sum in nats. For the product before inversion,
$$
 \frac{\ln\!\left(\prod_z q_i(z)^{c_z}\right)}{N}
 = \sum_z \frac{c_z}{N}\ln q_i(z).
$$
For an atom, let $\mu_{ij}$ be entry $(i,j)$ of the inverse of the incidence matrix of the 18 rules. On the right, replace $\ln q_i(z)$ by $\sum_j\mu_{ij}\ln q_j(z)$. On the left, use the product of the cumulative products raised to the same integer powers. A negative exponent gives a reciprocal in the product and a negative coefficient after taking logarithms. Finite sums over rules and occupied outcomes commute.

**Formal result.** Six Lean declarations prove that $N$ and the occupied factors are positive, that the two means agree, that comparing the product with one gives the exact sign, that the signed atom is the difference of the component atoms, and that each real mean belongs to its specified output position. These conclusions hold for every file accepted by the mathematical reader. The count table defines an empirical distribution without a sampling assumption. The exact sign test on a given accepted table uses only rational arithmetic. [Model and statements](../../formal/sxpid3-decoded-real-means/README.md)

For outcomes 1011, 1101 and 1110, each observed once, the last bit gives the target. Accept a match on source 2 or 3. Source counts are $2,2,3$, target counts $2,2,1$, and intersection counts $1,1,1$. The informative atom product is $9/4$ and the misinformative atom product is $4$. The only strict lower rule accepts a match on constant source 1, so it contributes a factor of one. The signed atom has mean $\ln(9/16)/3<0$ nats. This supplies a regression check on the direction of subtraction. [Input controls](../../formal/sxpid3-decoded-real-means/FixedSourceControls.lean)

Both calculations of the atom use the same verified inverse. A separate real inverse built recursively from the order, a second solver, universal checks on reported intervals, and correspondence with compiled Rust remain open. The earlier type-only run and the first observer's failure on abbreviated names retain their recorded outcomes. [Proof terms and named assumptions](../../formal/sxpid3-decoded-real-means/observed/statements-and-axioms.txt)
