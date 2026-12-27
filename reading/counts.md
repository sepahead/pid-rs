[Previous · Definitions, earlier work and project additions](methods.md) · [Guide](../MATHEMATICAL_RESULTS_GUIDE_CURRENT.md) · [PDF pp. 31–37](../output/pdf/mathematical-results-guide-current.pdf) · [Next · Which rows enter the calculation?](events.md)

# From three inputs to 108 values

Count the rules, recover the individual contributions and test their signs. See where 168 and 166 enter for four inputs.

[Definitions and a worked example](start.md)

---

### From a count file to 108 real information values

A row records one distinct combination of three source labels and a target label. Its positive count says how many observations have that combination. The accepted file defines the entire empirical distribution. A match on any one of the source groups in a rule is sufficient. All labels in that group must agree. Makkeh, Gutknecht and Wibral define the categorical shared-exclusions measure used here. [Defining paper](https://doi.org/10.1103/PhysRevE.103.032149)

**What the proof adds.** At each occupied row, count the observations that match the source rule, the target, and both. These counts give the informative, misinformative and signed factors. First multiply the factors over observations, or first take the logarithm at each row and average with its count. Six new Lean declarations prove that the two calculations agree at each of the 108 returned positions. These positions cover 18 rules, three components, and values before and after the lower contributions are removed. Both calculations use the same inverse matrix to remove those contributions. [Exact definitions and proof](../audit/formal/sxpid3-decoded-real-means/README.md)

**A negative contribution.** The three equally frequent outcomes are 1011, 1101 and 1110. The final bit is the target. For a match on source 2 or source 3 the informative product is $`(3/2)(3/2)(3/3)=9/4`$. The target counts are $`2,2,1`$. Each match contains just one row with the query target. The misinformative product is $`2\cdot2\cdot1=4`$. The only lower rule also accepts a match on source 1. That source is constant, so both lower products are one. Removing them leaves the two products unchanged. Their quotient is $`9/16`$. The exact signed mean is $`\ln(9/16)/3<0`$ nats. Comparing the positive product with one gives all three possibilities, including exact cancellation. This comparison supplies a reference when rounded software values are near zero. [Worked counts and printed proof](../output/pdf/categorical-decoded-inversion.pdf)

**Why 108, 166 and 168 differ.** Record a 1 for each input that matches the query and 0 otherwise. A rule is monotone if changing a 0 to a 1 cannot turn acceptance into rejection. To count the rules for three sources, list the 256 possible tables of answers on the eight input patterns. Discard a table if a single such change violates monotonicity. This leaves 20 tables. Exclude the two constant answers. Each of the remaining 18 rules accepts the full match and rejects the pattern with no matches. Keep each accepted set for which no proper subset is accepted. These are the groups in the rule. They can have different sizes. Four sources give 65,536 tables on 16 patterns. The same test leaves 168 monotone tables and 166 nonconstant ones.

There are only **18 signed atoms** for three sources. At each rule, two cumulative components determine the signed difference. Compute each component’s atom by subtracting each strictly lower atom once, starting at the bottom. This determines all 108 entries from 36 cumulative inputs. The inputs come from one table and can obey further constraints. Repeating the count at four sources gives $`166\times3\times2=996`$ entries if we use the same format. The three-source proof does not cover that larger report.

The new order recursion and the interval proof appear below. A separate solver and compiled software remain open. Ten recovered studies give the original definitions, finite tests and recorded failures. [Study index](../audit/research/categorical-studies-index.md)

---

## Why 168 is a different count

Give each source one bit. It is 1 if that source agrees with the query. A rule is **monotone** when adding a matching source cannot change yes to no. For three sources there are eight patterns of matches, hence $`2^8=256`$ possible tables of answers. Test each change of a single 0 to a 1. Successive changes cover all inclusions. Exactly 20 tables pass. With four sources, 168 of $`2^{16}`$ tables pass.

![The 20 by 20 grid counts four-source rules. Compare this with the 108 entries for three sources.](../assets/figures/count-rules.png)

[![Zoom in](../assets/zoom.svg)](https://raw.githubusercontent.com/sepahead/pid-rs/main/assets/figures/count-rules.png) The 20 by 20 grid counts four-source rules. Compare this with the 108 entries for three sources. [Original figure](../audit/research/categorical-decoded-inversion/figures/count-rules.svg)

**Count a second way.** Fix the fourth bit first at zero, then at one. The two remaining tables must each be monotone. Each yes in the first must also be a yes in the second. These conditions suffice because every single-bit change is now covered. There are 129 such ordered pairs of nonconstant three-source rules. Add 20 pairs with first table always no and 20 with second table always yes. One pair occurs twice. Thus $`129+20+20-1=168`$. Exclude the two constant answers to get 166 rules. [Gutknecht, Wibral and Makkeh, definition 1 and page 7](https://arxiv.org/abs/2008.09535v2)

---

## How to read one of the 108 positions

An admissible rule accepts the pattern in which all sources match. It rejects the pattern in which none match. Every accepted pattern contains a **minimal** accepted set of matches. To find one, remove sources as long as acceptance survives. Conversely, every pattern containing such a set passes by monotonicity. This gives exactly one family of alternative groups per rule. No group contains another. Minimal means that removing any member fails within that group. The groups need not have the same size. For example, accept source 1 alone or the pair 2 and 3 together.

**Position key.** For three sources there are $`20-2=18`$ rules. Give sources 1, 2 and 3 the numbers 1, 2 and 4. Add within a group. Thus group 3 needs sources 1 and 2, whereas group 4 needs only source 3. Semicolons separate rules below. A comma within parentheses means that either group suffices. Read left to right, then top to bottom. Start the rule index $`i`$ at zero.

```math
\begin{gathered}
 1\,;\ 2\,;\ 3\,;\ 4\,;\ 5\,;\ 6\,;\ 7\\
 (1,2)\,;\ (1,4)\,;\ (1,6)\,;\ (2,4)\,;\ (2,5)\,;\ (3,4)\\
 (3,5)\,;\ (3,6)\,;\ (5,6)\,;\ (1,2,4)\,;\ (3,5,6)
\end{gathered}
```

**Check 129 by hand.** For each rule count the rules that accept all its minimal patterns. Acceptance then extends to every larger pattern. For rule 1 the permitted choices are $`1,(1,2),(1,4),(1,6),(1,2,4)`$. Applying the test in the order above gives

```math
 \begin{aligned}
 &(5+5+13+5+13+13+18)\\
 &\quad +(2+2+4+2+4+4)+(10+10+10+1+8)=129 .
 \end{aligned}
```

Choose a stage $`s`$, zero for cumulative and one for atom. Choose a component $`b`$, zero for informative, one for misinformative and two for signed. The position is $`54s+18b+i`$, from 0 to 107. For source 2 alone the signed positions are 37 and 91. For sources 1 and 2 together they are 38 and 92. [Exact order](../audit/research/categorical-decoded-inversion/stock/prerequisite/RegistryData.lean) · [Position calculation](../audit/research/categorical-decoded-inversion/stock/prerequisite/A2Model.lean)

**How many values must we supply?** The 36 cumulative component values determine the remaining entries. They too come from a single table and may satisfy further constraints. Only 18 entries are signed atoms. Four sources would give $`166\times3\times2=996`$ entries in the same format. The three-source proof does not cover that larger report.

---

## When does the cumulative value equal the atom?

Take the ordered triples 000 twice and 010 once. The middle source gives the target. For every rule in the figure all alternative groups contain source 2. Thus each selects the two copies together or the single remaining row. The cumulative signed product is $`(3/2)^2\,3=27/4`$. The other 13 rules each allow at least one group of constant sources. They always match, so their cumulative products are one.

![Five rules give the same total. Subtraction leaves the full mean at source 2 alone.](../assets/figures/middle-source.png)

[![Zoom in](../assets/zoom.svg)](https://raw.githubusercontent.com/sepahead/pid-rs/main/assets/figures/middle-source.png) Five rules give the same total. Subtraction leaves the full mean at source 2 alone. [Original figure](../audit/research/categorical-decoded-inversion/figures/middle-source.svg)

**Start with the least restrictive rules.** A rule below another accepts every pattern it accepts. Below any always-matching rule the products are again one. Their atom products therefore stay one by successive division. Each of the five displayed rules includes the contribution from source 2 alone. This is the lowest displayed rule. Its product stays $`27/4`$. For each of the other four, dividing once by that product leaves one. The two routes to the top do not count source 2 twice.

**Correction.** At source 2 alone the two signed means coincide. An earlier guide implied otherwise. For sources 1 and 2 together the cumulative mean is about 0.6365 nats and the atom is zero. [Exact input](../audit/research/categorical-decoded-inversion/examples/revealing.json) · [Test of the labels and products](../audit/research/categorical-decoded-inversion/checks/FILES.md)

---

## Why seven passes are sufficient for three sources

For $`n`$ sources, a nonconstant monotone rule accepts from 1 through $`2^n-1`$ patterns. Moving to a strictly lower rule adds at least one pattern. Let $`h`$ be $`2^n`$ minus the number accepted. A strictly lower rule has smaller $`h`$. This order uses all possible patterns. Looking only at the patterns present in a file can merge the five rules of the example.

Let $`v_i`$ be a cumulative mean at rule $`i`$. Use the same component throughout. Let $`k`$ count completed passes. Set all starting atom values $`a_i^{(0)}`$ to zero. At each pass $`k+1`$, read only the results of pass $`k`$.

```math
 a_i^{(k+1)}=v_i-\sum_{j\prec i}a_j^{(k)} .
```

Here $`j\prec i`$ denotes a strictly lower rule. The first pass is correct when $`h=1`$ because there is no such rule. If all entries through height $`k`$ are correct, every term subtracted at height $`k+1`$ is correct. Previously correct entries stay correct. Thus $`2^n-1`$ passes suffice. To work with products start at one and divide by every strictly lower atom product. Taking a logarithm and dividing by the positive total count gives the same recursion.

**Can the last pass matter?** For each rule in turn, set just its cumulative input to one and the others to zero. This tests each column of the linear map. It need not describe a physical distribution. The exact integer comparison gives the following differences at the top rule when only the bottom input is one. The sign is the earlier answer minus the final answer.

| Sources | Final pass | Difference | Nonzero entries in the inverse |
|---:|---:|---:|---:|
| 2 | 3 | $`-2`$ | 9 |
| 3 | 7 | $`-48`$ | 65 |
| 4 | 15 | $`-1{,}680{,}384`$ | 1,417 |

This tests simultaneous updates. A calculation that finishes lower rules first can use them immediately. [Both inverse identities and finite checks](../audit/research/categorical-decoded-inversion/checks/reference.py)

---

## Does the software return the correct label and sign?

**First check exact values.** One wrong label can leave a numerical comparison unchanged. On the file where source 2 gives the target, swap the labels at positions 37 and 38. Both products are $`27/4`$. The full entries differ. Lean checked the four literal input files against all $`4\times108=432`$ labelled products. It confirmed the inequality after the swap and rejected the attempted use of the original equality. Adding one newline to any of the four accepted files gives a rejected input. These are finite checks in addition to the general result for the mathematical reader.

**Then test finite precision.** For one, two or three observations there are 1, 2 or 5 ways to group equal labels in one ordered column. For three observations, all can match, all can differ or one of three pairs can match. With $`n`$ source columns and one target, this gives $`1+2^{n+1}+5^{n+1}`$ tables up to renaming within columns.

| Sources | Tables | Signed mean atoms exactly zero | Returned as nonzero |
|---:|---:|---:|---:|
| 2 | 134 | 347 | 48 |
| 3 | 642 plus 4 examples | 10,243 | 1,172 |
| 4 | 3,158 | 515,627 | 13,164 |

Use the general Rust calculation once per table. For four sources, 8,202 of the 13,164 residuals were negative and 4,962 were positive. The largest magnitude was below $`8.33\times10^{-17}`$ nats. No mathematically nonzero signed atom had the wrong sign on these inputs. Atoms with very small true magnitudes can occur on larger tables. Do not force small numbers to zero. Compare exact products when the sign matters.

**Size of the test.** Count one term per occupied row and one per table for the mean. This gives 502, 2,515 and 12,502 terms for two, three and four sources. At each rule, test three components for the atom and for the cumulative value rebuilt by addition. Repeat the first two cases with the specialised routines. Each build gives

```math
6[2(4\cdot502+18\cdot2515)+166\cdot12502]=13{,}019{,}328
```

comparisons, including repeated data. The largest absolute difference from the rounded reference was below $`2.23\times10^{-16}`$ nats.

**Limits.** The tolerance of $`10^{-12}`$ nats tests numerical agreement. It cannot certify exact zeros. These computations use categorical observations and do not test sampling accuracy or a continuous estimator. [Plan](../audit/research/categorical-decoded-inversion/checks/PLAN.md) · [Results and replay](../audit/research/categorical-decoded-inversion/checks/REVIEW.md)

---

## Can one small-number cutoff preserve the right sign?

Take a signed mean atom in nats. A simple rule would set it to zero if its magnitude is below a common cutoff. Compare these two different count tables. Both use categorical shared exclusions.

**A. A true zero.** Take source triples 000, 001 and 010 once each. The target is always zero. The informative and misinformative factors coincide for every match. Subtracting lower terms preserves that equality. Require sources 2 and 3 both to match. The [Rust calculation](../audit/research/categorical-decoded-inversion/checks/residue.json) subtracted two rounded values near 0.095894 and returned about $`-4.16\times10^{-17}`$ nats.

**B. A negative mean.** Start with triples 101, 110 and 111 once each, with targets 1, 1 and 0. Put $`m=10^{17}`$. Add triple 122 with target 0 on $`m`$ observations and target 1 on $`2m`$ observations. Now $`N=3(1+m)`$. Match source 2 **or** 3. The only lower rule also accepts source 1. It always matches and gives signed product one.

For each query divide its target fraction among matches by its fraction overall. For the first two queries this is $`(1/2)/(2/3)=3/4`$ each. For the third and the two new queries the fractions coincide. The atom product is $`(3/4)^2=9/16`$. The exact mean is $`\ln(9/16)/N`$. Its magnitude is less than $`3\times10^{-18}`$ nats. To check this, integrate $`1/t`$ from $`t=1`$ to $`16/9`$. The integrand stays strictly below one after the first endpoint. Thus $`\ln(16/9)<7/9`$. Divide by $`N`$.

![A rounding error at a true zero is larger than a genuine negative mean on another table.](../assets/figures/small-sign.png)

[![Zoom in](../assets/zoom.svg)](https://raw.githubusercontent.com/sepahead/pid-rs/main/assets/figures/small-sign.png) A rounding error at a true zero is larger than a genuine negative mean on another table. [Original figure](../audit/research/categorical-decoded-inversion/figures/small-sign.svg)

The second value comes from counts. We did not run Rust on the expanded table. Check the product against one before rounding. A negative mean alone says nothing about statistical significance. [Calculation and adverse cases](../audit/research/categorical-decoded-inversion/checks/SMALL.md) · [Replay](../audit/research/categorical-decoded-inversion/checks/small.py)

---

[Previous · Definitions, earlier work and project additions](methods.md) · [Guide](../MATHEMATICAL_RESULTS_GUIDE_CURRENT.md) · [PDF pp. 31–37](../output/pdf/mathematical-results-guide-current.pdf) · [Next · Which rows enter the calculation?](events.md)
