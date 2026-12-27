# Shared-exclusion redundancy as fault tolerance for multisensor systems

**Sepehr Mahmoudian** · 26 December 2026

Cite this report as: Sepehr Mahmoudian (2026). *Shared-exclusion redundancy as fault tolerance for
multisensor systems.* pid-rs repository research note. Include the exact repository commit that
you used. The software citation is in [CITATION.cff](../../../CITATION.cff). Cite the defining
method papers separately; the References section lists them.

## Summary

Several sensors observe one situation, and some of them can fail. A failed sensor can report any
value. This note shows that the events of the Makkeh–Gutknecht–Wibral (MGW) shared-exclusions
decomposition describe exactly which true states are consistent with the reports under a stated
fault assumption. It then tests the forecast that this reading defines on recorded office
sensors with injected faults.

The results are of four kinds.

1. **Formal and exact results.** For an antichain $\alpha$ and a report $r$, the MGW source event
   around $r$ is the set of source states whose disagreement with $r$ is a fault set that
   $\alpha$ tolerates (Theorem 1). For the threshold antichain of all $(m-f)$-subsets of $m$
   sources, the event consists of the states whose values differ from $r$ in at most $f$
   coordinates (Corollary 1). This is a Hamming ball. The coordinate distance extends the
   distance Hamming defined for binary words. [Hamming (1950)](https://doi.org/10.1002/j.1538-7305.1950.tb00463.x). The forecast
   $q_\alpha(t\mid r)$, the target law inside that event, gives the true target at least the true
   joint probability whenever the actual faults are tolerated (Theorem 2). Lean 4 checks these
   three results and the counts of the parity example below, using only the standard axioms.
2. **Identities.** The averaged MGW cumulative term of $\alpha$ equals the log-score gain of
   $q_\alpha$ over the target prior in the clean law. For the threshold antichain it is the
   fault-tolerant value $\mathrm{FT}_f$. The loss $I(S;T)-\mathrm{FT}_f$ equals the sum of the MGW
   atoms outside the down-set of that antichain. The first identity is a direct rewriting of the
   MGW definition; the repository states it for two sources in its office-sensor report.
3. **Limits.** $\mathrm{FT}_f$ need not decrease as $f$ grows, and it can be negative. For three
   independent bits and their parity, the profile is $(\log2,\,-\log2,\,\log\frac87)$. The
   validity bound of Theorem 2 is weak for log loss.
4. **Recorded data with simulated faults.** We selected one or two of the four physical
   sensor fields in each row. When the rule knew this number, it beat five simple forecasts
   in 39 of 40 comparisons of mean log loss. This holds both for 20 injections per row and
   for the new average over all allowed injections. Eight of the original 40 intervals with
   720-row blocks include zero. Two rules that also knew the fault mechanism beat the
   consistency rule in 9 of 16 comparisons. In five of eight cases the two channel rules ranked on opposite sides
   of consistency. Changing the added count explains three of these reversals.
   Changing the forecast for unsupported reports explains the other two. The constant forecast won all four worst-case tests.
   The same office supplied all rows. These are development results. No field failures
   were observed for this study. Section 7 explains the positive and negative results.

The note claims no new PID measure and no scientific novelty for the forecast, which pools the
training states within a Hamming ball. MGW's own operational interpretation already describes the
case of the bottom node, where at least one sensor statement is true, and Milzman (2024) relates
antichains to erased sources; Section 11 states what this note adds. The reading also connects MGW
redundancy with the threshold and survivor-set fault models of distributed computing. All
experiments use recordings that the repository had examined before; they are development
comparisons, not confirmation.

## 1. Setting and fault model

All logarithms are natural logarithms. Information is in nats.

- There are $m$ sources $S_1,\ldots,S_m$ and one target $T$. Each takes values in a finite
  alphabet. A source state is $s=(s_1,\ldots,s_m)$, and $\mathcal S$ is the set of all source
  states. A complete realization is $z=(s,t)$, and $p$ is a probability law on these realizations.
- For a nonempty set $a\subseteq\{1,\ldots,m\}$, $s_a$ is the restriction of $s$ to the sources in
  $a$.
- An **antichain** $\alpha$ is a nonempty family of nonempty source sets such that no member
  contains another member. The **redundancy order** is $\alpha\preceq\beta$ if every $b\in\beta$
  contains some $a\in\alpha$.

**Fault model.** The true source state is $s'$. The sensors report $r\in\mathcal S$. A **fault set**
$F\subseteq\{1,\ldots,m\}$ contains the sensors that may be wrong: $r_i=s'_i$ for every
$i\notin F$, and $r_i$ is arbitrary for $i\in F$. The set of sensors that actually disagree is

$$
D(r,s')=\{i:\ r_i\ne s'_i\}.
$$

It is contained in every fault set that describes the reports. The target is not observed
through the sensors, so faults change $r$ but not $t$.

**Tolerance.** An antichain $\alpha$ **tolerates** a fault set $F$ if some collection $a\in\alpha$
avoids it: $a\cap F=\varnothing$. Read each collection as a group of sensors that is assumed to be
correct together. Then $\alpha$ tolerates $F$ exactly when at least one such group contains no
faulty sensor.

**MGW source event.** For an antichain $\alpha$ and a source state $r$,

$$
\mathfrak a_\alpha(r)=\{s\in\mathcal S:\ s_a=r_a\ \text{for at least one}\ a\in\alpha\}.
$$

This is the source part of the MGW shared-exclusion event. It is an OR across the collections of
$\alpha$ and an AND inside each collection. MGW use base-2 logarithms; this note uses natural
logarithms, which scales every information value by $\ln 2$.

## 2. The MGW event is a fault-consistency set

**Theorem 1.** For every antichain $\alpha$ and all source states $r$ and $s$,

$$
s\in\mathfrak a_\alpha(r)\iff \alpha\ \text{tolerates}\ D(r,s).
$$

*Proof.* ($\Rightarrow$) Suppose $s_a=r_a$ for some $a\in\alpha$. Every $i\in a$ has $s_i=r_i$, so
$i\notin D(r,s)$. Hence $a\cap D(r,s)=\varnothing$, and $\alpha$ tolerates $D(r,s)$.

($\Leftarrow$) Suppose $a\in\alpha$ and $a\cap D(r,s)=\varnothing$. Then no $i\in a$ lies in
$D(r,s)$, so $s_i=r_i$ for every $i\in a$. That is $s_a=r_a$, so $s\in\mathfrak a_\alpha(r)$.
$\square$

Because $D(r,s)=D(s,r)$, the statement is symmetric: the truth lies in the event around the report
exactly when the report lies in the event around the truth. The tolerated fault sets are closed
under subsets: if a collection avoids $F$, it avoids every subset of $F$. A true state $s$ can
produce the reports $r$ under some tolerated fault set exactly when $D(r,s)$ is contained in one,
which by that closure means that $D(r,s)$ is itself tolerated. So, given the reports $r$, the event
$\mathfrak a_\alpha(r)$ is the set of every true state that the reports allow if the faults are of
a kind that $\alpha$ tolerates.

**Corollary 1 (threshold antichains).** Let $0\le f<m$ and let $\alpha_f$ be the antichain of all
sets of $m-f$ sources. Then $\alpha_f$ tolerates $F$ exactly when $|F|\le f$, and

$$
\mathfrak a_{\alpha_f}(r)=\{s:\ |D(r,s)|\le f\},
$$

the Hamming ball of radius $f$ around $r$.

*Proof.* If $|F|\le f$, the complement of $F$ has at least $m-f$ elements, so it contains a set
$a$ of exactly $m-f$ elements. That set avoids $F$ and belongs to $\alpha_f$. Conversely, if some
$a\in\alpha_f$ avoids $F$, then $F$ lies in the complement of $a$, which has $f$ elements, so
$|F|\le f$. The event form follows from Theorem 1. $\square$

Two special cases fix the ends of the range. For $f=0$ the antichain is $\{\{1,\ldots,m\}\}$ and
the event is the single state $r$: no fault is tolerated. For $f=m-1$ the antichain is
$\{\{1\},\ldots,\{m\}\}$ and the event is the OR event: at least one sensor is correct. The
repository's [office-sensor report](../../evidence/real-occupancy-sensors-example-2026-09-08.md)
tested this OR event as a forecast for two sensors.

**Lemma 2 (order).** If $\alpha\preceq\beta$, then $\mathfrak a_\beta(r)\subseteq\mathfrak a_\alpha(r)$
for every $r$, and $\alpha$ tolerates every fault set that $\beta$ tolerates.

*Proof.* Let $s\in\mathfrak a_\beta(r)$, so $s_b=r_b$ for some $b\in\beta$. By the order, some
$a\in\alpha$ satisfies $a\subseteq b$, and then $s_a=r_a$. So $s\in\mathfrak a_\alpha(r)$. For
tolerance, if $b\cap F=\varnothing$ and $a\subseteq b$, then $a\cap F=\varnothing$. $\square$

A node lower in the redundancy order therefore tolerates at least the same fault patterns and has
an event at least as large. The threshold antichains form a chain, $\alpha_0\succeq\alpha_1\succeq\cdots\succeq\alpha_{m-1}$.

## 3. The consistency forecast and its information value

**Definition.** For a report $r$ with $p(S\in\mathfrak a_\alpha(r))>0$, the **consistency
forecast** is

$$
q_\alpha(t\mid r)=p\bigl(T=t\ \big|\ S\in\mathfrak a_\alpha(r)\bigr).
$$

For $\alpha_f$ it is the target law among the states within Hamming distance $f$ of the report.
Write $q_f$ for it.

**Proposition 3 (log-score identity).** Let $i^{\mathrm{sx}}_\alpha(z)$ be the MGW net pointwise
cumulative term of $\alpha$ at a supported realization $z=(s,t)$. Then

$$
i^{\mathrm{sx}}_\alpha(z)=\log q_\alpha(t\mid s)-\log p(t),
\qquad
\sum_z p(z)\,i^{\mathrm{sx}}_\alpha(z)=H(T)-\mathbb E_p\bigl[-\log q_\alpha(T\mid S)\bigr].
$$

*Proof.* MGW define the net term as $\log\frac{p(\mathfrak t\cap\mathfrak a)}{p(\mathfrak t)\,p(\mathfrak a)}$,
where $\mathfrak a$ is the event $S\in\mathfrak a_\alpha(s)$ and $\mathfrak t$ is the event $T=t$.
Both events contain $z$, so all three probabilities are positive. The quotient
$p(\mathfrak t\cap\mathfrak a)/p(\mathfrak a)$ is $q_\alpha(t\mid s)$, and $p(\mathfrak t)=p(t)$.
Taking the expectation under $p$ gives $\mathbb E[\log q_\alpha(T\mid S)]-\mathbb E[\log p(T)]$,
and $-\mathbb E[\log p(T)]=H(T)$. $\square$

The identity uses the same law $p$ for the events and the expectation, and the report equals the
true state. It describes clean data. It says nothing yet about faults or about a different
recording.

**Definition.** The **fault-tolerant value** of budget $f$ is the averaged cumulative of the
threshold antichain,

$$
\mathrm{FT}_f=H(T)-\mathbb E_p\bigl[-\log q_f(T\mid S)\bigr].
$$

It is the log-score gain, over the target prior, of the forecast that assumes at most $f$
faulty sensors, measured on clean data. $\mathrm{FT}_0=I(S_1,\ldots,S_m;T)$, because the ball of
radius zero is the observed state itself.

**Proposition 4 (cost of tolerance).** Let $\Pi_\beta$ be the averaged MGW net atoms. Then

$$
I(S_1,\ldots,S_m;T)-\mathrm{FT}_f=\sum_{\beta\not\preceq\alpha_f}\Pi_\beta .
$$

*Proof.* Möbius inversion gives, for every node $\gamma$, averaged cumulative
$=\sum_{\beta\preceq\gamma}\Pi_\beta$. The top node $\{\{1,\ldots,m\}\}$ lies above every node, so
its cumulative is the sum of all atoms, and that cumulative is $I(S_1,\ldots,S_m;T)$. The cumulative
of $\alpha_f$ is $\mathrm{FT}_f$. Subtract. $\square$

For two sources and $f=1$, $\alpha_1=\{\{1\},\{2\}\}$ is the redundancy node. Then
$\mathrm{FT}_1$ is the MGW redundancy, and the cost is the sum of the two unique atoms and the
synergy atom. This equality applies to the clean distribution. A false report can still hide the target.

**The informative part is monotone; the net value is not.** The informative component
$\mathbb E_p[-\log p(\mathfrak a_{\alpha_f}(S))]$ never increases with $f$, because the balls are
nested (Lemma 2). The net value $\mathrm{FT}_f$ subtracts a misinformative component, and Section 5
shows that it can rise, fall and become negative.

## 4. Validity under tolerated faults

**Theorem 2.** Let the true realization be $(s',t)$ with $p(s',t)>0$, and let the report $r$
satisfy: $\alpha$ tolerates $D(r,s')$. Then $p(S\in\mathfrak a_\alpha(r))>0$ and

$$
q_\alpha(t\mid r)\ge p(s',t),
\qquad\text{so}\qquad
-\log q_\alpha(t\mid r)\le-\log p(s',t).
$$

*Proof.* By Theorem 1, $s'\in\mathfrak a_\alpha(r)$. The numerator of $q_\alpha(t\mid r)$ is
$p(S\in\mathfrak a_\alpha(r),T=t)$; it is a sum of nonnegative masses that includes $p(s',t)$, so it is
at least $p(s',t)>0$. The denominator $p(S\in\mathfrak a_\alpha(r))$ includes the same mass, so it is
positive, and it is at most one. A quotient of a number at least $p(s',t)$ by a positive number at
most one is at least $p(s',t)$. $\square$

The bound holds for every report inside the tolerated fault patterns, including a report chosen by
an adversary who knows the truth. It guarantees that the forecast never gives zero probability to
the true target under tolerated faults. It does not make the forecast good: the bound is the joint
probability of the whole realization, and its average, $\mathbb E_p[-\log p(S,T)]=H(S,T)$, is at
least $H(T)$, the loss of the prior. Lean checks the probability inequality; the logarithmic form
follows because the logarithm is increasing. Section 7.3 compares the size of the bound with losses
on recorded data.

A standard way to cap the worst case is to mix with a prior $\pi$ with $\pi(t)>0$ for every $t$.
Define $q_\alpha(\cdot\mid r)$ as any law when the event has probability zero. For
$0<\lambda<1$, the forecast $\lambda q_\alpha+(1-\lambda)\pi$ has log loss at most
$-\log(1-\lambda)-\log\pi(t)$ under any faults, because it is at least $(1-\lambda)\pi(t)$.
This remark is not tested here.

## 5. Examples: the profile need not decrease

**Three-bit parity.** Let $S_1,S_2,S_3$ be independent uniform bits and $T=S_1\oplus S_2\oplus S_3$.
Each of the eight source states has mass $1/8$, and $p(t)=1/2$ for each target value.

- $f=0$: the ball is the state itself, which fixes the parity. The ratio
  $q_0(t\mid s)/p(t)$ is $1/(1/2)=2$, so $\mathrm{FT}_0=\log2$.
- $f=1$: the ball holds $s$ and its three neighbours. Each neighbour has the opposite parity, so
  one of the four states has the right target: $q_1(t\mid s)=1/4$ and $\mathrm{FT}_1=\log\frac12$.
- $f=2$: the ball holds seven states; only the complement of $s$ is missing. The states at
  distance 0 and 2 have the right parity, which is $1+3=4$ states: $q_2(t\mid s)=4/7$ and
  $\mathrm{FT}_2=\log\frac{4/7}{1/2}=\log\frac87$.

So the profile is $(\log2,\,-\log2,\,\log\frac87)\approx(0.693,\,-0.693,\,0.134)$. With one tolerated
fault, every alternative state that the fault allows has the wrong parity, so the forecast is worse
than the prior. Allowing two faults adds three states with the right parity and restores a little
information. Lean checks the three counts behind these values (4 and 1 for radius one, 7 and 4 for
radius two, and 4 states of each parity).

**Copied target with a duplicated noise pair.** Let $S_1$ be a uniform bit, let $T=S_1$, and let
$S_2=S_3$ be an independent uniform bit. The four source states $(a,b,b)$ have mass $1/4$ each.

- $f=0$: $\mathrm{FT}_0=I(S;T)=\log2$.
- $f=1$: among the supported states, the ball around $(a,b,b)$ holds $(a,b,b)$ and $(1-a,b,b)$. Their
  targets differ, so $q_1(t\mid s)=1/2$ and $\mathrm{FT}_1=0$.
- $f=2$: the ball also holds $(a,1-b,1-b)$ but not $(1-a,1-b,1-b)$, which is at distance three. Two
  of the three states have target $a$, so $q_2(t\mid s)=2/3$ and $\mathrm{FT}_2=\log\frac43$.

Here more tolerated faults give more information, because the larger ball admits the state
$(a,1-b,1-b)$, which has the right target. The state that disagrees on all three sensors is outside
both balls.

**Two-bit XOR.** For $m=2$, $\mathrm{FT}_1$ is the MGW redundancy, which is $\log\frac23<0$ for
$T=S_1\oplus S_2$ with independent uniform bits.

## 6. Computation and checks

**Algorithm.** For a law with $R$ supported realizations, one value $\mathrm{FT}_f$ needs, for each
realization, the Hamming distances to all $R$ realizations: $O(R^2m)$ operations and $O(Rm)$
memory for the table itself.
No lattice is enumerated. The full antichain lattice grows quickly with $m$: it has 4, 18, 166,
7,579 and 7,828,352 nodes for $m=2,\ldots,6$ (the Dedekind numbers minus two). pid-rs computes the
full categorical decomposition for up to four sources.

**Checks.** The table gives the September observations. The linear solve
takes the cumulative values as input. For each node its matrix has a 1
at a predecessor or at that node and a 0 elsewhere. Solving this system
gives the atoms. The floating comparisons use an absolute tolerance of
$10^{-12}$ nats. The exact checks use integer or rational arithmetic.

| Check | Inputs | Result |
|---|---|---|
| pid-rs atoms summed over the down-set of $\alpha_f$ versus the Hamming computation | 60 seeded systems, 2–4 sources, every $f$ | Largest difference $5.0\times10^{-16}$ nats |
| Same identity with a dense zeta solve; $I(S;T)$ computed directly versus the top-node cumulative; Proposition 4 with atoms from the same solve | 300 random laws, 2–4 sources | Largest differences $1.1\times10^{-15}$, $6.7\times10^{-16}$ and $1.8\times10^{-15}$ nats |
| Theorem 2 in exact rational arithmetic | Every supported truth and every tolerated report for $0\le f<m$ in the 300 laws | 613,270 checks; no violation |
| Change of the informative part as $f$ increases | The 300 laws | No increase above the tolerance |
| Exact example profiles | Parity and duplicated-noise examples | As in Section 5 |

The first check reads the categorical dump retained with the
[cross-implementation re-verification report](../../evidence/cross-implementation-reverification-2026-09-26.md),
which holds the rows and the atoms that pid-rs `discrete_sxpid_n` returned. It therefore connects
Corollary 1 to that recorded run of the Rust implementation.

**Why repeat the checks?** In five altered copies the old checker printed
success with a nonfinite solution, no generated laws, a false example,
a nonfinite informative mean or repeated reports. Two outputs even
matched a complete December run byte for byte. The original programs
on the unaltered inputs did not show those changes.

The corrected checker requires 300 laws, 19,294 nodes, 11,821 supported
rows, 897 budgets and 597 adjacent budget comparisons. It checks every
finite result and reconstructs the cumulative values from the atoms.
For each truth it builds the allowed reports separately by choosing
fields that may change. It checks both membership and coverage. It
also verifies exact nesting of the event masses and the six example
ratios. Both Python modes rejected 21 altered programs each. These
checks increase confidence in the listed finite computations. They
do not establish the general theorem or rule out every programming error.

## 7. Experiment: recorded office sensors with injected faults

### 7.1 Data, encoding and forecasts

The data are the three UCI Occupancy Detection recordings described in the
[office-sensor report](../../evidence/real-occupancy-sensors-example-2026-09-08.md): 8,143 training
rows, an earlier recording of 2,665 rows and a later recording of 9,752 rows, sampled about once
per minute. The primary analysis uses the four physical sensors: temperature, relative humidity,
light and CO$_2$. The provider derives the fifth channel, humidity ratio, from temperature and
humidity. On the training levels its entropy is 1.144 nats, and only 0.170 nats remain once the
temperature and humidity levels are known. This dependence does not rule
out a separate error in a stored value. Changing the fifth field alone tests
a report error. It cannot represent a fifth independent sensor. We keep
the five-field experiment as a sensitivity check.

Use four equal-width levels per sensor. Clip each reading to its training
range. Write $a,b$ for the training minimum and maximum and $x$ for the
clipped value. For $b>a$, evaluate $(x-a)/(b-a)$ in binary64, multiply
by 4, truncate to an integer and cap at 3. Use 0 for a constant sensor.
Clipping affected 248 temperature values and 1 light value
in the earlier recording, and 564 temperature, 27 humidity, 3 CO$_2$ and 1 light values in the later
one. The target is the binary occupancy label. The occupied fraction is 21.2% in training, 36.5% in
the earlier recording and 21.0% in the later one. With four sensors, 8.3% of the earlier rows and
34.7% of the later rows have a clean state that never occurs in training.

Fit all forecasts on the training rows only. Write $N=8143$ for the training size.
The **prior** used in the experiment is the smoothed training fraction
$(1729+1)/(8143+2)=1730/8145$. The raw fraction is $1729/8143$.
For any selected rows with $n$ observations and $b$ occupied labels, report
$(b+1)/(n+2)$ for occupancy. The empty selection gives $1/2$. This addition
of one per label is smoothing. The clean identities in Section 3 use no smoothing.

For each report $r$ and limit $f$, use these row selections.

- **Consistency.** Use rows that differ from $r$ in at most $f$ fields. This is the
  smoothed version of $q_f$.
- **Oblivious.** Match all fields. The rule ignores possible faults.
- **Oblivious with back-off.** Match all fields. When there is no match, use the prior.
- **Subset ensemble.** For every choice of $m-f$ fields, match on those fields.
  Average the resulting probabilities with equal weights. One row can enter several
  selections. The consistency rule counts it once.
- **Single average.** Repeat the last construction with one field at a time.
- **Prior.** Use all rows, whatever the report.

For the two simulated mechanisms, select $k$ distinct fields uniformly on each
evaluation row. Here $k$ is 1 or 2. Repeat the selection for the next row.

- **Random.** Replace each selected level by one of the other three, independently
  and uniformly. Exactly $k$ entries change.
- **Stuck high.** Set all selected levels to 3, the highest level. Some can already
  be 3. This tests a high output on the selected row. A persistent failure of the
  same sensors is a different model.
- **Worst case (separate test).** Given the clean row and its label, maximize the
  loss over all reports with at most $k$ changes. Repeat separately for each forecast.
  Different forecasts can face different reports. Here $k=f$.

**Two forecasts with extra knowledge.** Only these two forecasts use the mechanism
and $k$ to fit a distribution over reports. The code calls them oracles. They are
smoothed estimates. Even if the mechanism is correct, the training frequencies
can differ from the frequencies in the evaluation recording.

Let $x$ be a clean state. Let $d$ count the positions where $x$ differs from $r$.
Let $h$ count the positions where $x$ already equals 3. For each mechanism let
$K(r\mid x)$ be the probability of $r$ given $x$.

- For random replacement, $K=1/(\binom{m}{k}3^k)$ if $d=k$ and zero otherwise.
  The differing positions specify the chosen fields and the new levels.
- For stuck high, every differing position must have value 3 in $r$ and $d\le k$.
  If either check fails, $K=0$. Otherwise choose the $k-d$ other positions among
  the $h$ already high fields. Thus $K=\binom{h}{k-d}/\binom{m}{k}$, with zero
  ways if $k-d>h$. For an unchanged all-high row, $K=1$.

Let $n(x,t)$ count training rows at state $x$ with label $t$ in $\{0,1\}$.
Write $W_t=\sum_x n(x,t)K(r\mid x)$ and $W=W_0+W_1$. With no smoothing, the
training model gives probability $W_1/W$ for occupancy if $W>0$. Use either

$$
\frac{W_1+1}{W+2}
\qquad\text{or}\qquad
\frac{W_1+W/N}{W+2W/N}.
$$

If $W=0$, the first rule gives $1/2$ and the second uses the prior. Changing
the rule changes both the smoothing and this fallback. In the random model
one added unit per label weighs as much as 12 or 54 compatible rows for four
fields and 15 or 90 for five fields, in order of increasing $k$. This conversion
does not apply to stuck high. The previous range of 4 to 90 was incorrect.

**A check on actual rows.** Use four fields in the order given above, $k=f=1$,
stuck high and report $(3,3,0,3)$. In the training file this state occurs once,
with label 1. Its report has probability $3/4$ if this row is selected, since three
fields are already high. Other states can give the same report. Counting the four
choices per training row gives 18 ways for label 0 and 4 for label 1. Hence
$W_0=18/4$, $W_1=4/4$ and $W=22/4$. The first forecast is $4/15$ and the
second is $16297/89595$. The consistency rule uses 18 unoccupied and 13
occupied rows, so it gives $14/33$. A possible explanation and a likely one
need different calculations.

**Scoring.** Use the negative natural logarithm of the probability of the actual
label, averaged over rows, in nats. A smaller value is better. The main comparison
gives the correct selection count $f=k$. Section 7.4 changes this premise. For the
tables in Sections 7.2 to 7.6, version 3 averaged each row's loss over 20 injection
seeds for random and stuck high. Within each such condition all rules
saw the same reports. Each worst-case comparison maximizes the loss
separately for each rule and row.
The seeds change with $f$, so two conditions with different $f$ need not use the
same reports. Section 7.8 removes this dependence on the draws.

For each pair of rules take the difference between their mean losses on each row.
In each recording, sample 2,000 lists of rows. For each list, pick uniform block
starts independently. Copy consecutive rows, wrapping at the end. Stop at the
recording length. Sort the 2,000 means of the differences. The endpoints are
numbers 51 and 1,950 in increasing order, counting from 1. This gives a nominal
95% percentile interval for fixed fits and draws. This circular scheme is due
to Politis and Romano. The moving-block bootstrap of Künsch uses contiguous
blocks for stationary observations.
[Künsch (1989)](https://doi.org/10.1214/aos/1176347265), [Politis and Romano (1991 technical report, published 1992)](https://purl.stanford.edu/xh812zd4638). The tables show
blocks of 720 rows (about 12 hours); blocks of 60 and 360 rows are in the results file. The rows
form a time series with daily cycles, and the earlier recording spans less than two days, so even
long blocks describe variation within these recordings. The intervals are individual. They give no joint or population coverage guarantee.

### 7.2 Four physical sensors with the selection count supplied

On the training law, the profile is $\mathrm{FT}_0,\ldots,\mathrm{FT}_3=0.479,\,0.415,\,0.353,\,0.181$
nats. These are clean, unsmoothed training values. $\mathrm{FT}_1$ is 87% of
$\mathrm{FT}_0$. They do not say how much information survives an actual fault.

Mean log loss (nats per row):

| Recording, faults, budget | Consistency | Oblivious | Oblivious with back-off | Subset ensemble | Single average | Prior |
|---|---:|---:|---:|---:|---:|---:|
| Earlier, none, $f=1$ | 0.169 | 0.140 | 0.202 | 0.136 | 0.326 | 0.717 |
| Earlier, random, $f=k=1$ | 0.255 | 0.571 | 0.629 | 0.373 | 0.439 | 0.717 |
| Earlier, stuck, $f=k=1$ | 0.186 | 0.462 | 0.528 | 0.333 | 0.416 | 0.717 |
| Earlier, random, $f=k=2$ | 0.550 | 0.769 | 0.808 | 0.535 | 0.564 | 0.717 |
| Earlier, stuck, $f=k=2$ | 0.278 | 0.657 | 0.648 | 0.429 | 0.506 | 0.717 |
| Earlier, worst case, $f=k=1$ | 1.040 | 2.451 | 2.545 | 1.460 | 0.761 | 0.717 |
| Earlier, worst case, $f=k=2$ | 2.026 | 3.944 | 3.955 | 1.753 | 1.234 | 0.717 |
| Later, none, $f=1$ | 0.083 | 0.281 | 0.209 | 0.156 | 0.279 | 0.514 |
| Later, random, $f=k=1$ | 0.332 | 0.541 | 0.444 | 0.390 | 0.387 | 0.514 |
| Later, stuck, $f=k=1$ | 0.192 | 0.536 | 0.376 | 0.369 | 0.383 | 0.514 |
| Later, random, $f=k=2$ | 0.480 | 0.765 | 0.647 | 0.533 | 0.506 | 0.514 |
| Later, stuck, $f=k=2$ | 0.331 | 0.679 | 0.495 | 0.476 | 0.497 | 0.514 |
| Later, worst case, $f=k=1$ | 1.843 | 1.940 | 1.874 | 1.502 | 0.672 | 0.514 |
| Later, worst case, $f=k=2$ | 2.203 | 4.108 | 4.108 | 1.905 | 1.138 | 0.514 |

Differences in mean log loss, consistency minus the named forecast, with 95% intervals for blocks
of 720 rows (negative favours the consistency forecast):

| Recording, faults, budget | vs oblivious with back-off | vs subset ensemble | vs single average | vs prior |
|---|---:|---:|---:|---:|
| Earlier, none, $f=1$ | $-0.033$ $[-0.199,+0.087]$ | $+0.033$ $[-0.003,+0.073]$ | $-0.157$ $[-0.214,-0.100]$ | $-0.547$ $[-0.792,-0.303]$ |
| Earlier, random, $f=k=1$ | $-0.374$ $[-0.496,-0.257]$ | $-0.118$ $[-0.170,-0.064]$ | $-0.184$ $[-0.226,-0.145]$ | $-0.462$ $[-0.702,-0.241]$ |
| Earlier, stuck, $f=k=1$ | $-0.342$ $[-0.537,-0.161]$ | $-0.147$ $[-0.194,-0.101]$ | $-0.230$ $[-0.253,-0.207]$ | $-0.531$ $[-0.796,-0.292]$ |
| Earlier, random, $f=k=2$ | $-0.258$ $[-0.288,-0.220]$ | $+0.015$ $[-0.147,+0.185]$ | $-0.014$ $[-0.124,+0.099]$ | $-0.167$ $[-0.268,-0.070]$ |
| Earlier, stuck, $f=k=2$ | $-0.370$ $[-0.568,-0.179]$ | $-0.151$ $[-0.232,-0.077]$ | $-0.228$ $[-0.272,-0.188]$ | $-0.439$ $[-0.687,-0.199]$ |
| Earlier, worst case, $f=k=1$ | $-1.505$ $[-1.797,-1.195]$ | $-0.420$ $[-0.632,-0.206]$ | $+0.278$ $[+0.112,+0.416]$ | $+0.323$ $[+0.162,+0.473]$ |
| Earlier, worst case, $f=k=2$ | $-1.929$ $[-2.653,-1.051]$ | $+0.273$ $[-0.140,+0.735]$ | $+0.793$ $[+0.375,+1.238]$ | $+1.310$ $[+0.938,+1.684]$ |
| Later, none, $f=1$ | $-0.125$ $[-0.206,-0.057]$ | $-0.073$ $[-0.126,-0.023]$ | $-0.196$ $[-0.240,-0.157]$ | $-0.431$ $[-0.582,-0.311]$ |
| Later, random, $f=k=1$ | $-0.112$ $[-0.229,-0.009]$ | $-0.059$ $[-0.122,+0.018]$ | $-0.055$ $[-0.119,+0.007]$ | $-0.183$ $[-0.345,-0.041]$ |
| Later, stuck, $f=k=1$ | $-0.185$ $[-0.286,-0.091]$ | $-0.177$ $[-0.217,-0.132]$ | $-0.191$ $[-0.229,-0.151]$ | $-0.323$ $[-0.491,-0.176]$ |
| Later, random, $f=k=2$ | $-0.167$ $[-0.229,-0.101]$ | $-0.052$ $[-0.124,+0.028]$ | $-0.026$ $[-0.078,+0.028]$ | $-0.034$ $[-0.126,+0.047]$ |
| Later, stuck, $f=k=2$ | $-0.164$ $[-0.292,-0.051]$ | $-0.145$ $[-0.195,-0.089]$ | $-0.166$ $[-0.213,-0.117]$ | $-0.183$ $[-0.353,-0.027]$ |
| Later, worst case, $f=k=1$ | $-0.031$ $[-0.649,+0.602]$ | $+0.341$ $[-0.063,+0.771]$ | $+1.170$ $[+0.755,+1.597]$ | $+1.328$ $[+0.853,+1.812]$ |
| Later, worst case, $f=k=2$ | $-1.904$ $[-2.265,-1.546]$ | $+0.298$ $[+0.040,+0.585]$ | $+1.066$ $[+0.803,+1.328]$ | $+1.689$ $[+1.397,+1.982]$ |

The two fitted channel rules below have the specified mechanism.
They differ in added counts and in the forecast when no training state
can produce the report. Section 7.9 separates these choices.

| Recording, faults, budget | Oracle, one added count | Oracle, one-row pseudo-count | vs oracle, one added count | vs oracle, one-row pseudo-count |
|---|---:|---:|---:|---:|
| Earlier, random, $f=k=1$ | 0.258 | 0.278 | $-0.004$ $[-0.007,-0.000034]$ | $-0.024$ $[-0.060,-0.000084]$ |
| Earlier, stuck, $f=k=1$ | 0.176 | 0.196 | $+0.010$ $[+0.001,+0.020]$ | $-0.010$ $[-0.030,+0.011]$ |
| Earlier, random, $f=k=2$ | 0.539 | 0.552 | $+0.011$ $[+0.000245,+0.023]$ | $-0.002$ $[-0.012,+0.006]$ |
| Earlier, stuck, $f=k=2$ | 0.251 | 0.260 | $+0.027$ $[+0.009,+0.046]$ | $+0.018$ $[-0.003,+0.039]$ |
| Later, random, $f=k=1$ | 0.314 | 0.346 | $+0.018$ $[+0.004,+0.036]$ | $-0.015$ $[-0.043,+0.009]$ |
| Later, stuck, $f=k=1$ | 0.199 | 0.161 | $-0.008$ $[-0.037,+0.022]$ | $+0.030$ $[+0.003,+0.056]$ |
| Later, random, $f=k=2$ | 0.459 | 0.486 | $+0.022$ $[+0.006,+0.037]$ | $-0.006$ $[-0.015,+0.003]$ |
| Later, stuck, $f=k=2$ | 0.251 | 0.280 | $+0.080$ $[+0.032,+0.132]$ | $+0.051$ $[-0.033,+0.131]$ |

### 7.3 What the results show

1. **Random and stuck faults with the selection count supplied.** Over the 40 comparisons with the five
   fault-free forecasts (two recordings, two budgets, two fault kinds), the point estimate favoured
   the consistency forecast in 39. The exception is the subset ensemble for random faults with
   $f=k=2$ on the earlier recording ($+0.015$). The intervals cross zero in 4 comparisons with blocks
   of 60 rows and in 8 with blocks of 360 or 720 rows. Every crossing is under random faults: seven
   involve the subset ensemble, the single average or the prior, and one involves the plain
   oblivious forecast. For the latter, the earlier recording with two random
   replacements gives $[-0.455807,0.029811]$ nats with 720-row blocks.
   Stuck faults give no crossing.
2. **The two fitted channel rules.** The largest absolute difference from consistency
   in the 16 comparisons was about $0.080424$ nats per row for these 20 seeds.
   The channels won 9 of the 16 comparisons. They have no guarantee of optimal
   performance on new recordings. Section 7.8 checks the rounding and the draws.
3. **No faults.** On the earlier recording, the differences from the oblivious forecasts and the
   subset ensemble have intervals that include zero; the single average and the prior are worse.
   On the later recording, the consistency forecast was better than every other forecast. Pooling uses nearby training states
   and can help on unseen states. The later recording has more unseen states (34.7%).
   These comparisons do not isolate the cause of the improvement.
4. **Worst-case faults.** The consistency forecast was worse than the constant prior in all four
   conditions, by 0.32 to 1.69 nats, and worse than the single-sensor average. An adversary who
   knows the truth can choose a report whose ball is dominated by the other label.
5. **Theorem 2 on these data.** Theorem 2 concerns the law used to fit the forecast. It applies only
   to rows whose true state and label occur together in training: 91.7% of the earlier rows and
   65.1% of the later rows. On those rows the mean of the bound $-\log\hat p(s',t)$ is 3.46 and
   3.81 nats, while the mean worst-case loss of the smoothed forecast is about 1.0 for $f=1$ and 1.7
   to 1.8 for $f=2$. On the other rows the mean worst-case losses are 1.7 to 4.05 nats. The scored
   forecast is smoothed and fitted on another recording, so it lies outside the theorem's premises:
   smoothing alone can move it below the bound, for example to $61/102<0.6$ when 60 of 100 rows
   equal $(s',t)$, the other 40 have the opposite label and the ball holds
   all rows. These numbers show the scale of the bound. They do not test it.

### 7.4 Wrong budgets and partial fault rates

The table gives the consistency forecast when the assumed budget $f$ differs from the injected
count $k$, with 720-row intervals:

| Recording, faults, assumed $f$, injected $k$ | Consistency | vs subset ensemble | vs single average | vs prior |
|---|---:|---:|---:|---:|
| Earlier, random, $f=1$, $k=2$ | 0.685 | $+0.075$ $[-0.062,+0.207]$ | $+0.121$ $[+0.063,+0.178]$ | $-0.032$ $[-0.210,+0.151]$ |
| Earlier, stuck, $f=1$, $k=2$ | 0.385 | $-0.124$ $[-0.196,-0.049]$ | $-0.122$ $[-0.182,-0.056]$ | $-0.332$ $[-0.630,-0.049]$ |
| Earlier, random, $f=2$, $k=1$ | 0.352 | $+0.010$ $[-0.072,+0.096]$ | $-0.088$ $[-0.123,-0.055]$ | $-0.365$ $[-0.545,-0.205]$ |
| Earlier, stuck, $f=2$, $k=1$ | 0.234 | $-0.056$ $[-0.108,-0.005]$ | $-0.181$ $[-0.221,-0.144]$ | $-0.483$ $[-0.743,-0.248]$ |
| Later, random, $f=1$, $k=2$ | 0.730 | $+0.099$ $[+0.045,+0.157]$ | $+0.225$ $[+0.176,+0.275]$ | $+0.216$ $[+0.092,+0.331]$ |
| Later, stuck, $f=1$, $k=2$ | 0.459 | $-0.096$ $[-0.132,-0.058]$ | $-0.037$ $[-0.094,+0.021]$ | $-0.055$ $[-0.246,+0.116]$ |
| Later, random, $f=2$, $k=1$ | 0.253 | $-0.084$ $[-0.155,-0.004]$ | $-0.134$ $[-0.175,-0.077]$ | $-0.261$ $[-0.370,-0.176]$ |
| Later, stuck, $f=2$, $k=1$ | 0.177 | $-0.130$ $[-0.189,-0.060]$ | $-0.207$ $[-0.245,-0.159]$ | $-0.337$ $[-0.473,-0.232]$ |

Too small a budget ($f=1$, $k=2$) with random faults removes the advantage: on the later recording
the consistency forecast is worse than all three forecasts shown, including the constant prior
($+0.216$). With stuck faults it keeps an advantage over the subset ensemble. With $f=2$ and $k=1$ the result also depends on the
recording. For example, on the earlier recording the random loss is 0.352
compared with 0.255 when $f=1$. The 20 draws per row differ between the two runs.

**What fraction of rows must be affected?** Suppose each row has the same
probability $\rho$ of a random replacement on $k=f$ fields. The selection must
not favour any clean state or label. Keep the forecasts fixed. Write $a$ for
the mean loss of a comparator minus the mean loss of consistency on clean rows,
and $b$ for the corresponding difference with replacement. Linearity of expectation
gives $(1-\rho)a+\rho b$. A positive difference favours consistency. If $a<0<b$,
the two rules tie at $\rho=-a/(b-a)$. No independence between rows is necessary
for the mean. If risk depends on the input, use a separate weight for each row.

On the earlier recording, the 20-seed estimates with $f=1$ give thresholds
near 0.21790 against the subset ensemble and 0.08536 against plain exact
matching. With $f=2$ they give 0.25690 against plain matching and 0.04853
against matching with back-off. The subset ensemble wins at both endpoints
for $f=2$, so it wins throughout. On the later recording consistency wins
against the five simple forecasts at both endpoints for each budget. A clean
advantage alone would not prove this last statement.

### 7.5 The secondary five-channel analysis

Adding humidity ratio as a fifth field gave a similar pattern. With the selection count supplied,
the consistency forecast beats all five simple forecasts in
random and stuck conditions, and it loses to the prior under worst-case faults. The profile is
$0.481,\,0.404,\,0.314,\,0.260,\,0.159$ nats. All numbers are in the results file.

### 7.6 Choosing three sensors

For each of the ten sets of three of the five channels, the table gives four training-law criteria
and three losses on the later recording with a budget of one fault. “Worst single erasure” is the
smallest mutual information left after removing one of the three channels. T, H, L, C and W denote
temperature, humidity, light, CO$_2$ and humidity ratio.

| Sensors | MI | $\mathrm{FT}_1$ | $\mathrm{FT}_2$ | Worst single erasure | MI minus $\mathrm{FT}_1$ | Oblivious, random | Consistency, random | Consistency, worst case |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| THL | 0.476 | 0.412 | 0.243 | 0.204 | 0.064 | 0.562 | 0.425 | 1.999 |
| THC | 0.297 | 0.221 | 0.120 | 0.204 | 0.076 | 0.747 | 0.530 | 1.555 |
| THW | 0.209 | 0.074 | 0.080 | 0.051 | 0.135 | 0.818 | 0.469 | 1.084 |
| TLC | 0.475 | 0.406 | 0.266 | 0.258 | 0.069 | 0.592 | 0.298 | 1.178 |
| TLW | 0.475 | 0.406 | 0.236 | 0.199 | 0.070 | 0.581 | 0.389 | 1.840 |
| TCW | 0.282 | 0.224 | 0.119 | 0.199 | 0.058 | 0.733 | 0.520 | 1.557 |
| HLC | 0.475 | 0.385 | 0.219 | 0.251 | 0.090 | 0.635 | 0.407 | 1.561 |
| HLW | 0.471 | 0.166 | 0.264 | 0.051 | 0.305 | 0.854 | 0.316 | 1.098 |
| HCW | 0.259 | 0.077 | 0.088 | 0.051 | 0.182 | 0.854 | 0.549 | 1.206 |
| LCW | 0.473 | 0.370 | 0.217 | 0.236 | 0.104 | 0.698 | 0.347 | 1.301 |

The set HLW has almost the largest mutual information (0.471), but the largest loss of clean
information under one tolerated fault ($\mathrm{MI}-\mathrm{FT}_1=0.305$): without light, humidity
and humidity ratio together carry only 0.051 nats about occupancy. The worst single erasure flags the
same weakness, and $\mathrm{FT}_2$ does not. The three sets with the largest loss all contain the
humidity and humidity-ratio pair, which is nearly redundant. This is one post hoc example.

Rank each training criterion and the **negative** of the evaluation loss over
the ten sets. The Spearman correlation is the correlation of the ranks, with
tied values assigned their mean rank. On the later recording the correlations
for $\mathrm{FT}_1$ and mutual information, in that order, are 0.94 and 0.95
for clean consistency forecasts. They are $-0.68$ and $-0.70$ for the worst
case. Thus the ranking often reverses. These ten overlapping sets cannot
establish a cause or a general selection rule. The
[version 3 results](results/experiment-v3.json) give every correlation.

### 7.7 Limits of the experiment

The three recordings come from one office and had been examined before this experiment was
designed, so the results are development evidence. The quantizer, the fault models, the budgets and
the choice of sensors were chosen by the author, and no protocol was registered in advance. The
main random and stuck comparisons supply the number of fields selected on
each row. This is extra knowledge. It is not necessarily the number changed.
Real sensor faults include drift, delay, intermittent failure and correlated failure. The oracle and
the fault models are simple. The block bootstrap does not model the shift between recordings. No
claim is made for other rooms, sensors, quantizers or targets.

### 7.8 Does the choice of the random draws matter?

The project asked this question after seeing the results in Section 7.2.
We kept the rows and all forecasts fixed. For each row, enumerate every
choice of fields and replacement levels. Take the average of the losses,
then average over rows. Do not first average probabilities and then take
a logarithm. The two operations differ. For example, two equally likely
reports giving probabilities $1/4$ and $3/4$ to the correct label have
mean loss $-\log(3/16)/2$, greater than $-\log(1/2)$.

The next table gives the four-field results in nats per row for $f=k$.
The number in the first column is the number of fields selected. The
last two columns use the channel probabilities in Section 7.1. Their
headings give the count added to each label, with the stated fallback
when $W=0$. Read the numbers as means over all allowed replacements on
these rows. The intervals in Section 7.2 concern the original 20 draws.

| Recording, mechanism, count | Consistency | Subset mean | Channel, 1 | Channel, $W/N$ |
|---|---:|---:|---:|---:|
| Earlier, random, 1 | 0.257309 | 0.374333 | 0.260395 | 0.281615 |
| Earlier, stuck, 1 | 0.186917 | 0.331971 | 0.176811 | 0.198707 |
| Earlier, random, 2 | 0.546253 | 0.533335 | 0.535082 | 0.549025 |
| Earlier, stuck, 2 | 0.280265 | 0.430979 | 0.254937 | 0.264337 |
| Later, random, 1 | 0.330731 | 0.390255 | 0.312916 | 0.345045 |
| Later, stuck, 1 | 0.192125 | 0.368784 | 0.200148 | 0.162340 |
| Later, random, 2 | 0.477980 | 0.531265 | 0.457042 | 0.483510 |
| Later, stuck, 2 | 0.330354 | 0.475804 | 0.249345 | 0.280014 |

**Do we still choose the same rule?** For each of the eight rows, compare
consistency with each of the other rules before rounding. It wins eight
times each against plain matching, matching with back-off, the prior and
the single average, and seven times against the subset mean. The exception
is the earlier recording with two random replacements. Thus the original
39 wins in 40 comparisons survive. This is a count of comparisons on two
recordings, not 40 independent tests. In the five-field sensitivity analysis
the count stays at 40 of 40.

The channel rules with added counts 1 and $W/N$ beat consistency six and
three times respectively. Both win twice. In five rows the choice between
a channel rule and consistency depends on which prescription we use.
Section 7.9 separates the two changes. For example,
on the later recording with one stuck field the ordering is
$0.162340<0.192125<0.200148$. The greatest absolute difference increases
from about 0.080424 to 0.0810084 nats per row. A claim of a difference
below 0.081 only applies to the original draws. None of the 56 pairwise
comparisons with consistency changes sign at the full fault rate.

**A decision changes at a partial rate.** Use the earlier recording and
one random replacement. Use the subset mean as comparator in Section 7.4.
The unrounded clean losses give $a\approx-0.03298974$. With the 20 draws $b$ was about 0.11840656. With all
replacements it is about 0.11702411. Thus the break-even fraction moves
from 0.217903 to 0.219911. At $\rho=0.219$ the 20-draw difference is
$+0.000166$ nats per row. The full average gives $-0.000137$. This fraction
was chosen after seeing the thresholds to show the change. It is not a
measured failure rate. The other three finite thresholds for four fields
become 0.085519, 0.255990 and 0.048223 in the order in Section 7.4.
All four finite crossings move, and all 16 cases without a crossing keep
their result. No assumption about a typical fault rate follows.

**What did we verify?** Integer counts give rational probabilities for
the observed labels. In a condition with equally likely injections, write
$u_j$ for one such probability and $w_j$ for its positive integer count
of occurrences. The total $M=\sum_j w_j$ is the same for each rule.
The mean loss is $-\log(\prod_j u_j^{w_j})/M$. A larger product therefore
gives a smaller loss. Compare products by clearing the positive denominators.
For each four-field condition this gives the exact sign of each loss
difference from consistency. The displayed means use natural logarithms
in decimal arithmetic with 60 significant digits. The break-even rates
and partial-rate comparisons use numerical means. The calculation still
uses the recorded labels and the original computer rounding for sensor
levels. It removes the variation from fault draws for the two specified
mechanisms. It cannot remove uncertainty about other recordings.

**Why use MGW?** Ordinary counting is enough to implement the rule and
compare the losses. For up to $f$ arbitrary substitutions, the project identifies the set
of compatible rows with an MGW event. This ball can contain states of zero
likelihood under either simulated channel. Propositions 3 and 4 explain which
terms of the clean decomposition it retains. Neither the published MGW
definition nor the new identity can choose between the fitted forecasts
without a model of failure or data with known failures.

### 7.9 Why does the winning rule change?

Section 7.8 compared two prescriptions. They change two things at once.
On a report with positive training weight $W$, add 1 or $s=W/N$ to the
weight for each label. When $W=0$, use $h=1/2$ or the training forecast
$p=1730/8145$ for occupancy. The fallback is this choice for an unsupported
report. Test all four combinations on the same assignments. Each assignment
specifies one evaluation row, the selected fields and the replacements.
In the stuck case count different selections separately even when they
give the same report. Each row has the same number of assignments within
a condition. Thus their average gives equal weight to each row.

**How to read the table.** Read E and L as the earlier and later recordings.
R means random replacement, S means stuck high. The digit gives the number
of selected fields, also used as the budget. Of the $M$ assignments,
$z_0$ and $z_1$ count those with $W=0$ and true labels 0 and 1, respectively.
The five losses are means in nats per row. Compare consistency (C) with
a channel rule in each column. The pair names the added count and fallback.
The original comparison uses the first and last of the four pairs.

| Case | $M$ | $z_0$ | $z_1$ | C | $(1,h)$ | $(1,p)$ | $(s,h)$ | $(s,p)$ |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| ER1 | 31980 | 0 | 483 | 0.257309 | 0.260395 | 0.273325 | 0.268685 | 0.281615 |
| ER2 | 143910 | 0 | 0 | 0.546253 | 0.535082 | 0.535082 | 0.549025 | 0.549025 |
| ES1 | 10660 | 17 | 251 | 0.186917 | 0.176811 | 0.196245 | 0.179273 | 0.198707 |
| ES2 | 15990 | 0 | 66 | 0.280265 | 0.254937 | 0.258471 | 0.260803 | 0.264337 |
| LR1 | 117024 | 5460 | 1504 | 0.330731 | 0.312916 | 0.302719 | 0.355242 | 0.345045 |
| LR2 | 526608 | 0 | 0 | 0.477980 | 0.457042 | 0.457042 | 0.483510 | 0.483510 |
| LS1 | 39008 | 4711 | 869 | 0.192125 | 0.200148 | 0.164345 | 0.198143 | 0.162340 |
| LS2 | 58512 | 1750 | 233 | 0.330354 | 0.249345 | 0.239165 | 0.290195 | 0.280014 |

**Check a change by hand.** At fixed added count the supported terms cancel.
For each unsupported label 0, the loss changes from $-\ln(1/2)$ to
$-\ln(1-p)$ when we use $p$. For label 1 it changes to $-\ln p$.
Thus the change in mean loss is

$$
\frac{z_0\ln(1/[2(1-p)])+z_1\ln(1/[2p])}{M}.
$$

For LS1 this is about $-0.035803$ nats per row. Subtracting that magnitude
from $0.200148$ gives about $0.164345$, below $0.192125$. Changing the
added count alone gives $0.198143$, still above $0.192125$. For ES1 the
fallback effect has the opposite sign. Most unsupported assignments
there have label 1. In both cases the fallback alone changes the winner
at either added count.

For ER2, LR1 and LR2 only the added count changes the winner at either
fallback. For ER1 consistency wins all four comparisons. For ES2 and LS2
the channel wins all four. This accounts for the five reversals in eight
cases. The earlier attribution of all five to smoothing was incorrect.
The result describes these two recordings and these two choices per step.
It does not tell us which rule to fit at another site. Direct scoring
settles this question. The MGW identity explains which states consistency
combines. It specifies neither added counts nor fallback probabilities.

## 8. Negative results and their reasons

- **Worst-case faults.** The consistency forecast lost to the constant prior under worst-case
  faults. Validity (Theorem 2) is a zero-avoidance guarantee, not a minimax guarantee.
- **Too small a budget.** With two random faults and an assumed budget of one, the consistency
  forecast was worse than the prior, the subset ensemble and the single average on the later
  recording.
- **Few faulted rows.** When few rows are faulted, the clean-data cost decides: on the earlier
  recording the consistency forecast beats the subset ensemble only above a random
  replacement rate of about 22% ($f=1$), and never for $f=2$.
- **Interval sensitivity.** With 60-row blocks, 4 of the 40 matched-budget comparisons have
  intervals that include zero; with 360- or 720-row blocks, 8 do. The first version of this note
  reported only 60-row blocks and claimed that every interval excluded zero; that claim did not
  survive longer blocks.
- **Negative correlations.** Across the ten sensor sets, both mutual information and
  $\mathrm{FT}_1$ correlate negatively with worst-case consistency performance.
- **Non-monotone and negative profiles.** Parity gives $\mathrm{FT}_1=-\log2$, and the
  duplicated-noise example gains information as $f$ grows. A fault-tolerant value is not a
  monotone “robust information” function.
- **Two-sensor OR forecast.** The office-sensor report found the OR forecast ($f=m-1$ for $m=2$)
  worse than light alone and joint matching on clean data. That is the most permissive ball, and
  the present results agree that large budgets cost clean performance.
- **Sensor selection.** The subset study does not show that ranking by $\mathrm{FT}_1$ selects
  better sensor sets than mutual information or the worst single erasure.

## 9. What this adds for sensors and physical intelligence

- **A one-parameter fusion rule with a meaning.** Choose the number $f$ of sensors to tolerate. The
  forecast pools training states within Hamming distance $f$ of the reports. Its clean value is the
  MGW cumulative $\mathrm{FT}_f$ (Proposition 3), its loss of clean information is a sum of named MGW
  atoms (Proposition 4), and it never assigns zero probability to the truth under tolerated faults
  (Theorem 2), for true states and labels that occur in the fitting law. In the matched tests, knowing the
  mechanism led to fitted rules whose ranking depended on smoothing or the
  fallback forecast. Too small a
  budget can fail. The consistency rule lost every worst-case test against the prior.
- **A degradation profile.** The values $f\mapsto\mathrm{FT}_f$ summarize how much clean target
  information the consistency forecast keeps when it must tolerate $f$ faults. In one post hoc
  example (HLW), the loss $\mathrm{MI}-\mathrm{FT}_1$ exposed a single point of failure that mutual
  information alone hides; the worst single erasure showed the same weakness.
- **Beyond thresholds.** Theorem 1 holds for every antichain, not only thresholds. An antichain is a
  list of sensor groups, each assumed correct together; this is the survivor-set description of
  dependent failures in distributed computing (Section 11). A designer can encode, for example,
  “the two cameras share a power supply” by the choice of groups.
- **Placement.** For sensor placement, a candidate layout can be scored by $\mathrm{FT}_f$ at the
  required budget, and then tested with task loss under a declared fault model on new recordings.
  The [sensor-placement guide](../../../PID_SENSOR_PLACEMENT_AND_GALADRIEL_GUIDE.md) describes the
  required evidence gates. No placement improvement is established here.

## 10. Routes considered

Each route lists its assumption, the decision and what would change it.

1. **No action.** The clean information alone cannot specify a failure mechanism.
   Compare losses under stated rules for the reports. *Would change if:* a fault study existed.
2. **Mutual information for sensor selection.** *Assumption:* more information means more
   robustness. *Decision:* kept as a baseline; it missed the HLW single point of failure.
3. **Worst single erasure (removal).** *Assumption:* faults remove sensors. *Decision:* kept as a
   baseline; it also flags HLW, but it models erasure, not wrong values.
4. **Oblivious forecast.** *Assumption:* no faults. *Decision:* baseline; it degrades sharply under
   faults.
5. **Leave-$f$-out subset ensemble.** *Assumption:* averaging reduces fault damage. *Decision:*
   baseline; it lost to the consistency forecast under stuck faults, and under random faults in
   most comparisons.
6. **Single-sensor average.** *Assumption:* one faulty sensor affects one term. *Decision:*
   baseline; it was the most robust non-constant forecast under worst-case faults.
7. **Fault-aware Bayes forecast.** *Assumption:* the fault model is known. *Decision:* used as an
   oracle for the injected channel. Deployment would require a justified or estimated fault model.
8. **Consistency forecast from MGW threshold events.** *Decision:* **selected** as the object of
   study. *Would change if:* it lost to simpler forecasts under random faults on new recordings.
9. **Minimax forecast for worst-case faults.** The office comparison tests given
   rules. It does not optimise over forecasts. Section 10.1 solves a separate game.
10. **Mixture with the prior.** Section 4 gives a bound. The office test does not use this mixture.
11. **Continuous measurements.** Ehrlich and colleagues (2024, DOI
    10.1103/PhysRevE.110.014115) study a continuous functional and an estimator.
    A neighbourhood in that estimator does not specify which recorded values
    an adversary can change. A continuous fault interpretation remains open.

### 10.1 When the same report gives two different decisions

A [finite comparison](../../../output/RESEARCH_NOTES_2026_10_10.md) asks
whether any forecast can reduce the largest possible loss. Take binary
sources with masses $9,1,1,9$ divided by 20 for $00,01,10,11$. The target
is the first bit. At least one field must be correct. Require a positive
probability for each target at each report. For each truth take the largest
allowed negative log probability of the true target. Then average over truths.

Consider a random attack. Output 01 with probabilities $4/9,1,0,5/9$
in the stated order. Otherwise output 10. For either report the two target
masses are each $1/4$. For example, for report 01 the masses are
$(9/20)(4/9)+1/20$ and $(9/20)(5/9)$. With probabilities $u,1-u$
the product $u(1-u)\le1/4$. Thus the conditional mean loss is at least
$\ln 2$. The worst allowed loss at each truth is at least its average
under this attack. A constant fair forecast attains $\ln2$. This proves
optimality for the worst-case question.

The consistency rule instead divides the target-zero masses $10,10,9,1$
by the event masses $11,19,19,11$, respectively, all in twentieths.
The smallest correct probability among the three allowed reports is
$9/19$ on each diagonal truth and $1/11$ on each other truth. Its loss is
$(9/10)\ln(19/9)+(1/10)\ln11>\ln2$.

Now choose uniformly among the three allowed reports at every truth.
The common likelihood $1/3$ cancels in Bayes' formula. Consistency is
the posterior in this model. It minimises ordinary mean log loss by the
nonnegativity of relative entropy. The change in the reporting rule
and the loss criterion explains the different conclusions.

## 11. Relation to prior work

- **MGW (2021), Section V.B,** give the operational interpretation closest to this note. A channel
  emits a true statement $(S_1=s_1)\lor\cdots\lor(S_n=s_n)$ whose substatements may be false, and a
  receiver who knows the joint law infers $t$ in a Bayes-optimal way; the measure averages only over
  the uses in which every substatement is true. That receiver's forecast is the consistency forecast
  of the bottom node $\{\{1\},\ldots,\{m\}\}$ ($f=m-1$), and the restriction to true substatements
  is the clean-data caveat of Proposition 3. This note extends that reading to every antichain
  (Theorem 1), names the threshold antichains and their Hamming balls, and adds the validity bound,
  the cost identity, the examples and the fault-injection test.
- **Gutknecht, Wibral and Makkeh (2021)** describe PID atoms through part-whole relations and formal
  logic. In that reading an antichain is a disjunction over its collections, and each collection is
  a conjunction of sources. The threshold antichain $\alpha_f$ is then the disjunction over all
  groups of $m-f$ sources, which is the consistency statement used here.
- **Marzullo (1990)** fuses interval readings from sensors of which at most $f$ are faulty by
  keeping the values consistent with at least $m-f$ sensors. Corollary 1 is the categorical
  analogue of that consistency set.
- **Junqueira, Marzullo, Herlihy and Draque Penso (2010)** replace the threshold model by survivor
  sets to express dependent failures: in every run, at least one survivor set contains only correct
  processes. The collections of an MGW antichain play that role, because $\alpha$ tolerates $F$
  exactly when some collection contains no faulty sensor. **Malkhi and Reiter (1998)** use general
  fail-prone systems for Byzantine quorums. The complements of the collections of $\alpha$ form such
  a system: the tolerated fault sets are exactly the subsets of those complements. Theorem 1 states
  the consistency set that these structures define for categorical reports.
- **Milzman (2024)** studies sensors that fail by erasure. A failure pattern “redundantly
  satisfies” an antichain when some collection is always fully available (his Definition 3); this is
  the erasure analogue of tolerance. His Theorem 1, an order-reversing correspondence between
  antichains and failure families, contains the tolerance half of Lemma 2, and he uses the threshold
  antichain of all $(n-\ell)$-subsets for up to $\ell$ failures. His redundancy measure
  $I_{\mathrm{ft}}$ minimizes mutual information over those failure patterns, so it is monotone in
  $\ell$ and lies between 0 and $I(T;X)$. This note keeps the MGW measure, whose threshold values
  $\mathrm{FT}_f$ need not be monotone (Section 5), and treats faults that report wrong values
  rather than erasures.

## 12. Rust implementation and computational cost

pid-rs has no API for the fault-tolerant value or the consistency forecast. The retained code is
research Python. pid-rs `discrete_sxpid_n` computes the full decomposition for up to four sources,
from which $\mathrm{FT}_f$ is a down-set sum, as the cross-check confirms. A direct implementation
would take the empirical table of $R$ occupied source–target states, compute
$\mathrm{FT}_f$ in $O(R^2m)$ time and $O(Rm)$ memory, and build the forecast for any report in
$O(Rm)$ time; a precomputed table over all $\prod_i|\mathcal S_i|$ reports gives constant-time
lookup at that memory cost. With four levels, the table has 256 entries for the four physical
sensors and 1,024 for five channels.
Version 3 has a historical one-core run of 26 seconds on an Apple M4 Max.
This covered its 20 draws, two analyses, three block lengths and 2,000
bootstrap resamples per comparison. No performance comparison is claimed.

The calculations in Sections 7.8 and 7.9 use Python. Each reads 20,560 rows.
Section 7.9 restricts the analysis to four fields. The four combinations
replace two channel predictions per condition and use the same order of work.
Let $L=4^m$ be the number of reports. Checking each clean state against each
report takes $O(mL^2)$ elementary operations for either fixed mechanism and
fixed selection count. Section 7.8 checks $4L$ distributions per field count,
one for each clean state, mechanism and positive selection count. It checks
one at a time. Section 7.9 checks the $4L$ four-field distributions again
for each recording. It stores $L$ at a time, with up to 54 distinct reports
per distribution. Fitting the distance and channel rules uses at
most $O(mRL)$ field comparisons. The subset means additionally store the
counts for each selected group and its observed levels. There are at most
$2^m$ groups. Scoring can group rows by clean state and label first, then
visit each allowed injection for that state. It stores counts by probability
for each rule. These costs exclude integer arithmetic. An integer product
can need as many bits as the sum of the bit lengths of the factors, with
repetition. The code targets these small tables offline. It has no production
resource limits, deadline or cancellation interface. Failed checks stop the
run. No timing for a Rust implementation of this calculation is available.

## 13. Evidence, reproduction and review

The [file inventory](MANIFEST.json) distinguishes the current programs
from earlier observations. To check the December results, see the commands
and environment in the review. The earlier reference remains fixed.

- [`lean/FaultTolerantInformation.lean`](lean/FaultTolerantInformation.lean): the event and tolerance
  statements, the probability inequality in Theorem 2, the order
  implications and the parity counts. The logarithm step and the
  experimental losses require separate arguments. See
  [`lean/AxiomReceipt.lean`](lean/AxiomReceipt.lean) and its output
  [`results/lean-axioms.txt`](results/lean-axioms.txt). The file compiles against the repository's
  pinned Lean 4.33.0 and Mathlib project in `audit/formal/lean` without adding files to it.
- [`python/theory_checks.py`](python/theory_checks.py) and
  [the down-set check](python/check_threshold_down_sets.py). Compare the
  [original results](results/theory_checks.txt) with the
  [December recalculation](results/dense-december.txt).
  [The test plan](THEORY-PLAN.md), [earlier failures](prior/false-passes.json)
  and [21 adverse cases](python/test_theory_checks.py) distinguish the two versions.
- [`python/fault_tolerant_experiment_v3.py`](python/fault_tolerant_experiment_v3.py) and its output
  [`results/experiment-v3.json`](results/experiment-v3.json), which Section 7 reports. The earlier
  versions are kept with their outputs. Version 1
  ([script](python/fault_tolerant_experiment_v1.py), [output](results/experiment-v1.json)) used one
  injection seed and also reported Brier scores. Version 2
  ([script](python/fault_tolerant_experiment_v2.py), [output](results/experiment-v2.json)) added 20
  seeds and 60-row block intervals on all five channels. Version 3 answers the review of version 2:
  the four physical sensors as the primary analysis, three block lengths, wrong budgets, partial
  fault rates, a back-off baseline, two oracle smoothings, applicability of Theorem 2 and every
  subset correlation.
- [`run.sh`](run.sh) compares the original experiments, theory calculations
  and selected checks with their original recorded outputs.
  The earlier [confirmation](results/reproduction-confirmation.txt) matched
  every file it checked. The December repeat matched all three experiments and
  the Lean output. It **failed** the byte check on two printed residuals of the
  floating-point solve in Section 6. The first and third maxima were both
  $1.554\times10^{-15}$ instead of $1.110\times10^{-15}$ and
  $1.776\times10^{-15}$. All remained below the fixed $10^{-12}$ tolerance.
  With a different NumPy wheel the first maximum matched September,
  but the third was $1.332\times10^{-15}$. All 613,270 rational checks
  gave the same result. Both byte comparisons failed. We retain those
  failures and keep the original acceptance rule. The cause of the last
  digits is unresolved.
- [Plan for Section 7.8](AVERAGE-PLAN.md), [program](python/average.py) and
  [complete results](results/average.json). Use Python 3.14.6 with NumPy 2.4.6
  and the three files specified in the manifest. From this study directory run
  `python3 -IB python/average.py DATA`, with `DATA` the directory of the files.
  Compare standard output with the complete results. Repeat with `-OIB`.
  The two programs share inputs and one encoding check. The new program
  computes the predictions as fractions and compares them with version 3
  on all 256 and 1,024 possible reports. It checks the number of ways to
  obtain each report both by enumeration and by the formulas in Section 7.1.

- [Plan for Section 7.9](FALLBACK-PLAN.md), [program](python/fallback.py)
  and [complete results](results/fallback.json). Run
  `python3 -IB python/fallback.py DATA` and repeat with `-OIB`.
  Check all eight records, 32 loss comparisons and four rejection tests.
  This calculation uses the same rows and parts of the Section 7.8 code.
  It is a retrospective test of the explanation.

**Checker correction.** The original checker could hide JSON `NaN` in its error maximum and drop
extra rows through `zip`. It now rejects nonfinite values, unequal columns and invalid categorical
or antichain inputs before comparison. Its
[26 subprocess controls](python/check_threshold_down_sets_self_test.py) pass in normal and
optimized Python; the historical checker fails seven. The valid 60-system output is byte-identical.
No theorem, forecast, experiment or tolerance changed.

The UCI files are not retained; `run.sh` takes their directory and checks their SHA-256 values.
The review record is [`REVIEW.md`](REVIEW.md). Evidence classes: formal proof (Lean, bounded to the
encoded statements), execution evidence (the checks and the experiment), and model review. No
human review is claimed.

## References

- K. Marzullo (1990). Tolerating failures of continuous-valued sensors. *ACM Trans. Comput. Syst.*
  8(4), 284–304. [DOI 10.1145/128733.128735](https://doi.org/10.1145/128733.128735).
- D. Malkhi and M. Reiter (1998). Byzantine quorum systems. *Distributed Computing* 11(4), 203–213.
  [DOI 10.1007/s004460050050](https://doi.org/10.1007/s004460050050).
- F. P. Junqueira, K. Marzullo, M. Herlihy and L. Draque Penso (2010). Threshold protocols in
  survivor set systems. *Distributed Computing* 23(2), 135–149.
  [DOI 10.1007/s00446-010-0107-3](https://doi.org/10.1007/s00446-010-0107-3).
- A. Makkeh, A. J. Gutknecht and M. Wibral (2021). Introducing a differentiable measure of pointwise
  shared information. *Phys. Rev. E* 103, 032149. [arXiv:2002.03356v5](https://arxiv.org/abs/2002.03356v5).
- A. J. Gutknecht, M. Wibral and A. Makkeh (2021). Bits and pieces: understanding information
  decomposition from part-whole relationships and formal logic. *Proc. R. Soc. A* 477(2251),
  20210110. [DOI 10.1098/rspa.2021.0110](https://doi.org/10.1098/rspa.2021.0110).
- J. Milzman (2024). Measuring the redundancy of information from a source failure perspective.
  [arXiv:2404.01470v1](https://arxiv.org/abs/2404.01470v1).
- L. M. Candanedo and V. Feldheim (2016). Accurate occupancy detection of an office room from
  light, temperature, humidity and CO$_2$ measurements using statistical learning models. *Energy and
  Buildings* 112, 28–39. Data: [UCI Occupancy Detection](https://doi.org/10.24432/C5X01N).
