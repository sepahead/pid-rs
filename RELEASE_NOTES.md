# pid-rs 0.9.0

**Release status: GITHUB-ONLY SOURCE-REVIEW PRERELEASE.**

Author and maintainer: **Sepehr Mahmoudian**.

pid-rs 0.9.0 is the first public **review release**. It exposes the deliberately narrow
default surface proposed for 1.0 so reviewers can comment. It is not a claim
that every estimator is universally valid.

Distribution is GitHub-only: crates.io and PyPI are not published for this 0.9.0 review prerelease.
This 0.9.0 review prerelease makes no 1.x compatibility promise.

This release is authored and maintained solely by Sepehr Mahmoudian. No software DOI or Zenodo
record has been assigned to 0.9.0; the top-level software DOI field intentionally remains absent.

The current [source instructions](README.md#source-use-and-registry-status)
distinguish this Git project from the unrelated controller on crates.io.
The release archive preserves the original metadata.

Stable by default:

- direct empirical categorical shared-exclusions PID for two to four sources;
- reusable fitted quantization, explicitly interpreted as PID of the quantized variables;
- Williams–Beer $I_{\min}$ as a separately named legacy comparator;
- pairwise KSG mutual-information reports using Chebyshev distance under an explicit regular continuous-law contract; and
- diagnostics, resource preflight, reproducible run logs, and stable Python result types.

Here “stable” names the proposed default module/API disposition; because this is version 0.9, the
surface may still change in response to review before 1.0.

The tagged review source keeps quantization provenance roles separate: reports identify the exact
training input, transform input, and categorical output with distinct versioned SHA-256 domains.
KSG reports name the backend actually selected rather than advertising a fallback path that does
not exist. See the migration guide for the pre-tag field-name changes.

Continuous shared exclusions/PID2, partial/full continuous PID3, hyperbolic KSG, heuristic
methods, hierarchy, and target-adaptive pipelines remain default-off experimental or research-only
features. Hyperbolic shared exclusions/PID and generic calibrated kNN bootstrap intervals remain
unsupported.

## Review distribution boundary

The 0.9.0 release is a GitHub **prerelease for source review**. Its downloadable payload is
limited to the exact source offered for review, the human- and machine-readable proposed-1.0
scope records, `REVIEW_RELEASE_PROVENANCE.txt`, and SHA-256/SHA-512 checksum manifests. `Source
review` names the prerelease's purpose, not a completed review. The later 186-row tag-file inventory
records every file as `UNASSIGNED` and `INVENTORIED_NOT_REVIEWED`. It is identity/coverage metadata
only, not evidence of completed line, model, human, formal, or scientific review. Model review is
advisory and is not independent human or institutional review. The immutable `v0.9.0` tag preserves
its original wording; this correction does not rewrite tag history. GitHub's automatically generated
source archives remain available as usual.

This prerelease does **not** publish `pid-core` or `pid-runlog` to crates.io, `pid-core-rs` to PyPI,
or 0.9.0 API documentation to docs.rs. It contains no crate archives, wheels, source distribution,
binary bundles, SBOMs, or separately generated build-provenance attestations. Use the
checksum-verified source archive or its exact peeled commit for review; do not use 0.9.0
registry-installation commands.

The MSRV is Rust 1.89. The dependency update to nalgebra 0.35/simba 0.10 removes the unmaintained
`paste` dependency and the former cargo-deny exception.

## Before upgrading or publishing a result

- Read [`MIGRATION.md`](MIGRATION.md) for source, feature, support-contract, and Python changes.
- Read [`KNOWN_LIMITATIONS.md`](KNOWN_LIMITATIONS.md) for estimator assumptions and unsupported
  regimes.
- Review [`CHANGELOG.md`](CHANGELOG.md) for all numerical and behavior changes.
- Follow [`RELEASE_REPRODUCTION.md`](RELEASE_REPRODUCTION.md) to verify the tag, source archive,
  scope records, provenance record, and checksums.

The release tag is annotated but intentionally unsigned under repository policy. Earlier
release commits remain reachable through immutable changelog links after obsolete tag refs were
retired; no earlier GitHub Releases existed. GitHub release immutability locks the review tag and
six attached files; the prerelease is not marked as the latest
production release. Immutability automatically generates a cryptographically verifiable GitHub
release attestation for the tag, commit, and assets. The heavyweight registry workflow—with package
and wheel builds, SBOMs, separate build-provenance attestations, detached human sign-off records,
protected-environment approval, and public-registry verification—is reserved for a later qualified
release and is not part of 0.9.0.
