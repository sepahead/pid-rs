# Exact information products from a three-source count file

Sepehr Mahmoudian, 26 November 2026. Revised 26 December 2026. Cite *Exact information products from a three-source count file* (2026) with the repository commit or release. [Software citation](../../../CITATION.cff) · [Printed report](../../../output/pdf/categorical-decoded-inversion.pdf)

<!-- body -->

## Which part of the calculation can be checked exactly?

Three categorical sources and one target produce one joint outcome per observation. A categorical variable takes one of a set of labels. A count file stores each distinct observed combination once and gives the number of observations with that combination. Can these counts determine the arguments of all 108 logarithms in this partial information decomposition (PID) with three sources?

They can for every file that the mathematical reader accepts. The 108 positions name 18 rules for matching sources, three information components and two stages of the calculation. Multiplying the contributions assigned to each lower rule, including the current rule once, recovers the original cumulative product. A reader can thus check the order, signs and weights before evaluating a floating-point logarithm. [Seven formal statements](stock/contract/JoinProof.template)

A **source rule** lists alternative groups of sources. It accepts an observation when every source in at least one group agrees with the query. Each group is nonempty. No group contains another. A **cumulative** value includes contributions from lower rules. An **atom** is the contribution assigned to one rule after accounting for those lower contributions. The **informative** component measures how much the source match restricts the whole sample. The **misinformative** component measures how much it restricts the observations with the given target. Subtracting the second information value from the first gives signed information. This report treats categorical shared exclusions. The measure is due to Makkeh, Gutknecht and Wibral. Möbius inversion on a partially ordered set is classical. This study proves a project-specific connection between an input reader and rational products. [Defining paper, sections II–IV](https://arxiv.org/abs/2002.03356v5) · [Rota, 1964](https://doi.org/10.1007/BF00531932)

**Which files count?** The mathematical reader takes 1 to 1,024 distinct rows in strictly increasing order of their three source states and then the target. Each state is a list of 1 to 64 strings. Each string contains 1 to 128 basic Latin letters, decimal digits, dots, underscores, colons or hyphens. Compare the lists in dictionary order by character code. Each positive count has at most 4,096 decimal digits, with no leading zero. The sum must be below $2^{8192}$. The complete file, with fixed field order, exact spelling and one final line feed, takes at most 4,194,304 bytes. [Exact format](stock/prerequisite/WholeModel.lean) · [Example](examples/negative.json)

<!-- page -->

## The same source observations with two different targets

Suppose that the source triple 000 occurs twice and 010 occurs once. In file A the target is always zero. In file B it equals the middle source value. Each query uses the source values and target of an observation. Consider the rule that requires sources 1 and 2 both to match. It selects two observations for the first triple and one for the second.

![Two three-observation files, their counts, and their different signed information products.](figures/count-products.svg)

<a href="https://raw.githubusercontent.com/sepahead/pid-rs/main/assets/figures/count-products.png"><img src="../../../assets/zoom.svg" alt="Zoom in" width="100" height="28"></a>

Let $N$ denote the number of observations, $U$ the number that match the source rule, $T$ the number with the query target, and $V$ the number satisfying both conditions. The informative factor is $N/U$. Multiplying it once per observation gives $(3/2)^2(3/1)=27/4$ in both files. File A has $T=N$ and $V=U$ at both outcomes. The misinformative product is also $27/4$, so the signed quotient is one. In file B, $T=V$ at both outcomes. The misinformative product is one and the signed quotient is $27/4$.

Taking the natural logarithm of each signed cumulative product and dividing by three gives the respective empirical means, zero and about 0.6365 nats. Logarithms turn multiplication into addition. In file B, source 2 alone already carries this mean. Requiring both sources adds zero after the lower contributions are removed. Page 11 shows the division. [File A](examples/uneven.json) · [File B](examples/revealing.json) · [All exact values in four worked files](examples/checked.json)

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

A separate finite reader recovered 2,160 rational products on 20 inputs, compared 648 reported quantities on six archived outputs, and rejected eight malformed files. The four worked files in this study were read by separate integer arithmetic and checked against 432 original Lean fixture values. These inputs share the formal definitions. The rational proof stops at the argument of the logarithm. Pages 7 and 8 give the later results on real means and rational intervals. Neither covers report file parsing or floating-point logarithms in Rust and Python. A sensor decision still needs a target, a test distribution and application loss. [Twenty-input result](examples/independent-finite.json) · [Worked comparison](examples/check.py) · [Reproduction commands](REPLAY.md)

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

The two calculations above use the same inverse. On 12 December a further proof added a recursion and checked intervals for typed reports. Page 8 gives its exact scope. The earlier type-only run and the first observer's failure on abbreviated names retain their recorded outcomes. [Proof terms and named assumptions](../../formal/sxpid3-decoded-real-means/observed/statements-and-axioms.txt)

<!-- page -->

## Does the submitted interval contain the value?

**A second formula.** Start each atom mean at zero. Write $v_i$ for the cumulative mean at rule $i$ and $a_i(k)$ for the value after $k$ passes. With $j\prec i$ for a strictly lower rule, update all 18 values at once.

$$
  a_i(0)=0,\qquad a_i(k+1)=v_i-\sum_{j\prec i}a_j(k).
$$

A rule accepts between one and seven of the eight agreement patterns. A strictly lower rule accepts more. Rules that accept seven stabilize on pass one. By induction the rules that accept at least $8-k$ stabilize by pass $k$, for $1\le k\le7$. The resulting sums recover every cumulative mean. This gives a unique answer by the same induction. The formula uses only the order. The proof of agreement uses the earlier inverse theorem. Both calculations share the rule list and event counts. [Recursion](../../formal/sxpid3-count-intervals/Additive.lean) · [Agreement](../../formal/sxpid3-count-intervals/Decoded.lean)

**What acceptance proves.** Give the checker the count bytes and 108 entries already in mathematical form. Each entry supplies a rational product, a sign and two rational endpoints. At each position the checker reconstructs the product $Q$ and compares it with one. It requires the submitted interval to contain one entire computed interval on a grid with step $2^{-p}$ nats. Each entry may use its own $p$ from 256, 384, 512, 768, 1024, 1536 or 2048. Overlap alone can miss the value.

If the check succeeds, the count reader accepts. All 108 products and signs are correct. Every interval contains $\ln(Q)/N$ and has width at most $2^{-160}$ nats. Outward rounding takes at most two grid steps in width here. Thus the 256-bit calculation itself supplies a passing interval since $2\cdot2^{-256}<2^{-160}$. For $Q=9/16$, write $\ln Q=\ln(9/8)-\ln 2$. Subtract the **upper** bound for $\ln 2$ at the lower end. [Proof and width calculation](../../formal/sxpid3-count-intervals/README.md) · [Exact implication](../../formal/sxpid3-count-intervals/Report.lean)

At $Q=1$ the computed endpoints are zero. The interval $[0,2^{-160}/3]$ passes with sign zero. Its upper endpoint has no finite binary expansion. Thus this result cannot validate the serialized report. A separate solver and proof of agreement with compiled Rust also remain open.

<!-- page -->

## Why 168 is a different count

Give each source one bit. It is 1 if that source agrees with the query. A rule is **monotone** when adding a matching source cannot change yes to no. For three sources there are eight patterns of matches, hence $2^8=256$ possible tables of answers. Test each change of a single 0 to a 1. Successive changes cover all inclusions. Exactly 20 tables pass. With four sources, 168 of $2^{16}$ tables pass.

![The 20 by 20 grid counts four-source rules. Compare this with the 108 entries for three sources.](figures/count-rules.svg)

<a href="https://raw.githubusercontent.com/sepahead/pid-rs/main/assets/figures/count-rules.png"><img src="../../../assets/zoom.svg" alt="Zoom in" width="100" height="28"></a>

**Count a second way.** Fix the fourth bit first at zero, then at one. The two remaining tables must each be monotone. Each yes in the first must also be a yes in the second. These conditions suffice because every single-bit change is now covered. There are 129 such ordered pairs of nonconstant three-source rules. Add 20 pairs with first table always no and 20 with second table always yes. One pair occurs twice. Thus $129+20+20-1=168$. Exclude the two constant answers to get 166 rules. [Gutknecht, Wibral and Makkeh, definition 1 and page 7](https://arxiv.org/abs/2008.09535v2)

<!-- page -->

## How to read one of the 108 positions

An admissible rule accepts the pattern in which all sources match. It rejects the pattern in which none match. Every accepted pattern contains a **minimal** accepted set of matches. To find one, remove sources as long as acceptance survives. Conversely, every pattern containing such a set passes by monotonicity. This gives exactly one family of alternative groups per rule. No group contains another. Minimal means that removing any member fails within that group. The groups need not have the same size. For example, accept source 1 alone or the pair 2 and 3 together.

**Position key.** For three sources there are $20-2=18$ rules. Give sources 1, 2 and 3 the numbers 1, 2 and 4. Add within a group. Thus group 3 needs sources 1 and 2, whereas group 4 needs only source 3. Semicolons separate rules below. A comma within parentheses means that either group suffices. Read left to right, then top to bottom. Start the rule index $i$ at zero.

$$
\begin{gathered}
 1\,;\ 2\,;\ 3\,;\ 4\,;\ 5\,;\ 6\,;\ 7\\
 (1,2)\,;\ (1,4)\,;\ (1,6)\,;\ (2,4)\,;\ (2,5)\,;\ (3,4)\\
 (3,5)\,;\ (3,6)\,;\ (5,6)\,;\ (1,2,4)\,;\ (3,5,6)
\end{gathered}
$$

**Check 129 by hand.** For each rule count the rules that accept all its minimal patterns. Acceptance then extends to every larger pattern. For rule 1 the permitted choices are $1,(1,2),(1,4),(1,6),(1,2,4)$. Applying the test in the order above gives

$$
 \begin{aligned}
 &(5+5+13+5+13+13+18)\\
 &\quad +(2+2+4+2+4+4)+(10+10+10+1+8)=129 .
 \end{aligned}
$$

Choose a stage $s$, zero for cumulative and one for atom. Choose a component $b$, zero for informative, one for misinformative and two for signed. The position is $54s+18b+i$, from 0 to 107. For source 2 alone the signed positions are 37 and 91. For sources 1 and 2 together they are 38 and 92. [Exact order](stock/prerequisite/RegistryData.lean) · [Position calculation](stock/prerequisite/A2Model.lean)

**How many values must we supply?** The 36 cumulative component values determine the remaining entries. They too come from a single table and may satisfy further constraints. Only 18 entries are signed atoms. Four sources would give $166\times3\times2=996$ entries in the same format. The three-source proof does not cover that larger report.

<!-- page -->

## When does the cumulative value equal the atom?

Take the ordered triples 000 twice and 010 once. The middle source gives the target. For every rule in the figure all alternative groups contain source 2. Thus each selects the two copies together or the single remaining row. The cumulative signed product is $(3/2)^2\,3=27/4$. The other 13 rules each allow at least one group of constant sources. They always match, so their cumulative products are one.

![Five rules give the same total. Subtraction leaves the full mean at source 2 alone.](figures/middle-source.svg)

<a href="https://raw.githubusercontent.com/sepahead/pid-rs/main/assets/figures/middle-source.png"><img src="../../../assets/zoom.svg" alt="Zoom in" width="100" height="28"></a>

**Start with the least restrictive rules.** A rule below another accepts every pattern it accepts. Below any always-matching rule the products are again one. Their atom products therefore stay one by successive division. Each of the five displayed rules includes the contribution from source 2 alone. This is the lowest displayed rule. Its product stays $27/4$. For each of the other four, dividing once by that product leaves one. The two routes to the top do not count source 2 twice.

**Correction.** At source 2 alone the two signed means coincide. An earlier guide implied otherwise. For sources 1 and 2 together the cumulative mean is about 0.6365 nats and the atom is zero. [Exact input](examples/revealing.json) · [Test of the labels and products](checks/FILES.md)

<!-- page -->

## Why seven passes are sufficient for three sources

For $n$ sources, a nonconstant monotone rule accepts from 1 through $2^n-1$ patterns. Moving to a strictly lower rule adds at least one pattern. Let $h$ be $2^n$ minus the number accepted. A strictly lower rule has smaller $h$. This order uses all possible patterns. Looking only at the patterns present in a file can merge the five rules of the example.

Let $v_i$ be a cumulative mean at rule $i$. Use the same component throughout. Let $k$ count completed passes. Set all starting atom values $a_i^{(0)}$ to zero. At each pass $k+1$, read only the results of pass $k$.

$$
 a_i^{(k+1)}=v_i-\sum_{j\prec i}a_j^{(k)} .
$$

Here $j\prec i$ denotes a strictly lower rule. The first pass is correct when $h=1$ because there is no such rule. If all entries through height $k$ are correct, every term subtracted at height $k+1$ is correct. Previously correct entries stay correct. Thus $2^n-1$ passes suffice. To work with products start at one and divide by every strictly lower atom product. Taking a logarithm and dividing by the positive total count gives the same recursion.

**Can the last pass matter?** For each rule in turn, set just its cumulative input to one and the others to zero. This tests each column of the linear map. It need not describe a physical distribution. The exact integer comparison gives the following differences at the top rule when only the bottom input is one. The sign is the earlier answer minus the final answer.

| Sources | Final pass | Difference | Nonzero entries in the inverse |
|---:|---:|---:|---:|
| 2 | 3 | $-2$ | 9 |
| 3 | 7 | $-48$ | 65 |
| 4 | 15 | $-1{,}680{,}384$ | 1,417 |

This tests simultaneous updates. A calculation that finishes lower rules first can use them immediately. [Both inverse identities and finite checks](checks/reference.py)

<!-- page -->

## Does the software return the correct label and sign?

**First check exact values.** One wrong label can leave a numerical comparison unchanged. On the file where source 2 gives the target, swap the labels at positions 37 and 38. Both products are $27/4$. The full entries differ. Lean checked the four literal input files against all $4\times108=432$ labelled products. It confirmed the inequality after the swap and rejected the attempted use of the original equality. Adding one newline to any of the four accepted files gives a rejected input. These are finite checks in addition to the general result for the mathematical reader.

**Then test finite precision.** For one, two or three observations there are 1, 2 or 5 ways to group equal labels in one ordered column. For three observations, all can match, all can differ or one of three pairs can match. With $n$ source columns and one target, this gives $1+2^{n+1}+5^{n+1}$ tables up to renaming within columns.

| Sources | Tables | Signed mean atoms exactly zero | Returned as nonzero |
|---:|---:|---:|---:|
| 2 | 134 | 347 | 48 |
| 3 | 642 plus 4 examples | 10,243 | 1,172 |
| 4 | 3,158 | 515,627 | 13,164 |

Use the general Rust calculation once per table. For four sources, 8,202 of the 13,164 residuals were negative and 4,962 were positive. The largest magnitude was below $8.33\times10^{-17}$ nats. No mathematically nonzero signed atom had the wrong sign on these inputs. Atoms with very small true magnitudes can occur on larger tables. Do not force small numbers to zero. Compare exact products when the sign matters.

**Size of the test.** Count one term per occupied row and one per table for the mean. This gives 502, 2,515 and 12,502 terms for two, three and four sources. At each rule, test three components for the atom and for the cumulative value rebuilt by addition. Repeat the first two cases with the specialised routines. Each build gives

$$
6[2(4\cdot502+18\cdot2515)+166\cdot12502]=13{,}019{,}328
$$

comparisons, including repeated data. The largest absolute difference from the rounded reference was below $2.23\times10^{-16}$ nats.

**Limits.** The tolerance of $10^{-12}$ nats tests numerical agreement. It cannot certify exact zeros. These computations use categorical observations and do not test sampling accuracy or a continuous estimator. [Plan](checks/PLAN.md) · [Results and replay](checks/REVIEW.md)

<!-- page -->

## Can one small-number cutoff preserve the right sign?

Take a signed mean atom in nats. A simple rule would set it to zero if its magnitude is below a common cutoff. Compare these two different count tables. Both use categorical shared exclusions.

**A. A true zero.** Take source triples 000, 001 and 010 once each. The target is always zero. The informative and misinformative factors coincide for every match. Subtracting lower terms preserves that equality. Require sources 2 and 3 both to match. The [Rust calculation](checks/residue.json) subtracted two rounded values near 0.095894 and returned about $-4.16\times10^{-17}$ nats.

**B. A negative mean.** Start with triples 101, 110 and 111 once each, with targets 1, 1 and 0. Put $m=10^{17}$. Add triple 122 with target 0 on $m$ observations and target 1 on $2m$ observations. Now $N=3(1+m)$. Match source 2 **or** 3. The only lower rule also accepts source 1. It always matches and gives signed product one.

For each query divide its target fraction among matches by its fraction overall. For the first two queries this is $(1/2)/(2/3)=3/4$ each. For the third and the two new queries the fractions coincide. The atom product is $(3/4)^2=9/16$. The exact mean is $\ln(9/16)/N$. Its magnitude is less than $3\times10^{-18}$ nats. To check this, integrate $1/t$ from $t=1$ to $16/9$. The integrand stays strictly below one after the first endpoint. Thus $\ln(16/9)<7/9$. Divide by $N$.

![A rounding error at a true zero is larger than a genuine negative mean on another table.](figures/small-sign.svg)

<a href="https://raw.githubusercontent.com/sepahead/pid-rs/main/assets/figures/small-sign.png"><img src="../../../assets/zoom.svg" alt="Zoom in" width="100" height="28"></a>

The second value comes from counts. We did not run Rust on the expanded table. Check the product against one before rounding. A negative mean alone says nothing about statistical significance. [Calculation and adverse cases](checks/SMALL.md) · [Replay](checks/small.py)
