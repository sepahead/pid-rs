# Can we trust the label and sign of a very small number?

26 December 2026. [Worked derivation](../README.md) ·
[Printed report](../../../../output/pdf/categorical-decoded-inversion.pdf) ·
[Input and replay](../REPLAY.md) · [Earlier failed checks](ATTEMPTS.md)

A sensor study returns a small negative contribution. Is it really
negative in the observed counts? Is the label the right one?
The label, the sign on this table and the inference to a new sample are
three separate questions. The first two admit exact checks. The third
requires a sampling design.

## Correction and evidence

**C5-1. Equal totals need not give equal contributions.**
The example in the guide at
[eaebe63](https://github.com/sepahead/pid-rs/commit/eaebe639bbfa66f07638b8198255fddb61465255)
still had a misleading contrast on printed page 49 at
[9ccb358](https://github.com/sepahead/pid-rs/blob/9ccb3580bcafa63f6982a08f8669efddb6b0585a/MATHEMATICAL_RESULTS_GUIDE_CURRENT.md).
It contrasted the cumulative value for source 2 alone with its own
atom, a contribution left after subtracting all lower contributions.
In this example they are **equal**. Requiring both sources 1 and 2
has the *same cumulative value* but a *zero atom*. The original four
count files, product lists and identities do not change. The
[explanation](../README.md#when-does-the-cumulative-value-equal-the-atom)
now derives both cases. Read the logical order on every possible
match pattern, even when two rules agree on the observed rows.
The figure now shows both stages. The root reader guide, results guide,
article and their numerical examples use the same positions.

**C5-2. Distinguish the four counts.** There are 18 signed atoms for
three sources. The report also gives the two separate components and
the cumulative stage. It therefore has 108 entries, all fixed by
the 36 cumulative component values. For four sources 168 includes
two constant answers. The general Rust implementation uses the
remaining 166 rules. The 108-entry theorem is about **three** sources.
The same format would need 996 positions for four. That observation
does not extend the proof.

**C5-3. A common absolute cutoff can erase a real sign.**
The [small example](SMALL.md) uses a constant first source and
the rule “2 or 3”. Its only strict predecessor accepts “1 or 2 or 3”.
The signed mean is the natural logarithm of $9/16$ divided by
the total count. Adding a group with unchanged target proportions
dilutes the mean without changing this product. On the specified
large table it is about $-1.918\times10^{-18}$ nats. Compare the
[measured roundoff at zero](residue.json) for “2 and 3” on a
*different*, three-observation table. Its magnitude exceeds
$4\times10^{-17}$ nats. There is no common absolute cutoff that both
removes this error and preserves the smaller true value, even if the
latter were computed exactly. No claim concerns all sizes or all
rule-specific procedures.

The [reader comparison](small.py) checked all 18 cumulative and 18
atomic signed products at four multiplicities against the original
products, in both interpreter modes. These are exact constructions,
not repeated measurements. There is a reason for the equality of all
36 products in this construction. A rule which can match on source
1 alone matches everyone. For every other rule, old and new triples
cannot match across groups. Within a group the target proportions
used in each prior are unchanged. The new group always gives a factor
of one. Inversion then preserves each original signed product.

**Do the controls detect the intended mistake?** The first two matches
for “2 or 3” each have target fraction one half. Replacing **or** with
**and** in the original three rows changes the cumulative product to
$27/4$ and the atom product to $4/3$. For “2 or (1 and 3)” the
cumulative product is $9/16$ but the atom product is one. Skipping
inversion fails there. For seven added blocks of three, change one
added target from 1 to 0. The number of ones falls from 16 to 15
out of 24. The source matches do not change. The signed product becomes

$$
 (4/5)^2(8/9)(64/63)^8(104/105)^{13}.
$$

The first two ratios use $(1/2)/(15/24)$. The third uses
$(1/3)/(9/24)$. The final two are $(8/21)/(9/24)$ and
$(13/21)/(15/24)$. This product lies strictly between $9/16$ and
one. A sign-only test would miss the change. The [four cases and
altered value](small.json) retain the input identities and exact result.

## Attribution and scope

The definition comes from Makkeh, Gutknecht and Wibral,
[Introducing a differentiable measure of pointwise shared information](https://arxiv.org/pdf/2002.03356v5),
equations 6, 13–15 and 17. The source-rule count is prior work.
See Gutknecht, Wibral and Makkeh, [Bits and pieces](https://arxiv.org/abs/2008.09535v2),
definition 1 and table 3. The algebra of inversion predates these
applications. The project supplies the specified count reader, exact
product and sign arguments, implementation and checks. No change of
measure or claim of scientific priority follows. See the [fixed inputs
and selection rule](PLAN.md) and [proof scope](../../../formal/sxpid3-decoded-real-means/README.md).

The inputs are counts on a finite support, ordered sources followed
by one categorical target. We use occupied rows only. A matching
event includes its query. It counts a matching row once regardless
of the number of groups it satisfies. There is no continuous density,
independent-sample assumption, trained learner, new human observation
or real-time latency measurement. The numerical references use nats.
A negative signed atom compares the magnitudes of its two parts.
It does not count how many individual observations mislead.

## Exact and numerical observations

The [integer calculation](reference.py) enumerated all truth tables for
two, three and four bits. It compared each family of minimal yes
patterns with incomparable groups enumerated separately. There are
$4^2+18^2+166^2=27{,}896$ ordered pairs of admissible rules. For each
pair compare inclusion of yes sets with implication between groups.
For a row with yes set $A$ and a column with yes set $B$, the
incidence entry is one precisely when $A\subseteq B$.
A second inverse candidate has entry zero unless $A\subseteq B$ and
no two distinct patterns in $B\setminus A$ contain each other.
Otherwise it is $(-1)^{|B\setminus A|}$. Both matrix products with
the incidence matrix gave the identity on the complete basis. This
supplies finite verification of the candidate formula here.

| Sources | All tables | Monotone | Admissible | Forward nonzeros | Inverse nonzeros | Simultaneous passes |
|---:|---:|---:|---:|---:|---:|---:|
| 2 | 16 | 6 | 4 | 9 | 9 | 3 |
| 3 | 256 | 20 | 18 | 129 | 65 | 7 |
| 4 | 65,536 | 168 | 166 | 7,246 | 1,417 | 15 |

The [matrix results](matrices.json) include the previous-pass counterexample.
The input with only the bottom cumulative coordinate equal to one is
a column test of a linear map. It need not be a valid information
decomposition. The three differences at the top are −2, −48 and
−1,680,384. A topological order can use a finished lower row at once.

**Rust comparisons.** Use the exact source revision in [the plan](PLAN.md).
In an exported copy [launch.py](launch.py) adds only two test modules,
[observe.rs](observe.rs) and [probe.rs](probe.rs). They exercise the
ordinary algorithms and the otherwise private linear transformations.
Use the default categorical features. No production function changes.
A single selected test per build ran. The other 143 library tests were
filtered by this command. General calculations at two, three and four
sources and specialised calculations at two and three give 210 basis
columns and five additional signed mixtures. Match rules by the
*groups* they represent. The compiled and formal lists are not in the
same order.

At most three observations per table make all positive counts products
of powers of two and three. Recording their exponents preserves exact
ratios including reciprocals. Compare with one by exact arithmetic.
The [trace reader](check.py) also compares the numbers with decimal
logarithms at 72 significant digits converted to binary64. The
absolute tolerance is $10^{-12}$ nats. The maximum absolute difference
from this rounded reference was $2.220446049250313\times10^{-16}$ nats.
The comparison includes cumulative values reconstructed by adding
returned atoms. It is not a directed error bound.

| General path | Tables including additional examples | Signed mean atoms | Exact zeros | Negative at zero | Positive at zero |
|---:|---:|---:|---:|---:|---:|
| 2 | 134 | 536 | 347 | 36 | 12 |
| 3 | 646 | 11,628 | 10,243 | 839 | 333 |
| 4 | 3,158 | 524,228 | 515,627 | 8,202 | 4,962 |

No nonzero signed atom had an incorrect sign on these cases.
An absolute error this small still permits an incorrect sign for
a different input. There were 18,591 nonzero residues among 1,536,095
exactly zero *local* four-source atoms. Do not mix this denominator
with the mean counts. [All five paths, local and mean, both stages,
and 15 deliberate faults](observations.json) · [Selected trace](residue.py)

## What ran and what it establishes

Use [the commands](../REPLAY.md). These are deterministic replays
or retrospective tests. Failure in one route does not erase the
observations of another. It does prevent a pass for the failing route.
[The failed sources and message](ATTEMPTS.md) preserve the distinctions.

| Check on 26 December | Actual result and boundary |
|---|---|
| Integer enumeration | The first attempt failed on text encoding. The corrected calculation completed in both Python modes with identical output. All basis columns, inverse identities, order entries, four input cases and deliberate changes to rules and coefficients were checked. |
| Rust 1.99.1, Apple Silicon | The first launch exported no usable files. The root export then completed with the locked dependencies. Both selected tests exited zero. Each trace had 106,887,858 bytes. The two traces were identical. The trace reader in both Python modes gave the same summary on both traces. The 15 controls use changed inputs from the two-source blocks and a malformed three-source label. The positive tests cover all five paths. |
| Seven statements for rational products | Two fresh sets of 24 prerequisites. Each of the two interpreter modes recorded 19 native outcomes, 38 streams, four compiled modules and seven statement and proof records. Both matched the original observations, including the 1,596 expression nodes. |
| Six mathematical statements for real means | The first combined reader rejected the supplied directory layout. The repeat rebuilt the preceding chain and provided exactly 25 original objects. Each new Darwin result matched the six declarations, 4,525 nodes and 15 commands. Both modes also rejected the 65 specified alterations to the existing records. No new Linux execution is claimed. |
| [Intervals](../../../formal/sxpid3-count-intervals/README.md) | Read the entire dependency map and compare the graph with the terms. Both fresh runs completed 97 commands each. Each checked 41 typed statements, the reversed inequality at argument one half, four false report claims and the two matrix products. Both matched the recorded graph. The real-valued check works on typed reports. It does not prove that the bytes of an arbitrary interval report become those objects in Rust. |
| [Original guards and positions](POSITIONS.md) | The four list checks cover 432 numerical values. A changed guard for atom 91 failed at its own line. The first attempted negative kernel test got stuck at 91. This was an unsuccessful test. No result for the planned 92 control follows from that run. |
| [Revised check](NEGATIONS.md) | Each interpreter mode compiled the five closed equalities and two explicit inequalities using `decide +kernel`. Reusing the right equality at each of the two wrong products gave a type mismatch at the expected declaration, label and position. Both completed a fresh replay. |
| [Labelled files](FILES.md) | Each mode compiled four further modules. Each uses actual input byte literals and the 108 expected records. Four success equations, four failures after adding a line feed, one inequality after swapping equally valued positions 37 and 38. The original equation also failed at the swapped conclusion. Changing a label or a factor failed the independent comparison with the earlier lists. |
| [Too small to keep?](SMALL.md) | Each of four counts passed two calculations. The alternative operator, constant-source and target-replacement controls had the expected distinct results. [Source for the three-row residue](residue.py) selects both the specialised and general trace records by column and rule. It returned the same three binary64 patterns in each interpreter mode and profile. |

The five supplementary modules add 16 closed tests, including
the negative propositions. They do not add 432 new theorems to
a mathematical register. Each module had the same bytes in both
modes. Each printed axiom list contained only propositional
extensionality, classical choice and quotient soundness. Only the
original minimal fixture module is imported into the checks. No extra
axiom, asynchronous external evaluator, omitted proof, partial
implementation or Rust algorithm is used to prove an equation.

**Trust.** The binary is stock Lean 4.34.1 on Apple Silicon, commit
`5045d0056413266e57c625dcd7c365b10e377c52`. The [tool hashes](POSITIONS.md)
bind both executables. The complete input lists are in the
[source manifest](../stock/prerequisite/SOURCES.json) and
[compiled object manifest](../stock/contract/PRIOR-OBJECTS.json).
A normal import loads compiled inputs. A separate fresh run imports
the requested module and sends the full loaded constants map to
replay in an empty kernel environment. The stock replay trusts axiom
declarations, skips unsafe and partial constants and compares the
generated constructors and recursors. The implementation uses
trusted low-level code to load those modules. These steps check more
than reading the names of declarations, but they assume honest
tool binaries, valid imports and the kernel. The primary-source
interpretation, the expected labels and the compiled numerical
program do not follow from the kernel.
See the exact release sources for
[the module selection](https://github.com/leanprover/lean4/blob/v4.34.1/src/LeanChecker.lean)
and [the replay](https://github.com/leanprover/lean4/blob/v4.34.1/src/Lean/Replay.lean).

**Identities.** The Rust source archive from this Git export has
SHA-256 `92bcedf6c205c207bfbafb33f8c20798c140bdff95a6a9c46f50943dd403eb35`.
The instrumentation and tool versions are fixed in the [launcher](launch.py).
The local Rust binaries produced the same trace with SHA-256
`cff35fa2930c30e2c60a13511431a5a63cd3d7a80eef1bad35d9dae09048a720`.
Hash agreement checks bytes, assuming collision resistance.
The trace is regenerated locally. Its summary, exact inputs, changed
test labels, selected numerical residue and failed checks are included.
Numerical work and supplementary declarations used CPython 3.14.6.
The seven, six and 41 statement replays used CPython 3.13.7 to run
the original checking commands. Report production used CPython 3.15.0.

| Artifact | SHA-256 |
|---|---|
| `matrices.json` | `f644a85655cb6afa514cca9cedff7ffabe69ef7efdbc72e3d0bab017ac24d0fe` |
| `observations.json` | `89e37609dc038b8e4a665676017ee4123df85f718ac99a792dec93c1b43b6141` |
| `residue.json` | `962bf09811850355983fd917f52b436ad7eee5f67522589d110bf5d2f74b446a` |
| `small.json` | `961e041599a5c3db36f8ae28e0f5095162d0035b41dbae6895374687e903f4fc` |
| 41-statement graph | `4ba68560c4201874555a58ff3231b6ead164765e17aa81e1e060ecac43057932` |
| Article, 14 pages | `9a685e09a8afe4c24be33f5529c7e53b60b44b92f44241ae036222228622fb1c` |

## Follow the selected modules into the kernel

A further question remained after the first successful checks. Would the
same command appear to pass if the requested module were absent?
The [separate plan](RECHECK.md) fixes the compiled objects and inputs.
The [new reader](recheck.py) ran the stock checker with `--verbose --fresh`
once for each of the five present modules and once with the relevant
module absent. Each present case returned zero and printed the name of
the requested module. Each absent case failed with the expected diagnostic.
Both interpreter modes gave the same output, SHA-256
`c353195aea4855e618485059ec3f9254bb76a738047ec0104a6c3f1146f6cfb0`.
The supplementary tests do not extend the quantifiers in the original
theorems. In particular a finite example cannot verify the parser for
every possible file or assert that all real inputs were rounded correctly.

The separate readings of the [small example](SMALL.md) agreed that
changing a multiplicity can change the product even when the sign stays
negative. Require the exact new product. The log of a consistently
mislabelled ratio could also look plausible. This is why the checks carry
the target, component, node, stage and order through the calculation and
include changed labels. See the [review across studies](../../../evidence/december-review-2026-12-26.md).
