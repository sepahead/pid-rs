[Foundations](../MATHEMATICAL_FOUNDATIONS_2026_11.md) · [Full PDF](../output/pdf/mathematical-foundations-reader.pdf) · [Next · 2](foundations-2.md)

# 1. Reading conventions and semantic firewall

Here the earlier term **semantic firewall** means a simple rule. A conclusion about one definition or one set of assumptions needs a new argument before use with another. For example, a test of a finite count table cannot show that a method for continuous measurements is consistent.

### From readings to probabilities

A **source** is an input such as a switch. The **target** is the quantity to predict. An **alphabet** lists the possible values. A **law** assigns probabilities to combinations of values. On a finite alphabet these numbers are nonnegative and sum to one. The list is the probability mass function (PMF). Its **support** is the set of combinations with positive probability. The marginal law of some variables sums over the omitted variables.

A data row records one observation. In a count table, a row can instead give one combination and the number of times it occurred. Divide each count by the positive total to obtain the **empirical law**. A population law describes the distribution from which observations may come. Repeated readings need not be independent.

Capital letters denote random variables and lower-case letters their observed values. Write $`T`$ for the target, $`X`$ for one input and $`p`$ for the law. For an event $`A`$ of positive probability, conditional probability is the proportion of its mass that also satisfies the target condition. When the event and the target value have positive joint probability, define their local information $`i(A;t)`$ as follows.

```math
p(t\mid A)=\frac{p(T=t,A)}{p(A)},\qquad
i(A;t)=\ln\frac{p(t\mid A)}{p(T=t)}.
```

A positive value means the event raised the chance of the observed answer. Here $`p(T=t,A)`$ is the probability of both events. We use natural logarithms, written $`\ln`$ or $`\log`$, and measure information in **nats**. To convert a value in bits to nats, multiply by $`\ln 2`$. Logarithmic loss is the negative logarithm of the probability assigned to the answer that occurred. Giving a correct answer probability one instead of one half saves $`\ln 2`$ nats.

When $`A`$ records the actual value of $`X`$, the mean local information is **mutual information** (MI). It equals the reduction in mean logarithmic loss when we use the correct conditional law. The **entropy** of $`T`$, written $`H(T)`$, is the mean loss from using only the target frequencies in that law. Conditional entropy uses frequencies given the input. **Conditional mutual information** (CMI) measures the additional reduction after an earlier reading is known. A full table can also give the least expected cost under a specified decision rule. Different costs can give different decisions.

### A contribution is a remainder

A **partial information decomposition** (PID) separates information into contributions from groups of sources. In the categorical shared exclusions of [Makkeh, Gutknecht and Wibral](https://arxiv.org/abs/2002.03356v5) (MGW), choose a reference observation. Each nonempty group requires equality to that reference on all its inputs. A rule accepts agreement with at least one group. Count a row once even when it matches several groups. The event in the logarithm is this union. Score the reference target.

Remove any group that contains another listed group. This cannot change which cases match. The remaining nonempty list of nonempty groups is an **antichain**, also called a **node**. If every pattern accepted by a second rule passes a first rule, the first is below the second. The order tests every possible pattern, even a pattern missing from the data. A **lattice** is an ordered set where each pair has a greatest common lower element and a least common upper element.

At a node the **cumulative value** contains all contributions at or below it. An **atom** is what remains after subtracting the individual contributions strictly below the node once each. This calculation from weaker to stronger rules is **Möbius inversion**. With two inputs the four rules require either match, the first, the second, or both. Their atoms are respectively the shared, first unique, second unique and joint-only contributions. The last is called **synergy**. The first three atoms must each be subtracted once from the both-match value.

In the switch example the either-match event covers six of eight cases. Both cases with the observed target match. The prior target probability is one quarter. Its conditional probability is two sixths. The shared contribution is therefore the natural logarithm of $`4/3`$. With both target switches read, each single-input information is $`\ln 2`$ and the pair gives $`2\ln 2`$. Subtracting the shared and two unique terms leaves synergy $`\ln(4/3)`$. With the unrelated input the second single-input information is zero and the pair gives $`\ln 2`$. The same subtraction leaves the same synergy.

A **functional** assigns a value to a law. An **estimator** uses data to estimate that value. A **plug-in estimate** substitutes the empirical law. A **quantizer** assigns one label to each range of readings. A calculation on those labels is a categorical calculation. It need not agree with an estimate for the original continuous readings.

### How to read the evidence

“New in pid-rs” means an argument, example, computation or implementation made in this project. A rederivation can also appear in earlier work. A claim of priority would require a separate comparison. A proof checked in Lean applies to a particular formal statement. A solver such as Z3 checks the formulas supplied to it. Shared inputs or definitions can cause different checks to repeat the same error. A test of stored floating-point numbers uses their represented values. The format called **binary64** stores one real approximation in 64 bits.

An **independent and identically distributed** sample (i.i.d.) has rows drawn independently from one fixed law. Uncertainty quantification (UQ) reports what a specified sampling model allows one to infer. An **oracle** is a source of reference answers for a check. A local pass means the specified check succeeded in the recorded environment. A hosted check repeats a particular task on a separate service. A pass at one stage (GO) and a refusal at another (NO-GO) can coexist.

### Evidence labels

| Label | Meaning | Boundary |
|---|---|---|
| **[P]** | Published definition or theorem | Does not prove the local transcription or code |
| **[R]** | Exact repository proof or rederivation | No scientific-priority, runtime, or statistical claim |
| **[X]** | Exact counterexample | Refutes only the stated stronger claim |
| **[B]** | Bounded exhaustive/finite-corpus result | No conclusion outside its declared domain |
| **[E]** | Executable observation/test | Not a proof of its specification or runtime |
| **[O]** | Open obligation or prohibited transfer | Does not negate a narrower accepted result |

### Five distinct lanes

Here a **lane** in the earlier diagram means one mathematical definition or estimator. **Sx** abbreviates shared exclusions. **SxPID2** and **SxPID3** refer to the categorical two- and three-source decompositions in this guide. A **nearest neighbour** is a sample at minimum distance according to a specified distance rule. A method using the first $`k`$ neighbours, for a positive integer $`k`$, is abbreviated kNN. Equal distances require a tie rule.

**1. Categorical shared exclusions.** MGW compare chances before and after the matching event. The categorical implementation handles two to four inputs. The result can be local to a reference or averaged over references. Both calculations need the same law.

**2. Continuous shared exclusions.** [Ehrlich and colleagues](https://doi.org/10.1103/PhysRevE.110.014115) use densities relative to specified reference measures, with compatible scales. Their neighbour estimator is a separate object. The implementation here is experimental. Section 6 distinguishes the general measure-theoretic construction from this density calculation.

**3. Minimum specific information.** [Williams and Beer](https://arxiv.org/abs/1004.2515v1) fix one target value. For each group, average the local information from that group's exact readings given this target value. Take the smallest of these averages, then average the minima over the target values. This cumulative quantity is written $`I_{\min}`$. The same lattice can support different cumulative quantities.

**4. Fixed pair distributions.** [Bertschinger, Rauh, Olbrich, Jost and Ay](https://doi.org/10.3390/e16042161) (BROJA) keep both input–target distributions fixed. For two inputs, minimize the additional information from the chosen input given the other over all joint laws with these two margins. This defines its unique information. The project gives [a comparison for symmetric binary laws](../audit/research/symmetric-response/README.md). For example, when two independent fair bits are the inputs and the target consists of both bits, each input is already fixed by the target. Every admissible law then gives each input $`\ln 2`$ nats of unique information. The BROJA shared amount is zero. MGW give $`\ln(4/3)`$. An equality in some other law needs separate proof.

**5. Mutual information from distances.** [Kraskov, Stögbauer and Grassberger](https://doi.org/10.1103/PhysRevE.69.066138) (KSG) count neighbours to estimate mutual information. The resulting number does not specify a PID.

![How five methods differ in their inputs, definitions, and software support.](../assets/figures/methods.png)

[![Zoom in](../assets/zoom.svg)](https://raw.githubusercontent.com/sepahead/pid-rs/main/assets/figures/methods.png) How five methods differ in their inputs, definitions, and software support. [Original figure](../reading/methods.svg)

A one-to-one change of target names applied everywhere preserves equalities. Permuting only the target column across observations is different. That operation can change which source and target values occur together. The project has no general formula that recovers the new signed values by multiplying the old ones by a constant and adding an offset. Nor does it claim such a conversion between all decomposition methods.

### Lattice positions versus audit coordinates

An **audit coordinate** is one value to check. It is specified by a rule, a stage (the cumulative value or the atom) and a component (informative, misinformative or their signed difference).

Categorical shared exclusions has 4, 18 and 166 rules for two, three and four sources, each with a cumulative value and an atom.
A rule lists groups of sources. A match occurs when all sources in at least one group agree with the reference observation. At an outcome of positive probability, the informative part is the negative natural logarithm of the match probability. For the misinformative part, take the negative natural logarithm of the match probability given the target value. Subtract it from the informative part to obtain the signed cumulative value.

The number of possible patterns of agreement of $`m`$ inputs is $`2^m`$. A yes or no rule must not turn a yes into a no when an extra input matches. To count rules on $`m+1`$ inputs, write two columns. The first gives a rule on $`m`$ inputs when the last input differs. The second does so when it matches. Every yes in the first must also occur in the second. Conversely any such pair gives one valid rule.

With two inputs, the two constants, the two single-input rules, either and both give six columns. In that order, with the constants ordered as always no then always yes, the possible second-column counts are 6, 1, 3, 3, 2 and 5. Their sum is 20. Of these 20 three-input rules remove both constants to get 18. Among the 18 nonconstant rules there are 129 ordered pairs that satisfy the inclusion test. The always-no first column allows 20 partners. The always-yes second column allows 20 first columns. Their intersection is one pair. This gives $`129+20+20-1=168`$ four-input rules including both constants, hence 166 without them.

For two and three inputs the counts of checked quantities are respectively

```math
24=4\times2\times3,
\qquad
108=18\times2\times3.
```

Thus, SxPID3 has 18 net atoms. Three sources give 108 audit coordinates, while four sources have 166 rules. To reproduce 129 directly, list the eight three-input patterns as the integers from 0 to 7 written with three binary digits. Try all 256 yes or no lists on these eight patterns. Reject the two constants and any list with a yes that becomes no on changing one digit from 0 to 1. Compare every remaining list to every other, including itself, at all eight positions. This gives 129 accepted pairs out of 324. [Example, counts and checks](../audit/research/categorical-decoded-inversion/README.md)

![The 108 audit expressions expand, rather than replace, the 18-position SxPID3 lattice.](../assets/figures/audit-coordinate-crosswalk.png)

[![Zoom in](../assets/zoom.svg)](https://raw.githubusercontent.com/sepahead/pid-rs/main/assets/figures/audit-coordinate-crosswalk.png) The 108 audit expressions expand, rather than replace, the 18-position SxPID3 lattice. [Original figure](../audit/formal/latex/figures/sxpid3-source-marginal-and-bounded-audit/audit-coordinate-crosswalk.svg)

[Foundations](../MATHEMATICAL_FOUNDATIONS_2026_11.md) · [Full PDF](../output/pdf/mathematical-foundations-reader.pdf) · [Next · 2](foundations-2.md)
