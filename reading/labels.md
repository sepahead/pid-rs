[Previous · The same contributions can lead to different alarms](synergy.md) · [Guide](../MATHEMATICAL_RESULTS_GUIDE_CURRENT.md) · [PDF pp. 99–109](../output/pdf/mathematical-results-guide-current.pdf) · [Next · What can a robot or simulator discard?](robot.md)

# Which errors can a change of names repair?

Compare two ways of grouping the same cases. Derive a limit on the best one-to-one pairing.

[Definitions and a worked example](start.md)

---

## When is a different name harmless?

Two programs group the **same cases**. One calls a group A and the other calls it 7. A name given by a clustering program can be arbitrary. The question is whether the same cases stay together. For example, [Lin and colleagues](https://doi.org/10.1038/s41374-021-00639-w) evaluate single-cell clusters by the largest fraction of correct labels under one-to-one matching. Their data include worm neurons. A reference classification need not give the true cell type. This is a use of the matching question. The authors did not use the bound developed here.

**Renaming** uses one dictionary for the whole table. Keep each case in place. Pair a recorded label with at most one original label. Each original can have at most one partner. Score one error for each case outside those pairs. Choose a dictionary that minimises the count. It cannot change from one occurrence of 9 to the next.

![A merge and a split each cost one case under renaming. Allow several codes to mean the same thing. Only the merge prevents recovery of the originals.](../assets/figures/renaming.png)

[![Zoom in](../assets/zoom.svg)](https://raw.githubusercontent.com/sepahead/pid-rs/main/assets/figures/renaming.png) A merge and a split each cost one case under renaming. Allow several codes to mean the same thing. Only the merge prevents recovery of the originals. [Original figure](../audit/research/partition-agreement/figures/renaming.svg)

**Read the middle panel.** Label 7 always means A. Label 9 occurs once with B and once with C. Either choice loses one case. On the right, two codes, 7 and 8, would both need to mean A. A rule that allows repeated answers can do this. A one-to-one dictionary cannot. Which rule is useful depends on the decision.

---

## What must stay fixed?

**Pair cases before comparing labels.** If the cases are cells, keep their identities. If they are positions in two images, establish the correspondence first. If some cases have no partner, record them. A comparison restricted to paired cases does not count the missing ones. Never pair observations by the answer one wants to predict.

| Task | One case | Labels that can be compared |
|---|---|---|
| Robot record | One transfer | Event and final position class. Compare how they group transfers. |
| Spike delivery | One channel in one run | Complete spike-time lists. Equal lists have the same label. |
| Short intervals | One channel and one time interval | A spike was present or absent. Check misses separately. |
| Brain images | One retained position in one visit | Two rank bands. Reversal exchanges 0 with 3 and 1 with 2 for four bands. |

**Three different decisions.** Keep literal labels when a wire or an action has a fixed meaning. Allow a one-to-one translation to compare group membership. Allow repeated answers in a lookup if only one direction matters. Then each recorded value takes the most frequent original among its cases. Reversing this calculation need not give the same number of errors.

In the last line of the figure, every value occurs once in each record. Any two such lists agree after renaming, even if they have no names in common. A zero error can therefore conceal complete loss of the original spike times. Compare the actual times and their multiplicities on each channel to test delivery. [Buccino and colleagues](https://doi.org/10.7554/eLife.61834) compare spike sorters by matching units using scores based on spikes close in time. Their scores and the exact label test here have different definitions.

**When only summaries remain.** The new result in pid-rs gives a worst-case limit from two numbers already computed for an information analysis. It cannot reconstruct the dictionary. No survey here shows how often laboratories retain just those numbers. If you can choose what to store, keep the direct error count and denominator for this question. Keep the dictionary too if a translation is needed.

---

## Can two records agree after relabelling?

A label can split as well as merge. A dictionary can undo a change of names exactly when the two records group the same cases together.

**What counts as an error?** Take one paired observation. Let $`X`$ and $`Y`$ be its two labels. Both alphabets are finite. A **matching** selects pairs of labels, with each label on at most one pair. A match succeeds if the observed pair was selected. An unpaired value fails. Let $`e`$ be the smallest failure probability over all matchings. For observed counts use the proportion of cases. This is the classification error between partitions in [Meilă, 2005, equation 13](https://doi.org/10.1145/1102351.1102424). Empty labels can pad the smaller alphabet. A tie between best matchings leaves the same error.

**A four-case decision.** A device can tolerate errors on at most two fifths of its cases. In each table, rows name the first labels and columns name the second. Each 1 represents one observation. The cost is one per failure.

```math
 A=\begin{pmatrix}0&0&1\\0&0&1\\1&1&0\end{pmatrix},
 \qquad B=\begin{pmatrix}0&0&1\\0&1&0\\1&0&1\end{pmatrix}.
```

In $`A`$ the first two rows compete for one column. The third row can use only one of its two cells. Keep two out of four. In $`B`$ the top right, middle and bottom left cells give three matches. There are only three rows. Thus $`e`$ is $`1/2`$ in $`A`$ and $`1/4`$ in $`B`$. Only $`B`$ meets the limit.

**When the counts are available, solve the matching directly.** Now suppose the counts have been discarded. Can a summary of the information still certify the limit? Each table has row totals and column totals $`(1,1,2)`$ and four cells of mass $`1/4`$. The marginal and joint entropies cannot distinguish these cases.

---

## Which part of shared exclusions is useful here?

[Makkeh, Gutknecht and Wibral (MGW), equations 6–8, 13 and 15](https://arxiv.org/abs/2002.03356v5), define categorical shared exclusions. Here each source is a single label. Take any finite target $`T`$. A local contribution concerns one observed triple of positive probability. The **informative** part uses source probabilities. The **misinformative** part uses the corresponding probabilities conditional on the observed target. Their difference gives the signed value. Use natural logarithms and nats throughout.

At the observed pair $`(i,j)`$ write $`c=P(X=i,Y=j)`$, $`a=P(X=i)`$ and $`b=P(Y=j)`$. Count each case with either label once. The mass of this union is $`u=a+b-c`$. The informative shared term is $`-\ln u`$. The first source alone supplies $`-\ln a`$. Remove the shared term to obtain its informative unique part. The other source gives the second part.

```math
-\ln a+\ln u=\ln(u/a),\qquad -\ln b+\ln u=\ln(u/b).
```

Call their sum $`\ell=\ln(u^2/(ab))`$. Let $`D`$ be its mean, summed over all positive cells with their masses $`c`$. The letters $`a,b,c,u,\ell`$ change with the cell. Empty cells contribute zero. This uses the shared entropy in [Varley and colleagues, equations 3, 4 and 20](https://doi.org/10.1073/pnas.2300888120). The quantity $`D`$ here denotes the sum of unique entropies.

**Check the target.** The two terms above do not use $`T`$. For a constant target the conditional calculation repeats them, so every signed contribution vanishes. For the target $`T=(X,Y)`$ both conditional source events have mass one. The conditional terms now vanish. The same holds for any target that determines the label pair.

The published definition supplies $`D`$. Statement G2 in pid-rs converts it into an error limit for a one-to-one translation. It uses no estimator for continuous measurements.

---

## Sharp bound on disagreement after relabelling

**Theorem.** For any probability distribution on two finite alphabets, let $`e`$ be the minimum failure probability of a one-to-one matching of their labels. Let $`D`$ be the mean sum of the two MGW informative unique parts in nats. Then

```math
 (\ln 4)e\le D.
```

No larger constant works for every such distribution. Equality holds precisely when the positive cells split into separate pieces of the following kinds. A piece is one cell, or two equal cells sharing one row or one column. Separate pieces share no row or column.

**Proof. Step 1. Give each cell a weight.** Write $`K=\ln 4`$. Set the weight of an empty cell to zero. At a positive cell set $`w=\max(0,1-\ell/K)`$. A large local cost permits a small weight. We will show that every row sum and every column sum of these weights is at most one. This will give a matching that keeps mass at least $`\sum cw`$.

In a positive row let $`p=c/a`$ be the share of the row in a positive cell. Set $`z=b/a`$. Then $`z\ge p>0`$. The argument of the logarithm in $`\ell`$ is $`r=(1-p+z)^2/z`$. Two expansions give

```math
 z[r-4(1-p)]=(z-1+p)^2,\qquad
 pz[r-1/p]=(z-p)[p(z-p)+2p-1].
```

The first right side is always nonnegative. The second is nonnegative when $`p\ge1/2`$. Apply the increasing logarithm to the respective lower bounds on $`r`$. Subtract the result divided by $`K`$ from one. Both upper bounds below are nonnegative, so they also bound $`w`$.

```math
 w\le f(p),\qquad
 f(p)=\begin{cases}
 -\ln(1-p)/K & 0\le p\le 1/2,\\
 1+\ln p/K & 1/2\le p\le 1 .
 \end{cases}
```

Both expressions give $`1/2`$ at the join. The first gives zero at an empty cell in a positive row.

---

## Why the weights fit on each line

**Step 2. Bound a row.** The shares in a positive row sum to one. First suppose that each share is at most one half. On this interval $`f`$ has second derivative $`1/[K(1-p)^2]>0`$. Thus the graph lies below the straight line through its endpoints $`(0,0)`$ and $`(1/2,1/2)`$. In particular $`f(p)\le p`$, strictly for $`0<p<1/2`$. Sum over the row to obtain $`\sum w\le1`$.

Otherwise there is exactly one share $`p>1/2`$. Denote the other positive shares by $`q_1,\ldots,q_m`$. Each is less than one half. Their sum is $`1-p`$. Then

```math
 \prod_{k=1}^m(1-q_k)\ \ge\ 1-\sum_{k=1}^m q_k=p.
```

For no other shares the product is one. To add a share $`q`$ when the previous sum is $`s`$, multiply the previous lower bound by $`1-q`$. The result is $`(1-s)(1-q)=1-s-q+sq\ge1-s-q`$. The inequality is strict once there are two positive small shares. All factors stay positive. Take logarithms to get

```math
 \sum_{k=1}^m f(q_k)
 =-\frac1K\ln\prod_{k=1}^m(1-q_k)
 \le-\ln p/K=1-f(p).
```

The weight of the large cell is at most $`f(p)`$. Thus the total again fits. An empty row has weight zero. Exchange the two alphabets to get the same conclusion for each column.

**A simpler comparison from the cells.** The proof bounded even the sum of the $`f`$ values on each row. Use that result on both rows and columns. Since $`f`$ is increasing, the alternative weight $`v=f(c/\max(a,b))`$ at each positive cell is the smaller of the two bounds. Use zero elsewhere. These weights also fit and $`v\ge w`$. This comparison needs the cells. The eight-input example below shows why $`D`$ alone cannot supply this comparison.

---

## How a matching attains at least the weighted sum

**Step 3. Replace fractions by choices.** Write $`W`$ for any nonnegative rectangular weight matrix with row sums $`s_i`$ and column sums $`t_j`$ at most one. Make a square matrix with one index for each row and each column. Write $`\mathrm{diag}`$ for a diagonal matrix and $`W^{\mathsf T}`$ for the transpose. Set

```math
 Q=\begin{pmatrix}
 \mathrm{diag}(1-s_i)& W\\
 W^{\mathsf T}&\mathrm{diag}(1-t_j)
 \end{pmatrix}.
```

All entries are nonnegative. Every row and column sums to one. Here is the part of the [Birkhoff and von Neumann argument](https://arxiv.org/abs/1711.06818v1) that we need.

Select the largest possible number of positive entries with no shared row or column. Suppose a row has no partner. From it, visit columns through positive entries. From a visited column return to its selected row, if any. Repeat until no new index is reached. A column without a partner would give a shortest path of alternating unselected and selected entries. Switching their roles gains one selection. Thus all visited columns are paired with distinct visited rows, in addition to the initial row without a partner. But the visited rows send their entire mass to those columns. More rows than columns cannot do so when all sums are one. This contradiction proves that the selection uses every row and column.

Let $`\delta`$ be the smallest selected entry. If $`\delta=1`$, the matrix already has one 1 per row and column and zeros elsewhere. Otherwise subtract $`\delta`$ at each selected entry and divide the matrix by $`1-\delta`$. This preserves the sum conditions and removes at least one positive entry. Repeating gives a finite weighted average of permutation matrices. Each upper right block is a partial matching. At least one such matching keeps as much mass as their average.

Apply this to $`v`$ and $`w`$. Since $`1-w\le\ell/K`$ at positive cells and $`\sum c=1`$,

```math
 e\le1-\sum cv\le1-\sum cw\le D/K .
```

---

## When can the error reach the bound?

**Step 4. Necessity for equality.** Suppose $`D=Ke`$. Then the weight matrix with entries $`w`$ attains the best matching mass. Call a row or column full when its weights sum to one. Each positive cell touches a full row or column. Otherwise we could increase its weight slightly, keep the line sums at most one and obtain a better matching by Step 3.

Consider a full row. Every weight must equal its bound $`f(p)`$, since their sums are one and at most one respectively. If all shares are at most one half, strict convexity in Step 2 forces exactly two halves. At each half the first square in Step 1 must vanish. Thus $`z=1-p=p`$ and $`b=c`$. Each of the two columns ends at this row.

For a share $`p>1/2`$, equality in the second expansion forces $`z=p`$, again giving $`b=c`$. If $`p=1`$, this is a single isolated cell. If $`p<1`$, the strict product inequality in Step 2 allows only one smaller positive share. Its weight is positive. Move some of that weight to the larger cell. Its column contains no other positive cell and its weight is less than one. This move preserves feasibility and raises the weighted mass because the two masses differ. That contradicts optimality. A full column gives the same alternatives with the labels exchanged. This covers every positive cell.

**Step 5. Sufficiency and sharpness.** An isolated cell contributes no cost and can be matched completely. In a separate pair of equal cells, each costs $`\ln 2`$ and exactly half the mass can be kept. Add over the pieces. This gives $`D=Ke`$. One constant source and one fair bit give just such a pair with $`e=1/2`$. This excludes every larger coefficient and ends the proof.

The [Lean proof](../audit/research/partition-agreement/PartitionProof.lean) checks the general inequality. A [second proof](../audit/research/partition-agreement/PartitionLimit.lean) checks sharpness and a missing-normalization example. The equality classification above is a written argument.

---

## How much do the usual entropies tell us?

Let $`H(X\mid Y)`$ denote the mean negative log probability of the observed first label given the second. Its local term is $`\ln(b/c)`$. The reverse term is $`\ln(a/c)`$. Their sum averaged over the cells is [Meilă's variation of information](https://doi.org/10.1145/1102351.1102424), written $`V`$ here. One can also obtain it by subtracting both marginal entropies from twice the joint entropy.

Subtract the local cost $`\ell`$ from the sum of the two conditional terms. The difference is twice the informative synergy, the remainder after subtracting the shared and unique contributions from $`-\ln c`$.

```math
 V-D=2\sum c\ln\frac{ab}{cu}\ \ge\ 0,
 \qquad ab-cu=(a-c)(b-c)\ge0.
```

Thus $`D/K`$ gives at least as tight an upper bound as $`V/K`$. The older error argument for $`V`$ needs no decomposition. For each column guess its most likely row. For each row guess its most likely column. Break ties once. The pairs where these guesses agree form a matching. Its failures lie in the union of the two error events.

For completeness let $`m`$ be the largest conditional probability in one such guess. When $`m\le1/2`$ each surprise is at least $`-\ln m\ge K(1-m)`$. The second inequality holds at one half and the difference has derivative $`K-1/m<0`$ below it. When $`m>1/2`$, merging all other labels can only reduce entropy. Binary entropy is concave. Between one half and one it lies above the chord $`K(1-m)`$, with $`0\ln0=0`$ at the endpoint. Average in each direction and add. This gives $`e\le V/K`$ by the [Hellman and Raviv error bound](https://www-ee.stanford.edu/~hellman/publications/07.pdf).

The new error comparison removes twice the informative synergy from the numerator. The proof of the improved bound was needed because simply subtracting a nonnegative amount from an upper bound can invalidate it.

---

## The same entropies can hide a lost distinction

Return to the four observations in $`A`$ and $`B`$. Each row and column distribution is $`(1/4,1/4,1/2)`$. Its entropy is $`(3/2)\ln 2`$. The joint entropy is $`\ln 4`$. Thus $`V=2\ln4-3\ln2=\ln2`$ and $`V/K=1/2`$ in both.

![The matching in two count tables and the error limits calculated from them.](../assets/figures/matching.png)

[![Zoom in](../assets/zoom.svg)](https://raw.githubusercontent.com/sepahead/pid-rs/main/assets/figures/matching.png) The matching in two count tables and the error limits calculated from them. [Original figure](../audit/research/partition-agreement/figures/matching.svg)

To compute $`D`$, use counts instead of masses inside each ratio. The common denominator cancels. In $`A`$ all four ratios $`u^2/(ab)`$ equal 2. In $`B`$, in row order, they are $`2,1,2,9/4`$. For example, the last cell has $`a=b=2/4`$, $`c=1/4`$ and $`u=3/4`$. Average the logs by multiplying the ratios and dividing the log by four.

```math
 D_A=\tfrac14\ln16,\qquad D_B=\tfrac14\ln9,\qquad
 \frac{D_B}{K}=\frac{\ln9}{4\ln4}<\frac25 ,
```

where the strict comparison follows from $`9^5=59049<65536=4^8`$. Thus the informative parts certify the limit in $`B`$. The same decision cannot be certified from just these entropies, since $`A`$ violates it. An upper bound above the limit gives no rejection by itself. A direct count in $`A`$ establishes failure.

---

## What remains unknown from the two unique parts?

**Equality and near equality.** Every error from zero through one half is possible at equality. Give one equal pair total probability $`2e`$ and give a separate single cell the rest. Omit a piece of zero mass. For larger errors there is no equality. The same straight line is still the best lower limit on $`D`$ if alphabet sizes can grow.

To see why, put uniform mass on an $`n`$ by $`n`$ block, where $`n\ge2`$ is an integer. A matching keeps at most $`n`$ of its $`n^2`$ cells and can keep that many. Each positive cell has ratio $`(2-1/n)^2`$. Given a desired error $`0<e<1`$, take $`n`$ large enough that $`1-1/n\ge e`$. Give the block total mass $`h=e/(1-1/n)`$ and put the rest on a separate singleton. Scaling a block does not change its local ratios. The error stays $`e`$ and

```math
 D=2h\ln(2-1/n)\ \longrightarrow\ e\ln4
```

as $`n`$ grows. Every finite table has some positive cell to keep, so $`e=1`$ itself is impossible. This limiting argument is separate from the formal proof.

**The same $`D`$ need not mean the same error.** Give eight distinct inputs equal probabilities and merge them into groups. Each input has one output label. In a group of size $`g`$, the row mass is $`1/8`$ and the column and union masses are $`g/8`$. The first unique part is $`\ln g`$. The second is zero. Retain one input per group.

Groups of sizes $`(4,1,1,1,1)`$ give $`D=(4/8)\ln4=\ln2`$ and $`e=3/8`$. Four groups of two give $`D=\ln2`$ and $`e=1/2`$. Even both unique means together fail to determine $`e`$. The full memberships do. These examples also give different alternative weights in Step 2. The mean weight is $`(1+f(1/4))/2`$ in the first case and $`1/2`$ in the second.

---

[Previous · The same contributions can lead to different alarms](synergy.md) · [Guide](../MATHEMATICAL_RESULTS_GUIDE_CURRENT.md) · [PDF pp. 99–109](../output/pdf/mathematical-results-guide-current.pdf) · [Next · What can a robot or simulator discard?](robot.md)
