# Proposed pid-rs 1.0 implementation and evidence record (under 0.9 review)

[The registry release is blocked](RELEASE_REPRODUCTION.md#reserved-later-registry-qualification).
Another library owns the name `pid-core`. An archive test can establish that
a package builds locally. It cannot establish the right to publish that package.

This record maps the proposed 1.0 implementation, published first as a 0.9 review surface, against
the current adversarial handoff frozen at
`85b3d3e463cad77e4fd36c434dfe1633e2420825`. The exact package identities, complete read scope,
159-task/open-lens state, detected handoff defects, user-requested 0.9 override, and residual
external blockers are recorded in `audit/evidence/handoff-intake.json`. That intake is external
review input, not completion evidence: every supplied task and all 3,180 lens entries arrived
OPEN, and several requirements require independent humans or secret custody that the
implementation process cannot self-certify. For an eventual qualified registry or 1.0 release,
the tagged tree, CI run, release workflow, artifacts, and independent reproduction report would
be the authoritative completion evidence. Source changes alone do not close a runtime or
external-publication requirement. **No 1.0 tag, registry publication, qualified final GitHub
Release, or other final-release action is claimed by this document.** Independent review and all
1.0 tag-specific evidence remain pending until a maintainer explicitly starts that process.

The checked repository snapshot is an exact, digest-pinned collector-v1 historical cut. Its
command log shows cached `origin/HEAD` and local-tag collection, so it is identity/cleanliness
evidence for that recorded cut, not proof of then-live remote refs. Collector v2 now queries remote
HEAD and tags live and uses a distinct schema/collector revision; no v2 result is represented as
byte-identical to the retained v1 evidence.

Release author and maintainer: **Sepehr Mahmoudian**.

**“New in pid-rs” means implementation, API, composition, diagnostic, or engineering work new to
this repository; it is not a claim of scientific novelty.** The current source tree records the
method/paper/code boundary in [`method-catalog.json`](method-catalog.json) and renders it in
[`METHODS.md`](METHODS.md). These files distinguish paper-defined methods, paper-derived
compositions, project-defined diagnostics/infrastructure, external reference code, and explicit
non-implementations. Their coherence check is:

```text
python3 scripts/check-method-catalog.py
python3 scripts/check-ecosystem-capabilities.py
python3 scripts/check-ecosystem-capabilities-self-test.py
```

The ecosystem checker validates a closed projection of the method, assurance, release-scope, and
historical consumer-snapshot authorities. It keeps every consumer integration at `not_claimed` and
rejects unsupported evidence escalation. Its output is not current consumer-state evidence or an
integration, compatibility, qualification, operational-validation, or application-validity claim.
It classifies pid-rs as a standalone, protocol-neutral library and tooling project, not an NCP
peer, provider, or consumer, and assigns it no NCP role receipt.

This is not the 0.9 publication manifest and does not claim that 1.0 is approved. It is retained so
reviewers can comment against exact proposed requirements and evidence.

The published 0.9 source-review prerelease is a GitHub-only source prerelease containing the tagged
source, proposed scope records, `REVIEW_RELEASE_PROVENANCE.txt`, and checksum manifests. It does not
publish crates, wheels, binaries, SBOMs, separate build-provenance attestations, docs.rs
documentation, a software DOI, or a Zenodo record. GitHub release immutability automatically
generates a signed release attestation for the tag, commit, and six attached files; that integrity
record is not independent scientific review. Earlier release commits remain reachable through
immutable changelog links after obsolete tag refs were retired. Consequently, 0.9 review does not
close the registry, artifact, independent-signoff, or
1.0 approval requirements below.

## Release boundary

- The proposed stable/experimental/unsupported table is prominent in `README.md` and repeated in
  `KNOWN_LIMITATIONS.md`.
- `pid-core` has empty default features and explicit default-off research features. Full
  mixed-dimensional continuous PID3 is compile-time gated.
- A prospective ordinary Python wheel exposes the stable module; experimental bindings require a
  separately requested build feature/namespace. No wheel is published for the 0.9 source review.
- Publication-facing continuous use is report-first and records support, configuration,
  provenance, diagnostics, warnings, revision identity, and resource estimates.

## Objective evidence map

| Audit item | Repository evidence | External/tag evidence required before approval |
|---|---|---|
| P0-01/03/04/05 stable scope and quarantine | `crates/pid-core/Cargo.toml`, `src/lib.rs`, default/no-default docs tests, Python import tests | Package/wheel symbol inspection |
| P0-02 shell ties | k=2 rejection, positive-shell ambiguity, independent unique-shell oracle, serial/parallel feature runs, 1/2/3/4/available-thread exact-identity fixtures, and `public_configs_shells` fuzz target | Cross-platform CI result |
| P0-06 quantization | fitted quantizer; finite in-range nondecreasing edges across ordinary, extreme, constant, signed-zero, adjacent, and narrow ranges; nominal/map-reachable/observed label and joint-cell diagnostics; three domain-separated training-input/transform-input/categorical-output hashes; immutable Python labels; held-out tests | Rust/Python fixture parity, including noncontiguous reachable labels and cardinality overflow |
| P0-07 reports | stable KSG report (including unclamped signed estimate and the backend actually selected) and typed Python result | Serialized golden fixture |
| P0-08/09 resources | `ResourceBudget`/preflight APIs, fallible estimator/pipeline/run-log allocations, Standardizer aggregate peak accounting, parallel stack/concurrent-resample accounting, solver quarantine, and boundary fuzzing | Fuzz/coverage CI result |
| P0-10 run log | bounded streaming and decoded-event APIs, typed schema/hash IDs, crash-safe atomic replacement, file sync on all desktop targets, and parent-directory sync on Unix | Cross-platform crash/golden migration tests; Windows power-loss limitation acknowledged |
| P0-11 Python | typed outputs/stubs, owned inputs before GIL release, cooperative core cancellation, signal polling, structured exceptions, and no-orphan worker test | Wheel matrix and cross-platform cancellation/mutation results |
| P0-12 advisory | nalgebra 0.35/simba 0.10, empty cargo-deny ignore list | cargo-deny run with exact lockfile |
| P0-13 CI | `.github/workflows/ci.yml` plus `scripts/verify-package-archives.sh`, which locally seeds the exact packaged `pid-runlog`, performs Cargo's normal `pid-core` package verification, and compiles every target/all features from the exact unpacked core archive while locked/offline | Successful qualification CI URL; true crates.io dry run remains release-sequenced and is not part of 0.9 |
| P0-14 release | `.github/workflows/release.yml`, checksums/SBOM/attestation policy, reserved for a later registry qualification | Successful protected-environment workflow URL; not claimed by 0.9 |
| P0-15 known failures | explicit known-failure tests, including deterministic invalid-null AR(1) type-I inflation, and `KNOWN_LIMITATIONS.md` | Exact test output/fixture hashes |
| P0-16 reproduction | `RELEASE_REPRODUCTION.md` | Independent signed report and environment hashes for a later qualified release; not claimed by 0.9 |
| Method provenance | `method-catalog.json`, generated `METHODS.md`, source markers, and `scripts/check-method-catalog.py` | Literature correctness and any scientific-novelty judgment remain subject to independent scholarly review |
| Historical ecosystem projection | `ecosystem-capabilities.json`, generated `ECOSYSTEM_CAPABILITIES.md`, closed schema, reviewed semantic/evidence/authority projection binding, checker, and 76-mutation self-test | Current consumer integration, compatibility, qualification, operational validation, and application validity remain unclaimed; pid-rs is not an NCP role subject |

## Intentional signed-tag deviation

The audit specification proposed a signed `v1.0.0` tag. The repository’s controlling operational
policy forbids signing commits or tags and sets `tag.gpgsign=false`. Any eventual qualified release
therefore uses an **unsigned annotated protected tag**, verifies its exact peeled commit, produces
SHA-256/SHA-512 manifests, and requests GitHub OIDC build-provenance attestations for qualified
artifacts. This deviation is visible in the README, security policy, release notes, reproduction
guide, and workflow; it must not be represented as a cryptographically signed Git tag. The 0.9
source prerelease has checksum manifests and GitHub's automatic immutable-release attestation, but
no separate build-provenance attestation claim.

## Later registry approval rule (not the 0.9 prerelease)

The protected `release` environment is used twice. On the first approval, the independent human
reviewer certifies that:

1. every job in the tag’s complete CI matrix passed at the exact peeled commit;
2. the workflow-created source archive was reproduced using the lockfile;
3. analytic, empirical, known-failure, Rust/Python parity, and artifact-install fixtures passed;
4. the externally hosted report, detached signature, public-key fingerprint, and hashes configured
   on the environment are theirs and name this exact tag/commit/lockfile; and
5. publishing the byte-reviewed `pid-runlog` archive as the dependency seed is approved.

After that seed makes `pid-core` package verification possible, the workflow builds and attests the
complete checksum-covered bundle. On the second approval, the reviewer supplies a detached-signed
final addendum naming the core-crate and checksum-manifest hashes and certifies that package/wheel
contents, SBOMs, provenance subjects, and registry ownership/trusted-publisher configuration were
reviewed, identify Sepehr Mahmoudian’s release, and waive no critical/high finding.

If any statement is false, do not approve the relevant environment gate and do not create the
GitHub Release.
