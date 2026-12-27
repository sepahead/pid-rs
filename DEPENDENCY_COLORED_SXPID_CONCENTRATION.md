# Concentration for finite-alphabet SxPID under a dependency coloring

**Sepehr Mahmoudian** · 23 July 2026 · Window supplement added 18 November 2026 · Revised 22 November 2026

Cite this report as Mahmoudian, S. (2026), *Concentration for Finite-Alphabet Shared-Exclusions
PID under a Dependency Coloring*. Include the exact repository commit or release. The software
citation is in [CITATION.cff](CITATION.cff).

A **complete row** contains one label for each source and the target. Categorical shared-exclusions partial information decomposition (SxPID) uses the event that at least one source collection matches the row. A **node** is a nonempty family of nonempty source-index sets, with no member containing another. Node $\beta$ is below node $\alpha$ when every member of $\alpha$ contains a member of $\beta$. Subtract the contributions at all strictly lower nodes from a node's cumulative value to obtain its **atom**. Each information value uses the natural logarithm and is measured in nats. A **color** is a group of row indices fixed before evaluation. In the common-law theorem all rows have the same distribution and the complete rows in each group must be mutually independent. Between groups the rows may be dependent. The **empirical law** lists the observed cell proportions. A concentration bound limits the probability that this law differs from the population law by a specified amount. A continuity bound then controls each reported information value. [Makkeh, Gutknecht and Wibral](https://arxiv.org/abs/2002.03356v5), [Janson, proof of Theorem 2.1](https://doi.org/10.1002/rsa.20008).

For each nonempty group $a$, let $n_a$ count its rows in a prefix of length $n$. The factor $(\sum_a\sqrt{n_a})^2$ uses every group size. It is the denominator in the one-sided bound for the centered count of a fixed event. Section 2 computes the factor for eight overlapping windows.

The [window supplement](#supplement-counting-overlapping-three-bit-windows) gives an exact
counterexample. At distance 0.30, the probability of a deviation under an overlapping-window
design exceeds the independent-row bound even though every window has the same eight-cell distribution.

Status: project-defined validation and proof composition. It is not a claim of scientific novelty.

Primary scope: the categorical shared-exclusions PID of Makkeh, Gutknecht, and Wibral in
`pid-rs`.

Terminology: there is no PID measure called “colored PID.” The shared-exclusions functional is
paper-defined by Makkeh, Gutknecht, and Wibral. Coloring is older dependence/concentration
machinery used here to partition observations into classes with a declared mutual-independence
property. “Under a dependency coloring” therefore modifies the sampling theorem, not PID, and the
composition in this document is project-defined.

LaTeX/typeset paper source:
[`audit/formal/latex/dependency-colored-sxpid-concentration.tex`](audit/formal/latex/dependency-colored-sxpid-concentration.tex).

Rendered paper:
[`output/pdf/dependency-colored-sxpid-concentration.pdf`](output/pdf/dependency-colored-sxpid-concentration.pdf).

Lean modules:
[`audit/formal/lean/PidFiniteConvergence/Dependence.lean`](audit/formal/lean/PidFiniteConvergence/Dependence.lean)
and
[`audit/formal/lean/PidFiniteConvergence/LocalContinuity.lean`](audit/formal/lean/PidFiniteConvergence/LocalContinuity.lean).

Executable challenge suite:
[`scripts/generate-dependency-colored-sxpid-oracle.py`](scripts/generate-dependency-colored-sxpid-oracle.py).

Bounded Rust implementation comparison:
[`crates/pid-core/tests/dependency_colored_sxpid_oracle.rs`](crates/pid-core/tests/dependency_colored_sxpid_oracle.rs).

PDF checker:
[`scripts/check-dependency-colored-sxpid-pdf.sh`](scripts/check-dependency-colored-sxpid-pdf.sh).

## Result map

| Object | Origin | Code in `pid-rs` | Result here |
|---|---|---|---|
| Categorical shared-exclusions PID | Paper-defined by Makkeh, Gutknecht, and Wibral; the lattice has a formal-logic basis from Gutknecht, Wibral, and Makkeh | `stable::categorical::{discrete_sxpid2, discrete_sxpid3, discrete_sxpid_n}` and averaged forms; two to four sources | A finite-sample law bound under a declared dependency coloring and an almost-sure exact-real plug-in consistency implication when the displayed envelope vanishes |
| Hoeffding bounded-variable inequality | Paper-defined classical result | No estimator implementation; used in the proof | One color-class moment bound |
| Dependency-color concentration | Paper-derived from Janson's exact fractional-cover argument, with later Hölder formulations giving a second route | No public statistical API in this increment | A partition specialization of Janson's cover-specific $T^2$, followed by the finite-alphabet subset reduction of Weissman et al.; the transfer to SxPID is a project composition |
| Empirical-law $L^1$ deviation | Published independent and identically distributed (i.i.d.) background includes Weissman et al. | No public statistical API in this increment | A one-sided subset union bound under the stated color contract |
| SxPID local continuity modulus | Project-defined validation of a paper-defined functional | Lean proves deterministic algebraic subclaims; a high-precision oracle and a bounded Rust comparison test cover committed laws; no certified binary64 interval API | A one-$\Lambda$ cumulative theorem, general-source Möbius-row bounds, and complete two-source bounds. The exact ordinary-diamond diameter and an algebraically sharp closed-coordinate conditioned-diamond bound reduce the synergy modulus to $\Lambda-\eta$; valid full-support SxPID paths have bounded near-attainment evidence, not an exact path-attainment theorem. Endpoint constructions and one bounded law fixture give only local evidence for other coefficients; no result proves global sharpness of the complete atom or averaged bounds |
| Nonidentical-law drift envelope | Paper-derived row-specific centering under the same cover argument; project-defined reference-law/SxPID composition | Formal and executable evidence only | Concentration about the average row law plus an explicit bias term to a reference law |

The machine-readable authority is `method-catalog.json`. `METHODS.md` is its complete human
rendering. “Project-defined” means that this repository states the proof or evidence contract. It
does not mean that the mathematical ingredients are new to science.

## Why a coloring appears, and what it is for

Categorical SxPID is evaluated from a complete empirical joint law. In many real workflows, rows
are not independent because adjacent rows reuse measurements: a width-three rolling feature, for
example, shares two innovations with its neighbor. An i.i.d. concentration theorem cannot simply
be applied to those rows. A **predeclared independence coloring** is one auditable way to recover a
valid bound when the data construction really has the required independence structure.

The logical chain is:

$$
\boxed{\kappa\text{ fixed before evaluation outcomes}}
\longrightarrow
\boxed{n_{a,n}=|\{i\le n:\kappa(i)=a\}|}
\longrightarrow
\boxed{V_n=\left(\sum_a\sqrt{n_{a,n}}\right)^2}
\longrightarrow
\boxed{D_n\text{ controls }\|\widehat P_n-P\|_1}
\longrightarrow
\boxed{\mathcal M(D_n,p_{\min})\text{ controls SxPID}}.
$$

The arrows have different meanings. The first two are design bookkeeping. The third is a
probability theorem. The fourth is a deterministic continuity implication that additionally needs a
justified positive population-cell floor and a strict common-support margin. A color label never
enters the SxPID definition, and `pid-rs` exposes no public color-map estimator in this increment.

![Width-three rolling rows assigned to three predeclared independence classes, followed by the
class-load, Janson-factor, empirical-law-radius, and deterministic SxPID-modulus
chain.](audit/formal/latex/figures/dependency-colored-sxpid/width-three-color-chain.svg)

<a href="https://raw.githubusercontent.com/sepahead/pid-rs/main/assets/figures/width-three-color-chain.png"><img src="assets/zoom.svg" alt="Zoom in" width="100" height="28"></a>

*Figure 1. A width-three construction and the five logically distinct obligations in the proof.*
The letters A, B, and C and their long-dash, dotted, and compound-dash outlines carry the class
encoding; color is supplementary. Same-class innovation blocks are disjoint, whereas blocks in
different classes may overlap. The right panel keeps design bookkeeping, the probability theorem,
and the deterministic SxPID transfer visibly separate.

The quantity called $V_n$ below is **not new mathematics from pid-rs**. It is exactly Janson's
cover-specific $T^2$ from the proof of his Theorem 2.1, Equations (3.1)--(3.3), specialized to a
partition. For one fixed set of cells, each row indicator is in $[0,1]$. A row belongs to exactly one group. Its group's cover weight is $w_a=1$ and its unit range contributes one to the group's squared-range sum $c_a=n_{a,n}$, so that
$T^2=(\sum_a\sqrt{c_a})^2=V_n$. Janson's
Remark 3.3 explicitly retains this cover-specific quantity before the coarser fractional-chromatic
bound. What is project-specific here is the finite-alphabet/SxPID composition, its explicit
contract, and the accompanying evidence boundary.

Finite-poset Möbius inversion used later to pass from cumulative SxPID coordinates to atoms is
also classical incidence-algebra machinery; see Rota (1964). The SxPID event formulas and lattice
interpretation remain those of the cited PID papers.

## 1. Setup and assumptions

### Definition DC-D1 — complete rows, one common row law, and a predeclared coloring

Fix $n\ge1$. Let $Z_1,\ldots,Z_n$ take values in one finite alphabet $\mathcal Z$ of size
$K\ge1$. For SxPID, one row is the **complete** joint symbol

$$
Z_i=(S_{1i},\ldots,S_{mi},T_i).
$$

Dependence between the source and target coordinates in one row is unrestricted. That dependence
is the PID signal.

The common-row-law premise is the row-indexed statement

$$
\mathop{\rm Law}(Z_i)=P\qquad\text{for every }i\in[n].
$$

This says that the rows are **identically distributed**. It does not say they are mutually
independent. Independence is a separate, class-local premise.

Let $\mathcal C$ be a finite or countable set of labels. A coloring is a map

$$
\kappa:[n]\longrightarrow\mathcal C.
$$

It must be declared before the evaluation-row values are observed. For each occupied label $a$,
define its class and load

$$
C_{a,n}=\{i\in[n]:\kappa(i)=a\},
\qquad
n_{a,n}=|C_{a,n}|>0.
$$

The **DC-D1 independence-coloring contract** is:

1. For every occupied $a$, the complete random rows $(Z_i)_{i\in C_{a,n}}$ are jointly mutually
   independent.
2. Dependence between different classes may be arbitrary.
3. The map $\kappa$ is fixed without using evaluation outcomes.

Two independent fair bits $U,V$ give a direct test. For rows $U,V$, the chance that both are zero is $1/4$. For rows $U,U$ it is $1/2$, although each marginal is still fair. Three rows $U,V,U\oplus V$, where $\oplus$ denotes addition modulo two, give a different failure. Each pair is uniform on the four possible pairs, but all three are zero with probability $1/4$ instead of $1/8$. Pairwise independence inside a color is not sufficient. A covariance cutoff is not sufficient.
An unspecified mixing label does not establish the color contract.

There is one precise conditional extension. If $\mathcal G$ describes an independent training or
design artifact, then $\kappa$ may be $\mathcal G$-measurable: after conditioning on $\mathcal G$,
it must be deterministic, every row must have the stated common conditional law, and each class
must satisfy mutual independence of the complete conditional rows. A coloring selected from the
evaluation outcomes does not satisfy this premise merely because it becomes fixed after selection.

### Definition DC-D2 — cumulative-prefix empirical law and class-load factor

For $n\ge1$, define the empirical law of the first $n$ rows by

$$
\widehat P_n(z)=\frac1n\sum_{i=1}^{n}\mathbf 1\{Z_i=z\},
$$

This is a probability law because its masses are nonnegative and

$$
\sum_{z\in\mathcal Z}\widehat P_n(z)
=\frac1n\sum_{i=1}^n\sum_{z\in\mathcal Z}\mathbf 1\{Z_i=z\}=1.
$$

It is cumulative: prefix $n+1$ contains all rows from prefix $n$. It is not the empirical law of a
sliding window. Define the Janson partition specialization and its normalized factor by

$$
V_n=\left(\sum_{a:C_{a,n}\ne\varnothing}\sqrt{n_{a,n}}\right)^2,
\qquad
d_{\mathrm{eff},n}=\frac{V_n}{n}.
$$

If $r_n$ labels are occupied, expansion of the square and Cauchy–Schwarz give

$$
n\le V_n\le r_n n,
\qquad
1\le d_{\mathrm{eff},n}\le r_n.
$$

The upper bound is an equality for equal class loads. Do not describe $d_{\mathrm{eff},n}$ as an
estimated effective sample size. It is a deterministic concentration factor computed from a
declared design. Lean checks these two algebraic inequalities; it does not check that a proposed
$\kappa$ satisfies the probabilistic independence contract.

## 2. Finite-sample empirical-law theorem

### Theorem DC-1 — dependency-colored empirical-law bound

Assume $K\ge2$, $n\ge1$, the common-row-law premise $\mathop{\rm Law}(Z_i)=P$, and the DC-D1
contract. For every $\varepsilon>0$,

$$
\Pr\!\left(\|\widehat P_n-P\|_1\ge\varepsilon\right)
\le
\min\!\left\{
1,
(2^K-2)\exp\!\left(-\frac{n^2\varepsilon^2}{2V_n}\right)
\right\}.
\tag{1}
$$

If at most $d\ge1$ labels are occupied, then $V_n\le dn$, so

$$
\Pr\!\left(\|\widehat P_n-P\|_1\ge\varepsilon\right)
\le
\min\!\left\{
1,
(2^K-2)\exp\!\left(-\frac{n\varepsilon^2}{2d}\right)
\right\}.
\tag{2}
$$

For $K=1$, the distance is zero and Equations (1) and (2) reduce to the true but empty statement
$0\le0$ for every $\varepsilon>0$. The time-uniform radius below contains
$\log(2^K-2)$, so that section requires $K\ge2$.

The subset factor is exponential in $K$. The resulting bound can be vacuous on a large alphabet.
This theorem makes no sharpness or sample-complexity claim.

If the support size $s=\lvert\mathrm{supp}(P)\rvert\ge2$ is known before the data are
inspected, $2^s-2$ can replace
$2^K-2$. This replacement is valid because common-row-law samples stay in
$\mathrm{supp}(P)$ almost surely. An observed support size is not a known population support
size. When $s=1$, the law distance is zero and the result is vacuous.

### Proof, with every probabilistic step exposed

Theorem DC-1 uses only the finite row law and the group independence assumption. It applies without any PID functional. The later transfer to the categorical shared-exclusions atoms of Makkeh, Gutknecht and Wibral also requires the common-support and positive cell-floor premises.

This is a paper-derived specialization and composition, not a new concentration method. Janson's
proof of Theorem 2.1, Equations (3.1)--(3.3), already yields the same cover-specific exponent after
specializing his exact fractional cover to this partition. The calculation below presents the
equivalent generalized-Hölder route directly. Pelekis, Ramon, and Wang give a later graph-color
Hölder formulation. The final total-variation identity and subset union follow Weissman et al.,
Equations (14)--(16).

**Step 1: reduce one event to a centered sum.** Fix one nonempty proper subset $A$ of the alphabet.
Define

$$
Y_i=\mathbf 1\{Z_i\in A\}-P(A),
\qquad
S_a=\sum_{i\in C_{a,n}}Y_i.
$$

Then $\sum_aS_a=n(\widehat P_n(A)-P(A))$. Let

$$
R=\sum_a\sqrt{n_{a,n}},
\qquad
p_a=\frac{R}{\sqrt{n_{a,n}}}.
$$

Then $\sum_ap_a^{-1}=1$. Each $p_a\ge1$ because $R\ge\sqrt{n_{a,n}}$, so these are valid Hölder
exponents.

**Step 2: use Hölder only across classes.** Dependence across classes prevents factorization, but
generalized Hölder requires no cross-class independence and gives, for $\lambda>0$,

$$
\mathbb E\exp\!\left(\lambda\sum_aS_a\right)
\le
\prod_a\left(\mathbb E e^{p_a\lambda S_a}\right)^{1/p_a}.
$$

**Step 3: factorize only within a class, then apply Hoeffding.** The random variables
$Y_i\in[-P(A),1-P(A)]$ have mean zero and range length one. Mutual independence inside class $a$
gives the exact MGF factorization

$$
\mathbb E e^{p_a\lambda S_a}
=\prod_{i\in C_{a,n}}\mathbb E e^{p_a\lambda Y_i}.
$$

Hoeffding's lemma bounds each factor by $\exp(p_a^2\lambda^2/8)$, hence

$$
\mathbb E e^{p_a\lambda S_a}
\le
\exp\!\left(\frac{n_{a,n}p_a^2\lambda^2}{8}\right).
$$

Raising this bound to $1/p_a$, multiplying over classes, and using
$n_{a,n}p_a=R\sqrt{n_{a,n}}$ gives

$$
\mathbb E\exp\!\left(\lambda\sum_aS_a\right)
\le
\exp\!\left(\frac{\lambda^2V_n}{8}\right).
$$

**Step 4: optimize the exponential Markov bound.** For $t>0$ and every $\lambda>0$,

$$
\Pr\!\left(\sum_aS_a\ge nt\right)
\le
\exp\!\left(-\lambda nt+\frac{\lambda^2V_n}{8}\right).
$$

The derivative of the exponent is $-nt+\lambda V_n/4$, so its minimum is attained at
$\lambda=4nt/V_n$. Substitution gives

$$
\Pr\!\left(\widehat P_n(A)-P(A)\ge t\right)
\le
\exp\!\left(-\frac{2n^2t^2}{V_n}\right).
$$

**Step 5: recover $L^1$ error and count the union factor.** Put
$\Delta(z)=Q(z)-P(z)$. Because $P$ and $Q$ both have mass one,
$\sum_z\Delta(z)=0$. Let $A_+=\{z:\Delta(z)>0\}$. The zero-sum identity gives

$$
\sum_{z\in A_+}\Delta(z)
=-\sum_{z\notin A_+}\Delta(z),
$$

and therefore

$$
\|Q-P\|_1
=\sum_{z\in A_+}\Delta(z)-\sum_{z\notin A_+}\Delta(z)
=2\sum_{z\in A_+}\Delta(z).
$$

For every subset $A$, $\Delta(A)\le\sum_{z\in A_+}\Delta(z)$, with equality at $A=A_+$. Hence

$$
\frac12\|Q-P\|_1=\max_A\{Q(A)-P(A)\}.
$$

Apply this identity with $Q=\widehat P_n$. If
$\|\widehat P_n-P\|_1\ge\varepsilon>0$, the maximizing set $A_+$ is nonempty and proper and
$\widehat P_n(A_+)-P(A_+)\ge\varepsilon/2$. Set $t=\varepsilon/2$ in the one-subset bound and take
a union bound over the $2^K-2$ nonempty proper subsets. This proves Equation (1). Complements already
encode the opposite sign. There is no additional factor of two.

**Step 6: explain the load choice.** Let $q_a>0$ satisfy $\sum_aq_a^{-1}=1$. These conditions force every $q_a\ge1$, so they define
valid Hölder exponents. Then

$$
\left(\sum_a\sqrt{n_{a,n}}\right)^2
\le
\left(\sum_an_{a,n}q_a\right)\left(\sum_aq_a^{-1}\right)
=\sum_an_{a,n}q_a.
$$

Equality holds for $q_a=R/\sqrt{n_{a,n}}$. Thus these exponents recover Janson's cover-specific
$T^2=V_n$ and minimize this Hölder–Hoeffding proxy for the declared partition. This is not a claim
that $V_n$ is the best possible constant for every admissible joint law.

### Four designs that make the role of $\kappa$ concrete

1. **I.i.d. rows, one class.** Take $\kappa(i)=0$. Mutual independence holds, $n_{0,n}=n$, and
   $V_n=n$. Equation (1) reduces to the usual Hoeffding-scale exponent. The common row law alone
   would not justify this coloring; mutual independence does.
2. **Width-three overlapping windows.** Take ten independent fair bits $E_1,\ldots,E_{10}$. The eight complete rows are $Z_i=(E_i,E_{i+1},E_{i+2})$, $1\le i\le8$. Every binary triple has probability $1/8$. The groups $\{1,4,7\}$, $\{2,5,8\}$, $\{3,6\}$ partition the rows. Within each group the rows use disjoint bits, so they are mutually independent. Across groups, the first two rows are both $000$ precisely when four bits vanish, with probability $1/16$. Independence would give $1/64$. The squared-range sums are $3,3,2$ for the indicators of $000$. Thus $V_8=(2\sqrt3+\sqrt2)^2=14+4\sqrt6<24=3n$, since $6<(5/2)^2$. For a check at a fixed threshold, let $N$ count the $000$ rows. Its mean is $8/8=1$. Janson's one-sided bound gives $\Pr(N\ge3)\le\exp(-8/V_8)$. For an exact check, list the integers from $0$ to $1023$ as ten-bit strings with leading zeros. Count overlapping occurrences of $000$ in each. Exactly $133$ strings contain at least three, so the probability is $133/1024$. For general $n$ the three-group partition gives $V_n\le3n$. The [supplement](#supplement-counting-overlapping-three-bit-windows) gives a separate calculation for 300 windows.

3. **Copied classes: why the color factor cannot generally be removed.** Let
   $X_1,\ldots,X_m$ be independent fair bits. Make $d$ classes, and put one copy of every $X_j$ in
   each class. Each class contains $m$ mutually independent rows, but the classes are exact copies.
   Thus $n=md$, $V_n=(d\sqrt m)^2=dn$, and $n^2/V_n=m$: the exponent correctly sees only the
   $m$ distinct random values. Replacing $V_n$ by $n$ would falsely claim an $md$-sample rate.
4. **Singleton coloring: a negative example.** Take $\kappa(i)=i$. Then every class premise is
   vacuous, $V_n=n^2$, and the displayed radius need not shrink. If all rows equal one common fair
   bit, this coloring is valid but the empirical law does not converge to the fair marginal law.
   Conversely, i.i.d. rows with this needlessly fine coloring still converge by the strong law.
   Therefore the envelope condition is sufficient, not necessary, and a poor coloring can discard
   real independence.

## 3. Time-uniform envelope

### Definition DC-D3 — one nested infinite sequence and its prefix loads

Assume $K\ge2$. For one infinite row sequence, fix a single map
$\kappa:\mathbb N_{\ge1}\to\mathcal C$ before evaluation outcomes. Prefix $n$ is always the first
$n$ rows of this same nested sequence. Define

$$
C_{a,n}=\{i\le n:\kappa(i)=a\},
\qquad
n_{a,n}=|C_{a,n}|,
\qquad
V_n=\left(\sum_{a:n_{a,n}>0}\sqrt{n_{a,n}}\right)^2.
$$

Only finitely many labels can be occupied in a finite prefix. The entire infinite collection in
each label must be mutually independent, which implies the DC-D1 premise in every prefix. This is
not a sequence of maps refitted at each $n$, nor is it a sliding window. A uniform bound of at most
$d\ge1$ occupied labels is needed only for the coarser radius in Equation (5).

For $0<\alpha<1$, set

$$
C_K=2^K-2,
\qquad
\alpha_n=\frac{\alpha}{n(n+1)}.
$$

The allocation telescopes:

$$
\sum_{n=1}^{N}\alpha_n
=\alpha\left(1-\frac1{N+1}\right)
\le\alpha.
$$

Lean proves the unit-scale finite identity exactly. Multiplication by the fixed scalar
$\alpha$ gives the displayed allocation. Define

$$
R_n=
\sqrt{
\frac{2V_n}{n^2}
\log\!\left(\frac{C_Kn(n+1)}{\alpha}\right)
},
\qquad
D_n=\min\{2,R_n\}.
\tag{3}
$$

### Theorem DC-2 — Anytime law envelope for cumulative prefixes

Under DC-D3 and $\mathop{\rm Law}(Z_i)=P$ for every $i$,

$$
\Pr\!\left(
\forall n\ge1:\
\|\widehat P_n-P\|_1\le D_n
\right)\ge1-\alpha.
\tag{4}
$$

For each $n$, direct substitution of (3) into DC-1 gives

$$
C_K\exp\!\left(-\frac{n^2R_n^2}{2V_n}\right)
=\frac{\alpha}{n(n+1)}
=\alpha_n.
$$

If $R_n\le2$, then

$$
\{\|\widehat P_n-P\|_1>D_n\}
\subseteq
\{\|\widehat P_n-P\|_1\ge R_n\},
$$

whose probability is at most $\alpha_n$. If $R_n>2$, then
$D_n=2$ and the strict failure event is empty because two probability laws have $L^1$ distance at
most two. Thus

$$
\Pr\!\left(\exists n\ge1:\|\widehat P_n-P\|_1>D_n\right)
\le\sum_{n\ge1}\alpha_n\le\alpha.
$$

Taking the complement proves the simultaneous non-strict inequality in (4). This explicit use of
a strict failure event avoids silently changing DC-1's non-strict tail event at an endpoint.

The clip at two is exact because the $L^1$ distance between probability laws cannot exceed two.
For at most $d$ occupied colors, the coarser radius is

$$
D_n^{(d)}=
\min\!\left\{
2,
\sqrt{
\frac{2d}{n}
\log\!\left(\frac{C_Kn(n+1)}{\alpha}\right)
}
\right\}.
\tag{5}
$$

Under one uniform fixed bound $d$, the radius is $O(\sqrt{d\log(n)/n})$. For each positive
rational error threshold, the finite-sample tails are summable. Borel-Cantelli and a countable
intersection over those thresholds then give

$$
\|\widehat P_n-P\|_1\longrightarrow0
\quad\text{almost surely}.
$$

If the number of colors grows, the displayed envelope converges to zero under the sufficient
condition

$$
\frac{V_n\log n}{n^2}\longrightarrow0.
$$

This condition is not necessary for empirical-law convergence. For example, i.i.d. rows still
converge when a needlessly fine singleton coloring gives $V_n=n^2$. The condition is sufficient
for this declared-color envelope. One color per row also permits complete dependence across rows,
so the theorem cannot infer convergence from that coloring alone.

### Corollary DC-2a — fixed-width overlapping windows

Let $E_t$ be i.i.d. innovations, let $w\in\mathbb N$ with $w\ge1$ be fixed before evaluation, and let

$$
Z_t=f(E_t,\ldots,E_{t+w-1})
$$

for one fixed measurable finite-output map $f$. Color row $t$ by $t\bmod w$. Two rows in the same
color use disjoint innovation blocks. The complete rows in each color class are therefore mutually
independent. The finite-sample theorem applies with Janson's exact class-load factor and with at most
$d=w$ colors.

Writing $n=qw+s$ with $q\ge0$ and $0\le s<w$, exactly $s$ residue classes have load $q+1$ and
the remaining $w-s$ have load $q$ (zero loads are harmless). Therefore

$$
V_n=\left(s\sqrt{q+1}+(w-s)\sqrt q\right)^2\le wn.
$$

The exact formula exposes the start-up limitation: when $n<w$, $q=0$ and $V_n=n^2$, so this
envelope initially has no shrinking advantage. The coarse inequality becomes informative only as
the residue classes accumulate repeated, disjoint windows.

This corollary covers a fixed categorical overlapping-window construction from i.i.d. innovations.
It does not cover circular wraparound windows, a width selected from evaluation outcomes, a
rolling-start sequence of repeated claims, or innovations with unspecified time dependence.

### Corollary DC-2b — strong $\ell$-dependence

A separate route is available when its full sigma-field premise is known. Let
$\ell\in\mathbb N_0$. Call the ordered sequence **strongly $\ell$-dependent** when
$\sigma(Z_i:i\le t)$ is independent of $\sigma(Z_i:i\ge t+\ell+1)$ for every $t$.
Color index $t$ by $t\bmod(\ell+1)$. Consecutive indices in one color are separated by more than
$\ell$. Repeatedly separate the last row from the sigma-field generated by all preceding rows.
This ordered induction proves mutual independence of all complete rows in that color. Pairwise
lag independence alone does not prove this property. The common-row-law conclusion still requires
$\mathop{\rm Law}(Z_i)=P$ for every $i$. If row laws differ, use DC-3 and meet its additional
premises.

## 4. Nonidentical row laws and drift

### Theorem DC-3 — average-law concentration and explicit reference-law drift

Assume $K\ge2$. Now let row $i$ have law $P_i$. Keep the same within-color
mutual-independence contract. Define

$$
\overline P_n=\frac1n\sum_{i=1}^{n}P_i.
$$

Center each subset indicator by $P_i(A)$. The same proof gives

$$
\Pr\!\left(\|\widehat P_n-\overline P_n\|_1\ge\varepsilon\right)
\le
\min\!\left\{
1,
C_K\exp\!\left(-\frac{n^2\varepsilon^2}{2V_n}\right)
\right\}.
\tag{6}
$$

Let $P_\star$ be an explicit reference law, and define

$$
b_n=\|\overline P_n-P_\star\|_1.
$$

The triangle inequality gives

$$
\Pr\!\left(
\|\widehat P_n-P_\star\|_1\ge b_n+\varepsilon
\right)
\le
\min\!\left\{
1,
C_K\exp\!\left(-\frac{n^2\varepsilon^2}{2V_n}\right)
\right\}.
\tag{7}
$$

If $\lVert P_i-P_\star\rVert_1\le\beta_i$, then

$$
b_n\le\frac1n\sum_{i=1}^{n}\beta_i.
$$

Under one fixed infinite row-law sequence and coloring with the same premises, the all-prefix
reference-law envelope is

$$
\Pr\!\left(
\forall n\ge1:\
\|\widehat P_n-P_\star\|_1\le\min\{2,b_n+D_n\}
\right)\ge1-\alpha.
\tag{8}
$$

The bias term is necessary. Concentration about $\overline P_n$ does not identify a fixed
scientific estimand. A workflow must justify $b_n$; it must not infer it from the concentration
result.

## 5. Strengthened common-support local SxPID continuity

### 5.1 Claim packet and premises

This section records claim `SXPID-TV-001`, revision 2. Revision 2 records the revision-1 constants
as superseded baselines and retains the generic range extremizer for audit. It uses additional
shared-exclusions structure for the current bounds.

| Field | Content |
|---|---|
| Claim | Common-support local continuity of finite-discrete pointwise and averaged SxPID atoms |
| Objects | Two laws on one fixed complete finite source-target alphabet and the complete redundancy lattice |
| Assumptions | Support inclusion, the strict $L^1$ margin in (9), a population cell floor, and exact-real arithmetic; the first two conditions imply equal support |
| Conclusion | General-source and sharper complete two-source moduli stated below |
| Evidence | Prose proof, machine-checked deterministic subclaims, high-precision oracle, and bounded Rust comparison |
| Not established | A binary64 theorem, estimator calibration, continuous PID validity, or full formal refinement |

Let $p$ and $q$ be laws on the complete joint alphabet. Define

$$
\delta=\|q-p\|_1,
\qquad
\eta=\frac{\delta}{2},
\qquad
p_{\min}=\min_{z\in\mathrm{supp}(p)}p(z),
\qquad
L=\log(1/p_{\min}).
$$

Assume

$$
\mathrm{supp}(q)\subseteq\mathrm{supp}(p),
\qquad
0\le\delta<2p_{\min}.
\tag{9}
$$

The total-variation convention in this section is

$$
\eta=\frac12\|q-p\|_1
=\sup_E|q(E)-p(E)|.
$$

Condition (9) implies equal support. A singleton supported cell has
$q(z)\ge p_{\min}-\eta>0$. Put

$$
p_s=(1-s)p+sq,
\qquad
\mu_s=p_{\min}-s\eta,
\qquad
0\le s\le1.
$$

Every supported cell of $p_s$ has mass at least $\mu_s>0$. All logarithms below are natural, so all
information values are in nats.

### 5.2 Path-oscillation lemma

Let $\Delta=q-p$. For any finite real function $g$ on the common support,

$$
\left|\sum_z\Delta(z)g(z)\right|
\le
\eta\left(\max_z g(z)-\min_z g(z)\right).
$$

The proof subtracts the midpoint of the range and uses $\sum_z\Delta(z)=0$. Empty event regions
carry no signed mass and do not enter the maximum or minimum. Therefore, if a differentiable
functional $F$ has

$$
\mathrm{osc}\,\nabla F(p_s)\le\frac1{\mu_s},
$$

then

$$
|F(q)-F(p)|
\le
\int_0^1\frac{\eta}{p_{\min}-s\eta}\,ds
=
\log\frac{p_{\min}}{p_{\min}-\eta}
=:\Lambda(\delta,p_{\min}).
\tag{10}
$$

This is an exact path integral. The strict inequality in (9) keeps every denominator positive.

### 5.3 One-$\Lambda$ cumulative theorem

Fix a supported realization $z=(s_1,\ldots,s_m,t)$ and a nonempty antichain $\alpha$ of nonempty
source subsets. For a source subset $a$, the event $\{S_a=s_a\}$ fixes its listed source
coordinates. Define

$$
A_\alpha(s)
=
\bigcup_{a\in\alpha}\{S_a=s_a\},
\qquad
B_\alpha(s,t)
=
A_\alpha(s)\cap\{T=t\},
\qquad
C(t)=\{T=t\}.
$$

By definition, $B_\alpha=A_\alpha\cap C$, and the keyed realization belongs to $B_\alpha$. For a
law $Q$, define

$$
c_\alpha^+(z;Q)=-\log Q(A_\alpha),
$$

$$
c_\alpha^-(z;Q)
=
\log\frac{Q(C)}{Q(B_\alpha)},
\qquad
c_\alpha^{\mathrm{sx}}(z;Q)
=
\log\frac{Q(B_\alpha)}{Q(A_\alpha)Q(C)}.
$$

The following table gives each cell-gradient value. Here $A=A_\alpha$ and $B=B_\alpha$.

| Region | $\nabla c^+$ | $\nabla c^-$ | $\nabla c^{\mathrm{sx}}$ |
|---|---:|---:|---:|
| $B$ | $-1/Q(A)$ | $1/Q(C)-1/Q(B)$ | $1/Q(B)-1/Q(A)-1/Q(C)$ |
| $A\setminus C$ | $-1/Q(A)$ | $0$ | $-1/Q(A)$ |
| $C\setminus A$ | $0$ | $1/Q(C)$ | $-1/Q(C)$ |
| outside $A\cup C$ | $0$ | $0$ | $0$ |

The first oscillation is at most $1/Q(A)$. The second is at most $1/Q(B)$. For the net column,
every pairwise gradient difference is at most $1/Q(B)$. For example, the difference between the $B$ and
$A\setminus C$ values is $1/Q(B)-1/Q(C)$, and the difference between the $B$ and
$C\setminus A$ values is $1/Q(B)-1/Q(A)$. The remaining differences use
$Q(B)\le Q(A),Q(C)$. Since $p_s(B)\ge\mu_s$, Equation (10) gives

$$
|c_\alpha^u(z;q)-c_\alpha^u(z;p)|
\le\Lambda
\quad
\text{for }u\in\{+,-,\mathrm{sx}\}.
\tag{11}
$$

The direct net calculation is important. Adding separate informative and misinformative bounds
would give a valid but nonoptimal factor of two.

### 5.4 General-source atom and average bounds

Let $M$ be the fixed Möbius matrix of the complete redundancy lattice, and define

$$
\pi_\alpha^u(z;Q)
=
\sum_\beta M_{\alpha\beta}c_\beta^u(z;Q),
\qquad
r_\alpha=\sum_\beta|M_{\alpha\beta}|.
$$

Equation (11) and the triangle inequality give the general-source pointwise result

$$
|\pi_\alpha^u(z;q)-\pi_\alpha^u(z;p)|
\le r_\alpha\Lambda
\quad
\text{for }u\in\{+,-,\mathrm{sx}\}.
\tag{12}
$$

Makkeh, Gutknecht, and Wibral (2021), Theorem IV.3 and Appendix A, prove that the informative and
misinformative pointwise atoms are separately nonnegative at every node of the complete finite
antichain lattice for any finite source count. The paper uses bits. Multiplication by the positive
factor $\log 2$ preserves the result in nats. A positive-probability keyed realization is enough;
full support of the complete table is not required for that published theorem.

At the top node, the component zeta sums are at most $L$. Component nonnegativity therefore gives

$$
0\le\pi_\alpha^+(z;p),\pi_\alpha^-(z;p)\le L,
\qquad
-L\le\pi_\alpha^{\mathrm{sx}}(z;p)\le L.
\tag{13}
$$

The net cumulative also has a sharper lower endpoint. Write

$$
a=p(A_\alpha),\qquad b=p(B_\alpha),\qquad c=p(C).
$$

Then $a,c\ge b\ge p_{\min}$ and $a+c-b=p(A_\alpha\cup C)\le1$. Hence

$$
ac\le\frac{(a+c)^2}{4}\le\frac{(1+b)^2}{4}.
$$

Define

$$
h=\log\frac{2}{1+p_{\min}},
\qquad
J=L-2h\ge0.
$$

Since $4b/(1+b)^2$ is nondecreasing on $[0,1]$,

$$
-J=-L+2h
\le c_\alpha^{\mathrm{sx}}(z;p)
\le L.
\tag{14}
$$

The cumulative range width is $L+J=2(L-h)$. A Möbius row therefore gives net-atom oscillation at
most $2r_\alpha(L-h)$. Equation (13) independently gives oscillation at most $2L$.

For the empirical-law average

$$
\overline\pi_\alpha^u(Q)
=
\sum_{z\in\mathrm{supp}(Q)}
Q(z)\pi_\alpha^u(z;Q),
$$

split the change into a pointwise-value term and a probability-weight term. The first is at most
$r_\alpha\Lambda$. Midpoint centering of the second gives the general-source bounds

$$
\left|
\overline\pi_\alpha^\pm(q)-\overline\pi_\alpha^\pm(p)
\right|
\le
\min\left\{
L,\,
r_\alpha\Lambda+\eta L
\right\},
\tag{15}
$$

$$
\left|
\overline\pi_\alpha^{\mathrm{sx}}(q)
-\overline\pi_\alpha^{\mathrm{sx}}(p)
\right|
\le
\min\left\{
2L,\,
r_\alpha\Lambda
+\delta\min\!\left[L,r_\alpha(L-h)\right]
\right\}.
\tag{16}
$$

The outer amplitude caps follow at the averaged level. The common support has at most
$1/p_{\min}$ cells. Each averaged component atom is nonnegative and is at most its top component
sum, which is a source entropy or conditional source entropy. Thus each averaged component is at
most $\log|\mathrm{supp}(p)|\le L$ under both laws. The net average is in $[-L,L]$.

For the unique bottom row, $r_\alpha=1$ and the inner net weight coefficient is $L-h$. Every
nonbottom Möbius row is a nonzero integer vector with zero sum. Thus it has at least one positive
and one negative entry, so $r_\alpha\ge2$. Because $L-2h\ge0$, the inner coefficient then
simplifies to $L$.

### 5.5 Complete two-source improvement

For two sources, the Möbius row norm is not needed in the pointwise term. Let
$E_i=\{S_i=s_i\}$, $U=E_1\cup E_2$, and $C=\{T=t\}$. Redundancy is a one-event log, nested-log
ratio, or intersection-PMI functional. For a unique atom, define

$$
N(a,b)=\log\frac{a+b}{a},
$$

where $a$ is the mass of $E_i$ and $b$ is the mass of $U\setminus E_i$. Its gradient values are

$$
D_a=\frac1{a+b}-\frac1a,
\qquad
D_b=\frac1{a+b},
$$

and their diameter is $1/a$. A component unique atom is one such nested-event term. For a path law
$Q=p_s$, put

$$
x_a=Q(E_i\cap C),
\quad
x_b=Q((U\setminus E_i)\cap C),
\quad
y_a=Q(E_i\cap C^{\mathsf c}),
\quad
y_b=Q((U\setminus E_i)\cap C^{\mathsf c}).
$$

A net unique atom is $N(x+y)-N(x)$, with componentwise addition. If
$F_i=D_i(x+y)$ and $X_i=F_i-D_i(x)$ for $i\in\{a,b\}$, the lifted gradient values are
$F_a,F_b,X_a,X_b$, and zero. The keyed cell gives $x_a\ge\mu_s$. Put

$$
A=\frac1{x_a},
\qquad
B=\frac1{x_a+x_b},
\qquad
E=\frac1{x_a+y_a},
\qquad
P=\frac1{x_a+x_b+y_a+y_b}.
$$

The five values are

$$
F_a=P-E,
\qquad
F_b=P,
\qquad
X_a=P-E-B+A,
\qquad
X_b=P-B,
\qquad
0.
$$

Their minimum is $\min\{F_a,X_b\}$, their maximum is $\max\{F_b,X_a\}$, and their exact
diameter is

$$
\max\left\{
E,\,
B,\,
A-B,\,
A-E
\right\}.
$$

The full-union reciprocal $P$ cancels from the exact expression. Each displayed term lies in
$[0,A]$, so the diameter is at most $1/x_a$. Equivalently, the $F$ pair has diameter
$1/(x_a+y_a)\le1/x_a$, and the same-index differences satisfy
$F_i-X_i=D_i(x)$. Also,

$$
X_a-X_b
=
\frac1{x_a}-\frac1{x_a+y_a}.
$$

The two crossed differences are
$F_a-X_b=-1/(x_a+y_a)+D_b(x)$ and
$F_b-X_a=1/(x_a+y_a)+D_a(x)$. Each is a difference of two values in
$[0,1/x_a]$. Every individual value has magnitude at most $1/x_a$. These cases prove that the
lifted gradient diameter is at most $1/x_a$.

Lean proves the candidate extrema, the exact closed form, pairwise domination, and attainment.
It also proves that no positive quantity can be subtracted uniformly from $1/x_a$ over the
nonnegative algebraic mass domain. Its boundary witness sets
$x_b=y_a=y_b=0$ and compares the full-event exclusive coordinate with the outside coordinate.
This zero-side-mass construction is an algebraic gradient witness. It is not by itself a supported
common-row-law perturbation or an SxPID-realizability result. The realizable two-cell atom
counterexamples below separately show that unique information can attain the unrefined
$\Lambda$ modulus.

The same representation gives the net-unique range. Let $a,b$ be the target-region masses and let
$a_{\mathrm f}\ge a$, $b_{\mathrm f}\ge b$ be their full-event masses. Then

$$
\exp(\pi_{\mathrm{unique}}^{\mathrm{sx}})
=
\frac{a(a_{\mathrm f}+b_{\mathrm f})}{a_{\mathrm f}(a+b)}
\ge
\frac{4a}{(1+a)^2}
\ge
\frac{4p_{\min}}{(1+p_{\min})^2}.
$$

Indeed, $b_{\mathrm f}\ge b$ and $a_{\mathrm f}+b_{\mathrm f}\le1$ imply

$$
\frac{a(a_{\mathrm f}+b_{\mathrm f})}{a_{\mathrm f}(a+b)}
\ge
\frac{a(a_{\mathrm f}+b)}{a_{\mathrm f}(a+b)}
\ge
\frac{a}{(1-b)(a+b)}.
$$

The last denominator is at most $(1+a)^2/4$ by the arithmetic-geometric mean inequality.
The function $4a/(1+a)^2$ is nondecreasing on $[0,1]$. The upper endpoint is $L$ because
$N(a_{\mathrm f},b_{\mathrm f})\le L$ and $N(a,b)\ge0$. Thus, under the $p$-law, a net unique atom
lies in $[-J,L]$.

For synergy, partition the source space into
$E_1\cap E_2$, $E_1\setminus E_2$, $E_2\setminus E_1$, and the outside region
$O=(E_1\cup E_2)^{\mathsf c}$. For any law, let $a,b,c,o$ be the masses of these four regions in
that order. Define

$$
\Phi(a,b,c)
=
\log\frac{(a+b)(a+c)}{a(a+b+c)}.
$$

Its gradient is

$$
D_a
=
\frac1{a+b}+\frac1{a+c}-\frac1a-\frac1{a+b+c},
$$

$$
D_b=\frac1{a+b}-\frac1{a+b+c},
\qquad
D_c=\frac1{a+c}-\frac1{a+b+c},
\qquad
D_o=0.
$$

Here $D_a\le0\le D_b,D_c$, and

$$
D_b-D_a=\frac1a-\frac1{a+c},
\qquad
D_c-D_a=\frac1a-\frac1{a+b}.
$$

This gives the exact diameter

$$
\mathrm{osc}\,D
=
\frac1a-\frac1{a+\max\{b,c\}}.
$$

To see this, first suppose $b\le c$. Then $D_b\ge D_c$, so $D_b$ is the largest coordinate and
$D_a$ is the smallest. Their difference is $1/a-1/(a+c)$. The case $c\le b$ is symmetric.
If the four regions come from a probability partition, then
$a+\max\{b,c\}\le a+b+c\le1$. Therefore,

$$
\mathrm{osc}\,D\le\frac1a-1.
$$

The informative synergy is $\Phi$ on the full source-event partition. The misinformative synergy
is $\Phi$ on the same partition restricted to $C$. Both partitions satisfy this probability-mass
condition.

For a path law $Q=p_s$, define the target-region coordinates

$$
(x_a,x_b,x_c,x_o)
=
\bigl(
Q(E_1\cap E_2\cap C),
Q((E_1\setminus E_2)\cap C),
Q((E_2\setminus E_1)\cap C),
Q(O\cap C)
\bigr),
$$

and define $(y_a,y_b,y_c,y_o)$ by replacing $C$ with $C^{\mathsf c}$. The net synergy is the
conditioned difference

$$
G_\Phi(x,y)=\Phi(x+y)-\Phi(x).
$$

The keyed cell gives $x_a\ge\mu_s$. Its eight gradient values use $i\in\{a,b,c,o\}$:

$$
F_i=D_i(x+y),
\qquad
X_i=F_i-D_i(x).
$$

The sign pattern reduces the 64 ordered comparisons to nine. The largest coordinate is one of
$F_b,F_c,X_a$, and the smallest coordinate is one of $F_a,X_b,X_c$. Indeed,
$F_a\le0\le F_b,F_c$, $X_a\ge F_a$, $X_b\le F_b$, and $X_c\le F_c$. The two outside
coordinates are zero.

Put

$$
\begin{aligned}
A&=\frac1{x_a},
&
B&=\frac1{x_a+x_b},
&
C&=\frac1{x_a+x_c},
&
D&=\frac1{x_a+x_b+x_c},
\\
E&=\frac1{x_a+y_a},
&
P&=\frac1{x_a+x_b+y_a+y_b},
&
Q&=\frac1{x_a+x_c+y_a+y_c},
&
R&=\frac1S,
\end{aligned}
$$

where

$$
S=x_a+x_b+x_c+y_a+y_b+y_c.
$$

The nine possible maximum-minus-minimum differences are

$$
\begin{array}{lll}
F_b-F_a=E-Q,
&
F_c-F_a=E-P,
&
X_a-F_a=A+D-B-C,
\\
F_b-X_b=B-D,
&
F_c-X_c=C-D,
&
X_a-X_b=A-C+Q-E,
\\
X_a-X_c=A-B+P-E,
&
F_b-X_c=P-Q+C-D,
&
F_c-X_b=Q-P+B-D.
\end{array}
$$

The reciprocal orders are

$$
R\le P,Q\le E\le A,
\qquad
P\le B,\quad Q\le C,\quad D\le B,C\le A,
$$

and the base diamond gives $B+C\le A+D$. These relations bound the first seven displayed
expressions by $A-R$. For the first crossed expression, if $P\le Q$, then
$P-Q+C-D\le C-D\le A-R$. If $Q<P$, use $P\le B$, $B+C\le A+D$, and $R\le Q$.
The second crossed expression is symmetric. Thus

$$
\max_{G,H\in\{F_a,F_b,F_c,F_o,X_a,X_b,X_c,X_o\}}
|G-H|
\le
\frac1{x_a}-\frac1S.
$$

The exact diameter for fixed masses is

$$
\max\{F_b,F_c,X_a\}-\min\{F_a,X_b,X_c\}.
$$

All nine maximum/minimum regimes can occur, so this expression does not reduce to one fixed
coordinate pair. The displayed universal bound is attained on the closed nonnegative algebraic
mass domain. This statement is about the eight gradient coordinates; it is not yet an attainment
statement for a support-preserving SxPID path.

#### Machine-checked diamond boundary

Lean proves the ordinary exact diameter with
`ordinary_diamond_gradient_exact_coordinate_diameter_le` and proves that an ordered pair attains
it with `ordinary_diamond_gradient_exact_coordinate_diameter_attained`.
For the conditioned diamond,
`conditioned_diamond_lifted_gradient_exact_coordinate_diameter_le` and
`conditioned_diamond_lifted_gradient_exact_coordinate_diameter_attained` prove that the displayed
candidate maximum minus candidate minimum is the exact eight-coordinate diameter. The theorem
`conditioned_diamond_lifted_gradient_refined_coordinate_diameter_le` checks the
$1/x_a-1/S$ result for the eight algebraic coordinates used in the conditioned-diamond gradient
argument over the exact real numbers. It expands all 64 ordered coordinate pairs.
`conditioned_diamond_lifted_gradient_refined_bound_attained` proves equality for
$x=(x_a,0,0)$ and $y=(0,0,S-x_a)$ when $0<x_a\le S$. The older
`conditioned_diamond_lifted_gradient_coordinate_diameter_le` theorem remains as its
$1/x_a$ corollary.
The theorems
`conditioned_diamond_lifted_gradient_probability_domain_coordinate_diameter_le` and
`conditioned_diamond_lifted_gradient_probability_domain_absolute_coordinate_le` check the
$1/x_a-1$ pairwise and absolute-coordinate corollaries when the six displayed masses total at
most one.
The base refined theorem
`conditioned_diamond_lifted_gradient_refined_coordinate_diameter_le` has exactly these mass
assumptions:

$$
x_a>0,
\qquad
x_b,x_c,y_a,y_b,y_c\ge0.
$$

That theorem does not need strict positivity of an exclusive region, an outside-region mass,
normalization, or an upper bound on the displayed masses. The two normalized-domain corollaries
add the premise that the six displayed masses total at most one. Outside-region coordinates are
zero because $\Phi$ does not use them. No theorem in this group formalizes differentiation, path
integration, probability events, or the identification of these coordinates with net SxPID
synergy.

The nonnegative lift-mass premises cannot be replaced by the weaker statement that the base and
full diamonds are separately valid. For example, let

$$
x=(1/4,1/4,0),
\qquad
y=(0,-1/4,1/2).
$$

Both $x$ and $x+y=(1/4,0,1/2)$ have nonnegative region masses and a positive common mass, but
$y_b<0$. The lifted coordinates include $F_b=8/3$ and $X_c=-2$. Their difference is $14/3$,
which exceeds both the weakened endpoint-only refined claim $8/3$ and the coarse claim
$1/x_a=4$. The exact fixture retains this counterexample.

The fixture also retains the source-exchanged negative-exclusive case. A third case uses

$$
x=(1/2,0,0),
\qquad
y=(-1/4,3/4,0).
$$

The base and full diamonds are valid, but the coordinate diameter is $3>2=1/x_a$ and also exceeds
the endpoint-only refined claim $1$. Thus separate endpoint validity does not replace the
componentwise nonnegative lift premise.

The refined coefficient is attained. For

$$
x=(\varepsilon,0,0),
\qquad
y=(0,0,1-\varepsilon),
\qquad
0<\varepsilon<1,
$$

the displayed mass total is $S=1$, and the crossed difference
$F_b-X_c=(1-\varepsilon)/\varepsilon$ equals
$1/x_a-1/S$. Its ratio to the refined bound is one. Its ratio to the older $1/x_a$ bound is
$1-\varepsilon$. The exact fixture uses $\varepsilon=1/1000$ and also includes the source-swapped
case. The ordered difference $F_b-X_c$ has opposite signs in the two cases.

Because this exact boundary witness sets exclusive regions to zero, those empty regions carry no
signed perturbation mass in the path-oscillation lemma. It therefore establishes sharpness of the
closed algebraic coordinate inequality, not by itself exact attainment by a common-support SxPID
path. The valid full-support SxPID fixture below reaches more than $0.97$ of the pointwise synergy
misinformative bound and more than $0.95$ of the pointwise synergy net bound. Those are explicit
near-attainment results, not a proof of exact or global path sharpness.

The Python generator and the Rust test independently reconstruct all eight coordinates, the
refined bound, and all 64 ordered differences in each of seven rational cases. Nine additional
assignments have six positive displayed masses that sum to one and realize every pair in the
displayed exact-diameter maximum/minimum expression. For each of the seven rational cases, the
checks also reconstruct the exact ordinary-diamond diameter on the base and full diamonds. One
case has zero lift. One algebra-only case has displayed mass total $41$ and checks that
normalization is not used by the algebraic theorem. That case is not a probability-region
assignment. A probability interpretation still needs a nonnegative outside mass and a displayed
mass total of at most one.

The analogous conditioned nested-event calculation proves the same bound for each net unique
atom, but it does not have the probability-domain subtraction by one. For synergy, every relevant
union mass is at most one. Thus the informative, misinformative, and net synergy gradient
diameters along the path are at most

$$
\frac1{\mu_s}-1.
$$

Define the synergy modulus

$$
\Lambda_{\mathrm{syn}}(\delta,p_{\min})
:=
\log\frac{p_{\min}}{p_{\min}-\eta}-\eta
=
\Lambda-\eta.
$$

It is nonnegative because
$-\log(1-\eta/p_{\min})\ge\eta/p_{\min}\ge\eta$. Path integration gives

$$
\eta\int_0^1
\left(\frac1{p_{\min}-s\eta}-1\right)ds
=
\Lambda_{\mathrm{syn}}.
$$

The complete two-source pointwise result is therefore

$$
|\pi_\alpha^u(z;q)-\pi_\alpha^u(z;p)|
\le\Lambda
\quad
\text{for redundancy and either unique atom},
\tag{17a}
$$

and

$$
|\pi_{\mathrm{syn}}^u(z;q)-\pi_{\mathrm{syn}}^u(z;p)|
\le\Lambda_{\mathrm{syn}}
\quad
\text{for }u\in\{+,-,\mathrm{sx}\}.
\tag{17b}
$$

The synergy refinement does not apply to redundancy or unique information. Two-cell laws attain
$\Lambda$ for each of their informative, misinformative, and applicable net components. Give two
listed cells probability $1/2$ under $p$, reduce the first to $1/2-\eta$ under $q$, and add
$\eta$ to the second. The following cell pairs give the stated first-cell atom
$-\log p(z)$:

| Atom component | First cell $z$ | Second cell |
|---|---|---|
| Redundancy informative and net | $(0,0,0)$ | $(1,1,1)$ |
| Redundancy misinformative | $(0,0,0)$ | $(1,1,0)$ |
| Source-1 unique informative and net | $(1,1,1)$ | $(0,1,0)$ |
| Source-1 unique misinformative | $(1,1,1)$ | $(0,1,1)$ |

Exchange the source labels for source-2 unique information. The first-cell change is
$\log[(1/2)/(1/2-\eta)]=\Lambda$. Because
$\Lambda_{\mathrm{syn}}=\Lambda-\eta<\Lambda$ when $\eta>0$, these realizable examples invalidate
a blanket replacement of $\Lambda$ by $\Lambda_{\mathrm{syn}}$ for all two-source atoms.

The atom-specific ranges under the $p$-law improve the centered weight terms. The $p$-law diamond
satisfies

$$
0\le\Phi(a,b,c)\le J.
\tag{18}
$$

For the upper bound, put $u=a+b+c\ge a$. The arithmetic-geometric mean inequality gives
$(a+b)(a+c)\le(a+u)^2/4$. The ratio $(a+u)^2/(4au)$ is nondecreasing in $u\ge a$, so $u\le1$
reduces it to $(1+a)^2/(4a)$. This last expression is nonincreasing for $0<a\le1$.
Thus $a\ge p_{\min}$ gives Equation (18). Put

$$
J_q
=
\log\frac{(1+p_{\min}-\eta)^2}{4(p_{\min}-\eta)}.
$$

Every $q$-law cell has mass at least $p_{\min}-\eta$, so the same argument bounds each $q$-law
synergy component by $J_q$. Under the $p$-law, redundancy and unique net atoms lie in $[-J,L]$,
and net synergy lies in $[-J,J]$. These ranges apply to the $p$-weighted term in the average-change
split. Support cardinality gives the outer caps $L$ and $2L$ under both laws. The endpoint-specific
synergy ranges add valid outer caps $J_q$ and $J+J_q$.
The resulting two-source bounds are

| Atom | Component average change | Net average change |
|---|---:|---:|
| Redundancy | $\min\{L,\Lambda+\eta L\}$ | $\min\{2L,\Lambda+\delta(L-h)\}$ |
| Either unique atom | $\min\{L,\Lambda+\eta L\}$ | $\min\{2L,\Lambda+\delta(L-h)\}$ |
| Synergy | $\min\{L,J_q,\Lambda_{\mathrm{syn}}+\eta J\}$ | $\min\{2L,J+J_q,\Lambda_{\mathrm{syn}}+\delta J\}$ |

These are project-defined validation bounds for the paper-defined SxPID atoms. They are not new PID
definitions or estimators. The complete two-source result uses only the displayed two-source log
expressions and elementary range arguments. It does not use the published general-source
component-nonnegativity result that supports Equations (13), (15), and (16).

### 5.6 Sharpness, superseded routes, and limits

The cumulative lower endpoint in Equation (14) is attained as an event bound when the
intersection has mass $p_{\min}$, the two exclusive regions each have mass
$(1-p_{\min})/2$, and there is no outside mass. This uses $p_{\min}\le1/3$ so the exclusive cells
respect the same floor. A separate nested event of mass $p_{\min}$ and an outside cell of mass
$1-p_{\min}$ attains the upper endpoint when $p_{\min}\le1/2$. These separate event laws do not
prove that a general Möbius-row bound is sharp.

The first revision used cumulative errors $(\Lambda,2\Lambda,3\Lambda)$ and pointwise errors
$(r_\alpha\Lambda,2r_\alpha\Lambda,3r_\alpha\Lambda)$. Those values remain valid triangle-inequality
baselines. They are superseded because they do not use the direct nested and intersection-PMI
gradients. The retained generic two-point extremizer
$f=(-r_\alpha L,r_\alpha L)$ is not shown to be SxPID-realizable and establishes no SxPID
sharpness.

A realizable two-source family shows that no fixed coefficient $cL$ with $c<1$ can replace the
$L$-order nonbottom net weight term uniformly as $p_{\min}\downarrow0$. In lexicographic
binary-cell order, let

$$
p_\varepsilon
=
\left(
\varepsilon,\frac16,\frac13,\varepsilon,
\frac12-5\varepsilon,\varepsilon,\varepsilon,\varepsilon
\right),
\qquad
0<\varepsilon<\frac1{12}.
$$

For net synergy, the values at $000$ and $111$ are

$$
-L+\log 10+o(1)
\quad\text{and}\quad
L-\log(40/3)+o(1).
$$

Their oscillation divided by $L$ tends to two as $\varepsilon\downarrow0$. Moving mass
$0<\rho<\varepsilon$ from $000$ to $111$ preserves support and gives $\delta=2\rho$. This proves
asymptotic necessity of the $\delta L$ centered net-weight coefficient for that decomposition. For
admissible $\rho<\varepsilon$, the $\Lambda_{\mathrm{syn}}$ pointwise-value term can dominate the
total bound.
Thus this family does not prove that the full averaged bound is globally sharp. Whether every
nonbottom SxPID atom has a stronger exact lower floor remains open.

The asymptotic statement is a prose derivation from the displayed family. The executable fixture
checks only the finite case $\varepsilon=1/60$. Its largest synergy misinformative and net changes
are approximately $0.9806\Lambda_{\mathrm{syn}}$ and
$0.9597\Lambda_{\mathrm{syn}}$. These ratios are bounded near-tightness evidence, not a
global-sharpness proof.

Under the standing conditions
$0\le\delta$, $0<p_{\min}\le1$, and $\delta\le p_{\min}/2$, put
$\xi=\delta/(2p_{\min})\le1/4$. The Lean theorem
`refined_log_modulus_linearized_chain` proves

$$
0\le\Lambda_{\mathrm{syn}}\le
\Lambda\le\frac{\xi}{1-\xi}\le\frac{4\xi}{3}
=\frac{2\delta}{3p_{\min}}.
\tag{19}
$$

### Binary64 terminology and hypotheses

Let $\mathbb F_{64}$ denote the finite IEEE 754 binary64 values. The branch argument below assumes
radix two, precision 53, round-to-nearest with ties to even, one binary64 rounding per basic
arithmetic operation, no excess-precision intermediate or double rounding, and gradual underflow;
flush-to-zero and denormals-are-zero modes are outside its contract. A *subnormal* is a nonzero
binary64 value below the smallest positive normal value. For a finite binary64 value with a finite
predecessor, $\mathrm{nextDown}(x)$ denotes that greatest representable predecessor; in particular,
$\mathrm{nextDown}(1/2)=1/2-2^{-54}$.

Here $\mathrm{log1p}(x)$ denotes a routine designed to evaluate $\log(1+x)$ accurately when $x$ is near
zero, and

$$
\mathrm{log1pmx}(x)=\mathrm{log1p}(x)-x.
$$

A *compensated log1pmx routine* means an implementation designed for the combined expression, not
a literal subtraction of two nearby rounded results. These hypotheses justify only the stated
branch and range reasoning. They do not assert correct rounding of $\ln$ or $\mathrm{log1p}$, a portable
binary64 error enclosure, or refinement from the exact-real theorem to Rust.

For numerical evaluation, require finite inputs with
$0<p_{\min}\le1$ and $0\le\eta<p_{\min}$. First compute
$q_{\mathrm{floor}}=p_{\min}-\eta$ in the working precision. Reject the input if this value is not
finite and strictly positive. One formula is not stable over the complete strict-support range.
When $p_{\min}$ and $q_{\mathrm{floor}}$ are subnormal and
$q_{\mathrm{floor}}\ll p_{\min}$, the rounded ratio $\eta/p_{\min}$ can lose most of the
remaining-floor information.

If $r=\eta/p_{\min}\le1/2$, evaluate
$\Lambda=-\log(1-r)$ with a log-one-plus primitive applied to $-r$, or as
$r+\sum_{k=2}^{\infty}r^k/k$. The committed test-only evaluator uses the positive-series form.
Do not form
$\Lambda_{\mathrm{syn}}=\Lambda-\eta$ by subtracting nearby binary64 values. Use

$$
\Lambda_{\mathrm{syn}}
=
\bigl[-\log(1-r)-r\bigr]
+
r(1-p_{\min}),
$$

and evaluate the bracket with a compensated log1pmx routine or the positive series
$\sum_{k=2}^{\infty}r^k/k$. The second term avoids both a reciprocal overflow and the cancellation
in $\eta(1/p_{\min}-1)$.

If $r>1/2$, evaluate

$$
u
=
\frac{q_{\mathrm{floor}}}{p_{\min}},
\qquad
\Lambda
=
-\log u,
\qquad
\Lambda_{\mathrm{syn}}
=
\Lambda-\eta.
$$

Use $q_{\mathrm{floor}}/p_{\min}$ directly. Under this bounded input contract,
$p_{\min}/q_{\mathrm{floor}}\le2^{53}$, so the inverse quotient cannot overflow. The direct
quotient keeps the documented normal interval and avoids an unnecessary inversion. Do not
subtract the two large logarithms when $p_{\min}$ is very small, because that route can lose
relative accuracy. For binary64 inputs on this upper branch,
$p_{\min}/2<\eta<p_{\min}$. Sterbenz subtraction therefore makes
$q_{\mathrm{floor}}=p_{\min}-\eta$ exact. The smallest positive represented gap gives
$u\ge2^{-53}$, so $u$ is normal. IEEE binary64 round-to-nearest, ties-to-even division keeps the
computed quotient below $1/2$ for the contracted inputs. The bounded evaluator enforces
$2^{-53}\le u\le\mathrm{nextDown}(1/2)$ and does not accept $u=1/2$. To see the strict result,
upper-branch selection implies the exact ratio $\eta/p_{\min}>1/2+2^{-54}$; a midpoint tie would
round to $1/2$. Exact subtraction then gives
$q_{\mathrm{floor}}/p_{\min}<1/2-2^{-54}$ before the second division is rounded. This argument
assumes round-to-nearest, ties-to-even operations, no excess-precision double rounding, and gradual
underflow at the subnormal boundary. The committed bounded test checks the quotient precondition
and uses runtime canaries for the rounding mode and gradual underflow before it uses the
quotient-log route. The generator converts the upper-branch inputs to exact binary fractions. It
rejects a represented floor that is not exactly
$p_{\min}-\eta$. This binary64 argument is numerical guidance, not part of the exact-real theorem.
The branch at $r=1/2$ is an implementation choice.

Evaluate the endpoint ceiling without first forming its quotient. If
$q_{\mathrm{floor}}\le1/2$, use

$$
J_q
=
2\log(1+q_{\mathrm{floor}})
-\log q_{\mathrm{floor}}
-\log4.
$$

If $q_{\mathrm{floor}}>1/2$, put
$t=(1-q_{\mathrm{floor}})/(1+q_{\mathrm{floor}})$ and use

$$
J_q=-\log(1-t^2)
$$

with a log1p operation. The first route avoids overflow for a subnormal floor. The second avoids
cancellation as the floor tends to one.

The committed generator uses 400-digit Decimal arithmetic. It evaluates $\Lambda$ with one
high-precision quotient logarithm. The Rust comparison covers only its
committed law pairs and numerical stress cases. It is not a general interval implementation.

The results remain exact-real law-level statements. They do not establish a global binary64 error
bound, behavior after support creation, or a continuous-estimator theorem.

## 6. Composition with the concentration event

For common-row-law sampling, empirical support is a subset of population support almost surely. On the
event in Equation (4), if

$$
D_n<2p_{\min},
$$

then empirical and population supports are equal. The realized error satisfies $\delta\le D_n$.
The functions $\Lambda$ and $\Lambda_{\mathrm{syn}}$ are nondecreasing in $\delta$. In particular,

$$
\frac{\partial\Lambda_{\mathrm{syn}}}{\partial\delta}
=
\frac1{2(p_{\min}-\delta/2)}-\frac12
\ge0,
$$

because $p_{\min}-\delta/2\le1$. The quantity $J_q$ is also nondecreasing because its support-floor
argument decreases as $\delta$ increases. Therefore, every displayed right-hand side is
nondecreasing in $\delta$. Substitute $D_n$ for $\delta$ everywhere, including
$\eta=D_n/2$, $\Lambda_{\mathrm{syn}}$, and $J_q$. Use the result in
Equations (11), (12), (15), (16), (17a), (17b), and the two-source table. This gives simultaneous
exact-real envelopes for every supported cumulative term, every fixed general-source Möbius atom,
and every complete two-source atom.

A usable numerical envelope needs an externally justified lower bound on $p_{\min}$. Do not estimate
$p_{\min}$ from the same rows and substitute it without a separate confidence argument. The theorem
does not provide that argument.

For the drift extension, also require every $P_i$ to be supported inside
$\mathrm{supp}(P_\star)$. Define

$$
p_{\min,\star}
=
\min_{z\in\mathrm{supp}(P_\star)}P_\star(z).
$$

If

$$
b_n+D_n<2p_{\min,\star},
$$

then the realized error is at most $b_n+D_n$. Monotonicity gives the same support and modulus
composition with $b_n+D_n$ on the right-hand side.

A frozen finite-output transform can be handled conditionally on its independent training
sigma-field $\mathcal G$. Conditional on $\mathcal G$, both the transform and $\kappa$ must be
fixed, every transformed row must have one common conditional law $P_\omega$, and the complete rows
inside each class must be mutually independent. A partial or erroring transform must either be
almost surely defined on the conditional evaluation law, be replaced by a declared measurable
almost-sure modification, or route failure to an explicit finite symbol. Silently dropping failed
rows or accepting only complete-success samples changes the sampling law and is not covered.

For the independent held-out case, let $\mu$ be the common law of the raw evaluation rows $X_i$, which are i.i.d. and independent of training. Training chooses one jointly measurable finite-output map $\Phi(\omega,x)$. The raw row space is standard Borel, meaning it is measurably isomorphic to a Borel subset of a complete separable metric space. Let $Z_i=\Phi(\omega,X_i)$. At training outcome $\omega$, the transformed law is $P_\omega(B)=\mu\{x:\Phi(\omega,x)\in B\}$ for each set $B$ of output labels. A **probability kernel** assigns a probability measure to each outcome. For each $B$ its value must be measurable with respect to the training sigma-field. For every training event $A\in\mathcal G$, its defining conditional-law identity is

$$
\int_A P_\omega(B)\,d\Pr(\omega)=\Pr(A\cap\{Z_1\in B\}).
$$

Two versions may differ on a training event of probability zero. Because the output alphabet is finite, they agree for all label sets simultaneously outside one such event. Only held-out rows contribute to the empirical law. For these independent raw rows one color suffices. The more general colored-row result needs the stated conditional independence within each group. [Kallenberg, Chapter 8](https://doi.org/10.1007/978-3-030-61871-1_9).

The conditional scientific target is the SxPID of $P_\omega$, not generally the SxPID of the
unconditional mixture $\mathbb E[P_\omega]$: SxPID is nonlinear in its law. A random conditional
$p_{\min}(\omega)$ gives only a conditional modulus unless a deterministic positive lower bound is
proved.

The displayed common-row-law envelope proves almost-sure exact-real plug-in consistency under the
sufficient condition
$V_n\log(n)/n^2\to0$. A fixed color count is sufficient. The displayed drift envelope proves
almost-sure exact-real reference-law SxPID consistency when this sufficient condition holds and
$b_n\to0$. These
conditions are not necessary conditions for consistency under a stronger sampling theorem.

These results do not cover continuous $I_\cap^{\mathrm{sx}}$, arbitrary overlapping windows,
adaptive preprocessing on evaluation rows, unknown mixing rates, or binary64 asymptotics.

## 7. Counterexamples and invalidated routes

The following failed routes remain part of the record.

| Invalid route | Falsifying construction | Required correction |
|---|---|---|
| Replace mutual independence by pairwise independence | Let $U$ be uniform on $\mathbb F_2^4$. Use the 15 nonzero linear forms $\langle a,U\rangle$ as fair binary rows. Every pair is independent. All rows are zero with probability $1/16$, so the empirical $L^1$ error is one. The false one-color bound is $2\exp(-15/2)$, which is about $0.00111$. | Require mutual independence of all complete rows in each color. |
| Remove the color factor | Take $m$ independent fair bits and copy each bit once into every one of $d$ colors. Each color is i.i.d., but the colors are exact copies. Only $m=n/d$ independent values remain. | Keep $V_n$, or use the coarser factor $d$. |
| Infer convergence from one color per row | Set every row equal to one common fair bit. Each singleton color is independent. Here, $V_n=n^2$, and the empirical law does not converge to the fair law. | The declared-color envelope cannot prove convergence. Use a stronger valid coloring or a different sampling theorem. |
| Read the envelope condition as necessary | Let the rows be i.i.d. but assign every row a separate color. Then $V_n=n^2$, although the empirical law converges by the strong law. | State $V_n\log(n)/n^2\to0$ only as a sufficient condition for this envelope. |
| Condition only on a data-adaptive coloring | Let every row equal one fair bit. Select one occupied color from the observed bit value. Conditional rows are degenerate, but their conditional law is not the common unconditional law. | Require a predeclared map, or prove the full conditional common-row-law and within-class independence premises relative to a pre-evaluation sigma-field. |
| Substitute a mixing label for the color premise | Use a stationary fair two-state Markov chain with flip probability $\theta=1/100$. Its transition dependence decays geometrically. For two rows, the empirical $L^1$ error is one with probability $1-\theta=0.99$, above the false one-color bound $2e^{-1}$. | Use a theorem with an explicit mixing coefficient and rate, or prove a valid independence coloring. |
| Use pairwise lag independence as strong $\ell$-dependence | The finite-field construction has pairwise independence but has a joint failure. | Require $\sigma(Z_i:i\le t)$ to be independent of $\sigma(Z_i:i\ge t+\ell+1)$ for every $t$. Ordered induction then shows that each residue class modulo $\ell+1$ contains mutually independent complete rows. |
| Halve the net weight term from the generic range alone | On two points, take signed weights $w=(-\delta/2,\delta/2)$ and a generic row value $f=(-r_\alpha L,r_\alpha L)$. Then $\lvert\sum w f\rvert=r_\alpha L\delta$. The range premises alone permit this extremizer. This row value is not shown to be realizable by an SxPID atom when $r_\alpha>1$. It proves no SxPID sharpness claim. | Keep the generic range baseline unless a separate SxPID argument supplies a smaller range. |
| Replace $\Lambda$ by $\Lambda_{\mathrm{syn}}$ for every two-source atom | The displayed two-cell SxPID laws make redundancy or a unique component change by exactly $\Lambda>\Lambda_{\mathrm{syn}}$ when $\eta>0$. | Use $\Lambda_{\mathrm{syn}}$ only for synergy. Keep $\Lambda$ for redundancy and unique information. |
| Allow $\delta=2p_{\min}$ in the log modulus | Move all mass from a least-probable supported cell. That cell becomes zero, and its required logs are undefined. | Keep $\delta<2p_{\min}$ strict. |
| Control only separate marginals | Set $S_1=S_2=X$. For $0<\rho<1$ and the supported realization $(X,T)=(0,0)$, use fair binary $X,T$ marginals with diagonal cells $(1+\rho)/4$ and off-diagonal cells $(1-\rho)/4$. Then replace $\rho$ by $-\rho$. Marginals do not change, but the pointwise redundancy changes by $\log((1+\rho)/(1-\rho))$. | Control the complete joint law. |
| Permit new support and retain a uniform linear averaged bound | Let $p(0,0,0)=1$. Let $q(0,0,0)=1-\varepsilon$ and $q(1,1,1)=\varepsilon$. Then $\lVert q-p\rVert_1=2\varepsilon$, while the averaged shared-exclusions redundancy is the binary entropy $-(1-\varepsilon)\log(1-\varepsilon)-\varepsilon\log\varepsilon$. | Require common support or use a non-linear boundary modulus. |
| Infer a population support floor from the observed minimum frequency | An unobserved positive cell has empirical frequency zero. | Use a justified external floor or a separate simultaneous lower-confidence argument. |

The executable challenge suite enumerates the finite-field pairwise-independence construction,
copied-color construction, singleton-color construction, and adaptive-color construction. It also
checks a support-deletion boundary, an unspecified-mixing construction, a generic net-weight range
extremizer, a univariate-marginal-only construction, and a new-support construction. Three cases
show that separate endpoint validity does not replace the componentwise nonnegative lift premise.
Seven rational cases check the eight conditioned-diamond coordinates and all 64 ordered
differences per case. They include a zero-lift boundary and one explicitly algebra-only,
unnormalized case. The same exact inputs also check the ordinary-diamond identity and the
conditioned-nested candidate and closed-form diameter identities. Nine cases have six positive
displayed masses that sum to one and realize all nine exact minimum/maximum regimes. Six two-cell
SxPID cases attain $\Lambda$ for the non-synergy components listed above and violate the false
all-atom refinement. The remaining checks cover the telescoping allocation, class-size
inequalities, high-precision one-log cases, all displayed two-source bounds on six committed law
pairs, and the fixed-window construction below. Two of those pairs make the $J_q$ component cap
and the $J+J_q$ net cap active.
Ten binary64 cases challenge the adaptive refined-modulus evaluation. Stored hexadecimal payloads
bind parsed operands and subtraction results. The cases include the two adjacent inputs around
$r=1/2$, the exact seam, the exact lower endpoint
$q_{\mathrm{floor}}/p_{\min}=2^{-53}$ of the upper route, an extreme normal-scale input, and a
subnormal near-boundary floor. Six cases challenge the endpoint-ceiling evaluation. They include the two
adjacent inputs around $q_{\mathrm{floor}}=1/2$, the exact seam, a floor near one, the exact
$q_{\mathrm{floor}}=1$ positive-zero endpoint, and the smallest positive subnormal floor. Their
400-digit references use the exact real values represented by the parsed binary64 inputs. The
generator stores the $q_{\mathrm{floor}}=1$ endpoint as the exact algebraic value zero. It does not
derive that endpoint by subtracting rounded logarithms. The bounded evaluator also returns this
endpoint directly. It does not depend on the signed-zero result of a logarithm call.
One full-support binary pair has count vectors
$(10,100,200,10,250,10,10,10)$ and
$(1,100,200,10,250,10,10,19)$. It has
$\delta=3/100$, $\eta=3/200$, $p_{\min}=1/60$, and
$p_{\min}/(p_{\min}-\eta)=10$. Its largest observed synergy misinformative and net changes exceed
$0.98\Lambda_{\mathrm{syn}}$ and $0.959\Lambda_{\mathrm{syn}}$, respectively. This is bounded
near-tightness evidence for the synergy pointwise constant. It is not a proof of global sharpness.

The fixed-window fixture uses independent fair innovations $U_t,V_t$ and

$$
S_{1,t}=U_t\mathbin{\mathrm{OR}}U_{t+1},
\qquad
S_{2,t}=V_t\mathbin{\mathrm{OR}}V_{t+1},
\qquad
T_t=S_{1,t}\mathbin{\mathrm{XOR}}S_{2,t}.
$$

Even and odd starts are the two colors. Its exact joint count weights are $1:3:3:9$. The
high-precision Decimal oracle supplies the expected logarithmic values. For stored logarithmic
constants and bounds, the Rust reconstruction tolerance is

$$
32\varepsilon_{\mathrm{mach}}
\max(1,|x_{\mathrm{Rust}}|,|x_{\mathrm{oracle}}|).
$$

For categorical estimator outputs, the absolute comparison ceiling is
$32\varepsilon_{\mathrm{mach}}$ nats, where
$\varepsilon_{\mathrm{mach}}=2^{-52}$ for binary64. The test also checks that row reversal gives
bit-identical output.

## 8. Formal and executable boundary

The checked Lean project has no admitted proof placeholders. The repository checker rejects such
placeholders, builds the pinned Lean project, and replays its declarations with Lean's kernel
checker. It also enforces an exact ordered inventory of all 339 source-level declarations across
the eight imported modules, audits all 246 named source theorem axiom bases, SHA-256-binds both
two-source supplied-count bridge modules, and separately compiles digest-pinned semantic contracts
for paper-facing event/count facts and an asymmetric exact 24-coordinate witness. Compiled examples
are not counted as named-theorem axiom audits. Its self-test uses baseline-first static and isolated
Lean changes under normal and optimized Python to exercise theorem strength, event and coordinate
order, components, counts, weights, products, signs, scope, and both contracts.

Lean proves:

- the event-mass $\delta/2$ lemma and exact attainment by the positive-coordinate event;
- positivity under the strict support margin;
- the one-log modulus, its monotonicity, and its rational simplification;
- the centered zero-sum oscillation inequality;
- reciprocal-diameter bounds for negative-event-log, nested-log-ratio, and intersection-PMI
  gradient coordinates;
- the exact ordinary two-source diamond gradient diameter, its attainment, its coarser
  union-reciprocal corollary, and the algebraic and logarithmic $0\le\Phi\le J$ bounds;
- the five-coordinate conditioned nested-event candidate extrema, exact closed-form gradient
  diameter, attainment, zero-side-mass algebraic witness, and impossibility of a positive uniform
  subtraction on that algebraic domain;
- the exact candidate-extrema form and the union-reciprocal upper bound for the eight-coordinate
  conditioned-diamond gradient, plus its normalized probability-domain corollaries, under one
  positive common mass and nonnegative exclusive and complement-region masses; an exact-real
  boundary witness establishes sharpness of the closed algebraic coordinate bound, while valid
  full-support SxPID fixtures establish bounded near-attainment rather than exact path sharpness;
- the complete small-error linearization chain for $\Lambda_{\mathrm{syn}}$ under
  $0\le\delta\le p_{\min}/2$ and $0<p_{\min}\le1$;
- both effective-color proxy inequalities and the normalized factor range;
- the generic absolute linear-row bound;
- component and net range transfer, the centered weight bounds, and the combined finite-average
  perturbation bounds;
- the factorized positive segment-event floor;
- the exact unit-scale finite telescoping allocation; and
- the algebraic radius-exponent cancellation.

Lean formalizes the finite heterogeneous keyed Sx event layer and generic fractional-cover event
corollaries. It also binds supplied exact natural counts with positive total to all 24 fixed
two-source informative, misinformative, and signed-net cumulative and concrete Möbius-atom
coordinates, exact rational and real products, and scaled-log sign and zero equivalences. It does
not connect those event masses to the derivative-shaped coordinates in `LocalContinuity`, formalize
differentiation or path integration, import the published component-atom nonnegativity result, or
prove the support-change transfer between laws.

Lean also does not encode:

- random variables or conditional laws;
- generalized Hölder, Hoeffding, Chernoff, or the probability union bound;
- the drift result or fixed-window independence argument;
- the probability-to-estimator composition, including the identification of the event masses with
  the algebraic gradient coordinates and of the generic row and weighted-average lemmas with
  complete SxPID atoms;
- bytes or rows to the supplied count function;
- refinement between the mathematical definitions and Rust, floating point, or certifier/parser
  execution; or
- higher-source lattices, sampling, population, calibration, and consumer validity.

The radius declaration, positivity conditions, square-root substitution, and its probability
interpretation remain in the prose proof.

The Python challenge suite uses exact rational arithmetic for finite probability and count
identities. It uses 400-digit Decimal arithmetic for logarithms and an absolute
$10^{-350}$ tolerance for its internal Decimal identity checks. Transcendental logarithms are not
exact rational values. From each local count-table pair, the Rust test independently reconstructs
both empirical laws, $\delta$, $\eta$, $p_{\min}$, $\Lambda$, $L$, $h$, $J$, the atom family, and
every stored bound before it checks the implementation outputs. This reconstruction includes
$\Lambda_{\mathrm{syn}}$ and $J_q$. A separate bounded test reconstructs the ten adaptive-modulus
and six endpoint-ceiling numerical cases and requires selected naive routes to fail. For this
stability test only, an expected zero must match positive zero bit for bit. Each other comparison
uses

$$
256\varepsilon_{\mathrm{mach}}
\max(|x_{\mathrm{oracle}}|,s_{\mathrm{op}}),
$$

where $s_{\mathrm{op}}$ is the bounded sum of the absolute displayed operation terms for that
case. A selected naive route must be nonfinite or differ from the oracle by more than 1024 times
that tolerance. The separate law reconstruction and categorical-output tolerances remain the
$32\varepsilon_{\mathrm{mach}}$ rules declared above. These checks are bounded executable
evidence. They are not a proof of the general theorem, a global binary64 bound, or external
review.

## 9. Ecosystem use boundary

| Consumer | What this result can supply | What is still required |
|---|---|---|
| Prisoma | A categorical SxPID law envelope after a frozen finite-output map when held-out rows meet the color contract | A concrete row law, a justified support floor, an independent transform receipt, and a test that the intended windows have the declared coloring |
| Galadriel | A dependence-aware categorical alternative to an i.i.d. plug-in claim | Removal of same-window fitting and generic jitter routes; an explicit observation and coloring contract |
| Haldir | A mathematical target for block or residue-class designs | A direct dependency, corrected atom interpretation, and proof that its sampling process meets strong $\ell$-dependence or another valid color contract |
| Crebain | A finite-alphabet validation component for a future integration | An exact observation mapping, a run-log contract, a direct dependency, and an explicit scientific estimand |

This result does not assert that any consumer already meets these premises. Integration remains
`not_claimed` until the consumer records and checks them.

## 10. References

- Makkeh, A., Gutknecht, A. J., and Wibral, M. (2021). “Introducing a differentiable measure of
  pointwise shared information.” *Physical Review E*, 103, 032149.
  <https://doi.org/10.1103/PhysRevE.103.032149>
- Gutknecht, A. J., Wibral, M., and Makkeh, A. (2021). “Bits and pieces: understanding information
  decomposition from part-whole relationships and formal logic.” *Proceedings of the Royal Society
  A*, 477, 20210110. <https://doi.org/10.1098/rspa.2021.0110>
- Hoeffding, W. (1963). “Probability inequalities for sums of bounded random variables.” *Journal
  of the American Statistical Association*, 58(301), 13-30.
  <https://doi.org/10.1080/01621459.1963.10500830>
- Kallenberg, O. (2021). *Foundations of Modern Probability*, 3rd ed., Chapter 8, “Conditioning and Disintegration,” pp. 163–183. [Chapter DOI](https://doi.org/10.1007/978-3-030-61871-1_9).
- Janson, S. (2004). “Large deviations for sums of partly dependent random variables.” *Random
  Structures & Algorithms*, 24(3), 234-248. <https://doi.org/10.1002/rsa.20008>
- Pelekis, C., Ramon, J., and Wang, Y. (2017). “Hölder-type inequalities and their applications to
  concentration and correlation bounds.” *Indagationes Mathematicae*, 28(1), 170-182.
  <https://doi.org/10.1016/j.indag.2016.11.017>
- Rota, G.-C. (1964). “On the foundations of combinatorial theory I. Theory of Möbius functions.”
  *Zeitschrift für Wahrscheinlichkeitstheorie und Verwandte Gebiete*, 2, 340-368.
  <https://doi.org/10.1007/BF00531932>
- Weissman, T., Ordentlich, E., Seroussi, G., Verdú, S., and Weinberger, M. J. (2003).
  “Inequalities for the L1 deviation of the empirical distribution.” HPL-2003-97 (R.1).
  <https://shiftleft.com/mirrors/www.hpl.hp.com/techreports/2003/HPL-2003-97R1.pdf>

## Supplement. Counting overlapping three-bit windows

Can the independent-row bound in DC-1 hold when adjacent rows share two of their three input
bits? Each row still has the same distribution. The independent-row substitution underestimates
the probability of a deviation at the fixed threshold below.

**Terms and symbols.** An innovation is one independent input bit. A window is an ordered
triple of consecutive innovations. The marginal distribution $P$ is the distribution of one
window, and $\widehat P_n$ is the histogram of all $n$ windows divided by $n$. Their
$L^1$ distance sums the eight absolute differences between corresponding cell probabilities.
A color is a group of row indices within which the windows are mutually independent.
Section 2 gives the Janson partition bound and the finite-alphabet subset argument of
Weissman et al. All probabilities, counts of windows and distances in this supplement are
dimensionless.

Take 302 independent fair bits $X_1,\ldots,X_{302}$ and set $Z_i=(X_i,X_{i+1},X_{i+2})$
for $1\le i\le n=300$. Every triple has probability $1/8$. Group the starting positions
by their remainder modulo three. Each group uses disjoint triples and has 100 rows, giving
$V_n=(3\sqrt{100})^2=900$. At $\varepsilon=3/10$, DC-1 gives
$\min(1,254e^{-9/2})=1$. Here $e^{9/2}<e^5<3^5<254$. Replacing $V_n$ by $n$ would give
$254e^{-27/2}$.

Let $A$ be the four triples with at least two ones and let $M$ count the windows in $A$.
Then $P(A)=1/2$ and $\widehat P_n(A)=M/n$. The deviations on $A$ and its complement have
equal magnitudes and opposite signs. Applying the triangle inequality on each set gives

$$
\|\widehat P_n-P\|_1\ \ge\ 2|M/n-1/2|.
$$

Thus $M\le105$ or $M\ge195$ implies a distance of at least $3/10$, including equality.
Write $C_j(a,b,m)$ for the number of strings of $j+2$ bits ending in $a,b$ with $m$ majority
windows among their $j$ windows. For $a,b,c\in\{0,1\}$, initialize $C_0(a,b,0)=1$ and use
zero outside the count range. Removing the last bit $c$ selects a unique predecessor, giving

$$
C_{j+1}(b,c,m)=\sum_{a=0}^1 C_j\bigl(a,b,m-\mathbf 1\{a+b+c\ge2\}\bigr).
$$

For one window there are four strings at each of $m=0,1$. For 300 windows let
$N=\sum_{m=0}^{105}\sum_{a,b} C_{300}(a,b,m)$. The recurrence gives

$$
\begin{aligned}
N &= u\,10^{44}+v,\\
u &= 42882844851840474270483401524777017594376215,\\
v &= 37863923451760804954350018293564334103605149.
\end{aligned}
$$

Complementing every bit exchanges the two tails. All $2^{302}$ bit strings have equal
probability. Integer comparison gives $1052/10^6<N/2^{301}<1053/10^6$ for the probability
of their union. To bound the proposed independent-row expression, take the first 33 positive
terms of the exponential series at $27/2$. Exact rational arithmetic gives

$$
254e^{-27/2}
<\frac{254}{\sum_{j=0}^{32}(27/2)^j/j!}
<\frac{349}{10^6}
<\frac{1052}{10^6}
<\Pr\bigl(\|\widehat P_{300}-P\|_1\ge3/10\bigr).
$$

The count gives the exact probability of the majority tails and a lower bound on the complete
histogram tail. This is a project-derived finite counterexample at a threshold examined before
the exact count. It concerns the empirical distribution itself. An atom-specific error or an
inference for another process requires its own argument.

### Rust implementation and computational cost

The direct eight-window example tests eight triples in each of 1024 strings. It needs one ten-bit string, its window count and one tally of qualifying strings. This exact check uses no training or resampling. The following costs refer to the 300-window calculation.

The offline Python reference uses standard-library integers and rational numbers. Run
`python3 scripts/count-majority-windows.py` from the repository root to print both integer
tail counts, the total number of strings, the rational probability and strict rational bounds
on the exponential expression. The script names the majority count $K$ in its output.
The function `majority_histogram(n)` accepts a positive integer and returns $n+1$ counts.
Each update uses four suffix states and two possible new bits. All $n$ steps require $O(n^2)$
integer additions and $O(n)$ counters of at most $n+3$ bits, hence $O(n^3)$ bit operations and
$O(n^2)$ working bits as conservative upper bounds. There is no public Rust API or feature
gate for this exact counter. It uses a specified finite distribution with no training, fitting
or resampling. Invalid window counts raise a value error. Larger inputs use the memory
available to Python. No timing is reported. AI assistance was used to draft the counting
code. The recurrence and integer comparison above specify what it computes.
