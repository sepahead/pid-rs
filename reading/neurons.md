[Previous · How many readings must match?](thresholds.md) · [Guide](../MATHEMATICAL_RESULTS_GUIDE_CURRENT.md) · [PDF pp. 79–86](../output/pdf/mathematical-results-guide-current.pdf) · [Next · The same contributions can lead to different alarms](synergy.md)

# How many neural inputs must stay together?

Work through the grouping argument, a failed bound and its replacement.

[Definitions and a worked example](start.md)

---

## How many neural readings must be kept together?

An investigator records several neural responses to a task label. Computing a complete decomposition becomes expensive as the number of sources grows. Can the investigator join responses into blocks, calculate fewer numbers and bound the original result? Here a block stores **all** its readings in order. No value is rounded or dropped.

[Ehrlich, Schneider, Priesemann, Wibral and Makkeh](https://arxiv.org/abs/2209.10438v2) (2023, Sections 3.1–3.2) use categorical shared exclusions. Let $`S`$ contain $`n`$ finite inputs and let $`T`$ be a finite target. Assume the mutual information $`J=I(T;S)`$ is positive. Each node $`a`$ is a family of groups as defined above. Its degree $`m(a)`$ is the smallest number of inputs in any of its groups. Write $`\Pi_a`$ for its mean signed atom in nats. Equations (4) and (5) define the dimensionless **representational complexity**

```math
C=\frac{\sum_a m(a)\Pi_a}{J},\qquad J=\sum_a\Pi_a.
```

For equal blocks of size $`d`$ the paper gives $`C_{\rm block}\le C\le d C_{\rm block}`$ in equation (6) and Theorems A.2 and A.3. We find that **both comparisons can fail with signed atoms**. The project examples below test each direction separately. Grouping and inversion use the same event definition throughout. This comparison needs no independence assumption. It makes no claim about the trained networks in the paper.

**Four equally likely observations.** The first two bits are inputs and the last is the label. Use $`011,101,110,111`$. The label is one in three cases. Its probability at the three occupied inputs $`01,10,11`$ is $`1,1,1/2`$. For the rule matching either input the probabilities are $`2/3,2/3,3/4`$. The last pool is the full table. Both individual inputs have the same relation to the label. Grouping the two inputs as one vector preserves $`J`$ and gives $`C_{\rm block}=1`$.

The following calculation uses the paper's stated measure. It is a project assessment of the published formula, with no author or publisher confirmation claimed.

---

## The lower bound fails with four cases

Use $`I_1,I_2`$ for the individual mutual informations and $`R`$ for the mean signed MGW redundancy. For each of the four observed rows, divide the probability of its label after the specified observation by the prior probability of that label. Take the product. Natural logarithms and division by four give the corresponding means.

```math
\begin{aligned}
 e^{4J}&=(4/3)^2\,(2/3)\,2=64/27,\\
 e^{4I_1}=e^{4I_2}&=(4/3)^2\,(8/9)^2=1024/729,\\
 e^{4R}&=(8/9)^2=64/81.
\end{aligned}
```

For either input, the zero category contains one positive case. The one category contains two positive cases and one negative case. They give ratios $`4/3`$, $`8/9`$, $`8/9`$ and $`4/3`$ respectively. For the pooled rule the two cases at $`11`$ each give ratio one.

The joint-only atom is the signed synergy $`Y=J-I_1-I_2+R`$. Thus

```math
 e^{4Y}=\frac{(64/27)(64/81)}{(1024/729)^2}=\frac{243}{256}<1.
```

Only this atom has degree two. All others have degree one. Consequently
```math
 C=1+\frac{Y}{J}=1+\frac{\ln(243/256)}{\ln(64/27)}
 \simeq0.939614<1=C_{\rm block}.
```

With four inputs and two blocks of two the lower bound also fails. Use five equally likely cases, $`00001`$, $`10100`$, $`10101`$, $`10111`$ and $`11001`$, with the target last. The [same finite calculation](../audit/research/sensor-decisions/complexity.py) gives $`e^{5J}=3125/1024`$ and $`e^{5JC}=375/128`$. Their ratio in the order second over first is $`24/25`$. Thus $`C`$ is about $`0.963412`$ before grouping and one afterwards.

**Decision.** In the four-case table a constant and the best full rule both achieve three correct labels at equal costs. To preserve all the information, however, neither individual reading suffices since $`1024/729<64/27`$. The signed value below one is no count of readings to buy.

---

## The upper bound fails with fourteen cases

Use four binary inputs. Group the first two as $`A`$ and the last two as $`B`$. Each entry gives the counts of labels zero and one, in that order. The unlisted column $`B=10`$ is empty. Each of the fourteen cases has probability $`1/14`$. Treat the response patterns as inputs and the task label as target.

```math
\begin{array}{c|ccc}
 A\backslash B&00&01&11\\ \hline
 00&(1,0)&(0,0)&(0,0)\\
 01&(1,1)&(1,1)&(1,1)\\
 10&(1,1)&(1,1)&(1,1)\\
 11&(0,1)&(0,0)&(0,0)
\end{array}
```

The prior is one half. Only the two single-case inputs change the label probability. The first pair identifies both. Thus $`J=2\ln(2)/14`$. Every column is balanced. At each occupied input its row-or-column pool is also balanced. For a single-case input the row adds nothing to column $`00`$. In the middle rows the row, column and intersection are all balanced.

For the grouped inputs the information of $`A`$ is $`J`$, that of $`B`$ is zero and their signed MGW redundancy is zero. Only the atom unique to $`A`$ remains, with degree one. Therefore $`C_{\rm block}=1`$. The upper comparison would require $`C\le2`$. The full signed calculation gives instead

```math
 \exp\{14J(C-2)\}=\left(\frac{434109375}{389801984}\right)^2>1,
 \qquad C\simeq 2.155317.
```

The next two pages derive the product without listing 166 atoms. These examples also allow all joint cells to have positive mass. Mix in a sufficiently small positive proportion of the uniform law. Each strict inequality persists by continuity. Indeed the event contains the occupied row. Both the unconditional event probability and its probability given the label are at least the row mass. Thus each component’s weighted logarithm at a vanishing row of mass $`r`$ lies between zero and $`-r\ln r`$, which tends to zero. At a positive row the logarithms are continuous. Inversion uses finite sums and $`J`$ stays positive.

---

## A shorter calculation for the weighted sum

For each family $`a`$, let $`R_a`$ be the cumulative signed mean at its matching event. By the redundancy order, $`R_a`$ adds exactly the atoms whose family has some group contained in each member of $`a`$. The contained group can differ from member to member. In particular a node lies below the one-group node for $`G`$ precisely if it has a group inside $`G`$.

Fix a size $`k`$ from one to $`n-1`$. Write $`\mathcal G_k`$ for all groups of exactly $`k`$ inputs. An atom has degree at most $`k`$ exactly when it lies below **at least one** of those one-group nodes. Expand the union of their sets of lower nodes by inclusion and exclusion. The intersection for a subfamily $`a`$ contributes $`R_a`$. The sum $`D_k`$ of all atoms of degree at most $`k`$ therefore satisfies

```math
D_k=\sum_{\varnothing\ne a\subseteq\mathcal G_k}(-1)^{|a|+1}R_a,
\qquad JC=nJ-\sum_{k=1}^{n-1}D_k .
```

Indeed an atom of degree $`m`$ is subtracted at $`k=m,\ldots,n-1`$, exactly $`n-m`$ times. The result holds with signed weights. Using just the one family of **all** groups of size $`k`$ would take an intersection where a union is needed.

In the fourteen-case table there are $`4,6,4`$ groups at sizes $`1,2,3`$ respectively. Their nonempty subfamilies number $`15,63,15`$. For each subfamily and each distinct query input, include a case once if it matches all positions in some selected group. Count the two labels. A balanced pool gives a factor one. Otherwise the pool contains exactly one single-case input and some number $`b`$ of the balanced input pairs. Its label counts are $`b`$ and $`b+1`$.

**Check on one query.** At $`0000`$ and $`k=1`$ the first coordinate alone matches the query and three balanced pairs. So does the second alone. Selecting both gives six balanced pairs. Including either of the last two coordinates also includes the other single case and balances the pool.

---

## Reconstruct the upper comparison

At a single-case query the probability ratio for the observed label is $`U_b=2(b+1)/(2b+1)`$. At a balanced input the two cases together give $`V_b=4b(b+1)/(2b+1)^2`$. The second formula multiplies the ratios for both labels. Each exponent below is the number of even-sized subfamilies minus the number of odd-sized ones, summed over distinct query inputs at this size and factor. This sign comes from subtracting $`D_k`$. Skip balanced pools.

| Size of a group | Single-case factors | Balanced-input factors |
|---:|:---|:---|
| 1 | $`U_3^{-4}U_6^2`$ | $`V_3^{-12}V_4^4V_5^4`$ |
| 2 | $`U_0^{-2}`$ | $`V_1^{-4}V_2^{-4}V_3^{12}V_4^{-4}`$ |
| 3 | $`U_0^{-2}`$ | $`1`$ |

For example, the preceding query gives $`U_3^{-2}U_6`$. The query $`1100`$ doubles its exponents. At size three the two single-case queries contribute $`U_0^{-2}`$ in total. Each has four possible triples. Two triples match only the query. If one of the other triples also matches, the choice of adding or removing a query-only triple cancels that contribution. The nonempty subsets of the two query-only triples have signs $`-1,-1,+1`$.

For an exact enumeration, [the short check](../audit/research/sensor-decisions/complexity.py) uses the following three operations. Choose each nonempty subfamily once. At each query count both labels as above. If counts differ, add $`(-1)^{|a|}`$ to the entry for that query type and the smaller count $`b`$. It also computes all atoms separately.

Since $`e^{14J}=4`$, start with $`4^2`$ for the term $`4J-2J`$. The factor $`U_0^{-4}`$ cancels it. All that remains is

```math
 U_6^2\left(\frac{V_5}{U_3 V_1 V_2}\right)^4
 =\left(\frac{14}{13}\right)^2
 \left(\frac{120}{121}\cdot\frac78\cdot\frac98\cdot\frac{25}{24}\right)^4.
```

This yields the stated fraction. The first two inputs retain all target information. With equal penalties even the first bit alone ties the full decision at eight correct labels in fourteen.

---

## A replacement using the two components

The degree comparison in Lemma A.2 of the 2023 paper is valid. In the proofs of Theorems A.2 and A.3 the next step weights such inequalities by atoms. A negative multiplier reverses the inequality. A decomposition with nonnegative atoms and the required aggregation property does permit that step.

**Project result.** Partition the original inputs into disjoint nonempty blocks. For each grouped node $`b`$ let $`\ell_b`$ be its smallest group size in blocks. Let $`h_b`$ be the smallest total number of original inputs in any of its groups. Write $`P_b,M_b`$ for the grouped mean informative and misinformative MGW atoms, both nonnegative. Then

```math
\frac{\sum_b(\ell_bP_b-h_bM_b)}{J}\ \le\ C\ \le\
\frac{\sum_b(h_bP_b-\ell_bM_b)}{J}.
```

**Proof.** Map each original group to the set of blocks it touches. In a family, discard repetitions and strict supersets. Call this the image of the family. To expand a grouped family, replace each of its groups by all the original indices in those blocks. An original family lies below the expansion precisely when its image lies below the grouped family. Indeed each expanded member contains some original group exactly when the corresponding block set contains its image. Removing supersets does not change this test.

Each grouped match is exactly the match on its expansion. Both unconditional and target-conditioned probabilities agree. Thus both cumulative components agree. Sum original atoms with the same image, separately for each component. Summing these over lower grouped nodes reproduces the grouped cumulatives by the order equivalence. Subtraction from lower to higher nodes gives a unique inverse. Hence the grouped sums equal $`P_b`$ and $`M_b`$ after averaging.

Each original degree in this sum is at least $`\ell_b`$. A member realizing $`h_b`$ comes from an original group inside those blocks, so the degree is at most $`h_b`$. Apply these inequalities to each nonnegative component separately, reversing the bounds on the subtracted component. Divide by the unchanged positive information $`J`$. This proves the claim.

---

## What can the grouped result decide?

The two components come from MGW equations (15a,b) and Theorem IV.3. When each block has $`d`$ inputs, $`h_b=d \ell_b`$. If the target determines all inputs, the conditional match probability at every realized label is one. All misinformative terms vanish. The original comparison then follows. The reverse assumption, that the inputs determine the target, need not make those terms vanish.

**A decisive case.** Take a fair binary target and three inputs. The first copies the target, the other two always give zero. Group the constants together. The only positive component belongs to the first block alone. It equals $`J=\ln 2`$ and has $`\ell_b=h_b=1`$. Both limits give one. In contrast, the four-case interval extends approximately from $`-2.819`$ to $`5.819`$. In the fourteen-case example it runs from about $`-22.687`$ to $`25.687`$. Both are too wide to settle the disputed comparisons. Use the original readings when a bound cannot answer the question.

### Rust implementation and computational cost

The [stable Rust route](../crates/pid-core/src/sxpid.rs) is `pid_core::stable::categorical::discrete_sxpid_n_averaged`. It accepts two through four aligned categorical sources and a target. No optional feature is needed. The examples use one integer label per variable and case. A grouped tuple receives one distinct code per value. The fourteen rows have eight input patterns and fourteen complete states. The [engineering analysis](../RUST_IMPLEMENTATION_AND_COST.md) gives validation, sorting, quadratic work in occupied support, lattice costs and memory limits. Budget rejection or cancellation gives no complete result.

The new proofs, decision rules and bounds are separate offline calculations. Given grouped components, the bounds scan each listed group and sum its block sizes. The reference checks try all four nodes for two sources, 18 for three and 166 for four. They use rational products of increasing bit length. At four sources a direct scan can compare each of 166 rules on each ordered pair of occupied states. Each rule has at most six groups of at most four indices. The reference stores counts, products per node and component, and the order relation among nodes. No fitting, timing or resampling is reported. [Selection, sources and limitations](../audit/research/sensor-decisions/EXTENSION.md) · [Software citation](../CITATION.cff)

---

## What did the additional mathematics change?

**A fixed rule.** On a labelled table, direct counting decides what the controller should do. The extra question is what one can know **without** such a table for every possible system. The two 102-case populations agree on subset entropies, optimal input decisions and two other decompositions. Yet using the MGW probability saves log loss in only one. The definition specifies which observations to pool. The paired construction in pid-rs proves why the listed summaries cannot replace that calculation.

**All systems under a stated condition.** Earlier work gives the Boolean coefficient and particular parity examples. The new probability identity converts that integer into a sign test. The sharp distinctions at one and two separate what is safe for actions from what is safe for logarithms. A test of a few truth tables could not establish either universal limit. The two 24-case populations also show where even complete signed summaries stop helping. The controller needs the target frequencies at each retained value.

**A large recording array.** The 2023 definition and the separate MGW components already existed. Their combination raises a mathematical question. Does joining channels preserve the claimed bounds? The new counterexamples answer no for signed weights. The new component proof gives limits from the smaller grouped calculation alone. It can save the full calculation when the limits settle a decision. A wide interval leaves the question open.

**A finite recording.** These proofs concern exact laws. An observed table does not establish exact independence. The project's [finite-sample argument](../DEPENDENCY_COLORED_SXPID_CONCENTRATION.md) and [continuity estimate](../SUPPORT_CHANGE_TOLERANT_AVERAGED_SXPID_CONTINUITY.md) serve a different purpose. A justified dependence model and an error allowance can turn observed counts into a statement about a population atom. The [worked comparison](../audit/research/sensor-decisions/README.md) shows why repeating each of 10,000 trials three times can remove a sign guarantee obtained with 30,000 independent trials. That bound supplies no general guarantee for a fitted decision or a normalized ratio.

**What to test next.** Fix the measurement scale, recording unit, action costs and precision before collecting new data. Compare a constant, each single input, the full input, the literal report and a fitted decoder on the same held-out episodes. Report both error types. No software check can replace these observations.

---

[Previous · How many readings must match?](thresholds.md) · [Guide](../MATHEMATICAL_RESULTS_GUIDE_CURRENT.md) · [PDF pp. 79–86](../output/pdf/mathematical-results-guide-current.pdf) · [Next · The same contributions can lead to different alarms](synergy.md)
