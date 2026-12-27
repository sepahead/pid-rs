# Can an apparently successful proof use the wrong event?

Sepehr Mahmoudian · December 2026. Cite the revision containing these files.

**Yes.** Consider the [two fair bits](README.md#a-wrong-event-that-still-gives-the-right-sum).
For a target that indicates inequality, the input 00 gives the ratio 2/3
if either bit may match. It gives 2 if both must match. The logarithms
have opposite signs. Both calculations can pass a test that merely adds
the four contributions back together. The original source groups and
the definition in Makkeh, Gutknecht and Wibral
[equation 13](https://arxiv.org/abs/2002.03356v5) settle which event
to use. A calculation for the wrong event cannot validate the original.

## Questions that changed the proof

Start with the [first plan](PLAN.md), [choice of finite families](SCOPE.md),
[extension](BRIDGE-PLAN.md), [replay checks](REPLAY-PLAN.md) and
[selection record](SELECTION.md). The base revision was
`9ccb3580bcafa63f6982a08f8669efddb6b0585a`.
The new checks are retrospective. The results, attempted solutions,
test inputs and earlier diagnostics were available during development.
The first two separate model readings of the delivery proof both
identified the need to compare adding one reading with leaving it out.
A proof of what *all* available fields tell us cannot answer that question
alone. The later readings tested the definitions and the actual attempts
to use the theorem. They shared source and method. They provide no
independent data, blind selection, institutional or human approval.

1. **Which groups match?** A rule matches the query when at least one of
   its groups agrees in every field of that group. An implication on just
   the observed rows can hold by accident. The order proof tests the
   corresponding sets of agreements. The formal finite inversion needs a
   finite set of nodes. The extension to unrestricted sets in the order
   argument supplies no infinite probability sum or inversion.
2. **Does a loss exist?** Let a target be a fair bit. Forecast one with
   certainty. Real log loss is infinite on the outcome zero. In Lean the
   ratio function and logarithm on real numbers are total. Their assigned
   values at zero leave the term for outcome one, half the logarithm of
   one half, in the unguarded expression for relative entropy. This is
   negative. The [example `excluded_prediction`](extensions/MaskChecks.lean)
   proves the defect in that use. The main inequalities require forecast
   support at every outcome of positive probability. Unused labels are legal.
3. **Which observation is the baseline?** For a backup sensor keep the
   indicators of delivered fields visible on both sides. A target that
   the indicators already reveal gives zero extra gain from a perfect
   reading. Weighting its clean gain by its marginal delivery probability
   could still give a positive answer. Independence of delivery from the
   complete data permits the stated averaging. Delivery indicators need
   not be mutually independent. The [worked comparison](README.md) shows
   the difference for two possible joint delivery patterns.
4. **Do the definitions reach the theorem?** Substitution of intersection
   for union compiled in the first two affected modules. Arithmetic with
   an arbitrary consistently substituted shared value admits both choices.
   The [link to the two-source rule](extensions/PairOrder.lean) checks the
   ordinary and target-specific event weights. The [rejected copy](extensions/development/Intersection.lean.txt)
   fails in [both places](extensions/development/PairOrder.txt).
   This is a counterexample to relying on reconstruction alone. The released
   rule in this study uses union.
5. **How do we count?** The older 93 titles, the next 94 including the
   matching bound, and the 98 including four results on component bounds
   describe successive lists. The [79 direct uses](../result-map/USES.md)
   cover 23 headings in the last list. A use checks an application of an
   existing proof to a stated type. One heading can require many uses.
   The [limits for each title](../result-map/SCOPE.md) remain part of the
   result. An omitted label cannot establish that no proof exists.

## What reached Lean

Follow the [commands and pins](README.md#repeat-the-checks). The run uses
Lean 4.34.1 and the named mathlib revision. It leaves the earlier 4.33
project and its receipts intact. The original fault source is retained.
A first compilation lacked a library. A second found that the old import
no longer worked. The replay changes that import to `Mathlib.Data.Real.Basic`
and checks the original and the revised file. Twelve of the first group's
theorems come from that source. This work does not claim them again.

Each program checks its fixed file list and compiles into a fresh directory.
It compares the list of declarations, their types, displayed bodies,
transitive axioms and the exact expected diagnostics. Displaying a name
or a truncated proof is insufficient. Earlier displays shortened five
bodies in the first group and 35 in the extension. The saved fuller
displays and their digests supersede them. A displayed body assists
inspection. The compiled object is what the kernel reads.

The allowed transitive axioms are propositional extensionality, classical
choice and quotient soundness (`propext`, `Classical.choice` and `Quot.sound`).
The [separate extra-axiom input](development/Extra.lean.txt) declares
`False` and proves it from that declaration. Lean **accepts** that file
as written and reports the extra dependency. The reader excludes it.
It never becomes an imported proof module. A zero compiler exit alone
would have given the wrong answer to this test.

In the stock [replay implementation](https://github.com/leanprover/lean4/blob/5045d0056413266e57c625dcd7c365b10e377c52/src/Lean/Replay.lean#L180-L182),
unsafe and partial declarations do not receive ordinary proof checking.
A declared axiom supplies a premise. The project therefore checks the
source, imports and transitive dependencies separately. The command
`leanchecker -v --fresh` starts from `Applications`, `Checks` or `BoxChecks`
as appropriate. Compiled dependencies, the host and the checker itself
remain trusted. The compiler checks an anonymous example
[without retaining it in the environment](https://github.com/leanprover/lean4/blob/5045d0056413266e57c625dcd7c365b10e377c52/src/Lean/Elab/MutualDef.lean#L1195-L1205).
It would be wrong to count the 79 examples as named theorems or to say
that the fresh kernel replay rereads 79 stored example declarations.

| Local group | Compilations, queries and replay calls per mode | Expected failures | Outcome |
|---|---:|---|---|
| [Event and decision log](runs/events.txt) | 13 | `Changed` | 19 changed uses rejected at their designated places. The extra axiom compiled and was detected. |
| [Extension log](runs/extension.txt) | 20 | `ExtWrong`, `intersection/PairOrder` | 17 changed uses and both wrong event sums rejected. |
| [Bounds log](runs/bounds.txt) | 45 | `BoxWrong` | 43 changed uses rejected. See the [limits](../component-bounds/REVIEW.md). |

A rejection says that the named proof did not have the requested type.
It does not prove the revised claim false. The [attempt history](development/history/attempts.json)
for the first two groups contains 41 entries. Sixteen development errors,
thirteen selected replay inputs, eight intermediate steps, two unlaunched
commands and two expected diagnostic cases have distinct dispositions.
One failed directory setup produced no proof check. Correcting a setup
does not turn that failure into a successful test.

## What reached the solvers

Z3 4.16.0 and cvc5 1.4.2 received the same 60 cases each.
The first attempt at some nonlinear products specified linear integer
arithmetic. The revised inputs use the appropriate nonlinear logic.
The [original attempts](development/solver) stay separate.
All premise queries returned satisfiable. For each solver, 36 negated
conclusions were inconsistent with the premises and 24 further cases
remained satisfiable, as required for counterexamples. These are results
for the formulas submitted. They do not prove the fidelity of a formula
to the paper, and the solvers share any encoding error. The enumeration
of 65,536 ordered pairs uses a different calculation for three fields.

The [five paired records](runs/index.json) retain the original observations.
The [record check](records.py) implements the [comparison plan](RUN-RECORDS.md).
It compares 78 Lean calls per mode and the 120 solver case responses
across the two solvers in one common output per pair. All 24 changes
were rejected in both modes. The checks of saved bytes ran separately
from execution. No new time or memory measurement replaces an earlier
one. See also the [review across studies](../../evidence/december-review-2026-12-26.md).

Use the proof to identify the assumptions of a decision. A forecast,
a physical fault model and a floating-point implementation each need
their own validation. No evidence here establishes a trained controller,
a calibrated failure probability or a performance advantage.
