# How an independent label changes shared information

Sepehr Mahmoudian, 27 November 2026. Cite the author, title, year and exact repository commit or release. [Printable report](../../../output/pdf/independent-label-shared-exclusions.pdf) · [Software citation](../../../CITATION.cff)

<!-- body -->
## Can a label change an allocation when it cannot improve a forecast?

Attach a new label to a source reading. Generate the label independently of both the reading and the target taken together. A forecaster who knows the distribution can ignore the label. Yet the signed shared information of Makkeh, Gutknecht and Wibral (MGW) can change when the label probabilities change. This report answers a quantitative question. How close does the shared component come to the information in the original reading? [Defining paper, §§II–III](https://arxiv.org/pdf/2002.03356v5)

Fix a distribution in which the reading and target are dependent. The shared component approaches that information **if and only if the largest label probability approaches zero**. For equally likely labels, the gap is bounded above and below by positive multiples of the reciprocal label count if a marginally possible target is impossible at some reading. If every target is possible at every reading, the reciprocal square of the label count gives the rate. A nested sequence can gain arbitrarily many labels while its gap stays above 0.20 nat, using natural logarithms. An earlier project example already showed that an independent fair bit can have positive signed shared information and zero predictive gain. [Earlier fixed-world comparison](https://github.com/sepahead/pid-rs/blob/6a9f087be84bc21a89ff51e7da8e626e6883d73e/audit/evidence/mgw-fixed-world-added-information-2026-09-09.md)

**Terms.** A categorical variable takes one of finitely many values. Its *support* consists of the values with positive probability. A *source* is an input and a *target* is the quantity of interest. Mutual information is the mean log increase in the probability of the observed target after learning the source. A partial information decomposition (PID) assigns this information to four contributions, called *atoms*, for two sources. The shared atom uses the event that at least one of the observed source values matches. A unique atom is the information in one source left after its shared part. Synergy is the part left when both sources are used. MGW atoms can have either sign. A *nat* is the unit obtained with the natural logarithm. [MGW event and inversion](https://arxiv.org/pdf/2002.03356v5)

**Symbols.** The source is $R$, the added label is $C$ and the target is $T$. Lowercase letters denote their observed values. Write $p_r$ for the chance of reading $r$, $q_c$ for the chance of label $c$, $P_r$ for the target distribution given $r$, and $Q$ for the marginal target distribution. Write $I$ for the mutual information between $R$ and $T$, $\mathrm{Red}$ for signed mean shared information and $U_R$ for the unique signed mean assigned to $R$. Thus the gap is $U_R=I-\mathrm{Red}$. All means use the probabilities of the occupied observations.

<!-- page -->
## Which distribution does a matching event select?

Fix a nonempty finite distribution for the pair $(R,T)$. Omit zero-probability source, label and marginal target values. Write $\Pr$ for probability. Joint independence of the new label means $\Pr(r,c,t)=p_r q_c P_r(t)$ for every cell, including cells of probability zero. At the occupied observation $(r,c,t)$, let $E_{rc}$ contain every outcome whose reading equals $r$ **or** whose label equals $c$. Adding the two matching probabilities and subtracting the overlap gives
$$
\Pr(E_{rc})=p_r+(1-p_r)q_c,\qquad
\Pr(T=t,E_{rc})=p_r(1-q_c)P_r(t)+q_c Q(t).
$$

Define the mixture weight $d_{rc}=q_c/[p_r+(1-p_r)q_c]$. Given the matching event, the target has distribution $M_{rc}=(1-d_{rc})P_r+d_{rc}Q$. MGW's pointwise shared information is $\ln(M_{rc}(t)/Q(t))$. The actual reading alone supplies $\ln(P_r(t)/Q(t))$. Subtracting gives the local unique term $\ln(P_r(t)/M_{rc}(t))$. Both ratios are positive on the occupied cells. The local term can be negative.

For distributions $P,M$, write $D(P\Vert M)$ for the Kullback–Leibler divergence, the mean under $P$ of $\ln(P(t)/M(t))$, on the positive support of $P$. Here $M$ is positive there. On averaging the local term, the conditional distribution of $t$ given $(r,c)$ equals $P_r$. Therefore
$$
U_R=\sum_{r,c}p_rq_c\,D\!\left(P_r\middle\Vert(1-d_{rc})P_r+d_{rc}Q\right).
$$

This is Lee's skew divergence for each fixed $(r,c)$. In her 2001 Table 1, set the first argument to the target marginal $Q$, the second to the conditional $P_r$ and the skew parameter to $d_{rc}$. Lee had introduced the same orientation in 1999, §4. The mapping identifies where this classical quantity occurs in a signed atom. The label masses fix the skew and the averaging weights. [Kullback and Leibler, 1951](https://doi.org/10.1214/aoms/1177729694) · [Lee, 1999, §4](https://aclanthology.org/P99-1004.pdf) · [Lee, 2001, Table 1](https://proceedings.mlr.press/r3/lee01a/lee01a.pdf)

Conditioning on $(R,C)$ gives the same forecast as conditioning on $R$. The label alone has zero mutual information with $T$. Hence the other two signed means are $U_C=-\mathrm{Red}$ and $\mathrm{Syn}=\mathrm{Red}$. Convexity of the negative logarithm gives $0\leq D(P_r\Vert M_{rc})\leq d_{rc}D(P_r\Vert Q)$. The lower bound is strict when $P_r$ differs from $Q$, since $d_{rc}>0$. Thus $0\leq U_R\leq I$. A constant label has $d_{rc}=1$ and $U_R=I$.

<!-- page -->
## A finite bound from the occupied target cells

For each occupied $r$, let $A_r$ be the support of $P_r$. Let $a_r=1-Q(A_r)$ be the marginal target mass absent at that reading. For $t$ in $A_r$ put $b_{rt}=Q(t)/P_r(t)>0$. Define the two curvature bounds
$$
\ell_r=\frac12\sum_{t\in A_r}P_r(t)
\frac{(b_{rt}-1)^2}{\max(1,b_{rt})^2},
\qquad
u_r=\frac12\sum_{t\in A_r}P_r(t)
\frac{(b_{rt}-1)^2}{\min(1,b_{rt})^2}.
$$

For integer $k\geq 2$, write $s_k=\sum_c q_c^k$. Thus $s_2$ is the chance that two independent draws of the label coincide, and $s_3$ is the chance for three draws. Every admitted finite label distribution satisfies the following two-sided bound in nats.
$$
\left(\sum_r p_r a_r\right)s_2+
\left(\sum_r p_r\ell_r\right)s_3
\ \leq\ U_R\ \leq\
\left(\sum_r a_r\right)s_2+
\left(\sum_r \frac{u_r}{p_r}\right)s_3 .
$$

**Proof.** For a mixture weight $d$ from zero through one, put $h_r(d)=D(P_r\Vert(1-d)P_r+dQ)$. Summing only over $A_r$ gives
$$
h_r(d)=-\sum_{t\in A_r}P_r(t)\ln(1+d(b_{rt}-1)).
$$
The positive factor $1+d(b_{rt}-1)$ lies between $1$ and $b_{rt}$. The denominator in the second derivative is the square of this factor. We have $h_r(0)=0$ and $h'_r(0)=1-\sum_{t\in A_r}Q(t)=a_r$. Differentiating again gives
$$
h''_r(d)=\sum_{t\in A_r}P_r(t)
\frac{(b_{rt}-1)^2}{(1+d(b_{rt}-1))^2}.
$$
It follows that $2\ell_r\leq h''_r(d)\leq 2u_r$. Integrate twice from zero to $d$. The resulting bounds are $a_rd+\ell_rd^2\leq h_r(d)\leq a_rd+u_rd^2$. Since $p_r\leq p_r+(1-p_r)q_c\leq1$, the mixture weight lies between $q_c$ and $q_c/p_r$. Insert these two bounds in the nonnegative linear and quadratic terms, multiply by $p_rq_c$ and sum. This proves the displayed inequality at both endpoints as well as in the interior.

<!-- page -->
## Three support conditions and a test for convergence

Keep the source–target distribution fixed. Its finite alphabet and occupied probabilities fix all four coefficients in the preceding bound. Write $A=\sum_r p_r a_r$, $B=\sum_r p_r\ell_r$, $A'=\sum_r a_r$ and $B'=\sum_r u_r/p_r$.

* **A missing target value.** If some $a_r>0$, then $A>0$. Since $s_3\leq s_2$, the gap satisfies $A s_2\leq U_R\leq (A'+B')s_2$. A zero in a position whose target marginal is also zero does not qualify.
* **Every target remains possible at every reading, with dependence.** All $a_r$ vanish. Dependence means that $P_r(t)$ differs from $Q(t)$ in at least one occupied row and target cell. Its squared difference makes $B>0$. Thus $B s_3\leq U_R\leq B's_3$.
* **Independent reading and target.** Every occupied $P_r$ equals $Q$. Every divergence and all four signed means vanish for every choice of the independent label. This includes a constant reading or target.

For $m$ equally likely labels, $s_2=1/m$ and $s_3=1/m^2$. Consequently the first regime has positive upper and lower multiples of $1/m$, and the second has positive upper and lower multiples of $1/m^2$. The constants depend on the fixed source–target distribution. No single positive rate constant applies to all dependent distributions.

For arbitrary label weights, let $h=\max_c q_c$. Summing the powers gives $h^k\leq s_k\leq h^{k-1}$. In either dependent regime the lower bound on $U_R$ stays positive along any subsequence on which $h$ is bounded away from zero. If $h$ tends to zero, the upper bound tends to zero. Hence $\mathrm{Red}$ tends to $I$ exactly when the greatest occupied label probability tends to zero. The labels may come from different alphabets. Only the joint source–target distribution must remain fixed.

**A worked pair of binary tables.** In the fair-copy table the only occupied $(R,T)$ values are $(0,0)$ and $(1,1)$, of equal mass. At each reading $a_r=1/2$ and $Q(t)/P_r(t)=1/2$ on its one supported target. The resulting coefficient bounds are $(1/2)s_2+(1/8)s_3\leq U_R\leq s_2+2s_3$. In the noisy-copy table the two diagonal counts are nine each and the two off-diagonal counts are one each. Every reading has probabilities $9/10$ and $1/10$ for the two target outcomes. Here $a_r=0$ and the quadratic contribution is positive. Figure 1 shows the two actual gaps for one, two and four equally likely labels.

<!-- page -->
## A refinement that keeps half the mass at one label

For the fair-copy table, the matching-event calculation gives $U_R=\sum_c q_c\ln(1+q_c)$. For $m$ equally likely labels this is $\ln(1+1/m)$. It equals $\ln(3/2)$ at two labels. A truly nested split partitions one or more old labels into smaller ones and preserves each old total. Start with two half-mass labels. Keep the first intact and split the second into $2^j$ equal labels at stage $j=0,1,2,\ldots$. The label count grows, yet its maximum stays at one half. Direct substitution gives
$$
U_R(j)=\tfrac12\ln(3/2)+\tfrac12\ln(1+2^{-(j+1)}).
$$
The limiting gap is $\tfrac12\ln(3/2)\simeq0.202733$ nat. The shared mean tends to $\ln2-\tfrac12\ln(3/2)$, below the available $\ln2$ nats. Every design keeps the label independent of the reading and target together.

![Two exact-input comparisons of the mean unique term. The number and weights of label values determine each point.](figures/label-gap.svg)

<a href="https://raw.githubusercontent.com/sepahead/pid-rs/main/assets/figures/label-gap.png"><img src="../../../assets/zoom.svg" alt="Zoom in" width="100" height="28"></a>

**Figure 1.** The left panel compares a deterministic copy with a noisy copy on common support. The right panel keeps the deterministic copy and compares two label distributions with the same number of occupied labels. Only the fixed-half sequence is nested. The equally weighted labels are separate designs at the same sizes. For example, two half-mass labels cannot be partitioned into three labels of mass one third. All points use occupied integer tables. The dashed line marks the positive limit. [Figure and integer calculation](draw.py)

<!-- page -->
## How to use the result as a nuisance-label check

Suppose a test harness adds a random batch identifier to a categorical sensor reading. For a controlled empirical check, replicate the *whole occupied reading–target table* at each label in its prescribed proportions. The identifier is then independent of the full pair in the constructed table. Compare the four reported signed means with the event formula and finite bounds while altering the identifier frequencies. This can detect a signed-allocation program that silently sets every contribution involving an irrelevant input to zero.

For a prediction decision, use a direct comparator. The expected log loss of a forecast is the mean negative logarithm of its probability for the observed target. With the true conditional distribution as the forecast, adding the label changes this loss by zero, because it leaves the complete forecast given $R$ unchanged. Equivalently, the conditional mutual information $I(T;C\mid R)$ vanishes. The signed terms $U_C$ and $\mathrm{Syn}$ can be nonzero and cancel. A nonnegative two-source decomposition with the usual information sums, such as the Williams–Beer minimum-specific-information construction, gives zero for both under these premises. This result concerns MGW's four signed means. [Williams and Beer, original construction](https://arxiv.org/pdf/1004.2515v1)

**Why pairwise independence gives a wrong answer.** Take independent fair bits $R,T$. Set $C$ to their exclusive-or, which returns one exactly when the bits differ. Each pair of variables is independent. Knowing $R$ and $C$ together determines $T$. For any of the four occupied triples, three triples match the reading or the label, of which one has the queried target. The shared term is $\ln[(1/3)/(1/2)]=\ln(2/3)$. The reading alone provides zero information, so its unique mean is $\ln(3/2)>0$. The synergy is $\ln(4/3)$ and the true conditional gain is $\ln2$. Checking the full factorization prevents applying the zero-gap conclusion for independent $R,T$ to this example. [Existing two-source software example](https://github.com/sepahead/pid-rs/blob/6a9f087be84bc21a89ff51e7da8e626e6883d73e/crates/pid-core/src/sxpid.rs)

Randomly attaching labels to individual recorded rows need not give exact independence in the resulting finite table. Verifying separate marginal correlations also leaves the joint premise unchecked. An application to a physical sensor would need its own outcome, sampling design, dependence assumptions, uncertainty assessment and decision loss. No sensor or out-of-sample performance was measured in this study.

<!-- page -->
## Rust implementation and computational cost

The Rust function `discrete_sxpid2_averaged` computes empirical mean shared-exclusions atoms in nats. It belongs to the `categorical` module under `pid_core::stable` and requires no optional feature. It accepts three row-aligned matrices of categorical machine-word integer labels, one each for $R,C,T$ in this order. Here each has one column. A user with a table of integer counts can repeat each occupied row by its count. The present bounds also apply to population probabilities that no finite count table represents exactly. [Stable Rust implementation](https://github.com/sepahead/pid-rs/blob/6a9f087be84bc21a89ff51e7da8e626e6883d73e/crates/pid-core/src/sxpid.rs) · [Resource and numerical contracts](../../../RUST_IMPLEMENTATION_AND_COST.md)

With $N$ physical rows and $K$ occupied complete triples, Rust builds a histogram and computes three mutual informations. For each occupied triple it scans the histogram for the target and for source and target events of four rules. At fixed input widths the event work grows as $K^2$. Input storage grows with $N$ and the histogram with $K$. The averaged route omits the pointwise result array. Its budget-and-cancellation variant can refuse an expensive input or stop at a cancellation check. The library returns binary64, the 64-bit binary floating-point format. No Rust estimator timing or numerical-refinement proof is reported here. The calculation needs no training, fitting, resampling or continuous estimator.

**What the separate integer reader establishes.** It forms raw occupied counts, checks independence of the label from the whole pair, and computes union and overlap counts. It keeps exact rational coefficients and products of the occupied local ratios raised to their observed counts. For a product $G>0$ its empirical mean is $(\ln G)/N$. It separately sums rigorous intervals for each log ratio with its count and divides by $N$. For each ratio it reduces the argument of the logarithm to $z$ between one and two, then uses 36 odd-series terms in $x=(z-1)/(z+1)$. The omitted positive tail is at most $2x^{73}/[73(1-x^2)]$. Reciprocals give negative logs. Every returned endpoint is an integer multiple of $2^{-80}$ nat. The code also checks each occupied mixture against the direct union. [Runnable reference](check.py) · [Full arithmetic output](results.json)

The fixed field contains all 69 nonempty two-by-two tables totaling at most four observations, plus the noisy-copy table and a two-by-three table with counts $(4,0,1)$ and $(0,3,2)$. Each receives six label designs with relative weights $(1)$, $(1,1)$, $(1,3)$, $(3,2,1)$, $(1,1,1,1)$ and $(4,1,1,1,1)$. Among the resulting 426 cases there are 174 with missing support, six with common support and dependence, and 246 with independent reading and target. They contain one to 160 observations and one to 20 occupied triples. Five further persistent-half calculations and the exclusive-or control have their own records. These are deterministic finite checks. The general argument is the proof on pages 2–4.

The known counterexample and earlier derivations preceded the numerical field. Model-assisted writing, separate implementations and source reading share the defining papers and project environment. This study reports a project derivation and synthetic checks. No human scientific review or historical-priority determination is claimed. [Sources, reproduction and scope](EVIDENCE.md) · [Software citation](../../../CITATION.cff)

**Citation.** Sepehr Mahmoudian, *How an independent label changes shared information*, 2026. Include the exact repository commit or release.
