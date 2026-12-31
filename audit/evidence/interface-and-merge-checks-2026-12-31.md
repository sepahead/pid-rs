# Which changes could a successful job miss?

Sepehr Mahmoudian · 31 December 2026. Cite the revision containing this
record. The starting revision for this review was
[7ae321a745231fbf180e1499b194edaafad41d73](https://github.com/sepahead/pid-rs/tree/7ae321a745231fbf180e1499b194edaafad41d73).
The checks in this record concern software and retained evidence. They
give no new physical observations or statistical guarantees.

A program imports a public Rust type from a library. If the library
removes the type, the old program can stop compiling. In this example,
the job that should have reported the change completed successfully.
It checked zero rules. In another job a scan could miss a line added
when a developer combined two branches.

| Decision | Earlier observation | What to use now |
|---|---|---|
| Can an earlier caller still use the same Rust types? | All 70 available main-branch logs report zero active rules. | Check the selected source, features and rules. Compile the actual caller. |
| Does the history scan include a line added only at a merge? | A controlled example passed undetected under the old command. | Compare the merge with every parent. Test a new line that disappears before the final version. |
| Did the preservation check reach the proofs? | A changed catalog checker stopped one job before its comparisons. | Keep that failure. Check the live dependencies and the archived evidence separately. |
| Did a Lean proof fail on Python 3.15? | A self-test stopped at a comparison of Python syntax. | Check the parser first. Record a separate execution of the proof checker. |

[Commands](../../scripts/README.md#which-code-and-which-history) ·
[Attempt data](interface-and-merge-checks-2026-12-31.tsv) ·
[Earlier review](verification-and-packages-2026-12-30.md)

## A program that no longer compiles

The Git tag `v0.9.0` identifies source `a9a27515`. Later source still
declared version `0.9.0`. The [change at dab6d50d](https://github.com/sepahead/pid-rs/commit/dab6d50d)
distinguished the contribution at one observation from an average
over observations. A caller could previously import
`pid_core::stable::categorical::SxAtom`. The later types are
`SxPointwiseAtom` and `SxAveragedAtom`. The sample frequency field
`prob` became `empirical_probability` on `SxPointwise2`, `SxPointwise3`
and `SxPointwiseN`. The new name distinguishes the recorded frequency
from an unknown population probability. See the [migration guide](../../MIGRATION.md#same-version-different-source).
This is a deliberate change during review. It can still break an old
program.

**Test the caller.** Build `pid-core` with default features on each
source in a fresh directory using Rust 1.98.0. Use the source's own
`Cargo.lock`. Compile the following client as a separate program.

```rust
use pid_core::stable::categorical::SxAtom;
fn main() {
    let _: Option<SxAtom> = None;
}
```

Use `cargo build --locked -p pid-core --lib --message-format=json`.
In the compiler artifact for the `pid_core` library, select its single
`.rlib` path. Pass this path to `rustc --edition=2021 client.rs` with
`--extern pid_core=PATH`. For each distinct directory that contains
a compiler artifact, add `-L dependency=DIRECTORY`. Substitute paths
for `PATH` and `DIRECTORY`. Repeat twice, replacing both uses of
`SxAtom` by each later name.

| Client type | `a9a27515` | `7ae321a7` |
|---|---|---|
| `SxAtom` | Ran | Missing import |
| `SxPointwiseAtom` | Missing import | Ran |
| `SxAveragedAtom` | Missing import | Ran |

Each failure had only the compiler error `E0432` for that exact import.
This checks the names a caller can use. It does not evaluate an atom.

**Why did the job succeed?** Semantic versioning assigns a required
version change to a change in the public interface. The old fallback
compared `pid-core` with version `0.4.0` when there was no earlier 1.x
tag. It told the tool to assume that a major change was allowed.
The fallback at `91cd811a` checked that the documentation for both
versions could be built. The description at `e50f9b20` also claimed
an inventory of differences. The later `d7de2543` named the earlier
source by commit. The inventory claim was wrong.

The [filter in cargo-semver-checks 0.49.0](https://github.com/obi1kenobi/cargo-semver-checks/blob/v0.49.0/src/check_release.rs#L287-L341)
omits rules whose requirements the proposed change already satisfies.
[The major setting satisfies every requirement](https://github.com/obi1kenobi/cargo-semver-checks/blob/v0.49.0/src/query.rs#L69-L76).
The [hosted job on the starting revision](https://github.com/sepahead/pid-rs/actions/runs/52864838095/job/163655288791)
said `0 checks: 0 pass, 253 skip`. Removing the override alone would
leave a comparison between two different 0.x minor versions. Such a
change can already break compatibility under [Cargo's convention](https://doc.rust-lang.org/cargo/reference/semver.html#change-categories).

**What changed?** The active check starts at the source of
[interface revision 0-4](../../release-scope-1.0.json),
`297c11caeacc7db3aade55a33490f6b16e630a44`. Both libraries were present.
The check asks which changes would violate the tool's strict patch
policy. This is a conservative development test. It makes no promise
of a 1.x release. It can require review of additions as well as removals.

The installation uses Rust 1.98.0 and the locked dependencies of
`cargo-semver-checks` 0.49.0. The independent count from the
[rule definitions](https://github.com/obi1kenobi/cargo-semver-checks/tree/v0.49.0/src/lints)
gave 186 errors and ten warnings at the major level, and 23 errors and
four warnings at the minor level. The tool disables 30 more minor rules
by default. Thus 186 + 10 + 23 + 4 = 223 rules must run. The checker
requires every expected rule name and level and a pass for each.
For each enabled rule, write the lower-case required change, one space,
its identifier and a line feed. Sort these lines by change and identifier.
The digest of the joined lines must match `RULES` in
[the reader](../../scripts/check-rust-interface.py).
The reader checks the actual dependency paths and feature lists in the
temporary programs generated by the tool. A missing comparison, a
repeated rule, a warning or a tool error stops the check.

### Reproduce the differences

Use a fresh checkout of the starting revision. Use the same Rust and
tool versions as above. Keep the Cargo target directory outside ignored
research folders. A first local run inside such a folder failed to
locate the baseline manifest. That failure gave no comparison.
Use one invocation per row and package. Substitute the full commit
for `BASE` and `pid-core` or `pid-runlog` for `PACKAGE`.

```sh
cargo semver-checks check-release -p "$PACKAGE" --verbose \
  --baseline-rev "$BASE" --release-type patch --all-features
```

| Earlier source | Failed rules for `pid-core` | Failed rules for `pid-runlog` |
|---|---:|---:|
| `ad489f5bf5e15c164c599d069a6bee0f338c0e48` (0.4.0) | 7 | 3 |
| `a9a275157237999c8da6ab813130d74f6113dec9` (tag 0.9.0) | 7 | 0 |
| `8f1f9b6cabe0cedb91f87b94c231eed55461ffc3` (parent) | 0 | 0 |

Counts refer to failed rules. A single rule can report many names.
The two sevens are different. For 0.4.0, the core library lost a
derived trait, an enumeration, variants, functions and structures.
A numeric variant value changed and an enumeration acquired a restriction
on exhaustive matching. The log library had that restriction on structures
and enumerations and changes to numeric variant values. For the 0.9.0
tag the core differences concerned added fields, a lost derived trait,
numeric variant values, removed variants, a removed method, a removed
structure and removed fields. The [migration table](../../MIGRATION.md#same-version-different-source)
gives the affected families.

With `--default-features` in place of `--all-features` the tag comparison
for `pid-core` detected the two rules for the removed structure and fields.
The tool returned 100. The checker requires both rules, all four names
and 221 other passes. It repeats that comparison with `--release-type major`.
The same changed source now returns zero and skips all 253 rules. The
reader must reject this output as evidence of compatibility. A second
control renamed only `SoftwareIdentity::package_version` in a disposable
library copy. The active comparison against `297c11ca` reported exactly
`inherent_method_missing` for that method and 222 other passes. The old
major setting missed this change too.

Ordinary and optimized Python 3.11 ran the active comparison against
`297c11ca`. All 223 rules passed separately for `pid-core` with default
features, `pid-core` with all features and `pid-runlog` with defaults.
The checker also refused ten altered results for each combination.
Use [the separate declaration comparison](../../scripts/check-public-api-snapshots.sh)
for the ten recorded feature profiles. A source comparison does not
test Python compatibility, serialized data, numerical behavior or
every consumer. The temporary programs resolve their own dependency
versions. A locked installation alone cannot freeze those versions.
Package content and [wheel checks](../../scripts/README.md#check-a-python-wheel)
have separate inputs. No registry release was made.

## Changes that first appear at a merge

A merge records one result and can have several parents. A line added
while resolving a conflict can first appear in the merge. A later change
can delete it. Scanning the latest files would miss the line. In a
test with Gitleaks 8.30.1, requesting all refs from Git still omitted
the merge comparisons. The [history check](../../scripts/check-history-scan.py)
now requests `--all --full-history --diff-merges=separate --no-renames`.
The last option disables rename detection, so a renamed file appears at its new path as an addition.
The comparison covers additions that the scanner reads from those Git
patches. It cannot cover unfetched refs, unreachable commits, every
binary file or every form of confidential text.

**A small test with a known answer.** Use six lists of public checksums.
The original policy reports 20 lines in each of three lists. With the
three new paths, the same six files report zero. Now create three branches.
Change one digit in each of the 20 checksums at all six paths on the
first branch. Place one line at another path on the second branch.
Append a line with changed syntax beside the allowed lines on the third.
Merge the three parents. Add one new file with the 20 original lines at
a different path in the merge only. Finally restore the clean root files.

| Comparisons requested | Expected and observed matches |
|---|---:|
| Earlier command, without merge differences | 6 × 20 + 1 + 1 = 122 |
| Compare the merge with its first parent | 122 + 20 = 142 |
| Compare the merge with each of the three parents | 122 + 3 × 20 = 182 |

The test checks the commit, path, line, rule and multiplicity for each
match. All tests use public values. A match can appear once per parent.
The number of matches cannot estimate the number of credentials.

**Actual history.** The checkout at `7ae321a7` contained 471 reachable
commits, eight of them merges. The earlier command reported 463 commits.
The first-parent comparison reported 469. The separate comparisons
reported 471 here. A commit without an added line need not contribute
to the scanner's count. The check therefore also requires positive
controls on known additions. With the policy from `7ae321a7` the
separate comparisons found 120 matches at `6a9f087b`, 60 at `287a2857`
and 60 at `6c56afc5`. These are 180 distinct combinations of commit,
file and line, 60 distinct file and line pairs and 20 distinct file
digests. The same bytes recur.

The six lists were identical. A file comparison reproduced all 3,257
digests in each list from the same macOS arm64 Lean 4.34.1 installation.
A second digest program checked the 20 selected files. The [policy](../../.gitleaks.toml)
adds only the three missing paths to the existing test for the exact
key and value on a complete line. The old policy and the controls remain
available for comparison. The corrected scan reproduced the 240 previous
matches with the earlier policy and reported none under the revised
policy on the same history. Both the macOS and Linux scanner runs
included the merge controls. The Linux run used Git 2.39.5 in a local
container. It is separate from hosted execution.

## Which earlier jobs are affected?

The [table](interface-and-merge-checks-2026-12-31.tsv) extends the
[earlier register](verification-and-packages-2026-12-30.tsv).
A row identifies one attempt by the run number and attempt number.
All 112 rows belong to the same 99 main-branch runs as in that register.
The scope ends before the repair. Neither the separate verification
branch nor subsequent runs enter these totals.

- `sha` identifies the job's source commit. `history_scan` retains the
  earlier Git step's outcome. `merge_count` counts reachable commits with
  more than one parent, including the selected commit. `merge_head` is
  one if the selected commit itself is such a merge and zero otherwise.
- `package_job` identifies the package job. `package_conclusion` is
  the job outcome. `semver_step` is the outcome of the version comparison
  within it. `tool_version` is the version named in that workflow.
- `log_status` says whether the comparison rows could be read from the
  job log during this review. A dash in `checks` or `skipped` means the
  count was unavailable. The pair 0 and 253 is an observed result.

**Package check.** Of 110 successful version steps, 70 had readable
logs from 57 source commits. Every available log reported zero checks,
zero passes and 253 skipped rules. The 40 remaining successful steps
have the same fallback in their source. Their earlier command output
was unavailable. Two cancelled jobs had one missing and one skipped
step. None of these 112 rows supplies a positive compatibility comparison.
This conclusion leaves separate tests and archive observations intact.

**History check.** Of 110 successful Git scans, 95 had at least one
merge in the known ancestry. Ten of those attempts, from five runs,
used a merge as the selected commit. Counting distinct commits gives
82 with a merge among 97 successful source commits. The other 15 attempts
had no merge in the selected ancestry. Their fetched refs might still
have included other branches. These counts describe possible omissions,
without assigning a finding to an unobserved earlier checkout. The
earlier failure and absent step retain those outcomes.

**Recount.** Use the [GitHub queries](verification-and-packages-2026-12-30.md#what-the-scanner-read)
with the exact run and attempt. Select the job named `Package + semver +
unused dependencies`. Match the attempt, source and job identifier.
Select the step named `Check SemVer against the latest earlier 1.x tag`.
Use `gh api "repos/sepahead/pid-rs/actions/jobs/$JOB/logs"` with the
job identifier in `JOB` while the provider retains the logs. Inspect
only the comparison rows. The [local recount](../../scripts/check-interface-attempts.py)
checks the retained tables against each other, walks Git parents
and tests six altered entries. It cannot retrieve lost logs. Repeated
attempts use the same source. They are not independent samples.

## Which verification ran?

**A stale catalog reference.** In [the failed job](https://github.com/sepahead/pid-rs/actions/runs/52864838095/job/163655288447)
at `7ae321a7` the checker stopped at the expected file digest for
`scripts/check-method-catalog.py`. The [earlier changes](verification-and-packages-2026-12-30.md)
revised the limits on a represented-coordinate calculation and a
diagnostic sweep. The catalog checker changed only its expected
digest of the reviewed authority. The preservation check for arithmetic
used by the Kraskov–Stögbauer–Grassberger estimator still required the
old file. Both the positive check and the controls needed the revised
reference for this one component and the digest of the six-component
list. The historical source files and their tests remain unchanged.

With the revised references, the [preservation checker](../../scripts/check-ksg-harmonic-revision-v4-preservation.py)
and its [controls](../../scripts/check-ksg-harmonic-revision-v4-preservation-self-test.py)
ran under Python 3.11 in ordinary and optimized modes. The separate
historical replay compared exit status and both output streams for 241
mutations of the full suite and 147 of the narrower suite in both modes.
The current self-test rejected 36 changes. The [index check](../../scripts/check-ksg-revision4-terminal-index.py)
rejected 54 further changes in its self-test. A historical attempt that
failed still failed. These commands do not change the [terminal
decision](../../AGENTS.md#current-exact-c12-terminal-boundary).

**Why Python 3.15 stopped.** The archive self-test compares a syntax
tree for the checking program with a reviewed digest. The same source
passed on Python 3.11.6, 3.12.16, 3.13.7 and 3.14.9 and failed on
3.15.0 before the complete test. The [Python syntax reference](https://docs.python.org/3.15/library/ast.html#ast.Import)
explains the `is_lazy` field. Every difference in the measured syntax
trees was an extra integer zero at one of 16 `import` and five `from`
statements. The zero means that the source has no `lazy` modifier.
The test omits exactly that field and value on those two node types.
It keeps the two original syntax digests and the exact file digest.
It does not infer import behavior from source syntax alone.

All 740 original rejections and 21 accepted controls matched across
the five Python versions and both modes. The [additional tests](../../scripts/check-custody-imports.py)
rejected both changed import statements and ten malformed flags in
3.15. The hosted job previously selected Python 3.12. The failure on
3.15 does not invalidate a recorded 3.12 result. The historical
[correction receipt](lean-4.32.2-darwin-aarch64-route-correction-p2-2026-08-08.receipt.json)
still identifies its own earlier self-test.

**A separate execution.** The [archive checker](../../scripts/check-lean-toolchain-custody.py)
uses different inputs from its self-test. The local repeat on Apple
silicon used the [original Lean 4.32.2 package](https://github.com/leanprover/lean4/releases/tag/v4.32.2)
and the [reviewed metadata](../formal/lean/toolchain-release-v4.32.2.json).
The file contained 550,165,784 bytes. Both local runs used Python 3.13.7,
first in ordinary mode and then with optimization. The archive digest
matched before and after each check. The extracted tree stayed equal.
Each nested regression reported three compilations and three fresh
kernel replays. The result requires separate publication
to count as a new custody receipt. This repeat provides no new
qualification of Linux, the active Lean projects, or any mathematical
statement. It leaves the [earlier failure](lean-4.32.2-darwin-aarch64-strict-replay-q1-2026-08-08.failure.json)
unchanged.

### Application checks on the same recorded inputs

The following local repeats used the study sources at `7ae321a7` and
their own pinned inputs. Each ran in ordinary and optimized Python.
The modes are checks of the code. Their agreement cannot increase
the number of subjects, recordings or independent trials.

| Source and question | What ran | Limit |
|---|---|---|
| [Decision comparison](../research/result-map/decisions/REPLAY.md). Which rule wins at each price? | CPython 3.11.15 read the records and tested 23 changes. A separate Lean 4.33.0 execution checked 14 terms and 17 example pairs. Z3 4.16.0 and cvc5 1.4.2 each checked 15 questions and one changed count. | A conclusion about decisions requires the specified costs and rule class. |
| [Spiking readout](../research/spiking-readout/REPLAY.md). Does the training choice reduce the evaluated loss? | CPython 3.11.15 recomputed the two recorded simulator comparisons and seven figures. Rust 1.91.1 rebuilt `ffb2168b` and matched 236 outputs. The three Lean and solver replays covered 6, 4 and 11 terms, with 19, 19 and 25 questions per solver plus an altered count on each route. | This repeats calculations on shared observations. No fresh simulation or independent replication. |
| [Matching labels](../research/partition-agreement/README.md). Which patterns can a relabelling preserve? | CPython 3.13.7, Rust 1.99.1 and archived source `9ccb3580`. Both debug and release readers checked 54,337 tables and 11 adverse inputs. The recorded trains, figures, robot controls and [imaging comparisons](../research/recorded-imaging/REVIEW.md) also ran. | A recording reused across builds supplies one input. These data do not establish clinical performance. |
| [Fault tolerance](../research/fault-tolerant-shared-exclusions/REVIEW.md#reproduce-the-december-checks). Do the dense calculations reproduce the earlier output? | CPython 3.14.6 with NumPy 2.4.6 in an isolated environment, with site packages enabled. The unaltered output and the 21 diagnostic refusals matched the retained files byte for byte. | `-S` disables the site packages these particular tests require. A missing dependency gives no mathematical verdict. |

The spiking comparisons used the same Lean and solver versions as the
decision comparison. The [three-source mean check](../formal/sxpid3-decoded-real-means/README.md)
has a different Linux procedure. Identify that workflow by revision and
run number before attributing a hosted result to any checkout.

## Review and scope

This was a retrospective review of exposed outputs. Separate written
reviews challenged the package comparison, the history scan and the
syntax change before integration. The reviewers shared the repository
and its dependencies. The review did not supply external human sign-off,
a new scientific sample or independent mathematical confirmation.
The [earlier review questions](verification-and-packages-2026-12-30.md#review-and-decisions)
apply to the same software and evidence. No proof, estimator, training
example, reported figure value or scientific threshold changed here.

| Alternative | Reason for the decision |
|---|---|
| Leave successful jobs unchanged | Rejected. Real changes could escape both checks. |
| Compare only version strings | Rejected. Both sources say `0.9.0`. |
| Permit a major change | Retained as a control. It skips every rule. |
| Use only the tagged baseline | Retained for the expected migration. Routine checks need a reference after the intentional change. |
| Fail only for removed items | Too narrow for added fields in a public structure. |
| Use snapshots alone | They compare ten profiles but do not test how the rule checker reacts to a removal. |
| Require named rules and changed examples | Selected. Review the list again if the tool, interface or policy changes. |
| Scan the final files alone | A deleted line can survive in history. |
| Compare one merge parent | It can miss a difference relative to a different parent. |
| Exempt a directory or digest shape | Rejected. This would also exempt a changed value. |
| Exclude Python 3.15 | Would leave a supported invocation broken. |
| Omit the import flag for every value | Rejected. A real syntax change must still be detected. |
| Accept a second whole-file digest | Does not explain or limit the tolerated difference. |
| Compare each syntax field and preserve actual modifiers | Selected. Recheck the parser if the language changes again. |
