# Can we check what an extra sensor is worth?

Sepehr Mahmoudian · 26 December 2026. Cite the exact commit and the
[software](../../../CITATION.cff). The [mathematical guide](../../../MATHEMATICAL_RESULTS_GUIDE_CURRENT.md)
gives the calculations. The [printed version](../../../output/pdf/mathematical-results-guide-current.pdf)
includes the assumptions and examples.

A backup sends the same correct bit as the first sensor. Does it help?
Suppose zero and one are equally probable. With no signal, the best
forecast assigns each a probability of one half. Log loss means minus
the natural logarithm of the probability assigned to the true outcome.
It falls from $\ln 2$ to zero nats when a sensor reports the bit.

- With both signals always present, buying the second saves **zero**.
- Suppose both sensors work together half the time and both fail
  otherwise. Each works half the time. The second still saves **zero**.
- Suppose instead that they work independently, each half the time.
  The second alone works in one quarter of cases. It saves **$(\ln 2)/4$**
  nats on average. In all three cases the delivery pattern is observed
  and independent of the bit.

The [formal examples](extensions/MaskChecks.lean) check these cases.
Ordinary counting answers this question. The [availability result J5](../../../README.md#is-a-backup-worth-buying)
also tells us which combinations of several sensors enter the answer.
Here J5 is a row in the [statement register](../result-map/SCOPE.md).
The [declaration index](../result-map/USES.md) locates the actual formal
statement, its use, a changed use and the diagnostic. A letter beside
a title cannot tell us whether the full argument is formal.

## What was already known?

For categorical partial information decomposition (PID), [Makkeh, Gutknecht and Wibral](https://arxiv.org/abs/2002.03356v5)
define a pooled event for an observed input. An earlier case belongs
to the event if it matches all the readings in **at least one**
specified group. Count a case once, including a match on several
groups. See equations (6)–(8), (13) and (15) and Appendix A.
We use natural logarithms and nats. The paper also gives the target
chain rule and separates the two nonnegative components. Their
difference can have either sign. No result here assumes the same
functional for a continuous input or for another PID.

The minimum expected log loss is the entropy of the relevant target
law. The saving from observing another variable is conditional mutual
information. These are classical identities. The project gives
explicit finite proofs, a calculation for a report that allows
replacement faults, and a decomposition for visible outages. We also
test what fails if we change the event. The chain rule and the order
of source groups matter because a forecast can be evaluated at the
wrong event even when all its terms add up.

## What did we prove?

1. [Order](SourceOrder.lean) and [inversion](OrderSum.lean).
   Encode each group by the set of fields it needs. A collection of
   groups gives a logical rule for a match. Remove a group if a smaller
   one is sufficient. No two retained groups contain one another.
   Implication on all Boolean patterns is equivalent to the corresponding
   reversed order of these collections. For observed events the converse
   needs enough patterns. If two sensors are copies, the pattern
   “first matches and second differs” cannot occur. On that restricted
   domain their rules can agree. Inverting the sums on a finite order
   gives a unique set of contributions, called atoms. This uses finite
   addition, subtraction and linearity.
2. [Forecasts](Decision.lean). Sum over the possible states of one
   finite experiment. A true distribution assigns masses $p_y$ to
   the target values $y$. For a forecast with masses $q_y$, require
   $q_y>0$ whenever $p_y>0$. Then subtracting the loss under $p$
   from that under $q$ gives $\sum_{y:p_y>0}p_y\ln(p_y/q_y)$.
   This is nonnegative, with equality only if the two distributions
   agree. Apply the result separately at each possible observation
   and average. With a fair bit and a forecast that assigns zero to
   one outcome the loss is infinite. Lean's real logarithm and division
   have defined values at zero. Dropping the support condition can
   therefore give a finite, negative value in that encoding.
3. [Replacements](../fault-tolerant-shared-exclusions/lean/FaultTolerantInformation.lean)
   and [scores](FaultScore.lean). For $n>0$ fields and a limit
   $0\le f<n$ on replacements, allow every group with $n-f$ fields.
   Matching at least one group means matching at least $n-f$ fields,
   hence differing on at most $f$. An allowed report keeps the actual
   input among the possibilities. The conditional forecast from that
   pool is normalized. Scoring it at a supported input gives a log
   gain relative to the prior. Subtract this gain from the gain of
   the full clean observation and average to obtain the clean excess
   loss. This does not give a probability distribution of faults.
   The [office test](../fault-tolerant-shared-exclusions/EXPOSITION.md)
   specifies those probabilities separately.
4. [Components](extensions/Components.lean) and [two targets](extensions/TargetChain.lean).
   For the same event, subtract the value based on its probability
   conditional on the target from that based on its marginal probability.
   Inverting before or after this subtraction gives the same signed atoms.
   An unchanged input law preserves the informative terms. For two
   successive target values, split the ratio into a first-target
   ratio and a second ratio conditional on the first. The logarithm
   gives a sum. Average only on supported rows. Copying a fair target
   twice shows why two unconditional gains would double count it.
5. [Delivery](Availability.lean), [any number of sources](extensions/AvailabilityOrder.lean)
   and [the two-source case](extensions/PairOrder.lean).
   Average over the possible sets of delivered readings. Compare with
   the same experiment after hiding one reading. Keep the delivery
   indicators visible on both sides. If the set is independent of the
   complete data, each atom gets the probability that a whole group
   is available before hiding the reading and none is available after.
   If a failure already reveals the target, the indicators change the
   conditional law. The independent-delivery calculation can then be
   wrong.

## A wrong event that still gives the right sum

Take two independent fair bits. The target is one when they differ.
At input $(0,0)$ the prior probability of target zero is $1/2$.
Matching either bit retains $(0,0),(0,1),(1,0)$. Only the first has
target zero. The ratio to the prior is $(1/3)/(1/2)=2/3$.
Matching both bits retains only $(0,0)$. The ratio becomes
$1/(1/2)=2$. The sign of the log gain reverses.

The [changed event](extensions/development/Intersection.lean.txt) still
compiles in two modules. The sum identity accepts any consistently
substituted shared value. The next check reconstructs the event from
the source groups. It rejects the substitution at both the ordinary
mass and the mass with a specified target. See the [actual diagnostics](extensions/development/PairOrder.txt).
A test of the sum alone would miss this error. The unchanged program
uses the union. This experiment changed a separate copy of the proof.

## How much formal evidence is there?

Lean is a proof assistant. A declaration gives a name to an object such
as a definition or theorem. Many declarations can support one printed
statement. The entries below count distinct names in the three local
lists. They exclude the imported general mathematics library. The
first group includes 12 theorems from the earlier fault model.

| Group | Named entries | Of these, theorems | Successful direct uses | Changed uses rejected |
|---|---:|---:|---:|---:|
| [Events and decisions](baseline/index.json) | 165 | 98 | 19 | 19 |
| [Components and delivery](extensions/baseline/index.json) | 102 | 68 | 17 | 17 |
| [Integrals and bounds](../component-bounds/baseline/index.json) | 301 | 227 | 43 | 43 |
| Combined | 568 | 393 | 79 | 79 |

The examples have no retained theorem names. The compiler checks the
uses. A failed use means that the specified proof no longer gives the
requested type. A weaker inequality can still be true. In contrast,
an actual counterexample gives admissible values where the proposed
conclusion is false. Read the [limits by statement](../result-map/SCOPE.md)
before attributing a proof to a title.

The first two groups cover the decisions above. The third connects
[the order to the integral](../component-bounds/BoxIntegral.lean)
and studies [accuracy for small contributions](../component-bounds/README.md).
The [23 selected titles](../result-map/USES.md) supported by these groups
are A1–A15, G3, G4, G9 and J1–J5. The 98 theorem entries in the first
group happen to equal the **number of titles in the entire register**.
Those are different counts.

The programs Z3 and cvc5 check satisfiability modulo theories (SMT).
We encode integer or real constraints. The first call for each case
requires satisfiable premises. For a claimed implication the second
call asks for a case violating its conclusion. The expected result is
unsatisfiable. For a counterexample the second call must still admit a
solution. The [first collection](smt/cases) has 16 and 12 such cases.
The [interval collection](../component-bounds/smt/cases) has 20 and 12.
That makes **60 cases per solver**, using the same two sets of inputs.
Algebraic checks on probability ratios or polynomials do not establish
properties of the logarithm or the integral. The [separate enumeration](smt/enumerate.py)
checks small cases including all 65,536 ordered pairs of Boolean rule
families on three fields. Inspect the [raw output](runs/choices.txt).

## Repeat the checks

Use a clean checkout of this revision. Start at its root. The following
short check reads the stored observations. **It does not run Lean or
either solver.** Use Python 3.15.0 to match the local execution.

```sh
set -eu
for mode in IBS OIBS
do
  python3 -"$mode" audit/research/result-map/scope.py --self-test
  python3 -"$mode" audit/research/statement-proofs/records.py --self-test
  for group in statement-proofs statement-proofs/extensions component-bounds \
               statement-proofs/smt component-bounds/smt
  do
    python3 -"$mode" "audit/research/$group/replay.py"
  done
done
```

To execute the proofs use the [full installation and run procedure](../../../.github/workflows/reader-guide.yml)
in the jobs `proof` and `solver`. The installation commands there include
the hashes of the Linux archives and the list of 27 mathematics imports.
Use the release of Lean 4.34.1 with commit
`5045d0056413266e57c625dcd7c365b10e377c52`. Use a separate clean checkout
of mathlib, the mathematical library for Lean, at
`d13f23b723b8a846827a245b89c10fc7d3f11612`. Use the dependencies from its
`lake-manifest.json`. Its SHA-256 digest is
`8f67b2cf24143ac091cdb425e886c2164b2fc2d6fbccd6db9454b697f9541a67`.
Use the cache command in that workflow from the mathlib directory to
obtain the compiled imports. These imports and the host are trusted.

Set `LEAN_BIN` to the absolute path of the stock binary directory and
`MATHLIB` to the absolute path of the prepared library. Set `Z3` and
`CVC5` to the paths of Z3 4.16.0 and cvc5 1.4.2. Run from the project root.
The programs check the number and order of calls and their outputs.
The first command in each pair runs with ordinary Python checks.
The second also disables Python assertions. No verdict depends on them.

```sh
set -eu
out=$(mktemp -d)
test "$("$LEAN_BIN/lean" --githash)" = 5045d0056413266e57c625dcd7c365b10e377c52
test "$(git -C "$MATHLIB" rev-parse HEAD)" = d13f23b723b8a846827a245b89c10fc7d3f11612
for group in statement-proofs statement-proofs/extensions component-bounds \
             statement-proofs/smt component-bounds/smt
do
  case "$group" in
    */smt) set -- "$Z3" "$CVC5" ;;
    *) set -- "$LEAN_BIN" "$MATHLIB" ;;
  esac
  case_name=$(printf '%s' "$group" | tr / -)
  for mode in IBS OIBS
  do
    log="$out/$case_name-$mode.log"
    python3 -"$mode" "audit/research/$group/replay.py" --execute "$@" > "$log"
    tail -n 1 "$log"
  done
  cmp "$out/$case_name-IBS.log" "$out/$case_name-OIBS.log"
done
```

The [record check](RUN-RECORDS.md) compares the retained calls with the inputs.
The [run index](runs/index.json) records the two statuses, times, memory
and matching output for each local pair. Its files cover [events](runs/events.txt),
[delivery](runs/extension.txt), [bounds](runs/bounds.txt),
[finite rules](runs/choices.txt) and [intervals](runs/intervals.txt).
The tool and executable hashes can differ on another platform.
Check each verdict, statement and diagnostic. See the [review](REVIEW.md)
for what the kernel replays, the changed import, the extra axiom control,
unsuccessful attempts and the differences between tools.

## Rust implementation and computational cost

These are offline formal and mathematical checks. They use no new Rust
API or feature. The [categorical calculation](../../../crates/pid-core/src/sxpid.rs)
implements the shared-exclusion sum. The proof does not run or certify
the compiled estimator. The [engineering reference](../../../RUST_IMPLEMENTATION_AND_COST.md)
gives the input limits. The [fault study](../fault-tolerant-shared-exclusions/EXPOSITION.md)
gives the forecast code and measured scope.

For direct evaluation with $n$ fields, $s$ occupied rows and $g$ specified
groups, a scan for one observation needs at most $s g n$ field comparisons.
This assumes a constant cost per field comparison. A second scan is
unnecessary if we accumulate the total and the mass with the given
target together. A direct scan for all queries costs at most $s^2 g n$
comparisons. Storing the input needs $s n$ field values plus targets and
masses. A full table over delivery patterns has up to $2^n$ entries.
A simple alternative is to score the observed patterns directly.
These counts omit big integer costs, probability estimation and
generation of all antichains. They give no real-time guarantee.

A missing executable, timeout, changed record or unexpected diagnostic
invalidates a replay. Inspect the first failure before repeating it.
The timings in the run index measure proof checks on a single host.
They say nothing about sensor latency, estimator performance or the
probability of a fault.
