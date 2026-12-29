# Cross-check the history calculation in Rust

29 December 2026. Project test after seeing the integer products
and the [finite comparison](history-plan.md). The reference for the
signed factors is the [exact calculation](switches.py) and the
[recorded projection](worlds.json), SHA-256
`dfb492c0570011288161e2379a1a4c72bf2ecd79070c6e1897928117647f1046`.
Use both simulator releases and each of the ten fixed inputs
separately. Use every step from 1 to 64 and all four settings in
the original order. Give each setting probability one quarter
within each table. Preserve the two histories by exact equality.
No clustering, resampling or training. Keep the target equal to
the setting. Also use a constructed crossed example and one with
the direction of inclusion reversed on part of the support.

Call the public categorical `discrete_sxpid2` and
`discrete_sxpid2_averaged` from pid-core at pid-rs
`c03972a37d57e4793e75eb251c0c9c32673d981b`. Use Rust 1.91.1
and the locked release build of the command study. Check the
source and dependency files before and after each run. The checker
uses the same project and same inputs as the integer program.
It is a comparison with an implementation of the published
categorical functional. It cannot certify the arithmetic of that
implementation or select a suitable functional for a new question.

Check the input labels, complete pointwise row set, counts and
probabilities. Verify all four atoms, informative, misinformative
and net, for all observations. Compare both sets of averages and
their three mutual information terms. Compare each value separately
to within one trillionth of a nat in absolute value. Reject missing,
extra or repeated output, nonfinite results, wrong sides, changed
labels, a wrong zero and any out-of-tolerance figure. Include exact
positive and zero controls. Show the largest measured difference
and retain the exact record separately. Do not equate tolerance with
a proof of the sign. Use only exact products for that question.

Limit to standard project tools, source archives, offline locked
dependencies and a fresh local build directory. Allow 15 minutes
per build, ten minutes per check, two build workers. Stop on failure.
Correct errors in the reader or test inputs under a new recorded
attempt. Retain the previous outcome. No changes to the library,
controller or simulations. The test does not have a separate
custodian, inaccessible judge or unobserved trial.
