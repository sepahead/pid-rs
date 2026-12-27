# New reader for seven native PDF builds

Sepehr Mahmoudian · 23 December 2026

Use the public checkout `9ccb3580bcafa63f6982a08f8669efddb6b0585a` as the
predecessor. Keep its dated receipts. This is a new operational test. All
installed PDFs, admitted controls and versions are visible to the reviewer.
The [shared reader plan](PLAN.md) already compares parser strategies.
It does not cover the separate native evidence. Change only current tooling,
pin the 7.4.2 wheel, keep the same Python binary, limit each registration to
its own time and file budget and preserve both previous reader profiles.
All seven installed PDF byte strings must stay the same.

## Decision before attempting the native upgrade

| Route | Cost, reason for rejection or acceptance, and condition for another decision |
|---|---|
| Continue on 6.16.1 | No migration cost. Retains the affected reader. Limit old execution to checks of previously identified project files. |
| Use the shared Python environment everywhere | Simpler setup. Changes the admitted interpreter. Requires a separate producer review. |
| Trust an installed version string | Fast. Same version can have different files. Reject. |
| Trust local source files after loading existing bytecode | Low cost. This misses changed bytecode or an already loaded module. Reject. |
| Bind only a top-level module | Low cost. Leaves submodules open. Reject. |
| Verify a clean private source copy in isolation | Extra file operations. Select for the three source-copy producers. Refuse missing, additional or modified inputs. |
| Verify a bytecode-free wheel installation before use | Extra reads. Select for source coupling with exact interpreter and import origin, before parsing or rewriting a document. |
| Recompute expected text from the new tool alone | Fast. Risks canonizing a parser error. Reject. |
| Compare the exact same PDFs with both readers and Poppler | Costs two reads and an independent projection. Select. Investigate changes in symbols, order, destinations and geometry. |
| Run hostile checks only | Misses production. Keep these tests and add both clean builds. |
| Rely on hosted refusals | Cheap. Refusal on an unsupported platform cannot show a successful native build. Check both. |
| Record a fresh tool inventory, controls and executions | Higher cost. Required for a version-specific result. Preserve unchanged thresholds and identify predecessor records separately. |

Two first reviews used the same project sources. One identified the split between
the installed reader and the three private copies and missing checks on bias
observations and admissions. The other counted the wheel files and advised
comparing both bias editions, the writer and the snapshot counts before fixing
the new expectations. Recheck both. The reviewers share a model family and
source access. No human disposition or independent security audit is claimed.

Check the seven installed editions and the copied writer output. Require actual
source and import identity, complete registration coverage, adverse tests and
the full exact publication gate in both applicable modes. Do not remove any
previous control to admit the new reader. An unexpected result or a deadline
failure must remain a failure. Record the cause and any subsequent attempt
separately. A successful replay says nothing about other documents or the
mathematical content.
