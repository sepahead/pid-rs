# From categorical count files to 108 real information values

**Sepehr Mahmoudian · 1 December 2026**

This record describes the six original statements. The [12 December extension](../sxpid3-count-intervals/README.md) adds an order-only recursion and interval checks for typed reports. Its evidence is separate.

What does a signed contribution mean when the program represents it by a fraction? For three categorical sources and a categorical target, the theorem gives an exact answer for every file accepted by the mathematical reader. The logarithm of each returned fraction, divided by the observation count, equals the average of the local information values computed from the occupied outcomes. The result uses the categorical shared-exclusions measure of Makkeh, Gutknecht and Wibral. The project contribution is the proof for this count representation, its 108 labelled outputs and their exact signs. [Defining paper, equations (5)–(8) and (15)](https://doi.org/10.1103/PhysRevE.103.032149) · [Frozen full statements](CoordinateProof.template) · [Checked proof](CoordinateProof.lean)

## Inputs and meanings

A source supplies a label. A target records the label to be explained. A row is one distinct observed triple of source labels together with its target label. Its positive integer count gives the number of occurrences. The counts define the entire empirical distribution used in the theorem. They require no assumption of independent sampling. The canonical reader accepts between one and 1,024 distinct rows. It checks row order, uniqueness, token and field limits, a total count smaller than $2^{8192}$, and a maximum file size of 4,194,304 bytes. A file that fails a check returns no values. Agreement means equality of the source labels specified by a rule. The 18 rules are the nonempty families of nonempty source groups in which no group contains another. All sources in one group must match. A match on any group suffices.

Fix a row $z$ with count $c_z$ and a rule $i$. Let $N=\sum_z c_z$ be the total count, $U_i(z)$ the number of observations matching the source rule, $T(z)$ the number with the same target, and $V_i(z)$ the number matching both. Counts include multiplicity. On each occupied row $V_i(z)\ge c_z>0$. The informative factor is $q_i^+(z)=N/U_i(z)$. The misinformative factor is $q_i^-(z)=T(z)/V_i(z)$. Their quotient is the signed factor $q_i^{\mathrm{s}}(z)$. A natural logarithm converts each dimensionless factor into information measured in nats. The informative and misinformative parts describe the source exclusions before and after the target is known. A cumulative value at a rule includes the values of all lower rules. An atom is the contribution left after removing the strict lower contributions.

## Exact statement and proof

Choose any of the three components. For the cumulative value, form $Q_i=\prod_z q_i(z)^{c_z}$. Finite sums and products give

$$
  \ln(Q_i)/N=\sum_z (c_z/N)\ln q_i(z).
$$

For an atom, write $\mu_{ij}$ for entry $(i,j)$ of the inverse of the 18-rule incidence matrix. The incidence entry is one if the lower rule $j$ accepts every agreement pattern accepted by $i$. The atom product is $P_i=\prod_j Q_j^{\mu_{ij}}$. Its normalized logarithm equals $\sum_z(c_z/N)\sum_j\mu_{ij}\ln q_j(z)$. The proof takes the logarithm of each positive factor, converts integer powers to multiplication, and interchanges two finite sums. The two sides use the same previously checked inverse. The source-event counts in the real expression are defined by summing row multiplicities over the matching events. The other expression uses the value at the specified output position of the original decoder. [Real-valued definitions](CoordinateModel.lean) · [Statements and axiom lists](observed/statements-and-axioms.txt)

Each of the 18 rules has three components and two layers, cumulative and atom. This gives 108 values. Six named Lean declarations prove sample-size positivity, positivity on occupied rows, equality of the two means, the sign test, the signed atom difference, and the connection with each of the 108 returned positions. Since $N>0$, comparing a returned product with one gives the exact sign. In particular, a positive fraction below one gives a negative contribution. The signed atom in nats equals the informative atom minus the misinformative atom.

## Three observations

Take the three distinct outcomes $1011,1101,1110$, each with count one. The first three bits give the sources and the last bit gives the target. For a match on source 2 or source 3 the source counts are $2,2,3$, the target counts are $2,2,1$ and the counts matching both are $1,1,1$. The informative product is $(3/2)(3/2)(3/3)=9/4$. The misinformative product is $2\cdot2\cdot1=4$. The only strict lower rule also permits a match on the constant first source, so its two component products equal one. The signed atom product is $9/16$. Its exact empirical mean is $\ln(9/16)/3<0$ nats. A checker that compares the fraction with zero instead of one would give the wrong sign.

An unequal-weight example has two copies of $0000$ and one copy of $0101$. Require sources 1 and 2 both to match. The informative product is $(3/2)^2\,3=27/4$ and the misinformative product is one. The signed cumulative mean is $[2\ln(3/2)+\ln 3]/3$. Assigning target zero to every observation gives signed product one and mean zero. These inputs also check that the theorem applies to real decoded tables. [Three accepted tables and eleven additional controls](FixedSourceControls.lean) · [Rejected reversed sign](observed/reversed-sign.txt)

## Trust, attempts and open questions

The November run joined the two import families and checked the type of the logarithm. A separate proposal specified weighted log products, two unequal-weight examples, cumulative means and an 18-step inverse defined directly from the rule order. Its type-only preparation has no recorded hosted result. On 1 December the six proofs compiled on the first submitted source. The first observer required full declaration names. Lean printed their short names, so that observer returned an incomplete result. A second observer printed full names and checked the identical proof. It used the original Lean 4.34.1 distribution, the fixed Mathlib revision and 9,715 identified dependency files. Stock fresh checking and two dependency scans covered the named claims. The allowed axioms were propositional extensionality, classical choice and quotient soundness. The expression reader loaded imports at trust level 1,025. The fresh checker rebuilt the eligible declarations in a fresh environment. The compiler, stock kernel, compiled imports, operating system and hardware are trust assumptions. No independent human review was available. [First observer](history/first-observer/original-result.json) · [Native checks and proof identities](observed/darwin.json) · [Review questions](REVIEW.md)

A later study derives the inverse from the order and checks intervals on typed reports. Its scope excludes the report file reader and the production program. A separately encoded solver derivation also remains open. The five complete certificate programs retain their open decisions. The theorem concerns exact empirical information on three categorical sources. Continuous or mixed variables, population inference, and predictive or causal gains require other assumptions and evidence.

The Ubuntu x86-64 run rebuilt the original inputs and checked all six proofs twice. Both runs reported the same complete type and proof records as the arm64 macOS check. Each run rejected the reversed sign. Both platforms used the same compiler, mathematics library and formal statements. This is cross-platform replay with shared mathematical assumptions. [Hosted run](https://github.com/sepahead/pid-rs/actions/runs/46606711501) · [Proof identities and kernel assumptions](observed/linux.json) · [Native outputs](observed/linux-native-streams.tar.gz)

## Which evidence establishes a replay?

**Reader correction, 18 December 2026.** A pair of incomplete summaries can agree.
The previous final comparison accepted two empty lists of declarations represented
as empty objects and the same invented proof digest. The earlier observer also
accepted a Boolean expression index and a truncated negative diagnostic in isolated
reader tests. These are errors in the acceptance checks. The archived runs contain
all six declarations and the complete failed comparison.

The [current reader](evidence.py) checks the selected proof, original input
manifests and full native streams. A declaration has a name, a defining module,
a type expression and a proof expression. The two expressions have distinct roots
in one list of nodes. The six records contain 4,525 nodes in total. The reader
also checks the dependency lists, the printed propositions and the three allowed
axioms. It requires the complete type mismatch for the reversed sign. That error
is expected only in the rejected file. The original acquisition also rejects a
real logarithm in a position for a natural number. Its error message contains a
compiler recovery term. No compiled module from that failure is accepted.

Run these commands from the repository root to inspect the two archives and
to test the reader against 65 changes. The commands do not execute Lean.

```sh
python3 -I -S -B audit/formal/sxpid3-decoded-real-means/evidence.py
python3 -I -S -B -O audit/formal/sxpid3-decoded-real-means/evidence.py
python3 -I -S -B audit/formal/sxpid3-decoded-real-means/self_test.py
python3 -I -S -B -O audit/formal/sxpid3-decoded-real-means/self_test.py
```

For a new run the [driver](hosted.py) checks the original acquisition, its
53 commands and 15 stages. It runs the protected observer once per Python mode.
Each mode must have four successful compilations, four fresh checks, one rejected
sign and six complete declaration records. The driver checks the source copies,
the compiled files, the command lines and the actual streams before it writes a
successful conclusion. The [original observer](verify.py) alone does not establish
this stronger comparison. An archive comparison cannot establish that a fresh
process ran. The live check assumes a trusted runner, comparison code and inputs.
No check here establishes correspondence to a compiled Rust routine.

The 18 December macOS runs used the 25 rebuilt original modules. Their
[ordinary](replay-20261218/darwin-ordinary.json) and
[optimized](replay-20261218/darwin-optimized.json) receipts each contain
15 command results. The native streams matched the original macOS archive
byte for byte. The reader reuses that one copy for both receipts. This is
a repeat with shared sources, kernel and library.

## Reproduce the formal check

On x86-64 Ubuntu with Git, curl, tar, zstd and Python 3.11 or later, give the checker a new directory. It obtains the official compiler and the pinned dependency files, rebuilds the original 25 Lean modules, and runs the arithmetic, type and kernel checks before examining the six proofs. Allow one CPU, at most four GiB for the measured process group, and sufficient space for the dependencies. Each run retains native output. Use the repository root as the working directory.

```sh
mkdir three-source-verification
python3 -I -S -B audit/formal/sxpid3-decoded-real-means/hosted.py --root three-source-verification
```

## Rust implementation and computational cost

The mathematical reader and these six declarations are Lean objects. The public categorical APIs compute empirical shared exclusions in floating-point nats. The exact byte-to-108-result certificate has no public Rust API or feature gate. For $K$ occupied rows the direct reference count scan compares all pairs for each of 18 fixed rules. This costs $O(18K^2)$ row comparisons at fixed label width. A streamed implementation can keep the $K$ rows and one row of 18 counters in memory. Keeping every row's counts takes $O(18K)$ counters. Exact product arithmetic also depends on the bit lengths of the counts, powers and products. No estimator runtime or online deadline was measured. Exact comparison with one can serve as a regression reference near cancellation. It gives no sampling uncertainty bound or guarantee about a floating-point routine.

Cite Sepehr Mahmoudian, *From categorical count files to 108 real information values* (2026), with the exact repository commit or release. Cite the defining paper separately.

[Software citation](../../../CITATION.cff) · [Original rational proof and printed example](../../research/categorical-decoded-inversion/README.md) · [Current certificate decision](../../../claims/SX-CERTIFIED-AVERAGED-PID3-001/evidence-adjudication-index.md)
