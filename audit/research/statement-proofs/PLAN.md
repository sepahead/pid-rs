# Can a reader check the statement that is printed?

Sepehr Mahmoudian · 23 December 2026

This is a retrospective extension of the mathematical results guide. The
starting commit is `9ccb3580bcafa63f6982a08f8669efddb6b0585a`. It has 93
selected titles. Use the same titles, in the same relative order, plus the sharp bound on
disagreement after relabelling for the present review. Use one-based
positions within groups A to J. For example, G2 is the matching bound.
The numbers stand for statements. No conversion from proof counts, paper
counts or lines of code to discoveries is defined.

## Claim, scope and failure cases

Ask which parts of each named statement are direct consequences of named
declarations. Freeze the statement list by title, kind and order. The
original inputs, numerical values, proofs, previous critiques, public tests
and acceptance checks are visible. There is one shared authoring and review
account. There is no protected test data, separate custodian or new human
review. The results are development evidence. No priority, performance,
reviewer independence or held-out accuracy follows. A known result remains
a known result when the project supplies another proof.

A complete formal check requires the stated domain, units, support and
endpoint conventions. Match each conclusion separately. Keep every
necessary side condition. A derivation from an equivalent definition needs
a checked conversion or a stated, open correspondence step. A weaker
theorem, an intermediate inequality or a finite fixture earns credit only
for that part. A formal proof of one direction is insufficient for an
equivalence. A proof on positive cells alone needs its zero-mass argument.
Require evidence for sharpness and equality assertions separately from
an upper bound. Do not count a Lean caller that returns data as a theorem.

For empirical assertions retain counts, negative results, code comparisons
and sensitivity checks. A logical theorem about fixed observations cannot
authenticate physical measurements or justify generalisation. Do not infer
sample independence or calibration from a proof on a stated distribution.
A library identity, a proof of an algorithm and a proof about a compiled
executable have different subjects. No new proof of a real arithmetic
identity certifies Rust, floating-point logarithms, or any sampling process.

## Strategies before extending the checks

| Alternative | Cost, limitation and decision |
|---|---|
| Accept the current letters | Cheap. They deliberately select a few links. They omit proofs in the fault study. Reject as a measure of coverage. |
| Count theorem names | Cheap. One result uses many auxiliary facts. Reject. |
| Rely on paper proofs | Keep the derivations for readers. They can still omit premises. Supplement them. |
| Add one solver run per title | Fast for finite formulas. Uninterpreted logarithms need justification. Avoid substitutions that change the mathematics. |
| Exhaust small examples | Good at finding counterexamples. Keep exact finite evidence. It leaves unrestricted domains open. |
| Encode the conclusion as an input | Trivial and invalid. Reject contradictions, aliases of the claim as hypotheses, arbitrary trust and proof-only changes of data. |
| Strengthen the premises until the proof succeeds | Dangerous. Check against the same target. Record any restricted result separately. |
| Trust an earlier proof by name | Easy but wrong if the arguments or imports differ. Check the actual definition, type, body and dependencies. |
| Preserve the earlier checked modules | Avoids rewriting sound derivations. Use only where a direct comparison supports the same claim. Preserve all earlier receipts. |
| Compile prior sources with a newer kernel | Tests compatibility. New runs have separate source and toolchain identities and do not alter historical results. |
| State a finite probability calculation in Lean | More work. Choose this for the new support and sensor arguments. Define the probability sums and handle zeros explicitly. |
| Use a formal model plus an executable comparison | Necessary to connect a formula to an implementation on a specified domain. Keep a general refinement open until proved. |
| Check each printed assertion with hostile alterations | Costly but exposes wrong signs and omissions. Select this together with direct source comparison. |

## Development rules

Use the real logarithm in nats. For the new Lean modules use stock Lean
4.34.1 at `5045d0056413266e57c625dcd7c365b10e377c52` with mathlib
`d13f23b723b8a846827a245b89c10fc7d3f11612`. The dependency list comes from
its Lake manifest. Keep the toolchain, imported modules and printed
declarations. Allow only the standard axioms of propositional extensionality,
choice and the quotient construction. Reject placeholders, postulates,
unsafe execution, native decision procedures, hidden imports, skipped or
timed-out cases and non-mathematical rejection diagnostics. Record kernel
replay separately from compilation. A compiler, imported compiled modules,
the kernel and the local execution host remain trusted.

Each group starts from its identified printed statement and existing proofs.
Run new development attempts only inside the listed module set. Preserve
failed attempts and the decision about them. First check the definitions
and signatures. Write and test the proof bodies against those subjects.
Check the full proposition and the axioms it uses. Reject a changed
conclusion and a weakened premise for an appropriate reason. Compare the
statement again with the printed result. A new interpretation must be
registered separately. Rechecking an amended proof does not turn a failed
attempt into first-pass success.

Allow 300 seconds per compilation, 1,200 seconds per fresh replay group
and up to 16 GiB on the development host. Stop a group if a statement
is false, its premises are ambiguous or a tool dependency cannot be
qualified. Resolve or narrow the published assertion and identify the
gap before proceeding. Never grant a result because its test did not run.
The checklist and proof attempts below supplement the project proofs.
No historical single-use run is reopened.

## First subjects, before adding proofs

Reference list with 94 rows, SHA-256
`a2ea26824557068077a73aea59deb6fbeee6148386b43d4d28757877c5e65c9a`.
The preceding 93 rows had
`f73fd6f07626dcf66deecadf97e3e0222dd590a79e6bded79315ee854b28a57e`.

1. Recompile the finite fault model. Check J1, J2 and J4 directly on
   `FaultTolerantInformation.lean` without source changes. The model
   allows arbitrary finite coordinates, a finite target and a nonnegative
   joint mass of total one. Event equivalence is per report, not a
   probability claim. J4 uses a supported true state and label.
2. In `FaultScore.lean` prove J3. Given that same distribution, define
   marginal source and target masses and their natural-log information.
   Use actual shared events. Relate the signed local probability ratio
   to the log score at each positive cell. Sum with joint weights,
   including the zero convention. Show that no changes gives ordinary
   mutual information. Show that subtracting the threshold cumulative
   term leaves exactly the atoms outside its lower set. Check the actual
   single top and the order on families. Any unproved step from the
   inversion definition to the reported sum remains separate.
3. In `Decision.lean` prove A1 with equality, not just nonnegativity.
   Use arbitrary finite probability vectors, including unequal supports
   when all positive true cells remain assigned positive probability.
   Derive the log-score risk decomposition and Bayes minimum by finite
   summation. Include the deterministic-input conclusion in G9. Do not
   define the gain to be conditional information and then prove it by
   reflexivity.
4. In `Availability.lean` prove J5. On arbitrary finite data with two
   readings and a label, construct the joint mass with a two-bit mask
   independent of the data. Use the actual observed mask in both
   predictors. Compare the Bayes risks of observations with and without
   the second reading. Derive weighting including absent masks and
   the further independent-bit specialization. Decompose with the
   two-source signed reconstruction equations. Do not assume the formula
   for the gain. Distinguish the assumed independence from its empirical
   validity. A mask dependent on the data lies outside the claim.

These modules may import the finite fault model, earlier modules in this
list, mathlib's standard finite sums, real, order, finite probability,
logarithm and tactic modules and their checked dependencies. Do not change
prior proofs or tests to accept these results. Save each attempted source
and its diagnostics. Archive errant outcomes. Compare the semantic scope,
read the resulting axiom lists and use the fresh stock kernel route.

### Inversion and the finite families used by J3

Before writing the extensions, split the J3 development into `OrderSum`,
`SourceOrder` and `FaultScore`. Under the same budget and imports, allow
mathlib finite-dimensional linear algebra. Use a linear map taking the
sum on each lower set. Prove injectivity by the first place at which two
inputs disagree. Surjectivity then follows in finite dimension. Define the
atom vector by the inverse and check both directions. No premise may
assert that the atoms already sum to the right answer. For the actual
index take all nonempty antichains of nonempty subsets of `Fin n`.
Connect order to formula implication on arbitrary indices, check reflexivity,
transitivity and antisymmetry, prove inclusion of the two event masses and
specialise to the top and the threshold. This also checks the mathematical
content of A4 to A7. The order model in the September work uses the same
coordinate comparisons with a different namespace. No source from it may
substitute for a check of the new inverse.

The earlier fault file uses the 4.33 module name `Mathlib.Data.Real.Basic`.
The unmodified 4.34.1 first run stopped because that optional module was
absent from the selected dependencies. After fetching this precise module
the source compiled with its import deprecation warning. The separate 4.34.1
build will substitute only the recommended import `Mathlib.Basic.Real.Basic`.
Compare every remaining byte with the original. Do not edit the 4.33 input.
