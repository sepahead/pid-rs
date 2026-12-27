# Additional SMT checks on interval arithmetic

26 December 2026. Preserve the earlier plans. The results are
known from the algebraic arguments and development checks. Use both
pinned solvers, both Python modes and the earlier solver command,
status, log, timeout and memory rules. Start each satisfiability
problem with a check of the premises alone. Ask whether the
negation of the claimed algebraic relation is possible. Require
`sat` then `unsat`. For a concrete counterexample check the premises
at the specified rational inputs, then the requested violation.
Require `sat` twice. Reject any other output or missing case.
These are additional quantifier-free real arithmetic checks.
They neither handle logarithms nor replace the Lean arguments.

Check the low and high two-point denominators, order of the
nodes, each first and second moment after multiplication by the
positive denominator, each remainder sign, the power sum conversion
and its key positive cross term. Check the even and odd recursion,
the scaled endpoint difference, the product identity for two and
three widths, the expansion of the denominator, moment insertion,
both polynomial integral identities and the factorization used to
remove the second upper bound. Check the signed subtraction and
the two small series budgets. Use direct unscaled identities or
positive denominators. Challenge the calculation with missing
support, missing scale factors, dropping distinct equal widths,
unjustified strictness, reversing either endpoint difference,
discarding the one-width hypothesis, a wrong polynomial moment,
a wrong cubic or an excessively short series. Include the equal
width upper-order reversal. Require solver agreement. Log an
unknown status, timeout or wrong-language diagnostic as a failure.
Keep the previous integer and Boolean tests in their separate
study with unchanged results. Use the same reviewed command
reader with new problem and expected-status records. Bind the
generated cases and compare both outputs with the expected roster.
An additional finite bound, conditional inequality or algebraic
solver request must retain its premises in the explanation.
