# Which checks ran and what did they establish?

Sepehr Mahmoudian · 30 December 2026. Cite the revision containing this
record. The starting point is `8f1f9b6cabe0cedb91f87b94c231eed55461ffc3`.
This is a retrospective review of verification and packaging. It supplies
no new sample, theoretical result or performance comparison.

**Follow-up of 31 December.** The Git command used at the time could
omit changes made at a merge. The package check could select zero rules.
See the [comparison, attempts and limits](interface-and-merge-checks-2026-12-31.md).
This record retains the observed outcomes of the earlier commands.

**A successful process can leave a question unanswered.** For example,
the diagnostic below checked twelve cases and found violations. It completed
successfully. Its scientific verdict was negative. For a second example,
a replay program verified files that it had just written, after replacing
the original result. Both cases require a reader to identify the object
that each program checked.

| Decision | Earlier evidence | Current disposition |
|---|---|---|
| Can the study reader reproduce the tables? | The workflow and two source identities had changed. The reader stopped before the study calculations. | Keep these failures. Independent calculations and separate Rust executions support the retained table results. |
| Did the scanner read its own policy text? | It skipped the file, including a deliberate test value. | Withdraw this part of the old self-tests. Check a byte copy under a different name with a positive control. |
| Did every Rust test run? | One reader required a success summary and only some test names. A separate historical reader checked all names. | Check every row on both routes. Missing names in a transcript need fresh execution or a complete retained transcript. |
| Can an experiment rely on the original output after replay? | A valid log and matching replay files could outlive a missing or overwritten diagnostic. | Check the original file separately. Refuse collisions before export. |
| Can a user obtain this library from the public package name? | The same name at the registry denotes an unrelated control library. | Use the project source at an exact revision. Keep final registry publication blocked. |

## Study results and the missing workflow check

The [reader workflow](../../.github/workflows/reader-guide.yml) gained
three commands in `1b8faa3a`. It checks the statement records, printed
imaging tables and guide entries. The old [study checker](../../scripts/check-study-clients.py)
expected the preceding workflow digest. Removing those three commands
restored that digest and let the old workflow check pass. This was a real
weakness of the reader. No such deletion was needed or made in the repair.

The comparison used archives of all eight successors of `9ccb3580` through
`8f1f9b6c` on this history. The sequence was `1b8faa3a`, `747e606f`,
`ffb2168b`, `6bec68aa`, `51b6029b`, `c03972a3`, `9b0b0269` and `8f1f9b6c`.
The original command stopped with `unreviewed workflow` in ordinary and
optimized Python on each archive. The hosted jobs at
[6bec68aa](https://github.com/sepahead/pid-rs/actions/runs/52394328532/job/162066563895)
and [51b6029b](https://github.com/sepahead/pid-rs/actions/runs/52400271630/job/162086637814)
reported the same failure. At `8f1f9b6c` the five successful CodeQL checks
covered code analysis. There was no complete push workflow or reader run
on that revision. Earlier successful jobs apply to their own inputs.

A separate change in `747e606f` directed two magnetic resonance imaging
programs to the reviewed print input. The first failure had hidden the
stale file identities. The updated checker requires the intended command
lines in order, the exact reviewed workflow and six exact imaging programs.
Controls include deleted, commented and repeated commands. The three
added commands also ran directly in both Python modes. Checking a command
in a file does not run it.

The old reader could also accept unreasonable values in some printed
maximum errors. Each child calculation has its own check of the underlying
differences. The parent now checks the count, syntax and range of the
printed values with decimal arithmetic. For these comparisons the maximum
absolute difference must be at most `0.00000000001`. A negative value, a
missing line or `0.0000000000100000000000000001` fails. This tolerance
checks agreement between implementations. It gives no bound on sampling
error. The [imaging study](../research/recorded-imaging/REVIEW.md)
also retains seven differences in the earlier decimal loss calculation
under a change of summation order. They disappear in the corrected
comparison. The earlier differences have magnitude 3 or 4 times
10 to the power −60. They are separate from the Rust error comparisons.

### Repeating the calculations

The [archive reader](../research/partition-agreement/build-readers.py)
uses library revision `9ccb3580bcafa63f6982a08f8669efddb6b0585a`.
The repeat used the client programs at `8f1f9b6c` and the separately
checked simulation archive at `479ae410bc30695eb531def32239f5ed33eb0a09`
in the NCP repository. The archive contained recorded spikes. No new
spikes or scanner signals were acquired. Rust 1.99.1 ran the debug and
release clients with ordinary and optimized Python 3.13. The current-source
reader separately compiled its clients. The source archive, a program
built from the present checkout and a hosted job are three different inputs.

| Comparison | Unit and retained result | Limit |
|---|---|---|
| [Agreement after relabelling](../research/partition-agreement/REVIEW.md) | 54,337 finite tables, 238,788 occupied cells per target. The two target choices use the same tables. | Exhaustion concerns the stated shapes only. The table check gives no new kernel proof. |
| [Robot transfer](../research/partition-agreement/robot/RESULTS.md) | Eight tables, two targets each. The largest absolute difference in the compared means was about 1.11 times 10 to the power −16. | Reusing an observation for two targets cannot add another trial. |
| [Recorded imaging](../research/recorded-imaging/README.md) | 64 zebrafish comparisons on 128 tables and 40 face-task comparisons on 180 tables. The direct calculation expanded the occupied rows. The reader also required 105 refusals, seven in Rust. | Counts of comparisons are not counts of independent subjects. This does not establish a clinical effect. |

For a current checkout, run the following from the root with the locked
Rust dependencies and the [reader prerequisites](../../scripts/README.md#reader-guide).
The study command checks eight drawings and the six further imaging
programs. A new compilation with the same recordings checks the
implementation. It does not improve the sample size or prove a PID theorem.

```sh
set -eu
for opt in '' -O; do
  python3 $opt -I -S -B audit/research/statement-proofs/records.py --self-test
  python3 $opt -I -S -B audit/research/recorded-imaging/printed.py
  python3 $opt -I -S -B audit/research/result-map/guide.py
  python3 $opt -I -S -B scripts/check-study-clients.py
done
```

## What a successful command means

The project diagnostic `exp0` checks estimated mutual information.
For the repeat, the sample size was 500, the neighbour count was 3,
the dimensions were 10, 64 and 256, and the sole seed was 42.
The option `--seeds 1` requests one seed. It does not set the seed to 1.
The four base cases per dimension gave 12 case results. The program
also printed four projections by principal component analysis and a
separate sweep of Gaussian channels. They did not enter this count.
The default sweep recorded three monotonicity violations and one case with a violation
of the ratio limits. Either count above zero requires
`NO-GO`. The two counts need not refer to different cases. The three
geometry warnings had no vote in that verdict. The sweep left the shared
information measure unassessed and the estimator check blocked. It did
not run the separate strict Gaussian test.

### Why both ratios need checks

This comparison uses estimates of Shannon mutual information. No choice
of a redundancy function for partial information decomposition (PID)
enters the test. Let `a` and `b` be the two
separate information estimates about a common target, and `j` the estimate
from both sources together. All three are in nats. The program uses a
margin `t(x) = max(0.05, 0.1 |x|)` in the units of the input `x`.
A separate failure counts for each of `a` and `b` that exceeds the sum
of `j` and the margin for that separate estimate. This margin is a
development choice. The old comment suggested a known standard error.
No sampling argument establishes that claim.

Gutknecht and colleagues define two dimensionless averages in
[equations (2) and (3)](https://arxiv.org/html/2504.15779v2#S2.E2). The average degree of redundancy
`r` sums the separate information values relative to the joint value.
The average degree of vulnerability `v` sums the relative losses when
each source is removed in turn. Neither average is an
individual PID atom. For two sources, removal
of the first leaves only the second. The information loss is `j − b`.
Removal of the second costs `j − a`. For a finite positive joint value
the formulas in exact arithmetic give `r = (a + b) / j` and
`v = ((j − b) + (j − a)) / j = (2j − a − b) / j = 2 − r`.
For mutual information from one law, each single value lies between
zero and the joint value. So do both losses. Each degree then lies
between zero and two. The [calculation in pid-rs](../research/normalized-shannon-arithmetic/README.md)
uses numerical inputs. Separately estimated values can violate these bounds.
By complementarity, membership of either exact ratio in the interval
from zero to two implies membership of the other.
The diagnostic tests each degree `x` against the interval from `−t(x)`
to `2 + t(x)`, with both ends included. Those two tests can disagree.

For example, set `j = 1` and `a = b = 17/16`. These are deliberately
inconsistent estimates. Such values cannot be exact mutual information
terms of one distribution because each single source would exceed the
joint information. The two single-source comparisons pass since
`1 + 0.10625` exceeds `1.0625`. The ratio `r = 2.125` passes its upper
limit `2.2125`. The other ratio `v = −0.125` falls below `−0.05`.
Testing only `r` would miss this case. Testing both gives one failure.
The implementation already tested both. Its old comment, first seen
at `42d2900b`, incorrectly treated the comparisons as equivalent.

The program applies this ratio check when `j` is at least 0.05 nats.
A missing ratio then counts as a failure. Below this threshold it skips
the check even if the two ratios exist. The new
[Rust test](../../crates/pid-core/src/bin/exp0.rs) checks the constructed
case, the threshold and its immediate predecessor in binary64 arithmetic.
It leaves the calculation and its thresholds unchanged. A failure
diagnoses disagreement of estimates under this rule. It cannot disprove
a Shannon inequality or establish a failure rate for future samples.

### Which cases contributed to the failures?

In these four constructed systems each source has the indicated number
of coordinates. The target is scalar. Only the first coordinate of each
source can enter the signal. In the first system the target is the sum
of those two coordinates plus noise. In the second the two coordinates
each copy the target plus separate noise. In the third the target is the
first source's signal plus noise. In the fourth it is +1 for a positive
product of the two signal coordinates and −1 otherwise, plus noise.
The model uses standard normal inputs and noise with standard deviation
0.05. This noise scale and the diagnostic margin are separate choices.
The program restarts the same pseudorandom generator for each case.
In particular the first and third systems use the same input draws.
The recorded numbers are deterministic fixtures. Repetition checks
implementation stability. No independent sampling claim follows.

The program standardizes each column using the same sample. It uses
[estimator 1 of Kraskov, Stögbauer and Grassberger](https://doi.org/10.1103/PhysRevE.69.066138)
with maximum coordinate distance and no clipping of negative estimates.
The continuous calculation assumes a regular full-dimensional law.
The program also attempts four projections by hashing. On these inputs
it declined all four because the projected observations failed its
continuous-sample check. The four principal component projections
and these refusals are separate from the counts below.
[Implementation](../../crates/pid-core/src/bin/exp0.rs) and [estimator 1](../../METHODS.md#mutual-informationksg1-raw--raw-ksg1-mutual-information)

Each of the 12 base cases supplied two single-source comparisons.
Only three supplied a pair of ratio checks. In the other nine cases
the joint estimate was below 0.05 nats. The following numbers come
from the printed output at seed 42. Each information estimate is rounded
to three decimal places. Each degree is rounded to two. The program
computes the degrees before rounding the displayed information estimates.

| System at dimension 10 | First, second and joint estimates in nats | Single-source failures | Degrees `r` and `v` | Pair fails |
|---|---|---:|---|---|
| Two independent inputs added with noise | 0.199, 0.122, 0.191 | 0 | 1.68, 0.32 | No |
| Two noisy copies of the target | 0.488, 0.487, 0.272 | 2 | 3.59, −1.59 | Yes |
| Only the first input supplies the signal | 0.494, −0.038, 0.246 | 1 | 1.85, 0.15 | No |

The fourth system at dimension 10 had a joint estimate of 0.030 nats.
At dimensions 64 and 256 the largest displayed joint estimate among
the eight base cases was 0.043 nats. None of these nine cases failed
a single-source comparison. For example, the noisy copies at dimension
64 gave 0.076, 0.077 and 0.043 nats. Even the larger difference of
0.034 nats was below the margin. The displayed degrees were 3.58
and −1.58. That pair did not enter the count. The threshold suppresses
checks at small denominators. A skipped case provides no evidence of
agreement. The resulting counts were three failures in 24 comparisons
and one failure in three tested pairs. The counts overlap in one system.
They are diagnostic results for these inputs. The program did not
sample 24 independent trials. No bootstrap or permutation test was enabled.

The [reader](../../scripts/check-exp0-outputs.py) now checks those totals
against all twelve rows. It surrounds each printed value by half a unit
of its last decimal place. For a separate estimate `x`, the function
`x − t(x)` increases with `x`. Subtract the largest possible `j` from its
smallest value and the smallest possible `j` from its largest value.
For a degree `x`, both `x − t(x)` and `x + t(x)` increase. On each linear
piece their slopes are 0.9, 1 or 1.1. Thus the endpoints suffice for the
two comparisons. The reader uses exact rational arithmetic. It refuses to
decide if the interval meets a boundary or comes within 0.00000001 of it.
This extra margin concerns the display check only. It is not a bound on
the error of an estimate.

There is a shorter check by hand. The absolute value of each printed
single-source estimate is at most 0.494 nats. Even after allowing for
rounding it is below 0.5. The margin is therefore 0.05 nats throughout
these 24 comparisons. In the noisy-copy case at dimension 10 the smaller
of the two observed differences is `0.487 − 0.272 = 0.215` nats. Rounding
can change the difference by at most 0.001 nats. Both comparisons fail.

For the degree test in real arithmetic, every `x` between −0.5 and 0.5
uses a margin of 0.05. Its lower limit is −0.05. Below −0.5 the lower
test would require `x ≥ 0.1 x`, which fails. Above 0.5 the upper test
requires `x ≤ 2 + 0.1 x`, or `x ≤ 20/9`. The full interval for one
degree is therefore `[−0.05, 20/9]`. For complementary degrees, replacing
`x` by `2 − x` gives the other interval `[−2/9, 2.05]`. Their intersection
is `[−0.05, 2.05]`. In the table, only the second row is outside the
limits, even allowing 0.005 in either direction. A floating-point
implementation still checks both observed degrees. It need not assume
exact complementarity after rounding.

The same rounded rows and diagnostic file were obtained from the release
build at `8f1f9b6c` and the corrected release builds with Rust 1.99.1 and
1.89.0 on this host. The full logs differed. They include build details.
An independent calculation in integer thousandths for the estimates
and hundredths for the degrees recovered the same two counts.
These checks concern the recorded estimates and the diagnostic rule.
They supply no bound on the error relative to a population quantity.

### Files and the output pipe

The original program returned success for a summary path with a parent
step. The log recorded the supplied spelling. The log reader correctly
rejected it. With an ordinary path the reader accepted all 11 events.
The two diagnostic files had identical bytes. On this host the SHA-256
digest was `cf0efe075ed92fb0e32bc04247db785a3f4005441bdc539a10e320521baffe9a`.
A digest identifies bytes under the collision-resistance assumption.
It gives no independent measurement of the estimator.

Two more tests on the original release-mode program exposed distinct failures.

1. Closing the read end of the output pipe before launch gave exit 0.
   Neither requested file was present. A broken pipe had been treated as
   success. A buffered write could also fail at the final flush.
2. With `--runlog regular.jsonl --summary-json regular.jsonl.summary.json`,
   the diagnostic used a name reserved for the log summary. The replay
   commands `--validate`, `--write-sidecars` and `--verify-sidecars` each
   returned 0. The final file had digest
   `90a567e49970035ed6c5d358ca31e3f9dfdee3506db0d0185e22ef29a40b4df2`.
   The original diagnostic was gone. Verification had compared the event
   summary to the log, exactly as requested. That comparison cannot check
   the original numerical output.

The corrected writer checks the exact local spelling when it will be
recorded. It rejects duplicate destinations and the three reserved names.
It flushes the printed results, writes and reads back the summary, then
validates the completed log and the original file digest. The Rust replay
commands protect the input and known artifacts before writing.
[Export rules and limits](../../crates/pid-runlog/README.md#durable-sidecars-and-external-anchors)

A later consumer must supply the trusted location of the original file.
A path from the log can point anywhere. The validator therefore never
follows it. The exporter checks only the requested destinations. It can
reject a separate copy with the same bytes. It cannot recognize every alias
of a changed file with a different spelling. Directories, links and files
must stay stable during the operation. A failed operation can leave partial
output. Two files or three companions do not form one atomic transaction.
A successful close supplies no guarantee after a machine crash.

The [executable comparison](../../scripts/check-exp0-outputs.py) starts
the compiled programs. It compares all six metric rows, the original
summary, the printed verdict, the configuration and the final event.
It then changes the summary by one space and removes it. In both cases
the external comparison must fail. It also checks the old collision,
safe repeated exports and 15 producer refusals. Rust 1.89.0 and 1.99.1
release builds passed with both Python modes. The first development
version of the test omitted the configuration event in its expected order
and failed on a correct log. The repaired test checks that event explicitly.

```sh
just smoke
```

Six changes exposed missing checks in the first development version of
this comparison. A second verdict, a wrong printed count, a Boolean
in place of a step or a number, an incorrect final message and a repeated
JSON key all passed on the test input. The first version treated `False`
as zero and `True` as one. The final comparison rejects each change for
its intended reason and rereads the unaltered files. It checks the complete
printed summary, including the geometry decision, against the counts
and recorded statuses. This is a consistency check. The separate row check recovers the two failure counts.
The rounded output cannot reconstruct every unrounded estimate.

The search of tracked studies found no use of these damaged test files.
The historical example job used distinct fixed paths, ordinary standard
output and explicit log validation. It did not check whether the external
diagnostic survived a later rewrite. The current command uses a new private
directory. This correction changes evidence about files. It supplies
no new proof of estimator accuracy.

## Test names, dependency changes and earlier evidence

The [represented-coordinate check](../../scripts/check-pid2-represented-coordinate-v4.py)
concerns arithmetic on numbers already represented in binary64.
It does not prove that a continuous estimator recovers its population
quantity. A second question is whether every compiled test actually ran.

The earlier full reader required all 17 unit test names, eight of the
18 integration names and three of the 34 diagnostic names, plus counts
and a success line. Keep the final count. Delete one unchecked test
row, substitute an unrelated name or repeat a required name in a
different module. The earlier reader accepted all three changes.
In the local debug and release logs there were two relevant transcripts
per build. That gives 3 × 2 × 2 = 12 altered transcripts per Python mode.
The old reader accepted all twelve. The replacement rejected each for
incorrect test rows. The original transcripts contained every expected
name. They passed when checked against the exact earlier Rust sources.

The [separate observer](../../scripts/check-pid2-shannon-source-profile.py)
already required exact names at production revision `03325745`. Its
34-test record stays attached to that source. The current reader
checks the heading, every name with its module, multiplicity, success
status, final counts and completion time format. It requires the exact
17 unit, 18 integration and 37 diagnostic rows. Three diagnostic tests
were added for recorded paths, reserved names and the two ratio margins.
Each of the six current transcripts also faces six alterations. These
tests exercise the reader. A reader cannot establish that a compiler or
runtime is trustworthy. An older success line without its transcript
retains only the earlier scope.

The [source comparison](../../scripts/check-pid2-shannon-report-label-profile.py)
has a different job. Its older current-source route stopped working when
`90e25145` changed `serde_json`. The dependency specification moved from
`1.0` to `1.0.157`. The lock changed the resolved version from `1.0.150`
to `1.0.157` and its checksum. Exactly those two files differed among
the 16 protected files at `8f1f9b6c`. The preceding revision still matched.
The available seven hosted source-profile runs all predate that change.
The previous workflow selected review branches and manual runs. No green
run covered the new dependency under this predicate.

The current comparison reconstructs the earlier documentation changes,
the two corrected Rust source identities and the dependency transition.
It checks both package documentation links and the full files that
produce and read the results. The 19-file set adds the run-log manifest,
library and replay command. The reader checks the working bytes and
committed blobs, their modes, the exact set and the ancestry. The controls
change each of the 19 files individually, omit the set and add a file.
The [workflow](../../.github/workflows/pid2-shannon-source-profile.yml)
now also selects changes on `main` that affect its named inputs.
The [earlier record](pid2-represented-coordinate-source-2026-11-20.md)
describes the four native partitions. No earlier receipt has changed.

## What the scanner read

The [attempt list](verification-and-packages-2026-12-30.tsv)
contains one tab-separated row per retrieved main-branch attempt.
The query selected `ci.yml` runs on `main` created from 5 September
2026 through the starting revision. The returned dates run from
8 September to 28 December. The 99 runs had 64 successful, 25 cancelled
and ten failed final outcomes. Including retries gives 112 attempts.
The review examined 5,264 job records. It checked the identifiers,
source revisions, attempt numbers and selected step conclusions.
The table gives the scan and example jobs and the counts for the eight
standard Python jobs in each attempt. A job can pass in a failed attempt.

| Column | Earlier recorded outcome | Interpretation after review |
|---|---|---|
| `policy_case` | 111 successful steps, one absent | Withdraw evidence for the policy file's own text. Other test files had separate checks. |
| `guide_cases` | 39 successful steps, 73 absent | The same exclusion applies to the policy text in that command. These 39 overlap the previous row. |
| `history_scan` | 110 successes, one failure, one absent | The earlier Git scan did not require a separate comparison against each merge parent. [Review](interface-and-merge-checks-2026-12-31.md#changes-that-first-appear-at-a-merge) |
| `pair_and_validate` | 109 successes, three cancellations | The command ran the diagnostic and validated the log. It made no independent comparison with the saved diagnostic. |

The date and run conclusion in each row refer to the workflow run.
The two job conclusions, four selected step conclusions and columns
`wheel_success` and `wheel_cancelled` refer to the numbered attempt. `absent` means no matching step in that record.
It can reflect cancellation or a step that had not yet been added.
The list covers the returned records. It supplies no evidence for expired
records, deleted branches or a new main revision. A reviewer can retrieve
the source data with the GitHub command line while these records remain.
For the second command, `RUN` is the run identifier in the `run` column and
`N` is the positive attempt number.

```sh
gh api --paginate 'repos/sepahead/pid-rs/actions/workflows/ci.yml/runs?per_page=100&branch=main&created=2026-09-05..2026-12-30'
gh api --paginate "repos/sepahead/pid-rs/actions/runs/$RUN/attempts/$N/jobs?per_page=100"
```

### An empty scan could appear successful

The earlier self-test copied the scanner configuration into a test
directory under its own name, `.gitleaks.toml`. With [Gitleaks 8.30.1](https://github.com/gitleaks/gitleaks/tree/v8.30.1)
this reported about zero bytes scanned. Adding a synthetic credential
left the outcome unchanged. The review repeated this comparison with
the checksum-verified Linux x86-64 binary from the workflow on each
of the seven distinct historical configurations among the 111 successful
steps. A copy with the ordinary name `policy-copy.toml` exposed both
the marker and a false alarm in the old policy text on line 85.
That line contained a pattern for a public description. The equivalent
space character class avoids treating the pattern itself as a value.
The current test requires a clean byte copy and detection at the exact
line of each inserted marker. Omitting the file can no longer satisfy it.

The [full-history failure at 51b6029b](https://github.com/sepahead/pid-rs/actions/runs/52400271898/job/162086790453)
reported one finding. The local scan at `8f1f9b6c` reported two.
Each has a separate source explanation.

- In `747e606f` the mathematical guide listed the digest of
  [the image of quoted values](../../assets/figures/quoted-token-boundaries.png).
  Computing SHA-256 on that revision of the image gives exactly the
  listed string. The digest identifies a file.
- In `9b0b0269` the [record reader](../research/wrist-command/record_returns.py)
  selected the field for requested acceleration in metres per second
  squared. The [producer](../research/wrist-command/runs.py) uses the same
  field. That text names a measurement.

The [policy](../../.gitleaks.toml) binds each exception to its path,
complete physical line and value. The pre-existing fingerprint list
is unchanged. The [checker](../../scripts/check-guide-artifact-checksum-scan.py)
compares 174 native cases in pairs and three policy-text cases.
The embedded workflow separately checks the original public values,
near misses and adjacent controls. A split assignment with four leading
spaces exposed a blind spot in the earlier default detector. The added
rule covers selected quoted assignments on a following indented line.
It retains a minimum length and entropy requirement. A passing test
cannot exclude all other formats or prove an absence of credentials.

```sh
set -eu
for opt in '' -O; do
  python3 $opt -I -S -B scripts/check-guide-artifact-checksum-scan.py --scanner "$(command -v gitleaks)"
done
gitleaks git --redact --no-banner --log-opts="--all" .
```

### Which package did the Python job check?

A wheel is the archive that installs a Python package. Here it contains
a compiled extension, a file with the types of its public interfaces,
a marker named `py.typed` and a list of software components in CycloneDX
format. A user needs the calculation library from this project. A package
name alone cannot identify the Rust dependency.

The eight ordinary Python jobs per attempt used the same four assertions
in all 99 reviewed workflow revisions. In 112 attempts these jobs had
869 successes and 27 cancellations. The experimental job used a different
sequence. The old archive step accepted a type file at
`extra/pid_core_rs/__init__.pyi`, a marker in another directory and an
empty directory for a different distribution's component list.
It required only parts of the names. The isolated test used an archive
with those entries and no usable content. With Python optimization the
assertions disappeared. The step then also accepted two unrelated
archives or a single archive without any of the three files.

These are failures of the old archive test. The workflow invoked ordinary
Python. There is no evidence here of a malformed package in an earlier job
or of optimization in those runs. The installation tests and the comparison
of declared types with the installed interface have their own scope.
For example, at `3bed167` all eight ordinary Python jobs and the experimental
job reported success. That does not establish that the archive contained
a usable component list.

The [new check](../../scripts/check-python-wheel.py) runs on the one
new archive before installation. It compares all files with the sizes
and SHA-256 values recorded inside the archive. The record's own row has
no size or digest. It requires the exact package paths, the same interface
declarations as in the checkout, and a type marker that is empty or has
one newline. The source marker has one newline. The built marker was empty.
It reads the component list and compares the two package references with
Cargo's identifiers for the local manifests in this build. The binding
package must list the local `pid-core` exactly once as a direct dependency.
The identifiers can depend on the checkout location. Run this comparison
before moving the wheel. The experimental build can include more components.
The check does not validate the entire CycloneDX specification or authenticate
the compiled code. An archive can give a consistent but false account of
its own contents. The directory must stay unchanged up to installation.

On macOS with Rust 1.99.1 and maturin 1.14.1, the review used five new
builds. It tested CPython 3.11 and 3.12 with NumPy 1.26.4 and CPython
3.13 and 3.14 with NumPy 2.5.1. All four default builds passed 26 tests
each. The 40 tests that require the experimental feature were inactive
in those builds. A fifth build with that feature on CPython 3.14 ran
all 66 tests and passed. Both Python modes checked all five archives.
The comparison of the installed interface with the type declarations
passed for each default build. These local runs share source and hardware.
Each platform needs its own build. [Reproduction steps](../../scripts/README.md#check-a-python-wheel)

## Select the source before building

The [registry package named pid-core](https://crates.io/crates/pid-core)
and its [documentation](https://docs.rs/crate/pid-core/0.1.0)
identify a proportional, integral and derivative controller.
This repository computes partial information decomposition. The shared
abbreviation does not establish a common source. The registry also
resolves the underscore spelling to the existing package. For this
project use a [specific Git revision](../../README.md#source-use-and-registry-status)
or a local checkout. The package documentation links now identify the
project files. The [release workflow](../../.github/workflows/release.yml)
stops before checkout or upload. A release needs reviewed names, dependency
edits, migration instructions and a fresh release decision. A package test
or a dry run makes no public release. The historical tag keeps its meaning.

The [mail map](../../.mailmap) supplies a display correction for the exact
machine name and address at `dcdde621` and `37769a86`. Under the project's
[single-maintainer policy](../../AGENTS.md#commit--attribution-policy-read-first),
the mapped view has one identity across the 470 commits examined.
The raw author and committer fields remain unchanged. Two near matches
remained unmapped. A display rule cannot independently establish who
operated a machine.

## Review and decisions

The first pass reproduced the failures at the named revisions.
Separate written model reviews examined the workflow, custody, package
identity and original output handling. The second pass compared the
data with direct calculations and challenged the checks with altered
inputs. The third pass traced changes through programs, published
commands, package metadata, the catalog and its dependent reports.
The models shared repository access and prior evidence. Two archive reviews
also identified the difference between the source and built type marker.
One returned a partial observation before it stopped. Neither supplied
a separate build. Separate
analyses reduce common implementation errors. They cannot establish
independent data, custody, institutions or human review.
The inputs and outcomes were visible during repair. No prospective
experiment or selection-independent benchmark is claimed.

| Alternative | Required assumption, cost and failure | Decision and reason to reconsider |
|---|---|---|
| Leave prior checks unchanged | No development cost. Requires complete earlier checks, contradicted by the failures above. | Reject. Retain the old outcomes for comparison. |
| Restore the earlier workflow | Cheap. Deletes three real checks. | Reject unless those checks move to a separately verified route. |
| Trust a checksum alone | Quick check of bytes. A weak predicate can have the expected checksum. | Use together with explicit commands, behavior and adverse cases. |
| Compare only final test counts | Cheap. A missing row can hide behind a successful summary. | Require each row and its status. Revisit for a different test report format. |
| Repeat only the older library | Requires the original history. It cannot test updated code. | Retain alongside current builds. |
| Count and score rows directly | Uses the same inputs and no decomposition. It checks frequencies, decisions and losses. | Retain as the simplest scientific comparison. It cannot alone identify the compiled routine. |
| Infer a scientific result from process success | Cheap and invalid for the default diagnostic. | Reject. Read both the execution record and the scientific verdict. |
| Follow every recorded path | Needs trust in external data and may open an unintended location. | Reject. Use a location chosen by the consumer. |
| Disallow every repeated export | Simple. Prevents safe regeneration. | Reserve the names and protect known original bytes. Require isolated output directories for concurrent writers. |
| Exempt a whole path from scanning | Cheap. Can hide a separate value on the next line. | Reject. Bind the complete line, path and value, then test adjacent markers. |
| Rename both packages immediately | Changes dependent manifests, public interfaces and deployment. | Defer until a reviewed migration. Block publication meanwhile. |
| Set `publish = false` in both manifests | Prevents uploads, including a required package dry run that then fails before validation. | Use a release-workflow stop. Manual publication outside that workflow remains a separate risk. |
| Check archive names only | Cheap. Directories and misplaced files passed. | Read the exact files and check their contents. |
| Rely on installation alone | A cached package or a missing component list can go unnoticed. | Install the checked archive by path and test the interface separately. |
| Rewrite the two historical commits | Changes descendants and destroys the old source identities. | Preserve history. Correct display with the exact identity pair. |

The following checks name the scope of the review. The count of questions
has no evidentiary value by itself.

| Area | Five questions examined | Result or limit |
|---|---|---|
| Source | revision, ancestry, bytes, permissions, regular files | Historical and current identities are separate. |
| Workflow | trigger, ordering, duplication, deletion, comments | Test exact commands and retain job-level outcomes. |
| Execution | executable, feature set, build profile, termination, timeout | Build both profiles. Empty or failed processes earn no execution credit. |
| Reports | test names, modules, multiplicity, final counts, diagnostics | Require every expected row. |
| Numerical checks | units, rounding, comparison order, boundary equality, negative controls | Retain the exact decimal and binary64 cases. |
| Scientific identity | target, source grouping, shared exclusions, Shannon information, task loss | No inference transfers between these quantities. |
| Sampling | observer, subject, repeated input, reuse across builds, independence | The repeats use the same inputs. |
| Alternatives | direct counts, direct loss, source omission, retraining, other PID measures | No model comparison or design gain follows from file checks. |
| Faults | stale files, path alias, interrupted output, partial writes, concurrent change | Some changes remain outside the stable-directory assumption. |
| Scanner | rule identity, paths, marker position, ignored names, adjacent values | Positive and negative controls are necessary. |
| Publication | package source, version, maintainer display, release block, historical tags | No release or identity attestation. |
| Presentation | tables, report inputs, PDF bytes, links, preserved failures | The catalog update alone supplies no stronger evidentiary status. |
