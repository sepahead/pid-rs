# Which runs produced the retained observations?

These records describe the [three proof groups and two solver groups](README.md).
They already exist at the start of this check. All files and answers are visible.
The base is the [run index](runs/index.json), SHA-256
`3897d071c4d7a851ce60c4ed49c23115596437629f60b01a660349a50a40ccad`.
This is a retrospective check of provenance. It adds no theorem, solver
execution, independence or timing measurement.

## Decision before checking

Review the two actual exits and measurements for each program against the
earlier executions. Require the exact retained five programs, observations
and ten status records. Require complete successful compilation and replay
rows, except for the named negative runs. A compiler can accept an added
axiom even though a proof policy excludes it. Account for that control
separately. Recover the ordered solver cases, hashes and both verdicts from
the original inputs and compare with every line. Keep the two solvers
separate. An empty, reordered, altered or partial record must fail.

Leaving the index untested risks silent drift. Testing only its syntax
misses a changed number. A total can hide a missing case. A sorted list
can hide a duplicated test. A file digest alone cannot test a verdict.
Comparing two interpreter modes can reproduce a common mistake. A fresh
run cannot recreate old resource measurements. A proof receipt cannot
identify a solver case. Checking one solver cannot account for the other.
Reconstructing the expected table and binding both the prior inputs and
the entire observation permits a direct check at low cost. Repeat the
executions separately to check the computation.

For the read-only check, use isolated Python with and without optimization.
Require the unmodified case and negative controls for absent records,
non-integer statuses, stale programs, missing launches, wrong negative
diagnostics, altered solver responses and changed observations. An unexpected
exception or unrelated rejection fails. No tool invocation or network access
is needed. Allow one minute per check. Preserve first failures and the
original index. A change to the original study needs a new record.
