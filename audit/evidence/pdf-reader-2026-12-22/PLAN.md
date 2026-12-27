# PDF reader change of 22 December 2026

This is a retrospective compatibility check. It concerns PDF publication tools only.
The input for the old edition is commit `9ccb3580bcafa63f6982a08f8669efddb6b0585a`.
The new guide and workflow remain in preparation. Compare the same files within each test.
Do not infer the meaning of a printed formula from agreement between parsers.

## Decision fixed before changing the reader

The [advisory](https://github.com/advisories/GHSA-vxwm-8m4v-3m2w) covers
versions before 7.2.0. The proposed [7.4.2 wheel](https://pypi.org/project/pypdf/7.4.2/)
is 441,183 bytes. SHA-256 `50c057d2928b337757944aff50d9da4f72666381f9f94f3684f490f1380bd3f7`.
The [earlier check](../pdf-validation-dependency-2026-11-26.md) applies to the
version and observations named there. It cannot cover a later advisory.

| Option | Cost and condition for reconsideration |
|---|---|
| Keep 6.21.4 in current commands | No migration work. It falls within the advisory. Reconsider only for an isolated historical comparison on known project files. |
| Remove PDF checks | Low cost. This would lose the comparison between source and print. Reject. |
| Read extracted text only | Fast. It loses destinations and document structure. Use as an additional check. |
| Accept any future version | Low maintenance. It permits unreviewed parser changes. Reject. |
| Use a distribution package | Requires matching versions on each host and an independent file pin. No such common pin is available here. |
| Add resource limits only | Limits the consequence of a failed parse. It does not repair the reader. Consider as a separate defence. |
| Use a separate parser implementation | Would require validation of the whole operator and navigation model. Use other renderers for comparison. |
| Replace exact checks with page images | Can catch missing glyphs. Misses links, hidden content and label identity. Keep both. |
| Use the minimum patched release | Satisfies this version threshold. Prefer a later stable release if it preserves the checks. |
| Pin one later wheel for the current checks | Requires repeating the positive, negative and publication checks. Accept only if the installed documents and all required decisions still pass. |
| Reissue the previous receipts | Would misstate what ran. Preserve historical tool versions in their own evidence. |

Compare every tracked PDF at the input commit with both parsers. Keep the roster
fixed. Check pages, geometry, visible text extraction, metadata and link actions.
Investigate differences against a second tool and the page. A changed extraction
does not by itself justify a change to the expected text. Require the exact PDF
checks and adverse controls in their supported modes. Reject a mismatched version
and keep the same document obligations. A failure remains open until diagnosed.
Use only repository PDFs and the established test cases in this check. Do not infer
a guarantee about arbitrary inputs. The reviewer has access to the code, tests
and outputs. There is no independent security evaluation or new scientific claim.
