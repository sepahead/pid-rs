# A separate resource budget for the debug build

26 December 2026. Record before this additional attempt.

The release pass completed all 150 comparisons. Five debug launches
using the same 120 second wall limit per matrix timed out. They
completed 2, 0, 0, 0 and 6 measured matrices before termination.
A separate invocation of the debug client on 3,652,138 repeats of
one pair took 147.41 seconds on the same host and returned the
expected zeros. Debug wall time under shared load can exceed the
limit. Those attempts failed. They cannot establish agreement on
the missing tables. The ordinal and host times provide no benchmark.

Make one additional run with a separately named wall budget, explicitly
excluding it from the original 120 second result. Keep the same six
hours per attempt specified in the study, but allow up to 600 seconds
per debug matrix within that budget. Use a single local process at a
time. Stop at the first missing, nonfinite or incorrect result,
unexpected diagnostic, resource refusal or timeout. Keep the original
source, toolchain, binaries, data, comparison order and tolerance. No
result from another attempt may fill a missing row. Require the exact
150 keys in order, agreement with the 65-digit calculation, the seven
bad input rejections, the four bad output rejections and the same 15
quantities for every key. Independently compare every number from
the release and debug builds. Save the verified result or document
failure. Repeat the original short test separately if conditions permit.

The resource decision affects completion, never the numerical criterion.
The original comparison program has SHA-256
`22c202a922d9063567c82d9ea5acafdc9843fa7e8c746f64e3a9230afbfc1864`.
The new option changes only the maximum waiting time on explicit
request. The default must keep the original limit. The earlier attempts,
including the successful original release run, remain identified by
the earlier source and their original commands.
