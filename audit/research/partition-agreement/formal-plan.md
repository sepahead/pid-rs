# Can Lean check the inequality for every finite table?

Development attempt P1, 22 December 2026. A written argument was known
before this check. See [the question](plan.md), SHA-256
`88d6b517bbfc0b14f02d44197d3c7623b96b0f285116841ea2cfabffefde4b6d`.
Prover, test author and reader share the local account. This is open
development, with no held-out judge or human assurance. No credit to
historical replays, binary64 code or empirical performance.

Fix arbitrary finite row and column types with decidable equality.
Take nonnegative real weights summing to one. Define the two marginal
masses by summing the input. Define the cost per cell as zero when its
mass is zero. On each positive cell use the natural logarithm of the
squared union mass divided by the product of the two marginal masses.
Prove there exists a permutation of the disjoint sum of the two types
whose row-to-column edges carry mass $m$ such that
$(\ln 4)(1-m)$ is at most the sum of input mass times cell cost.
The displayed edges form a matching. The elementary translation from
the MGW informative components and the separate sharpness and equality
arguments are written proof obligations. They are outside this Lean
target. No assumptions of rational inputs, positive marginal masses,
square tables or chosen target.

Use Lean 4.34.1, commit `5045d0056413266e57c625dcd7c365b10e377c52`,
mathlib `d13f23b723b8a846827a245b89c10fc7d3f11612`. Import Birkhoff,
concavity of the logarithm and the tactic and logarithm modules listed
in the fixed definitions file. Accept only propext, Classical.choice
and Quot.sound among transitive axioms. Keep the definitions, statement
and imports fixed after the initial type check. The candidate writes
only proof modules. Do not run external code from Lean. Keep code
execution, extra imports, new axioms, unsafe declarations and partial
definitions out of the proof. Require the exact statement, complete
types and axiom lists, compilations without diagnostics and a stock
fresh kernel replay for all new modules. Include a false strengthened
statement and changed assumptions, check their expected rejections.
The toolchain, downloaded mathlib cache, elaborator, tactic execution
and imported objects remain trusted. No stronger replay claim.

Limit this attempt to 120 compiler invocations on candidate modules
with at most 5 minutes per invocation, 12 complete checks up to 20
minutes each and the first accepted proof. Keep all failed proof drafts,
logs and records of amendments. Exercises of the environment are separate.
Stop and preserve a gap if the budget is exhausted. A check made after
seeing the proof can supply a typed statement or kernel replay only.
Record changes to this plan under a separate version.
