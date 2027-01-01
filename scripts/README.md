# scripts

[![License: MIT OR Apache-2.0](https://img.shields.io/badge/license-MIT%20OR%20Apache--2.0-blue.svg)](#license)

Operational helper scripts for maintaining **pid-rs** and its downstream consumers.

## Check a Python wheel

A wheel is an installable Python package. Run these commands in a fresh
Python environment from the repository root. This example uses CPython
3.14 and the default features. Use an empty output directory. Keep the
checkout, toolchain and directory unchanged between the build, the two
checks and the installation.

```sh
set -eu
python -m pip install maturin==1.14.1 numpy==2.5.1 pytest==9.1.1 mypy==1.19.1
mkdir -p .local
mkdir .local/wheel-check
maturin build --release --locked --manifest-path crates/pid-python/Cargo.toml --out .local/wheel-check
python -I -S -B scripts/check-python-wheel.py .local/wheel-check
python -O -I -S -B scripts/check-python-wheel.py .local/wheel-check
python -m pip install --no-index --no-deps --force-reinstall .local/wheel-check/*.whl
python -m pip check
python -m pytest crates/pid-python/tests -q
python -m mypy.stubtest pid_core_rs --allowlist crates/pid-python/stubtest.allowlist
```

To exercise the experimental functions, repeat the build in another
environment with `--features python-experimental` and a new directory.
Repeat both archive checks, the installation and `pip check` for that
directory. Then run `PID_CORE_RS_EXPECT_EXPERIMENTAL=1 python -m pytest crates/pid-python/tests -q`.
The interface comparison above covers the default build.

The [archive checker](check-python-wheel.py) checks file contents,
type declarations and the direct dependency between two local packages.
Cargo identifies both packages from this checkout. A wheel can carry
local build paths. Inspect the records before distributing it.
The test assumes trusted tools and stable inputs. It does not certify
the origin of a compiled binary. See the [earlier failures and corrected
scope](../audit/evidence/verification-and-packages-2026-12-30.md#which-package-did-the-python-job-check).

## Publication authorship

`python3 scripts/check-publication-authorship.py` uses `pypdf` to check that each
current report in `output/pdf/`, plus the discovery blueprint, names Sepehr
Mahmoudian on its first page and in its PDF Author metadata. It does not review
mathematics or certify layout. See [authorship and citation](../AUTHORSHIP.md) for
historical artifacts and third-party sources.

The blueprint PDF checker also accepts `--authorship-only`. This mode checks the author
change against preserved prior bytes without repeating the full publication build or transferring
an old visual review to the new PDF. The workflow checker retired this mode with its October 2026
republication; `check-workflow-publication-history.py` keeps the retired result verifiable.

## Cargo-deny toolchain preflight

`check-cargo-deny-toolchain.sh` is the local execution-environment guard for the two Just recipes
that run cargo-deny. It requires `cargo deny --version` to emit exactly one
`cargo-deny 0.20.2` line on standard output, nothing on standard error, and status 0. This exact
check matters because cargo-deny 0.19 and 0.20 place shared command-line options differently: the
repository and CI use the 0.20.2 grammar, so an older local binary can pass earlier work and then
fail deterministically at a late policy command. `just deny` and `just certified-sxpid` run the
preflight and its 12-case suite before their cargo-deny command. `just release-audit`
reaches the same guard through its existing `deny` prerequisite after its base lint, test, docs,
and MSRV prerequisites and before the expensive formal lanes.

The self-test accepts two exact effective-dispatch controls and rejects ten wrong, malformed,
missing, or shadowed-dispatch cases. It demonstrates that `PATH` precedence alone does not
determine literal `cargo deny` resolution. A raw `cargo deny` command bypasses this repository
preflight. The version string is not binary authenticity, and the probe does not atomically bind
the executable later launched by another command; CI separately pins its installation route.

```text
scripts/check-cargo-deny-toolchain.sh
scripts/check-cargo-deny-toolchain-self-test.sh
just deny
```

## Immutable KSG C3 and hosted-follow-up replay

`check-ksg-c3-checkpoint.sh` pins the published C3 parent, commit, tree, exact 19-path precommit
status, and both phase-verifier source digests. It replays the phase checker in normal and
optimized modes on a clean no-local clone of the checkpoint, then reconstructs the exact
parent-plus-overlay candidate in a second no-local clone and runs both checker modes plus both
351-case hostile self-test modes. This split is necessary because the hostile suite creates the
reviewed C3 commit and malformed descendants; starting that suite from the already committed tree
would erase the fixture delta. Git routing/configuration is scrubbed, Python uses `-I -S`, and the
precommit status is checked before and after the hostile runs. Before creating any clone, the
wrapper sets umask `022`: Git otherwise materializes tracked verifier sources as mode `0700` under
a restrictive caller umask, which the exact-source loader correctly rejects as noncanonical. The
private `mktemp` scratch root remains owner-only. A third no-local clone then checks out the exact
settled hosted-follow-up commit, rejects alternate/graft/shallow/replacement routing, and invokes
that commit's digest-bound normal-mode supervisor, which in turn compares checker and
child-self-test receipts across both Python modes. It then runs one final exact checker and repeats
clone/routing/source postconditions. Replaying the follow-up at its own immutable commit preserves
the one-child topology rule; the checker is not weakened to accept the current descendant.

```text
scripts/check-ksg-c3-checkpoint.sh
```

The wrapper establishes replay of the immutable C3 phase envelope and exact hosted-follow-up
engineering commit. It does not adjudicate the current descendant or imply arithmetic, estimator,
PID, statistical, hosted-CI, remote-authenticity, or security-clean success. Its long-lived C3
hostile children are bounded by the hosted job's finite timeout rather than a portable per-child
process-group supervisor.

`check-c3-hosted-followup.py` is the separate direct-child custody boundary for the engineering
correction after that checkpoint. It requires isolated/no-site Python, an exact reviewed path and
full-blob policy, equality of every protected C3 blob, a single unsigned direct child with the
reviewed human author/committer metadata, and a caller-supplied tree/checkpoint pair. Metadata does
not authenticate mechanical authorship. It recursively parses and rehashes each raw tree object
and blob, rejects empty tree paths, and brackets a single-linked private index whose
header/count/checksum, stage-zero entries, flags, and forbidden cache/indirection signatures are
checked without enabling filesystem monitoring. An independent bounded descriptor walk compares
the exact regular-file inventory and every implied directory, including special nodes and empty
directories that Git inventory can omit. The exact-source runner freezes the declared source size
and digest, captures at most 262,144 bytes through the retained no-follow leaf/path from the
filesystem root, verifies that capture before compilation or execution, then freshly traverses and
compares the path at the endpoint. The
checker applies pre-allocation object/file/aggregate/output/time budgets. Those are
application-visible bounds, not hard RSS, Git-internal allocation, filesystem-liveness, or
denial-of-service theorems. Its self-test attacks the policy, source entry, lifecycle, Git context,
object graph, index metadata and topology, wrapper pins, workflow commands, Rust regression seam,
modes, resource boundaries, receipt authority, and protected projection in normal and optimized
Python. Mutation-target families are correlated bookkeeping labels, not independent evidence.
The reviewed overlay contains exactly 13 paths (eight modified and five added), leaving 552 anchor
paths in the protected projection. The only SxPID2 claim-checker changes are three complete-byte
container/document digest rebinds for the mutable workflow, `justfile`, and this README, plus the
exact reviewed certified-method projection from `method-catalog.json`; its frozen
revision-1/2/3 authority, semantic checks, mutation logic, evidence, formal sources, and PDFs are
unchanged. The source
inventory contains 109 hostile cases in 18 bookkeeping families and declares 88
mutation-attributable verifier-target launches (86 checker and two self-test), while 22 local
receipt mutations launch no verifier target. Thirty-eight separately named deterministic harness
controls are also outside that count. These inventory values are not execution credit.
The runner normalizes only its own child-process umask to `0022`, because Git otherwise applies a
caller's restrictive umask to private checkout leaves that the checker correctly requires to be
canonical `0644`/`0755`; the self-test's containing temporary directory remains `0700`. This does
not repair or authenticate pre-existing worktree permissions.
Under the hosted supervisor, checker validations and child suites have explicit deadlines; a
standalone runner self-test has no separate whole-suite deadline beyond its caller. Both dedicated
verifiers require GIL-enabled CPython 3.11 through 3.14, the main and only enumerated Python thread,
unblocked/unpending `SIGALRM` and `SIGINT`, and actively reset inherited `SIGCHLD` actions to
`SIG_DFL` before any `Popen`. They install nonraising fixed-slot recorders for `SIGALRM`/`SIGINT`,
mask those signals from before each child launch through reap, post-reap `ESRCH`, and local-resource
closure, then restore the prior mask before adjudicating the deferred flags. The fork child unblocks
the pair in `preexec_fn` under that single-enumerated-thread premise. This does not authenticate
CPython, its standard library/extensions, or unenumerated native threads, and Python documents
`preexec_fn` as unsafe in the presence of threads. Child I/O and cooperative deadlines are bounded;
hard asynchronous preemption during an owned child lifecycle is not claimed. Exceptional cleanup
signals the owned original process group only before reaping its leader and retries post-reap
observation only to explicit `ESRCH`. Persistent post-reap presence or `EPERM` fails closed without
signaling or claiming reclamation. Other signal dispositions and masks are neither normalized nor
authenticated. In particular, inherited `SIGTERM`/`SIGHUP` dispositions are unauthenticated and
are not converted into cleanup exceptions; `SIGKILL` remains uncatchable.
The following direct commands are historical/development commands for a detached exact-f6 clone
or a deliberately constructed precommit fixture only. They are not operational descendant gates:
the one-child topology correctly rejects current f7-or-later `HEAD`. Local diagnostic mode emits a
distinct diagnostic/no-credit status and is explicitly no-credit:

```text
scripts/check-c3-hosted-followup.sh normal checker --diagnostic-without-external-custody
scripts/check-c3-hosted-followup.sh optimized checker --diagnostic-without-external-custody
scripts/check-c3-hosted-followup.sh normal self-test
scripts/check-c3-hosted-followup.sh optimized self-test
```

The direct-child gate remains frozen and valid only for the exact implementation child. CI replays
it at that immutable commit through `check-ksg-c3-checkpoint.sh`; it does not apply the direct-child
predicate to a later descendant. Pull-request checkout still selects the exact PR head rather than
GitHub's synthetic merge. The historical lifecycle expected any later descendant to carry its own
acyclic receipt and hosted result; that is not a live successor instruction. Exact C12 is terminal,
as recorded by the [current revision index](../claims/KSG-INTEGER-HARMONIC-001/revision-index.md)
and the [Lean 4.33 freeze/replay record](../audit/formal/LEAN_4_33_FREEZE_AND_REPLAY.md).

## Release-scope checks

`check-release-scope.py` makes canonical, schema-validated `release-scope-1.0.json` authoritative
over the rendered `RELEASE_SCOPE_1_0.md`. It parses every direct `pid-core` re-export and public
module declaration, checks even symbol-empty parent modules, verifies Cargo feature closure and
every committed API-snapshot digest, compares the exact stable-namespace signature diff for every
complete activation profile, and requires an explicit `not_claimed` record for each optional
ecosystem integration. It also binds the embedded public Rust declaration-signature epoch/revision
to a repository-history-relative registry containing the exact source commit/tree, immutable
revision-scoped profile paths and digests, and the generation host/rustdoc target/tool/toolchain/
format. The
checker examines the source anchor, HEAD, every direct HEAD parent, and every commit that
`git rev-list --full-history HEAD -- <registry-path>` reports. Each retained registry must be an
exact prefix of the current registry, and comparable reachable states must preserve one another;
the source-to-evidence boundary appends at most one contiguous record. Source commits advance
monotonically by Git ancestry, and only the immutable revision-1 source may lack a historical
registry. For each snapshot path, the checker examines its binding commits, HEAD and every direct
HEAD parent, and every commit in its own full path history. Once a committed registry binding is an
ancestor of a checked state, the path must exist with the exact registered byte digest. Earlier
pre-binding path states and a path first bound only by the current uncommitted registry remain
outside that historical interval; current working-tree bytes are still checked exactly. These
claims cover the complete non-shallow history reachable from the checked HEAD. They do not cover a
never-merged branch that is no longer reachable, deleted references, or an externally replaced
repository history without an independent witness. This is not a cryptographic signature,
transparency log, or external timestamp. Its mutation tests include out-of-line modules,
parent-module exports, public extern crates, exported macros, combined-feature API, snapshot-source,
approval-binding, feature, SemVer, schema, profile, conditional-leak, generic-impl classification,
full-match patterns, non-finite JSON, path, duplicate-key, registry-digest, profile-evidence,
source-binding, identity-binding, ordering, canonical encoding, buried truncation/reissue,
merge-side drop/reissue, snapshot modification/deletion/rename restoration, merged-side snapshot
mutation, multi-parent history, valid pre-binding history, and uncommitted-genesis evidence.
Every Git evidence query uses a scrubbed environment: ambient repository/worktree/object/config,
namespace, shallow-file, replacement, and pathspec routing is removed; default replacement refs
and graft overlays are disabled; and Git's canonical worktree root must equal the repository whose
current files are checked. The history claim still remains relative to the repository objects and
references actually present, not to an external transparency witness.

`check-public-api-snapshots.sh` independently rebuilds all ten feature profiles (including a true
`--all-features` profile) with `cargo-public-api 0.52.0` and the exact nightly recorded in the
machine scope. The recorded host triple identifies the original generation host; it is not forced
onto the checker. The separate rustdoc target triple is passed explicitly on every regeneration.
CI deliberately regenerates that target on its current Linux host and requires identical bytes,
adding one cross-host reproducibility check without claiming build-host portability. The script
first rebuilds the exact historical source commit recorded by
the scope and then the working tree under review, comparing both sets of signatures byte-for-byte.
Every source/profile pair uses a distinct Cargo target directory so same-version build artifacts
cannot cross the evidence boundary. The checker does not rewrite the snapshots. Its self-test adds
a public method in an internal source module without touching `lib.rs` and proves the compiled
signature changes.

Revision 0-4 additionally distinguishes ten logical activation commands from nine physical
snapshot files. The independently generated `--all-features` and `experimental-all` outputs
share one retained path only after exact byte equality is established. All nine new snapshot paths
must first appear together in a single-parent evidence commit whose sole parent is the registered
source commit. `capture-public-api-signature-revision.py` creates the candidate only from that
exact clean source commit; its isolation self-test and the separate topology hostile suite run in
normal and optimized Python. The source commit is deliberately pending and must fail the canonical
release-scope check only because the embedded identity is revision 0-4 while the retained registry
still ends at 0-3. After capture, regenerate the self-excluding current-source manifest and commit
the nine snapshots, registry, scope JSON, identity reference, rendered scope, and manifest together
as the direct evidence child. The historical materializer remains frozen for KSG revision-4 replay;
the revision-0-4 capture and regeneration routes use `materialize-public-api-source-v2.sh`.

```bash
python3 -I -S -B scripts/check-public-api-capture-self-test.py
python3 -O -I -S -B scripts/check-public-api-capture-self-test.py
python3 -I -S -B scripts/check-public-api-revision-topology-self-test.py
python3 -O -I -S -B scripts/check-public-api-revision-topology-self-test.py
PID_RS_PUBLIC_API_TOOLCHAIN=nightly-2026-06-16 \
  python3 -I -S -B scripts/capture-public-api-signature-revision.py
python3 -I -S -B scripts/check-release-scope.py
scripts/check-release-scope-self-test.sh
scripts/check-public-api-snapshots.sh
scripts/check-public-api-snapshots-self-test.sh
```

`materialize-public-api-source-v2.sh` is the current literal-tree boundary used by that gate. It
binds the canonical worktree and recorded commit tree while disabling ambient Git routing,
configuration, replacement/graft overlays, lazy fetching, and alternate ref backends. The
self-test installs a real replacement ref and proves that retained source bytes remain literal.
Git 2.45 or newer is required; effective `export-ignore`/`export-subst` attributes, tracked symbolic
links, and Git submodule entries are rejected because `git archive` cannot otherwise serve as a
literal, confined source-tree materializer. Raw retained bytes and executable modes are checked
without applying Git clean/text filters. Archive extraction also clears tar option variables.
Snapshot generation rejects Cargo configuration in the source directory or any ancestor and clears
the build environment to a documented minimal allowlist (tool paths/home, temporary directory,
locale/timezone, and network-proxy routing) before selecting its own Cargo home and target. A
scrubbed `cargo metadata --locked` preflight rejects stale or missing locks, and lock bytes must
remain unchanged through every declaration build. Version 2 also receives one already-resolved,
absolute Python executable and requires Python 3.11+ with `-I -S -B`; it does not re-resolve the
interpreter from a hostile path. The capture and snapshot routes also resolve rustup once and put
that executable's proxy directory first in the isolated build `PATH`. This matters because
`cargo-public-api` starts Cargo internally: an unrelated system Cargo earlier in the caller's
`PATH` can otherwise silently lose the selected nightly and fail only when rustdoc sees `-Z`.
The hostile suite installs such a competing Cargo and requires the rustup proxy to win.
`materialize-public-api-source.sh` is retained byte-for-byte as a historical KSG preservation
component and is not the revision-0-4 capture route.

The scope is a release-candidate claim boundary, not reviewer approval or scientific-validation
evidence. Its profile comparison fails closed on any unrecorded stable-namespace feature delta;
the current scoped profiles isolate feature-only additions under the experimental namespace.

The evidence update is intentionally two-phase. The registry's source commit contains the code
whose declarations are captured; the following evidence commit adds the immutable snapshot bytes
and registry entry. Consequently, `git show <source-commit>:<snapshot-path>` is not the verification
rule and may report a missing or older file. `check-public-api-snapshots.sh` instead rebuilds the
source commit with the recorded toolchain and tool on the checker's current host, then compares
that output with the retained snapshot bytes. Keep the two commits adjacent, run the complete gate
on the evidence commit, and push them together; the source anchor alone is not a release candidate.

For a later declaration-evidence revision:

1. Update the public code and embedded epoch/revision/scope/status, then commit that exact source
   anchor without rewriting earlier registry entries or immutable snapshot files.
2. Generate every activation profile into a new revision-scoped directory using the recorded
   nightly and `cargo-public-api` version.
3. Append one registry record with the source commit/tree, generation metadata, profile paths, and
   exact digests; update the canonical release scope and any source/schema constants it binds.
4. Update the method catalog and software-identity reference hashes, regenerate `METHODS.md`,
   `RELEASE_SCOPE_1_0.md`, and assurance evidence, then run all checker mutation suites and the
   ten-profile rebuild before committing the evidence update.

The genesis commit/tree constants are permanent for registry schema revision 1. The history and
ancestry checks require a complete, non-shallow checkout of the objects reachable from HEAD;
shallow clones and source archives cannot perform this gate without fetching the recorded commits.
Fetching reachable history still cannot recover an unmerged branch whose references and objects
are absent or detect wholesale replacement without an independently retained remote or witness.

## Software-identity checks

`check-software-identity.py` validates the closed, canonical identity reference embedded in every
`pid-core` build. It keeps public Rust declaration-signature epoch/revision/profile scope/status,
the exact Cargo feature inventory, Cargo-package versus layout-matched-workspace source states, and the
explicit absence of binary attestation separate. Its two SHA-256 references bind the exact raw
canonical repository-file bytes of the method catalog and proposed release scope for forensic
comparison only. Layout-matched workspace builds verify those current files; package builds carry
the manifest values and need not contain or re-verify the repository-relative paths. Matching them
does not establish API compatibility, estimator validity, application validity, data quality, or
executable equality.

The checker rejects duplicate keys, unknown fields, unsafe paths, symlinks, stale or noncanonical
referenced JSON, feature drift, digest-domain substitution, a detached build-script manifest, and
package archives that omit identity sources. For the Python stub it checks every identity
`TypedDict` base and field, the exact root and stable return graph, special-form import provenance,
the zero-argument/root and self-only/stable call shapes, the stable alias, and public exports;
decorators, executable bodies, protected-name shadowing, conditional redefinitions, and non-field
record bodies fail closed. The mutation suite exercises those
failures and the Rust integration tests additionally cover malformed Cargo metadata, unrelated
enclosing Git repositories, symlink escapes, exact source-commit binding, and stable
serialization. Python tests require the nested dictionary, derived from Rust serialization, to
match the closed field and state contract.

```text
python3 scripts/check-software-identity.py
python3 scripts/check-software-identity-self-test.py
```

## Method-catalog checks

`check-method-catalog.py` keeps [`method-catalog.json`](../method-catalog.json), the generated
[`METHODS.md`](../METHODS.md) rendering, source-level catalog markers, release-scope family links,
feature names, implementation paths, and external-reference/unsupported declarations coherent.
The catalog distinguishes paper-defined methods, paper-derived compositions, project-defined work,
external reference code, and requests with no implementation. The checker also binds every
deprecated migration callable to its exact scientific owner rows and requires an experimental
composition to name any research-only dependency boundary in its constraints. Intentionally
unmapped CLI/run-log/composed rows have exact entry-point policies rather than escaping namespace
validation.

The checker and its mutation self-test require Python 3.11 or newer because they read Cargo
manifests with the standard-library `tomllib` module.

**“New in pid-rs” means implementation, API, composition, diagnostic, or engineering work new to
this repository; it is not a claim of scientific novelty.** Passing the checker establishes
internal metadata and path coherence only; it does not establish a theorem, literature priority,
estimator validity, or independent review.

```text
python3 scripts/check-method-catalog.py
python3 scripts/check-method-catalog-self-test.py
```

## Ecosystem capability checks

`check-ecosystem-capabilities.py` validates
[`ecosystem-capabilities.json`](../ecosystem-capabilities.json) and regenerates
[`ECOSYSTEM_CAPABILITIES.md`](../ECOSYSTEM_CAPABILITIES.md). The closed contract projects the
method catalog and assurance registry onto four exact historical consumer snapshots. It binds the
method catalog, assurance registry, release scope, and retained repository snapshot by raw digest.
It derives local method maturity, release families, source identities, and `not_claimed`
integration states from those authorities. Present evidence must match its method-validation or
assurance-layer authority, artifact role, layer status, and layer tier. Multi-family requirements
need class-appropriate evidence for each family. Each missing evidence class must have an owned
gap. A reviewed semantic projection binds the source-derived needs, required evidence classes,
method routes, assumptions, limitations, gap responsibilities, and retained boundaries. Changing
one of these fields or an exact present/missing evidence path requires an intentional checker
update; internal consistency or family-level path membership alone cannot erase an evidence
obligation, launder unrelated tests, or transfer an external responsibility to pid-rs.
The same projection binds the exact authority records and digests. A changed catalog or scope
cannot become trusted merely by updating its digest in the contract.

The historical snapshots do not represent current consumer state. Passing the checker does not
establish compatibility, integration, qualification, operational validation, or application
validity. The mutation suite rejects evidence escalation, stale authority bindings, unsupported
method mappings, snapshot drift, schema-2/schema-3 replay confusion, one-family evidence reuse,
negation camouflage, coherent evidence-obligation erasure, responsibility laundering,
noncanonical JSON, duplicate keys, non-finite values, and stale generated Markdown.

```text
python3 scripts/check-ecosystem-capabilities.py
python3 scripts/check-ecosystem-capabilities-self-test.py
```

## Review evidence, bounded algebra, and oracle checks

`check-advisory-councils-archive.py` validates the inert July 2026 advisory archive as an exactly
bounded preservation object: five byte-preserved prompt payloads, 25 hash-only companion
observations whose raw bytes remain withheld, and ten candidate statements that remain explicitly
unimported pending fresh derivation. It checks canonical JSON and closed inventory/schema
cardinalities; exact file modes, sizes, and SHA-256 digests; source-status and privacy boundaries;
successor routing; the empty-stream digest nonclaim; and the absence of archive wiring into
scientific authorities or executable/import surfaces. Passing establishes only the declared
30-path byte accounting. It does not validate any prompt claim, response, execution, theorem,
estimator, or model output, and it does not grant publication rights over withheld material.

The isolated self-test runs two clean baselines and 64 named hostile mutations in both ordinary
and optimized Python. Those controls exercise payload/provenance/status/successor drift,
license/privacy escalation, zero-byte/digest aliasing, withheld-byte import, authority or execution
wiring, symlinks, schema/cardinality drift, and README-iff violations. Mode agreement checks for
stripped-assertion dependencies; it is not an additional independent validation route.

```text
python3 -I -S -B scripts/check-advisory-councils-archive.py
python3 -O -I -S -B scripts/check-advisory-councils-archive.py
python3 -I -S -B scripts/check-advisory-councils-archive-self-test.py
python3 -O -I -S -B scripts/check-advisory-councils-archive-self-test.py
```

`check-inert-negative-archives.py` validates four isolated rejected or superseded-route packets
containing 28 plain-text payloads and six syntax-checked Python sources. It seals each payload's recorded
historical commit/path/blob identifiers and recomputes the Git blob-format identifier from the
archived bytes; it does not query or preserve the named Git objects, resolve those paths in current
history, or authenticate their origin. It also checks exact bytes, mode, scope, rejection status,
successor route, and closed-world inventory. Payloads stay inert: the checker does not execute or
import them, and a pass grants no scientific, formal, implementation, publication, or release
credit. Its self-test rejects 45 byte, metadata, authority, source, inventory, filesystem, and
coherent-reseal mutations in ordinary and optimized Python.

The fourth packet preserves five exact sources from the superseded Python-verifier-custody M0
prototype: its design record, explanatory document, registry schema, static checker, and hostile
self-test. It retains the useful separation
`stored source != loaded source != executed source != correct result`, while refusing to activate
the old checker or call its static launch candidates execution custody. The 5,473,991-byte generated
registry is not copied because it describes a reachable historical parent tree and adds no unique
reasoning; its exact size, SHA-256, Git blob identifier, and historical census remain sealed in the
archive index. A current-worktree drift probe is diagnostic only. Neither census is a process
count, current registry, mathematical result, or release authority.

`check-contextual-rare-tail-counterexample.py` validates one exact bounded counterexample: for its
declared binary64 inputs, computing a complement as `1.0 - p` erases analytically positive
rare-tail cells. This is evidence against that computation route in the stated context, not a
general impossibility theorem and not positive evidence for a replacement estimator. Its self-test
rejects 25 evidence, custody, semantic, and proof mutations. These two families are mandatory
zero-credit preservation gates:

```text
python3 -I -S -B scripts/check-inert-negative-archives.py
python3 -O -I -S -B scripts/check-inert-negative-archives.py
python3 -I -S -B scripts/check-inert-negative-archives-self-test.py
python3 -O -I -S -B scripts/check-inert-negative-archives-self-test.py
python3 -I -S -B scripts/check-contextual-rare-tail-counterexample.py
python3 -O -I -S -B scripts/check-contextual-rare-tail-counterexample.py
python3 -I -S -B scripts/check-contextual-rare-tail-counterexample-self-test.py
python3 -O -I -S -B scripts/check-contextual-rare-tail-counterexample-self-test.py
```

`check-mgw-target-copy-negative-archive-v2.py` separately checks the frozen six-route,
81-payload target-copy archive. It binds manifest bytes, unique paths and identifiers, exact
integer metadata, source/diagnostic hash associations, and inert regular files. Its self-test
runs two baselines and 34 causal rejection cases in both Python modes. The
[correction record](../audit/evidence/mgw-target-copy-preservation-correction-2026-09-11.md)
retains the post-validation whitespace defect and former false acceptances. This check does
not validate private raw redactions, historical execution, or mathematical truth. Run both
`scripts/check-mgw-target-copy-negative-archive-v2.py` and
`scripts/check-mgw-target-copy-negative-archive-v2-self-test.py` with `python3 -I -S -B` and
`python3 -O -I -S -B`; CI invokes all four commands.

`check-review-evidence.py` keeps three deliberately bounded artifacts coherent. The canonical
`assurance-registry.json` covers exactly the 37 release-scope families across definition, exact
algebra, Rust refinement, floating-point/numerical behavior, and statistical/application validity;
every layer has a stable assurance ID, evidence tier, assumption with an owner and failure
consequence, and an explicit gap disposition. `task-dispositions.json` covers exactly `T000`
through `T158`, records the 0.9 source-offer publication separately from 155 open and
four externally blocked 1.0 tasks, and fixes both claim-removed and qualified-complete counts at
zero. A neutral `NOT_QUALIFIED` state expressly does not issue the final 1.0 decision. Bounded work
implemented at the 0.9 milestone is recorded separately from full task qualification, including
the quantizer-hash, KSG-report, release-boundary, and algorithm-identifier tasks.
`FILE_REVIEW_LEDGER.csv` is a 21-column object-database inventory of all 186 files in the exact
`v0.9.0` tagged commit. Its rows are uniformly `UNASSIGNED` and
`INVENTORIED_NOT_REVIEWED`; the inventory never implies line review or independent completion.

The normal command validates canonical JSON, closed schemas, unique assurance/assumption/gap IDs,
the verified handoff-ledger identity and commit-lineage relationship, all evidence paths, immutable
tag identities, every tagged blob ID and SHA-256 digest, exact CSV
bytes, and the non-escalation boundaries. Every registry-cited evidence file must have one
stage-zero regular-file entry in the active Git index, and its current raw bytes must hash to that
indexed blob. This is a point-in-time index/worktree coherence check, not an atomic snapshot,
authenticity proof, or review attestation. `--write` is the only supported way to regenerate the
two JSON registries; the tagged file ledger is verified but never rewritten. The mutation suite
removes and duplicates families/tasks/files, changes evidence tiers and dispositions, escalates
completion, alters digests, invents review metadata, and checks untracked and post-index-dirty
evidence paths to prove those changes fail closed.
The current projection preserves the settled revision-4 KSG evidence inventory while separately
binding the later represented-input PID2-synergy milestone to exactly six release-scope families
whose outputs directly emit or transitively contain the revised two-source synergy. This is an
evidence partition, not a global runtime-call inventory; `exp0` also calls the constructor as a
diagnostic. Four families are post-KSG descendants; stable and same-sample Williams--Beer `I_min`
are distinct categorical routes. The common exact-sum evidence may reach only those six families,
while the 12,869-table/5,070-target-tie-event boundary test may reach only the two `I_min`
emitters. The checker pins every current revision string, keeps the quantization-only same-sample
custody family at `not-an-estimator-v1`, and states explicitly that bounded `I_min` evidence does
not validate continuous Ehrlich shared exclusions, PID3, or another PID definition. The self-test
rejects 125 registered mutations in normal and optimized Python.
Regeneration additionally requires the locally retained handoff commit object so its recorded
non-ancestry can be checked directly. Ordinary clean-clone validation still binds the verified
handoff-ledger digest and checks that lineage whenever the older object is available.

`generate-sxpid2-exhaustive-oracle.py` independently rebuilds the committed high-precision corpus
for every nonempty binary two-source count table with total mass at most four. It uses only the
Python standard library and the published event-probability definition, does not import pid-rs or
its bindings, and makes no claim beyond that finite bound. The Rust integration test compares all
494 tables against the generated corpus.

`generate-exact-binary64-sum-oracle.py` independently rebuilds a 561-case conformance corpus for
the private exact reduction of already represented finite binary64 operands. The standard-library
generator converts payloads to exact `Fraction` values and rounds each exact real sum once using
round-to-nearest with ties to even. The Rust unit test checks all positional permutations for
arities through five and four declared orderings for the 63--65-term cases through both array and
streaming reducers. Normal and optimized-Python
no-write runs verify the committed JSON, checksum, and exact live-generator snapshot; the Rust
custody test independently binds that snapshot into the compiled test. `--write` is the
maintainer-only regeneration route and refreshes all three generated artifacts from the live
generator bytes. It is a deterministic sequential write, not an atomic multi-file transaction.
The subsequent no-write checks fail closed on an interrupted or inconsistent refresh. The corpus
tests the fixed-limb
implementation, not an estimator: its operands can already contain logarithm, probability,
product, MI, or redundancy approximation error. It is finite-corpus conformance evidence, not a
universal floating-point proof, an estimator-error bound, or independent review.

`generate-ksg-local-arithmetic-oracle.py` independently rebuilds 8,198 exact-harmonic/Decimal
reference values for the KSG local digamma expression, exhaustively through 16 samples and across
fixed stress tuples through one million samples. The in-module Rust test compares every value.
The `8 * f64::EPSILON`-nat corpus maximum, attained on exactly 40 rows, compares the selected
binary64 result with `binary64(stored Decimal prefix text)`; it is not exact-rational error. The
separate `check-ksg-harmonic-exact-enclosure.py` route uses 160-digit directed Decimal bounds,
checks exact `Fraction` containment on all 6,920 exhaustive rows. Under the checker's stated Python
`Decimal` directed-rounding semantics, it certifies a unique exact-rational maximum below
`9.761311 * f64::EPSILON` nats across the full corpus, including the fixed stress rows. Both metrics
are below the reviewed `32 * f64::EPSILON`-nat ceiling. The stored references differ textually on
6,509 rows and numerically on 5,934 rows from exact-rounded values, while all binary64 conversions
agree. After canonical finite-Decimal validation, exact `Fraction(Decimal)` subtraction and
rational ordering compares all 8,198 pairs. The exact-enclosure self-test rejects 29/29 registered
scientific/custody mutations, while a separately reported comparator firewall rejects 2/2
Decimal-rounding/exact-fraction controls in both normal and optimized Python. The compiled Rust
corpus test directly checks every selected and source-swapped result for finiteness and classifies
the full output as `+0/-0/nonzero = 354/0/7844`. This is association-specific finite-corpus
evidence, not a ULP, universal, or portable result and not validation of neighbor search or
counts, an estimator, population support, or PID.

### Historical KSG integer-harmonic revision-4 and M1a/M1c lifecycle (nonoperative)

Everything from this heading through the historical composite-v9 material immediately before
**Current exact-C12 terminal boundary** is a preserved chronology, not current operational
guidance. Do not execute its precommit, candidate, postcommit, capture, receipt, qualification,
M1c, or composite-v4--v9 lifecycle modes. The explicitly named policy-only parsers and hostile
self-tests remain live only as zero-credit preservation regressions; running them cannot resume or
qualify the lifecycle. Imperative wording and words such as
*current*, *later*, *once*, or *after* describe the contract as it existed at that historical
revision only. The current authorities are the
[KSG integer-harmonic revision index](../claims/KSG-INTEGER-HARMONIC-001/revision-index.md) and the
[Lean 4.33 freeze/replay record](../audit/formal/LEAN_4_33_FREEZE_AND_REPLAY.md). Exact C12 is
terminal. Its only current lifecycle surface is the zero-credit v12 preservation route documented
below, while the qualification entry point refuses replay. Auxiliary historical policy parsers and
hostile controls confer no lifecycle status.

The revision-4 lanes are deliberately separate. `check-ksg-harmonic-revision.py --claim-only`
checks internal correspondence among the canonical active packet, its mapped artifacts, complete
reviewed-prose bytes, typed facts, and explicit `integration_no_go` preclosure status. Its
companion mutation suite checks unresealed and bounded resealed custody/fact failures. This is not
artifact authenticity or general natural-language verification, nor a complete integration
checker, an immutable final evidence matrix, or a release decision. The default route of this
same checker is a deliberate fail-closed preclosure guard, not a future final mode.
At the revision-4 review point, the packet had 13 conjunctive open integration gates and was
**NO-GO**. Its superseded plan would first have committed, pushed, and remotely verified an unsigned
M1a implementation while the disposition remained red, then used a separate descendant M1c
milestone for the final matrix and decision. That plan is historical and must not be resumed;
preclosure evidence never gained that authority.

The revision-4 `--catalog-only` route and monolithic self-test freeze their execution-anchor
catalog projection. They are historical replay objects, not live gates over an evolving catalog;
do not repin them or revert later semantic corrections to make that projection green. The
versioned descendant wrapper pins the immutable checker and self-test, the current catalog
checker/self-test and schema helper, and the reviewed four-argument literal-tree materializer. Its
default mode replays exactly four still-applicable source/exact/binary64/enclosure routes, then
invokes the complete current catalog authority and its 85-mutation suite separately, all in
normal and optimized Python. A reviewed change to the current catalog checker requires an explicit
re-adjudication of the wrapper's current-only leaf digest, component-roster digest, and exact
output. Never derive or repin those values automatically, and never alter the pinned historical
checker, self-test, commit, tree, routes, or outputs to make a descendant pass. The historical
`--claim-only` route is superseded by the exact-C12 terminal revision index. The historical
`--release-only` route is superseded by six separately scoped release-family revisions of
represented-input PID2 synergy. `--catalog-only` is historical-only for the distinct
frozen-projection reason. Exact-tree replay retains all three without weakening or repinning them.

The opt-in historical mode requires the pinned revision-4 SHA-1 commit/tree to be an ancestor of
the checked `HEAD`, materializes that exact tree, and replays its 241-mutation full suite and
147-mutation claim suite in normal and optimized Python. The companion rejects 36 hostile
controls, including erasure of the four-route call, current-catalog call, exact-tree call, full
suite, or claim suite. Returned tuples are bounded in-process execution receipts under this
pinned checker/mutation model. Stable-byte observations are not an atomic filesystem snapshot and
do not prove authenticity, prevent coordinated transient substitution or checker/self-test
rewrite, make the historical catalog current, promote the lifecycle, or establish theorem,
estimator, support, PID, or application validity.

`check-ksg-m1a-phase.py` was the then-current descendant lifecycle gate; it did not replace or
reinterpret the immutable historical C3 wrapper. Only the policy-only parser and hostile self-test
shown below remain live, as zero-credit regression checks of that frozen design. They are not
current lifecycle instructions. Its prospective precommit mode required an independently constructed
exact alternate-index tree, a sealed mode-`0400` single-link regular file supplied on standard
input, and a detached checkpoint; postcommit required that checkpoint as a clean direct-child HEAD.
No caller-controlled pathname entered the checker, and its output made no path-residency claim. It
emitted custody facts, not scientific evidence, authenticity, or M1c authority:

```text
python3 -I -S -B scripts/check-ksg-m1a-phase.py --validate-policy-only
python3 -O -I -S -B scripts/check-ksg-m1a-phase.py --validate-policy-only
python3 -I -S -B scripts/check-ksg-m1a-phase-self-test.py
python3 -O -I -S -B scripts/check-ksg-m1a-phase-self-test.py
```

<!-- BEGIN KSG_M1A_CUSTODY_CORRECTION_README_V1 -->
The historical append-only M1a custody-correction route preserved the pushed `cb3f58f0...` scientific/runtime
tree and its fixed 83-path projection. Hosted CI run `31686107959` remains negative evidence: its
deterministic certified-SxPID2 full-container custody failure is not erased by exact-head CodeQL
run `31686106737` succeeding, and that combination is not an all-green hosted result. While the
correction policy inventory was provisional, only the following explicitly non-credit diagnostic
and hostile routes were admitted. They are preserved commands, not live routes:

```text
python3 -I -S -B scripts/check-ksg-m1a-custody-correction.py \
  --validate-policy-only --allow-provisional-diagnostic
python3 -O -I -S -B scripts/check-ksg-m1a-custody-correction.py \
  --validate-policy-only --allow-provisional-diagnostic
python3 -I -S -B scripts/check-ksg-m1a-custody-correction-self-test.py
python3 -O -I -S -B scripts/check-ksg-m1a-custody-correction-self-test.py
```

The superseded contract said that, after the exact correction inventory was human-frozen,
precommit mode would read the sealed alternate index only from descriptor 0; no index path would be
accepted on the checker CLI. Candidate-commit mode would check a clean detached exact direct child
without fd0 or credit, and postcommit would require that direct child as clean attached `main` HEAD.
The following forms record that historical contract:

That contract required every authored correction-tree byte to be frozen before checkpoint
construction, the full candidate index to be sealed as a regular single-link mode-`0400` file, and
its SHA-256 and canonical decimal byte size to be recorded. Its unsigned direct-child checkpoint
would have used this exact message with those two observed values:

```text
Correct KSG M1a hosted custody wiring

Sealed-index-SHA256: <lowercase-sha256>
Sealed-index-Size: <canonical-decimal-bytes>
```

The historical precommit validation would then have read that same index on descriptor 0. This
order was acyclic: neither the checker nor the authored tree embedded the final index digest. The
planned strict descendant would have retained the identical raw index at
`audit/evidence/ksg-rev4-m1a-custody-correction-sealed-index.bin`; the composite receipt binds its
Git blob OID, SHA-256, size, reconstructed correction tree, and full entry count to the checkpoint
trailers and the historical precommit observation.

```text
python3 -I -S -B scripts/check-ksg-m1a-custody-correction.py \
  --mode precommit \
  --expected-candidate-tree <tree> \
  --checkpoint-commit <commit> \
  --alternate-index-sha256 <sha256> \
  --alternate-index-entry-count <full-index-entry-count> < "$sealed_index"
python3 -O -I -S -B scripts/check-ksg-m1a-custody-correction.py \
  --mode precommit \
  --expected-candidate-tree <tree> \
  --checkpoint-commit <commit> \
  --alternate-index-sha256 <sha256> \
  --alternate-index-entry-count <full-index-entry-count> < "$sealed_index"
python3 -I -S -B scripts/check-ksg-m1a-custody-correction.py \
  --mode candidate-commit \
  --expected-candidate-tree <tree> \
  --checkpoint-commit <commit>
python3 -O -I -S -B scripts/check-ksg-m1a-custody-correction.py \
  --mode candidate-commit \
  --expected-candidate-tree <tree> \
  --checkpoint-commit <commit>
python3 -I -S -B scripts/check-ksg-m1a-custody-correction.py \
  --mode postcommit \
  --expected-candidate-tree <tree> \
  --checkpoint-commit <commit>
python3 -O -I -S -B scripts/check-ksg-m1a-custody-correction.py \
  --mode postcommit \
  --expected-candidate-tree <tree> \
  --checkpoint-commit <commit>
```

The alternate-index count is the full candidate-tree entry count. It is not the separately checked
83-path protected implementation projection.

Freezing the exact inventory enables exact local lifecycle validation only; it does not observe a
hosted run. Every local outcome remains `local_hosted_pending_no_credit`. Only a composite receipt
in a later committed descendant may observe exact-SHA hosted CI and CodeQL runs; neither local
custody success nor the r6 Lean replay may backfill hosted success or integration credit into
`cb3f58f0...`.

The planned later-descendant route would have passed a bounded canonical receipt to the fixed
parser on standard input. No such instruction is live now:

```text
python3 -I -S -B scripts/check-ksg-m1a-custody-correction.py \
  --validate-composite-receipt < receipt.json
python3 -O -I -S -B scripts/check-ksg-m1a-custody-correction.py \
  --validate-composite-receipt < receipt.json
```

This public mode accepts no receipt pathname and is mutually exclusive with every other checker
mode and lifecycle argument. The JSON Schema alone is insufficient: the fixed parser is required
to enforce the receipt's semantic and cross-field relationships and to recompute its compact
projections. A successful parse is still only typed descendant-receipt validation, with
`credit=none_typed_descendant_receipt_validation_only` and
`disposition=local_hosted_pending_no_credit`. The receipt is absent from both the implementation
and correction trees, so correction-commit CI does not invoke this later-descendant mode.

The same correction routes certified-SxPID2 hostile vectors through a fixed checker CLI protocol;
the self-test no longer imports repository checker bytes or accepts adjacent unchecked bytecode.
The checker and self-test both require isolated `-I -S -B` execution, and their official CI and
Just routes run normal and optimized isolated pairs. These bootstrap and protocol changes are
verifier custody only: the three container-digest rebinds remain distinct from the mathematical
packet, and none changes the certified mathematical result.
<!-- END KSG_M1A_CUSTODY_CORRECTION_README_V1 -->

<!-- BEGIN KSG_M1A_HOSTED_RECOVERY_README_V1 -->
## Historical KSG M1a hosted-recovery verifier (nonoperative)

Commit `7473e62acef6077c2c1147e09d5d1297f2a2874b` is the exact, frozen direct-child
custody correction of `cb3f58f0...`. Its local normal/optimized precommit and postcommit receipts
remain bounded custody evidence, not hosted success. Public CI run `31724449805` attempt 1 failed
with 43 successful and two failed jobs. The certified-SxPID2 self-test failed because that job's
depth-one checkout omitted the fixed `cb3f58f0...` checker authority. The KSG custody job separately
rejected the `certified_protocol` vector. Its public log exposes only the outer failure; a separate
reviewer-derived local cross-version reproduction found a CPython-minor-sensitive stored `ast.dump`
projection over unchanged bootstrap bytes. Same-head CodeQL run `31724449083` succeeded without a
new alert number. The CI and CodeQL observations remain separate and no composite-v2 receipt is
issued.

The historical bounded recovery was one unsigned fast-forward sole child of `7473e62a...`. It changed the
certified job's pinned checkout to `fetch-depth: 0`, preserving `persist-credentials: false`, the
fixed `cb3f58f0...` authority, the certified mathematical packet, and every non-container semantic
definition. It also validates marked certified bootstrap bytes and same-interpreter structural
relations instead of treating a stored cross-minor `ast.dump` digest as portable. Full history was
intentional because a planned receipt descendant would move the fixed authority past any chosen
finite depth.
The recovery checker independently reads and rehashes both historical subject commits, preserves
the implementation's exact 83-path projection, binds both terminal failed diagnostics and the
complete failed-run record, and validates only the reviewed 27-path recovery inventory: 19
modifications and eight additions.

The first r7-based local recovery seal failed closed on the repository's legitimate empty tracked
blob. Its unreachable checkpoint `37473f8fa9470fcec0bd419ec3df18ea4a6d805b`, candidate tree
`66f33f467f2bc661795599fa53ef81681ecd8406`, and mode-`0644`, 88,875-byte, 731-entry alternate
index SHA-256 `fb892aeaac2091e1d4c6b619a4ce0053771d8aeb0ee147105017613a3b46a56d`
are unauthenticated local observations, not sealed custody. The ref never advanced, and none of
those identities may be reused or relabeled. The append-only repair permits zero bytes only for a
regular, single-link candidate leaf compared with the matching zero-byte blob; authority and
static inputs remain positive-size. Its self-test exercises the real empty blob, a nonempty
mismatch, empty authority rejection, and independent symlink, hardlink, mode, size-bound, and
identity-stability failures. A full candidate scan requires every tracked regular leaf to have its
declared mode; seven pre-existing mode-0600 filesystem leaves were normalized to 0644 without
changing content, and finalized r7 remains byte-identical.

The following policy-only parser and hostile self-test commands remain live as zero-credit
preservation regressions. They do not authorize the historical precommit, candidate, postcommit,
receipt, or qualification modes:

```text
python3 -I -S -B scripts/check-ksg-m1a-hosted-recovery.py \
  --validate-policy-only --allow-provisional-diagnostic
python3 -O -I -S -B scripts/check-ksg-m1a-hosted-recovery.py \
  --validate-policy-only --allow-provisional-diagnostic
python3 -I -S -B scripts/check-ksg-m1a-hosted-recovery-self-test.py
python3 -O -I -S -B scripts/check-ksg-m1a-hosted-recovery-self-test.py
```

The superseded plan required independent review of every authored byte, preservation of finalized
r7, generation of append-only Lean r8, and regeneration of current-source state last. It would then
have constructed and sealed a fresh full alternate index and created an unsigned sole-child
checkpoint with exactly:

```text
Repair KSG M1a hosted recovery wiring

Sealed-index-SHA256: <lowercase-sha256>
Sealed-index-Size: <canonical-decimal-bytes>
```

These historical lifecycle commands mirrored the correction and bound `7473e62a...` as the
immediate parent. Precommit accepted the index only on descriptor 0; candidate mode required
detached HEAD; postcommit required clean attached `main`. Every result was hosted-pending and
no-credit:

```text
python3 -I -S -B scripts/check-ksg-m1a-hosted-recovery.py \
  --mode precommit --expected-candidate-tree <tree> --checkpoint-commit <commit> \
  --alternate-index-sha256 <sha256> --alternate-index-entry-count <count> < "$sealed_index"
python3 -O -I -S -B scripts/check-ksg-m1a-hosted-recovery.py \
  --mode precommit --expected-candidate-tree <tree> --checkpoint-commit <commit> \
  --alternate-index-sha256 <sha256> --alternate-index-entry-count <count> < "$sealed_index"
python3 -I -S -B scripts/check-ksg-m1a-hosted-recovery.py \
  --mode candidate-commit --expected-candidate-tree <tree> --checkpoint-commit <commit>
python3 -O -I -S -B scripts/check-ksg-m1a-hosted-recovery.py \
  --mode candidate-commit --expected-candidate-tree <tree> --checkpoint-commit <commit>
python3 -I -S -B scripts/check-ksg-m1a-hosted-recovery.py \
  --mode postcommit --expected-candidate-tree <tree> --checkpoint-commit <commit>
python3 -O -I -S -B scripts/check-ksg-m1a-hosted-recovery.py \
  --mode postcommit --expected-candidate-tree <tree> --checkpoint-commit <commit>
```

The recovery head is exact commit `bc3aa80fb6025e709c2906a08bce25a4fac40578`. Its exact-SHA CI
and CodeQL runs completed successfully. Composite-v3 nevertheless cannot issue a truthful receipt:
its fixed semantic CodeQL language order conflicts with its increasing-analysis-ID predicate on the
actual recovery observations, and its exact-three-additions child cannot also update the
self-excluding current-source manifest. Preserve the v3 checker, self-test, schema, and permanent
absence of its reserved receipt. Do not reconstruct either unavailable historical index or invent
replacement custody.

The historical append-only v4 contract is documented in
`audit/evidence/ksg-rev4-m1a-composite-v4-process-2026-08-15.md` and its companion PDF. C4 is an
unsigned, single-parent direct child that changes only the exact operational policy inventory; R4
is a later unsigned, single-parent direct child that adds the raw capture and derived receipt and
regenerates current-source. C4 was published as
`da253576a5f76e99633fff4de5cf1118f967b90d`, but its attempt-1 hosted qualification failed; R4 is
therefore permanently unissued. These exact v4 local gates are historical replay routes, not a way
to reopen R4:

```text
tmp_root="$(mktemp -d "${TMPDIR:-/tmp}/pid-rs-composite-v4.XXXXXX")"
python3 -I -S -B scripts/capture-ksg-m1a-composite-v4.py --self-test \
  > "$tmp_root/capture-self-test.json"
python3 -O -I -S -B scripts/capture-ksg-m1a-composite-v4.py --self-test \
  > "$tmp_root/capture-self-test.optimized.json"
cmp "$tmp_root/capture-self-test.json" "$tmp_root/capture-self-test.optimized.json"
python3 -I -S -B scripts/check-ksg-m1a-composite-v4.py --validate-static \
  > "$tmp_root/static.json"
python3 -O -I -S -B scripts/check-ksg-m1a-composite-v4.py --validate-static \
  > "$tmp_root/static.optimized.json"
cmp "$tmp_root/static.json" "$tmp_root/static.optimized.json"
python3 -I -S -B scripts/check-ksg-m1a-composite-v4-self-test.py \
  > "$tmp_root/self-test.json"
python3 -O -I -S -B scripts/check-ksg-m1a-composite-v4-self-test.py \
  > "$tmp_root/self-test.optimized.json"
cmp "$tmp_root/self-test.json" "$tmp_root/self-test.optimized.json"
scripts/check-ksg-m1a-composite-v4-process-pdf.sh --exact
```

The KSG process-PDF gate additionally pins the repository's standard-library render comparator.
Its cross-toolchain route rasterizes all nine rebuilt and committed report pages and the
standalone custody figure with the same local Poppler at 120 dpi, then requires every page to
remain inside explicit mean, changed-pixel, and large-delta bounds. Causal controls insert an
active one-point-square clipping path before the page-3 custody Form and replace both Source Sans
embedded font-program references with the LM Roman donor program in both the report Form and
standalone figure while retaining the declared font dictionaries; all three must fail at the raster
predicate. This is bounded same-renderer regression evidence. It is not exact visual identity,
renderer independence, accessibility
conformance, human review, or a proof against every PDF visibility manipulation.

The append-only correction is documented in
`audit/evidence/ksg-rev4-m1a-composite-v5-boundary-2026-08-18.md` and its four-page companion PDF.
C5 is the unsigned direct child of published C4 and uses a fresh `r10` replay. It narrowly
normalizes one exact checkout-residue byte image, isolates extracted release fixtures from ambient
Git ancestry, rebinds the reviewed zeta spelling, and rebinds the final certified-SxPID execution
containers. It also replaced the stale live README-token expectations for the never-issued
composite-v3 recovery route with the then-current C4/C5 nonissuance and capture-separation boundary,
while retaining the legacy checker's historical Git, custody, workflow, Just, and anti-revival
checks. It did not assert a unique cause for the release-state runner failure. The historical
commands were:

```text
just ksg-composite-v5
scripts/check-ksg-m1a-composite-v5-boundary-pdf.sh --cross-toolchain
scripts/check-ksg-m1a-composite-v5-boundary-pdf-self-test.sh
```

The v5 publication gate binds the exact Markdown, TeX, accessible SVG, standalone vector PDF,
four-page report, color/grayscale rendering receipt, and closed visual-review receipt. It builds
the figure and report twice, rejects external SVG resources and text below the declared print
floor, requires four zero-rotation A4 pages with no annotations or executable actions, and requires
the sole vector Form to be visible on page 3. Object hostiles exercise a wrong page box, relative
URI, nonidentity Form matrix, zero page transform, unsafe catalog action, and relocated Form. The
external self-test additionally reseals an unsafe SVG resource, a live PDF annotation, and receipt
body drift. Cross-toolchain mode compares all report pages and the standalone figure through the
same local Poppler at 120 dpi under explicit bounds; this remains differential same-renderer
evidence, not absolute visual correctness, PDF/UA, or renderer independence. Local L5 runs the
same-toolchain exact gate and the default exact/cross hostile suite. The Ubuntu dedicated-v5 route
installs the hash-pinned Python verifier plus its declared TeX/SVG/Poppler packages, then invokes
the gate and hostile suite with `--cross-toolchain`; it does not pretend Linux can reproduce the
macOS PDF bytes exactly.

The predecessor-failure capture belongs to C5. Only a fresh attempt-1 all-success C5 qualification
can permit R5, whose exact three-path delta adds the successor capture and typed receipt and
regenerates current-source last. The receipt binds both captures. Passing a subset, rerunning an
attempt, or changing C5 requires another append-only contract version.

That condition was not met. Published C5 commit
`be862b155d710573ec95356fc1cbe9a96a2b83b9` retained a successful attempt-1 CodeQL route, but its
dedicated-v5 publication step failed and the repository-CI formal-PDF job exposed the analogous
immutable-v4 lane; repository CI ended with 44 successful jobs and that one failure. Both old
cross-toolchain gates compared every report with every fresh and
committed standalone figure even though the TeX reports name the committed figure. R5 is therefore
permanently unissued. Preserve C5, r10, and both old gate scripts exactly; their failed hosted
observations receive no R5, scientific, authentication, or independence credit.

Composite-v6 added a separately versioned keyed portability adjudicator and boundary publication.
Each rebuilt or committed report must match the exact committed figure its TeX source names. The
fresh standalone figure is checked separately against the committed standalone figure through
closed object-safety, text, page geometry, subset-neutral font-family, and bounded color/grayscale
same-renderer predicates. A decoded-content-different no-op positive proves the cross-toolchain
figure relation does not collapse back to byte identity, while the same fixture must be rejected
as a report's associated figure. The historical local exact lane was:

```text
just ksg-composite-v6
scripts/check-ksg-m1a-composite-v6-pdf-portability.sh --exact
scripts/check-ksg-m1a-composite-v6-pdf-portability-self-test.sh --exact
scripts/check-ksg-m1a-composite-v6-boundary-pdf.sh --exact
scripts/check-ksg-m1a-composite-v6-boundary-pdf-self-test.sh --exact
```

The dedicated Ubuntu v6 workflow ran the same two gate pairs with `--cross-toolchain`; it did not
claim that Linux could reproduce the committed macOS PDF bytes. The C6 contract required C5's
exact unsigned direct child and published fresh replay r11. From an exact clean committed C6
checkout, its typed local recorder would run only the fixed `just ksg-composite-v6` command and
write a new mode-0600 staging file outside the repository:

```text
local_closure_dir="$(mktemp -d "${TMPDIR:-/tmp}/pid-rs-c6-local-closure.XXXXXX")"
python3 -I -S -B scripts/capture-ksg-m1a-composite-v6-local-closure.py \
  --output "$local_closure_dir/local-closure.json"
```

The staged record binds exact C6 topology, the fixed command, clean pre/post observations, bounded
stdout/stderr, and a reviewed executable subset. It is an unsigned correlated local observation,
not a first-attempt authority, complete transitive executable inventory, atomic snapshot,
authentication, trusted time, or independent reproduction. The historical route would have
installed its exact bytes at
`audit/evidence/ksg-rev4-m1a-composite-local-closure-v6-2026-08-18.json` only after its schema and
semantic checks pass.

The clean endpoints use ordinary Git status plus selected metadata checks. Rejecting
`core.excludesFile` removes one ignore-routing overlay, but repository-ignored products and
uninspected Git metadata remain outside the observation and may remain side inputs; this is not a
hermetic closure.

The prospective route would have derived the candidate receipt after successor-hosted validation,
using two distinct new mode-0600 staging files. Its derivation accepted no evidentiary stdin route
and required both inputs at offset zero through stable, single-link regular-file descriptors:

```text
set -o noclobber
umask 077
local_record="$local_closure_dir/local-closure.json"
successor_capture="/absolute/private/path/successor-capture.json"
receipt_staging="/absolute/private/path/composite-v6-receipt.json"
python3 -I -S -B scripts/check-ksg-m1a-composite-v6.py \
  --derive-receipt --local-closure-fd 3 --successor-capture-fd 4 \
  3<"$local_record" 4<"$successor_capture" >"$receipt_staging"
```

The historical contract forbade installing derived bytes before the checker validated the staged
receipt and both input records against the exact C6/R6 contract. The two private staging paths were
transport locations, not evidence locators or durable authorities.

R6 was specified as an exact conditional four-path child: that local record, the fresh successor
hosted capture, the deterministically derived receipt, and current-source regenerated last. It
would have been permitted only after fresh exact-C6 local closure and fresh attempt-1 repository CI,
all four CodeQL language jobs, and dedicated-v6 success for the same exact C6 SHA. The planned
receipt would have bound all four terms.
Any false, absent, nonterminal, wrong-attempt, or wrong-SHA hosted term—or an absent or invalid local
record—leaves R6 unissued and requires another append-only contract version.

This portability correction is one project-defined report/figure association repair manifested in
two immutable predecessor gates. It is not evidence that either committed publication is
defective, is not a generic PDF-equivalence theorem, and grants no PID, KSG, mathematical,
scientific, security, application, PDF/UA, renderer-independence, authentication, or independent
reproduction status.

Published C6 `0c3afa0ab5b264370072a18d24655df35b90574c` retains that bounded repair and
fresh finalized replay r11. Its attempt-1 CodeQL route passed, while repository CI and the
dedicated-v6 route failed because `rg` was absent from the hosted dependency closure. R6 is
permanently unissued; preserve the exact C6 failure and do not assign rerun credit.

Composite-v7 was the append-only direct-child repair attempt. It added the reviewed `rg`
dependency/probe, bound the immutable C6 local-recorder counterexample and predecessor failure,
published its own boundary family, and moved current Lean custody to r12 without changing theorem
sources. The following commands document that historical pre-failure route only; do not run them
for qualification or attempt to issue R7. Its individual draft-safe gates were:

```text
scripts/check-ksg-m1a-composite-v7-boundary-pdf-self-test.sh --exact
scripts/check-ksg-m1a-composite-v7-boundary-pdf.sh --exact
python3 -I -S -B scripts/check-ksg-m1a-composite-v7-self-test.py
python3 -O -I -S -B scripts/check-ksg-m1a-composite-v7-self-test.py
```

Its full topology-sensitive recipe was restricted to the exact clean committed C7 checkout:

```text
just ksg-composite-v7
```

C7 is C6's exact unsigned direct child and publishes fresh replay r12. The now-retired typed local
recorder was designed to run only the fixed command from an exact clean committed C7 checkout and
to install no record until the schema and semantic gate accepted staged mode-0600 bytes:

```text
local_closure_dir="$(mktemp -d "${TMPDIR:-/tmp}/pid-rs-c7-local-closure.XXXXXX")"
python3 -I -S -B scripts/capture-ksg-m1a-composite-v7-local-closure.py \
  --output "$local_closure_dir/local-closure.json"
```

The historical, never-completed issuance route would have derived candidate R7 only after a
distinct successor hosted capture and only through the two reviewed file descriptors:

```text
set -o noclobber
umask 077
local_record="$local_closure_dir/local-closure.json"
successor_capture="/absolute/private/path/successor-capture.json"
receipt_staging="/absolute/private/path/composite-v7-receipt.json"
python3 -I -S -B scripts/check-ksg-m1a-composite-v7.py \
  --derive-receipt --local-closure-fd 3 --successor-capture-fd 4 \
  3<"$local_record" 4<"$successor_capture" >"$receipt_staging"
```

The dedicated-v7 attempt failed during hosted job setup on one 39-hex upload-action ref, and
repository CI separately failed at the reached final mathematical-workflow cross-toolchain layout
comparator. No L7 record is installed and R7 is permanently unissued. Preserve those distinct C7
facts and exact r12 bytes; no predecessor observation transfers credit to a successor.

Composite-v8 was the exact direct-child, two-defect operational repair. It changed the reviewed
upload-action ref to its 40-hex object and the bounded mathematical-workflow portability gate,
retained the exact C7 publication family and existing 83-page workflow PDF/source, and published no
new PDF. Its historical draft-safe controls were:

```text
python3 -I -S -B scripts/check-github-action-pins.py
python3 -O -I -S -B scripts/check-github-action-pins.py
python3 -I -S -B scripts/check-github-action-pins-self-test.py
python3 -O -I -S -B scripts/check-github-action-pins-self-test.py
python3 -I -S -B scripts/capture-ksg-m1a-composite-v8.py --self-test
python3 -O -I -S -B scripts/capture-ksg-m1a-composite-v8.py --self-test
python3 -I -S -B scripts/capture-ksg-m1a-composite-v8-local-closure.py --self-test
python3 -O -I -S -B scripts/capture-ksg-m1a-composite-v8-local-closure.py --self-test
python3 -I -S -B scripts/check-ksg-m1a-composite-v8-self-test.py
python3 -O -I -S -B scripts/check-ksg-m1a-composite-v8-self-test.py
```

Do not run `just ksg-composite-v8` for qualification. Published C8
`7c80d48db415279fc4d744eadb1515797606912b` passed attempt-1 CodeQL, while repository CI and the
dedicated-v8 route both reached the retained certified-SxPID2 checker and failed on
`certified SxPID2 claim check failed: release-audit just dependency line exact digest changed`.
The marker is the first reached
comparison, not the complete mismatch inventory. Read-only sequential digest-repin analysis
identified five changed bindings—the release-audit dependency line, complete CI workflow,
complete justfile, complete scripts guide, and complete formal-PDF aggregate gate—and the
all-five repin passes. Source reconstruction guards that exact changed set; neither observation
establishes a unique counterfactual necessity set or ordering. No L8 record is installed; no
operator-invocation history is claimed. R8 is permanently unissued and has zero successor credit.

### Historical composite-v9 contract (closed; commands below are nonoperative)

The composite-v9 material through the exact-C12 paragraph below is a preserved account of the
contract and rejected candidates that existed at that time. It is not current operational
guidance. Do not execute its capture, qualification, receipt, or fresh-`r14` commands. The live
`just ksg-composite-v9` entry point now refuses replay. Current descendants use only
`just ksg-composite-v12-preservation`, which grants zero new qualification or scientific credit;
the exact C12 status is stated after this historical block.

Composite-v9 was the bounded selected append-only successor. It preserved the exact C8 theorem sources and
statements, mathematical-claim semantics, estimator results, numerical results, workflow PDF,
workflow-PDF source/production gate, and publication bytes. Claim-packet edits are limited to
replay-custody pointer prose. It repins only the five stale retained operational bindings and their
binding-difference hostile fixture; corrects only the workflow-PDF hostile suite's six synthetic
pre-existing refresh-destination fixture modes; retires the v8 workflow fail closed; adds versioned v9
lifecycle machinery; and advances current Lean custody to r14. The fresh C9 changed-path set
contains 32 paths; the rejected candidate's changed-path set contained 31. The sole path-set
membership difference is the fresh C9 addition of
`scripts/check-mathematical-workflow-pdf-self-test.sh`; this is a set-membership statement, not a
claim that shared paths have identical bytes. The closed 32-path policy publishes no new PDF.

Candidate `0a6ece9c525ad7aad061f55b3edea83554891b42`, tree
`1d5446f19d34b742feeb51429bf58a0706750757`, was not observed accepted or published on `main` as C9
in the bounded provider/history checks and is
rejected with zero credit. The required inherited-`umask 077` composite run's last confirmed output
line was `ok 273 - refresh writer reports an injected second-replacement failure`; the next
observed stable diagnostic had prefix `refresh destination mode drifted: ` and path suffix
`/root/output/pdf/workflow.pdf`. No complete raw transcript or whole-run digest of that required run
was retained. A separate direct workflow-PDF self-test under `umask 022` passed 366/366 controls but
is documentary only, was not checker-replayed as a C9 qualification run, and receives zero
qualification credit. In that separate diagnostic, a
fault-injected copy of the otherwise byte-unchanged C8 production writer restored exact original
bytes and mode `0644` as single-link regular files without staging residue. It did not establish
original inode identity or a general writer-correctness theorem. The candidate had
no L9; GitHub exposed no workflow run for it on 21 August and still resolved `main` to exact C8. Its
145,611-byte r14, SHA-256
`2a882358e158ebeae06dbdf8d1cd35637d698f59ce217c1e2fbecf1d8787dfb7`, is archive-only outside
every accepted `prior_replay_*` lineage. Mutable provider ref
`refs/heads/archive/composite-v9-rejected-workflow-pdf-umask-20260821` was observed at that commit;
it is a recovery locator, not authentication, immutable retention, accepted-on-main C9 publication
status or credit, or qualification. The deterministic checker binds the recorded identifiers but
deliberately does not query provider archive, main, or workflow-run endpoints, re-resolve the mutable
ref, or require the sibling commit object; this is documentary, not live custody proof.
Do not merge or cherry-pick the rejected commit or reuse/copy its `r14` or evidence. Reapplying
reviewed non-evidentiary source/contract bytes onto a fresh C8 child is permitted; byte reuse
transfers no execution, replay, qualification, or acceptance credit. The same-version rebuild must
be a fresh direct child of C8 and must generate a completely fresh one-shot r14.

A second precommit candidate is likewise rejected with zero credit. Unsigned archive commit
`113cbad2e58a9cfa40cf43b1c0ffc260b566aa92`, tree
`ae3204d72c012dddaa5b634d9f5c4c745d5823d2`, was observed on 22 August through mutable provider
recovery ref `refs/heads/archive/composite-v9-rejected-r14-fixed-point-20260822`; the ref then pointed
to the commit, `main` remained exact C8, and GitHub exposed zero workflow runs for it. Its final
145,356-byte same-slot `r14` has SHA-256
`9ae3b4915f3cf4fd062723c8b80d80e0319ddc9db250662c50584b3f764d373c` (provisional SHA-256
`41fafe5dfdfbaf23c206ae366913082ff255e6e5f92217f02cfc95b83a5fc048`); all 39 receipt records
carry `exit_code: 0`, but the artifact and candidate receive zero credit. The mandatory precommit
certified-SxPID2 baseline failed in normal and optimized modes with exact stderr SHA-256
`5994ccdfb8dcfe35fac7646050c15ef4f19eee8524233b1cd57f651d19d78611` over 255 bytes: expected
justfile digest `74fb7bfd4500d8b121666a738a412fbdb409e7acf673b156645d215453ab310f`, observed
`93399171cfbb743dba93c7be1ec85e446a33193e41ada3977d198b0e4ecc6437`. Its 124-mutation self-test was
operator-observed passing in both modes with identical 58-byte stdout SHA-256
`2f163d400569a0897533ef5f5bdae357bd97962d0888ac2bbf68cfa5fe753351`, but therefore did not
establish the baseline. Independent review also found that three documents conflated named
self-test output with `r14` command custody. The archived `r14` exact argv roster contains zero
records for the certified baseline, certified self-test, Lean-freeze self-test, or C9 self-test;
ten other named self-test command records are present. Canonical receipt bytes contain zero literal
`live-pre-replay-ready` occurrences, but stream payloads retain only byte-count/SHA-256 descriptors,
so that is not a raw-stdout absence claim. Separate normal/optimized Lean-freeze self-test outputs
were operator-observed identical at 268 bytes with SHA-256
`a77c6d4634ad134975d9a42520a4dc16cd696d51879614a1a4f711eab8ce9f93` and report 132 mutations,
including `live-pre-replay-ready`; this is outer observation, not `r14` invocation/stdout custody.
At a separate generator call site, the same validator implementation evaluates the equivalent
live-cut predicate once before the replay command sequence. Full static checks and custody snapshots
precede the sequence; full static checks and custody/executable comparisons follow it before
publication. These correlated, common-mode endpoint checks are not per-command or atomic custody,
and source custody is not invocation/stdout custody. The observed mutable ref was a recovery
locator, not authentication or durability. No L9 was issued for the candidate, and the bounded
provider/history check observed no accepted-on-main C9 publication; there is no permission to reuse
its `r14`. A fresh current `r14` must exclude all three rejected same-slot final `r14` artifacts from current and
`prior_replay_*` lineage. During fresh recovery review, the first `justfile` repin exposed a second
fail-fast baseline edge at `scripts/README.md`: expected
`daedd86d0307984df8885849528ddfdd2d096a7b9d2799e308358ad4af59b33a`, observed
`c7fd28e0180bc19ebb09644840266e47f5a93c9b5af7e9062c7f0bbd2012e857`; its exact 273-byte stderr
has SHA-256 `e94271b9e1c1b7e885fb78d1839b2d8dacebf79aa6a72e6233db5773ded93ade`. This was an
operator-observed recovery-worktree diagnostic, not archived-candidate qualification or `r14`
custody. The repair now binds all five mutable certified surfaces plus the exact CI job and just
recipe sub-blocks.

A third unsigned direct-child C9 candidate is also rejected with zero credit. Archive commit
`769547a6d6ed70a074707d90bc2f55393fd34fa4`, tree
`fb89c31922454dfc6d3da3d8ffa26dbe491b353e`, was observed on 22 August through mutable provider
recovery ref `refs/heads/archive/composite-v9-rejected-local-authority-oversize-20260822`; the ref
then pointed to that commit, `main` remained exact C8, and GitHub exposed zero workflow runs for it.
Its 145,356-byte same-slot `r14` has SHA-256
`66fdc640aad886c6de25a3a544a24ba016f4f2e73989abe5319f562da1c08919`; all 39 receipt records
carry `exit_code: 0`, but the artifact and candidate receive zero credit. Deterministically
substituting final Lean custody
`281b7504b96cabe88e4faa4db46c04d32832b4d42a3540f462951ffd68aea07c` with replay custody
`15d5fa25c532380db6d7f0a938dac84300ecfacf6c559332eda99bf7bc09fd96` in the canonical final `r14`
bytes reconstructs the provisional `r14` byte identity as SHA-256
`eece30e6d8477cb7aa3464df31d3fae590393a8b0dc47e21ea759ae5f3d6ab17`. This is a deterministic
reconstruction only, not an observed or retained provisional artifact, and receives no replay,
custody, or credit. Its 202,419-byte
self-excluding current-source manifest has SHA-256
`23d37f444b52d2bb8854e6cc7df53d0207074eceee6a080c89ace6729a850243`; that is archived byte
identity only, not acceptance, attestation, or semantic-correctness evidence. The production local
recorder failed closed and issued no L9. Its generic 51-byte stderr has SHA-256
`11da5230cf3da2dc9a8e4a1378e4707e90ba5b612f8cab4830e392d268cc5b40` and contains only
`ERROR: bounded local closure capture failed closed`; alone, that fixed public error discloses
neither the failure stage nor the production command streams. In the exact rejected source route,
`run_bounded` returns before `validate_record_value`, whose post-command record validation calls
`validate_authority_roster`. That source ordering does not retain or authenticate the production
stdout or stderr. Separate direct and sanitized operator invocations of `just ksg-composite-v9`
both exited zero and produced identical 32,248-byte stdout with SHA-256
`acf47c3a89810bd9cd47a5f3454d4cd5b519766dc3544cafd8565f94816bd41c` and identical 434-byte
stderr with SHA-256 `c73f68757307c6c5d44f354043b10b0a4e62b579d3500b7cf152449a5e863009`.
Those correlated command diagnostics are not local-recorder invocation or stream custody and do
not issue or replace L9. A separate substituted postcondition diagnostic produced the exact
104-byte, SHA-256 `4c9309bb307c001cd7231caff0dc92a9e6d6d2900116fece68ebe13a5b61dd81`
two-line log `FAIL CaptureError: local closure named-oversize authority inventory changed` and
`substituted_command_calls=1`. It isolates a stale named size-class roster: exact C9 self-test
`scripts/check-ksg-m1a-composite-v9-self-test.py`, SHA-256
`a704698097be3ffb0702a66f5fd0f9c794ca0a4ffbe137e6c3b94bd1825544db`, is 129,911 bytes and
therefore exceeded the 65,536-byte classification threshold but was absent from the expected
named-oversize set. It remained below the separate 2 MiB authority-stream maximum; this was a
named-roster classification defect, not authority-size exhaustion. The substituted diagnostic made
one substituted call and then failed at that postcondition, diagnosing the defect within the
substituted route. It is not production execution or custody, does not prove or retain the
production command streams, and its call must not be relabelled as the recorder-owned production
`just` invocation.
The mutable ref is a recovery locator, not authentication or durability. No L9, hosted, C9/R9,
scientific, accepted-current-replay, or independence credit transfers. Do not merge or cherry-pick
the candidate or reuse its evidence. A fresh current `r14` must exclude all three rejected
same-slot artifacts from current and `prior_replay_*` lineage.

The reviewed four-line fixture repair applies `0644` only to the report PDF, receipt, and four
fixed figure-PDF destinations before the writer exercise. The v9 checker reconstructs the corrected
file byte-for-byte from exact C8 bytes using only the two reviewed insertions, and its hostile suite
mutates both insertions, the fixed stem roster, and unrelated bytes. Run the complete shell hostile
suite under the recipe's inherited `umask 077`; focused `0022`, `0027`, and `0077` observations are
useful portability diagnostics but do not replace the committed fixed-command qualification. This
is not a sixth C8 stale binding, production-writer repair, PDF change, theorem change, estimator
change, or scientific finding.

A third, disjoint operational correction selects exact GIL-enabled CPython 3.14.6 for the complete
local recipe and the hosted post-setup retained/C9 gates. The local recipe preflights both its
inherited `python3` route and the identical clean environment used by the mathematical-workflow PDF
scripts. One hosted pre-setup checkout-normalizer call plus four normal/optimized action-pin
checker/self-test calls remain runner-Python surfaces outside that exact-3.14.6 scope. C8 selected
the 3.11 family but failed before
reaching immutable V7's minor-sensitive `ast.dump` projection. New v9 complete-function guards use
raw source-slice SHA-256; a documentary review found those selected slices equal on exact CPython
3.11.13, 3.12.11, 3.13.7, and 3.14.6, with no qualification or portability credit. Immutable V7
remains runtime-bound. Preflights observe bounded command points; they do not authenticate an
interpreter, bind executable bytes, prove atomicity or absence of later path mutation, or enumerate
every transitive process. The AST/source-route checks and hostile mutations are finite regression
evidence for a fixed lexical roster, not proofs of semantic soundness, causal execution, or
non-bypass. Dynamic namespace mutation and arbitrary execution custody remain outside those
analyses. Exact whole-file, tree, replay, and human-review custody remain authoritative within their
stated bounds. This correction
is not a sixth stale binding,
fixture repair, cross-minor portability result, or scientific finding.

The historical draft-safe controls were:

```text
python3 -I -S -B scripts/capture-ksg-m1a-composite-v9.py --self-test
python3 -O -I -S -B scripts/capture-ksg-m1a-composite-v9.py --self-test
python3 -I -S -B scripts/capture-ksg-m1a-composite-v9-local-closure.py --self-test
python3 -O -I -S -B scripts/capture-ksg-m1a-composite-v9-local-closure.py --self-test
python3 -I -S -B scripts/check-ksg-m1a-composite-v9-self-test.py
python3 -O -I -S -B scripts/check-ksg-m1a-composite-v9-self-test.py
```

The historical contract required the already-terminal C8 predecessor observation to be preserved
before C9 in a private
mode-0600 staging file. The token is supplied only through descriptor 3; do not place it in an
argument or environment variable:

```text
capture_dir="$(mktemp -d "${TMPDIR:-/tmp}/pid-rs-c9-predecessor.XXXXXX")"
token_file="/absolute/private/path/github-token"
predecessor_staging="$capture_dir/predecessor-failure.json"
(umask 077; set -o noclobber
 python3 -I -S -B scripts/capture-ksg-m1a-composite-v9.py \
   --phase predecessor_failure --token-fd 3 \
   3<"$token_file" >"$predecessor_staging")
```

Do not install those bytes merely because retrieval returned zero. A successful capture command
emits only after two bounded provider passes validate strict response shape and identity, the exact
run/subject/conclusion, a common repository ID, and stable failed-job identities and partition.
It does not validate the emitted record against the v9 JSON Schema or require full normalized
equality of both repetitions; those checks first occur in `--validate-static`. There is no separate
staged-predecessor validation mode. Inspect the canonical record and retain its exact mode, size,
and digest before installing the reviewed bytes at
`audit/evidence/ksg-rev4-m1a-composite-predecessor-failure-hosted-capture-v9-2026-08-19.json`.
`--validate-draft` checks draft source shape and frozen byte bindings, not the capture's semantics.
Rerun draft validation and the hostile suite in normal and optimized isolated Python after
installation; the first separate checker-side repository parse of the committed predecessor is
`--validate-static` from the exact C9 commit, and C9 must not be pushed unless both modes pass. This
capture can never issue R8 and supplies no C9 qualification credit.
Even a newly emitted record only binds the current capture-tool descriptor and repeated provider
response bytes. Freshness is a controlled operator process, not authenticated collection time; the
format cannot distinguish a live collection from manual reconstruction of identical public response
bytes plus a changed descriptor. Never hand-edit or reseal the capture.

The historical contract allowed `just ksg-composite-v9` only from the exact clean committed C9
checkout. If it succeeded, the
typed recorder runs exactly that fixed command and writes L9 to a fresh mode-0600 path outside the
repository:

```text
local_closure_dir="$(mktemp -d "${TMPDIR:-/tmp}/pid-rs-c9-local-closure.XXXXXX")"
local_record="$local_closure_dir/local-closure.json"
python3 -I -S -B scripts/capture-ksg-m1a-composite-v9-local-closure.py \
  --output "$local_record"
```

Install no L9 record merely because the recorder returns zero. The receipt-derivation command below
is the separate checker-side staged validator for both L9 and the successor capture: it checks the
exact C9 commit/tree/message, the fixed local command, both clean endpoints, the applicable schemas,
and both semantic projections before it emits a receipt. It reuses the exact committed local
recorder's record validator and immutable hosted-capture primitives, so this is not an
implementation-independent reproduction. L9 is a bounded correlated local observation, not
attempt-number authority, a hermetic transitive-executable inventory, an atomic filesystem
snapshot, authentication, or trusted time.

Only after fresh attempt-1 repository CI, all four CodeQL language jobs, and the dedicated-v9
workflow succeeded for that same C9 SHA could the historical successor observation be captured.
The historical command required the exact C9 commit, tree, and three distinct provider run IDs:

```text
successor_capture="/absolute/private/path/successor-qualification.json"
(umask 077; set -o noclobber
 python3 -I -S -B scripts/capture-ksg-m1a-composite-v9.py \
   --phase successor_qualification \
   --successor-commit "$c9_commit" --successor-tree "$c9_tree" \
   --successor-ci-run "$ci_run" --successor-codeql-run "$codeql_run" \
   --successor-contract-run "$contract_run" --token-fd 3 \
   3<"$token_file" >"$successor_capture")
```

The historical route would validate the staged L9 and successor capture together and derive the
candidate receipt in the same fail-closed operation, only through two distinct, stable,
single-link regular-file descriptors at offset zero:

```text
receipt_staging="/absolute/private/path/composite-v9-receipt.json"
(umask 077; set -o noclobber
 python3 -I -S -B scripts/check-ksg-m1a-composite-v9.py \
   --derive-receipt --local-closure-fd 3 --successor-capture-fd 4 \
   3<"$local_record" 4<"$successor_capture" >"$receipt_staging")
```

The prospective R9 contract required an exact four-path unsigned direct child: the durable L9
record, fresh successor capture, deterministically derived receipt, and current-source regenerated
last. It required the first three installed bytes to be frozen before regenerating the
self-excluding manifest in both Python modes and requiring exact equality:

```text
state_dir="$(mktemp -d "${TMPDIR:-/tmp}/pid-rs-c9-current-source.XXXXXX")"
(umask 077; set -o noclobber
 python3 -I -S -B scripts/check-current-source-state-v1.py --emit \
   >"$state_dir/current-source.json"
 python3 -O -I -S -B scripts/check-current-source-state-v1.py --emit \
   >"$state_dir/current-source.optimized.json")
cmp "$state_dir/current-source.json" "$state_dir/current-source.optimized.json"
```

The historical route would install only equal reviewed manifest bytes. From the hypothetical exact
R9 commit, it would validate that the staged receipt bytes equaled the committed receipt and
satisfied their derivation, then validate the complete static contract in both Python modes:

```text
python3 -I -S -B scripts/check-ksg-m1a-composite-v9.py --validate-receipt \
  < "$receipt_staging"
python3 -O -I -S -B scripts/check-ksg-m1a-composite-v9.py --validate-receipt \
  < "$receipt_staging"
python3 -I -S -B scripts/check-ksg-m1a-composite-v9.py --validate-static
python3 -O -I -S -B scripts/check-ksg-m1a-composite-v9.py --validate-static
just ksg-composite-v9
just release-audit
```

In that historical contract, the final command would rerun the complete release route. Any false,
missing, nonterminal, wrong-attempt, wrong-SHA, or later-generation term leaves R9 unissued and
requires another append-only contract version. All four artifacts are project-defined operational
observations, not mathematical, scientific, authentication, or independent-replication evidence.

The v4 capture and receipt commands documented by the historical process report described a
conditional route that was never admitted. C4's attempt-1 qualification failed, R4 is permanently
unissued, and the two reserved v4 evidence paths must remain absent. Do not run the v4 live capture,
derive an R4 receipt, reinterpret a rerun as attempt 1, or seed evidence from its synthetic fixture.
Composite-v5 uses separately versioned predecessor/successor captures and a separately typed R5
receipt; those artifacts preserve the failed observation without reviving or renaming R4.

### Current exact-C12 terminal boundary

Exact C12 `01466e88b0550333c2718f1716289e9642e30dc6` is terminal with zero qualification
credit. Attempt-1 CodeQL succeeded; attempt-1 repository CI and dedicated-v12 failed. Thus Q12 is
false for either possible L12 value and R12 is permanently unissued, while L12 itself remains
`not_adjudicated`. The [current revision index](../claims/KSG-INTEGER-HARMONIC-001/revision-index.md)
and [Lean 4.33 freeze/replay record](../audit/formal/LEAN_4_33_FREEZE_AND_REPLAY.md) are the current
human authorities. The canonical terminal record and schema are:

```text
audit/evidence/ksg-rev4-m1a-composite-v12-terminal-failure-2026-08-23.json
audit/schemas/ksg-rev4-m1a-composite-v12-terminal-failure.schema.json
```

The record binds five retrieved failed-job log byte counts and SHA-256 values but does not retain
the logs or authenticate the retrieval. It does not infer the actual hosted `.git/info/exclude`
mode from the shared failure marker, adjudicate the secret-scan finding, or claim an L12 outcome.
The original checker and dedicated-workflow bytes remain recoverable from exact C12 Git objects.
The C12-owned path-policy JSON remains an unchanged prospective pre-run snapshot; its candidate
fields are historical source, not a competing current-state authority.
Descendants run only the repeatable refusal/preservation surface:

```text
just ksg-composite-v12                 # always refuses replay
just ksg-composite-v12-preservation    # zero-credit terminal preservation
```

The preservation checker and its 34-mutation hostile suite run in normal and optimized isolated
Python modes. They require the exact C12 commit/tree/parent/message/delta, false Q12, permanently
unissued R12, `L12 = not_adjudicated`, absence of reachable R12 messages/evidence, one terminal
record introduction, immutable descendant preservation, and exact historical C12 source recovery.
The repurposed dedicated workflow is nonqualifying and cannot create an attempt-1 term or receipt.

The schema alone grants no status. Hosted identifiers, times, logs, alerts, and artifacts remain
unauthenticated observations. M1a stays `integration_no_go`; this route provides no KSG M1c,
estimator, support, calibration, categorical MGW, Schick--Poland, Ehrlich continuous, `I_min`,
PID2/PID3, quantized/mixed-support, package, release, objective, or application evidence.
<!-- END KSG_M1A_HOSTED_RECOVERY_README_V1 -->

The W1b runtime lane uses one finite `n=4,k=1` predecessor-adjacent fixture in both source orders.
Pair diagnostics bind ordered counts; pair and xblocks bind association-specific selected bits and
covered source mutations under forced brute/kd-tree backends. The selected bits are one ordered
position below correctly rounded exact-real `5/6`. This does not close the general P2 nextafter
corpus or establish neighbor geometry, support, consistency, calibration, or any PID result.

The modular certificate classifies exact zero versus nonzero only for the frozen 8,198 rows. Each
selected prime separately separates the 354 structural endpoints from the 7,844 nonendpoints;
the three primes are redundant fault-diversity lanes, not a CRT proof. The retained rejected-prime
collisions demonstrate that zero residue does not generally imply exact rational zero. The
odd-prime identity `H_(p-1-t) = H_t (mod p)` explains why the four `p=1000003` collisions are
signed/order copies of one `H_999999=H_3` event. The selected primes share this reflection
structure, so neither reflection-index presence/absence nor three fields supplies an independence
or separation proof; exact exhaustive certificate replay is the bounded authority. Recursive
path-aware JSON shape/type/value equality rejects 2/2 Boolean/integer controls separately from the
28/28 registered modular scientific/custody mutations in both interpreter modes. The composite
control `1000001=101*9901` bypasses the small-prime `2..37` prefilter and reaches the deterministic
u32 Miller--Rabin witness loop; that establishes path coverage only. The certificate is not a
universal harmonic-zero theorem.

Lean checks 19 exact finite-sum, index-map, symmetry, monotonicity, range-bound, and
rational-to-real theorems; Z3 checks four separately encoded, premise-explicit conditional
obligations. Both retain the positive-integer digamma identity as a typed analytic premise and
share human-selected signs, maps, and statements. They do not prove Rust or binary64 refinement,
neighbor geometry, estimator or support validity, continuous shared exclusions, PID semantics,
calibration, or application validity.

Before solver execution, the Z3 checker performs a bounded complete ASCII S-expression parse with
exact ordered per-file command/declaration/assertion profiles and `Bool`/`Int`/`Real` type checks.
It validates correlated raw-byte and token-stream pins, derives the positive preflight only from
the validated in-memory negative snapshot, and sends both snapshots to Z3 over standard input.
Normal and optimized replay retain 12/12 satisfiable semantic countermodels and separately reject
52/52 checker controls: 16 lexer/parser, 25 profile/type, and 11
custody/transport/result. Those inventories are not additive theorem counts. The two pins are
correlated custody views, not independent proof routes, and a retained well-typed wrong-theorem
dual rebase preserves the expected solver answers. Theorem intent therefore remains a
human/Git/receipt cut.

The source/count derivation `x+y <= n+k` is retained only as a conditional set lemma for an
eligible row with finite positive joint radius, an unambiguous unique kth shell, exact
strict-radius membership counts over one common row set, and the inventoried exclusive or
anchor-inclusive map. Neither it nor the resulting stronger balanced harmonic lower bound is
promoted to the revision-4 theorem inventory; source refinement, formal and compiled evidence,
mutations, provenance, and any runtime attainability claim remain open.

The scientific process, corrected claims, and negative paths are recorded in the
[revision-4 correction ledger](../claims/KSG-INTEGER-HARMONIC-001/correction-ledger-v4.md), the
[integration disposition](../claims/KSG-INTEGER-HARMONIC-001/integration-disposition-v4.md), and
the retained
[Decimal](../claims/KSG-INTEGER-HARMONIC-001/failures/decimal-reference-metric-conflation-v4.md),
[modular](../claims/KSG-INTEGER-HARMONIC-001/failures/modular-zero-residue-collisions-v4.md), and
[SMT-LIB](../claims/KSG-INTEGER-HARMONIC-001/failures/smtlib-shape-and-snapshot-v4.md) failure
memos. External model reviews are advisory process records only and are not claim evidence.

Replay the preclosure arithmetic, certificate, formal, and claim-custody lanes in normal and
optimized Python modes:

```text
python3 scripts/generate-ksg-local-arithmetic-oracle.py
python3 -O scripts/generate-ksg-local-arithmetic-oracle.py
python3 scripts/check-ksg-harmonic-revision.py --exact-only
python3 -O scripts/check-ksg-harmonic-revision.py --exact-only
python3 scripts/check-ksg-harmonic-revision.py --binary64-only
python3 -O scripts/check-ksg-harmonic-revision.py --binary64-only
python3 scripts/check-ksg-harmonic-exact-enclosure.py
python3 -O scripts/check-ksg-harmonic-exact-enclosure.py
python3 scripts/check-ksg-harmonic-exact-enclosure-self-test.py
python3 -O scripts/check-ksg-harmonic-exact-enclosure-self-test.py
python3 scripts/check-ksg-harmonic-revision.py --enclosure-only
python3 -O scripts/check-ksg-harmonic-revision.py --enclosure-only
cargo test --locked -p pid-core --all-features stats::tests::ksg_integer_harmonic_range_matches_decimal_oracle -- --exact
cargo test --locked --release -p pid-core --all-features stats::tests::ksg_integer_harmonic_range_matches_decimal_oracle -- --exact

python3 scripts/generate-ksg-harmonic-modular-certificate.py
python3 -O scripts/generate-ksg-harmonic-modular-certificate.py
python3 scripts/check-ksg-harmonic-modular-certificate.py
python3 -O scripts/check-ksg-harmonic-modular-certificate.py
python3 scripts/check-ksg-harmonic-modular-certificate-self-test.py
python3 -O scripts/check-ksg-harmonic-modular-certificate-self-test.py

python3 scripts/check-lean-ksg-integer-harmonic.py
python3 -O scripts/check-lean-ksg-integer-harmonic.py
python3 scripts/check-lean-ksg-integer-harmonic-self-test.py
python3 -O scripts/check-lean-ksg-integer-harmonic-self-test.py
python3 scripts/check-z3-ksg-integer-harmonic.py
python3 -O scripts/check-z3-ksg-integer-harmonic.py
python3 scripts/check-z3-ksg-integer-harmonic-self-test.py
python3 -O scripts/check-z3-ksg-integer-harmonic-self-test.py

python3 -I -S -B scripts/check-ksg-harmonic-revision-v4-preservation.py
python3 -O -I -S -B scripts/check-ksg-harmonic-revision-v4-preservation.py
python3 -I -S -B scripts/check-ksg-harmonic-revision-v4-preservation.py --historical-tree-replay
python3 -O -I -S -B scripts/check-ksg-harmonic-revision-v4-preservation.py --historical-tree-replay
python3 -I -S -B scripts/check-ksg-harmonic-revision-v4-preservation-self-test.py
python3 -O -I -S -B scripts/check-ksg-harmonic-revision-v4-preservation-self-test.py
python3 -I -S -B scripts/check-ksg-revision4-terminal-index.py
python3 -O -I -S -B scripts/check-ksg-revision4-terminal-index.py
python3 -I -S -B scripts/check-ksg-revision4-terminal-index-self-test.py
python3 -O -I -S -B scripts/check-ksg-revision4-terminal-index-self-test.py
```

The four live-applicable historical switches are scoped diagnostic routes. The superseded
`--claim-only` and `--release-only` switches and the separately historical-only `--catalog-only`
switch are retained only through exact-tree replay. The revision-4 checker remains permanently
preclosure-only: its default route intentionally exits nonzero with the exact lifecycle status and
has no positive final parser. The descendant wrapper is likewise not an M1c authority.

`check-ksg-revision4-terminal-index.py` is the live current-reader successor for the revised
revision-4 index. It exact-binds that index, its relative C12 boundary link, the terminal record and
schema, the existing terminal checker, and the JSON-schema helper loaded by that checker. It
requires the indexed final decisions and evidence matrices to remain absent, independently derives
`Q12 = false` for both Boolean values left open by `L12 = not_adjudicated`, requires
`R12 = permanently_unissued`, and grants zero qualification credit. It executes the terminal
checker in normal and optimized isolated Python and requires exact status and output parity. It
never reads or activates the historical active packet, `--claim-only`, or any archive route.

The companion self-test has 54 controls: 52 semantic, process, and filesystem mutations plus two
hostile interpreter launches. Its clean baseline runs the full real-root production checker in
both modes. Individual mutations call the same digest-pinned production validators in memory or
against private temporary filesystem objects; the suite does not create 52 copied repositories or
replay the complete historical C12 Git traversal for each mutation. The gate is bounded fail-closed
custody evidence. It does not establish exhaustive bypass resistance, Git or provider
authentication, trusted time, mathematical or estimator correctness, an inference about the value
of `L12`, or qualification.

`generate-finite-alphabet-plugin-oracle.py` independently rebuilds a 100-digit Decimal corpus for
the listed two-, three-, and four-source SxPID tables and the listed two- and three-source `I_min`
tables. It also includes minimum-tie crossings and realization-key changes. The generator uses
direct published definitions and a generic finite-poset inversion. It imports no pid-rs code or
third-party package. The default command rejects stale fixture bytes, a stale fixture digest, or a
stale embedded generator identity. The Rust test binds the fixture, generator identity, definition
status, tested-code paths, and limitations. It separately checks fixed-quantizer wrapper equality
against direct categorical calls. This is bounded software evidence. It is not an asymptotic proof,
a portable binary64 error theorem, or external review.

`generate-dependency-colored-sxpid-oracle.py` rebuilds the SxPID-under-dependency-coloring challenge
corpus. It uses exact rational arithmetic for finite probability and count identities and
400-digit Decimal arithmetic for logarithms. It enumerates the finite-field
pairwise-independence counterexample, copied colors, singleton colors, adaptive coloring, support
deletion, an unspecified-mixing construction, a generic net-weight range extremizer,
univariate-marginal control and new support. It reconstructs three endpoint-valid negative-lift
counterexamples. It audits all 64 ordered conditioned-diamond coordinate pairs in each of seven
exact rational cases. It checks the ordinary-diamond and conditioned-nested exact identities on
the same inputs, which include zero-lift and unnormalized algebra-only boundaries. Nine cases have
six positive displayed masses that sum to one and realize all exact conditioned-diamond extremal
regimes. Two cases attain the refined union-reciprocal bound exactly; their ratio to the older
reciprocal-mass bound is $999/1000$. Six two-cell SxPID cases attain $\Lambda$ for redundancy and
unique components and reject the false all-atom $\Lambda-\eta$ refinement. It also checks
class-size constants, the
telescoping error allocation, all displayed bounds on six committed two-source law pairs, and one
fixed-width overlapping-window population law. One full-support pair is a bounded near-tightness
challenge for the refined $\Lambda-\eta$ synergy constant. The retained generic range example is
superseded for the two-source SxPID-specific range conclusions. It is not an SxPID-realizability or
sharpness result. The Rust test compares the committed logarithmic values with the categorical
SxPID implementation. It independently reconstructs each local law pair, $\delta$, $\eta$,
$p_{\min}$, $\Lambda$, $\Lambda-\eta$, $L$, $h$, the diamond ceilings $J$ and $J_q$, the atom
family, and every bound from the committed count tables. For reconstructed logarithmic constants
and bounds, it uses the scale-aware
tolerance

$$
32\,\mathtt{f64::EPSILON}
\max(1,|x_{\mathrm{Rust}}|,|x_{\mathrm{oracle}}|).
$$

It uses an absolute ceiling of
$32\,\mathtt{f64::EPSILON}$ nats for categorical estimator outputs. A separate bounded suite uses
ten refined-modulus cases and six endpoint-ceiling cases. It reconstructs 400-digit references
from the exact real values of parsed binary64 inputs. Stored hexadecimal payloads bind all parsed
operands and represented subtraction results. The cases include adjacent values around both
branch seams, zero displacement, a tiny ratio, a moderate ratio, an extreme normal-scale input,
the exact lower endpoint of the upper-branch floor ratio, normal and subnormal near-boundary
floors, a floor near one, the exact positive-zero endpoint, and the smallest positive subnormal
floor. The Rust test uses adaptive series, quotient-log,
transformed, and log-domain routes. It
requires selected naive inverse-quotient and cancellation routes to fail. An expected zero must
match positive zero bit for bit. Other stability comparisons use 256 × `f64::EPSILON` times the
larger of the oracle magnitude and the bounded operation scale. A selected naive route must be
nonfinite or differ by more than 1024 times that tolerance. This is bounded internal evidence. It
is not a proof of the concentration theorem, an interval implementation, or a general binary64
error certificate.

`generate-support-change-tolerant-sxpid-oracle.py` independently constructs a bounded categorical
SxPID challenge fixture without importing the Rust implementation. It uses exact `Fraction`
probabilities and lattice coefficients. It uses 160-digit `Decimal` arithmetic only for natural-log
reference values. The committed corpus contains 18 law pairs and replays 36 public count tables for
two through four sources. It includes support creation and deletion, endpoint cases, equality
witnesses, rare disappearing keys, the active-face Fannes falsifier, the net-residual shortcut
falsifier, full-lattice Möbius data, and a fixed seeded challenge set. The paired Rust test
reconstructs event probabilities, pointwise cumulatives, Möbius atoms, averages, and every declared
bound from raw count tables. This is implementation-separated bounded evidence. The decimal values
are not rigorous enclosures, the corpus is not a universal proof, and separation from the Rust
source is not independent authorship or external review.

`check-lean-finite-convergence.py` requires the frozen Lean 4.33.0 release at commit
`d8b18978322de05a8f3dba51ef03cf5461676c17` and the committed Lake manifest. Its version probe
requires one exact Release identity line and empty stderr. The
checker binds the full manifest bytes and all nine package revisions. It rejects extra packages.
It also checks each dependency checkout's root, revision, origin, and clean status. It disables
global and system Git configuration and Git environment routing for these checks. It retains the
checkout's local configuration so it can verify the recorded origin. Ignored build and cache files
do not make a checkout dirty. The checker rejects `admit`, `axiom`, `constant`, `sorry`,
`sorryAx` and `native_decide` in the executable source of the eleven bound Lean files. It
builds the project with Lake. The bundled `leanchecker --fresh PidFiniteConvergence` reads the
compiled module and imports, then replays loaded safe, nonpartial declarations into an empty
kernel environment. The checker relies on the installed Lean kernel and built dependency objects. It
enforces an exact ordered inventory of all 339 source-level declarations across eight imported
modules and runs `collectAxioms` on all 246 named source theorems. The complete two-source
count/event bridge and the complete two-source count-to-atom bridge are separately SHA-256
bound. Two separately digest-pinned semantic contracts compile with an unlimited heartbeat and
fix the reviewed count/event transcription, the complete two-source Möbius/zeta tables, all 24
componentwise cumulative/atom coordinates, exact products, scaling, and sign fixtures. Compiled
`example`s and private contract helpers are checked surfaces but are not included in the 246
named-theorem `collectAxioms` inventory.

The 4.33 migration permits exactly seven narrow `.types false` compatibility routes: three around
the generated `Fintype` derivations for the fixed two-source node/component/atom types and four
inside exact finite proof terms. Broad or file-global transparency switches fail closed. The
versioned replay and no-release-chasing policy are checked with:

```text
python3 -I -S -B scripts/check-lean-toolchain-freeze.py
python3 -O -I -S -B scripts/check-lean-toolchain-freeze.py
python3 -I -S -B scripts/check-lean-toolchain-freeze-self-test.py
python3 -O -I -S -B scripts/check-lean-toolchain-freeze-self-test.py
```

The most recent accepted append-only receipt path is
`audit/evidence/lean-4.33.0-darwin-aarch64-current-project-replay-2026-08-19-r14.json`.
The 11 August receipt, unsuffixed 12 August receipt, finalized `r2` receipt, finalized `r3` receipt,
finalized `r4` receipt, finalized `r5` receipt, finalized `r6` receipt, finalized `r7` receipt,
finalized `r8` receipt, finalized `r9` receipt, finalized `r10` receipt, finalized `r11` receipt,
finalized `r12` receipt, and finalized `r13` receipt remain exact-hash-bound prior evidence with
their original v1 and thirteen v2 schema identities. The `r14` suffix denotes the fourteenth
accepted slot in the sequence beginning 12 August. Counting the separate 11 August historical
receipt, it is the fifteenth receipt in the accepted/historical lineage. Rejected same-slot
artifacts are additional zero-credit documents; no total count of every generated receipt is
claimed. The suffix does not denote a calendar date, schema, theorem, review, assurance tier, or
independence revision. The `r14` route receives execution credit only for its exact bound command
and source state when that receipt exists and validates. Since C12, current operational-wiring
validation is separate and does not extend replay credit to changed operational bytes.

The freeze gate binds the exact empty-output `lake --quiet --wfail` clean build,
`leanchecker --fresh`, the complete
246-name axiom-query input, current 4.33 evidence, the complete selected active KSG and SxPID bridge
authority, and immutable 4.32 history. A canonical replay-receipt projection covers every observed
timestamp, path, and stream; within the custody map only the checker digest that would create a
checksum cycle is omitted. The self-test digest remains in the reviewed projection, and both
custody digests are checked directly against live bytes. CI, `just`, `AGENTS.md`, this guide, and
the dedicated freeze document are separately exact-hash bound. The companion self-test includes
valid-but-rewritten receipt observations, wiring drift, manifest-record overclaim, and scope/pin
mutations so a self-consistent narrative rewrite does not receive replay credit.
The replay runner constructs an exact 15-variable environment with fresh empty `HOME` and
`TMPDIR`, fixed locale/timezone, and no inherited tool or Python routing; all Python children use
`-I -S -B`. Every child receives the exact theorem-audit payload or an explicitly supplied,
seekable-file-backed empty standard input, never the caller's stdin, and the runner fixes its process and child-file creation
mask to `0077`, clears the inherited signal mask, and restores default dispositions for five
reviewed control signals. Other operating-system process limits remain execution premises. It
validates exact Lean/Lake identity before building and rechecks the complete bound
static surface both before and after the command sequence. Those endpoint checks detect bounded
drift but are not an atomic snapshot. The tracked runner `generate-lean-4.33-replay.py` accepts no
arguments: it uses exact reviewed repository, output, Darwin Lean-bin, Python, and archive route
constants. It rejects any extra argument before runner-controlled repository/archive/output
lookup, repository-module load, child launch, or write; hashes the single-link archive through a
stable no-follow descriptor; and repeats symlink-aware build/config absence checks immediately
before the clean build. Receipt construction remains private at mode `0600`; the retained
descriptor is changed to exact mode `0644` and fsynced before the final name is linked, and the
published single-link receipt is revalidated at mode `0644`. Its exact
invocation and the boundary that fixed host-local routes are not authenticated executables are
recorded in the freeze document. The pinned executable set includes Lean, Lake, LeanChecker, and
Python; Lake child selection is bounded by the release-bin-first `PATH` and the same leaf
snapshots. Stable path/digest snapshots immediately before direct child launch and after replay
detect bounded drift but are not an atomic binding to the bytes the OS executed. The first
11 August replay, first 12 August replay, finalized `r2` replay, and finalized `r3` replay remain
byte-preserved prior evidence; none is relabelled as current runner custody. Replay-time
checker/self-test hashes are fully projected; after the reviewed projection
is pinned, finalization changes only that checker literal and the receipt's deliberately
projection-omitted live checker digest; the replay digest remains the endpoint hash. The final
checker reconstructs its zero-placeholder replay source and allows no other checker
replay/final-byte difference. The provisional no-clobber receipt becomes immutable only after this
two-edit finalization and normal/optimized checker plus self-test replay.

Before the zero-argument generator is invoked, the v9 hostile suite also checks the live pre-replay
cut, not only synthetic mutations: the projection must be the unique zero placeholder, the
scalar/map pair must bind the exact v9 checker, and that checker's normalized-Lean binding must be a
unique one-line literal equal to the three-placeholder Lean hash. A fresh-C9 preflight exposed this
distinction by rejecting a multiline binding before any Lean child command, build/config creation,
or receipt publication and creating no `r14`. That local failure receives zero execution, replay,
qualification, or scientific credit. After any such failure caused by authored bytes, return the
three cyclic positions to placeholders, add the missing regression, and restart the complete cut;
do not treat a second invocation as an unreviewed retry.

The Lean self-test makes the live distinction explicit. With all three cyclic positions reset, it
emits `authoring-placeholders-not-generator-ready`; that authoring-state pass is not a generator
readiness result. Once the projection remains zero and the scalar/map pair is finalized, it calls
the generator's own side-effect-free `validate_composite_v9_cut_state` against the live files and
emits `live-pre-replay-ready`. That operator-observed output is not an `r14` command record and
receives no receipt-custody credit. At a separate call site, the exact bound generator uses the same
validator implementation once before the replay command sequence; the shared implementation leaves
common-mode risk. Full static checks and custody snapshots precede the sequence, and full static
checks plus custody and executable comparisons follow it before receipt publication. A successfully
published `r14` therefore follows those bracketed endpoint preconditions without claiming
per-command or atomic custody of the self-test invocation or stdout.

The runner also refuses to start unless the three-way composite-v9 checksum cut is invocation
ready. The replay projection must still be the unique exact zero-placeholder source expression;
the Lean composite-v9 scalar and the `scripts/check-ksg-m1a-composite-v9.py` operational-map row
must be equal nonzero literals hashing the exact final v9 checker; and the v9 checker's unique
nonzero `EXPECTED_NORMALIZED_LEAN_CHECKER_SHA256` literal must reproduce the Lean source after
normalizing exactly the projection, v9 scalar, and v9 operational row to their reviewed placeholder
forms. The retained v4/v5/v6/v7/v8 checkers, their ordinary operational-map rows, and
r9/r10/r11/r12/r13 receipts are immutable prior evidence: they are neither rewritten nor part of
the r14 normalization cut.

Finalization is deliberately acyclic. First freeze the v9 self-test, this guide, the freeze guide,
and every other non-cut byte and digest row. With all three Lean cut positions in placeholder form,
compute `H_L` from that exactly normalized Lean source and write only `H_L` into the v9 checker.
Then freeze the v9 checker, compute `H_V` from its exact final bytes, and write the same `H_V` into
only the Lean v9 scalar and v9 operational row. Leave the replay projection as `"0" * 64`, rerun
the normal and optimized hostile suites, and invoke the zero-argument replay generator exactly
once. Only after it no-clobber-publishes the provisional r14 receipt may the established two-edit
receipt finalization replace the projection literal and the projection-omitted live Lean-checker
custody digest. Any change to the v9 self-test or another normalized Lean input after `H_L` was
computed invalidates the cut and requires restarting this sequence. The generator predicates run
before replay commands and publication; the hostile suites exercise causal checker drift,
projection-finalized, missing, duplicated, mismatched, normalized-cut, and operational-map-omission
mutations.

For every natural-valued count function with positive total on a complete finite two-source key
space, the first bridge identifies the four signed-net averaged cumulatives as support-restricted
count-weighted logarithmic sums. The second bridge applies the exact four-node Möbius transform
componentwise and identifies all 24 informative, misinformative, and net cumulative/atom
coordinates with explicit positive rational products and scaled logarithms. Publication-facing
event semantics is a reviewed repository transcription, not a Lean theorem connecting a paper to
the formal definitions. Rust refinement, binary64 behavior, more than two sources, component
nonnegativity, and population validity remain out of scope. The dedicated CI job runs the same
inventory, build, kernel, semantic-contract, and axiom-basis checks.

`check-lean-finite-convergence-self-test.py` copies only the checked Lean sources into isolated
temporary fixtures. Under normal and optimized Python it rejects exact static source/digest
mutations plus baseline-first isolated mutations of the count/event module, atom module, and atom
semantic contract. The registered classes cover imports and inventories; same-name theorem
weakening; proof-escape and native-evaluator injection; event, count, coordinate, component,
Möbius/zeta, inverse, weighted-product, quotient, scaling, sign, and positivity changes; and
semantic-contract fixture drift. Each current route is bound to its declared rejection contract.
Comment and string masking prevents proof-escape words in non-code text from becoming false
positives. The exact mutation counts and identifiers are emitted by the checker rather than
duplicated in this prose.

`check-finite-convergence-document-semantics.py` is a deliberately narrow semantic-drift guard for
the two finite-convergence papers. It binds the named DC/FA definitions and theorems, the
common-row-law/independence separation, Janson's exact $T^2=V_n$ provenance, the Weissman subset
step, Rota's classical Möbius-inversion provenance, the Birkhoff and Keane–Petersen source
locators for the pointwise ergodic theorem, the conditional-transform target, retained
counterexamples, and formal-evidence boundaries across Markdown, LaTeX, and the method catalog.
Its isolated mutation suite runs under normal and optimized Python. The checker is a fail-closed
change detector; exact phrases and catalog links cannot establish theorem truth, source
applicability, or completeness of a literature review.

`check-finite-alphabet-convergence-pdf.sh` builds the standalone mathematical paper from
`audit/formal/latex/finite-alphabet-plugin-convergence.tex`. It fixes the build time and timezone,
rejects LaTeX warnings and box defects, and requires exact byte equality with
`output/pdf/finite-alphabet-plugin-convergence.pdf`. It needs `latexmk` and a pdfTeX installation.
It first runs the semantic-drift guard and then requires the rendered PDF to expose the FA labels,
motivation, conditional-transform target, counterexamples, correction ledger, open work, evidence
boundary, and Rota citation. The check establishes deterministic document generation and rendered
presence in that toolchain. It does not enlarge or prove any mathematical claim.

`check-two-source-sxpid-count-atom-bridge-pdf.sh` applies the same deterministic,
warning-free contract to the dedicated two-source count-to-atom bridge paper. It exact-rebuilds the
reviewed source/PDF bytes and requires rendered text naming the 24-coordinate surface and the
explicit boundary between exact Lean algebra and unproved publication correspondence,
Rust/binary64 refinement, component nonnegativity, higher-source generalization, and population
claims.

`build-sxpid3-source-marginal-audit-pdf.sh` renders
`SXPID3_SOURCE_MARGINAL_AND_BOUNDED_AUDIT.md` through an isolated Pandoc/LuaLaTeX pipeline and
requires warning-free A4 documents with embedded Unicode fonts. Default `--exact` mode requires
the two isolated builds to be byte-identical. Explicit `--cross-toolchain` mode first applies the
same raw comparison. Only status 1 may invoke the exceptional strict trailer-ID projection in the
exact, digest-pinned `check-mathematical-results-guide-pdf-id-variance.py`; status 2 or any checker
error is fatal.
The historical filename identifies the parser's first caller. Its reused contract is only the
context-independent PDF-syntax relation: each input must have one strict duplicated 16-byte hex
`/ID` pair owned by its final direct XRef stream, the decoded IDs must differ, and every byte
outside the four input payload spans must agree. No guide content, rendering evidence, or
mathematical claim transfers to this SxPID3 build. The builder stages and digest-checks a private
copy, runs its bounded
no-follow `--validate-inputs` route for every repeated pair, and hashes and rechecks both outputs
after the comparison and around publication. Cross mode requires an explicit canonical absolute
scratch output that is distinct from and does not alias the canonical PDF. It resolves an existing
temporary root to its physical path, removes a trailing slash before composing Kpathsea paths, and
rejects an absent root or filesystem `/`. Exact mode never invokes the ID projection. Its reviewed
SVGs explain the 18/108/166 distinction and the source-cylinder
factorization/prohibited-transfer witness. The builder imports their two exact tracked open-font
PDF derivatives and does not invoke librsvg. It validates both source/derivative pairs before and
after its isolated builds. It accepts only a canonical absolute `.pdf` destination below an
existing non-root canonical directory. It rejects symbolic and nonregular destinations and every
exact-path, symbolic-path, or hard-link alias of a required source. The complete required-source
digest sequence and destination are revalidated around publication, and the temporary publication
copy and final output must equal the already compared first build. This is bounded same-user race
detection and required-source alias/overwrite prevention under the assumption that the canonical
parent and private temporary directory remain stable. Publication uses a same-directory rename, but
validation and replacement are not one atomic filesystem transaction. This is not protection from
a privileged hostile process. The source-cylinder diagram uses explicit averaged-component words;
the canonical Markdown retains the formal plus/minus notation and its assumptions.
`check-sxpid3-source-marginal-audit-builder-self-test.sh` exercises nine accepted exact/cross,
environment-isolation, and temporary-root controls, 38 rejected
mode/fallback/renderer/output-custody cases, eight required-source alias cases, and five static
source-shape guards with fake render tools plus strict
real-PDF trailer fixtures. Its eight
hard-link cases cover every required source. The remaining cases cover missing or invalid modes,
canonical-output path and hard-link
aliases, exact rejection and cross acceptance of ID-only variance, outside-ID drift, parser and
`cmp` operational failure, parser-digest mutation, relative and noncanonical paths, absent parent,
wrong suffix, root parent, directory, FIFO, symbolic output and parent, exact-source alias, source
byte mutation, output-alias appearance, publication-copy mutation, and absent or filesystem-root
temporary directories. The builder invokes each build function directly rather than inside command
substitution, so Bash does not suppress `errexit` within the function. One Pandoc hostile writes
usable-looking TeX and one renderer hostile writes stale-looking PDF and log files; both return
nonzero and the builder must stop on the exact failing stage. Two later-inspection hostiles mutate
the staged parser and an already compared build; repeated digest checks must reject both before
publication. Accepted temporary-root controls cover a trailing slash and a symbolic
alias after both resolve to the same physical private directory. The static guards require the PDF
gate to pass its mode into the builder while keeping rebuilt-versus-committed text comparison raw
and keeping the ID parser absent from that comparison layer. A fourth guard rejects any use of the
guide-only typed font-resource alpha-equivalence checker in the SxPID3 builder or PDF gate. The
complete 4-control/28-hostile
parser suite remains owned by the guide gate; using its canonical guide PDF as a parser fixture
transfers no guide evidence to SxPID3. A fake `mktemp` requires terminal `X` placeholders, and an
escaped-directory mutant must be refused without cleanup outside the bound parent. A hostile
`BASH_ENV` payload and an exported `mktemp` function must not execute in nested Bash; the launchers
cross an external `env -i` boundary instead of relying on a post-startup `unset`. A second fake
`mktemp` returns a hard link with a valid parent, name, and regular-file shape. The builder must
reject it before copying, retain the refused link for adjudication, and leave its victim unchanged.
Every ordinary case rejects temporary publication and build-root residue. The builder, gate, and
focused self-test canonicalize fresh temporary roots and bind exact cleanup parents plus
device/inode identities. Top-level signal traps request statuses 130 and 143, but the suite does not
claim an integrated signal theorem: cleanup refusal or a child failure wrapper can change the
observed result. These fixtures validate control flow and fail-closed diagnostics; they do not
authenticate tools, model every race, or establish PDF or mathematical correctness. The
[checkout-integrity incident record](../audit/evidence/sxpid3-pdf-checkout-integrity-incident-2026-09-04.md)
documents why these defenses were added, the bounded recovery, the clean disposable-canary result,
and the still-unresolved cause without attributing the event to the scripts.
`check-sxpid3-source-marginal-audit-pdf.sh` first applies the shared digest, PDF-object, and
open-font asset policy and runs that focused builder self-test. It then rebuilds the paper,
validates the committed and rebuilt files,
rejects visible raw TeX and doubled section
numbers, requires a populated PDF structure tree, enforces the reviewed same-page equation and
definition groupings, and requires the exact approved hyperlink set with extant repository-local
targets. The structure tree is emitted with LaTeX test-phase tagging and is not asserted to satisfy
PDF/UA; canonical Markdown remains the accessible source companion. Its
default `--exact` mode requires byte identity; `--cross-toolchain` requires equal extracted text
and geometry after both PDFs pass the complete validation. That rebuilt-versus-committed comparison
never invokes the repeated-build trailer-ID parser and performs no normalization or tolerance-based
comparison. One local old-toolchain observation used Pandoc 3.1.3, TeX Live 2023, and Poppler
24.02.0. Its two 467,454-byte repeated builds had SHA-256 values
`28e8a2de93d85213ac41a868af869d6a7615c6d68d600f0dec22fdcf586260d9` and
`15195c49dd1140faaeb99142a1d4e7b5a63f9290d663681bb61502bd8754483a`.
Raw comparison found 62 differing offsets; the strict parser accepted the pair after checking that
every one was inside the
two duplicated 32-hex-character trailer-ID payload spans in each file and every other byte agreed.
Exact mode rejected this pair. The raw PDFs are untracked, so this is a bounded operator
observation,
not independently replayable execution custody, general writer equivalence, portability,
authenticity, PDF/UA, or mathematical correctness. The paper records a finite-law theorem,
a fixed-transform consequence, a separately
proved continuity specialization, and bounded executable evidence. Rendering does not establish
the paper-to-code correspondence, arbitrary-alphabet/total coverage, Rust binary64 refinement,
estimator calibration, population validity, causal meaning, authenticity, or scientific priority.

`check-sxpid3-mgw-v5-program-a-semantic-bridge-v4.py` is the bounded Program-A semantic bridge
between the recorded Makkeh--Gutknecht--Wibral v5 source reading and the repository's three-source
categorical model. It exact-binds the human correspondence document and canonical machine record,
then reconstructs the result from small definitions: all 18 nonempty antichains of the seven
nonempty source masks; all 324 order/zeta entries with 129 true order pairs; the integer Mobius
inverse with 65 nonzero entries and both inverse products; 144 source-event truth cases; 288
source-and-target intersection cases; and all six source-label permutations as carrier, order, and
event automorphisms. A separate compatibility edge exact-binds the frozen conventions and both
bounded-route files, then requires the new carrier, full zeta matrix, and full Mobius inverse to
match their literal registries without importing either route's computation. The executable checks
the Boolean indicator premises of the generic count proof; the written proof supplies multiplication
by arbitrary nonnegative row weights and summation. The paper semantics stay explicit: Equation (4)'s OR is the
special case made from singleton collections, whereas Equations (5)--(8) use OR across collections
and AND within each collection. Reordering antichain branches is not the same operation as
permuting source labels.

The checker does not fetch or parse the external paper bytes. The bound source digests, fresh
owner-controlled acquisition replay, ten per-anchor transfer records, and exact page/source-line
anchors record one owner-controlled reading; independent external source acquisition and review
remains open. It also does not execute Rust, enclose logarithms, prove formal carrier completeness,
supply two formal Mobius routes, validate a parser, establish population or estimator claims, or
close Program A or Programs B--E. The companion self-test runs two baselines and, in both Python
modes, rejects four alternate-input routes, 28 canonical-record reseals, 12 semantic-source
mutations, six frozen-compatibility-file drifts, four coherently resealed compatibility-literal
mutations, and two plain-document drifts. Four of the 28 record-reseal executions cover JSON
Boolean `false` in place of integer `0` and floating `5.0` in place of integer `5`, each under
normal and optimized Python. The four separately counted compatibility-reseal executions cover
Boolean `False` in place of an integer Möbius-tuple entry and floating `129.0` in place of integer
census `129`. The production checker applies recursive exact type, shape, and value comparison to
all verdict-bearing record objects and all six parsed compatibility registries. The pre-correction
committed v4 checker used loose Python equality at both boundaries and is retained as documented
negative evidence rather than hidden. Those controls map the seven mutation recipes and fourteen
mode-specific observations in the
[inert historical-checker archive](../audit/archive/sxpid3-s1-historical-checkers-v1/DISPOSITION.md)
to current controls; the archive is not executed and earns zero closure credit. Two deliberately
coordinated prose/record/checker reseals remain accepted as
boundary diagnostics: executable self-consistency cannot replace source interpretation or
independent review, so those cases receive zero semantic or review credit.

```text
python3 -I -S -B scripts/check-sxpid3-mgw-v5-program-a-semantic-bridge-v4.py
python3 -O -I -S -B scripts/check-sxpid3-mgw-v5-program-a-semantic-bridge-v4.py
python3 -I -S -B scripts/check-sxpid3-mgw-v5-program-a-semantic-bridge-v4-self-test.py
python3 -O -I -S -B scripts/check-sxpid3-mgw-v5-program-a-semantic-bridge-v4-self-test.py
```

`build-numerical-assurance-pdf.sh` renders `NUMERICAL_ASSURANCE.md` through a bounded
Pandoc/LuaLaTeX projection. The Markdown is canonical. The projection imports two exact tracked
PDF derivatives of the handcrafted SVG explanations; `figure-assets.json` binds both source and
derivative bytes, their page boxes, and the observed renderer. The source-derived duplicated
trailer identifier also binds the header, Lua filter, tagpdf compatibility source, and figure
manifest. Fixed locale, timezone, creation date, three LuaLaTeX passes, warning checks, embedded
fonts, tagged structure, and atomic publication give same-toolchain reproducibility. These controls
do not prove the numerical theorems, SVG/PDF semantic equivalence, PDF/UA, authenticity, or
cross-toolchain byte identity.

`check-numerical-assurance-pdf.sh` validates the canonical Markdown math, regenerates the PDF, and
checks all 23 A4 pages. Its object gate pins the audited pypdf version; requires the source-derived
trailer identifier, `en-US` language, marked structure tree, bounded first-page `GoTo`, HTTPS-only
external links, and Link-only annotations; and rejects JavaScript, attachments, forms, collection
state, permissions actions, and unknown action types. The gate also requires the two imported
figure forms, reviewed text sentinels, embedded fonts, and a nonempty raster for every page. Exact
mode requires byte identity. Cross-toolchain mode still applies every source, object, text, font,
geometry, and raster-presence check, then requires identical layout text and A4 page geometry. That
fallback is only a bounded publication relation. It is not layout, font, raster, accessibility,
mathematical, statistical, estimator, or application equivalence.

`check-numerical-assurance-pdf-self-test.sh` runs one independent checker-contract audit, three
accepted-mode controls, and 44 hostile controls. Each fixture includes the three exact historical
Markdown inputs required by the production math checker. The [trailer
test](../audit/evidence/web-and-print-2026-12-27.md#a-pdf-can-look-correct-after-its-source-changes)
alters the two copies of the identifier in the PDF. It reads them back
before testing the reader. Each other mutation must preserve the two values.
Both gate modes reject each missing
archive and each one-byte archive change. The suite also covers source and trailer-identifier drift,
symbolic inputs, fixed page count, bounded OpenAction, forbidden actions, sentinels, source roster,
builder wiring, raster checks, both candidate validations, exact byte comparison, and the bounded
cross-toolchain text/geometry comparison. A serialization-only fixture must fail exact mode and may
pass only explicit cross-toolchain mode. The suite uses a fake builder to isolate checker logic; it
does not test builder failure modes or prove mathematics, visual equivalence, accessibility, or
general cross-toolchain equivalence.

The paper derives the 2,098-bit single-operand bound and the bound of 34 unsigned 64-bit words per sign on 32- and 64-bit targets. It gives
the exact ties-to-even branches and distinguishes exact reduction of represented operands from
exact estimation. It explains all repaired call sites, retained witnesses, rejected transfers,
resource charges, quantizer-cardinality semantics, oracle nonindependence, and open refinement
edges. Twelve implementation routes and a fifty-lens hostile review document the selected design
and alternatives. Ten application cards state physical inputs, alphabets, outputs, assumptions,
and reasons to prefer a simpler method. These review counts are process coverage, not theorem
evidence.

`build-cross-implementation-reverification-pdf.sh` renders
`audit/evidence/cross-implementation-reverification-2026-09-26.md` through Pandoc and LuaLaTeX. The
Markdown is canonical, and the projection has no figures. It uses the shared report design of
`pid-rs-report-tables.sty` and `pid-rs-workflow-publication.sty` through its `publication.tex`
template. A source-derived duplicated trailer ID binds the Markdown, the template, the Lua filter,
both style files and the tagpdf compatibility source. Fixed time, timezone and
locale, three LuaLaTeX passes, warning and glyph checks, embedded-font checks and atomic
publication give same-toolchain reproducibility. The builder accepts only an absolute PDF
destination in an existing nonsymbolic directory.

`check-cross-implementation-reverification-pdf.sh` validates the Markdown math, rebuilds the PDF
and checks all 26 A4 pages. The December revision distinguishes an ordered
neighbour from an unordered draw and a difference between two totals from
an error relative to one. The report explains why each of the 17 changed
inputs failed. Its current reproduction tests the original categorical and continuous data in
ordinary and optimized Python before it checks each refusal. Its pinned pypdf object gate requires the source-derived trailer ID,
`en-US` language, a marked structure tree, a bounded first-page `GoTo`, HTTPS-only external links,
Link-only annotations and the exact inventory of repository-navigation URIs. It rejects
JavaScript, attachments, forms, collection state, permissions and unknown actions, and it checks
reviewed text sentinels, embedded fonts and a nonempty raster for every page. Exact mode requires
byte identity; cross-toolchain mode requires identical layout text and page geometry. The report's
evidence directory is reproduced separately by its `run.sh`, which exports a commit, reruns the
Rust generators, the Python checks and the SMT obligation check, and compares every output with the
retained copy. The separate Gaussian diagnostic in Section 4.5 has its own recorded command
and execution projection; `run.sh` does not reproduce that later run. These checks establish
publication hygiene and output reproduction, not mathematical correctness,
estimator calibration or independent review.

`build-fault-tolerant-shared-exclusions-pdf.sh` and `check-fault-tolerant-shared-exclusions-pdf.sh`
follow the same pattern for `audit/research/fault-tolerant-shared-exclusions/EXPOSITION.md`, with
15 A4 pages and their own sentinels and link inventory. The note's `run.sh` takes the UCI data
directory, reruns the theory checks, the pid-rs down-set cross-check, all three experiment versions
and, with `--with-lean`, the Lean compile and axiom receipt, and compares every output with the
retained copy. The Lean file compiles against the pinned project in `audit/formal/lean` without
adding files to it.

### Galadriel placement checks

`build-pid-sensor-placement-and-galadriel-guide-pdf.sh` projects
`PID_SENSOR_PLACEMENT_AND_GALADRIEL_GUIDE.md` through Pandoc and LuaLaTeX.
Read the [first placement review](../audit/evidence/placement-and-editions-2026-12-21.md)
and [what the later checks add](../audit/evidence/feedback-and-room-2026-12-29.md#the-drone-test).
The [finite check](check-placement-subsets.py) starts from the eight
printed rows. It reconstructs the two targets, the error counts, the
two-source tables and the extra information supplied by audio. It
also tests the placement examples. Set `CREBAIN` and `GALADRIEL` to
the clone roots. The following comparison also needs Poppler for
`pdftotext`. Export the two exact versions to a fresh directory.

```sh
set -eu
work="$(mktemp -d)"
fixture=src-tauri/tests/fixtures/crebain_drone_mgw_v1.json
study=docs/CREBAIN-DRONE-MGW-STUDY.md
copy=crates/galadriel-justify/fixtures/crebain_drone_mgw_v1.json
git -C "$CREBAIN" archive 6ef60fabbf8c8a8008e7a77304d3e095b6b9e91d "$fixture" > "$work/source.tar"
git -C "$GALADRIEL" archive 466986416a711d2868b94dc26710e03e1761a57b "$study" "$copy" > "$work/study.tar"
tar -xf "$work/source.tar" -C "$work"
tar -xf "$work/study.tar" -C "$work"
cmp "$work/$fixture" "$work/$copy"
for flags in -IBS -OIBS; do
  python3 "$flags" scripts/check-placement-subsets.py --self-test --fixture "$work/$fixture" \
    --study "$work/$study" --pdf output/pdf/pid-sensor-placement-and-galadriel-guide.pdf
done
```

With no options the script needs only Python 3.11 or later. Each
external input adds a check. `--fixture` recomputes all 64 rows from
the measured axes and latent coordinates. `--study` compares all 66
printed mean components, including all 18 three-source atoms.
`--pdf` compares 14 passages and tables in the report. The optional
`--self-test` checks rejection of changes after each file has been read.
Keep the temporary exports for inspection or remove just those exports.

To reproduce the three placement diagrams, use the versions recorded in
[figure-assets.json](../audit/formal/latex/figures/pid-sensor-placement-and-galadriel-guide/figure-assets.json)
and the fonts named in each SVG. The observed system resolved Avenir Next
Bold and Medium and Menlo Regular. Matching family names do not identify
the files on another machine. The exporter fixes `SOURCE_DATE_EPOCH` at
1788324182. It paints the paper and shadows separately at three times
the SVG resolution. The foreground keeps the words as text. It does not
modify the repository.

```sh
set -eu
work="$(mktemp -d)"
name=pid-sensor-placement-and-galadriel-guide
figures=audit/formal/latex/figures/$name
for flags in -IBS -OIBS; do
  python3 "$flags" scripts/render-sensor-diagrams.py "$work/$flags"
  for stem in current-versus-proposed measurement-to-estimand placement-evidence-funnel; do
    cmp "$work/$flags/$stem.pdf" "$figures/$stem.pdf"
  done
  python3 "$flags" scripts/check-sensor-diagram-labels.py "output/pdf/$name.pdf" --self-test
done
```

The guide builder reuses the tracked diagrams. A separate pair of
files supplies the office cancellation figure. The builder checks the
manifest, page boxes and bytes before and after the build. Its repeated
trailer identifier depends on the Markdown, header, filters, manifest,
SVGs and PDFs. With the default epoch 1797811200, it runs LuaLaTeX five
times. Passes four and five must agree on the PDF, auxiliary file and
contents. A pending reference rerun fails the build. Some font and
tagging warnings remain. Read the review for the scope of the checks.
The builder accepts only an absolute PDF destination in an existing
nonsymbolic directory other than the filesystem root.
For retained build evidence, `PID_GUIDE_BUILD_EVIDENCE_DIR` can name an absent absolute directory
under an existing canonical parent. The builder creates that actual work directory with mode 0700
and retains it on success or failure. Unset, the variable preserves ordinary temporary cleanup.
If a caller selects a private TeX cache, keep it within the declared `TEXMFOUTPUT` boundary;
do not weaken TeX's output policy to make a cache writable.

`check-pid-sensor-placement-and-galadriel-guide-pdf.sh` validates the retained categorical-latency
archive and JSON receipt, including the 17 regular files and absence of AppleDouble
metadata. Run `python3 -IBS scripts/check-placement-timings.py --self-test` and repeat
with `-OIBS` to recompute each mean from 100 batches and compare all eight interval
endpoints with the archive, receipt and source. These are stored bootstrap endpoints.
The script does not repeat the historical bootstrap or measure a new time. It also
tests 14 rejected changes. The shell check rebuilds the guide and checks the expected source-derived trailer ID, tagged structure,
all 49 A4 page boxes, link actions, primary-source URLs, text sentinels, and every rendered page. Its
pinned pypdf object gate and exact 71-row font roster require every font to be embedded and
Unicode-mapped. Named CID/TrueType fonts must be subsetted; the two Type 1C rows must be subsetted
WinAnsi SourceSansPro-Bold and SourceSansPro-Regular, one each. The 23 renderer-produced Type 3
rows are admitted only as structurally exact, zero-area, nonpainting U+0020 spacing shims on the
three figure pages. The [text check](check-sensor-diagram-labels.py) separately compares
110 ordered SVG labels with the diagrams and pages 4, 17 and 22. It also checks 17
passages in the report. It runs 45 refusals on each PDF in each mode. The [subset check](check-placement-subsets.py)
retains all 19 refusals per mode. It adds 17 for formulas, decisions and
tables and 14 for the printed text of each PDF. The separate replay above
adds 17 checks on changed measurements or labels and three on copies of the
external tables. Only the replay with the fixture checks the original readings.
Before rebuilding, the leaf runs
`check-pid-sensor-placement-and-galadriel-guide-figure-import-self-test.py` in normal and optimized
Python. Each mode tests 37 cases against the actual pinned asset-validation body and two cases
against the actual pinned Pandoc filter: exact PDF substitution and refusal of a missing binding.
Fresh work directories retain each case during the leaf run. These 39 cases per mode cover the
selected import contract; they do not replace the complete PDF checks or prove builder behavior,
mathematics, visual equivalence, or general toolchain isolation. Subprocess timeouts and observed
stream limits are bounded checks, not hard storage quotas or arbitrary descendant containment.
Exact mode requires raw byte equality. Cross-toolchain mode first accepts raw equality and
otherwise requires exact layout-text equality after both files pass the complete page-geometry and
object checks. That fallback is a bounded text-and-geometry relation; it is not raw PDF equality,
PDF/UA, font/render equivalence, mathematical verification, benchmark comparability, estimator
calibration, sensor-placement validity, or a real-time qualification.

### Checks for other studies and reports

The [eighteen-family study](../audit/research/three-source-w02/README.md) supplies two checks of the archived test W02. Run `python3 -I -S -B audit/research/three-source-w02/replay.py --check-sources` to compare both original-source readers, the Lean transcription and the named declaration records. Give the same script `--lean-bin PATH` in place of `--check-sources` to compile its eight modules and replay each with stock Lean 4.34.1. The dedicated hosted replay pins the official Linux distribution. The aggregate publication gate additionally checks the report and its PDF. [Public native workflow](../.github/workflows/finite-three-source-stock-replay.yml)

The [four-script experiment](../audit/research/three-source-synthetic-projection/README.md) tests a reduction from all typed variable assignments to a smaller finite input. Its source check regenerates 37 Lean modules. Its hosted Linux workflow separately compiles the proofs, checks four expected compiler refusals and runs the stock checker in fresh processes. It retains partial evidence when a time or memory limit stops a stage. The fixtures in this experiment are artificial. [Workflow and resource limits](../.github/workflows/three-source-synthetic-projection.yml)

Run `python3 -I -S -B audit/evidence/normalized-shannon-reports-2026-11-20/check.py` to compare the saved native report outputs with all 184 fixed expected reports. It verifies the numerical observations for the original and corrected code. The public arithmetic study explains what the seven fields measure. [Definitions and finite results](../audit/research/normalized-shannon-arithmetic/README.md) · [Run the historical comparison on its two named branches](../audit/evidence/normalized-shannon-reports-2026-11-20/README.md)

From the repository root, run `python3 -I -S -B audit/research/three-source-six-certificate-observations/check.py` to check all 648 coordinate records and the 360 specified relations. The sibling `controls.py` checks the 20 expected refusals. Run `python3 -I -S -B audit/research/three-source-six-certificate-observations/check_schedule.py` to check all seven precision settings for two direct scalar inputs. It also checks that all 648 table coordinates met the interval test at 256 bits. The sibling `check_printed.py` reconstructs the six tables from the report, checks all 18 printed node keys and computes both endpoints of each of the 648 recorded intervals with rational arithmetic. These readers use Python's standard library. [Recomputation procedure](../audit/research/three-source-six-certificate-observations/README.md)

Run `python3 -ISB audit/research/three-source-supported-states/replay.py` and repeat with `-OISB` to compare the 22 archived weighted-count statements and the finite support, target-event and parity-table calculations. The parity check evaluates all 16 keys under all six source orders. The reader uses Python and Ruby. [Inputs, outputs and native PDF build](../audit/research/three-source-supported-states/README.md)

The [synergy-bound example](../audit/research/two-source-synergy-bound-example/README.md) compares two continuity bounds with the actual signed synergy change for two fixed categorical tables. From its study directory, run `python3 -I -S -B example.py --check`, `python3 -I -S -B verify_numbers.py` and `python3 -I -S -B verify_signed_synergy.py`. Repeat the commands with `-O` before `-I` for the optimized interpreter. The aggregate PDF gate runs all six checks. The last program reconstructs the signed atom from event counts. Rational arithmetic determines the sign and verifies rounding for these tables. The leaf builder’s `--check` compares freshly typeset bytes with the shipped PDF. Its `--check-committed` mode verifies the source and PDF digests, metadata, searchable text, embedded fonts and links without typesetting.

The [current mathematical results guide](../MATHEMATICAL_RESULTS_GUIDE_CURRENT.md) has a
[separate PDF](../output/pdf/mathematical-results-guide-current.pdf). Run
`python3 -I -S -B scripts/build-current-mathematical-results-guide.py --check` to rebuild and
compare the canonical bytes. On a different typesetting installation, `--check-committed` verifies
the tracked source and shipped artifact, including page text, authorship, fonts and link targets.
The exact and cross-toolchain aggregate modes use these respective operations. The published
[publication record](../audit/evidence/mathematical-results-guide-november-2026-11-19.md) describes the earlier four-page edition. The [20 November publication record](../audit/evidence/november-results-publication-2026-11-20.md) describes its five-page guide and both studies. The 21 November guide supplies the bootstrap ranks, the four-symbol distribution and the actual count assertions. The 23 November edition adds ten comparisons between a published method and a project result, with the assumptions, evidence and limits of each result. The 18-page [foundations report](../FOUNDATIONAL_SHARED_EXCLUSIONS_PID_AUDIT.md) checks the empty family, the log ratio and the determining-pair identity. The full 28-page foundation guide retains
its previously qualified builder and stricter structural and hosted profiles.

`build-mathematical-results-guide-pdf.sh` renders the preserved September input
`MATHEMATICAL_RESULTS_GUIDE_2026_09.md.in` through an
isolated Pandoc/LuaLaTeX pipeline. Default `--exact` mode requires two isolated builds to be
byte-identical. Explicit `--cross-toolchain` mode first attempts raw equality. Only raw comparison
status 1 can invoke the narrow trailer-ID projection; an operational comparison error is fatal.
Both modes require A4 documents with a populated structure tree, embedded Unicode fonts,
unchanged canonical inputs, and the exact reviewed diagnostic manifest. Unrecorded warnings,
layout errors, missing glyphs, and unresolved references fail the build. The current manifest
retains 46 tagpdf, one microtype, and one footnotehyper warning; it makes no PDF/UA claim. The guide embeds four handcrafted SVG derivatives. Its
shared guide/SxPID3 publication manifest binds five source/derivative pairs; the Sx-only
source-cylinder pair is staged for subset validation but is not embedded in the guide. The build
imports exact tracked one-page
PDF derivatives instead of invoking an rsvg version at build time.
The manifest binds both members of every source/derivative pair, the observed renderer versions,
exact page boxes, CFF resource shapes, admitted open-font names, and the limits of the capture.
The builder's cross mode is a low-level candidate-generation relation. Publication admission comes
only from the outer guide gate's selected, digest-pinned profile and its independent artifact checks.

The 28-page foundation guide adds six companion packages to its nine-family foundation map.
Its v5 strict profile retains 75 HTTPS targets, 285 navigation records, 80 named destinations,
26 outline nodes, 147 link annotations and 1,273 structure elements. It changes the measured
content digests for Sepehr Mahmoudian’s byline and footer. The v5 local Linux raw profile preserves
the exact-fixture or strict final-trailer-ID-only relation. Its
[capture record](../audit/evidence/mathematical-results-guide-pandoc-3.10.2-hosted-raw-profile-v5.json)
and [publication review](../audit/evidence/mathematical-results-guide-authorship-2026-09-23.md)
separate local translated-container execution from pending GitHub-hosted replay.
The exact route requires raw rebuilt-versus-committed equality and does not invoke hosted or
legacy cross-profile artifact checks. The v1–v4 fixtures, checkers and capture receipts remain
historical. The v4 Pandoc normalizer remains the current source projection.

The retained v3 Linux capture contains one 748,561-byte, 24-page candidate at SHA-256
`d202d8314d1c9adcb7195414f239eb2e99db6c7c693df147e7ac960ffaf90a24`.
Two outer builder invocations in one translated local Linux container emitted those same bytes.
This evidence concerns that historical source and producer. It does not admit the current guide.

The retained `check-mathematical-results-guide-pdf-hosted-raw-profile-v3.py` accepts that exact
fixture or a same-length candidate differing solely in the separately pinned strict duplicated
final-trailer `/ID` payloads. Both captured byte strings must also pass the unchanged historical v3
structure checker with its canonical manifest digests, and their complete typed reports must
agree. The profile admits no other metadata, font, object-order, compression, numeric, text,
navigation or structure normalization. Canonical and retained Linux PDFs have different raw
metadata and byte lengths, while their default/layout text, font tables and all 24 corresponding
page images at 120 dpi agree in both color and grayscale. That one renderer/resolution comparison
is a bounded observation, not a general rendering or accessibility claim.

The retained v3 self-test declares 70 cases: two controls plus 13 raw, six identifier, 10 input,
16 output, six dependency, 14 source and three stability hostiles. Its source audit rejects a
floating-point fixture-length literal, and its canonical target, navigation and structure
expectations are fixed independently of the candidate comparator. Every subprocess case runs
under normal and optimized isolated Python; the complete suite is also required in both modes
for direct API controls. The historical focused commands are:

```text
HOSTED_GUIDE_V3_FIXTURE="$PWD/audit/evidence/mathematical-results-guide-pandoc-3.10.2-ubuntu-24.04-texlive-2023-hosted-raw-v3.pdf"
python3 -I -B scripts/check-mathematical-results-guide-pdf-hosted-raw-profile-v3-self-test.py "$HOSTED_GUIDE_V3_FIXTURE"
python3 -O -I -B scripts/check-mathematical-results-guide-pdf-hosted-raw-profile-v3-self-test.py "$HOSTED_GUIDE_V3_FIXTURE"
```

Current producer-profile routing is checked separately:

```text
python3 -I -B scripts/check-mathematical-results-guide-pdf-mode-wiring-self-test.py
python3 -O -I -B scripts/check-mathematical-results-guide-pdf-mode-wiring-self-test.py
```

The [v3 capture receipt](../audit/evidence/mathematical-results-guide-pandoc-3.10.2-hosted-raw-profile-v3.json)
records the source closure, observed producers, two completed builders and two earlier preparation
failures that executed no builders. It preserves the retained image's font-supply deviation and
explicitly records hosted replay as pending. The
[closed receipt schema](../audit/schemas/mathematical-results-guide-hosted-raw-profile-receipt-v3.schema.json)
describes this exact observation; the wrapper binds the complete receipt bytes by SHA-256. The
schema is documentation of that frozen record, not a separately executed admission checker.
Later test and hosted results belong in separate evidence records and do not rewrite this capture.

The historical `check-mathematical-results-guide-pdf-hosted-raw-profile.py` still binds the exact
581,296-byte, 16-page hosted
fixture at SHA-256 `408705cbcc2caf2a0d04a766f10a8bbec3cddfe1eca2fa302984181ed54241bd`.
A v1 candidate must equal that fixture or have the same length and differ only in the strict two
duplicated final-trailer `/ID` payloads. The checker then validates both captured byte strings with
the frozen v1 structure checker, requires their complete typed reports to agree, and publishes
fresh target and navigation reports. This direct replay does not participate in the current
wrapper.

The historical hosted self-test has 69 cases: two controls plus 13 raw, six identifier, 10 input, 16 output,
six dependency, 13 source, and three stability hostiles. The focused historical replay commands are:

```text
HOSTED_GUIDE_FIXTURE="$PWD/audit/evidence/mathematical-results-guide-pandoc-3.10.2-ubuntu-24.04-texlive-2023-hosted-raw.pdf"
python3 -I -B scripts/check-mathematical-results-guide-pdf-hosted-raw-profile-self-test.py "$HOSTED_GUIDE_FIXTURE"
python3 -O -I -B scripts/check-mathematical-results-guide-pdf-hosted-raw-profile-self-test.py "$HOSTED_GUIDE_FIXTURE"
```

The matching receipt records two independently downloaded byte-identical hosted artifacts, of which
one PDF is retained. The artifact ZIP bytes and complete runner filesystem are not retained, and the
hash-pinned pypdf wheel remains an outer trust boundary. This is one source-specific PDF-engineering
profile, not general Pandoc, TeX Live, renderer, operating-system, future-run, authenticity, PDF/UA,
mathematical, estimator, statistical, scientific-novelty, or application evidence.

The original `check-mathematical-results-guide-pdf-hosted-raw-profile-v2.py` and its receipts
remain historical. The explicit `check-mathematical-results-guide-pdf-hosted-raw-profile-v2-replay.py`
adapter selects the recovered, byte-identical `check-mathematical-results-guide-pdf-structure-hosted-v2.py`
dependency. It preserves the exact 23-page fixture and all original comparison predicates; it is a
new replay implementation, not an unchanged historical command. Both fixture and candidate must
pass the complete 56-target, 217-navigation-record and 2,248-structure-record historical profile.
The raw candidate must equal the fixture or differ only in the duplicated final-trailer `/ID`
payloads accepted by the separately digest-pinned strict ID checker. The retained 744,745-byte v2
fixture has SHA-256 `b879555d87f696be870483326e2e3158c1f95330d51291d80017c016830907b6` and is a
CI-matched Ubuntu 24.04/x86 candidate produced under translated local container execution, not a
hosted capture. Historical replay does not establish current v5 hosted admission.
The replay self-test retains the same 69-case mutation inventory against that exact fixture and
recovered structure dependency. Run it with an absolute fixture path:

```text
HOSTED_GUIDE_V2_FIXTURE="$PWD/audit/evidence/mathematical-results-guide-pandoc-3.10.2-ubuntu-24.04-texlive-2023-hosted-raw-v2.pdf"
python3 -I -B scripts/check-mathematical-results-guide-pdf-hosted-raw-profile-v2-replay-self-test.py "$HOSTED_GUIDE_V2_FIXTURE"
python3 -O -I -B scripts/check-mathematical-results-guide-pdf-hosted-raw-profile-v2-replay-self-test.py "$HOSTED_GUIDE_V2_FIXTURE"
```

Original checker files and earlier execution records remain unchanged. This historical profile
does not transfer any mathematical, estimator, statistical, scientific-novelty, application,
authenticity, PDF/UA, or general toolchain claim.

The separate legacy Pandoc 3.1.3/TeX Live 2023 replay corrected an earlier unretained observation.
The earlier operator record said that the old build passed the unchanged raw structure digest. The
retained replay did not reproduce that subclaim. Its 581,294-byte PDF has SHA-256
`08b0ae8b8c7094cd2a5165563a4e3bd00b22e1d6fdeb658393268cd06525e443`.
It has 1,699 tagged-structure records. Exactly 32 records differ from the canonical PDF: one decoded
page-content hash and one page-resource hash on each of 16 pages. The other 1,667 records, the target
set, and every navigation field outside the embedded raw structure digest are exact. The canonical
structure digest is `e9adba3097ffc38de2f7723e448d2bb54265ee201e010c0857e1a7a40db9d99b`.
The retained old digest is `f7c9ccce59a51f035a474632c8ab2ef21aa7beea76d809bfe5d542ddb21e7dd3`.

`check-mathematical-results-guide-pdf-font-alpha-equivalence.py` adjudicates only that retained
source profile. It first binds the exact raw canonical PDF and retained fixture by size and SHA-256.
An exceptional fresh legacy candidate must equal the retained fixture byte-for-byte or differ only
in the strict duplicated final-trailer `/ID` payload relation. The comparator applies the existing
digest-pinned trailer-ID parser to its captured input bytes. It does not reread candidate paths to
make that decision. It then resolves each page-local `/Font` key to the complete typed resource closure,
including the embedded font program, descriptor, encoding, BaseFont, and ToUnicode data. Full
payload bytes decide equality. Hashes only bind and report the frozen profile. An independent
content lexer skips comments and strings, rejects inline images, and identifies only real `Tf`
font-name operands. The pypdf operation sequence must name the same spans. After the checker
replaces only the proved candidate font names, every decoded page-content byte and the complete
resource root must equal the canonical value. The accepted profile has 16,362 parsed operations,
1,373 `Tf` uses, 122 page-font bindings, and 13 global font identities. Every old identifier maps
to the canonical identifier at offset `+8`; the exact mapping manifest has SHA-256
`364091c0d0e4a023f1335b58c833383569d0b1968bbec26bd77fa26c4a116488`.

`check-mathematical-results-guide-pdf-font-alpha-equivalence-self-test.py` runs in normal and
optimized Python. Each mode accepts 11 controls and rejects 36 semantic, nine source-profile, 10
raw-boundary, 10 structure, 28 custody, and 10 dependency hostiles. It also enforces 20 static
guards, for 134 checks per mode. The controls include the retained pair, a strict trailer-ID-only
variant, and a distinct byte-exact canonical copy. Small generated PDFs exercise the typed
comparison core below the frozen outer profile. The CLI cases reject raw drift in the canonical,
fixture, and candidate files, including trailing whitespace and comments. The suite also tests
parser opacity, full font-closure equality, global bijection, content substitution, exact profile
counts, input and output custody, dependency drift, and failure without output. This is finite
mutation evidence for the declared source profile. It is not a proof that the parser or comparison
algorithm has no defect.

A pre-seal adversarial check found why the raw boundary is necessary. The superseded typed-only
CLI accepted the retained fixture plus one line-feed byte and also accepted a trailing unreachable
PDF comment. The receipt records the exact suffix bytes, resulting sizes and SHA-256 values, and
the observed exit-zero dispositions. It assigns them zero credit. The predecessor checker source
and complete execution logs were not retained, so that old acceptance cannot be independently
replayed from the receipt alone. The corrected suite reconstructs the suffix cases and requires
current CLI rejection before typed comparison.

The relation is not generic PDF normalization. Apart from the exact final-trailer `/ID` relation
against the retained fixture, it does not admit raw whitespace, content, operator, font, non-font
resource, structure, navigation, target, or unreachable-byte drift. It does not establish raw PDF
identity, writer or renderer equivalence, visual identity, PDF/UA, accessibility, authenticity,
toolchain causation, or mathematical correctness. Resource comparison uses pypdf's strict typed
object representation, not raw serialized PDF-real spelling. Exact mode retains raw file identity.
A distinct byte-exact canonical copy follows an identity route and does not use the exception.
Reversing the retained pair fails because the old
PDF cannot serve as the strict reference. The retained fixture is a later replay artifact. It is
not claimed to be either of the earlier unretained random-trailer-ID outputs. The guide-only
relation is not imported by the SxPID3 paper gate and transfers no PID theorem or validation credit.

`check-mathematical-results-guide-pdf-mode-wiring-self-test.py` executes the extracted producer
capture, selection, and dispatch blocks and binds their exact source anchors. It admits exact and
cross mode at the public arity guard, then checks that only the captured producer tuple selects
its declared package. The current Ubuntu route selects the bound v5 raw profile. The legacy tuple
remains unsupported because its format-byte binding is absent. Exact mode invokes no cross-profile
artifact relation. The hosted route remains separate from the historical legacy alpha package;
legacy dispatch remains separate from hosted checker, receipt, and fixture state. The suite also exercises fail-closed
producer and per-run tuple custody. The suite reports its current control and
hostile inventories at runtime; this guide deliberately does not freeze those evolving counts. This
is a mode-wiring test, not a renderer replay or a typed-PDF semantic test. Its selected-source scan
rejects unapproved literal opposite-profile paths and names outside AST-confined negative controls;
it is not a data-flow or noninterference proof. The stronger operational-separation statement is a
reviewed fact about the exact digest-pinned source set and its closed manifests, not a theorem of the
literal scanner.

`regenerate-mathematical-results-guide-open-font-figures.py` accepts only the five recorded Source
Sans Pro 3.006 and Latin Modern Sans 2.004 program hashes at their declared TeX roots. It copies
those bytes into a generated Fontconfig-only directory, rejects SVG fallback families and weight
drift, performs two independently cached renders of seven publication figures, and publishes
candidates only to a new directory outside the repository when each pair is byte-identical. The
guide and SxPID3 paper remain separate scientific documents; sharing this rendering tool and the
crosswalk asset transfers no theorem or estimator claim between them. It cannot overwrite
canonical PDFs. The seven-asset regeneration registry is publication-wide. Document builders use
bounded consumed-asset manifests instead of importing unrelated prerequisites: the guide/SxPID3
manifest contains five pairs and the numerical-assurance manifest contains two. The guide builder
stages the Sx-only source-cylinder pair so it can replay its five-asset contract, but does not embed
that pair. Sharing the renderer registry transfers no scientific claim between the documents.
The companion JSON records the installed-program provenance, exact local license/manifest
evidence,
and raw-font-not-tracked boundary; [`THIRD_PARTY_NOTICES.md`](../THIRD_PARTY_NOTICES.md) records the
notices for the embedded subsets. The repository retains byte-exact copies of the observed Source
Sans OFL file, GUST Font License, and Latin Modern v2.004 manifest. Their paths, sizes, and hashes
are checked before rendering and again before candidate publication. The generated receipt binds
their distinct roles. These retained bytes do not authenticate the installed package or upstream
history and do not make a legal determination. The Source Sans release commit is a provenance
locator, not local-byte or download authentication. No upstream byte identity is asserted for the
installed Latin Modern programs.
Same-host equality does not establish cross-host or cross-version closure, renderer supply-chain
authenticity, visual or semantic equivalence, accessibility, or legal compliance in every
distribution scenario. The current inclusion route also has no Figure roles or Alt entries. The
guide is tagged, but neither the derivatives nor their inclusion prove PDF/UA or accessible
figures. Those semantics need a separate assistive-technology-reviewed canonical change.
Its technical prose applies selected [ASD-STE100 Issue 9](https://www.asd-ste100.org/assets/files/ASD-STE100_ISSUE9.pdf)
controlled-language principles: direct sentences, explicit subjects, stable terms, and bounded
sentence and paragraph length. `check-mathematical-results-guide-prose.py` enforces the
machine-checkable subset. It checks at most 25 proxy words per descriptive or list-item sentence,
at most six sentences per descriptive paragraph, and no visible semicolon. A source-specific
Markdown census prevents silent parser-scope shrinkage. The 33-case
`check-mathematical-results-guide-prose-self-test.py` covers limits, punctuation, structural
evasion, lazy-list and heading-block attacks, input symlinks, inline masking, malformed input, and
safe exclusions under normal and optimized Python.
These checks do not automate active voice, explicit subjects, stable vocabulary, technical truth,
or mathematical correctness. They are an editorial subset, not ASD-STE100 conformance,
compliance, or certification.
The builder rejects the stale diagnostic wrapper discovered during this audit. A bounded
`pandoc --version` preflight must report the expected command-line fields. Raw TeX from the selected
executable must contain all three compatibility inputs, four source sentinels, and one nonempty
`PidTeal` table-of-contents link color. The wrapper-recorded pair receives zero credit because that
wrapper copied existing raw TeX. An earlier unretained Pandoc 3.1.3 attempt also receives zero
credit. It stopped before PDF generation because the table-of-contents color was empty. The
explicit `toccolor:PidTeal` input and the raw-TeX check close that source-wiring defect.

`normalize-mathematical-results-guide-pandoc-tex-v4.py` accepts only the canonical Pandoc
3.10.2 projection. It preserves all input bytes and binds 30 heading IDs, classes and order,
five complete tables, and one crosswalk page-frame prefix and suffix. Its retained raw-TeX
fixture is content-bound. The v4 self-test exercises 172 projection and custody controls
in each Python mode, including additional headings, duplicated page frames and owned-output cleanup.
The historical normalizer and its compatibility tests remain unchanged.

`check-mathematical-results-guide-diagnostics.py` compares complete warning blocks and source
anchors with a digest-pinned manifest of the exact generated TeX. Known tagpdf, microtype and
footnotehyper diagnostics remain visible. Matching this bounded policy does not mean warning-free
output or PDF/UA conformance. Its self-test binds the retained raw TeX and canonical manifest;
Linux producer diagnostics have their own profile and receipt.

The historical `normalize-mathematical-results-guide-pandoc-tex.py` is a source-specific compatibility transform.
It accepts only the audited Pandoc 3.1.3 or 3.10.2 compatibility projection. Pandoc 3.10.2 input
must remain byte-identical. For Pandoc 3.1.3, the transform removes 17 redundant heading wrappers,
inserts four captionless-table wrappers and one `none` counter, and replaces one table preamble,
one image preamble, and one crosswalk-image projection. It checks exact order, adjacency, heading
labels, document bounds, source and output custody, and deterministic delta counts. It does not
validate unrelated TeX or mathematical content. It receives semantic credit only inside the full
PDF gate. The restored TeX `alt` option does not create a PDF `/Alt` entry or prove PDF/UA.

The normalizer retains the byte-identical Pandoc-template BSD notice from tags 3.1.3 and 3.10.2.
The provenance ledger cites Pandoc heading change `70329ed…`, the initial longtable change
`e13aa5c…`, and the exact `none`-counter completion `d835461…`. The 85-vector self-test runs four
accepted and 214 rejected subprocesses in each Python mode. It covers mixed projections, wrong or
reordered headings, table and image drift, version mismatch, encoding, symbolic ancestry, hard
links, FIFOs, output aliases, and exclusive publication. These finite cases do not prove a general
TeX parser or resistance to every hostile same-user race.

The version-shape check alone is not binary authentication. A program can imitate those strings.
The legacy cross route therefore also requires the exact singly linked `/usr/bin/pandoc` 3.1.3
binary with SHA-256 `3dd273647f0265cb439f22976d5366a54b071a3783f6fec50838b47fb53d701b`.
This endpoint observation does not atomically bind the hash to the executable bytes that the
operating system ran. The closed receipt preserves that causation boundary.
Exact mode accepts only Pandoc 3.10.2 and remains byte-strict without live cross-profile inputs. The
hosted workflow separately installs and digest-binds its Pandoc 3.10.2 executable. The proposed
formal-PDF direct-toolchain route described below retains the pinned Pandoc selection check and
selects direct `lake` and `lean` from the explicitly provisioned installation for the aggregate.
Its Linux runtime and hosted results remain pending. The hosted guide dispatcher separately
performs the bounded per-run `kpsewhich` and format captures
described above; those observations do not authenticate `kpsewhich` across runs.

`check-mathematical-results-guide-builder-self-test.sh` uses an isolated fixture and a fake font
probe. Its 82 cases reject source aliases, symbolic outputs, non-PDF names, nonregular outputs,
removal, duplication, or digest drift of all three compatibility Works, wrong OpenAction targets,
normalizer or Pandoc-license drift, asset-manifest/checker drift, trailer-ID-checker drift,
final-font-checker drift, changed SVG or PDF inputs, and drift in each retained font-license or
manifest file. Mode cases reject a missing explicit cross output, cross publication to the
canonical path, a legacy writer in either mode, and unknown modes.
One hostile checker changes an SVG during validation and must fail the post-validation manifest
comparison. A fake copy command
substitutes a different tracked derivative only in the staged tree and must fail before rendering.
An ordinary safe output reaches the fake probe without publishing bytes. Every case rechecks the
fixture source hashes. The builder captures the ordered source hashes before validation, validates
the exact staged copies, rechecks staged bytes after rendering, and rechecks live inputs before and
after publication. Completed fake-render controls admit exact raw equality, cross-mode raw equality,
and the strict trailer-ID relation. Hostiles reject exact-mode relaxation, drift outside the ID
payloads, comparison status 2, symbolic or aliased outputs, a third-path hard link, oversized
outputs, a proprietary final font, a missing canonical-figure face, and staged tools that change
themselves during TeX normalization, ID input validation, ID projection, or final-font validation.
The v4 cases additionally bind all three diagnostic-policy source pins, require stable aux/toc
state through four passes, reject absent or symbolic pass snapshots, and reject unexpected or
missing warnings, an unknown producer, rendered-TeX drift, and staged diagnostic-checker drift.
These cases bind mode wiring and custody behavior; they do not authenticate the renderer or prove
that rendering caused the bytes.
`check-mathematical-results-guide-tagpdf-compat-self-test.sh` compiles the installed native-absent
path directly. When the installed tagpdf is newer, it first removes the complete native tagpdf
last-page chunk and function, restores only the v0.98w-era MarkInfo and StructTreeRoot work, and
forces the exact 2024-02-22 v0.98w declaration. Its object-graph control requires a direct action
dictionary, `/S /GoTo`, page-one `/D`, and `/SD` to the Document object at
`StructTreeRoot/K[0]`. The builder hostile suite separately rejects a cutoff mutation that would
exclude v0.98w, and the TeX control requires an exact 2024-02-23 package declaration with the
native function removed to fail closed.
The self-test removes trailing separators from the ambient `TMPDIR` before it creates its isolated
root. This keeps the path canonical on macOS, where `TMPDIR` normally ends in `/`, and avoids a TeX
Live 2024 path-resolution spin on an interior `//`. The normalization does not turn a timeout into
success: the newer-native-absent fixture must still terminate with the exact fatal diagnostic and
must not publish a PDF.
`check-mathematical-results-guide-uri-contents-compat-self-test.sh` covers the separate hgeneric
URI-link problem. The renamed LPPL-1.3c-or-later Work adapts only the URI part of
latex3/pdfresources commit `6fbdf1ae266c5d59704374045a7abe90e59be4a3`. On the reviewed v0.96d
fallback, it inserts the upstream target conversion inside `hyper@linkurl`'s existing group. The
shared annotation dictionary must have the same bytes before and after the link call. A reviewed
native route allocates no fallback state and preserves the PDF bytes outside pdfTeX's sole typed,
duplicated automatic trailer-ID payload; the self-test also compares every relevant action value.
Ambiguous v0.96y sources dated 2026-01-23 fail closed because the upstream
2026 policy change retained that declaration while changing target-valued `/Contents` to a no-op by
default outside PDF/UA-1. This guide preserves its target-valued contract adapted from upstream's
2024 behavior; it does not claim that this announcement policy is universally best or that the
guide conforms to PDF/UA.
`check-mathematical-results-guide-filespec-compat-self-test.sh` independently retains the historical
GoToR file-specification route. Its LPPL Work adapts latex3/pdfresources commit
`f1a1b29c4e355ee0786f67ca364c123ff6aa622e`. The reviewed v0.96d fallback writes portable `/F` as
ASCII while preserving `/UF` as UTF-16BE, the decoded relative target, and `/D`. A reviewed native
route installs no fallback writer and preserves bytes outside the same strictly parsed trailer-ID
payload; mixed, ancient, unreviewed newer, duplicate, or incomplete API states fail closed. The
current 28-page guide emits no GoToR action: repository navigation is an HTTPS URI so it works
without a matching checkout layout. This compatibility test preserves bounded historical replay
coverage; it is not evidence that the current PDF contains or needs a file-specification action.
The hosted workflow requires the old hgeneric and pdfmanagement sources after installation. It
requires their exact distribution paths, v0.96d declarations, native-feature absence, and SHA-256
values. It repeats the checks immediately before the formal gate. These hosted-source requirements
complement the TeX feature, version, and body probes; they do not replace them.
`check-mathematical-results-guide-figure-assets.py` validates the exact guide/SxPID3 manifest schema, five
source/derivative digest pairs, the open-font regeneration and notice bindings, PDF 1.7 headers,
byte bounds, one-page MediaBoxes, static catalogs, and the absence of annotations and active
content. Every font must have an embedded CFF program and a Unicode map. The exact source-specific
BaseFont roster admits only Source Sans Pro or Latin Modern Sans and rejects Type3, TrueType,
generic, proprietary, and fallback families. The raw 1 MiB derivative cap runs before derivative
hashing or PDF parsing; it is not a hostile-input resource sandbox or decoded-stream-size bound.
The 45-mutation suite attacks schemas, source and derivative bytes, notices, all three retained
license/manifest artifacts, their manifest binding, provenance, size,
Unicode maps, CFF programs and subtypes, font names, geometry, nested active content, and every
claim boundary. PDF digest equality and name/resource inspection do not prove that a specific full
input font program produced the subset; exact regeneration supplies the separate bounded route.
The open-font regenerator self-test runs two accepted controls and rejects 14 hostile cases in both
normal and optimized Python. Its accepted path performs the real isolated-font render; its hostiles
cover output custody, source-font hashes and paths, retained license-evidence hash/path custody,
font inventory/selection drift, ambient Fontconfig/CoreText state, nondeterministic rendering, and
accidental Pandoc use.
`check-mathematical-results-guide-font-roster.py` validates the final guide's complete Poppler
`pdffonts` report. It strips only canonical six-letter subset prefixes. It permits Latin Modern
body faces plus the declared Source Sans Pro and Latin Modern Sans figure faces. Every row must use
one of two exact CFF shapes: `Type 1C` with `WinAnsi`, or `CID Type 0C` with `Identity-H`. Every row
must also be embedded, subsetted, and Unicode-mapped. The report must contain Source Sans Pro
Regular, Semibold, and Bold plus Latin Modern Sans Regular and Bold. This rejects stale Type3,
TrueType, generic, proprietary, or platform-fallback figure payloads even when all fonts are
embedded. The checker emits a sorted, subset-prefix-free roster. The guide wrapper requires normal
and optimized Python to agree for each PDF, then requires the rebuilt and committed rosters to be
equal in both modes. Its self-test accepts two controls and rejects 26 malformed, missing-face,
kind/encoding, custody, and optimization-sensitive hostile cases. This gate validates one
`pdffonts` observation. It does not authenticate Poppler, a source font, or a renderer.
`check-mathematical-results-guide-pdf-id-variance.py` implements the source-specific repeated-build
exception. Its input route holds no-follow file descriptors and requires two distinct, singly
linked regular files of 1 through 16 MiB. It checks each path and descriptor before, during, and
after the sequential bounded pair read. This is not an atomic simultaneous snapshot or resistance
to a hostile same-user process.

The projection requires exactly one strict hex-array `/ID` occurrence owned by each file's final
direct `/Type /XRef` stream. Raw tokens and the typed parser must agree on two equal 16-byte entries.
The decoded IDs must differ between builds. Every byte outside the four captured hex-payload spans
must be equal, and the checker never rewrites either PDF. The 4-control and 28-hostile self-test
covers exact input custody, both argument orders, independent differing IDs, aliases, third-path
links, empty and oversized inputs, malformed or nonduplicated IDs, drift outside the payloads,
wrong `startxref` ownership, a non-XRef final stream, a strict ID moved outside its final-trailer
owner, case-only pseudo-variance, and fail-closed CLI forms in normal and optimized Python.

This narrow repeated-build relation is available only for the two rebuilt outputs in one explicit
cross-toolchain-mode invocation.
Cross mode requires an explicit noncanonical destination. The projection is never used for the
rebuilt-versus-committed comparison. It does not prove raw byte identity, equal SHA-256 values,
stable document identity, authenticity, general PDF equivalence or normalization, PDF/UA, renderer
causation, toolchain integrity, or that `SOURCE_DATE_EPOCH` controls every LuaHBTeX input. The guide
has 814 separate structure-element `/ID` names. Those bytes remain governed by the unchanged
structure/ID-tree policy and are not trailer-ID projection targets.

The receipt-recorded, locally observed diagnostic pair consists of two 597,430-byte files with 52
differing offsets. Every
difference is inside the two duplicated 16-byte trailer-ID values in each file; replacing only the
four payload spans makes the remaining bytes identical. The raw PDFs are not tracked. The closed
receipt records their hashes, spans, and arithmetic. An optional checker invocation can remeasure
the pair only while those untracked local files still exist. The recorded capture resolved
`pandoc` to a 319-byte diagnostic wrapper that copied
pre-existing raw TeX. The raw-TeX origin, source revision, exact capture command, container image,
and chronology are not authenticated. Consequently, this is measurement identity for one finite
pair, not a real Pandoc 3.1.3 build, a portability result, or execution credit. The
[LuaTeX Reference Manual, stable version 1.24, 12 December 2025, PDF pages 52--53
(printed pp. 48--49)](https://mirrors.ctan.org/systems/doc/luatex/luatex.pdf) permits an explicit trailer ID but
says LuaTeX does not validate the supplied array. That manual documents an available mechanism; it
does not establish the cause of this observation. A deterministic source-derived ID would change
document-identity policy and remains a separate review and reseal.
`check-mathematical-results-guide-trailer-id-observation.py` validates the closed receipt and its
internal arithmetic without needing the raw PDFs. Supplying the two optional untracked raw-PDF
paths adds exact remeasurement while those files exist. Its self-test accepts three controls and
rejects 56 hostile
mutations in normal and optimized Python, including attempts to relabel the diagnostic wrapper as
genuine Pandoc or to grant portability or execution credit.

The separate
`mathematical-results-guide-pandoc-3.1.3-portability-v1.json` receipt preserves the earlier
operator-observed selected-writer run and adjudicates it against one later retained replay.
Before the historical run, the selected `/usr/bin/pandoc` path matched
the recorded 3.1.3 executable hash. This endpoint check is not an atomic binding to the bytes that the operating
system ran. The run used an x86_64 Ubuntu 24.04 userspace translated by Rosetta on an arm64 macOS
host. This is translated execution, not native x86_64-hardware evidence. Before normalization, the historical observation had
56 valid and unique destination names. It included 17 redundant heading aliases and `table.1`
through `table.4`. The tree was valid PDF syntax, but it failed this guide's unchanged canonical
profile. It was not empty, malformed, or evidence of a security exploit.

After the exact source transform, two 581,296-byte old-toolchain builds differed only in their
strict duplicated trailer IDs. The final artifact had 39 unique destinations, no heading aliases,
and `none.1` through `none.4`. It passed the unchanged 43-target, 167-navigation-record, structure,
text, geometry, font, and active-content policies. All 16 pages were also byte-identical when both
PDFs were rasterized by Poppler 24.02.0 at 72 dpi. That raster comparison covers one renderer and
resolution only. The receipt also retains a QEMU SIGSEGV attempt as zero-credit negative evidence.
The historical raw TeX, normalized TeX, and observed PDFs are not tracked because they are
noncanonical execution outputs and the PDF trailer IDs vary. Their hashes, sizes, commands, delta
counts, and claim boundaries remain in the receipt. The separate later replay PDF is tracked at
`audit/evidence/mathematical-results-guide-pandoc-3.1.3-texlive-2023-font-alpha.pdf`. It is not
claimed to be either historical output. It failed the unchanged raw structure digest, so it does
not inherit the historical raw-digest pass statement. It instead supports only the narrow typed
font-resource result described above.

`check-mathematical-results-guide-pandoc-portability-receipt.py` binds the complete receipt bytes,
16 receipt-era repository-input values, the old executable identity, the normalization counts, the
negative name-tree census, the historical policy digests, the translated-execution boundary, the
retained replay, and 19 explicit nonclaims. Fourteen inputs are checked against live legacy replay
bytes. The wrapper and mode-wiring values are two frozen historical W/M routing snapshots and are
deliberately not reread from their current paths, which avoids a circular hash edge. The legacy
checker has no hosted-profile dependency. In each internal interpreter mode its self-test accepts
two controls and rejects 100 semantic plus 11 custody mutations; it separately enforces six profile-
separation guards and four static source-custody cases. The receipt keeps the historical 26-mutation
gate record separate from this current suite. It also records three disjoint
post-observation phases: lint-only corrections, shared four-figure asset custody, and the retained
replay adjudication. The earlier run remains bound to its before-digests and transfers no execution
credit to later sources. The tracked replay supplies reproducible custody only for its exact PDF
and the source-profiled typed comparison. It does not independently re-execute or retain custody of
the historical run. The receipt does not establish general Pandoc equivalence, native x86_64 execution,
arbitrary-document portability, raw cross-toolchain identity, PDF/UA, supply-chain authenticity,
or mathematical correctness. Its container record keeps the OCI image-index, linux/amd64 manifest,
and config digests as distinct locators; raw registry responses and rootfs/download custody are not
retained.

`check-publication-links.py` audits the exact stage-0 Git snapshot for every indexed Markdown file,
every indexed PDF below `output/pdf`, and the declared root blueprint PDF. It requires each audited
worktree file to be a stable, byte-identical regular file and rejects unmerged, intent-to-add,
assume-unchanged, skip-worktree, or nonregular index states. The Markdown route uses the
digest-pinned Pandoc 3.10.2 GFM parser;
local targets, rendered heading anchors, and canonical `sepahead/pid-rs` `blob/main`, `tree/main`,
and raw-main URLs resolve against that same staged inventory with exact case. In PDFs, strict
pypdf 6.21.4 parsing validates the raw, ordered, unique destination name tree before it admits a
name; explicit page destinations, structure destinations reachable below `StructTreeRoot /K`, URI
actions, and acyclic `/Next` action graphs are typed. Relative/local PDF URIs, GoToR, active
JavaScript and embedded-file name trees, malformed destination parameters, ambiguous Link/outline
owners, same-main route aliases, unusable image/resource targets, and hidden URI bases are rejected.
For HTML `srcset` use a plain path, optionally followed by a positive integer width
or a density of at least one with a positive integer part. Separate entries with
a comma and a space. Encode literal commas in paths. Every listed target is checked.
This deliberately narrow syntax omits data URLs and some browser conventions.
Four controls and 116 hostile mutations exercise the gate in normal and optimized Python. The
root-PDF cases reject both omission from the index and relative/local URI actions; its generated
repository navigation must use canonical GitHub `blob/main` URLs while the Markdown source keeps
portable repository-relative links.

The shared PDF checks use the pypdf 7.4.2 wheel from the [requirements](../audit/formal/requirements-pdf.txt).
The [December comparison](../audit/evidence/pdf-reader-2026-12-22/README.md) covers the 173 PDFs in the earlier checkout.
The four native producers of seven PDFs also use 7.4.2. They check their own source inventories.
The earlier records describe the earlier releases. [November dependency record](../audit/evidence/pdf-validation-dependency-2026-11-26.md) · [September custody record](../audit/evidence/pdf-parser-dependency-update-2026-09-12.md)
The result proves deterministic repository-path resolution for the staged snapshot. It does not
probe time-varying external reachability, and a `main` URL remains mutable navigation rather than
commit- or digest-bound provenance. The current TeX producer puts an exact `/Limits` pair on each
root destination name tree. The checker verifies that pair against the subtree extrema for current
artifact compatibility; ISO 32000-1 Table 36 reserves `/Limits` for non-root nodes, so this bounded
admission is not a full ISO-conformance claim and is recorded in `KNOWN_LIMITATIONS.md`.

`check-mathematical-results-guide-pdf.sh` rebuilds the guide, checks required page pairings,
resolves every internal destination, binds the external HTTPS target set and complete navigation
manifest, rejects visible raw TeX and replacement characters, validates the complete normalized
font roster, renders every page, and requires raw repeated-build and rebuilt-versus-committed bytes
in default `--exact` mode. The selected hosted cross route uses the finite current v5 raw profile
and its normal/optimized source controls. Its retained candidate was captured locally; actual
hosted replay remains a separate obligation. The retained v1, v2, v3, v4 and legacy packages remain
historical only. The current graph-aware
`check-mathematical-results-guide-pdf-structure-v5.py` profile binds the 28-page guide. It requires
75 external HTTPS targets, 285 ordered navigation records, 80 named destinations, 26 outline
entries, and 147 link annotations: 121 URI and 26 internal GoTo links, with no GoToR. Its 1,273
structure elements contain 813 marked-content references and 136 object references; all 147 URI or
internal-GoTo annotations carry `StructParent`, with repeated links permitted to share one of the
136 declared structure owners. Its 164 ParentTree mappings, 2,792 semantic structure records, and
source-specific navigation and structure digests are exact profile obligations. These counts bind
this artifact version; they are not general PDF requirements.

The v5 policy allows only the declared raw catalog,
page/name/outline trees, typed destination and action-owner shapes, tagged structure/ID/parent
trees, balanced tagged-content scopes with exact tag/MCID correspondence, decoded page-content
streams, and typed page-resource dependency closures. It binds strict number classes plus
represented-binary64 values. The v5 structure self-test has 70 object-graph mutations, one raw-parser mutation, four exact
name-tree diagnostic controls, and four output-path controls. The diagnostic controls distinguish
a non-array, an empty array, an odd array, and an even but wrong canonical pair count. They improve
the failure explanation without accepting a second name-tree profile.
For the canonical guide, it requires all 121 URI annotations to carry a BOM-prefixed UTF-16BE
`/Contents` value equal to the URI target and all 26 internal GoTo annotations to retain ASCII
`ref`. All repository targets in the PDF projection are explicit
`https://github.com/sepahead/pid-rs/blob/main/…` navigation URLs; the Markdown source retains
repository-relative links for branch and fork portability. URI and internal-GoTo links have
structure ownership, and the current profile rejects GoToR. These
source-specific values are reproducibility and semantic-shape obligations, not a general
accessibility policy. The old ASCII `(url)` `/Contents` is a legal PDF text
string; it fails this guide because it neither equals the URI nor meets the guide's source-specific
UTF-16BE contract. The old UTF-16BE `/F` is not categorically malformed. The historical v1 guide
adopted the reviewed upstream portable ASCII `/F` plus Unicode `/UF` policy for its GoToR actions.
The current v5 guide has no GoToR action and therefore has no current `/F` or `/UF`
file-specification claim.
For tagpdf before upstream commit `2846db13f8c4cf2e63fdf4984c66b1f064570708`, the dedicated
LPPL-1.3c-or-later compatibility source supplies that upstream OpenAction update at
`shipout/lastpage`. Its per-file SPDX, copyright, modification, Current Maintainer, derived-Work,
and exact upstream provenance notice is paired with the repository's LPPL license copy. The change
is post-v0.98w release `056b8955e6c693e51cf8768346d188f816b63178` and is present by v0.98x
release `23e90dcf6bd2e39bebc2cc8cb12ba0c204ee55a6`. A feature
test selects the native implementation when it exists, so current tagpdf does not receive a second
hook. Both paths must emit the same `/S /GoTo`, `/D`, and structure-aware `/SD` action ownership;
the structure checker remains the semantic authority and is not widened for older toolchains.
It does not distinguish decimal PDF-number lexemes that round to the same binary64 value; exact
same-toolchain comparison separately binds every artifact byte.
`check-mathematical-results-guide-pdf-structure-v5-self-test.py` rejects 70 object-graph mutations
and one raw-parser mutation covering active content, aliases, type coercions, malformed numbers,
destination/outline drift, structure/MCID/CMap drift, raw-string encoding collisions, stream
masquerading, changed link geometry, and canonical-but-wrong URI/internal `/Contents` values under
normal and optimized Python. Historical v1 tests separately retain the `/F` and `/UF` mutation
controls for that artifact's GoToR actions. Four v5 CLI controls reject input/output aliases,
hard-link aliases, shared output paths, and symbolic outputs while checking that the input PDF
remains unchanged. The frozen v1 cross-toolchain profiles compare extracted text, geometry, target
sets, and the bounded semantic navigation/structure projection for their 16-page artifact only.
The current 28-page v5 profile has its own structure checker, raw profile and self-tests. The
retained v2 fixture and receipt govern historical replay only; the v5 local capture does not
supply hosted execution credit.
These checks
establish a source-specific, bounded publication-artifact comparison policy. They are not a generic
malware-free, viewer-safety, mathematical-truth, or PDF/UA claim. They do not elevate the guide
over governing scope-specific sources or transfer semantics between PID families or estimators.

`check-dependency-colored-sxpid-pdf.sh` applies the same deterministic, warning-free build contract
to `audit/formal/latex/dependency-colored-sxpid-concentration.tex` and its committed PDF. The paper
states the probability proof, formal boundary, numerical checks, and retained counterexamples. The
checker first runs the semantic-drift guard and requires the rendered artifact to expose the
color-map motivation, every DC label, Janson theorem/equation anchor, four concrete designs,
counterexamples, evidence boundary, and Rota citation. Exact reproduction and rendered sentinels
do not validate those scientific claims.

`check-support-change-tolerant-sxpid-pdf.sh` applies the same contract to the exact-real,
support-change-tolerant averaged categorical SxPID theorem. Its LaTeX source is
`audit/formal/latex/support-change-tolerant-averaged-sxpid-continuity.tex`; its rendered artifact
is `output/pdf/support-change-tolerant-averaged-sxpid-continuity.pdf`.

`check-formal-tool-adoption-pdf.sh` applies the same rendering and reproducibility contract to the
formal-tool adoption and implementation-status record. The record distinguishes the implemented
source-only Rug/MPFR reference lane from the remaining Kani, Verus, Rocq Interval, and Aeneas
pilots, and preserves pins, licenses, negative controls, trust boundaries, and permitted claim
language. It does not claim end-to-end verification of `pid-rs`.

`check-certified-sxpid2-assurance-pdf.sh` applies the same contract to the exact-count SxPID2
conditional-assurance paper. Its LaTeX source is
`audit/formal/latex/certified-sxpid2-executable-assurance.tex`; its rendered artifact is
`output/pdf/certified-sxpid2-executable-assurance.pdf`. The paper derives the exact count
expressions and conditional directed enclosure, records the executable evidence and retained
counterexamples, and states the Rust/native/statistical refinement boundary. Reproducible
rendering does not discharge that boundary.

`check-exact-log-product-sxpid2-pdf.sh` applies the same rendering contract to the bounded exact
rational-product zero/sign extension in
`audit/formal/latex/exact-log-product-sxpid2-assurance.tex` and
`output/pdf/exact-log-product-sxpid2-assurance.pdf`. The proof rewrites each admitted empirical
log-linear coordinate as a positive rational product after integer denominator clearing. It
supports exact zero/strict-sign decisions only where the separately reported product preflight
has status `compared`; it does not replace the dyadic magnitude enclosure, prove a statistical
sign, or extend the PID definition. The leaf gate compares every non-platform evidence field and
the portable Lean version/commit/build identity with the versioned 4.33 receipt; it deliberately
does not require a Linux CI runner to reproduce the Darwin platform token. The Darwin-specific
platform identity remains bound by the current project replay receipt. The unversioned Lean 4.32
receipt is immutable historical evidence, not a current-checker oracle.

`check-foundational-sxpid-audit-pdf.sh` applies the same rendering contract to the foundational
shared-exclusions audit in `audit/formal/latex/foundational-shared-exclusions-pid-audit.tex` and
`output/pdf/foundational-shared-exclusions-pid-audit.pdf`. That audit separates the published
local shared-exclusions functional from implementation and estimator claims, records exact
finite counterexample searches, and states the boundary of its descriptor-factorization Lean
proof. The gate checks the three rows of measured binary64 values in the XOR tuple-copy table. It checks the printed destinations for the reproducibility record on page 17 and the primary sources on page 18. Reproducible rendering does not turn those scoped results into an axiomatic uniqueness,
population-consistency, or downstream-validity theorem.

`check-ecosystem-compatibility-audit-pdf.sh` applies the same rendering contract to the downstream
compatibility audit in `audit/formal/latex/ecosystem-compatibility-audit.tex` and
`output/pdf/ecosystem-compatibility-audit.pdf`. Its machine-readable compatibility matrix remains
the authority for implemented capabilities; the paper records realistic assumption regimes,
abstention requirements, and retained negative findings. The build gate establishes artifact
coherence, not that a downstream sampling or authorization contract is true.

`check-certified-sxpid2-claim.py` is the fail-closed governance gate for that revision boundary.
It requires the historical revision-1 and revision-2 re-adjudication rules, the distinct
revision-3 claim, decision, bindings, obligations, evidence matrix, theorem boundary, and retained
negative controls, synchronized report-v2/verifier-v3/resource-v2 identifiers, the complete
catalog artifact inventory, and ordinary CI/`just`/formal-PDF wiring. Revision 3 changes only the
independent verifier's loaded-execution digest normalization/configuration binding and schema.
Two named cache/code controls compare isolated cold/warm cache states and reject a post-import
live-code replacement. A separate sweep mutates all 51 declared semantic/configuration globals.
A CPython-3.11-only source mutant additionally removes the normalization call and must fail
through the intended integrity guard; other Python versions report that version-conditioned lane
as not exercised. The mutation self-test structurally attacks schemas, exact path-to-digest table
bindings, supported/unsupported claim rows, source bindings, evidence counts and boundaries,
catalog provenance, and active gate registration; every registered mutation must fail. This establishes
repository coherence and named fault sensitivity, not theorem truth, Python or runtime
correctness, portable semantic hashing, independent custody, or application validity.

The corresponding executable qualification commands are:

```text
python3 audit/tools/certified-sxpid/scripts/check-exact-products.py
python3 audit/tools/certified-sxpid/scripts/check-exact-products-self-test.py
python3 audit/tools/certified-sxpid/scripts/check-nonsyntactic-zero-boundary.py
python3 audit/tools/certified-sxpid/scripts/challenge-exact-products.py
python3 -I -S -B scripts/check-lean-exact-log-product.py
python3 -O -I -S -B scripts/check-lean-exact-log-product.py
python3 -I -S -B scripts/check-lean-exact-log-product-self-test.py
python3 -O -I -S -B scripts/check-lean-exact-log-product-self-test.py
python3 -I -S -B scripts/check-certified-sxpid2-claim.py
python3 -O -I -S -B scripts/check-certified-sxpid2-claim.py
python3 -I -S -B scripts/check-certified-sxpid2-claim-self-test.py
python3 -O -I -S -B scripts/check-certified-sxpid2-claim-self-test.py
```

The first three exact-product checks qualify all 11,856 coordinates in the exhaustive binary
total-at-most-four corpus, kill the named product mutations, and retain the first nonempty
product-one boundary at binary total eight. The deterministic evolutionary challenge is a bounded
falsifier search; its failure to find a negative informative or misinformative atom is explicitly
not a universal nonnegativity theorem. Lean checks the generic log/product/sign algebra and the
retained five-factor product identity, but not the concrete SxPID event extractor, lattice,
executable refinement, sampling model, or downstream use. The independent exact-rational and Rust
routes supply the concrete witness binding.

The four exact-log commands form one bounded gate. The first two execute the byte-frozen
production checker in normal and optimized Python modes; their canonical JSON outputs must
agree. The second two execute an isolated hostile suite from stable, digest-bound checker bytes.
That suite kills nine theorem or premise mutations, rejects six raw-source or digest-policy cases,
accepts two deliberately digest-rebound declaration-scope probes, and records one deliberately
accepted same-process theorem-inventory limitation. Its raw-source policy remains intentionally
conservative: live proof escapes, a character-literal sequence that exposes an unqueried live
`axiom`, and proof-escape words that occur only in comments or strings all fail closed. Comment or
string rejection is a policy control, not evidence that Lean treats those words as live syntax.
Likewise, acceptance of an extra `lemma` or `private theorem` after a test-only digest rebind shows
the seven-name axiom audit's scope; the immutable production source digest prevents those files
from being accepted in the real gate. The hostile suite does not replace Lean's kernel, extend the
seven proved theorems, or close any concrete event-extraction, lattice, executable-refinement,
sampling, calibration, or application edge. The versioned failure memo and canonical evidence are
`claims/SX-CERTIFIED-AVERAGED-PID2-001/failures/lean-exact-log-checker-adjudication-v1.md` and
`audit/evidence/sxpid2-exact-log-product-hostile-4.33.0.json`.
Each hostile run requires its complete canonical record to equal the stable tracked evidence bytes;
the current claim gate separately pins that evidence, the hostile harness, and the failure memo.
The independently readable definitions, threat model, assumptions, 15 byte/process controls,
step-by-step 19-case table, seven-stage verification procedure, provenance, and proof/nonproof
boundary are in `audit/formal/EXACT_LOG_PRODUCT_SXPID2_ASSURANCE.md` and the rendered
`output/pdf/exact-log-product-sxpid2-assurance.pdf`; code is not used as a substitute for that
explanation.

The non-syntactic-boundary command verifies the current certificate and prints the full
receipt. Redirect standard output to a new file to keep it. The July receipt stays at its
original path. The current command rejects the July `--update-evidence` option.

The December comparison checks the patched Cargo.lock digest in the live certificate and
on disk. In a separate copy of the certificate it substitutes the July lockfile digest. The
result must give the complete July certificate projection. Each receipt must identify its
own checker. All cases, findings and other stable receipt fields must match. The printed
receipt retains the actual current identities.

The July comparison excluded the executable and full certificate digests from the outer
receipt. Its certificate projection excluded the runtime source manifest, Rust version,
build host and build target. Fifty-one controls checked these rules. Single-field changes
to 276 receipt values and 960 certificate values changed 274 and 956 projections,
respectively. The July replay used one host.

`check-mathematical-workflow-pdf.sh` rebuilds the self-contained mathematical problem-solving
workflow from `audit/formal/latex/mathematical-problem-solving-workflow.tex` and compares it with
`output/pdf/mathematical-problem-solving-workflow.pdf`. The workflow's Python PDF parser is pinned
as a hash-checked distribution archive in `audit/formal/requirements-pdf.txt`; CI selects Python
3.12 and installs that requirement with `--require-hashes --no-deps --no-cache-dir`. The archive
pin does not authenticate an arbitrary pre-existing local installation, Python executable, system
library, TeX distribution, or operating system.

The installed LaTeX Markdown module remains unchanged. For each isolated workflow build,
`prepare-mathematical-workflow-markdown-parser.py` selects one of two exact `markdown.lua` source
profiles and applies this exact 57-byte insertion to a private mode-0444 copy:

```lua
      if not toplevel then collectgarbage("collect") end
```

The line runs at each non-top-level parser callback entry, immediately before the existing
strip-indent branch and `lpeg.match(grammar(), str)`. The admitted profiles are TeX Live 2024
Markdown 3.4.2-0-ga45cf0ed (276,148-byte preimage and 276,205-byte postimage) and Ubuntu Noble
Markdown 2.23.0-0-g0b22f91 (188,652-byte preimage and 188,709-byte postimage).
`audit/formal/workflow-markdown-parser-profiles.json` binds their exact SHA-256 values and transform
receipts. The Ubuntu profile also binds retained package and extraction bytes; that custody is not
APT authentication or a compatibility result.

The 2,930-byte `audit/formal/latex/pid-rs-markdown-gc-loader.lua` installs the private postimage
under the logical module name `markdown` before the captured report source runs. After emitting its
profile marker, it calls `texio.write_nl("log", "")` to separate subsequent log output. The installed
LuaTeX 1.18 manual source documents `write_nl` as starting the supplied text on a new line and an
empty string as advancing to the next line. The portable
[LuaTeX reference manual, section 10.5.2](https://texdoc.org/serve/luatex/0) is an unversioned reader
link and may serve a newer manual; it is not the identity of the inspected local 1.18 source.

The checker replays the exact profile and private-module receipt before every compiler pass and
after convergence, requires exactly one complete profile-marker line per pass, compares the two
build copies, and requires raw and resolved `.fls` input sets to contain the exact loader and private
module while rejecting any ambient `markdown.lua`. The marker predicate remains exact. The loader
enables no debug API, tracing, subprocess, or `--luadebug` route.

**Local exact result (13 September 2026):** the marker-termination successor passed the complete
exact workflow gate with TeX Live 2024 and Markdown 3.4.2. It completed the 430-control workflow
suite, ran the 23-control parser source suite in ordinary and optimized Python, and produced two
isolated report builds that converged in four passes each. The result matched the then committed
87-page PDF, all four SVG/PDF pairs, and the dual-render receipt. The exact marker, loader/module FLS, input-closure,
convergence, page, text, navigation, and raster predicates all remained unchanged. This is local
execution evidence for the named profile. The Ubuntu profile, full formal-PDF aggregate, hosted
cross-toolchain run, and mainline publication still require their separate evidence.
The separate 30-control parser `--handoff` route adds seven handoff controls. Fresh ordinary and
optimized runs passed against the final integration candidates; they were not part of the exact
PDF invocation and establish source-control results only.

Two earlier exact attempts remain failures. The first stopped before rendering because its
source-custody self-test expected five engine/progname selectors where the new legitimate Markdown
query makes six. The count successor corrected those two counts and the associated format-mutation
occurrence. Its exact attempt reached build A, pass 1, then failed the parser-profile sentinel
check. Cleanup deleted that raw pass log, so the historical cause cannot be reconstructed from the
retained error or inferred from the later successful run.

A separate paired diagnostic imported the real local Markdown module and emitted forced following
log text immediately after each loader returned. Its first setup failed during Luaotfload
initialization, before the fixture. An execution-only successor set `TEXMFCACHE` and
`LUATEX_CACHEDIR` to each case's private `TEXMFVAR`; both fixtures then exited successfully. The
original loader joined the marker to the following text, while the added empty `write_nl` produced
exactly one standalone marker and one separate following-text line. Each fixture naturally
recorded one loader and one private-module FLS input and emitted no PDF. That diagnostic establishes
the forced-output mechanism for its fixture; it does not recover the deleted full-run log.

The earlier instrumented one-pass diagnostic used parser tracing and `--luadebug` and completed
under its memory cap. Its different instrumentation and environment make it noncausal. Neither
that diagnostic nor the passing local exact gate proves general garbage-collection behavior or
compatibility with other module profiles.

The private collection point changes allocation and garbage-collection timing and could expose
finalizer or weak-reference behavior. It changes no PID estimand, estimator, theorem, Lean source,
mathematical source, PDF source, publication threshold, page expectation, or visual predicate; the
source review does not prove semantic transparency.

The gate compiles inside a disposable directory because the LaTeX Markdown renderer externalizes
fenced-code intermediates beside the current working directory. It checks that the root Markdown
is embedded byte-for-byte in the TeX framing and that the only post-Markdown bytes are the reviewed
document terminator. Required scientific assertions must occur in top-level Markdown prose rather
than only in fenced, quoted, or indented code. It replays the shared LaTeX-log mutation suite,
checks strict visible-text and exact-source contracts for the project-local SVG/PDF figure pairs,
and inspects the report's PDF structure, navigation, annotations, and rendered-page receipt. The
aggregate formal-PDF gate and the direct Just recipe run the Markdown synchronizer in read-only
mode, replay its mutation suite, replay the shared log self-test, and replay the render comparator's
adversarial cases before running a focused hostile suite against the top-level custody checker and
invoking the paper gate. The Python mutation suites are each run in ordinary and optimized mode to
catch stripped-assertion dependencies; those are two interpreter modes over the same cases, not
twice as many independent cases. The paper gate also replays the captured helpers it relies on.

CI and the direct Just recipe enter Bash through `/usr/bin/env -i`, an explicit admitted executable
path, fixed locale/time-zone values, explicit XDG, TeX, font, and temporary directories, and
`--noprofile --norc`. The aggregate wrapper repeats that clean entry specifically for the workflow
checker. This removes `BASH_ENV` and other ambient startup variables before the invoked Bash starts;
it does not authenticate any admitted executable. The checker separately resolves, constrains,
hashes, and stability-checks the executable bytes used by the captured run.
On Ubuntu 24.04, `/usr/bin/luaotfload-tool` resolves outside those admitted executable roots to the
TeX Live script tree. The hosted job requires that exact canonical distro target, refuses to
replace any existing destination, copies the bytes without transformation into a same-directory
staging file, compares them byte-for-byte, and publishes the checked file with a hard link that
uses GNU `ln -T` and fails rather than clobbering or traversing a destination created in the
intervening window. It removes the staging name and compares the published path again. The pinned
`setup-python` `bin` directory is
already admitted and is first in both the supplied clean path and the checker's reconstructed path
because it contains the selected `python3`. A rejected first correction used a distinct private
subdirectory: the initial run found the copy, but a nested capture reconstructed `/usr/bin` ahead of
that lower-ranked directory and correctly rejected the changed resolution. The checker captures the
executed copy, its `env`/`texlua` interpreter chain, and all other admitted executable bytes before
and after the build/validation consumers. Optional refresh and final cleanup occur after the second
capture and are not covered by a universal after-use claim. This is a path-normalization step for
the observed distro layout, not authentication of TeX Live or an additional independent
verification route.

Font discovery has a separate exact-layout boundary. Under the same clean environment, the
optional Debian-overlay query admits only status 0 with a nonempty captured value or status 1 with
a value empty after Bash command substitution removes Kpathsea's trailing line feed. Any nonempty
root must be the canonical direct directory `/usr/share/texmf`. The checker asks
`kpsewhich --must-exist` for each of the fifteen literal
OpenType filenames, then accepts the selected canonical direct regular file only at its
filename-specific path under `TEXMFDIST`. Latin Modern and Latin Modern Math may additionally
resolve at that same relative path under the exact `TEXMFDEBIAN` root; Source Sans Pro may not. This
distinction is required because Ubuntu Noble's `lmodern` package depends on `fonts-lmodern`, whose
OpenType payload is installed in the Debian overlay rather than in
`/usr/share/texlive/texmf-dist`. The prior checker incorrectly constructed every Latin Modern path
under `TEXMFDIST` even though the required package and correctly named font were present. Empty,
relative, multiline, outside-allowlist, wrong-family-overlay, special-file, symlink, and
noncanonical selections fail closed. One Python process per font walks the selected absolute root
and every relative directory component with `O_DIRECTORY` and `O_NOFOLLOW`, opens the leaf with
`O_NOFOLLOW` and `O_NONBLOCK`, matches the leaf name and file descriptor before and after the
bounded read, and re-walks the complete source chain. It creates the copied font through a
descriptor for the private destination root with `O_EXCL`, requires a new single-link regular file,
and re-walks that root after writing. This closes the demonstrated validate/reopen
intermediate-directory symlink escape and binds one run's selected font bytes without ambient
fallback. It does not authenticate the distro package, prove the font correct, exclude privileged
mount-namespace changes, or make a cross-toolchain render byte-identical.

LuaHBTeX must load a generated `lualatex.fmt` before the report wrapper can execute. The first
hosted run of the map-free correction failed closed because Ubuntu selected
`/var/lib/texmf/web2c/luahbtex/lualatex.fmt` outside the admitted installation-root closure; on
the audited macOS TeX Live layout, the analogous ambient file happened to lie beneath the broad
`TEXMFROOT` boundary. The checker does not widen that boundary. It requires Kpathsea to select the
one exact `$TEXMFSYSVAR/web2c/luahbtex/lualatex.fmt` leaf, captures its bounded bytes through
no-follow descriptors, re-walks the source chain, creates one exclusive single-link mode-0444
private copy, requires that copy to be the only entry in a mode-0555 root, and replays its size and
SHA-256 before every compiler pass and after both builds. Literal `TEXFORMATS` points only at that
root: both `kpsewhich --show-path=fmt` and the selected `lualatex.fmt` path must equal their exact
private values. A leading, trailing, or doubled colon is forbidden because Kpathsea expands it to
ambient defaults, as documented by the
[Kpathsea manual](https://tug.org/texinfohtml/kpathsea.html). Every retained `.fls` pass must have
raw and resolved `.fmt` sets equal to the
single captured pathname; the format is admitted by exact equality, not by admitting its directory
or `TEXMFSYSVAR` generally.

This freezes the selected format bytes needed by the two isolated builds. It does not authenticate
TeX Live or how the format was generated, establish cross-platform format/PDF byte identity, make
`.fls` a syscall trace, sandbox pre-wrapper format behavior, or defeat privileged or same-UID
replace-and-restore while LuaHBTeX reopens the private pathname. The selected engine and format
remain toolchain premises, and later wrapper defenses cannot retroactively constrain format
initialization or `\everyjob` activity.

The workflow paper does not require the generated pdfTeX font map. On exact Noble predecessor
`30c8fa8`, LuaHBTeX nevertheless selected
`/var/lib/texmf/fonts/map/pdftex/updmap/pdftex_dl14.map`, outside the bounded `TEXMFROOT` input
closure. Enlarging the allowlist to all of mutable `TEXMFSYSVAR`, or copying one selected map while
trusting its name, would weaken rather than close that boundary. Each report build therefore starts
from a generated `pid-rs-map-file-free-entry.tex` wrapper. Its first explicit operation is
`\pdfextension mapfile {}`, which prevents the inherited default-map action after the captured
format loads and before the captured report source runs. Format initialization, `\everyjob`, and
other engine-supplied pre-wrapper activity are outside this ordering claim. The wrapper requires an empty
`luatexbase.callback_descriptions("find_map_file")` inventory, installs a handler that rejects every
later nonempty map-file lookup reaching `find_map_file` on the tested TeX `mapfile` or Lua
`pdf.mapfile` routes independently of requested spelling, installs a separate category-2 font-map
file-event defense in depth, emits
exactly one pre-source sentinel, and inputs the exact captured source. An explicit `-jobname`
preserves the canonical artifact stem.

The wrapper is created with exclusive/no-follow descriptor custody, replayed byte-for-byte through
that descriptor, required to remain one single-link regular file, and changed to mode 0444 before
use. LuaHBTeX subsequently reopens its pathname. Mode 0444 is read-only under the declared local
permission premise; it is neither filesystem immutability nor a defense against a same-UID
replace-and-restore race. Its content is synchronized before the final mode change; neither that
mode metadata nor the directory entry has a crash-persistence guarantee. Every retained `.fls`
pass must contain that exact per-run wrapper.
Raw and resolved recorder input paths independently reject a case-insensitive `.map` suffix or
adjacent case-insensitive
`fonts/map` components. Those recorder checks are secondary: a renamed map has no path signature,
and `.fls` is not a syscall trace. Runtime controls therefore request the toolchain-selected
`pdftex.map` bytes under neutral names through both TeX and Lua operations. Separate controls cover
relative and absolute paths through both front ends plus a TEXMF-shaped TeX path, while a named
accepted control records that file-free
TeX and Lua `mapline` state changes remain outside the denial.

The primitive bridge is explicit rather than inferred from similar names. The pinned LuaTeX 1.18
manual defines compatibility `\pdfmapfile` as `\pdfextension mapfile` and says `pdf.mapfile`
replaces the `\pdfmapfile` primitive inherited from pdfTeX. The pinned pdfTeX manual supplies the
early-empty-call/default-map semantics, while exact A/B execution supplies toolchain-specific
evidence for that bridge. This is not a theorem about future engines or formats.

This is not a sandbox for hostile TeX or Lua. It assumes the exact captured source and admitted
format/toolchain premises. Source-side callback replacement, arbitrary Lua I/O, pre-wrapper format
or `everyjob` state, privileged or same-UID replace-and-restore races, recorder completeness, and
file-free `mapline` are outside the claim. The category-2 callback is defense in depth, not evidence
that every encoding or map resource is denied. The official LuaTeX 1.18 manual labels category 2
as a font-map coupling event and documents `find_enc_file` separately; the direct category-2
control simulates that callback event rather than opening a real encoding resource. The wrapper
changes no PID estimand, estimator, theorem, Lean source, mathematical source, or PDF source.

Each control routed through the common accept/reject wrappers gives its probe/watchdog decision
phase a 180-second deadline; dedicated liveness controls use explicit one- or two-second decision
deadlines. That parameter is not a strict end-to-end wall-clock bound: decision publication and
readiness validation, the watchdog's two-second escalation, the five-second `ps` call, group-absence
polling, and process reaping are subsequent bounded stages under a cooperating-kernel/progress
premise. Direct fixture setup, extraction, and post-refresh checks are not separately timed, so the
aggregate suite still relies on its outer local or hosted-job deadline. For a bounded probe, an anchor retains the original
process-group identity while the parent adjudicates at most one typed completion, timeout, or
watchdog-error record. The parent no-follow descriptor-replays exactly one single-link mode-0600
record, checks its exact bounded payload, and captures the typed classification used by later
branch selection. A claimed decision directory without a canonical record becomes custody status
125. After the completion-record publisher child exits, the anchor installs its `USR1` release
trap, opens a no-clobber mode-0600 readiness node with shell builtins, writes the exact payload, and
self-stops. The one-second scheduling control deliberately induces a window in which that node is
empty; it does not claim that a descheduled parent necessarily observes the partial state. A
visible completion record ends the outer loop without a preliminary readiness-existence grace.
After central decision-record capture and watchdog reap, the parent starts the sole five-second
readiness validator. It does not equate pathname existence with readiness: a
no-follow/nonblocking descriptor replay retries
until stable descriptor/leaf identity and exact canonical bytes are observed. Failure to become
canonical within that one grace becomes custody status 125. The handshake is scheduling evidence,
not crash durability. After
expected ownership is proven, the ordinary-completion route sends
group `SIGSTOP` before its membership snapshot. The anchor catches TERM with a no-op handler rather
than exporting
`SIG_IGN` across `exec`; nested programs therefore retain their ordinary signal semantics. After a
record appears, the parent attempts to kill and reap the watchdog, then performs final cleanup
adjudication. If the parent is descheduled for more than the watchdog's two-second grace after a
timeout record, the watchdog's delayed group `SIGKILL` may win first; cleanup provenance is not
inferred from later absence. An ordinary completion first revalidates expected group ownership,
sends group `SIGSTOP`, takes a five-second `ps` membership snapshot, and releases only a lone
anchor. Unexpected members after proven ownership trigger an attempted group `SIGKILL`.
Missing/mismatched ownership, inspection failure, or other cleanup uncertainty triggers bounded cleanup attempts,
expected-PGID absence adjudication, and custody status 125; it does not prove that an observed or
possibly foreign group was killed. Every post-launch decision route polls for expected-PGID absence
before exposing its status. Timeout status 124 therefore depends on anchored-group absence after
adjudication, not on a claim that either the parent or watchdog necessarily issued the winning
signal.

The self-test exercises ordinary success and nonzero status preservation, an induced partial-node
window, invalid readiness bytes, wrong-mode and malformed completion records, a canonical
watchdog-error record, default-TERM and TERM-ignoring descendants, normal-exit orphan rejection, an
exclusive-decision publication stall, cleanup-helper and membership-command failure, and
post-cleanup absence. Its source mutations bind
late process-group adjudication before timeout classification and classification before advisory
termination. Rejection credit is the exact typed set `{1, 2}` under the suite's admitted trusted
fixture convention: status 1 denotes a detected artifact or semantic drift and status 2 a detected
prerequisite/environment contract violation. The marker and status do not provide a causal typing
theorem for an arbitrary hostile command. Timeout 124, the broader custody status 125, launch
failures, and signal-derived statuses remain uncreditable even if captured output contains the
expected marker. Result-log reset separately refuses symlinks, FIFOs,
directories, and multiply linked files before the shell reopens the validated private path.

The canonical Markdown uses four leading spaces at the numbered rank--trace argument's six display
delimiters and the first continuation after each display. This minimum source-level convention
makes Markdown 2.23 and 3.4 agree on the equations and following list items without broadly
reindenting the mathematics; it does not change the mathematics or relax the cross-toolchain text,
navigation, or raster predicates.

The retained predecessor direct self-test freezes exactly 322 controls in the partition 203
predecessor, 37 bounded-probe, 17 entry-wrapper, 7 runtime-map, 8 FLS-map-path, 3
transitive-executable-custody, and 47 format-custody controls. The format family covers exact query
and selected-path canonicalization (including Kpathsea's empty-component default expansion),
nonempty bounded source bytes, descriptor capture/rewalk, exclusive single-link replay, sealed mode
and inventory, exact digest replay, actual compiler-environment consumption, verifier ordering
before every compiler pass and after both builds, the complete source/size/digest receipt, and
case-insensitive raw/resolved FLS format sets across direct and aliased paths. These are correlated
deterministic fault probes, not 322 independent defenses or scientific replications. The liveness
mechanism assumes admitted Bash job control, Python, `ps`, same-UID PID/process-group behavior, and
the suite's private root. It is not pidfd containment or a hard asynchronous preemption theorem;
deliberate process-group escape, external anchor death, PGID reuse outside the checked transitions,
a stalled cleanup runtime, or a noncooperating kernel remains outside the claim, and the hosted job
retains its independent finite deadline.

Readiness source mutants remove no-follow, regular/link, mode, descriptor/leaf-identity, and
exact-payload guards. Decision source mutants bypass root-mode, regular/link, identity, timeout
equality, and watchdog-error allowed-reason guards; dynamic hostile records separately exercise
decision mode and status-payload rejection. The shared two-occurrence flags invariant detects
either descriptor-flags deletion, although the named no-follow mutant edits the readiness route.
The decision record's 256-byte size check has no separately credited semantic mutant: descriptor
reading is independently capped at 257 bytes and the closed exact grammars reject any oversized
payload even if that early diagnostic guard is removed. This is an explicit redundant-guard
classification, not complete mutation coverage of every source line.

A standalone invocation of the self-test inherits its launching shell's startup environment and
search path; it does not by itself establish the enclosing checker's complete executable-manifest
custody. The production checker invokes its captured snapshot under the already isolated path and
revalidates the admitted executable closure. A separately recorded standalone replay is useful
corroboration only when its exact self-test and production-checker digests, invocation environment,
and process-group observations are retained; it remains correlated with the same sources, host,
toolchain, validators, and fixtures.

An earlier unprovisioned clean-home diagnostic triggered Elan bootstrap output, which the silent
version probe rejected. That observed failure is separate from the later CI source finding: the
descriptor wrapper removes inherited `ELAN_*` routing, so selecting an Elan proxy does not establish
use of the freshly provisioned explicit state. Default-state fallback may occur in that route; it
has not been observed for the unexecuted candidate. The proof checker's version and empty-stderr
predicates remain unchanged.

**Hosted direct-toolchain proposal (source and local shell syntax checked; Linux runtime pending):**
CI would use the hash-pinned Elan launcher and exact tracked toolchain request to resolve the
installed direct `lake` and `lean` executables while fresh explicit Elan state is active. It would
require both canonical executable leaves to share one `toolchains/<component>/bin` directory below
that state, place that directory first only in the final aggregate path, and recheck both command
selections. The descriptor wrapper continues to remove inherited `ELAN_*`, `LEAN_*`, and `LAKE_*`
routing; all proof-wrapper bytes, the separate workflow-checker path, and admitted roots are
unchanged. The final extracted CI shell block passed local Bash syntax parsing alongside the
separate handoff controls, with registered inputs unchanged before and after. The syntax check
executed no body command. Linux installation, direct-tool selection, aggregate, hosted, and
publication results remain pending. The route does not
authenticate the Lean archive, Elan's service, the runner, or the selected kernel, or make a
same-kernel replay independent formal evidence.

Install the hash-pinned dependency into a Python installation under one of the checker's admitted
roots, then run the following canonical commands. CI's pinned `setup-python` installation lives
under `/opt/hostedtoolcache` and satisfies that path contract. An ordinary project or temporary
virtual environment is intentionally rejected even if it contains the same wheel, because its
executable path lies outside the admitted roots.

```text
python3 -m pip install --require-hashes --no-deps --no-cache-dir \
  --requirement audit/formal/requirements-pdf.txt
python3 -I -S scripts/sync-mathematical-workflow-tex.py --check
python3 -I -S scripts/sync-mathematical-workflow-tex-self-test.py
python3 -O -I -S scripts/sync-mathematical-workflow-tex-self-test.py
scripts/check-formal-pdf-log-self-test.sh
python3 -I -S scripts/compare-formal-pdf-renders-self-test.py
python3 -O -I -S scripts/compare-formal-pdf-renders-self-test.py
scripts/check-mathematical-workflow-pdf-self-test.sh
/usr/bin/env -i \
  PATH="/opt/homebrew/bin:/opt/homebrew/sbin:/usr/local/bin:/usr/local/sbin:/Library/TeX/texbin:/usr/bin:/bin:/usr/sbin:/sbin" \
  TMPDIR=/tmp LC_ALL=C LANG=C TZ=UTC \
  bash --noprofile --norc scripts/check-mathematical-workflow-pdf.sh
```

After an intentional source change, a maintainer may append `--refresh` to that same clean-
environment command. The refresh route still captures exact source, helper, executable, and
`pypdf` bytes; re-resolves every command under the isolated search path and closes admitted script
shebangs over their direct or `/usr/bin/env`-delegated interpreter bytes; validates the
Markdown/TeX correspondence, equation-tag sequence, figures, logs,
fonts, PDF structure, and active-content exclusions; performs two isolated fixed-point builds; and
renders all pages in color and grayscale. A same-host advisory lock serializes cooperating refresh
and verification processes for the same canonical repository root; it does not exclude privileged,
noncooperating, or remote writers. The initial shell waits for a Python child that acquires the
lock and replaces itself with the lock-bearing checker, then exits with that child's exact status;
it cannot resume the pipeline after the descriptor-owning child has finished. Inherited lock state
is accepted only as a complete numeric-descriptor/root-digest pair whose descriptor still names and
owns the expected lock. Partial, malformed, or root-mismatched state fails closed. The writer stages
the committed report PDF, its rendering
receipt, and all four source-bound figure PDFs after single-link, non-symlink, stable-descriptor,
cross-binding, readback, and `fsync` checks. Each existing destination is installed by an atomic
descriptor-relative exchange, and each absent destination by an atomic no-replace rename. On an
ordinary later failure, completed replacements are rolled back only if the installed node still
has the exact expected identity and bytes; a detected concurrent replacement is preserved rather
than overwritten. That rollback window extends through final descriptor-relative readback of all
six outputs, report/receipt cross-binding, a second exact capture of every non-output repository
input, and the closed four-SVG/four-PDF figure inventory. After the writer has committed that
transition and removed displaced recovery nodes, a separate read-only post-refresh recapture checks
the same non-output manifest and all six generated/source byte pairs. A failure in this later
confirmation is fail-closed but cannot safely restore the pre-refresh files; the advisory lock is
the stated premise against cooperating local writers, not an atomic repository snapshot. The six
names do not form one filesystem transaction: a process kill, kernel failure, or power loss between
renames can leave an old/new set, which the rendering-receipt digest, figure source-digest metadata,
and default exact gate reject. Refresh deliberately does not update or credit the independent
visual-review receipt. A fresh page-by-page color/grayscale review must bind the new hashes, after
which the default `--exact` route must pass. Thus `--refresh` is a controlled, fail-closed artifact
transition—not multi-name atomicity, a validation shortcut, or a publication claim.

The PDF includes the canonical repository protocol plus a novice-oriented primer, worked negative
examples, bounded evolutionary-search rules, and a typed evidence-aggregation model. The checker
binds the exact 91-entry outline depth/title/page manifest and, in exact/refresh mode, the 243-entry
named-destination page/type/coordinate manifest. The Markdown table renderer requires eight
baseline skips of remaining page space before entering each `longtable`, forcing an earlier page
break otherwise; this resolves the page boundary before its automatic named destination is
created. It records ordered annotation page/target/rectangle
rows; requires, for each URI value, at least as many rendered fragments as canonical source
occurrences; and rejects every rendered URI absent from the source. This aggregate count does not
pair repeated identical links one-to-one. A wrapped label may legitimately yield several same-URI
annotation rectangles, whose exact inventory remains in the navigation manifest.
The gate also rejects legacy competing destinations, nonzero page origins, unequal page boxes,
non-unit `UserUnit`, `QuadPoints`, and every nonzero link flag. Every internal `GoTo` must resolve,
and every link rectangle must stay within its page. Cross-toolchain mode retains exact
outline and route identities while allowing at most two PostScript points of coordinate movement;
this is a bounded layout tolerance, not coordinate identity. Source rules reject known
auto-numbering and heading-anchor forms; exact reviewed primer, Markdown, SVG, and publication-style
digests close finite lexical/parser boundaries without pretending that a digest proves semantics.
Each source SVG additionally requires canonical style classes, visible palette fills, supported
text transforms, in-view anchors, and source-SHA metadata in its one-page PDF derivative. The
checker also fails closed if the typed citation-edge heading, source-arrow field, or retained
adjacent-arrow countermodel is absent from either the canonical Markdown or rendered PDF. This is an
artifact-retention and rendering gate: it does not instantiate the citation-edge record for future
proofs, prove any PID claim, establish semantic correctness from visual structure, authenticate the
toolchain, or turn correlated checks of the same bytes into independent evidence.

The November printing corrected page 73 of the October protocol edition.
The comparison now appears on pages 78–79. The **hat** and
**tilde** systems have total mutual information of 3 and 2 bits. Total mutual information
measures how much all sources together reduce uncertainty about the target. Both systems
have the same **descriptor vector**. This vector lists the joint entropy of each group of
target bits with the same minimal recovering sets. Each minimal recovering set determines
the target bit, and no smaller subset does. [Worked example and definitions](../audit/evidence/mathematical-workflow-correction-2026-11-20.md)
· [Primary source, Definition 6 and Lemmas 4–5](https://arxiv.org/html/2604.03869v2#S4)

A partial information decomposition supplies an **atom vector**, an ordered list of
component values. A function can recover both totals from these vectors exactly when the
vectors differ. If one function calculates the atom vector from the descriptor vector for
every system, the two atom vectors must agree here. A common list of component labels gives
no such guarantee. [Foundational study](../FOUNDATIONAL_SHARED_EXCLUSIONS_PID_AUDIT.md)

The 1 January 2027 printing has 96 pages. The [review](../audit/evidence/mathematical-workflow-visual-receipt-2027-01-01.md)
and [observations](../audit/evidence/mathematical-workflow-visual-review-2027-01-01/actual-views.json)
cover each page in color and grayscale at 120 dots per inch. Only pages 4 and 7 kept
the same images in both modes as the [December printing](../audit/evidence/mathematical-workflow-visual-review-2026-12-26/actual-views.json).
The reviewers examined both again. The twelve full pages at 300 dots per inch cover
the four figures and both pages of the comparison in each mode. On page 10 the arrowheads
meet at a common test. The caption explains how all five tests can miss the same
mistake. A wrong reference alone does not force the program to give the same answer.

Sittings K through P record the January inspections. The checker compares each
image with the record at the same page, resolution and mode. It checks which
sitting recorded it. Older pictures from intermediate versions that differ in
any of these respects supply no current coverage. The [October](../audit/evidence/mathematical-workflow-visual-receipt-2026-10-28.md),
[November](../audit/evidence/mathematical-workflow-visual-receipt-2026-11-20.md),
[20 December](../audit/evidence/mathematical-workflow-visual-receipt-2026-12-20.md) and
[26 December](../audit/evidence/mathematical-workflow-visual-receipt-2026-12-26.md)
records describe earlier printings. Both modes render the twelve detail images
and check their size. Exact mode also compares the image digests. The test
program defines 596 controls in exact mode and 594 in cross-toolchain mode.
Of these, 170 and 168 examine the visual records. These checks cannot
certify a mathematical result or the legibility of a physical print.

The September 5 split visual receipt and the authorship-only check bound the previous PDF and no
longer bind the current one. `check-workflow-publication-history.py` keeps them verifiable: it
checks the 21 file entries of the authorship receipt against their Git blobs at the merge that
introduced the receipt and at the last commit before the republication, requires the two receipt
files in the tree to be unchanged, and runs the historical visual-receipt validator, extracted
from the pinned checker blob, on the historical blobs. `--authorship-replay` also replays the
authorship-only check, which needs Poppler. Its self-test has 18 controls. Both read Git history,
so they need a full clone; CI runs them in the release-scope job in normal and optimized Python.

The text-portability family keeps 71 controls. Compact fixtures use independent literal
diagram sequences from retained real extractions;
synthetic surrounding prose and page partitions keep the controls small. They cover all nine
ordered pairs of the three observed producer profiles, admitted ASCII whitespace, paired malformed
labels and bounds, an unlisted permutation of the new page 12 profile, and strict content/order
failures. Source controls also reject floating-point page keys that compare equal to the reviewed
integers. Fixture expectations are never derived from the candidate checker.
Twenty scoped lenses in the receipt separate visible findings from mandatory extraction, font,
action and reproduction gates.

Production Python launches and positive verifier children use explicit `-B` alongside isolation;
`-I` ignores `PYTHONDONTWRITEBYTECODE`, so the environment variable alone cannot prevent adjacent
module caches. Source controls bind all 42 production launch sites and the two transitive Python
command vectors while preserving normal and optimized runs. Focused controls import the actual
synchronizer through its existing loader prefix, distinguish the environment-only failure from
explicit no-bytecode behavior, and retain rejection of both writable and undeclared cache
directories. The complete source-snapshot inventory and mode guard remains unchanged.

The retained `.fls` files and closure manifests bind every raw and resolved input observed after
each compiler pass, and the two isolated builds must be byte-identical. Raw and resolved map-shaped
path checks are distinct aliases of recorder evidence, not a content classifier or syscall trace.
Capture is not atomic with LuaTeX's earlier reads. The result therefore assumes admitted external
TeX and font files remain stable during each bounded build; a privileged or noncooperating process
that mutates and restores such a file entirely between checkpoints is outside the claim.
Repository sources and generated report figures are separately copied into captured mode-0444/0555
read-only snapshots, and admitted executable and Python-package manifests are checked before and
after the run. Read-only modes do not make those snapshots immutable against the owner, privileged
actors, mount changes, or filesystem replacement.

`check-citation-edge-countermodel.py` exhaustively checks the finite sequence
`0 -> 0 -> C2 --id--> C2 -> 0`, with `C2 = Z/2`: every displayed table is a group
homomorphism, image equals the next kernel at all three internal terms, the right middle arrow is
an isomorphism, its left neighbor is not, and the middle group is nonzero. It also binds the
canonical Markdown byte-for-byte to the LaTeX-embedded copy and requires the typed source-arrow
field, the human-readable `Z/2` rendering of the same countermodel, the corrected equation-(27)
disposition, and the route-independence controls. For the inspected X-thread case it additionally
validates `audit/evidence/x-thread-citation-edge-application.json` against the exact bytes of
`audit/evidence/x-thread-citation-source-manifest.json`: artifact digests and page spans, stable
typed source-arrow signatures, predicate/arrow and source/local bindings, variable maps,
hypothesis evidence, unresolved ambiguity, the conditional equation disposition, and the scoped
downstream blast radius must agree. The external PDFs and X content are not retained, so this is a
record/cross-binding check, not a recomputation of the observed PDF hashes, a source-theorem proof,
or a complete thread archive. Schema 2 of the manifest records the four public posts of the exchange
by role, the author's role and UTC posting time, without names, links or post identifiers; its `previous_revision`
field names the schema-1 digest and the commit that keeps it. Its self-test rejects the existing
nine countermodel/document mutations plus neighboring-arrow swap, source-span removal, arrow
reversal, missing hypothesis, false equation disposition, digest drift, and page drift. Four
schema-2 controls add a floating-point schema, a Boolean in the previous-revision pointer, a
reintroduced link field, and swapped statement order; each must fail with the message of its own
check.

```text
python3 scripts/check-citation-edge-countermodel.py
python3 scripts/check-citation-edge-countermodel-self-test.py
```

This proves only that the local adjacent-arrow inference schema is invalid. It does not interpret
the motivic source theorem, validate any surviving manuscript result, or establish PID correctness.

#### Checking the zeta source record

`check-zeta-pid-transfer-firewall.py` checks three exact, pure-standard-library countermodels to
shortcut transfers from the reviewed zeta rank--trace argument: independent and parity systems
with the same covariance but different mutual information; diagonal Hermitian matrices with the
same trace and squared Frobenius norm but different rank/inertia; and a congruence that preserves
inertia while changing trace and squared Frobenius norm. It also exercises a nine-field mapping
firewall and exact local reviewed-source-record fields, requires the canonical Markdown/TeX
enclosure and its publication sentinels, and reports `ABSTAIN_NO_PID_MAPPING_SUBMITTED`. The source
record is not a retained elaborated Challenge signature, trusted-statement digest, or external
comparator replay. The companion self-test checks five incorrect claims and
13 changes to the sources in normal and optimized Python. Each case must fail
for its stated reason. Changing a time in both Markdown and TeX preserves
agreement between the copies. The section digest detects the change.
See the [earlier refusal and correction](../audit/evidence/workflow-inputs-2027-01-02.md).

```text
python3 -I -S -B scripts/check-zeta-pid-transfer-firewall.py
python3 -O -I -S -B scripts/check-zeta-pid-transfer-firewall.py
python3 -I -S -B scripts/check-zeta-pid-transfer-firewall-self-test.py
python3 -O -I -S -B scripts/check-zeta-pid-transfer-firewall-self-test.py
```

This gate is negative-control and workflow evidence only. It does not verify the external zeta
paper, prove that no future PID mapping can exist, validate a PID method or estimator, or establish
exact-real-to-binary64 refinement or numerical stability.

#### Checking the citation example in Lean

`check-lean-citation-edge-countermodel.py` checks the same `C2` sequence independently at the
implementation layer using frozen Lean 4.33.0, Mathlib additive homomorphisms, image/kernel
exactness, and the Lean kernel. It audits nine theorem declarations, prohibits proof escapes, pins
self-contained source/toolchain/manifest bytes, requires the exact 4.33.0 commit and Release build
identity with empty probe stderr, and records the permitted axiom inventory. The companion mutation
self-test kills five changes: collapsing `C2`, replacing the right identity with zero, replacing
image/kernel exactness with a vacuous top-range condition, and asserting either false adjacent-
arrow predicate.

```text
python3 scripts/check-lean-citation-edge-countermodel.py
python3 scripts/check-lean-citation-edge-countermodel-self-test.py
```

The Python and Lean artifacts diversify the semantics implementation and checking machinery, but
they encode the same finite countermodel and therefore are not independent mathematical routes.
Neither formalizes motivic homotopy, validates the cited theorem, establishes the imported-arrow
correspondence, or proves a PID claim.

The [gradient and support-change publications](../audit/formal/latex/mgw-derivative-notes/PUBLICATION.md)
use `build-mgw-derivative-notes-pdf.py --kind gradient|cusp` with the
[version-4 source profile](../audit/formal/latex/mgw-derivative-notes/publication-inputs-v4.json).
It credits Sepehr Mahmoudian in both manuscript bylines and PDF metadata, while preserving the
mathematical bodies and corrected anchor-score bracket. The historical
[version-3 profile](../audit/formal/latex/mgw-derivative-notes/publication-inputs-v3.json) and
[bracket correction record](../audit/formal/latex/mgw-derivative-notes/ANCHOR_BRACKET_CORRECTION.json)
retain the bracket repair's scope. Source review, exact reproduction and publication are separate.
The [version-1 profile](../audit/formal/latex/mgw-derivative-notes/publication-inputs-v1.json) and
[version-2 profile](../audit/formal/latex/mgw-derivative-notes/publication-inputs-v2.json) remain
historical. The [v2 record](../audit/formal/latex/mgw-derivative-notes/MARKDOWN_MATH_CORRECTION.json)
retains its four normal/optimized exact checks and Markdown math-syntax correction.
Exact mode makes two fresh builds and compares those reviewed output bytes and observations. Discovery retains new
outputs for review; it cannot adopt a reference. Both kinds refuse unsupported cross-toolchain
requests with status 2 before reading an execution registration or launching a producer.

The 95 inert builder controls run in normal and optimized Python. They include an in-memory
reader substitute that exercises the actual observer and its conversion to JSON text. The aggregate
also exercises, in both Python modes,
81 inert dispatch cases. All 29 required fields are checked before registered work.
Missing and empty values must start zero calls. The suite checks original deadline
forwarding, failure at either initial check or any of the eight registered calls
and status 2 for each cross refusal. Its late guard exposes the two checks and
four consumed bias calls. The control substitutes execute no PDF builder, parser, renderer
or prover. Exact aggregate runs require the `PID_RS_DERIVATIVE_*` inputs listed in the publication
contract; inventory-only and cross mode require none of them. All new registration-bound work
runs before the older long PDF gates. No PDF check proves a mathematical or application claim.

The [finite first-hit publication](../audit/formal/lean-stopped-prefix-probability/PUBLICATION.md)
uses `build-stopped-prefix-probability-pdf.sh` and `check-stopped-prefix-probability-pdf.sh`.
The canonical Markdown and repository SVG produce one standalone PDF. Its motivation and
camera–acoustic example explain the finite calculation, proposed use, costs and open obligations.
The checker binds both
sources, the exact figure-font manifest and shared templates to the trailer ID. It compares one
fresh rebuild, verifies author, page and navigation inventories, and rejects additional or chained
PDF actions. The SVG renderer uses four hash-checked open fonts in private Fontconfig directories;
figure and report font checks reject undeclared fallback fonts. Its Python self-test has two
positive cases and 18 specific rejection cases. Most use a copied PDF and substitute builder;
two exercise the production builder's font preflight without rendering. Normal and optimized
controls and the exact PDF check are included in the aggregate. The source package retains local
formal acceptance; rendering checks do not establish portable native theorem replay.

The separate [categorical MGW mean package](../audit/formal/lean-prefix-mgw-mean/PUBLICATION.md)
contains three locally accepted formal results for a project-defined finite-prefix statistic.
It adds no Rust/Python estimator or statistical coverage guarantee. Its [current replay guide](../audit/formal/lean-prefix-mgw-mean/REPLAY.current.md)
separates the unchanged proof adapter, inert controls and actual publication evidence.
`build-prefix-mgw-mean-pdf.py --exact --check` makes two fresh builds and requires the exact
reviewed PDF; `--cross-toolchain` refuses with status 2 before building. The [current PDF controls](../audit/formal/lean-prefix-mgw-mean/pdf-controls/CONTROLS.v3.md)
exercise this whole entrypoint with inert tools and have separate execution receipts. They do not
produce a new publication PDF or prove a theorem.

The [finite-prefix bias package](../audit/formal/lean-prefix-mgw-bias/PUBLICATION.md) supplies
five locally accepted finite-categorical MGW bias/support results with their full proof map.
Its [publication contract](../audit/formal/latex/prefix-mgw-bias/PUBLICATION.md) specifies
`build-prefix-mgw-bias-pdf.py --kind full|summary --exact --check`, the isolated pinned Python,
fresh external registration, raw registration hash and work directory. Each call makes two builds;
the full and summary references have fourteen pages and one page. The current reader profile
copies and checks the 61 files in the declared pypdf 7.4.2 source before importing it.
The retained versions 1 to 3 document their own input sets.

On 12 September 2026, [mean reproduction](../audit/formal/lean-prefix-mgw-mean/CURRENT_REPRODUCTION.md)
passed 232 inert control cases and four exact builds; [bias reproduction](../audit/formal/latex/prefix-mgw-bias/CURRENT_REPRODUCTION.md)
passed 316 inert cases and eight exact builds across full and summary for the predecessor v2
bias profile. The [current version 4](../audit/formal/latex/prefix-mgw-bias/publication-inputs-v4.json)
uses version 4 control and production templates. It needs its own execution records. These local artifact results add no theorem, hosted replay,
confidence guarantee or Rust refinement. Original proof manifests,
failed attempts and superseded publication inputs remain preserved.

The [18 December record](../audit/evidence/verification-readers-2026-12-18.md)
covers the corrected reports, the 168 bias cases and the earlier failures.
The [current 172 cases](../audit/formal/latex/prefix-mgw-bias/controls/CONTROLS.md)
also test the reader files, imports and page text.
The aggregate runs `check-native-report-results.py before` after the variable
guards. It checks all four Python selectors, the twelve registrations and all
fifteen fresh output locations. The `after` phase binds each case outcome,
the command records, the streams and the fourteen PDF copies. Its inputs
are the original environment and the files produced by those commands.
Run `python3 -I -S -B scripts/check-native-report-results.py self-test`
and repeat with `-O` to test the reader without launching a producer.
See the [expected cases and command arguments](../audit/evidence/native-report-checks-v2.json).
A substituted command that exits zero supplies no evidence.

The exact aggregate requires thirteen externally supplied bias values, listed in the publication
contract: one Python selector, three values per control mode, and three per producer kind. After
inventory it runs normal and optimized inert controls, then full and summary production, before
the longer existing gates. Register truthful original control/production windows immediately
before launch; no child or aggregate may renew a deadline. Inventory-only and cross-toolchain
modes require none of those private values. The cross route requires both bias producers to refuse
with status 2; no Linux reproduction relation is claimed.

The [embodied-sensor report and overview](../audit/research/embodied-sensor-utility/PUBLICATION.md)
use `build-embodied-sensor-pdfs.py --kind full|overview` and the source profile in
`audit/formal/latex/embodied-sensor-utility/publication-inputs-v3.json`. The [source revision](../audit/evidence/statistical-method-primary-sources-2026-11-19.md) records the full paper's logarithmic-score citation and the overview replay. The v1 profile retains the preceding source and output identities. Their authored sources
include citation guidance. The publication disposition records adoption, reproduction and visual
review separately. These reports give handwritten finite-law application derivations and a proposed
sensor experiment; PDF checks add no Lean theorem, estimator calibration or consumer qualification.

Exact mode requires reviewed PDF, generated TeX, vector-figure bytes and typed PDF observations.
Each kind makes two fresh builds and compares them with the reviewed references. Discovery records
candidates without adopting them. The profile has 23 source inputs. This includes the publication
note. The builder checks it even though it typesets the exposition or overview. The `outputs` map
gives the references for both reports. The external caller separately binds the producer and
its controls. It must retain actual outer exits, logs, results and cleanup observations. The declared
native route does not provide complete TeX dependency closure, an operating-system hard resource
cap or general cross-toolchain reproduction.

Run `python3 -I -S -B scripts/check-native-report-inputs.py` and repeat with `-O` before
registration. The check includes the two bias and two derivative reports. The three current
lists have 28, 11 and 23 entries. They share inputs. The bias list includes its two PDFs.
The [Linux workflow](../.github/workflows/real-log-library-read.yml) checks file identity.
The reader compares the digest of the installed bias paper with both observations.
It checks all 30 heading records and rejects [two obsolete pairs](../audit/evidence/reader-guide-2026-12-20.md#which-pdf-did-the-readers-see), including each old record on its own.
Only the registered producer checks the new PDF bytes against the installed file and requires embedded, subset fonts with Unicode maps in this paper.
It also rejects the obsolete publication note. Reproduction requires the separate
registered native builds and controls. They read the fresh PDFs with both tools.

Before starting the clocks on the native machine, use the Python executable selected
for the source-coupling paper. It must have the recorded pypdf 7.4.2 sources. Put
the selected Poppler programs first on the path. Run both commands from the root.

```sh
"$PID_RS_SOURCE_COUPLING_PYTHON" -I -B scripts/check-native-report-observations.py
"$PID_RS_SOURCE_COUPLING_PYTHON" -O -I -B scripts/check-native-report-observations.py
```

This [comparison](check-native-report-observations.py) reads 67 pages in six installed
bias, sensor and derivative reports. It checks every field, including the coordinates
of words. It also reads the source-coupling report and an in-memory copy from
the PDF writer. It rejects 38 changes, including [obsolete observations](../audit/evidence/reader-guide-2026-12-20.md#what-changed-in-the-installed-files).
The check shares the producers' readers. The complete registered run must still
build both copies, check the fresh output and inspect all results.

Exact aggregate runs require 16 nonempty `PID_RS_EMBODIED_SENSOR_*` values:

| Suffixes | Binding |
|---|---|
| `PYTHON`, `MANIFEST_SHA256` | Pinned interpreter and final publication profile |
| `CONTROL_NORMAL_REGISTRATION`, `CONTROL_NORMAL_REGISTRATION_SHA256`, `CONTROL_NORMAL_OUTPUT` | Fresh normal-mode control call |
| `CONTROL_OPTIMIZED_REGISTRATION`, `CONTROL_OPTIMIZED_REGISTRATION_SHA256`, `CONTROL_OPTIMIZED_OUTPUT` | Fresh optimized-mode control call |
| `CONTROL_MONOTONIC_DEADLINE` | Original endpoint shared by both control registrations |
| `FULL_REGISTRATION`, `FULL_REGISTRATION_SHA256`, `FULL_WORK_DIR` | Fresh full-paper exact call |
| `OVERVIEW_REGISTRATION`, `OVERVIEW_REGISTRATION_SHA256`, `OVERVIEW_WORK_DIR` | Fresh overview exact call |
| `PRODUCTION_MONOTONIC_DEADLINE` | Original endpoint shared by both producer registrations |

Missing or empty values reject before any registered bias, derivative or sensor call. Registrations bind
the actual aggregate root, frozen source/reference identities, interpreter, tools, reader source,
fresh paths and original deadlines. A copied-root registration cannot be reused for another root.
The two controls and two `--exact --check` producer calls follow the existing registered
bias/derivative calls and precede the longer PDF gates. Budget all twelve early calls within their
original windows. The aggregate forwards the original endpoints and creates no new clock.
The sensor controls declare 109 cases per Python mode. Full and overview production declare 68
and 62 primary native commands respectively, including two builds per kind. These are inventories,
not observed pass counts or proofs.

Inventory-only and cross-toolchain modes require none of those sensor registration values. Both
sensor kinds must refuse `--cross-toolchain` with status 2 before a registration read or native
launch. A zero status or any other refusal status fails the aggregate. The sensor dispatch
self-test runs 85 cases per mode with inert substitutes that record the calls. It covers
missing/empty bindings, argument and deadline forwarding, failure propagation and both refusal
branches; it launches no publication producer, parser, renderer or prover. Aggregate dispatch
checks do not replace the external caller's custody or rendered-page review.

The [recorded office-sensor document](../audit/evidence/real-occupancy-sensors-example-2026-09-08.md)
uses `build-recorded-office-sensors-pdf.py` and the fixed input profile in
`audit/formal/latex/real-occupancy-sensors/publication-inputs-v16.json`. The v16 profile binds the revised catalog for the recorded diagnostic. The v15 profile retains the earlier catalog. The current reader checks the seven named local inputs and the LuaLaTeX format in a new recorder file on each pass. The 36 synthetic controls include missing and empty records. The v14 profile bound the method catalog after the logistic, experimental count-score and distance-spread corrections. The v13 profile records the office report’s recording order, door conditions and occupancy tie rule, along with the finite-source theorem premises in `METHODS.md`. The v12 profile records the structural-paper citation and descriptor-transfer condition in `METHODS.md`. The v11 profile records the distinction between FA-2 ergodic convergence and finite-sample dependence bounds. The v10 profile bound the clarification of ergodic sampling, tuple-copy targets and the binary64 denominator threshold for Shannon ratios. The v9 profile bound the target-based Shannon degree arithmetic. The v8 profile bound the source and typeset definition of the two forecast scores. Profiles v1–v7 retain the prior bindings.
The v5 successor added the negative OR-forecast comparison, its portable reproduction
evidence and the third figure. The v6 successor only pins the regenerated `METHODS.md` after the
intrinsic-dimension provenance correction. The v7 successor pins the November revision of
`METHODS.md`. The [November execution record](../audit/evidence/publication-input-profiles-2026-11-19.md)
records the controls and exact reproduction of the existing PDF. Discovery derives the pinned TeX body and retains raw commands/streams; it does not adopt
its PDF. Exact mode refuses
until the profile has an admitted reference, then compares fresh raw PDF bytes with that reference.
`--check` makes two fresh builds. Supply a canonical TeX Live root explicitly; there is no `HOME`
override. The existing Runner provides per-child limits and attempts cleanup while it retains
ownership of the unreaped child group. An interruption during `Popen` construction before the
process handle is returned can leave no handle for cleanup. It cannot safely signal a numeric group
after reaping its leader; a subsequently observed live group is a failure. Termination is not
guaranteed across either the `Popen` construction window or the reap window. Retain actual outer
exits and survivor records. The leaf adds a shared 900-second deadline and sampled pre/post disk checks,
not a hard quota or cadence guarantee.

Builder setup failures after its owned-work `try` block begins are recorded in `RESULT.json` when
the final write succeeds; earlier failures are reported on outer stderr. The controls have additional
setup before their result-writing `try` block, so an owned control work directory may have no
`RESULT.json`. Retain actual outer stderr and exit for both programs. A receipt does not substitute
for the actual exit or its final deadline check.

Three committed figure-PDF derivatives are consumed with their SVG/PDF input pins; SVG regeneration
and actual page/font/navigation review remain separate. No dataset download or Rust rerun occurs.

```text
python3 -I -S -B scripts/build-recorded-office-sensors-pdf.py --discover --check --tex-root <canonical-tex-root> --work-dir <fresh-work> --output <new-pdf>
python3 -I -S -B scripts/build-recorded-office-sensors-pdf.py --exact --check --tex-root <canonical-tex-root> --work-dir <fresh-work>
python3 -I -S -B scripts/check-recorded-office-sensors-pdf-self-test.py --work-dir <fresh-control-work>
python3 -O -I -S -B scripts/check-recorded-office-sensors-pdf-self-test.py --work-dir <different-fresh-control-work>
```

The finite whole-entrypoint controls use deliberately repinned inert producers and placeholder
PDF bytes. They test causal failures and retention, not valid PDF generation or scientific results.
The aggregate runs these controls in normal/optimized Python. Exact aggregate execution requires
`PID_RS_OCCUPANCY_TEX_ROOT`; cross-toolchain mode retains an early status-2 refusal. Existing staged
publication-link controls own semantic unsafe-action tests; byte-drift controls do not replace them.
A source-proposal profile with a pending reference is intentionally not an exact publication pass.

The [finite MGW archive](../audit/formal/lean-mgw-fixed-world/PUBLICATION.md) retains the
21-target fixed-law comparison and its existing execution evidence. Its dedicated
`build-mgw-fixed-world-pdf.py` binds the paper, all nine formal source dependencies,
the target report, the unchanged archive map and three SVG/PDF figure pairs. It does not rerun
Lean. The current Markdown and first figure correct the MGW locator to Section VI.C.
Four explicit inert preimages preserve the archive's original Markdown, SVG, figure PDF and
publication TeX; the other 113 source-map entries retain direct lookups. Exact source substitutions
bind the citation corrections and Sepehr Mahmoudian author header and byline. Separate artifact
hashes bind each figure PDF. Citation controls retain the author header and change only the label
or URL; separate Markdown controls reject a missing or changed author and unrelated source changes.
The current input profile is
`audit/formal/latex/mgw-fixed-world/publication-inputs-v19.json`. The v19 profile records the diagnostic checks in the linked method catalog. The v18 profile retains the earlier catalog. The v17 profile bound the method catalog after the logistic, experimental count-score and distance-spread corrections. The v16 profile records the finite-source theorem premises in `METHODS.md` and the revised account of the recordings and occupancy tie rule in the linked office report. The v15 profile records the structural-paper citation and descriptor-transfer condition in `METHODS.md`. The v14 profile records the distinction between FA-2 ergodic convergence and finite-sample dependence bounds. The v13 profile bound the clarification of ergodic sampling, tuple-copy targets and the binary64 denominator threshold for Shannon ratios. The v12 profile bound the target-based Shannon degree arithmetic. The v11 profile bound the cited office report's scoring-rule revision. Profiles v1–v10 retain the earlier source identities.
The v8 profile was a dependency-only successor of v7. It pinned the revised recorded-office
Markdown, which this paper's source map binds, and kept the v7 authored-paper references. The v9
profile pinned the September revision of `METHODS.md`. The v10 profile pinned its November revision.
The [November execution record](../audit/evidence/publication-input-profiles-2026-11-19.md)
records the controls and exact reproduction of the existing paper. The
[publication entry](../audit/formal/lean-mgw-fixed-world/PUBLICATION.md) separates the
current reference from the earlier citation-only PDF and records the stale-control failure.
The current reference is the authored nine-page paper. Its v7 profile recorded focused authorship
review, not a new all-page review. The publication record keeps that reference separate from the
historical citation-only paper, its full-page review, exact execution and formal qualification.
Discovery produces a candidate and retained diagnostics without admitting it. Exact mode refuses
a pending reference; after admission it requires the specified finite-paper PDF bytes. Both modes
with `--check` request two fresh builds. Supply `--tex-root` explicitly and use fresh work;
a requested output must also be new, outside that work and distinct from the reference.
The shared runtime's bounded observations and cleanup limits described above still apply.

```text
python3 -I -S -B scripts/build-mgw-fixed-world-pdf.py --discover --check --tex-root <canonical-tex-root> --work-dir <fresh-work> --output <new-pdf>
python3 -I -S -B scripts/build-mgw-fixed-world-pdf.py --exact --check --tex-root <canonical-tex-root> --work-dir <different-fresh-work>
python3 -I -S -B scripts/check-mgw-fixed-world-pdf-self-test.py --work-dir <fresh-normal-control-work>
python3 -O -I -S -B scripts/check-mgw-fixed-world-pdf-self-test.py --work-dir <fresh-optimized-control-work>
python3 -I -S -B scripts/build-mgw-fixed-world-pdf.py --cross-toolchain
```

The last command must refuse with status 2 before build prerequisites; it grants no cross-toolchain
PDF equivalence. The aggregate runs the finite leaf controls in both Python modes and requires
`PID_RS_MGW_FIXED_WORLD_TEX_ROOT` for its exact build, in addition to the existing
`PID_RS_OCCUPANCY_TEX_ROOT` prerequisite. Keep actual outer statuses and retained result
files for every run. Synthetic control results concern their specified mutations; publication
admission, visual review, public replay-controller qualification and fresh hosted formal evidence
require their own records.

`check-formal-pdf-set.sh` fails closed if the declared standalone LaTeX sources, declared
Markdown sources, renderer fragments, and PDF basename inventory differ, if an unexpected paper
is present without an explicit inventory update, or if any individual PDF gate fails. Its default
`--exact` mode requires byte identity and is therefore a same-toolchain reproducibility check. Its
`--cross-toolchain` mode rebuilds PDFs under each artifact's declared typesetting diagnostics and
applies each artifact's declared bounded portability relation, except that the root blueprint,
dated post-publication custody receipt, standalone mean exposition, recorded-sensor document,
finite MGW paper, target-copy MGW note, full bias paper, bias summary, gradient paper and
support-change cusp, embodied-sensor full paper and embodied-sensor overview deliberately have no
reviewed cross-toolchain profiles. The aggregate requires each of these twelve routes to refuse
that request with status 2 and assigns zero source-to-PDF cross-toolchain credit; status 0 or any
other refusal status fails the aggregate.
The aggregate self-test directly protects the first eight listed routes, their exact-mode calls,
cross-mode probes and status-2 branches against removal or weakening. It also invokes
`check-mgw-derivative-pdf-dispatch-self-test.py` in both Python modes to check the gradient and
cusp exact dispatch and their two status-2 refusals, and
`check-embodied-sensor-pdf-dispatch-self-test.py` in both modes for the two sensor routes.
The existing blueprint/custody hostile-suite calls and custody record checker in normal and
optimized Python remain required.

### Source-partition report PDF

`build-source-coupling-compression-pdf.py` adds the source-partition report as a thirteenth
exact-only route. It binds the canonical
[`EXPOSITION.md`](../audit/research/source-coupling-compression/EXPOSITION.md), its selected
figure bundle, the local wrapper/filter/styles and thirteen fonts with their license notices.
The figure PDFs are pinned reviewed inputs; this leaf does not rerun their TeX/SVG/data
production or the scientific experiments. The filter turns every relative link of the report into
an absolute repository URL, because the PDF admits only absolute URI actions; a link that would
leave the repository root stops the build. The Markdown shows each figure through its SVG
companion, which GitHub can display; the filter replaces each image `figures/NAME.svg` by the
vector PDF `figures/NAME.pdf` before the LaTeX is written, so the PDF does not depend on the SVGs.
It also turns an equation number written `\qquad(N)` at the end of a display formula into
`\tag{N}`, because GitHub lays out a display formula that carries `\tag` as a stacked table. Other research companions are outside its producer
inventory. A change to a pinned producer input requires a reviewed binding update.

The exact operation requires two new retained build directories. Each runs the pinned Pandoc
projection and two stock LuaLaTeX passes, then checks the honestly untagged seventeen-page A4,
PDF 1.7 profile, author/title/producer metadata, searchable text, embedded fonts and ToUnicode,
internal destinations and admitted URI actions. The fresh bodies must match the selected
Pandoc projection; the fresh PDFs must match each other and the committed PDF byte for byte.
Input/tool hashes are checked before and after execution. Selected TeX inputs and the Python/
pypdf package are pinned; these observations are not a complete native loader or filesystem
isolation claim. Visual inspection and the staged publication-link gate remain separate.

Use an existing admitted interpreter with pypdf 7.4.2. No installation is performed. Supply
an original finite monotonic deadline, no more than 600 seconds ahead, and an absent absolute
work path under an existing canonical parent. The controller caps each child at 45 seconds,
each retained stream at 512 KiB, each native output file at 2 MiB and its polled work tree at
32 MiB. It terminates its owned process group on a failure or limit and retains logs and
terminal receipts. The aggregate tree bound is monitored, not an operating-system disk quota.
Do not reuse a failed or successful output directory, or reset a campaign deadline after a failure.

```text
<admitted-python> -I -B scripts/check-source-coupling-compression-pdf-self-test.py --work-dir <fresh-normal-controls> --deadline <original-control-deadline>
<admitted-python> -O -I -B scripts/check-source-coupling-compression-pdf-self-test.py --work-dir <fresh-optimized-controls> --deadline <original-control-deadline>
<admitted-python> -I -B scripts/build-source-coupling-compression-pdf.py --check --tex-root <canonical-tex-root> --work-dir <fresh-build-work> --deadline <original-build-deadline>
python3 -I -S -B scripts/check-source-coupling-compression-pdf-self-test.py --dispatch-only
python3 -O -I -S -B scripts/check-source-coupling-compression-pdf-self-test.py --dispatch-only
python3 -I -S -B scripts/build-source-coupling-compression-pdf.py --cross-toolchain
```

The full set has six positive cases and 80 intended rejections. A single
reviewed sRGB output intent identifies the print color profile. The reader
rejects its use as an action, another reference or a changed profile.
The controls retain the changed PDFs in gzip files and verify their decoded
bytes against the intended changes. They exercise metadata, fonts,
actions, process errors, limits and real shell dispatch. The nine wiring controls retain each
complete mutated shell gate in a gzip file. They read it back, check the decoded bytes against
the intended mutation and test those bytes. The controls require fresh output and deadline
arguments and cap their fixture tree at 6 MiB. Dispatch-only controls need no parser or producer;
their default fresh temporary directory is retained and they have a 60-second deadline. The
cross command refuses before parser/tool/build prerequisites with status 2 and zero build credit.
Neither a synthetic dispatch pass nor that refusal is a hosted PDF render.

The aggregate's exact preflight additionally requires `PID_RS_SOURCE_COUPLING_PYTHON`,
`PID_RS_SOURCE_COUPLING_TEX_ROOT`, `PID_RS_SOURCE_COUPLING_WORK_DIR`,
`PID_RS_SOURCE_COUPLING_DEADLINE`, `PID_RS_SOURCE_COUPLING_CONTROL_NORMAL`,
`PID_RS_SOURCE_COUPLING_CONTROL_OPTIMIZED` and `PID_RS_SOURCE_COUPLING_CONTROL_DEADLINE`.
It forwards those original bindings to both control modes and the real leaf before the older
long PDF gates. Its inventory self-test exercises the new source/PDF omissions and invokes
the new dispatch controls in both modes. Existing bias, derivative and sensor registrations,
other TeX roots and every previous leaf predicate remain required. These commands describe
the contract; their presence does not report a successful run or scientific acceptance.

To rerun the study scripts in `audit/research/source-coupling-compression/verification/`, download
the two public recordings named in the report (UCI 864, DOI 10.24432/C5P605, and UCI 357, DOI
10.24432/C5X01N). Place `uci864-data.csv`, `datatraining.txt`, `datatest.txt` and `datatest2.txt`
in `.local/research-and-storage-20261005/application-benchmarks-v1/native-attempt-2/raw/` under the
repository root, an ignored location. The scripts check the SHA-256 of each file before use.
`run_study_v3.py NEW_DIRECTORY` writes the campaign; `--raw-dir DIRECTORY` after the output
directory selects another raw-data location. Every output file except the timing record
`EXECUTION.json` must equal its counterpart in `evidence/campaign/`.
`post_study_bound.py NEW_DIRECTORY` checks its published input manifest `POST_BOUND_INPUTS.json`,
reads `evidence/campaign/` and writes `REPORT.json`, which must equal `evidence/coupling-bound.json`.
`chain_lower_certificate.py` checks 48 integer dual certificates and compares rational bounds
on all 30 distributions without writing files. Its JSON rounds both lower endpoints down and
the allocation upper endpoint up to twelve decimal places. These three scripts reproduce the
finite-table results of the report and its [October addendum](../audit/research/source-coupling-compression/ADDENDUM-2026-10-30.md).
Population inference and calibration require separate sampling evidence.
The PDF inventory compares sorted validated stems. Sorting full filenames before removing `.pdf`
does not preserve stem order for a paper and its `-summary` companion; the first failed baseline
and its source preimage remain archived with the bias publication.
The target-copy controller has a separate selected-input profile, checked tools and fonts,
two fresh builds, retained diagnostics, and explicit `--tex-root` selection. Its exact aggregate
route requires `PID_RS_MGW_TARGET_COPY_TEX_ROOT`. The controller and eleven dispatch mutations
are checked in both Python modes by `check-finite-target-copy-mgw-pdf-self-test.py`; the actual
native build is separate. See its [publication record](../audit/formal/lean-mgw-target-copy/PUBLICATION.md)
for reproduction commands and the retained predecessor limitations.
For the 96-page mathematical
workflow, that relation requires strict-UTF-8, terminal-form-feed page partitions; byte-identical
default Poppler extraction; exact per-page layout-token order after collapsing only ASCII space,
tab, and line-feed runs, with exactly two admitted complete diagram profiles on each of pages 10
and 12; exact per-page token frequencies everywhere; and the existing page, geometry, navigation,
font, and bounded
same-renderer color/grayscale raster predicates. The 77-token page 10 profiles are bounded by unique
`ROUTE DEPENDENCE` and `Figure 3:` markers; the 98-token page 12 profiles by unique `CHANGE CONTROL`
and `Figure 4:` markers. Both sides must independently match an admitted whole profile, even when
the input token sequences are identical. Prefix prose, captions, suffix prose and every other
page retain exact token order. The profiles come from retained macOS/Ubuntu extractions of the
then committed PDF and the source-bound native Ubuntu build reviewed on September 8; an unlisted order
requires new retained evidence and a separate review. CI uses cross-toolchain mode because an
unpinned runner TeX installation cannot defensibly promise byte identity with the maintainer
toolchain.
This relation does not prove identical layout, mathematical correctness, accessibility,
renderer independence, pixel identity, or cross-toolchain PDF byte identity. These checks prevent
a mathematical source or rendered paper from being silently omitted. They verify artifact
completeness and bounded rendering properties, not theorem truth.

Before the aggregate builds, `check-formal-pdf-style.py` reads all 15 standalone TeX papers.
It checks the package and heading commands for each type of paper. It also checks the header
row after a `booktabs` top rule, the hook in the workflow tables and the rules between cells.
`check-formal-pdf-style-self-test.py` checks that missing and duplicate header bands, a
`toprule` redefinition, a missing Markdown hook, a legacy rule, and palette drift all fail closed.
This is syntactic regression protection. It does not replace rendered-page inspection, establish
accessibility conformance, or validate the papers' mathematics.

The local `just release-audit` route also replays the standalone exact-count certifier (including
its Rust 1.89 test), exact-product/interval evidence, independent verifier, mutation suites, Lean
log-product theorem, claim binding, and supply-chain policy, plus the typed citation-edge
countermodel. These lanes remain deliberately separate: passing all of them is a layered assurance
result, not one end-to-end theorem connecting arbitrary Rust executions to population PID claims.

## PrimeGaps-to-PID research blueprint

`check-primegaps-to-pid-transfer-ledger.py` validates the source-pinned transfer ledger behind the
canonical PID discovery, verification, and durability blueprint. It binds the exact reviewed
PrimeGapsLib commit and repository anchors, the dated historical 20-lens registry, transfer cards,
decision and council rosters, the proposed 13-file averaged categorical SxPID3 packet, and explicit
nonclaims. A separately identified 1 September 2026 publication review applies 20 mandatory core
lenses plus 50 additional artifact-specific lenses and compares ten materially distinct routes
without rewriting that historical ledger; a separately dated 3 September evidence delta reports
later Program-A-v4 work without retroactively changing either review. External web,
paper, CI, and certificate observations are hash-only references: the checker does not turn them
into recovered bytes, publisher authentication, theorem truth, or independent review.

The [table check](../audit/evidence/workflow-inputs-2027-01-02.md) compares
the 20 ordered names in the historical record with the two current tables.
It also checks the structure and exact text of the two tables, including the
questions. A change to a question needs a review of that change. Keep the
historical record intact. Additional questions depend on the individual study.

The self-test keeps 36 earlier checks and adds 15 changes to the tables or
headings. All 51 cases must fail for their stated reasons. Replacing the next
paragraph must preserve the output. Each case runs in normal and optimized
isolated Python.

`build-pid-discovery-verification-blueprint.sh` derives the human PDF only from the canonical
Markdown, reviewed header/filter, and four handcrafted SVGs. The filter preserves portable
relative evidence links in Markdown but maps only declared repository destinations to
canonical GitHub `blob/main` navigation URLs in the PDF. The current edition maps 16 declared
destinations, including the current and historical decisions, Program-A-v4 evidence, conventions,
and custody records. It performs two isolated same-toolchain LuaLaTeX builds. The SVG route fixes
Pango to the isolated Fontconfig inventory so macOS CoreText
cannot select a platform fallback. The final roster admits only the declared CFF kind/encoding
pairs and requires Latin Modern for body/math plus Source Sans Pro for navigation, headings, and
figure labels. The builder also requires exact byte
equality, A4 geometry, PDF 1.7, semantic text anchors, embedded Unicode fonts, a warning-free log,
and an atomic final install. Its title field uses the repository-local lapis, turquoise, ivory,
saffron, and low-contrast girih-rosette grammar; the pattern is decorative and carries no claim.
Same-toolchain equality is not a cross-toolchain rendering theorem; rendered-page inspection
remains required. The PDF explains one general promotion state machine for branches and worktrees
rather than generating a new PDF for each migration.

`check-pid-discovery-verification-blueprint-pdf.sh` is exact-only. Before rebuilding, it binds the
historical decision-v2, current decision-v3, evidence matrix v3, source correspondence v4,
Program-A-v4 machine record, evidence-adjudication index, complete 18-node conventions registry,
two retirement ledgers, and visual-review receipt by SHA-256 and by exact proposed/open status and
taxonomy sentinels. The machine record rejects duplicate keys and requires exact JSON value types;
in particular, Boolean `false` cannot substitute for integer `0`, and floating-point `5.0` cannot
substitute for integer `5`. The checker then validates both rebuilt and committed 31-page PDFs,
renders every page at 120 dpi in color and grayscale, and requires committed-byte equality. The
public visual-review receipt binds that exact PDF SHA-256, the complete 31-page color and grayscale
contact-sheet review scope, a 19-page 300 dpi spot set, 20 named visual/design/semantic lenses, and the passed
disposition. It claims neither mathematical or accessibility proof nor an independent second
review. The visible 3 September edition and deterministic PDF dates agree. Its delta receipt binds
the accepted 29-page PDF from main; no complete page raster was identical, so every current page
received fresh color and grayscale contact-sheet inspection. A strict pypdf pass
inventories every annotation and action. Its
owner-aware whitelist admits only the exact catalog first-page `/Fit` `GoTo`, registered-outline
named `GoTo` actions, and declared annotation-owned HTTPS `URI` or named internal `GoTo` links. It
rejects relative/file URIs, undeclared web targets, additional or active actions, embedded/external
file specifications, noncanonical annotation flags, and any action under an undeclared owner. A
digest reseal alone cannot promote Programs A--E because the 81-control hostile suite also
mutates the complete-target label, scoped-result boundary, every Program A--E status, the 108/166
taxonomy, strict machine-status value types, visual-receipt identity/scope/status, PDF profile,
page count, links, actions, file specifications, and checker predicates. Deliberate source-link
mutants reseal the source and receipt identities before testing the link predicate, so a stale
byte binding cannot supply false causal credit. Its
`--cross-toolchain` route always refuses with status 2: no text, geometry, or visual similarity is
accepted as an unreviewed equivalence relation.

```text
python3 -I -S -B scripts/check-primegaps-to-pid-transfer-ledger.py
python3 -O -I -S -B scripts/check-primegaps-to-pid-transfer-ledger.py
python3 -I -S -B scripts/check-primegaps-to-pid-transfer-ledger-self-test.py
python3 -O -I -S -B scripts/check-primegaps-to-pid-transfer-ledger-self-test.py
bash scripts/build-pid-discovery-verification-blueprint.sh
bash scripts/check-pid-discovery-verification-blueprint-pdf-self-test.sh
bash scripts/check-pid-discovery-verification-blueprint-pdf.sh --exact
```

These blueprint artifacts adopt proof roles and assurance structure only. They do not transfer
sieve formulas, bounds, constants, or conclusions to PID, and they grant no KSG,
continuous-support, population-inference, calibration, scientific-novelty, or
higher-source-certificate claim.

## Post-publication custody receipt

`check-post-publication-custody.py` validates the closed-world machine record
`audit/evidence/post-publication-custody-2026-09-02.json` and the exact 14-line remote-head preimage
in `audit/evidence/post-publication-remote-heads-2026-09-02.tsv`. The dated record binds the c499
publication commit/tree/parent, direct hosted-main observation, five required successful workflow
runs and 56 jobs, nine exact old-object branch retirements, three retired worktrees and their stated
custody routes, local packed-ref reconciliation, retained dirty/private state, and explicit
nonclaims. The checker neither contacts the host nor turns ancestry, a digest, an operator action
record, or a green workflow into byte identity, authenticity, theorem truth, estimator validity, or
future cleanup authority. Exact raw and canonical JSON digests make the record closed-world after
the field-level diagnostics. Its hostile self-test runs normal and optimized isolated Python and
rejects 61 parser, identity, scope, custody, artifact, and semantic-escalation mutations, including
unknown certificate fields, contradictory suffixes, and historical/current builder substitution.

`build-post-publication-custody-pdf.sh` renders the six-page report from
the Markdown, header, Lua filter and state diagram. A custom output leaves
the tracked diagram unchanged. The machine record describes the September
observation. Its color and grayscale review covers the original PDF.
The [December record](../audit/evidence/post-publication-custody-edition-2026-12-21.json)
binds the corrected description to a new PDF. The original authorship
record has its own September subject. Read the
[comparison](../audit/evidence/placement-and-editions-2026-12-21.md)
before reusing any of the three. The report remains untagged. The ten
questions in the addendum summarize the separate 70-row review.

`check-post-publication-custody-pdf.sh --exact` checks the records,
runs the machine checks in both Python modes and requires two fresh
builds to match the committed bytes. It checks A4 pages, PDF 1.7, fonts,
metadata and the HTTPS actions. The self-test has two positive controls
and 39 rejected cases including 21 source changes. A first build failure
prevents the second build. Cross-toolchain mode refuses with status 2
because no alternative producer has a reviewed comparison. These checks
give evidence about the files and rendering. They cannot establish
mathematical validity, application performance or authority to retire a
branch today.

```text
python3 -I -S -B scripts/check-post-publication-custody.py
python3 -O -I -S -B scripts/check-post-publication-custody.py
python3 -I -S -B scripts/check-post-publication-custody-self-test.py
python3 -O -I -S -B scripts/check-post-publication-custody-self-test.py
bash scripts/build-post-publication-custody-pdf.sh
bash scripts/check-post-publication-custody-pdf-self-test.sh
bash scripts/check-post-publication-custody-pdf.sh --exact
```

## Repository-retirement ledger snapshots

`check-worktree-and-branch-retirement-ledger.py` validates the strict, machine-readable snapshot in
`audit/evidence/worktree-and-branch-retirement-ledger-2026-09-01.json` against its closed schema. The
record is intentionally limited to the primary common Git directory: four registered worktrees,
67 proper refs, 23 hosted branch tips, and one opaque restricted-custody record for a 71-head bundle
and recovery drill. It exposes no private locator, marks zero objects deletion-eligible, and
excludes sibling and global registries. The checker binds exact bytes, recomputes ordered ref
manifests and disposition censuses, enforces bundle/head/recovery arithmetic, and rejects scope,
custody, or cleanup escalation. Its self-test rejects 28 semantic/serialization mutations and
three path-custody attacks in both normal and optimized Python. This is a dated custody observation,
not a live monitor, cleanup authority,
mathematical proof, authenticity result, or claim that sibling repositories are closed.

`check-sibling-registry-retirement-ledger.py` validates the complementary snapshot in
`audit/evidence/sibling-registry-retirement-ledger-2026-09-01.json` against its closed schema. It
binds ten Git registries, twelve worktrees, five clean and seven dirty status records, nine custody
artifacts, ten target-specific comparisons, a bounded partial-clone observation, and three
live-ref-unreachable but bundle-custody-bound commit pairs. The recorded totals are zero staged,
122 unstaged, and 110 untracked status entries; the comparison rows sum to 65 exact, 270 evolved,
and 101 absent. The latter is not a distinct-path census because two selected C12 corpora are each
compared with two targets. The 52,718,612,480 allocated bytes are preliminary cache candidates,
not a complete candidate-directory inventory or deletion authority. The checker recomputes every
derived inventory and rejects 75 hostile mutations plus three path-custody attacks in both normal
and optimized isolated Python.
It validates only the dated public projection. It does not access the registries, open restricted
storage, replay bundles, query remotes, prove global object completeness, or authorize promotion or
cleanup. The primary common Git directory and non-Git copies remain outside this sibling record.

```text
python3 -I -S -B scripts/check-worktree-and-branch-retirement-ledger.py
python3 -O -I -S -B scripts/check-worktree-and-branch-retirement-ledger.py
python3 -I -S -B scripts/check-worktree-and-branch-retirement-ledger-self-test.py
python3 -O -I -S -B scripts/check-worktree-and-branch-retirement-ledger-self-test.py
python3 -I -S -B scripts/check-sibling-registry-retirement-ledger.py
python3 -O -I -S -B scripts/check-sibling-registry-retirement-ledger.py
python3 -I -S -B scripts/check-sibling-registry-retirement-ledger-self-test.py
python3 -O -I -S -B scripts/check-sibling-registry-retirement-ledger-self-test.py
```

These ledger artifacts record bounded repository-custody observations. They do not inherit the
PrimeGaps source review, transfer any mathematical method, or grant scientific, formal,
implementation, promotion, cleanup, remote-mutation, or release authority.

`check-markdown-math.py` checks every tracked or untracked Markdown file in the repository. It
rejects nonportable TeX delimiters, malformed display blocks, unbalanced inline math, bare TeX
outside math, unsafe table delimiters, display-only constructs in inline math, and commands that
GitHub's safe MathJax configuration blocks. In particular, it rejects named-operator commands.
Use a render-safe built-in operator or `\mathrm{...}`. It also applies a conservative
formula-in-code check to the theory documents. Its mutation suite proves that each rejected form
fails closed. The checker verifies syntax and rendering conventions only. It does not verify a
mathematical statement.

`check-pid2-represented-coordinate-v4.py` is a separately implemented integer-and-`Fraction` model for the
already represented continuous PID2 constructor coordinates. It does not call host floating-point
arithmetic for expected values. The `model` scope reads no repository source; `model-source` adds
four regular-file digest and structural bindings; `full` additionally runs focused PID2 and `exp0`
tests in debug and release. The model covers both finite identity-erasure directions, all 16
signed-zero tuples, ordinary and near-zero 32/33 boundaries, exact-versus-left/Neumaier controls,
candidate and reconstruction overflow, the false atom-scale bound, every conditioning outcome,
and all 1,023 accepted seeds whose exact power-of-two scaling reaches one rejected endpoint.

Its hostile self-test rejects host-float oracle escapes, runs copied-root model/source checks in
normal and optimized Python, proves model scope does not read a supplied source root, and rejects
18 semantic plus four source-custody mutations. These are bounded represented-coordinate
engineering checks. They do not establish estimator attainability, support, calibration, a
Wibral/Ehrlich defect, or a universal Rust-refinement theorem. The complete assumptions, worked
derivations, costs, negative results, and nonclaims are in
`PID2_REPRESENTED_COORDINATE_ASSURANCE.md`.
The model differs from production in language, numeric representation, and algorithm, and it does
not call the Rust reducer. It still shares the human IEEE 754 specification, represented inputs,
repository custody, and institutional context; it is not independent estimation, external
replication, or independent review.

`build-pid2-represented-coordinate-assurance-pdf.sh` renders the canonical
`PID2_REPRESENTED_COORDINATE_ASSURANCE.md` into the tagged, 19-page A4 artifact at
`output/pdf/pid2-represented-coordinate-assurance.pdf`. Its native vector evidence firewall keeps
exact-real algebra, the selected represented-binary64 contract, and estimator/application validity
in separate lanes. A fixed build date, source-derived duplicated trailer identifier, three-pass
LuaLaTeX build, embedded-font checks, and atomic output replacement provide same-toolchain
reproducibility. These controls do not prove the arithmetic, statistical validity, estimator
attainability, external replication, PDF/UA conformance, authenticity, or scientific priority.

`check-pid2-represented-coordinate-assurance-pdf.sh` checks the Markdown math under normal and
optimized Python, rebuilds the PDF, requires tagged `en-US` structure and embedded fonts, validates
the bounded first-page action and HTTPS-only link inventory, rejects active or unknown PDF actions,
renders every page, and checks mathematical and nonclaim sentinels. `--exact` requires byte identity
with the current toolchain. `--cross-toolchain` permits serialization differences only when the
extracted layout text and page geometry agree; invoking that profile on one machine is not evidence
that a second toolchain was run. Neither profile enlarges the represented-coordinate claim.

`check-z3-pid2-algebra.py` requires the exact 64-bit Z3 4.16.0 CLI. It checks five digest-pinned
QF_LRA obligations. Three obligations cover PID2 four-atom reconstruction, formula-level source
exchange, and four-node Möbius inversion followed by reconstruction. Two obligations cover
Möbius inversion and zeta reconstruction on the complete 18-node PID3 lattice. They also cover
formula-level equivariance for the `S0`/`S1` and `S1`/`S2` swaps. These two swaps generate all six
permutations of three sources. The mutation self-test changes each obligation through the shared
offset and separately attacks the PID2 synergy sign, source-swap coordinate, and Möbius row. All
eight wrong statements must be exactly satisfiable and rejected. The proofs cover exact-real
lattice formulas only.
They do not establish estimator premises, asymptotics, Rust refinement, floating-point behavior,
distributional claims, a Lean development, or a four-source lattice.

The checker keeps its original PID2 filename as a compatibility route for existing CI and
maintainer commands. Its checked manifest now contains both PID2 and PID3 obligations.
The release audit runs the same checker and mutation suite. The CI coherence job downloads the
official x86-64 Linux Z3 4.16.0 archive and verifies its pinned SHA-256 digest before use.

```text
python3 scripts/generate-finite-alphabet-plugin-oracle.py
python3 scripts/generate-dependency-colored-sxpid-oracle.py
python3 scripts/generate-support-change-tolerant-sxpid-oracle.py
python3 scripts/generate-exact-binary64-sum-oracle.py
python3 -O scripts/generate-exact-binary64-sum-oracle.py
python3 scripts/generate-ksg-local-arithmetic-oracle.py
python3 scripts/generate-sxpid2-exhaustive-oracle.py
python3 scripts/check-markdown-math.py
python3 scripts/check-markdown-math-self-test.py
python3 scripts/check-review-evidence.py
python3 scripts/check-review-evidence-self-test.py
python3 -S -B scripts/check-finite-convergence-document-semantics.py
python3 -O -S -B scripts/check-finite-convergence-document-semantics.py
python3 -S -B scripts/check-finite-convergence-document-semantics-self-test.py
python3 -O -S -B scripts/check-finite-convergence-document-semantics-self-test.py
python3 -I -S -B scripts/check-pid2-represented-coordinate-v4.py --scope full
python3 -O -I -S -B scripts/check-pid2-represented-coordinate-v4.py --scope full
python3 -I -S -B scripts/check-pid2-represented-coordinate-v4-self-test.py
python3 -O -I -S -B scripts/check-pid2-represented-coordinate-v4-self-test.py
python3 -I -S -B scripts/check-z3-pid2-algebra.py
python3 -O -I -S -B scripts/check-z3-pid2-algebra.py
python3 -I -S -B scripts/check-z3-pid2-algebra-self-test.py
python3 -O -I -S -B scripts/check-z3-pid2-algebra-self-test.py
python3 scripts/check-lean-finite-convergence.py
python3 -O scripts/check-lean-finite-convergence.py
python3 scripts/check-lean-finite-convergence-self-test.py
python3 -O scripts/check-lean-finite-convergence-self-test.py
scripts/check-formal-pdf-set.sh
python3 scripts/check-formal-pdf-style.py
python3 scripts/check-formal-pdf-style-self-test.py

# Maintainer-only mechanical regeneration after an intentional source change:
python3 scripts/check-review-evidence.py --write
python3 scripts/generate-finite-alphabet-plugin-oracle.py --write
python3 scripts/generate-dependency-colored-sxpid-oracle.py --write
python3 scripts/generate-support-change-tolerant-sxpid-oracle.py --write
python3 scripts/generate-exact-binary64-sum-oracle.py --write  # corpus + sidecar + source snapshot
python3 scripts/generate-ksg-local-arithmetic-oracle.py --write
python3 scripts/generate-sxpid2-exhaustive-oracle.py --write
```

### Source observations, typed assurance, compact method/PID views, and current source state

`check-source-errata.py` validates the versioned reviewer-observation registry for the pinned
Ehrlich v3 and Schick-Poland v2 sources. The registry distinguishes construction identity,
reviewer-derived observations, upstream confirmation, proposed resolution, and implementation
status. It neither calls reviewer observations author-confirmed errata nor transfers an observation
between MGW categorical SxPID, Schick-Poland's proposed measure-theoretic construction, Ehrlich's
continuous construction, KSG, or repository compositions.

`check-assurance-registry-typed-view-v1.py` validates a derived, non-authoritative five-edge view of
the current assurance registry. Component evidence and correspondence evidence are separate;
inventory, model review, human review, formal results, executions, and release facts are
non-interchangeable dimensions. Missing formal-object-to-executable correspondence remains
explicit rather than being inferred from adjacent evidence.

`check-methods-summary.py` generates and validates the non-authoritative stable-first
`METHODS_SUMMARY.md` navigation view from the method catalog. Empty feature-gate inventories are
reported literally as no gates, not as default-surface availability, and experimental migration
bindings do not inherit a stable method row's status. `check-pid-mathematical-audit-protocol.py`
generates and validates eleven construction-separated object cards, including distinct cards for
two-source PID, incomplete PID3 availability, the full research PID3 lattice, and the separate
common-radius population bridge. That bridge card transfers no estimator, API, or implementation
status. Both schemas retain controlled provenance/evidence/edge/independence vocabularies and confer
no review credit.

`check-current-source-state-v1.py` validates a deterministic self-excluding manifest of the current
repository-visible source state. The manifest omits itself and any containing commit identifier,
so it has no checksum cycle; readers resolve the containing commit through Git. It records the
historical v0.9.0 ledger as tag-scoped inventory rather than current line or human review. It is not
authenticity, review, scientific, formal, visual, release, or application evidence.
The top-level `generated_pdfs` field is a selected 11-file PDF byte roster retained for its declared
roles; it is not an exhaustive directory listing. The `generated_pdf_set` subprojection covers all
repository-visible entries under `output/pdf/`, including PDFs and adjacent rendering receipts.
Regenerate the manifest after the final source freeze; inclusion does not mean that a PDF was
rebuilt, reviewed, or accepted.

`check-post-commit-source-state-v2.py` performs that resolution without putting a commit identifier
back into the tracked manifest. From a clean committed checkout it compares the index and exact
tracked worktree bytes/modes with `HEAD`, rejects repository-visible untracked divergence, validates
the tracked manifest against both its v1 checker/schema and the `HEAD` tree minus the manifest, and
then emits canonical JSON only on standard output. Its separate replay invocation consumes bounded
canonical JSON only from standard input. The deterministic artifact binds the commit, tree, and
manifest blob; it has no timestamp and is never committed. Repository-ignored products remain
outside this committed-tree identity projection. Repeated endpoint checks are not an atomic
filesystem history. Storage, path selection, durability, and upload custody belong to the caller
and are explicitly not claims of the artifact. The path-accepting v1 checker CLI is no longer
current; its schema is retained only as the historical v1 artifact shape. The artifact is identity
evidence only: it is not authenticity, attestation,
provenance, review or review completion, CI-pass, release, formal/scientific/numerical correctness,
or application validity.

```text
python3 -I -S -B scripts/check-source-errata.py
python3 -O -I -S -B scripts/check-source-errata.py
python3 -I -S -B scripts/check-source-errata-self-test.py
python3 -O -I -S -B scripts/check-source-errata-self-test.py
python3 -I -S -B scripts/check-assurance-registry-typed-view-v1.py
python3 -O -I -S -B scripts/check-assurance-registry-typed-view-v1.py
python3 -I -S -B scripts/check-assurance-registry-typed-view-v1-self-test.py
python3 -O -I -S -B scripts/check-assurance-registry-typed-view-v1-self-test.py
python3 -I -S -B scripts/check-methods-summary.py
python3 -O -I -S -B scripts/check-methods-summary.py
python3 -I -S -B scripts/check-methods-summary-self-test.py
python3 -O -I -S -B scripts/check-methods-summary-self-test.py
python3 -I -S -B scripts/check-pid-mathematical-audit-protocol.py
python3 -O -I -S -B scripts/check-pid-mathematical-audit-protocol.py
python3 -I -S -B scripts/check-pid-mathematical-audit-protocol-self-test.py
python3 -O -I -S -B scripts/check-pid-mathematical-audit-protocol-self-test.py
python3 -I -S -B scripts/check-current-source-state-v1.py
python3 -O -I -S -B scripts/check-current-source-state-v1.py
python3 -I -S -B scripts/check-current-source-state-v1-self-test.py
python3 -O -I -S -B scripts/check-current-source-state-v1-self-test.py

# Maintainer-only final regeneration after every other source byte and file mode is frozen.
# Generate both interpreter modes into private files first: neither command can truncate the
# tracked manifest if collection fails.
(
  state_dir="$(mktemp -d "${TMPDIR:-/tmp}/pid-rs-current-source-state.XXXXXX")" || exit 1
  state_candidate="$state_dir/current-source-state-v1.json"
  state_optimized="$state_dir/current-source-state-v1.optimized.json"
  state_install=""
  cleanup_state() {
    rm -f -- "$state_candidate" "$state_optimized"
    if [[ -n "$state_install" ]]; then
      rm -f -- "$state_install"
    fi
    rmdir -- "$state_dir"
  }
  trap cleanup_state EXIT || exit 1
  umask 077 || exit 1
  set -o noclobber || exit 1
  python3 -I -S -B scripts/check-current-source-state-v1.py --emit > "$state_candidate" || exit 1
  python3 -O -I -S -B scripts/check-current-source-state-v1.py --emit > "$state_optimized" || exit 1
  cmp "$state_candidate" "$state_optimized" || exit 1
  state_install="$(mktemp audit/evidence/.current-source-state-v1.json.XXXXXX)" || exit 1
  install -m 0644 "$state_candidate" "$state_install" || exit 1
  cmp "$state_candidate" "$state_install" || exit 1
  mv -f -- "$state_install" audit/evidence/current-source-state-v1.json || exit 1
  state_install=""
  git add audit/evidence/current-source-state-v1.json || exit 1
  python3 -I -S -B scripts/check-current-source-state-v1.py || exit 1
  python3 -O -I -S -B scripts/check-current-source-state-v1.py || exit 1
)
```

Run the block as one command and require its zero status. A required producer or comparison
failure before replacement leaves the tracked manifest untouched. A failure after replacement
leaves an unaccepted candidate; it does not promise rollback or authorize a success claim.

After committing that final manifest, use an exact clean checkout. The shell creates private
temporary files for transport; the checker itself accepts no path argument:

```text
(
  artifact_dir="$(mktemp -d "${TMPDIR:-/tmp}/pid-rs-post-commit-source-state.XXXXXX")" || exit 1
  artifact="$artifact_dir/post-commit-source-state-v2.json"
  umask 077 || exit 1
  set -o noclobber || exit 1
  python3 -I -S -B scripts/check-post-commit-source-state-v2.py --emit > "$artifact" || exit 1
  python3 -O -I -S -B scripts/check-post-commit-source-state-v2.py --emit > "$artifact.optimized" || exit 1
  cmp "$artifact" "$artifact.optimized" || exit 1
  python3 -I -S -B scripts/check-post-commit-source-state-v2.py --validate-stdin < "$artifact" || exit 1
  python3 -O -I -S -B scripts/check-post-commit-source-state-v2.py --validate-stdin < "$artifact" || exit 1
  python3 -I -S -B scripts/check-post-commit-source-state-v2-self-test.py || exit 1
  python3 -O -I -S -B scripts/check-post-commit-source-state-v2-self-test.py || exit 1
)
```

## `collect-repository-snapshot.py`

Collector v2 records full commits and trees, public HTTPS remotes, live remote HEAD/tag
projections, submodule/gitlink agreement, lock and toolchain digests, declared Rust versions,
exact Git dependency pins, contract-file digests, and the complete paginated public GitHub Release
projection. Authenticated draft releases are excluded so caller privileges do not change that
public projection. It never treats cached tracking refs or local tags as current remote evidence.
It brackets collection with matching live HEAD/tag and public-release projections and performs
clean/branch/commit/tree/origin checks both before and after local reads to reject ordinary
concurrent changes. Lock/toolchain/contract hashes and Cargo manifest projections are read from the
recorded `HEAD` tree, so sparse checkouts, symlink targets, and `assume-unchanged` worktree edits
cannot diverge those details from `tree_sha`. The paired checks cannot make several repositories
and remote APIs globally atomic or close a mutation immediately after the final check, so
collection still requires quiescent clones and records an observed cut rather than a transaction.
Collection time is stored in a separate envelope and therefore does not alter the snapshot digest.
Exactly `pid-rs` is `claimed_core`; downstream repositories are `not_claimed`.

The checked `audit/evidence/repository-snapshot.json` is the exact historical collector-v1 cut.
V1 used cached `origin/HEAD` and local tag refs; its digest is pinned and accepted only for
validation, never as newly collected live-remote evidence. Its command log, envelope, sidecar, and
human rendering remain the original v1 provenance. A v2 collection intentionally cannot compare
byte-for-byte equal to that v1 body.

```bash
scripts/collect-repository-snapshot.py \
  --validate audit/evidence/repository-snapshot.json
scripts/collect-repository-snapshot.py \
  --workspace /path/to/parent-containing-five-clean-clones \
  --output-dir /tmp/pid-rs-repository-snapshot-v2
scripts/check-repository-snapshot-self-test.sh
```

`--skip-github` is a test-only, explicit opt-in. A v2 body with skipped release state is rejected
by normal validation; validating such a fixture requires supplying `--skip-github` again. Release
evidence must omit that flag and contain the complete queried projection.

The self-test proves unchanged v2 reruns are byte-identical and rejects a dirty checkout, URL
rewriting, a stale tracking ref after the live origin advances, non-commit remote tags, a submodule
working tree that differs from its gitlink, abbreviated identities, incomplete cross-repository
checks (including omitted dependency pins and a misbound Prisoma gitlink), incorrect core claims,
unknown schema fields, stale release-projection hashes, unsorted/paginated/duplicate release inputs,
draft leakage, concurrent checkout and live-origin mutations, mismatched repository URLs, and
inconsistent head tags; it also proves a concealed worktree edit cannot perturb a `HEAD`-bound file
projection.

## Handoff-intake check

`check-handoff-intake.py` validates the canonical, SHA-256-bound record of the complete external
master handoff read at the 0.9 audit cut. The record preserves package hashes, read counts, the
159-task/3,180-open-lens state, defects found in the supplied process and oracle material, the
requested 0.9/no-DOI disposition, and work that still requires independent humans. It explicitly
cannot turn external review input into completion or signoff evidence.

```bash
scripts/check-handoff-intake.py
scripts/check-handoff-intake-self-test.py
```

The checker binds the complete canonical JSON digest, all six package identities, both package
manifest identities, the PID ledger identity, and the frozen repository commit. The self-test
recomputes sidecars after mutating each identity and proves those substitutions still fail.

## Release-state and version-coherence checks

`check-release-state.sh` enforces truthful public metadata across candidate, GitHub-only review,
finalized registry-source, and annotated-tag states. Candidate mode rejects a release date, final
tag, present-tense registry claim, or qualified downstream-integration claim. `review-source`
accepts only exact version 0.9.0 with coherent CFF/changelog dates, the exact GitHub-only
source-review wording, explicit crates.io/PyPI non-publication, no 1.x compatibility promise,
and no top-level software DOI or Zenodo identifier. It works in an extracted source archive without
`.git`; `review-tagged` reads the exact tag tree and additionally requires a directly annotated,
unsigned tag whose internal name matches the requested ref.

`final-source` and `tagged` retain the separately qualified registry-release contract. The former
works in an extracted source archive; the latter reads and verifies the annotated tag tree.
`check-version-coherence.sh` supplies the corresponding candidate, review-source, review-tagged,
final-source, and legacy one-argument tagged modes, adding locked workspace/package/dependency
coherence and exact sole-author checks across Cargo, CFF, and Python metadata. Release references
and workspace versions use exact SemVer numeric components (no leading zeroes), source modes reject
symlinked authoritative inputs, and the selector infers a local tag only from a clean worktree.

At the deliberate candidate-to-review transition, both `README.md` and `RELEASE_NOTES.md` must
contain these exact statements (Markdown emphasis may wrap the status statement without changing
its text):

```text
Release status: GITHUB-ONLY SOURCE-REVIEW PRERELEASE.
Distribution is GitHub-only: crates.io and PyPI are not published for this 0.9.0 review prerelease.
This 0.9.0 review prerelease makes no 1.x compatibility promise.
```

```bash
scripts/check-release-state.sh candidate
scripts/check-release-state.sh review-source v0.9.0
scripts/check-release-state.sh review-tagged v0.9.0
scripts/check-release-state.sh final-source v1.0.0
scripts/check-release-state.sh tagged v1.0.0

scripts/check-version-coherence.sh
scripts/check-version-coherence.sh review-source v0.9.0
scripts/check-version-coherence.sh review-tagged v0.9.0
scripts/check-version-coherence.sh final-source v1.0.0
scripts/check-version-coherence.sh v1.0.0

scripts/check-release-state-self-test.sh
```

The self-test proves all five states, including Git-free review/final source archives and exact
annotated review/final tags. It then injects candidate publication claims; review date, wording,
registry, compatibility, version, DOI, Zenodo, and multi-author defects; lightweight, nested,
misnamed, and signed tags; and final-source/tagged date mismatches, proving each is rejected.
Its temporary repository copies the current non-ignored tracked and untracked working set while
respecting pending deletions, so an evidence addition can be checked before it is committed. Every
fixture Git operation uses a minimal environment with external routing, configuration, attributes,
replacement/graft overlays, hooks, and signing disabled.

The manual `review-release.yml` workflow accepts only `v0.9.0` at the exact dispatch-time `main`
commit. Immediately before dispatch, an administrator must query GitHub's repository settings API,
confirm that `GET /repos/sepahead/pid-rs/immutable-releases` returns `enabled: true`, and supply the
exact `immutability_preflight=ENABLED` acknowledgement. The standard workflow `GITHUB_TOKEN` cannot
repeat that Administration-read query, so this is an explicit out-of-band trust boundary: an
administrator must not disable immutability between the check and publication. The acknowledgement,
exact CI run attempt, generating workflow attempt, release name, and release-notes digest are bound
into the checksummed provenance asset. Publication downloads the exact Actions artifact ID and
digest from an attempt-qualified artifact name. The name prevents a rerun from using the same
artifact name. Publication rechecks the remote annotated-tag object and peeled commit before release
mutation, atomically republishes the exact name/body while making the draft public, and verifies the
automatic immutable-release attestation. If the published release unexpectedly remains mutable,
the same publication step and its exit trap attempt to delete that release before failing; an
abrupt runner or network loss can still prevent cleanup.

A retry after publication does not compare the earlier, attempt-specific provenance bytes with a
new workflow attempt. Instead it downloads the immutable release's exact six-asset set, regenerates
both checksum manifests, compares the deterministic source archive and scope records with the
tagged source, and validates every release/provenance identity field. The provenance-named original
attempt must be a strictly earlier attempt of the same workflow run; GitHub's Actions API must show
the repository owner as both actor and triggering actor and must show exactly one publication job
whose authorization, preflight, draft creation, byte verification, and publication steps each
succeeded. The provenance-named CI run attempt is independently required to be the successful tag
push run for the same commit. These server-side lineage checks prevent a writer-planted immutable release
with merely self-consistent assets from being accepted. Once a release has been observed
immutable, verification is read-only and never attempts release deletion; mutable cleanup belongs
only to the conditional publication step that created the draft.

## `generate-csxpid-reference.py`

Regenerates the machine-readable continuous-SxPID cross-validation fixture used by the
`pid-core` bivariate and trivariate estimator tests. The upstream implementation is the public
package linked by Ehrlich et al. (2024), pinned to commit
`7bb984611a422cf7944ece68993fe3a27e2eadec`. The script rejects a different or dirty checkout and
an unpinned Python environment before importing upstream code.

```bash
git clone https://gitlab.gwdg.de/wibral/continuouspidestimator.git /tmp/continuouspidestimator
git -C /tmp/continuouspidestimator checkout --detach 7bb984611a422cf7944ece68993fe3a27e2eadec

uv venv --python 3.10 /tmp/csxpid-venv
uv pip install --python /tmp/csxpid-venv/bin/python \
  numpy==1.23.1 scipy==1.8.1 mpmath==1.2.1 setuptools==63.2.0

/tmp/csxpid-venv/bin/python scripts/generate-csxpid-reference.py \
  --csxpid-checkout /tmp/continuouspidestimator
/tmp/csxpid-venv/bin/python scripts/generate-csxpid-reference.py \
  --csxpid-checkout /tmp/continuouspidestimator --check
```

The tracked fixture contains the complete deterministic inputs, upstream estimates in bits, their
conversion to pid-rs's nats, the backend and environment pins, and the upstream source revision.
Its `.sha256` sidecar covers the complete JSON artifact; the current digest is
`d952e742879cb83bcdd2c46b779a9b90d9ee0729917a0fb312ad8d1918a40536`.

## `verify-package-archives.sh`

Builds and tests the exact `pid-runlog` and `pid-core` Cargo package archives without publishing
anything. This closes the initial-release dependency-order gap: before `pid-runlog 0.9.0` exists
on crates.io, ordinary `cargo package -p pid-core` refuses to resolve it. The script instead
creates a temporary local registry from the checked-in lockfile, seeds that registry with the
freshly verified `pid-runlog` archive, runs Cargo's normal `pid-core` package verification, then
unpacks the exact core archive and compiles every shipped target with every feature, locked and
offline. It also proves that the canonical workspace generator is absent from the extracted
layout, executes the exact archive-context snapshot test, and requires Cargo to report exactly
that one named test as passing. The test's `.cargo_vcs_info.json` path check is package-layout
context only; neither the marker nor this local replay authenticates an archive or establishes
provenance.

It requires the pinned registry helper used by CI:

```bash
cargo install cargo-local-registry --locked --version 0.2.12
scripts/verify-package-archives.sh
```

The temporary registry is deleted on exit. There is no upload.
The test requires a Git checkout. An exported source archive can lack
the package marker and must fail that part of the test.

The [registry entry](https://crates.io/crates/pid-core) belongs to a
control library. The [final workflow](../.github/workflows/release.yml)
refuses publication before checkout. The release self-test checks both
documentation links, the first step, its exit status and the dependency
order. It rejects four changes. The test for a simulated version 1.0
checks metadata only. The ordinary `pid-runlog` dry run and local archive
tests still run. A real release needs a
[separate naming and migration review](../RELEASE_REPRODUCTION.md#reserved-later-registry-qualification).

## `repin-pidrs.sh`

Bumps `prisoma`'s `pid-rs` git submodule to a target **pid-rs tag** and refreshes
`prisoma`'s root `Cargo.lock` so the `pid-core` / `pid-runlog` path-deps re-resolve to the
new version. It stages the gitlink (`git add pid-rs`) and the refreshed lock, then prints a
suggested commit — it does **not** commit or push.

```bash
# Pin prisoma's pid-rs submodule to tag v0.9.0 (sibling prisoma layout, auto-detected):
scripts/repin-pidrs.sh v0.9.0

# Or point at an explicit prisoma checkout:
scripts/repin-pidrs.sh v0.9.0 /path/to/prisoma
```

**Why an explicit fetch + checkout, never `git submodule update --remote`:** `prisoma`'s
`pid-rs` submodule history *diverged* from canonical `sepahead/pid-rs` — the prior pin was
not an ancestor of canonical `main`. `git submodule update --remote` resolves the branch tip
recorded in `.gitmodules` and fast-forwards; with a diverged history that either fails or
lands on the wrong commit. Instead the script requires the canonical public HTTPS origin in both
the submodule and `.gitmodules`, queries the live tag object and peeled commit, rejects
lightweight, indirect, signed, or locally substituted tags, fetches only that object into a
temporary ref, and checks out the verified commit. It also refuses to mix pre-existing submodule,
gitlink, or root-lockfile changes into the operation. The pin is therefore independent of cached
local tags and mutable tracking refs, regardless of ancestry.

The lock refresh prefers `cargo update -p pid-core -p pid-runlog`, falling back to a plain
`cargo check` (never `--locked`, which would refuse a stale-by-design lock after a bump). Before
reporting success it verifies that the root lock contains exactly one `pid-core` and one
`pid-runlog` entry and that both equal the version encoded by the verified tag; a successful cargo
command that leaves the lock stale is therefore rejected.
`scripts/repin-pidrs-self-test.sh` exercises canonical/resolved remote identity, committed and
working-tree `.gitmodules`, dirty-state refusal, lightweight/indirect/misnamed/signed tag rejection,
tag/workspace version agreement, and stale-lock rejection without contacting or mutating a real
consumer checkout.

## License

Licensed under either of [MIT](../LICENSE-MIT) or [Apache-2.0](../LICENSE-APACHE) at your option.

The cross-toolchain figure check reads every recorded count, rejection and SVG digest for the categorical count-order charts. It renders each verified SVG again with the installed renderer and compares the two PDF files byte for byte. It checks the issued PDF by digest and compares its page size and searchable labels with the local render. The exact publication check also compares the native PDF bytes with the original print. [Figure comparison](check-categorical-figure-replay.py)

## Check a diagnostic and its files

On a system with Unix pipes, run `just smoke` from the project root.
The [executable check](check-exp0-outputs.py) uses Cargo's messages to
locate both binaries. It runs the one-seed diagnostic with the locked
dependencies, checks the printed verdict against its counts and compares
the recorded file name and digest with the original. It requests all three
companion files twice. It then changes and removes the original in a
private directory. The log still validates. The separate file check fails.
The test also requires 15 refusals from the producer. These include a
closed output pipe and all three reserved names. It checks refusal of a
legacy collision before the replay program writes any companion file.
The [review](../audit/evidence/verification-and-packages-2026-12-30.md#what-a-successful-command-means)
distinguishes command success, valid records and scientific results.

```sh
python3 -I -S -B scripts/check-exp0-outputs.py
python3 -O -I -S -B scripts/check-exp0-outputs.py --release
```

## Reader guide

Use the [reproduction guide](../reading/reproduction.md) for both mathematical guides, their figures, the historical inputs and the verified
page numbering. A web chapter and its printed pages use one input.
Rebuild the chapters with `python3 -IBS scripts/reader_pages.py --write`.
Check each changed drawing with its measurements. Then check the large views,
captions and equations in both light and dark themes. Do not edit the
generated text to fix an error in the scientific source.

From the repository root, stage each finished path by name. Use the same
Pandoc and pypdf as the [publication check](check-publication-links.py).
The [guide check](check-reader-guide.py) reads the staged documents and
requires their working copies to match. It accepts actual links in the root
[README](../README.md) or its [index](../READING_INDEX.md). It checks each
source and printed report on one row using the registered build inputs.
Update the reader, topic register, image sources, images, checks and review
together. The [workflow](../.github/workflows/reader-guide.yml) runs these checks.

The [reader table](../audit/research/result-map/APPLICATIONS.md) covers
21 decisions in this edition. The [register](../audit/research/result-map/applications.json)
supplies the ten ranked applications first, then the remaining eleven.
Check the words, numbers, costs and source data before updating a row
digest. The digest covers the UTF-8 bytes of one line without its line
ending. The script checks order, rank numbers and wording separately.
Each of the ten ranks has a visible link to its explanation. The first
three also have opening links. For each explanation include its heading
and the blank line before the next heading when computing the digest.
For a statement's starting point, hash just that line. Check which
definition supplies the starting point and what remains to be proved.
The script checks the opening, the method and software limits, and
the purpose of the extensions. It cannot validate the science behind
a row. The 110 controls include a changed win count, two exchanged
cases, a wrong method and a missing software warning. They also
test a change from half a count to one count, a stronger sign
claim and a hidden explanation of how a test gets its answer.

The [reader](check-reader-guide.py) compares the three visible answers
in each row with `answers` in the register. Use `PID` for the question
about partial information decomposition. Use `MGW` for the role of
Makkeh, Gutknecht and Wibral's categorical definition. Use `pid-rs`
for the specific mathematical, statistical or software contribution.
The `contribution` field retains the short classification from the
earlier register. The text of each answer includes the visible link
labels. The statement destinations and row bytes have separate checks.
Read the [contribution review](../audit/evidence/application-contributions-2027-01-01.md)
before changing these fields.

The [application calculation](../audit/research/result-map/attribution.py)
checks ten examples from sixteen retained inputs. It compares exact
counts and products where possible. It also checks some rounded numerical
results. The controls include altered input bytes and changes to individual
values after reading the correct bytes. A new measurement, model fit or
proof replay needs its own study command. For a separate, slower
comparison, run `python3 -I -S -B audit/research/result-map/attribution.py --products`
and repeat with `-O`. It tests all 930 cumulative products using a
second ordering calculation. It builds all permitted match rules
before reading the group numbers. Both commands check the four-row
overlap example, 49 changes to tables, groups and products, and a
pair of errors that cancel in the total. The [label review](../audit/evidence/workflow-reference-checks-2027-01-01.md)
explains why this matters. The separate [enumeration](../audit/research/result-map/attribution_tables.py)
checks every binary table with two or three inputs and one to three rows.
The hosted reader specifies all three commands. It also checks
the [small channel cases](../audit/research/result-map/sequence_check.py)
and the [224 original settings](../audit/research/result-map/training_grid.py).
The first of these two uses constructed examples. [Replaying the
recordings](../audit/research/partition-agreement/README.md) needs the
separate archive. The second uses the stored teaching episodes.
It fits the original rules and checks all choices. It cannot certify
performance in feedback. The longer calculation with `--products`
checks the 18 study tables. The enumeration checks 1,132 small tables.
It also checks the [340 implications and counterexamples](../audit/evidence/workflow-reference-checks-2027-01-01.md#what-ran).
The command without arguments tests the reasons, the group order,
the complete products and [the saved list](../audit/research/result-map/match-implications.tsv).
The option `--reasons` writes a fresh list only. The first valid
choice need not be the only one.

The [review of the two rankings](../audit/research/result-map/DEPENDENCIES.md)
describes the arrows checked by `reliance.py`. The [room forecast](../audit/research/result-map/ROOM-FORECAST.md)
uses a different added count from the office forecast. The test
reconstructs both choices on all the room rows. These two commands
also run in both Python modes. The [workflow check](check-study-clients.py)
checks the exact instructions, 27 direct Lean imports and 45 adverse
changes. Only the run log shows whether a hosted command ran.

```bash
for opt in '' -O; do
  python3 $opt -I -B scripts/check-reader-guide.py --self-test || exit 1
  python3 $opt -I -S -B scripts/reader_pages.py --check || exit 1
  python3 $opt -I -S -B scripts/check-markdown-math.py || exit 1
  python3 $opt -I -S -B scripts/check-markdown-math-self-test.py || exit 1
  python3 $opt -I -S -B scripts/check-reader-examples.py || exit 1
  python3 $opt -I -S -B audit/research/result-map/check.py --self-test || exit 1
  python3 $opt -I -S -B audit/research/result-map/counts.py --self-test || exit 1
  python3 $opt -I -S -B audit/research/result-map/attribution.py --self-test || exit 1
  python3 $opt -I -S -B audit/research/result-map/attribution_tables.py || exit 1
  python3 $opt -I -S -B audit/research/result-map/attribution.py --products || exit 1
  python3 $opt -I -S -B audit/research/result-map/sequence_check.py --self-test || exit 1
  python3 $opt -I -S -B audit/research/result-map/training_grid.py --self-test || exit 1
  python3 $opt -I -S -B audit/research/result-map/reliance.py --self-test || exit 1
  python3 $opt -I -S -B audit/research/result-map/room_rule.py --self-test || exit 1
  python3 $opt -I -S -B audit/research/statement-proofs/records.py --self-test || exit 1
  python3 $opt -I -S -B audit/research/recorded-imaging/printed.py || exit 1
  python3 $opt -I -S -B audit/research/result-map/guide.py || exit 1
  python3 $opt -I -S -B audit/research/result-map/register.py || exit 1
  python3 $opt -I -S -B audit/research/result-map/articles.py || exit 1
  python3 $opt -I -S -B audit/research/symmetric-response/check.py || exit 1
  python3 $opt -I -S -B audit/research/symmetric-response/replay.py --read-only || exit 1
  python3 $opt -I -S -B scripts/check-reader-rust.py || exit 1
  python3 $opt -I -S -B scripts/check-study-clients.py || exit 1
done
```

The [study check](check-study-clients.py) reads the recorded tables.
It first checks the workflow and the six magnetic resonance imaging programs.
It compares eight drawings, builds each Rust client in debug and release
mode and checks the answers, including the reported numerical errors.
Each child tests its unrounded differences. The parent tests the printed
maximum against the same limit. The older source checks stopped before the
studies ran. The [failure and correction](../audit/evidence/verification-and-packages-2026-12-30.md)
list the affected revisions and the separate repeats. No recording, scanner
acquisition, solver or Lean kernel runs in this command.

The [recount](../audit/research/result-map/counts.py) checks the selected titles,
evidence labels, PDF inventory, named Lean records and two solver input lists.
Rebuild each proof from its [own study](../audit/research/result-map/README.md#how-to-count-the-results)
before reporting a fresh verification. The recount gives no proof credit.
The [response study](../audit/research/symmetric-response/README.md#repeat-the-checks)
gives the commands for the compiled comparisons and the two supplementary
stock Lean replays. The read-only path above checks the records only.
The [guide reader](build-current-mathematical-results-guide.py) compares
all 330 pages and the source and printed link destinations.
[Check the four complete articles](../audit/research/result-map/articles.py)
against pages 246–330. The two-world comparison uses one setting per row,
four settings per table. [Repeat the exact room calculation](../audit/research/result-map/ROOM.md)
and [the simulation and recording checks](../audit/research/wrist-command/REPLAY.md#repeat-the-two-world-comparison)
separately. Two versions
of Poppler place the same text in different orders on three pages.
The [current review](../audit/evidence/feedback-and-room-2026-12-29.md),
[the application review](../audit/research/result-map/APPLICATIONS.md), the
[245-page reading](../audit/evidence/web-and-print-2026-12-27.md) and the
[240-page reading](../audit/evidence/guide-extraction-2026-12-27.md) each
apply to one PDF digest. A new reading needs a separate review of the
printed text and any affected equations. Reordering every page or
ignoring a misplaced mathematical operator can conceal an error.

Run the [publication checks](current_guide.py) after the last update of the
current Lean freeze file. A late change to that file invalidated a previous
edition even though the report text had stayed the same.

The [Rust check](check-reader-rust.py) builds in a new directory. It uses
[Cargo's artifact messages](https://doc.rust-lang.org/cargo/reference/external-tools.html#compiler-messages)
to locate the library and dependencies. See the [common build check](pid_core_build.py).
The staged and working root README must agree. Each of the three reviewed
programs must match its recorded text, compile and run at its actual line.
After editing a program, first review the inputs, assertions and expected
result. Test the changed example before recording its new digest. Keep
the three runtime failures and broken import as separate controls.
After checking changes to the [guide inputs](../audit/formal/latex/mathematical-results-guide-current/edition.json),
run the two checks below before the final source-state step. Use a host with
the registered publication tools for the second command.

```sh
python3 -I -S -B scripts/build-current-mathematical-results-guide.py --check-committed
python3 -I -S -B scripts/build-current-mathematical-results-guide.py --check
```

Require three passed examples and none ignored. Also run the publication, release, method and
source checks for the change. Read the actual text and compare it with the
primary sources. The [review record](../audit/evidence/reader-guide-2026-12-20.md)
explains the scope. A valid link can still lead to an unsuitable conclusion.

## Did the Python test actually present a usable cache?

The two-source claim and the historical phase self-tests now compare
the direct file and the directory that contains it. The direct file
must ignore a compiled cache. The directory must read it. Both calls
must complete. See the [failure, commands and adverse tests](../audit/evidence/adjacent-cache-2027-01-01.md).
The registered CPython formats in these two tests cover 3.11 to 3.15.
Keep separate version limits for the other tools.

## Which code and which history?

A package version cannot identify the code at a later commit.
Check [what changed in the Rust interface](../MIGRATION.md#same-version-different-source)
and the [limits of each check](../audit/evidence/interface-and-merge-checks-2026-12-31.md).
Use a full Git checkout with the tags and history. Work at the root on
a fixed tree. The history checks use the commits reachable from the
fetched refs. Commit the intended changes before relying on the result.

For the Rust check use Python 3.11 or later, Rust 1.98.0 and
`cargo-semver-checks` 0.49.0. This program compares the declarations
that Rust exposes to other programs. A failure can indicate that an old
caller no longer compiles. The checker uses a fresh target directory.
Use a writable temporary directory outside ignored repository paths.
Leave the registry and network available for the tool's temporary
dependency resolution. This step does not use a copy of the workspace
lock file for those temporary clients.

```sh
set -eu
export RUSTUP_TOOLCHAIN=1.98.0
cargo install cargo-semver-checks --locked --version 0.49.0
for mode in IBS OIBS
do
  python3 -"$mode" scripts/check-interface-attempts.py
  python3 -"$mode" scripts/check-rust-interface.py
done
```

Require 223 distinct passing rules for each of the three combinations
of library and features. The actual dependency files must identify the
intended source and feature selection. The tag `v0.9.0` supplies a
separate test. The tool must report the removal of one structure and
three fields. The earlier major-change setting selects zero rules.
The reader must reject it. These checks complement the ten
[declaration snapshots](check-public-api-snapshots.sh).

Use [Gitleaks 8.30.1](https://github.com/gitleaks/gitleaks/releases/tag/v8.30.1).
Run the controls alone to test the command on a small history. Add
`--scan` to repeat the historical comparison and scan the fetched refs.
The command below does both in each Python mode.

```sh
set -eu
for mode in IBS OIBS
do
  python3 -"$mode" scripts/check-guide-artifact-checksum-scan.py --scanner "$(command -v gitleaks)"
  python3 -"$mode" scripts/check-history-scan.py --scanner "$(command -v gitleaks)" --scan
done
```

If a real scan fails, reproduce it locally with redaction. Restrict
access to the output and follow [the security policy](../SECURITY.md).
A change to one of the checked public files needs a new review. A new
match alone does not establish that the text is confidential.

### Python syntax in the Lean archive checks

The [earlier controls](check-lean-toolchain-custody-self-test.py)
use Python 3.11 or later with `-I -S -B`. Python 3.15 records whether
an import has a `lazy` modifier. The earlier parser had no such field.
The [new tests](check-custody-imports.py) require 3.15 syntax. Use
ordinary and optimized Python. They leave the source under test
unchanged and check both altered forms in memory.

```sh
set -eu
for mode in IBS OIBS
do
  python3.15 -"$mode" scripts/check-lean-toolchain-custody-self-test.py
  python3.15 -"$mode" scripts/check-custody-imports.py
done
```

For the **separate archive check** use the recorded macOS arm64 release,
an absolute path `ARCHIVE` to its original compressed file and an absolute
path `ZSTD` to the decompressor. The file name, size and digest are in
[the metadata](../audit/formal/lean/toolchain-release-v4.32.2.json).
The command extracts and runs the reviewed binaries. Keep each result
outside the checkout. The result includes local file names.

```sh
set -eu
umask 077
mkdir "$OUT"
for mode in IBS OIBS
do
  python3 -"$mode" scripts/check-lean-toolchain-custody.py \
    --platform darwin-aarch64 --archive "$ARCHIVE" --zstd "$ZSTD" \
    > "$OUT/$mode.json" 2> "$OUT/$mode.err"
  test ! -s "$OUT/$mode.err"
done
```

Check both results for the archive digest before and after execution,
equal extracted files, three compilations and three fresh kernel replays.
Keep the printed qualification limits. This local command does not create
a published receipt or validate results made with other Lean versions.
