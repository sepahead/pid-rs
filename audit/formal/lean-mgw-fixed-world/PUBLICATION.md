# Same MGW synergy, different added information

The [standalone paper](../../evidence/mgw-fixed-world-added-information-2026-09-09.md)
and its [PDF](../../../output/pdf/mgw-fixed-world-added-information.pdf) compare two
candidate sources under one fixed probability law. Let A, B and U be mutually
independent fair bits. Hold target Y=(A,B) and baseline source A fixed. Adding U or
B gives the same signed categorical MGW synergy, log(4/3), but conditional mutual
information 0 or log 2. All values are in nats. These are assigned finite
probabilities; the calculation assumes no sampled IID data.

This is a check on the meaning of a proposed sensor-selection or training score:
equal synergy need not mean equal added Shannon information. The complete signed
decomposition preserves the difference. CMI answers the added-information question
directly; predictive benefit requires a separate task, predictor and evaluation.
The paper states the event counts, probability maps, signed atoms and CMI calculation.
Its recorded office example supplies motivation, not evidence that the finite
model describes those measurements or that this score improves a deployed system.

The defining construction is categorical shared exclusions from Makkeh, Gutknecht
and Wibral, [arXiv:2002.03356v5](https://arxiv.org/abs/2002.03356v5).
MGW already publishes signed cancellation in Section VI.C and Table III. The
repository supplies the matched comparison, its derivation, scoped formalization
and teaching figures. Scientific priority for that comparison is unestablished.
The result does not transfer to a different PID or to continuous, mixed-support
or hyperbolic observations without a separate argument.

## Formal scope

The [21-target report](../../evidence/mgw-fixed-world-added-information-2026-09-09/target-report.json),
[contract](PidMgwFixedWorld/Contract.lean), [target roster](PidMgwFixedWorld/RawTargets.lean),
[proof](PidMgwFixedWorld/Candidate.lean), [judge](PidMgwFixedWorld/Judge.lean) and
[nine-module dependency graph](SOURCE_GRAPH.json) retain the existing finite result.
The other signed-atom tables follow the written finite sums and subtractions;
they are not additional named targets.

The [evidence guide](EVIDENCE.md), [later execution record](LATER_EXECUTION.json)
and [replay description](REPLAY.md) distinguish original attempts, successor
controls and the later research replay. That replay rebuilt nine project modules
and checked them in a fresh process using the same Lean kernel. It supplies no
independent proof-checker implementation or portable public replay product.
A reusable public replay controller and fresh hosted formal qualification remain
open. This citation repair adds no formal target or proof replay.

## Citation correction and preserved sources

The paper's MGW locator and Figure 1 now use Section VI.C. The mathematical text,
values, formal graph and theorem roster are unchanged. In the figure SVG, the
complete change is one byte: `3` becomes `C` in `§VI.3 / Table III`.
The selected [figure PDF](../latex/figures/mgw-fixed-world/mgw-matched-comparison.pdf)
is 63,453 bytes, SHA-256
`7aea252a79c2b4a904c1afc84c8ca4b678402f2a68654892b04da250dac3ec1c`.
Two actual corrected vector builds agree. An original-SVG control also reproduces
the original vector PDF exactly. The two PDFs' extracted text differs only at
the locator; their geometry and five embedded font rows match. Normal, detailed
and grayscale views preserve the signs, labels and layout.

The immutable [117-entry source map](../../evidence/mgw-fixed-world-added-information-2026-09-09/source-map.json)
continues to describe the archived bytes. The current builder resolves four
original map keys through explicit preserved copies:

| Original key | Preserved copy |
|---|---|
| Paper Markdown | [Citation preimage](../../evidence/mgw-fixed-world-added-information-2026-09-09.citation-preimage-v1.md.txt) |
| Figure 1 SVG | [SVG preimage](../latex/figures/mgw-fixed-world/mgw-matched-comparison.citation-preimage-v1.svg.txt) |
| Figure 1 PDF | [PDF preimage](../latex/figures/mgw-fixed-world/mgw-matched-comparison.citation-preimage-v1.pdf.bin) |
| Publication TeX | [Authorship preimage](../latex/mgw-fixed-world/publication.authorship-preimage-v1.tex.txt) |

The other 113 keys retain direct lookups. Exact whole-source substitutions bind
the citation changes and the explicit Sepehr Mahmoudian author header and byline.
Separate artifact pins bind the old
and current figure PDFs; no bytewise PDF substitution is asserted. The builder's
finite-source record reports these distinctions and does not execute Lean.

The first citation-corrected paper build completed and produced two equal PDFs,
but its first figure still used the old section label. That output was not
selected as the new reference. The subsequent figure correction and original
control retain this negative finding without rewriting its execution outcome.
This was a citation defect, not a mathematical counterexample or a proof failure.

## Current reference and publication controls

The current [v19 input profile](../latex/mgw-fixed-world/publication-inputs-v19.json)
binds the following nine-page report. The revision is part of the identity.

| Current file | Bytes | SHA-256 |
|---|---:|---|
| [Nine-page PDF](../../../output/pdf/mgw-fixed-world-added-information.pdf) | 247,556 | `2f20d8eb73a797503ddc0fb60e51b1fa305de339515157e2c46ecaeb180fc6e4` |
| [v19 input profile](../latex/mgw-fixed-world/publication-inputs-v19.json) | 77,357 | `58b12375e7313d342cd17e71126f9ba9d464b37bf96a5e99882cdfbcedb1290f` |

The [v18 profile](../latex/mgw-fixed-world/publication-inputs-v18.json) at `8f1f9b6c` selected the same report. It used the earlier method catalog. The [diagnostic review](../../evidence/verification-and-packages-2026-12-30.md) explains the change.

At `5d3b1be3a9cffdd1db432c74f5cf1435ca1ea138` the v18 file selected the
259,008-byte predecessor with SHA-256
`497491a011c40e70ac07f869f8633d6d7cfdafa92630142fb6230b26fa14d803`.
The [v17 profile](../latex/mgw-fixed-world/publication-inputs-v17.json) retains the earlier 231,810-byte selection.
The paper names **Sepehr Mahmoudian** as author. The v17 profile binds the revised method catalog. The [v16 profile](../latex/mgw-fixed-world/publication-inputs-v16.json) binds the finite-source theorem premises in `METHODS.md` and the revised recording conditions and occupancy tie rule in the linked office report. The [v15 profile](../latex/mgw-fixed-world/publication-inputs-v15.json) bound the structural-paper citation and corrected descriptor-transfer condition in `METHODS.md`. The [v14 profile](../latex/mgw-fixed-world/publication-inputs-v14.json) recorded the distinction between FA-2 ergodic convergence and finite-sample dependence bounds. The [v13 profile](../latex/mgw-fixed-world/publication-inputs-v13.json) bound the clarification of ergodic sampling, tuple-copy targets and the binary64 denominator threshold for Shannon ratios. The [v12 input profile](../latex/mgw-fixed-world/publication-inputs-v12.json) bound the target-based Shannon arithmetic. The [v11 profile](../latex/mgw-fixed-world/publication-inputs-v11.json) bound the cited office report after its score-definition revision. Under v11, two exact builds in each Python mode reproduced the same nine-page paper. The [19 November citation record](../../evidence/statistical-method-primary-sources-2026-11-19.md) identifies the selected bytes. Profiles v1–v10 retain the earlier bindings.
The earlier citation-only PDF and its execution observations are recorded below.
The [v10 profile](../latex/mgw-fixed-world/publication-inputs-v10.json) updated the `METHODS.md` binding for the November statistical studies.
Two exact builds in each Python mode reproduced the reference. The
[November execution record](../../evidence/publication-input-profiles-2026-11-19.md) gives the
input identities, commands, controls and local scope.
The [v9 profile](../latex/mgw-fixed-world/publication-inputs-v9.json) was a dependency-only successor of the
[v8 input profile](../latex/mgw-fixed-world/publication-inputs-v8.json). It pins the
regenerated `METHODS.md` after the intrinsic-dimension provenance correction. The v8 profile was
itself a dependency-only successor of the
[v7 input profile](../latex/mgw-fixed-world/publication-inputs-v7.json): it pinned the revised
recorded-office Markdown, which this paper's source map binds. Both successors keep every PDF, TeX
and figure reference of v7. On 25 September 2026, one exact `--check` run under v8 made two fresh
builds; both reproduced the reference PDF bytes above. That run is local execution evidence only.
The [September execution record](../../evidence/cross-implementation-reverification-2026-09-26/results/publication-profile-rebuilds.txt)
records separate local exact and control runs for v9.
The v7 profile recorded focused authorship review. Its retained observation note
still names v6 and concerns predecessor evidence; it grants no v7 execution,
native-input recheck or new all-page visual review.

The [mainline check at commit 70c87e1](https://github.com/sepahead/pid-rs/actions/runs/35906791395/job/107336705586)
failed in the finite-MGW publication self-test. The producer required the citation
and author header together, but three negative controls expected its older
citation-only diagnostic. Two citation fixtures also omitted the author header.
The repair changes each citation component separately in the current document,
checks that the other bytes are retained, and tests missing and changed authors
separately. It preserves the producer predicate, PDF, proof sources and failed
hosted outcome. Synthetic controls do not establish native PDF reproduction or
mathematical correctness.

## Historical citation-only reproduction

The corrected containing paper has nine A4 pages and is 231,798 bytes, SHA-256
`b43e0d8902d9c919c6ab13a13c3a7c9d55ea07d3d02af1944edd0600d1801185`.
Two actual discovery builds produced these bytes. Both reproduced the unchanged
29,078-byte Pandoc body. The historical
[v4 input profile](../latex/mgw-fixed-world/publication-inputs-v4.json) bound this
observed reference; its SHA-256 is
`eadd3f7a30d51abe95351668f1ca95ad317578e8697d43888f1d76db3a49fd6d`.
The v1–v3 profiles preserve their historical observations and reference states.

The historical [v5 input profile](../latex/mgw-fixed-world/publication-inputs-v5.json)
changes only the captured `METHODS.md` identity for the permutation-null metadata correction.
The selected PDF, TeX and figure references and every other input pin are unchanged. This
profile selection supplies no new build, native-input recheck or visual-review evidence. The
artifact and execution observations retained below remain scoped to v4 and its predecessors;
they do not establish a v5 execution. Any successor execution requires its own separately
retained exact-reference checks.

All nine pages were reviewed at normal size. Pages 1 and 9 were also reviewed
at high resolution and in grayscale. The paper has 20 embedded font subsets
with Unicode mappings. The single-PDF navigation check found 32 actions and
42 destinations with no error against its declared repository inputs; it does
not establish external URL availability or the full repository link gate.
Compared with the earlier nonselected paper, layout text changes only the
locator. Raw text also adds one space after the slash on that same figure line.

A separately admitted exact run on 13 September 2026 then reproduced the
then-selected citation-only reference in two fresh builds. The actual supervised
command returned zero; its
terminal result was observed before both original 900-second deadlines. Complete
readback joined all 402 retained build records, 17 commands and 34 output streams.
Both paper PDFs and canonical bodies matched, and the selected source and public
file observations were unchanged. Independent readback confirmed these joins.
The exact run reused the earlier visual review through identical PDF bytes; it
added no proof or new page rendering.

The supervised builder took 14.21 seconds. Its peak sampled process-group memory
was 753,958,912 bytes, within the declared 4 GiB bound. The largest inner-command
sample was 778,682,368 bytes. All 20 disk samples stayed within the 2 GiB limit;
the largest was 350,776 KiB. Memory and disk samples are observations, not hard
operating-system caps. Repeated file observations are not an atomic snapshot.
The unchanged producer overwrites first-pass recorder and log files; only the
retained final files and separately captured command streams are claimed.

Use the [builder and documented commands](../../../scripts/README.md) with an
explicit canonical TeX root and a fresh work directory. Discovery retains a
candidate and diagnostics without admitting it. Exact mode rejects a pending
reference and then requires the admitted paper bytes from two fresh builds:

```text
python3 -I -S -B scripts/build-mgw-fixed-world-pdf.py --exact --check --tex-root <canonical-tex-root> --work-dir <new-build-directory>
```

The exact collection requires `PID_RS_MGW_FIXED_WORLD_TEX_ROOT`. Cross-toolchain
mode refuses with status 2 because no equivalence relation has been admitted.
The existing normal/optimized controls check declared input, archive, recorder
and command failures; synthetic producers do not establish valid PDF generation.
Source and artifact checks do not establish complete native-loader capture.
Full-paper layout, fonts and navigation require their own actual observations.
The [font notices](../../../THIRD_PARTY_NOTICES.md#finite-mgw-publication-fonts)
identify the recorded embedded subsets and retained license texts.
