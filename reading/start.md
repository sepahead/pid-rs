[Guide](../MATHEMATICAL_RESULTS_GUIDE_CURRENT.md) · [PDF pp. 1–6](../output/pdf/mathematical-results-guide-current.pdf) · [Next · Neurons, robot records and numerical checks](records.md)

---

# Mathematical results guide for December 2026

**Sepehr Mahmoudian · 29 December 2026**

**Which measurements can we discard?** Two simulated worlds use a controller with five model nerve cells. In each world a simulated drone can send a velocity estimate back to the controller. From the recorded commands, can we infer which of these two links were active? Suppose we know the input. Give ten inputs equal weight. Test four equally likely settings per input. With the east record alone, even the best rule makes 12 mistakes in 40 cases. With the west record it makes 14. With both it makes 10. Two trusted bits for the switches settle the question.

**Why compute information?** Partial information decomposition separates what the readings share, what each adds and what they reveal only together. Here the last quantity is zero with the categorical definition of Makkeh, Gutknecht and Wibral. Yet the more useful record depends on the input. Counting which settings give identical records explains both results. Pages 306–325 show why and which three of five commands preserve the earliest distinctions. Pages 326–330 start from a smaller example with light and motion.

**Three decisions.** Keep the original command record when checking an export. Test a trained controller on the task it will perform. Check whether stored probabilities still give the intended decisions. Page 167 ranks ten examples. A letter and number identify a statement. For example, G2 bounds errors when translating robot event labels to final positions. Require a one-to-one translation. Each event gets at most one position and each position at most one event. Over all 47 transfers the best translation gets 31 right. Prediction without this restriction gets 36. We chose and scored both rules on the same records. Two information averages guarantee at most 21 translation errors. The full table gives the exact 16 on pages 110–112.

## How to use this guide

Read the next five pages in order for the definitions. Pages 7–10 compare neural responses and robot records. Read pages 31–37 for exact signs, 54–78 for matching and decisions, 79–86 for neural bounds, 87–98 for synergy and cost, 99–118 for labels and spike delivery, and 119–166 for brain recordings. Pages 168–183 test sensor choices and proofs. Pages 184–207 explain exact zeros and tiny values. Page 208 explains coverage. Pages 209–237 give the limits of 103 statements. Pages 238–245 bound a sensor change. Pages 246–268 test command recovery. Pages 269–305 compare imitation with control.

A reference to a page means a physical page in this edition. The [foundation guide](../MATHEMATICAL_FOUNDATIONS_2026_11.md) explains earlier results. Cite the exact commit or release. A project result here is a proof, check or calculation made in pid-rs. The phrase does not establish priority. A program check and a mathematical proof answer different questions.

---

## What is the information in one observation?

A **source** is an input. A **target** is the quantity to predict. Use capital letters for random variables and lower-case letters for observed values. A finite list of possible values is an **alphabet**. A **law** assigns nonnegative probabilities that sum to one. The values with positive probability form the **support**.

Let $`T`$ be a target on a finite alphabet and $`X`$ one source. Write $`P`$ for their joint law. A **row** is one observation. In a count table, a row can instead stand for all observations of a given kind. Its count divided by the positive total gives its **empirical probability**. Repeating a row increases its weight. It need not supply independent evidence.

**Predict and score.** A forecast assigns probabilities to the target values. For observed value $`t`$, assigning probability $`q`$ costs $`-\ln q`$ in log loss. Here $`\ln`$ is the natural logarithm. Its unit of information is the **nat**. One bit is $`\ln 2`$ nats. A zero probability for the observed outcome gives infinite loss. Terms with zero weight in a mean contribute zero.

For $`P(X=x,T=t)>0`$, write $`P(t)`$ for $`P(T=t)`$ and write $`P(t\mid x)`$ for the joint probability divided by $`P(X=x)`$. Use the true probabilities. Knowing $`x`$ saves

```math
 -\ln P(t)+\ln P(t\mid x)=\ln\frac{P(t\mid x)}{P(t)}.
```

This **local information** can be negative. A fall from $`1/2`$ to $`1/4`$ costs an extra $`\ln 2`$ nats. Average the savings with the joint probabilities to obtain **mutual information**, written $`I(X;T)`$. It is nonnegative. It compares the best probability forecasts with and without $`X`$.

**Why use the true probabilities?** For a fixed input let $`p_t`$ be the true chance of each target $`t`$ and $`q_t`$ the forecast. Each list totals one. If any $`q_t`$ vanishes for a positive $`p_t`$, the mean cost is infinite. Otherwise the extra mean cost over forecasting the truth is

```math
 \sum_{p_t>0}p_t\ln(p_t/q_t)
 \ \ge\ \sum_{p_t>0}(p_t-q_t)
 \ =\ 1-\sum_{p_t>0}q_t\ \ge\ 0 .
```

Indeed $`\ln u\le u-1`$ for $`u>0`$ because the difference $`u-1-\ln u`$ has its minimum at one. Use $`u=q_t/p_t`$ at each positive cell. Apply this inequality to the forecast that ignores $`X`$ and average over $`X`$. This proves the nonnegativity claim. A fitted forecast can do worse on new observations.

**A different loss gives a different question.** For one error per wrong answer, predict a most probable value. The chance of success is its probability. A change from $`0.7`$ to $`0.8`$ can improve a forecast without changing that answer. Later comparisons state what happens at a tie.

---

## Which observations count as a match?

**Try a target copy.** To test a calculation with a known answer, copy one input into the target. Take two independent switches $`X,Y`$, each equally likely to be 0 or 1. Put $`T=X`$. The four switch pairs have probability $`1/4`$ each. After seeing the first switch there is no uncertainty about $`T`$. What contribution can still be assigned to the second?

A **query** is the particular observation whose value we score. Use the first row as the query. A group of sources matches when all its readings agree with that row. If a rule lists several groups, a match on at least one group is enough. Thus the rule listing the two single switches keeps three rows. Count the first row once.

| First $`X`$ | Second $`Y`$ | Target $`T`$ | Match to the first row |
|---:|---:|---:|:---|
| 0 | 0 | 0 | Both, counted once |
| 0 | 1 | 0 | First only |
| 1 | 0 | 1 | Second only |
| 1 | 1 | 1 | Neither |

[Makkeh, Gutknecht and Wibral (MGW)](https://doi.org/10.1103/PhysRevE.103.032149) define categorical shared exclusions. Excluding the nonmatching rows changes the chance of the observed target from $`1/2`$ to $`2/3`$. The local shared value is the natural logarithm of this ratio. This gives $`(2/3)/(1/2)=4/3`$. For example, with the last row as query, the eligible rows are the last three. Two of them have target 1. Every query gives the same ratio by symmetry. Write $`R=\ln(4/3)`$ nats for its mean.

**Two parts.** Let $`E`$ be the event of a match. Its **informative part** is $`-\ln P(E)`$. Its **misinformative part** is $`-\ln P(E\mid T=t)`$. Subtract the second from the first. Bayes' rule gives $`\ln[P(T=t\mid E)/P(T=t)]`$. Here the two match probabilities are $`3/4`$ and $`1`$. Their contributions are $`\ln(4/3)`$ and zero.

To check the subtraction, $`P(E\mid T=t)=P(E,T=t)/P(T=t)`$. Dividing this by $`P(E)`$ gives $`P(T=t\mid E)/P(T=t)`$. The event includes the query, so all probabilities inside the logarithm are positive for any supported query.

The rule changes the rows used to form a probability. The query stays fixed. To average, use the probability of each query in the original law. Do not average uniformly over distinct rows unless they have equal mass.

---

## How does a matching rule give an atom?

**Partial information decomposition (PID)** assigns parts of the mutual information to different ways of using the sources. The choice of definition matters. Start with the MGW definition on the preceding page. A **node** stands for one matching rule. A rule is **below** another if every match accepted by the second is accepted by the first, for every possible pattern of agreeing readings. The lower rule is less demanding. Distinct rules that agree on one small data set can still differ on other patterns.

The value before subtraction is **cumulative**. It includes the contribution at the rule and all contributions strictly below it. An **atom** is what remains when the atoms at all strictly lower rules have been subtracted once each. Start at the bottom. This subtraction in order is called Möbius inversion. For two inputs there are four rules. In the example $`R`$ denotes $`\ln(4/3)`$ nats.

| Accept when | Cumulative mean | Subtract | Atom |
|:---|---:|---:|---:|
| Either switch matches | $`R`$ | $`0`$ | $`R`$ |
| The first matches | $`\ln 2`$ | $`R`$ | $`\ln 2-R`$ |
| The second matches | $`0`$ | $`R`$ | $`-R`$ |
| Both match | $`\ln 2`$ | $`R+(\ln 2-R)-R`$ | $`R`$ |

The first row gives the **shared** contribution. The middle two give the contributions **unique** to each source under this definition. The last gives the **joint-only** contribution, also called **synergy**. The first switch determines the fair target. Its mean saving is $`\ln 2`$ nats. Knowing both switches gives this same saving. The second switch alone gives zero information because it is independent of the target. Its unique atom and the synergy cancel exactly. Since the first switch already gives the correct answer, the second cannot reduce the number of mistakes. Positive synergy alone cannot show that adding an input helps.

**Check the sign.** Each query has weight $`1/4`$. Thus $`-R=\tfrac14\ln[(3/4)^4]=\tfrac14\ln(81/256)<0`$. Compare the integers before rounding. Replacing both cancelling atoms by zero would preserve their sum and get both wrong.

One may invert the two parts separately. MGW proved nonnegativity for each component atom. The **signed** atom is their difference. A negative mean compares magnitudes. It does not count how many queries misled the observer. [General target-copy formula](../audit/formal/lean-mgw-target-copy/PUBLICATION.md)

---

## Why do five terms measure the addition of a third input?

Number the inputs $`1,2,3`$ and call them $`S_1,S_2,S_3`$. A group is a nonempty set of input numbers. Requiring agreement with all the readings in a group is different from accepting a match with any one of them.

**List only the smallest sufficient groups.** If the rule accepts group $`\{1\}`$, listing $`\{1,3\}`$ as another way to pass adds nothing. Remove such supersets. The remaining groups form an **antichain**, which means no group contains another. The collection of rules in their implication order is called a **lattice**. This name records the existence of a greatest common lower rule and a least common upper rule for each pair.

For three inputs there are 18 rules. Seven list one group. Nine list two groups. These nine are the three pairs of singletons, the three pairs of two-input groups and the three pairs formed by a singleton and its complement. Two rules list three groups, either all singletons or all two-input groups. A mixture of group sizes can only use a singleton with its complement. No fourth group can be added. The value for agreement on all three includes every atom. Agreement on the first two includes exactly the atoms at or below that rule. A rule is there if and only if it can accept the pattern where just inputs 1 and 2 match. All other rules must require 3 in every listed group.

**Count them.** A single group containing 3 can be $`\{3\}`$, $`\{1,3\}`$, $`\{2,3\}`$ or $`\{1,2,3\}`$. Among these four, only $`\{1,3\}`$ and $`\{2,3\}`$ can be listed together without containment. This gives five rules. No other rule survives the subtraction. The other thirteen cancel. The sum of the five signed means is the **conditional mutual information** of source three given the first two. It measures the extra mean saving in log loss from using all three readings instead of the first pair.

**A comparison with a different definition.** Williams and Beer first fix a target value. For each group, average the local information from that group's readings conditional on that target value. Take the smallest of these averages across the listed groups. Average the minima over the target values. This defines their cumulative minimum, often written $`I_{\min}`$. Apply the same subtraction order. Individual atoms can differ from MGW even when both sets sum to the same extra saving.

MGW supply the categorical definition. The project uses this five-term subtraction, tests exact signs and compares the two definitions on the same tables. [Derivation and examples](../audit/research/categorical-third-source-budget-sharpness/EXPOSITION.md)

---

## Which statements transfer to data or software?

**Probabilities and counts.** The entropy $`H(T)`$ of a finite target is the mean of $`-\ln P(T=t)`$ at its observed values under the law. Conditional entropy averages the corresponding loss after an input is known. Mutual information is the difference of these entropies. Taking $`X=T`$ gives $`I(X;T)=H(T)`$.

A probability law on a finite alphabet need not come from counts. For a bit with probability $`p`$ of one, the entropy is $`-p\ln p-(1-p)\ln(1-p)`$ with zero terms at zero mass. As $`p`$ increases from zero to one half, the entropy varies continuously from zero to $`\ln 2`$. At some probability its entropy is exactly $`1/16`$ nat. Its copy therefore has mutual information exactly $`1/16`$ nat.

Now use **nonnegative integer counts** with a positive total $`N`$. Write $`n_{xt}`$ for the count of pair $`(x,t)`$, and $`n_x,n_t`$ for the marginal counts. Let $`I`$ be the mutual information in nats. Substitute the empirical probabilities in the mean logarithm on page 2 and exponentiate.

```math
 \exp(NI)=\prod_{n_{xt}>0}
       \left(\frac{N n_{xt}}{n_x n_t}\right)^{n_{xt}} .
```

This product is rational. If $`I=a/b`$ for positive integers $`a,b`$, raising it to power $`b`$ would make $`\exp(Na)`$ rational. Taking a positive integer power of a transcendental number cannot give a rational number. If it did, that number before taking the power would solve a nonzero polynomial with integer coefficients. For the base of natural logarithms this contradicts [Hermite's result](https://doi.org/10.3931/e-rara-101019). Thus this count-table information is zero or irrational. The argument says nothing about a rounded value. [Proof and rounding examples](../audit/research/normalized-shannon-arithmetic/README.md)

**What counts as verification?** A formal proof in Lean checks the stated implication with its assumptions. A solver may check just one finite instance. A test of a program covers the inputs actually run. For example, a theorem about numbers already read into a table does not show that a file parser reads the right table. A proof for empirical counts says nothing about future trials without a sampling argument.

A continuous density also needs a reference measure and a scale. Neither the finite count formula nor its proof is a guarantee for a continuous estimator. [Definitions and limits](../METHODS.md)

---

[Guide](../MATHEMATICAL_RESULTS_GUIDE_CURRENT.md) · [PDF pp. 1–6](../output/pdf/mathematical-results-guide-current.pdf) · [Next · Neurons, robot records and numerical checks](records.md)
