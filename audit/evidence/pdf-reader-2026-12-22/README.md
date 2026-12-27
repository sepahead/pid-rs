# Can we change the PDF reader and still check the same reports?

Sepehr Mahmoudian · December 2026

Use the [shared requirements](../../formal/requirements-pdf.txt) for the shared
checks. For the seven native builds use their separate profiles below.
Both paths use pypdf 7.4.2. The [first plan](PLAN.md) explains the version
choice and the alternatives. The [second plan](NATIVE-PLAN.md) covers
programs which check the package files and their import locations.
A version string alone cannot make these installations interchangeable.

## Earlier edition and a failed comparison

The test used all 173 portable document format (PDF) files from revision
`9ccb3580bcafa63f6982a08f8669efddb6b0585a`.
The [file list](archive.json) binds their bytes and page counts. It includes
drafts and records outside the publication folder. Counting these files
does not qualify them as current reports. The plan was retrospective.
The two initial readings separately considered reader fidelity and
the consequences of changing dependencies. They shared the repository
and the advisory. A second pair read the native registration problem.
All four were advisory model reviews. The programs read the same files.

Use [compare.py](compare.py) on this archive only. In this example
`TREE` is an empty directory for the exported commit, `WORK` a separate
directory for extracts and `OLD` and `NEW` are absolute names of isolated
CPython 3.15.0 interpreters with the indicated pypdf versions.
The old environment is for a restricted historical replay of known files.
Do not use it as the current reader.

```sh
set -eu
d=audit/evidence/pdf-reader-2026-12-22
rev=9ccb3580bcafa63f6982a08f8669efddb6b0585a
git archive --format=tar -o "$WORK/old.tar" "$rev"
tar -xf "$WORK/old.tar" -C "$TREE"
"$OLD" -IB "$d/compare.py" read "$d/archive.json" "$TREE" 6.21.4 "$WORK/old.json"
"$NEW" -IB "$d/compare.py" read "$d/archive.json" "$TREE" 7.4.2 "$WORK/new.json"
"$NEW" -IB "$d/compare.py" compare "$d/archive.json" "$WORK/old.json" "$WORK/new.json"
```

**The last command failed with `ValueError: differences`.** The controls
preserve this outcome. The two extract digests were
`fc5938f42d60465dec89fe5c748e8cd5900a25d235d492ac260ac22575f8d9cd`
and `b956b0e41d86fd4c8de697f3478e7a3a216a98cd5ee4c7457cc9b256d5a20d45`.
The following counts are disjoint page classes.

| Comparison | Pages |
|---|---:|
| Identical extracted strings | 349 |
| Same words after whitespace normalization | 26 |
| Same characters only after removing spacing | 1,214 |
| Different characters | 6 |
| Total | 1,595 |

The compared page geometry, 5,011 annotations, 6,716 destinations,
2,031 outline entries, 66 document identifier strings and 931 metadata
entries agreed. The six remaining pages all belong to the
[July workflow copy](../../review-packets/2026-07-25/mathematical-problem-solving-workflow.pdf).
Inspection of the rendered pages distinguished changes to extracted
notation from changes to print.

| Physical page | What needs inspection |
|---|---|
| 3 | Hats, tildes and stretched bars. A single printed bar can give repeated characters. |
| 4 and 6 | Summation signs. The earlier extraction can produce X. |
| 5 | Braces and the parts used to size delimiters. |
| 8 | Brackets and control codes. |
| 10 | Comma, arrow and line break. |

These observations justify a change of tool with specific page review.
They give no general rule to remove spaces or replace characters in a
scientific check. The July file stays frozen. The active workflow has
a separate source and printed review. The [November reader record](../pdf-validation-dependency-2026-11-26.md)
applies only to its named edition. The shared tests included the five
historical guide profiles, guide wiring, publication links, custody and
its exact PDF. All 20 selected calls returned zero. These were local tests.

## Seven native reports

Use the records for [bias](../../formal/latex/prefix-mgw-bias/PUBLICATION.md),
[derivatives](../../formal/latex/mgw-derivative-notes/PUBLICATION.md),
[sensors](../../research/embodied-sensor-utility/PUBLICATION.md)
and [source partitions](../../../scripts/README.md#source-partition-report-pdf).
The first three programs use CPython 3.14.6. The fourth ran with 3.14.9.
Check the interpreter that actually runs. The [package inventory](../../formal/latex/prefix-mgw-bias/reader-source-v3.json)
covers 60 Python source files and the empty `py.typed` marker.
Capture that marker too. The writer and the isolated copied-source
reader have different checks.

The original 6.16.1 and replacement 7.4.2 readers saw 67 pages in six
reports and 17 pages in the source-partition report. Six page extractions
were identical. For 78 the differences were spacing. A writer copy added
17 observations, all with spacing differences between versions. For the
last report both readers found 20 fonts and 46 actions. The original and
writer copy had 3,610 and 3,602 visited objects respectively. These are
two different representations. No report PDF changed in this comparison.

**Three earlier checks could accept the wrong evidence.** The reproductions
below used changes in memory on a retained successful input. No original
receipt was changed. The earlier helpers accepted the altered cases in
both Python modes. This finding concerns what each helper establishes.
A separate file digest can still detect some of these substitutions.

1. Replacing a full page by unrelated nonempty text could pass the text
   test. The new [bias controls](../../formal/latex/prefix-mgw-bias/controls/CONTROLS.md)
   bind the observation to the required layout and reader.
2. Giving both builds of a report the same wrong observation could pass
   a comparison between them. The test exposed the gap for each of the
   six reports. The current reader also uses the retained observation
   for that report. The [installed comparison](../../../scripts/check-native-report-observations.py)
   checks the actual PDFs separately.
3. The admission record for the source-partition build could omit the
   reader or identify another one. The [result reader](../../../scripts/check-native-report-results.py)
   now checks the required reader against the [declared inputs](../native-report-checks-v2.json).
   A missing identity, an old identity and a wrong numerical type fail.

Run the following before a new registered build. Set `COUPLING` to the
admitted interpreter for the source-partition report. Supply the specified
Poppler programs on the search path.

```sh
set -eu
for opt in '' -O
do
  python3 $opt -ISB scripts/check-native-report-inputs.py
  python3 $opt -ISB scripts/check-native-report-results.py self-test
  "$COUPLING" $opt -IB scripts/check-native-report-observations.py
done
```

The checks covered 62 profile entries and six installed files. The input
tests rejected 17 mismatched navigation cases, 30 wrong publication entries,
four template or type changes, two obsolete sources and eleven registration
changes. The result reader rejected 44 changes and the installed comparison
rejected 38 in each mode. None of these commands builds a report.

In a separate registered exercise the first preparation lacked a required
path. A later run produced the fourteen PDFs, but a check of the module
state rejected a reader already loaded by an earlier call. The correction
requires a clean import at entry and checks the actual files and module
origins after use. A fresh exercise checked eight control results, fourteen
PDFs from two builds per report and 305 recorded commands. The failures
remain failures. A targeted exercise does not certify the complete
publication set or any mathematical statement. See the [combined review](../december-review-2026-12-26.md).
