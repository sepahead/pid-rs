[Previous · 4](foundations-4.md) · [Foundations](../MATHEMATICAL_FOUNDATIONS_2026_11.md) · [Full PDF](../output/pdf/mathematical-foundations-reader.pdf) · [Next · 6](foundations-6.md)

# 5. Higher-source, numerical, and continuous-estimator assurance

### 5.1 SxPID3 source-marginal factorization and bounded audit

**Which probabilities matter?** Let $`S=(S_1,S_2,S_3)`$ be the ordered source triple, $`T`$ the target and $`P`$ their joint law. A **factorization** here means that we can first sum out the target and then compute the informative part entirely from the remaining distribution. Use the conditions below.

- Finite source/target alphabets.
- One supplied source-only shared-exclusions event family **intended to transcribe MGW**.
- For every supported source state $`s`$, the supplied event is anchored by
  $`s\in E_\alpha(s)`$. This makes its probability strictly positive, so the logarithm is defined.
- Natural-log units.
- When two laws are compared: the same source alphabet, the same supplied event family, and the
  same logarithm base.
- When transformed coordinates are compared: one literally fixed finite transform on both sides.

The source marginal $`P_S`$ gives probabilities to complete triples $`s=(s_1,s_2,s_3)`$. For rule $`\alpha`$, the supplied event $`E_\alpha(s)`$ contains the comparison triples $`s'`$ that match $`s`$. Write $`I_\alpha^+(P)`$ for the mean informative cumulative value and $`G_\alpha`$ for the calculation using only the source marginal. At every supported triple the logarithm in the informative term is independent of the target value. Summing its weight over that value gives $`P_S(s)`$. Therefore

```math
I_\alpha^+(P)=\sum_{s:P_S(s)>0}P_S(s)\left[-\log\sum_{s'\in E_\alpha(s)}P_S(s')\right]=G_\alpha(P_S).
```

Hence, equal complete source marginals give equal informative cumulatives. Applying one fixed
linear transform to equal cumulatives gives equal transformed coordinates. Equal complete source
marginals need **not** preserve misinformative/net components. Exact counterexamples also show that
equal separate one-source marginals do not determine the informative vector.

Let $`P`$ and $`Q`$ be two joint distributions on one finite source--target alphabet. Marginalization contracts total variation.

```math
d_{\mathrm{TV}}(P_S,Q_S)\le d_{\mathrm{TV}}(P_{S,T},Q_{S,T}).
```

The continuity bound for the informative values at all nodes can use the distance between the two joint source distributions.
This distance can equal the distance between the full source–target distributions.
The argument gives no smaller bound for the misinformative or signed values.
A permutation test needs its own calibration. **[P,R,X]**

**Bounded audit.** Here $`N`$ denotes the total number of observations. A binary variable takes one of two values. With three binary inputs and one binary target there are 16 cells, including empty cells. For each fixed total, think of a sequence of $`N`$ marks separated into 16 bins by 15 dividers. Choosing the divider positions counts each table exactly once. The audit uses

- Three ordered binary sources.
- One binary target.
- Every labeled 16-cell count table with $`1\le N\le5`$.

```math
\sum_{N=1}^{5}\binom{N+15}{15}=20{,}348,
\qquad
20{,}348\times108=2{,}197{,}584.
```

The audit evaluates 2,197,584 products per route. Under a source-bound execution receipt, two
routes emit the same route-neutral v2 expression-stream SHA-256. The routes also emit the same
six-block sign/zero census. The routes use disjoint implementations under shared semantics.
Therefore, the routes are not independent proofs. Both routes retain the human transcription and
host/runtime premises.
**[B,E,O]**

**Revision-5 semantic bridge.** A fresh owner-controlled acquisition replay reproduced the exact
MGW v5 PDF, source archive, and unique `apstemplate.tex` member identities. Ten source anchors now
state the paper meaning, local analogue, preserved assumptions, changed conventions, prohibited
inference, and evidence still required. From three source bits, the executable bridge regenerates
all 18 antichains. It also regenerates all 324 order/zeta entries, of which 129 are true. It
computes the exact two-sided integer Möbius inverse, which has 65 nonzero coefficients.

The bridge covers 144 event cases, 288 event/target cases, and all six source-label automorphisms.

A separate hash-bound compatibility edge checks the regenerated carrier, zeta, and Möbius objects
against the frozen conventions and prior route registries. The edge does not import either route's
computation. This is owner-controlled semantic and registry-drift
evidence, not independent source review, machine interpretation of prose, a formal proof, parser or
Rust refinement, or logical independence. **[P,B,E,O]**

**What was checked later?** The catalog term `validation.sxpid3-source-marginal-bounded-audit` covers the narrow study. Separately, six [Lean statements on real means](../audit/formal/sxpid3-decoded-real-means/README.md) relate positive rational products from the count decoder to the count-weighted means. If $`Q`$ is the product for one position and $`N`$ the positive total, the mean is $`\ln(Q)/N`$. This is negative, zero or positive according as $`Q`$ is below, equal to or above one.

A [further proof](../audit/formal/sxpid3-count-intervals/README.md) starts with the count bytes and 108 items already supplied as mathematical values. Each item has a rational product, a sign and two rational endpoints. Acceptance implies the right product and sign at every specified position. The interval contains the real mean and is at most $`2^{-160}`$ nats wide. A passing list exists for every count input accepted by the mathematical reader. A second calculation using seven updates on the order agrees with the inverse calculation. Both use the same event counts and rules.

This still leaves open the reading of a submitted report file, resource limits, a separate solver and agreement with the compiled program. A proof about these mathematical inputs cannot justify population inference or replace external review. The earlier finite check and the later proofs have different assumptions and purposes.

The result adds no estimator. If target labels change while the joint source probabilities stay fixed,
the source-event probabilities and informative values at every node stay fixed. A surrogate test still needs exchangeability. The exact audit is expensive.
Big-integer size depends on the input.

**Read next.** [`SXPID3_SOURCE_MARGINAL_AND_BOUNDED_AUDIT.md`](../SXPID3_SOURCE_MARGINAL_AND_BOUNDED_AUDIT.md)
and [PDF](../output/pdf/sxpid3-source-marginal-and-bounded-audit.pdf). The separate full-certificate
[`evidence-adjudication index`](../claims/SX-CERTIFIED-AVERAGED-PID3-001/evidence-adjudication-index.md)
and current [`decision record 3`](../claims/SX-CERTIFIED-AVERAGED-PID3-001/decision-v3.md) accept three
scoped sub-results. They keep the complete target proposed/open, with Programs A--E at zero of five
closed.

The detailed
[`source-correspondence map`](../claims/SX-CERTIFIED-AVERAGED-PID3-001/source-correspondence-v4.md)
retains the per-anchor transfer ledger. The historical
[`revision index`](../claims/SX-CERTIFIED-AVERAGED-PID3-001/revision-index.md) and first
[`proposed decision`](../claims/SX-CERTIFIED-AVERAGED-PID3-001/decision.md) remain preserved evidence.
The complete-target status neither downgrades nor strengthens the integrated narrow result.

### 5.2 Represented-binary64 and quantizer assurance

**Why 34 words per sign?** Write $`n`$ for the number of input values and $`x_i`$ for the $`i`$th stored value. A finite binary64 value is an integer multiple of $`2^{-1074}`$. Its magnitude is less than $`2^{1024}`$. Dividing by the common unit therefore gives an integer magnitude less than $`2^{2098}`$. The allowed count is less than $`2^w`$, where $`w`$ is 32 or 64 according to the program’s size type. The total magnitude in these units is less than $`2^{2098+w}`$. Both 2,130 and 2,162 bits fit in 34 words of 64 bits, but not 33. A word here is one unsigned integer. The accumulator stores two arrays of 34 words for the positive and negative magnitudes separately.

Subtract the totals before rounding. Let $`\mathrm{RN}_{\mathrm{even}}`$ round to nearest in binary64, choosing an even last significand digit at an exact midpoint. Write $`\mathrm{reduce}`$ for the operation on the list. Subject to the count and range checks below, the result is

```math
\mathrm{reduce}(x_1,\ldots,x_n)
=\mathrm{RN}_{\mathrm{even}}\left(\sum_i x_i\right).
```

The sum uses the **already stored values**. The project uses this operation at these steps.

- Final averaging of represented categorical-Sx informative and misinformative components. The
  net component remains their derived difference.
- The four-operand Williams–Beer $`I_{\min}`$ PID2 synergy.
- Represented continuous-PID2 synergy plus its three reconstruction checks.

The reducer does not make probabilities, logarithms, or estimates exact. The reducer transfers no
semantics between those PID families. The reducer rejects a non-finite input. The reducer also
rejects any count beyond `usize::MAX`, the largest value of the size type.

Exact cancellation returns positive zero.
Categorical SxPID averaging and checked continuous PID2 explicitly reject a finite-input exact sum
that rounds beyond the finite binary64 range. Categorical $`I_{\min}`$ PID2 has no separate
post-reduction infinity branch. Its admitted four finite operands and mathematical range make such
an overflow unreachable under that call-site contract. These are different assurance arguments.
**[R,B,E]**

The equal-width quantizer now constructs finite monotone edges across extreme ranges. The
quantizer reports nominal and finite-map-reachable joint cardinalities as `Option<u128>` values.
The quantizer reports the observed joint cardinality as `usize`. An optional numeric value is
present only when the relevant product fits in `u128`. `None` denotes overflow of that optional
product. Map reachability is not population support.

Bounded investigations did not justify these changes:

- Changing pointwise Sx Möbius reduction.
- Changing three-source $`I_{\min}`$ reduction.

These are bounded executable nonfindings, not counterexamples. **[B,E,O]**

The repository also rejected an order-dependent fast mode as policy-incompatible. **[O]**

**Cost and use.** For $`n`$ operands, reduction is $`O(nL)`$ with fixed $`L=34`$. The resource envelope
charges at most $`2L`$ limb visits per accepted add and $`4L`$ visits for finalization. Two Sx component
accumulators per lattice node require about:

- 4,416 bytes for two sources.
- 19,872 bytes for three sources.
- 183,264 bytes for four sources.

These amounts exclude other structures. Suitable uses include reproducible channel ordering,
exact reachability diagnostics, and resource preflight. The assurance is not a portable latency or
estimator-error theorem.

**Read next.** [`NUMERICAL_ASSURANCE.md`](../NUMERICAL_ASSURANCE.md) gives every arithmetic derivation,
call-site boundary, retained witness, rejected transfer, resource bound, and application example.
The checked [PDF](../output/pdf/numerical-assurance.pdf) is the human-readable projection of that
canonical Markdown. It adds no claim or evidence beyond the source and its cited artifacts.

### 5.3 KSG positive-integer harmonic arithmetic

**Which step failed?** Revision 4 concerns an arithmetic identity and its checks. The integration procedure is separate. Its final records `decision-v4.md` and `evidence-matrix-v4.md` are absent. Version 12 names a particular later attempt to qualify the work. Its checked repository revision is

```text
01466e88b0550333c2718f1716289e9642e30dc6
```

The required hosted checks failed. The procedure therefore issued no record of qualification and did not decide the remaining local condition. This particular attempt is closed. It does not settle a new attempt or change the arithmetic below.

**Why only harmonic numbers remain.** Let $`\psi`$ be the digamma function, the logarithmic derivative of the gamma function. Let $`\gamma`$ be the Euler–Mascheroni constant. Here $`H_j`$ denotes the harmonic number of index $`j`$, not entropy. Set $`H_0=0`$ and $`H_j=\sum_{r=1}^j1/r`$ for every positive integer $`j`$. For any positive integer $`m`$, the [Digital Library of Mathematical Functions, equation 5.4.14](https://dlmf.nist.gov/5.4.E14), gives $`\psi(m)=H_{m-1}-\gamma`$.

Here $`n`$ denotes sample size and $`k`$ a neighbour rank. The positive integer arguments $`x,y`$ come from the two counts with their stated offsets in the estimator. Let $`T`$ denote the arithmetic combination below and $`D=H_{n-1}-H_{k-1}`$ the proposed maximum absolute value. The letter $`T`$ in this calculation does not denote a target.

The theorem has these conditions:

- $`n\ge2`$.
- $`1\le k<n`$.
- $`k\le x,y\le n`$.
- Coefficient pattern $`(+1,+1,-1,-1)`$.
- The published positive-integer identity is supplied as a typed premise at all four arguments.

Under these conditions, the arithmetic term satisfies:

```math
T=\psi(k)+\psi(n)-\psi(x)-\psi(y)
=H_{k-1}+H_{n-1}-H_{x-1}-H_{y-1},
\qquad
-D\le T\le D.
```

The two positive and two negative terms cancel all four copies of $`\gamma`$. Each subtracted harmonic number lies between $`H_{k-1}`$ and $`H_{n-1}`$. Choosing $`x=y=k`$ gives $`D`$. Choosing $`x=y=n`$ gives $`-D`$. Thus the bound is sharp on the rectangular arithmetic domain. Neighbour
geometry need not fully realize that domain. A stronger $`x+y\le n+k`$ route remains an unpromoted
conditional source lemma. **[P,R,O]**

**Evidence and limits.** The packet has 19 scoped Lean theorems and 4 conditional Z3 obligations. The
packet also has bounded 8,198-row modular/enclosure/compiled evidence. Routes share the analytic
premise and human statement choices.

A nonzero integer multiple of a prime has remainder zero on division by that prime. The rejected prime gave this ambiguity in the tested cases. Other primes provide extra checks. They still share the formula and do not supply independent proofs.

Nothing here proves:

- Rust refinement.
- Neighbor geometry.
- KSG consistency.
- Ehrlich validity.
- PID atoms. **[X,B,E,O]**

**Cost and use.** A shifted harmonic table costs $`O(n)`$ setup/storage and gives $`O(1)`$ eligible local
terms. The table supplies reference answers for repeated arithmetic tests. The table is not a new estimator, speed
guarantee, support theorem, or calibration result.

**Read next.** [`revision-index.md`](../claims/KSG-INTEGER-HARMONIC-001/revision-index.md),
[`claim-v4.md`](../claims/KSG-INTEGER-HARMONIC-001/claim-v4.md),
[`formal-assurance-v4.md`](../claims/KSG-INTEGER-HARMONIC-001/formal-assurance-v4.md), and
[`integration-disposition-v4.md`](../claims/KSG-INTEGER-HARMONIC-001/integration-disposition-v4.md).
The current route boundary is the [composite-v12 terminal
record](../audit/evidence/ksg-rev4-m1a-composite-v12-boundary-2026-08-23.md). The existing
`ksg-m1a-composite-*` PDFs are process/boundary packets, not a self-contained math paper.

[Previous · 4](foundations-4.md) · [Foundations](../MATHEMATICAL_FOUNDATIONS_2026_11.md) · [Full PDF](../output/pdf/mathematical-foundations-reader.pdf) · [Next · 6](foundations-6.md)
