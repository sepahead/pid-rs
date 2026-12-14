# Can an interval certify a three-source information value?

Sepehr Mahmoudian · 12 December 2026 · Evidence checks revised 14 December 2026

Use the [printed derivation](../../../output/pdf/mathematical-results-guide-current.pdf),
[dependency diagram](DEPENDENCIES.md) and [exact statements](STATEMENTS.txt)
together. The question is whether every accepted **typed** report contains
all the correct values and signs. Lean proves this implication and constructs
a passing report for every accepted count input. This check is useful when
large signed terms almost cancel. A direct rational product suffices if
only the sign matters.

## Mathematical object and assumptions

A source supplies a categorical label. The target is the label to explain.
A group matches if all its sources agree with the reference row.
A rule matches if any of its groups matches. The 18 rules are the nonempty
families of nonempty groups in which no group contains another.
[Makkeh, Gutknecht and Wibral, revision 5, equations 6, 13–15 and 17](https://arxiv.org/pdf/2002.03356v5)
define the categorical measure. An atom is the remainder after subtracting
the contributions of all strictly lower rules. Natural logarithms give nats.
A table gives relative frequencies. The result requires no sampling model.
It concerns neither continuous variables nor recovery under a fault.

For the total count $N$, row count $c$, match count $U$, target count $B$ and
joint count $V$, we have $0<c\le V\le U\le N$ and $V\le B\le N$. The informative,
misinformative and signed factors are $N/U$, $B/V$ and $NV/(UB)$.
The original [decoded proof](../sxpid3-decoded-real-means/README.md)
connects each of the 108 products to its count-weighted real mean.
Read each rule once for each component and layer. Positions 0–53 are
cumulative, 54–107 atoms. Within each layer use 18 informative, 18
misinformative and 18 signed positions in the original mask order.
No clamp is applied.

**Independent formula.** [Layers](Layers.lean) starts at one and divides
each cumulative product by the previous products strictly below it.
The height is eight minus the number of accepted match patterns.
A predecessor accepts more patterns. The empty pattern fails and the
full pattern succeeds. Induction therefore gives the unique positive
solution in seven passes. [Word](Word.lean) identifies the product over
this set with the old row and uses the existing recovery identity.
[Additive](Additive.lean) takes logs and divides by the positive total.
The calculation in [Decoded](Decoded.lean) uses no inverse coefficients
in its definition. The proof of equivalence uses the older theorem.
Both share the registry and the event counts.

The [finite control](basis.py) applies the recurrence to each unit vector
of length 18. It reads the 129 order and 65 inverse terms only after
forming the matrix. At six passes the top row, bottom column differs
by minus 48. At seven passes all 324 entries agree. These inputs are
algebraic probes. No physical distribution is assumed to realize them.

**Arithmetic.** For a positive rational product $Q$ and a positive
integer $N$, [Intervals](Intervals.lean) encloses $\ln(Q)/N$ for every
nonnegative integer precision $p$. At $Q=1$ the endpoints are zero.
For example $Q=9/16$ gives the reduced ratio $9/8$ with exponent $-1$.
Subtract the **upper** bound on the logarithm of two when forming the
lower bound. [Raw](Raw.lean) checks this reversal. The [classical series](https://dlmf.nist.gov/4.6.E4)
and the [fixed-endpoint proof](attempt-03.txt) refer to half a logarithm.
[Inner](Inner.lean) doubles it. [Peak](Peak.lean) proves that the largest
scaled omitted tail over all inner precisions is $\ln 2-2/3$.
The maximum occurs only at inner precision zero and argument one third,
outside the actual schedule.

**Why the width is bounded.** There are at most 1,024 occupied rows.
The absolute log of any single factor is at most $\ln(N/c)$. The inverse
has at most eight signed terms per row. The inequality $\ln x\le x-1$
at $x=N/(1024c)$ gives

$$
 c\ln(N/c)\le c(10\ln 2-1)+N/1024.
$$

Sum over rows, use $\sum c=N$, then multiply by eight. Thus
$|\ln Q|\le80N\ln 2$ and the binary exponent has magnitude at most $80N$.
At inner precision $b=p+24$, the number of terms is $J=\lceil b/3\rceil+1$.
[PowerGap](PowerGap.lean) bounds the power gap by two integers and the
sum gap including the tail unit by $2J+1$. For $0\le p\le2048$ this is
at most 1,385. Hence the combined gap before the last division is at most
$1385(1+80N)<2^{24}N$. Outward rounding gives a width of at most two
steps of size $2^{-p}$ nats. Enlarging both ends of a true same-grid
interval by one step therefore covers the entire computed interval.
The final width and format checks still apply.

**Report.** In [Report](Report.lean), an item contains a positive product
to check, a sign and two rational endpoints. The check compares the
product with the reconstructed one, determines the sign by comparison
with one and requires ordered endpoints at most $2^{-160}$ nats apart.
At least one of 256, 384, 512, 768, 1024, 1536 and 2048 bits must give
a contained interval for each item. Full containment is necessary for
this test. Mere overlap could omit the true value. [Complete](Complete.lean)
constructs a report at 256 bits because two steps already meet the width
limit. It also proves rejection of an invalid input or wrong product.
[Controls](Controls.lean) instantiates two original valid tables.

The original file checker also checks masks, bindings, encoding and
resources. For example, an upper endpoint one third of the width limit
is a rational number but has no finite binary expansion. A zero lower
endpoint and that upper endpoint pass the typed check for a product of
one with sign zero. The same spelling cannot pass a dyadic format.
A true interval can also be too narrow for the seven tests.
The [original negative cases](../../research/signed-log-certificate-enclosure/EXPOSITION.md)
remain. A separate solver, source interpretation, report parser, resource
checks, compiled Rust and Python correspondence and human adjudication
remain outside this proof. All five [certificate programmes](../../../claims/SX-CERTIFIED-AVERAGED-PID3-001/decision.md)
retain their decisions.

## Reproduce the check

Use Python 3.11 or later, stock Lean 4.34.1 on arm64 macOS or x86-64
Linux and a fresh checkout of Mathlib at
`d13f23b723b8a846827a245b89c10fc7d3f11612`. Use the original release
binaries. Set `BIN` to their directory and `LIB` to the Mathlib root.
Set `OUT` to a path that does not exist. Use the repository root.

```sh
export PATH="$BIN:$PATH"
(cd "$LIB" && lake exe cache get --cache-from=master Mathlib.Analysis.SpecialFunctions.Log.Deriv)
field=audit/formal/sxpid3-count-intervals
python3 -I -S -B "$field/self_test.py"
python3 -O -I -S -B "$field/self_test.py"
python3 -I -S -B "$field/replay.py" --bin "$BIN" --library "$LIB" --out "$OUT"
cmp "$field/terms.json" "$OUT/terms.json"
python3 -I -S -B "$field/basis.py" "$OUT/source"
python3 -O -I -S -B "$field/replay.py" --bin "$BIN" --library "$LIB" --out "$OUT.opt"
cmp "$OUT/terms.json" "$OUT.opt/terms.json"
python3 -O -I -S -B "$field/basis.py" "$OUT.opt/source"
python3 -I -S -B "$field/map.py" | cmp - "$field/DEPENDENCIES.md"
python3 -O -I -S -B "$field/map.py" | cmp - "$field/DEPENDENCIES.md"
```

The replay checks the original 10,823 compiled input files for the
derivative import. An expanded local cache can fail this identity test.
It reconstructs the original 25 count modules and two real modules.
It renames colliding imports in the two [integer models](../../research/signed-log-certificate-enclosure/EXPOSITION.md)
and the [odd-power model](../real-log-odd-tail/README.md).
The [input list](INPUTS.sha256) binds the resulting 24 sources of the
reviewed proposal. The checker compares all 41 printed types and axiom
lists. It rejects the reversed half-argument control. It sends the
combined imports of `Controls` through `leanchecker --fresh`.
The [four false report claims](Rejected.lean.txt) must each fail with
the specified type mismatch. The test first proves that the item
with a wrong sign, displaced interval, excessive width or wrong product
is rejected. It then tries to use that rejection as a proof of acceptance.
An import error, timeout or failure to compute is insufficient.
The replay also compares the proof records with their reviewed hashes.

There are two distinct trust settings in this check. The
[stock checker](https://github.com/leanprover/lean4/blob/v4.34.1/src/lean/LeanChecker.lean)
calls the [empty environment constructor](https://github.com/leanprover/lean4/blob/v4.34.1/src/lean/Lean/Environment.lean)
with its default trust level zero for fresh kernel replay.
The checker replays eligible declarations in this empty environment,
admits axioms and skips unsafe and partial declarations.
[Terms](Terms.lean) rejects either kind of declaration in the inspected
dependencies. It compares two axiom scans and records the complete
type and proof expressions in the output directory. [Term records](terms.json)
give their hashes, node counts and dependencies among the 41 statements.
All 41 use propositional extensionality, classical choice and quotient
soundness. The separate term reader observes import trust level 1,025. That number is not a proof check. The stock
kernel, imports, dependency loader, operating system and hardware are
trusted. Matching hashes check byte identity, subject to collision
resistance. This isolated study leaves the 4.33 project baseline unchanged.

## Checking the evidence readers

How can a check pass for the wrong reason? At revision
`0bac3cd9defb22b41a77a8042d791a23f8fcbdc0` the standalone matrix
calculation ignored an entry in column 18. Valid columns run from 0 to 17.
It also accepted the number 1 for a Boolean sign and a pair of canceling terms.
The dependency diagram survived a duplicate field. The last Python comparison
in the replay treated the number 852.0 as the integer 852. These were errors
in the readers. The complete workflow also checked source hashes and
compared the regenerated proof file byte for byte. The altered node count
fails that comparison. No altered proof was found in the published files.

The [revised basis calculation](basis.py) enumerates all 18 families,
checks the ordered signs and columns, and still compares all 324 entries
of each matrix. At six rounds the only difference from seven is −48 at
row 6, column 16. The [record reader](receipt.py) rejects duplicate fields,
wrong types, changed bytes, missing ancestors and changes of declaration
order. The 43 displayed arrows recover all 242 recorded prerequisite pairs
among the 41 selected statements. The graph omits other declarations.
The 92,208 nodes sum the separate encodings of the types and proofs.
A shared expression can occur in more than one encoding.

The [replay](replay.py) requires exactly 97 commands. It checks the version,
builds 52 modules, reads 41 proofs, runs two rejection files and calls the
fresh kernel checker. The [reversed inequality](OddFalse.expected.txt)
and [four false report claims](Rejected.expected.txt) must give the complete
recorded diagnostics. Both sets of bytes match the original Linux command
digests in [run 49070749256](https://github.com/sepahead/pid-rs/actions/runs/49070749256).
The [Python tests](self_test.py) check 14 matrix, 21 graph and 32 replay
rejections, including wrong diagnostic text and a missing kernel call.
They test the readers. Only the complete replay runs Lean. The
[review record](../../research/sensor-decisions/EXTENSION.md) gives
the earlier errors and what was checked again.

## Development record

This retrospective development used prior attempts, AI assistance and
compiler feedback. It has no preregistered or blind status. The
[four registered failures](../real-log-odd-tail/HOSTED-RESULTS.md)
remain failures. Of the three additional [first](attempt-01.txt),
[second](attempt-02.txt) and [third](attempt-03.txt) drafts, the first
used an unregistered identifier. The second tried to rewrite a term
that the previous step had removed. See the [diagnostic](rejection-02.txt).
The third passed the original body grammar and the local formal check.
The derivative proof fixes the endpoint while differentiating.
Replacing the fixed denominator with the running one would change the
derivative. The source checks do not imply admission to the closed study.

Other development failures involved the ordering of two divisions,
an unexpanded function application, unused tactic steps and variables,
an integer cast and a line break parsed as subtraction. The first
assembly script also renamed a Mathlib import. The frozen source hash
rejected it. The corrected script renames only the local modules.
Plain reduction stalled on rational controls. Kernel reduction discharged
them. No unrestricted transcript or compute-matched selection record
is available. The [review](../../research/sensor-decisions/REVIEW.md)
records the alternatives and dissent.

## Rust implementation and computational cost

The stable `pid_core::stable::categorical::discrete_sxpid3_averaged`
function requires no optional feature. It accepts three aligned source
matrices and a target matrix with one observation per row.
Its floating-point outputs differ in type from this exact model.
For $r$ distinct rows a direct offline reference can use $18r^2$
rule tests and one table of counts. Caching two successive layers takes
two vectors of length 18 per component. Each logarithm needs at most
two series of $J$ terms. Integer sizes depend on the counts. No production
resource, runtime, statistical or error guarantee follows from proof time.

Cite Sepehr Mahmoudian, *Can an interval certify a three-source information
value?* (2026), with the exact repository revision and the defining paper.
See [software citation](../../../CITATION.cff).
