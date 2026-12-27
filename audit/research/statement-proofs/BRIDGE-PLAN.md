# Which comparison does the missing-sensor calculation answer?

Sepehr Mahmoudian · 25 December 2026

This is a retrospective extension of the first proof plan. The exact
inputs are the six sources, declarations, imports and controls in
[the first manifest](Proof.sha256) at SHA-256
`78dfa4085b5ee8860029e4ee9adecdf0853de8248b04f768ead46a57a51c93bd`.
Two separate model reviews received the first proof sources and the
printed statements. Both pointed to the difference between adding
a sensor and using all the available sensors. Reviewers shared the
data and subject matter. There is no independent account, private
judge, unseen data, new human review or claim of priority.

Keep the mathematical definitions from the first plan. Use Lean 4.34.1,
the same mathlib revision and axiom, integrity, time and memory limits.
Use a new subdirectory for this group. Keep the successful first
modules and their failures. Print the declarations, signatures,
terms and transitive axiom lists. Run both a changed conclusion
and a missing assumption through the actual Lean executable. Check
the actual source events in addition to the statement of the gain.

## Questions fixed before extending the proofs

1. In `Components`, use the same event, joint and target masses to
   define the informative and misinformative cumulative values. On
   supported cells prove their difference equals the signed log
   ratio. Apply the proved inverse, sum with joint weights and relate
   the cost both to these differences and to the direct inverse.
   Cover the zero convention. Derive the target-free factorisation
   for A8 by summing the joint law, including the actual finite order
   and targets on different alphabets. Show the top local identity.
2. In `TargetChain`, use a target with two finite coordinates, define
   its first marginal, and construct the rescaled conditional laws
   at positive first coordinates. Prove the chain identity A3 by
   summing the actual logarithms and using linearity of the inverse.
   Do not assume a chain identity for a PID by name.
3. In `AvailabilityOrder`, use the nonempty antichains of nonempty
   subsets. A subset of received indices determines a sum of atoms.
   Prove the general weights of that sum and its difference after
   removing one reading. Include the empty set. Prove that for a
   targeted mask, observations are tuples of the values at the
   received positions. Use the actual Bayes loss and independence to
   derive both the total and the increment. The baseline and augmented
   predictor both see the full mask. Do not remove information about
   the mask in the baseline. Do not assume that the mask bits are
   independent. Count a union once.
4. In `PairOrder`, connect the two-source expression for redundancy
   to the actual bottom. Use the source agreement at a fixed state in
   the finite experiment. Do not replace disjunction by intersection.
   Prove that the four positions exhaust the order, use lower sums to
   identify the atoms and check the increment. Recompile a distorted
   version of the generic formula with conjunction in the two sums.
   Predict that the generic formula still checks and that the specific
   event equality now fails. Report any other diagnostic as unresolved.
5. In `MaskChecks` challenge the conditional claims. Include example
   errors for loss of support, transfer from the full law to a subtable
   and failure of independence. Check the original results and show
   which changes are excluded. Test both applications to zero-mass
   cells and cases with an unused target or source symbol.

## Independent finite calculations

Use two solvers on exact Boolean formulas and integer or rational
arithmetic. Use Z3 4.16.0 and cvc5 1.4.2 (282d5e0) locally. Record the
executable hashes, arguments, full input and result, with a 90-second
limit per case. Require the exact status of each case and reject
unknown, a missing answer, warnings, extra output and nonzero exit.
Use the same finite questions in both solvers. Explicit finite witnesses
are stronger than merely recording that a solution was found. Check
each witness also by exact enumeration in a separate implementation.
No claim of a solver-independent unsatisfiability certificate is intended.

- Check all families on three coordinates, including constants, and
  recover the order by all eight patterns. Compare the threshold to
  the Hamming criterion and intersect with the target separately.
  Reverse implication or use a strict radius to require counterexamples.
- Check every two-source lower sum and the difference between total
  value and incremental value. Challenge a copied fair reading and
  an exclusive-or target. Check the bottom by independent counts of
  target and source events. Check the endpoints and both orientations.
- With the same marginals 4/5 and 9/10, the backup probability is in
  [1/10,1/5]. Check both endpoints, the interior independent value
  9/50 and an infeasible value. Check the two-mask general formula
  separately from the independent-bit special case. For identical
  fair availability bits, a duplicate has zero incremental value.
- Use three independent fair bits Y, U, V. Set the first reading
  constant and the second equal to Y. Use the two masks (U,V) and
  (U,U XOR Y). Require identical pairwise marginals of the two bits
  and target, but different posterior losses. Use exact rational
  products of the assigned target probabilities for the eight worlds.
  Expect 1/256 and 1/16 in the first case and 1 and 1 in the second.
  Check the unchanged baseline and all four mask states.

The use of these two solvers on shared formulas primarily checks
execution and solver disagreement. They do not prove the translation.
Check named hypotheses, formulas, examples, diagrams, negative results,
and arithmetic in both published formats. The cross-checks have no
bearing on scientific generalisation to deployed systems. Preserve
results with respect to the actual comparator. In particular a
coefficient can be positive while its signed term is negative.
