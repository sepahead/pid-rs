# Can the dense check declare success without a finite comparison?

Sepehr Mahmoudian · 23 December 2026

## Scope and evidence fixed before the mutation run

Review `python/theory_checks.py` at `9ccb3580bcafa63f6982a08f8669efddb6b0585a`.
Its SHA-256 is `08a1415ff3132bfd84ce6d4392d789ba7518f7d420fee18f5941f023114bea7a`.
The original results, the Python source and the expected 613,270 validity
checks are visible. This is a retrospective engineering check by a model.
No hidden test, independent data, independent reviewer institution,
human disposition or mathematical novelty is claimed.

Use CPython 3.14.6 on Darwin arm64 and NumPy 2.4.6. Compare normal and
optimized Python. Keep the 300 laws generated with seed 7, all thresholds,
all reports, C1 to C5 and the unchanged numerical tolerance of 1e-12 nats.
A different byte string for a numerical residual is a failure of exact
reproduction even when its absolute value is small. The historical reference
is `d86a4261ae82d0675b519f07dd5d3e2e9a65415cdc4c105382eb52b2ed24b466`.
The December native output so far is
`f32050387b3aaa389727e387d5cfc96292030396155ae6feea2841403ea117af`.
Keep both. Do not select a reference after a mismatch. A second NumPy
wheel is a sensitivity test. Never infer the original installation from
one matching result.

In the rejected-test directory retain the original checker as inert text
and keep the exact test changes. For an original full run, replace the
returned dense solution by nonfinite values. Also remove the 300-iteration
loop and alter a printed example. Record the checker status and printed
output in each mode. A false success must be a completed run, without an
unrelated exception. The corrected checker must reject the same changes
for specific reasons and must complete the original unmodified positives.
Also challenge one bad coordinate at a time, residuals above tolerance,
wrong result shapes, one omitted check, one duplicated contribution,
incomplete or changed laws and exact-example errors. A tool crash,
warning, skipped case, comparison against itself, empty result or timeout
cannot supply the intended rejection. Limit each run to ten minutes,
1 GiB and the stated cases. Keep earlier unsuccessful runs and their cause.

## Choices

1. Leave the check alone. No implementation cost. Unobserved numerical or coverage errors remain possible.
2. Compare only published bytes. Cheap and necessary for historical identity. Cannot attest complete valid calls.
3. Accept all small residuals instead of exact bytes. Makes portable passes easier but would remove the original test. Reject.
4. Force a particular solver by inferring it from a residual. One numerical match is insufficient evidence. Reject.
5. Freeze two distinct binary distributions and record each outcome. Additional storage and runtime. Choose this to test sensitivity.
6. Rerun only the closed formulas. Cheap exact checks of parity. Omits the general calculation.
7. Replace the solve by a triangular subtraction. Useful alternate algorithm but changes what the retained run tests. Defer.
8. Require finite operands, dimension checks and bounded errors. Cheap. Necessary before reductions.
9. Count only loop iterations. Cheap but duplicates can replace missing items. Add exact input and output roster checks.
10. Check each positive event and all reached allowed pairs against the expected sets. Extra memory. Small for these inputs.
11. Bind the examples to exact rational distributions. Cheap and independent of printed rounding. Choose this.
12. Compare a frozen scalar and a hostile mutation in both modes. Keep both receipts. This tests defined checks only.
13. Use the proof instead. Different object. A real-number proof cannot detect a bad floating-point execution.

Revisit the test if a toolchain or input changes, another missing comparison
is demonstrated or a new numerical path is proposed. This plan adds no
release or deployment evidence.
