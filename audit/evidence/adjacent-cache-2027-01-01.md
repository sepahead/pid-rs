# Could an unusable Python cache pass the test?

Sepehr Mahmoudian, 1 January 2027. Cite the revision containing this note.
This is a test of two command line checks. The checks run programs that
read evidence. Neither test defines a mathematical quantity.

## Why the version matters

CPython can store compiled instructions in a file with the extension
`.pyc`. The first four bytes identify its format. A file in the wrong
format can sit next to a program without having any effect.

The test asks whether starting a Python file directly ignores an
adjacent cache. The test puts a harmless instruction in that cache.
It writes a short message in a new file, called the marker.
The expected result is a successful check and no marker.

This result alone has two possible explanations. The program can
ignore a usable cache, or the cache can be unusable. The old test
could not distinguish them.

## Two different failures

The [December record](december-review-2026-12-26.md#integration-checks-and-earlier-failures)
reports the first failure. Both tests at
`7f698533fe66ae8cdc8f44bd8db9a2e0f2ad168c` had the same limit.
The tables introduced in `7473e62a` and `cb3f58f0` stopped at Python 3.14.
The tests allowed later interpreters to start.

| Test at that revision | CPython 3.15.0, unchanged | CPython 3.13.7, deliberately unusable cache |
|---|---|---|
| Two-source shared exclusions, `check-certified-sxpid2-claim-self-test.py` | Stopped with `unregistered Python bytecode magic: (3, 15)` | Reported success including 126 rejected mutations |
| Kraskov, Stögbauer and Grassberger (KSG) estimator, historical phase regression, `check-ksg-m1a-phase-self-test.py` | Stopped with the same message | Reported success including 42 rejected policy and schema mutations |

Both outcomes occurred with `-I -S -B` and `-O -I -S -B`. The first
failure was a visible stop before the cache check. In the second
test a copy of each file had `f30d0d0a` replaced by `00000000` once.
These strings give the four bytes in hexadecimal. The old check
still reported success. The defect affects the inference that the
test actually presented a usable cache. The other mutations have
their own checks. No evidence here shows that the unaltered 3.13
runs used incorrect bytes, that an unintended program ran, or that
an information value or a theorem changed.

## What now distinguishes the two cases?

The [two-source check](../../scripts/check-certified-sxpid2-claim-self-test.py)
and [phase check](../../scripts/check-ksg-m1a-phase-self-test.py) retain
the original first test. Both now register `520e0d0a` for CPython 3.15.
A name contains the interpreter tag and, for an optimised run,
`.opt-1`. The cache asks the loader to use its contents without checking
a hash against the source. `-B` suppresses automatic writes.
It still permits a read.

1. Copy the checker into a private directory. Supply the intended
   cache next to it in `__pycache__`. Run the file directly with a
   request that checks interpreter settings. Require the exact answer,
   exit 0, an empty error stream, unchanged cache bytes and no marker.
2. Keep the two files. Change their base name to `__main__`. Keep the
   suffix of the cache name. Run the directory with the same interpreter,
   options, request and working directory. This selects the directory
   entry point under the normal loading rules. Only this test must
   produce the exact marker. Require exit 0, two empty output streams
   and the same cache bytes. Falling back to the source would answer
   the request and leave no marker. That fails the test.

The second call runs a copy with a temporary name. It does not import
the project checker into the test process. The two calls share a
runtime and a file system. The check assumes a trusted interpreter
and private directory. It does not establish protection against
another process that can rewrite the tests or their environment.

## Repeat the controls

Use a complete local clone with Git history. Select the interpreter
by its full path if several versions are installed. For each of the
two commands, also test the mode with `-O` before `-I`.

```sh
python3 -I -S -B scripts/check-certified-sxpid2-claim-self-test.py
python3 -I -S -B scripts/check-ksg-m1a-phase-self-test.py
```

Require the line `Direct file ignored the adjacent cache. Directory control read it.`
and the final success of the original suite. The counts for the other
mutations exclude this check. A timeout or startup failure proves nothing
about the cache.

For an adverse test, make one change in one disposable copy at a time.
Read the altered file before running the same command. Start from the
unaltered file for each row. There were six changes per test per mode
on CPython 3.13.7 and 3.15.0. All 48 runs stopped at the intended check
with exit 1. The first four failed to load the expected marker.
The last two failed at the earlier check of the fixture and cached bytes.

| Change to each copy | Purpose |
|---|---|
| Set the selected four bytes to `00000000`. | Repeat the earlier false positive. |
| In the header change `(1).to_bytes` to `(3).to_bytes`. | Require a hash match that this fixture lacks. |
| Insert `bad-` before the interpreter tag in the name of the cache. | Test the name used by the loader. |
| Write `other marker` in the payload. | Require the intended message, even if a file exists. |
| Use the directory `elsewhere` in place of `__pycache__`. | Reject a misplaced file. |
| Write `malicious_cache + b"x"` instead of `malicious_cache`. | Detect a change even if the loader tolerates an extra byte. |

## Decision and limits

Two separate advisory reviews identified the unsupported version
and the possibility of an inert cache. They shared the repository
and the problem statement. A local experiment with the earlier
versions of both tests then reproduced that failure. No independent
human review is claimed.

Leaving the checks alone or narrowing their version range would
retain the false positive. Removing the check would lose the direct
test. Adding only a format number or reading it from the interpreter
would leave the file name, path and payload untested. A check of the
header or the compiler alone would have the same limit. Starting the
cache file directly would bypass the lookup. Importing the live
checker would change the isolation conditions. A manual inspection
could not establish what the installed loader did. The directory
control preserves the original direct call and adds one local child
process. It tests the loader without changing the project's import
restrictions. Each child has a 120 second time limit.

The [phase instructions](../../scripts/README.md) keep the former
KSG process closed. The separate historical custody-correction
test has its old version table and remains historical. This repair
changes the two active controls and the current file checks only.
Earlier receipts, including the 14th recorded Lean replay in the
series from 12 August, retain their actual inputs and outcomes.
This change grants no new proof, publication or estimator status.
