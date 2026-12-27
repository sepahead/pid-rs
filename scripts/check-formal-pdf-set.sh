#!/usr/bin/env bash
set -euo pipefail

ROOT="$(CDPATH='' cd -- "$(dirname "${BASH_SOURCE[0]}")/.." && pwd -P)"
cd "$ROOT"
MODE="${1:---exact}"

# Kpathsea treats a double slash in a search path as a recursive-directory
# request.  Canonicalize the aggregate gate's temporary root once so an
# ambient slash-terminated TMPDIR cannot turn each TeX build into an
# unrelated recursive scan.  The explicit override exists for isolated gate
# runners and is subject to the same boundary.
FORMAL_TMP_ROOT_INPUT="${PID_RS_PDF_GATE_TMPDIR:-${TMPDIR:-/tmp}}"
if ! FORMAL_TMP_ROOT="$(CDPATH='' cd -- "$FORMAL_TMP_ROOT_INPUT" && pwd -P)"; then
  echo "formal PDF set: cannot canonicalize temporary root: $FORMAL_TMP_ROOT_INPUT" >&2
  exit 2
fi
if [[ "$FORMAL_TMP_ROOT" == "/" ]]; then
  echo "formal PDF set: refusing filesystem root as temporary root" >&2
  exit 2
fi
export TMPDIR="$FORMAL_TMP_ROOT"

if [[ "$MODE" != "--exact" && "$MODE" != "--cross-toolchain" \
    && "$MODE" != "--inventory-only" ]]; then
  echo "usage: $0 [--exact|--cross-toolchain|--inventory-only]" >&2
  exit 2
fi

STANDALONE_LATEX_PAPERS=(
  "canonical-count-tables"
  "certified-sxpid2-executable-assurance"
  "dependency-colored-sxpid-concentration"
  "ecosystem-compatibility-audit"
  "exact-log-product-sxpid2-assurance"
  "finite-alphabet-plugin-convergence"
  "formal-tool-adoption-audit"
  "foundational-shared-exclusions-pid-audit"
  "ksg-m1a-composite-v4-process"
  "ksg-m1a-composite-v5-boundary"
  "ksg-m1a-composite-v6-boundary"
  "ksg-m1a-composite-v7-boundary"
  "mathematical-problem-solving-workflow"
  "support-change-tolerant-averaged-sxpid-continuity"
  "two-source-sxpid-count-atom-bridge"
)

STANDALONE_MARKDOWN_PAPERS=(
  "angular-four-moment-radius"
  "angular-truncation-extremum"
  "angular-unit-boundary"
  "angular-quadrature-grid"
  "angular-ray-monotonicity"
  "categorical-state-token"
  "categorical-state-arrays"
  "categorical-whole-count-input"
  "categorical-counted-events"
  "categorical-count-order"
  "categorical-target-replacement"
  "independent-categorical-order"
  "categorical-decoded-inversion"
  "categorical-decoded-product-checks"
  "dendritic-stimulus-resolution"
  "categorical-agreement-and-test-size"
  "categorical-agreement-noisy-parity"
  "strict-neighbour-count-geometry"
  "categorical-third-source-budget-sharpness"
  "nested-categorical-sources"
  "signed-log-certificate-enclosure"
  "robot-wrist-slope-signs"
  "robot-wrist-copied-target"
  "mathematical-results-guide-current"
  "finite-copy-bootstrap-coverage"
  "three-source-alphabet-counts"
  "three-source-w02"
  "normalized-shannon-arithmetic"
  "three-source-six-certificate-observations"
  "three-source-supported-states"
  "two-source-synergy-bound-example"
  "embodied-sensor-utility"
  "embodied-sensor-overview"
  "cross-implementation-reverification"
  "stopped-prefix-probability"
  "fault-tolerant-shared-exclusions"
  "source-coupling-compression"
  "mathematical-results-guide"
  "finite-target-copy-mgw-synergy"
  "finite-prefix-mgw-gradient"
  "support-change-mi-cusp"
  "mgw-fixed-world-added-information"
  "numerical-assurance"
  "pid2-represented-coordinate-assurance"
  "pid-sensor-placement-and-galadriel-guide"
  "post-publication-custody-2026-09-02"
  "prefix-mgw-bias"
  "prefix-mgw-bias-summary"
  "prefix-mgw-mean"
  "recorded-office-sensors"
  "sxpid3-source-marginal-and-bounded-audit"
  "independent-label-shared-exclusions"
  "signed-motion-marginal-envelopes"
  "recorded-light-and-motion"
  "mathematical-foundations-reader"
)

STANDALONE_MARKDOWN_SOURCES=(
  "audit/research/angular-four-moment-radius/EXPOSITION.md"
  "audit/research/angular-truncation-extremum/EXPOSITION.md"
  "audit/research/angular-unit-boundary/EXPOSITION.md"
  "audit/research/angular-quadrature-grid/EXPOSITION.md"
  "audit/research/angular-ray-monotonicity/EXPOSITION.md"
  "audit/research/categorical-state-token/README.md"
  "audit/research/categorical-state-arrays/README.md"
  "audit/research/categorical-whole-count-input/README.md"
  "audit/research/categorical-counted-events/README.md"
  "audit/research/categorical-count-order/README.md"
  "audit/research/categorical-target-replacement/README.md"
  "audit/research/independent-categorical-order/README.md"
  "audit/research/categorical-decoded-inversion/README.md"
  "audit/research/categorical-decoded-product-checks/README.md"
  "audit/research/dendritic-stimulus-resolution/README.md"
  "audit/research/categorical-agreement-and-test-size/README.md"
  "audit/research/categorical-agreement-and-test-size/noisy-parity/README.md"
  "audit/research/strict-neighbour-count-geometry/README.md"
  "audit/research/categorical-third-source-budget-sharpness/EXPOSITION.md"
  "audit/research/nested-categorical-sources/EXPOSITION.md"
  "audit/research/signed-log-certificate-enclosure/EXPOSITION.md"
  "audit/research/robot-wrist-slope-signs/EXPOSITION.md"
  "audit/research/robot-wrist-copied-target/README.md"
  "audit/formal/latex/mathematical-results-guide-current/print.md.in"
  "FINITE_COPY_BOOTSTRAP_COVERAGE.md"
  "audit/research/three-source-alphabet-counts/README.md"
  "audit/research/three-source-w02/README.md"
  "audit/research/normalized-shannon-arithmetic/README.md"
  "audit/research/three-source-six-certificate-observations/README.md"
  "audit/research/three-source-supported-states/README.md"
  "audit/research/two-source-synergy-bound-example/README.md"
  "audit/research/embodied-sensor-utility/EXPOSITION.md"
  "audit/research/embodied-sensor-utility/OVERVIEW.md"
  "audit/evidence/cross-implementation-reverification-2026-09-26.md"
  "audit/formal/lean-stopped-prefix-probability/EXPOSITION.md"
  "audit/research/fault-tolerant-shared-exclusions/EXPOSITION.md"
  "audit/research/source-coupling-compression/EXPOSITION.md"
  "MATHEMATICAL_RESULTS_GUIDE_2026_09.md.in"
  "audit/evidence/finite-target-copy-mgw-synergy.md"
  "audit/research/finite-prefix-mgw-gradient/EXPOSITION.md"
  "audit/research/support-change-mi-cusp/EXPOSITION.md"
  "audit/evidence/mgw-fixed-world-added-information-2026-09-09.md"
  "NUMERICAL_ASSURANCE.md"
  "PID2_REPRESENTED_COORDINATE_ASSURANCE.md"
  "PID_SENSOR_PLACEMENT_AND_GALADRIEL_GUIDE.md"
  "audit/evidence/post-publication-custody-2026-09-02.md"
  "audit/formal/lean-prefix-mgw-bias/EXPOSITION.md"
  "audit/formal/lean-prefix-mgw-bias/SUMMARY.md"
  "audit/formal/lean-prefix-mgw-mean/EXPOSITION.current.md"
  "audit/evidence/real-occupancy-sensors-example-2026-09-08.md"
  "SXPID3_SOURCE_MARGINAL_AND_BOUNDED_AUDIT.md"
  "audit/research/independent-label-shared-exclusions/README.md"
  "audit/research/signed-motion-marginal-envelopes/README.md"
  "audit/research/recorded-light-and-motion/README.md"
  "audit/formal/latex/mathematical-foundations/print.md.in"
)

LATEX_RENDER_FRAGMENTS=(
  "pid-discovery-verification-and-durability-blueprint-header"
)

expected_tex=()
while IFS= read -r stem; do
  expected_tex+=("$stem")
done < <(
  printf '%s\n' "${STANDALONE_LATEX_PAPERS[@]}" "${LATEX_RENDER_FRAGMENTS[@]}" \
    | LC_ALL=C sort
)

actual_tex=()
while IFS= read -r path; do
  if [[ ! -f "$path" || -L "$path" ]]; then
    echo "formal PDF set: TeX inventory entry is not a direct regular file: $path" >&2
    exit 1
  fi
  actual_tex+=("$(basename "$path" .tex)")
done < <(find audit/formal/latex -maxdepth 1 -name '*.tex' -print | LC_ALL=C sort)

actual_pdf=()
while IFS= read -r path; do
  if [[ ! -f "$path" || -L "$path" ]]; then
    echo "formal PDF set: PDF inventory entry is not a direct regular file: $path" >&2
    exit 1
  fi
  actual_pdf+=("$(basename "$path" .pdf)")
done < <(find output/pdf -maxdepth 1 -name '*.pdf' -print | LC_ALL=C sort)

# Removing a suffix can change lexicographic order: bias-summary.pdf sorts before
# bias.pdf, while the stem bias sorts before bias-summary. Compare sorted stems.
sorted_actual_pdf=()
while IFS= read -r stem; do
  sorted_actual_pdf+=("$stem")
done < <(printf '%s\n' "${actual_pdf[@]}" | LC_ALL=C sort)
actual_pdf=("${sorted_actual_pdf[@]}")

expected_pdf=()
while IFS= read -r stem; do
  expected_pdf+=("$stem")
done < <(
  printf '%s\n' "${STANDALONE_LATEX_PAPERS[@]}" "${STANDALONE_MARKDOWN_PAPERS[@]}" \
    | LC_ALL=C sort
)

if [[ "${actual_tex[*]}" != "${expected_tex[*]}" ]]; then
  echo "formal PDF set: typed TeX source inventory differs from the declared standalone/fragment set" >&2
  exit 1
fi

for markdown_source in "${STANDALONE_MARKDOWN_SOURCES[@]}"; do
  if [[ ! -f "$markdown_source" || -L "$markdown_source" ]]; then
    echo "formal PDF set: Markdown source is not a direct regular file: $markdown_source" >&2
    exit 1
  fi
done

if [[ "${actual_pdf[*]}" != "${expected_pdf[*]}" ]]; then
  echo "formal PDF set: rendered PDF inventory differs from the declared standalone-paper set" >&2
  exit 1
fi

# BEGIN SOURCE COUPLING PREFLIGHT
if [[ "$MODE" == "--exact" ]]; then
  : "${PID_RS_SOURCE_COUPLING_PYTHON:?formal PDF set: source-coupling pinned Python is required}"
  : "${PID_RS_SOURCE_COUPLING_TEX_ROOT:?formal PDF set: source-coupling TeX root is required}"
  : "${PID_RS_SOURCE_COUPLING_WORK_DIR:?formal PDF set: source-coupling fresh work directory is required}"
  : "${PID_RS_SOURCE_COUPLING_DEADLINE:?formal PDF set: source-coupling original deadline is required}"
  : "${PID_RS_SOURCE_COUPLING_CONTROL_NORMAL:?formal PDF set: source-coupling normal control output is required}"
  : "${PID_RS_SOURCE_COUPLING_CONTROL_OPTIMIZED:?formal PDF set: source-coupling optimized control output is required}"
  : "${PID_RS_SOURCE_COUPLING_CONTROL_DEADLINE:?formal PDF set: source-coupling control deadline is required}"
fi
# END SOURCE COUPLING PREFLIGHT

# BEGIN EMBODIED SENSOR PREFLIGHT
# Require every sensor binding before any registered bias, derivative, or sensor call.
if [[ "$MODE" == "--exact" ]]; then
  : "${PID_RS_EMBODIED_SENSOR_PYTHON:?formal PDF set: PID_RS_EMBODIED_SENSOR_PYTHON is required}"
  : "${PID_RS_EMBODIED_SENSOR_MANIFEST_SHA256:?formal PDF set: PID_RS_EMBODIED_SENSOR_MANIFEST_SHA256 is required}"
  : "${PID_RS_EMBODIED_SENSOR_CONTROL_NORMAL_REGISTRATION:?formal PDF set: PID_RS_EMBODIED_SENSOR_CONTROL_NORMAL_REGISTRATION is required}"
  : "${PID_RS_EMBODIED_SENSOR_CONTROL_NORMAL_REGISTRATION_SHA256:?formal PDF set: PID_RS_EMBODIED_SENSOR_CONTROL_NORMAL_REGISTRATION_SHA256 is required}"
  : "${PID_RS_EMBODIED_SENSOR_CONTROL_NORMAL_OUTPUT:?formal PDF set: PID_RS_EMBODIED_SENSOR_CONTROL_NORMAL_OUTPUT is required}"
  : "${PID_RS_EMBODIED_SENSOR_CONTROL_OPTIMIZED_REGISTRATION:?formal PDF set: PID_RS_EMBODIED_SENSOR_CONTROL_OPTIMIZED_REGISTRATION is required}"
  : "${PID_RS_EMBODIED_SENSOR_CONTROL_OPTIMIZED_REGISTRATION_SHA256:?formal PDF set: PID_RS_EMBODIED_SENSOR_CONTROL_OPTIMIZED_REGISTRATION_SHA256 is required}"
  : "${PID_RS_EMBODIED_SENSOR_CONTROL_OPTIMIZED_OUTPUT:?formal PDF set: PID_RS_EMBODIED_SENSOR_CONTROL_OPTIMIZED_OUTPUT is required}"
  : "${PID_RS_EMBODIED_SENSOR_CONTROL_MONOTONIC_DEADLINE:?formal PDF set: PID_RS_EMBODIED_SENSOR_CONTROL_MONOTONIC_DEADLINE is required}"
  : "${PID_RS_EMBODIED_SENSOR_FULL_REGISTRATION:?formal PDF set: PID_RS_EMBODIED_SENSOR_FULL_REGISTRATION is required}"
  : "${PID_RS_EMBODIED_SENSOR_FULL_REGISTRATION_SHA256:?formal PDF set: PID_RS_EMBODIED_SENSOR_FULL_REGISTRATION_SHA256 is required}"
  : "${PID_RS_EMBODIED_SENSOR_FULL_WORK_DIR:?formal PDF set: PID_RS_EMBODIED_SENSOR_FULL_WORK_DIR is required}"
  : "${PID_RS_EMBODIED_SENSOR_OVERVIEW_REGISTRATION:?formal PDF set: PID_RS_EMBODIED_SENSOR_OVERVIEW_REGISTRATION is required}"
  : "${PID_RS_EMBODIED_SENSOR_OVERVIEW_REGISTRATION_SHA256:?formal PDF set: PID_RS_EMBODIED_SENSOR_OVERVIEW_REGISTRATION_SHA256 is required}"
  : "${PID_RS_EMBODIED_SENSOR_OVERVIEW_WORK_DIR:?formal PDF set: PID_RS_EMBODIED_SENSOR_OVERVIEW_WORK_DIR is required}"
  : "${PID_RS_EMBODIED_SENSOR_PRODUCTION_MONOTONIC_DEADLINE:?formal PDF set: PID_RS_EMBODIED_SENSOR_PRODUCTION_MONOTONIC_DEADLINE is required}"
fi
# END EMBODIED SENSOR PREFLIGHT

# BEGIN DERIVATIVE PREFLIGHT
# Check every derivative binding before any registered bias or derivative work.
if [[ "$MODE" == "--exact" ]]; then
  : "${PID_RS_DERIVATIVE_PYTHON:?formal PDF set: PID_RS_DERIVATIVE_PYTHON is required}"
  : "${PID_RS_DERIVATIVE_MANIFEST_SHA256:?formal PDF set: PID_RS_DERIVATIVE_MANIFEST_SHA256 is required}"
  : "${PID_RS_DERIVATIVE_CONTROL_NORMAL_REGISTRATION:?formal PDF set: PID_RS_DERIVATIVE_CONTROL_NORMAL_REGISTRATION is required}"
  : "${PID_RS_DERIVATIVE_CONTROL_NORMAL_REGISTRATION_SHA256:?formal PDF set: PID_RS_DERIVATIVE_CONTROL_NORMAL_REGISTRATION_SHA256 is required}"
  : "${PID_RS_DERIVATIVE_CONTROL_NORMAL_OUTPUT:?formal PDF set: PID_RS_DERIVATIVE_CONTROL_NORMAL_OUTPUT is required}"
  : "${PID_RS_DERIVATIVE_CONTROL_OPTIMIZED_REGISTRATION:?formal PDF set: PID_RS_DERIVATIVE_CONTROL_OPTIMIZED_REGISTRATION is required}"
  : "${PID_RS_DERIVATIVE_CONTROL_OPTIMIZED_REGISTRATION_SHA256:?formal PDF set: PID_RS_DERIVATIVE_CONTROL_OPTIMIZED_REGISTRATION_SHA256 is required}"
  : "${PID_RS_DERIVATIVE_CONTROL_OPTIMIZED_OUTPUT:?formal PDF set: PID_RS_DERIVATIVE_CONTROL_OPTIMIZED_OUTPUT is required}"
  : "${PID_RS_DERIVATIVE_CONTROL_MONOTONIC_DEADLINE:?formal PDF set: PID_RS_DERIVATIVE_CONTROL_MONOTONIC_DEADLINE is required}"
  : "${PID_RS_DERIVATIVE_GRADIENT_REGISTRATION:?formal PDF set: PID_RS_DERIVATIVE_GRADIENT_REGISTRATION is required}"
  : "${PID_RS_DERIVATIVE_GRADIENT_REGISTRATION_SHA256:?formal PDF set: PID_RS_DERIVATIVE_GRADIENT_REGISTRATION_SHA256 is required}"
  : "${PID_RS_DERIVATIVE_GRADIENT_WORK_DIR:?formal PDF set: PID_RS_DERIVATIVE_GRADIENT_WORK_DIR is required}"
  : "${PID_RS_DERIVATIVE_CUSP_REGISTRATION:?formal PDF set: PID_RS_DERIVATIVE_CUSP_REGISTRATION is required}"
  : "${PID_RS_DERIVATIVE_CUSP_REGISTRATION_SHA256:?formal PDF set: PID_RS_DERIVATIVE_CUSP_REGISTRATION_SHA256 is required}"
  : "${PID_RS_DERIVATIVE_CUSP_WORK_DIR:?formal PDF set: PID_RS_DERIVATIVE_CUSP_WORK_DIR is required}"
  : "${PID_RS_DERIVATIVE_PRODUCTION_MONOTONIC_DEADLINE:?formal PDF set: PID_RS_DERIVATIVE_PRODUCTION_MONOTONIC_DEADLINE is required}"
fi
# END DERIVATIVE PREFLIGHT

# Exact bias controls and reproduction consume actual pre-reviewed external registrations.
# Inventory and unsupported cross requests never require or manufacture them.
if [[ "$MODE" == "--exact" ]]; then
  : "${PID_RS_BIAS_PYTHON:?formal PDF set: exact bias work requires its pinned Python selector}"
  : "${PID_RS_BIAS_CONTROL_NORMAL_REGISTRATION:?formal PDF set: normal bias-control registration is required}"
  : "${PID_RS_BIAS_CONTROL_NORMAL_REGISTRATION_SHA256:?formal PDF set: normal bias-control registration hash is required}"
  : "${PID_RS_BIAS_CONTROL_NORMAL_OUTPUT:?formal PDF set: normal bias-control output is required}"
  : "${PID_RS_BIAS_CONTROL_OPTIMIZED_REGISTRATION:?formal PDF set: optimized bias-control registration is required}"
  : "${PID_RS_BIAS_CONTROL_OPTIMIZED_REGISTRATION_SHA256:?formal PDF set: optimized bias-control registration hash is required}"
  : "${PID_RS_BIAS_CONTROL_OPTIMIZED_OUTPUT:?formal PDF set: optimized bias-control output is required}"
  : "${PID_RS_BIAS_FULL_REGISTRATION:?formal PDF set: full bias registration is required}"
  : "${PID_RS_BIAS_FULL_REGISTRATION_SHA256:?formal PDF set: full bias registration hash is required}"
  : "${PID_RS_BIAS_FULL_WORK_DIR:?formal PDF set: full bias work directory is required}"
  : "${PID_RS_BIAS_SUMMARY_REGISTRATION:?formal PDF set: summary bias registration is required}"
  : "${PID_RS_BIAS_SUMMARY_REGISTRATION_SHA256:?formal PDF set: summary bias registration hash is required}"
  : "${PID_RS_BIAS_SUMMARY_WORK_DIR:?formal PDF set: summary bias work directory is required}"
fi

if [[ "$MODE" == "--inventory-only" ]]; then
  echo "OK: standalone-paper, renderer-fragment, and PDF inventories are exact and direct-regular"
  exit 0
fi

if [[ "$MODE" == "--exact" ]]; then
  python3 -I -S -B scripts/check-native-report-inputs.py
  python3 -I -S -B scripts/check-native-report-results.py before
fi

# Keep the finite registration clocks causal: run fresh inert bias controls and both exact bias
# reproductions before the older, longer aggregate gates.  These controls start no PDF/parser/proof
# child; the following builder calls retain their separate production meaning.
if [[ "$MODE" == "--exact" ]]; then
  "$PID_RS_BIAS_PYTHON" -I -S -B scripts/check-prefix-mgw-bias-pdf-self-test.py --root "$ROOT" --registration "$PID_RS_BIAS_CONTROL_NORMAL_REGISTRATION" --registration-sha256 "$PID_RS_BIAS_CONTROL_NORMAL_REGISTRATION_SHA256" --output "$PID_RS_BIAS_CONTROL_NORMAL_OUTPUT"
  "$PID_RS_BIAS_PYTHON" -O -I -S -B scripts/check-prefix-mgw-bias-pdf-self-test.py --root "$ROOT" --registration "$PID_RS_BIAS_CONTROL_OPTIMIZED_REGISTRATION" --registration-sha256 "$PID_RS_BIAS_CONTROL_OPTIMIZED_REGISTRATION_SHA256" --output "$PID_RS_BIAS_CONTROL_OPTIMIZED_OUTPUT"
  "$PID_RS_BIAS_PYTHON" -I -S -B scripts/build-prefix-mgw-bias-pdf.py --root "$ROOT" --kind full --exact --check --registration "$PID_RS_BIAS_FULL_REGISTRATION" --registration-sha256 "$PID_RS_BIAS_FULL_REGISTRATION_SHA256" --work-dir "$PID_RS_BIAS_FULL_WORK_DIR"
  "$PID_RS_BIAS_PYTHON" -I -S -B scripts/build-prefix-mgw-bias-pdf.py --root "$ROOT" --kind summary --exact --check --registration "$PID_RS_BIAS_SUMMARY_REGISTRATION" --registration-sha256 "$PID_RS_BIAS_SUMMARY_REGISTRATION_SHA256" --work-dir "$PID_RS_BIAS_SUMMARY_WORK_DIR"
fi

# BEGIN DERIVATIVE EXACT DISPATCH
# Use original caller registrations; run before long aggregate gates.
if [[ "$MODE" == "--exact" ]]; then
  "$PID_RS_DERIVATIVE_PYTHON" -I -S -B scripts/check-mgw-derivative-notes-pdf-self-test.py --root "$ROOT" --registration "$PID_RS_DERIVATIVE_CONTROL_NORMAL_REGISTRATION" --registration-sha256 "$PID_RS_DERIVATIVE_CONTROL_NORMAL_REGISTRATION_SHA256" --output "$PID_RS_DERIVATIVE_CONTROL_NORMAL_OUTPUT" --stage-monotonic-deadline "$PID_RS_DERIVATIVE_CONTROL_MONOTONIC_DEADLINE"
  "$PID_RS_DERIVATIVE_PYTHON" -O -I -S -B scripts/check-mgw-derivative-notes-pdf-self-test.py --root "$ROOT" --registration "$PID_RS_DERIVATIVE_CONTROL_OPTIMIZED_REGISTRATION" --registration-sha256 "$PID_RS_DERIVATIVE_CONTROL_OPTIMIZED_REGISTRATION_SHA256" --output "$PID_RS_DERIVATIVE_CONTROL_OPTIMIZED_OUTPUT" --stage-monotonic-deadline "$PID_RS_DERIVATIVE_CONTROL_MONOTONIC_DEADLINE"
  "$PID_RS_DERIVATIVE_PYTHON" -I -S -B scripts/build-mgw-derivative-notes-pdf.py --kind gradient --exact --check --root "$ROOT" --manifest-sha256 "$PID_RS_DERIVATIVE_MANIFEST_SHA256" --registration "$PID_RS_DERIVATIVE_GRADIENT_REGISTRATION" --registration-sha256 "$PID_RS_DERIVATIVE_GRADIENT_REGISTRATION_SHA256" --work-dir "$PID_RS_DERIVATIVE_GRADIENT_WORK_DIR" --stage-monotonic-deadline "$PID_RS_DERIVATIVE_PRODUCTION_MONOTONIC_DEADLINE"
  "$PID_RS_DERIVATIVE_PYTHON" -I -S -B scripts/build-mgw-derivative-notes-pdf.py --kind cusp --exact --check --root "$ROOT" --manifest-sha256 "$PID_RS_DERIVATIVE_MANIFEST_SHA256" --registration "$PID_RS_DERIVATIVE_CUSP_REGISTRATION" --registration-sha256 "$PID_RS_DERIVATIVE_CUSP_REGISTRATION_SHA256" --work-dir "$PID_RS_DERIVATIVE_CUSP_WORK_DIR" --stage-monotonic-deadline "$PID_RS_DERIVATIVE_PRODUCTION_MONOTONIC_DEADLINE"
fi
# END DERIVATIVE EXACT DISPATCH

# BEGIN EMBODIED SENSOR EXACT DISPATCH
# Forward fresh externally reviewed registrations and their original monotonic endpoints.
if [[ "$MODE" == "--exact" ]]; then
  "$PID_RS_EMBODIED_SENSOR_PYTHON" -I -S -B scripts/check-embodied-sensor-pdfs-self-test.py --root "$ROOT" --registration "$PID_RS_EMBODIED_SENSOR_CONTROL_NORMAL_REGISTRATION" --registration-sha256 "$PID_RS_EMBODIED_SENSOR_CONTROL_NORMAL_REGISTRATION_SHA256" --output "$PID_RS_EMBODIED_SENSOR_CONTROL_NORMAL_OUTPUT" --stage-monotonic-deadline "$PID_RS_EMBODIED_SENSOR_CONTROL_MONOTONIC_DEADLINE"
  "$PID_RS_EMBODIED_SENSOR_PYTHON" -O -I -S -B scripts/check-embodied-sensor-pdfs-self-test.py --root "$ROOT" --registration "$PID_RS_EMBODIED_SENSOR_CONTROL_OPTIMIZED_REGISTRATION" --registration-sha256 "$PID_RS_EMBODIED_SENSOR_CONTROL_OPTIMIZED_REGISTRATION_SHA256" --output "$PID_RS_EMBODIED_SENSOR_CONTROL_OPTIMIZED_OUTPUT" --stage-monotonic-deadline "$PID_RS_EMBODIED_SENSOR_CONTROL_MONOTONIC_DEADLINE"
  "$PID_RS_EMBODIED_SENSOR_PYTHON" -I -S -B scripts/build-embodied-sensor-pdfs.py --kind full --exact --check --root "$ROOT" --manifest-sha256 "$PID_RS_EMBODIED_SENSOR_MANIFEST_SHA256" --registration "$PID_RS_EMBODIED_SENSOR_FULL_REGISTRATION" --registration-sha256 "$PID_RS_EMBODIED_SENSOR_FULL_REGISTRATION_SHA256" --work-dir "$PID_RS_EMBODIED_SENSOR_FULL_WORK_DIR" --stage-monotonic-deadline "$PID_RS_EMBODIED_SENSOR_PRODUCTION_MONOTONIC_DEADLINE"
  "$PID_RS_EMBODIED_SENSOR_PYTHON" -I -S -B scripts/build-embodied-sensor-pdfs.py --kind overview --exact --check --root "$ROOT" --manifest-sha256 "$PID_RS_EMBODIED_SENSOR_MANIFEST_SHA256" --registration "$PID_RS_EMBODIED_SENSOR_OVERVIEW_REGISTRATION" --registration-sha256 "$PID_RS_EMBODIED_SENSOR_OVERVIEW_REGISTRATION_SHA256" --work-dir "$PID_RS_EMBODIED_SENSOR_OVERVIEW_WORK_DIR" --stage-monotonic-deadline "$PID_RS_EMBODIED_SENSOR_PRODUCTION_MONOTONIC_DEADLINE"
fi
# END EMBODIED SENSOR EXACT DISPATCH

# BEGIN SOURCE COUPLING EXACT DISPATCH
if [[ "$MODE" == "--exact" ]]; then
  "$PID_RS_SOURCE_COUPLING_PYTHON" -I -B scripts/check-source-coupling-compression-pdf-self-test.py --work-dir "$PID_RS_SOURCE_COUPLING_CONTROL_NORMAL" --deadline "$PID_RS_SOURCE_COUPLING_CONTROL_DEADLINE"
  "$PID_RS_SOURCE_COUPLING_PYTHON" -O -I -B scripts/check-source-coupling-compression-pdf-self-test.py --work-dir "$PID_RS_SOURCE_COUPLING_CONTROL_OPTIMIZED" --deadline "$PID_RS_SOURCE_COUPLING_CONTROL_DEADLINE"
  "$PID_RS_SOURCE_COUPLING_PYTHON" -I -B scripts/build-source-coupling-compression-pdf.py --check --tex-root "$PID_RS_SOURCE_COUPLING_TEX_ROOT" --work-dir "$PID_RS_SOURCE_COUPLING_WORK_DIR" --deadline "$PID_RS_SOURCE_COUPLING_DEADLINE"
fi
# END SOURCE COUPLING EXACT DISPATCH

if [[ "$MODE" == "--exact" ]]; then
  python3 -I -S -B scripts/check-native-report-results.py after
  python3 -O -I -S -B scripts/check-native-report-results.py after
fi

python3 -I -S -B scripts/check-native-report-results.py self-test
python3 -O -I -S -B scripts/check-native-report-results.py self-test

python3 -I -B scripts/check-publication-links.py
python3 -O -I -B scripts/check-publication-links.py
python3 -I -B scripts/check-publication-links-self-test.py
python3 -O -I -B scripts/check-publication-links-self-test.py
scripts/check-formal-pdf-set-self-test.sh
python3 scripts/check-formal-pdf-style.py
python3 scripts/check-formal-pdf-style-self-test.py
python3 -I -S -B scripts/reader_pages.py --check
python3 -O -I -S -B scripts/reader_pages.py --check
if [[ "$MODE" == "--exact" ]]; then
  python3 -I -S -B scripts/build-reader-foundations.py --check
  python3 -O -I -S -B scripts/build-reader-foundations.py --check
  python3 -I -S -B scripts/build-current-mathematical-results-guide.py --check
else
  python3 -I -S -B scripts/build-current-mathematical-results-guide.py --check-committed
fi

python3 -I -S -B scripts/check-report-source-links.py
python3 -O -I -S -B scripts/check-report-source-links.py

python3 -I -S -B audit/research/robot-wrist-slope-signs/trace_provenance.py --self-test
python3 -O -I -S -B audit/research/robot-wrist-slope-signs/trace_provenance.py --self-test
python3 -I -S -B audit/research/robot-wrist-slope-signs/compare_imin.py --self-test
python3 -O -I -S -B audit/research/robot-wrist-slope-signs/compare_imin.py --self-test

# Exercise the finite checkers in both Python modes. The stock Lean proof
# replays have their own commands and require the specified compiler.
for checker in \
  audit/research/angular-four-moment-radius/replay.py \
  audit/research/angular-truncation-extremum/replay.py \
  audit/research/angular-unit-boundary/replay.py \
  audit/research/robot-wrist-slope-signs/replay.py \
  audit/research/robot-wrist-slope-signs/compare_imin.py \
  audit/research/dendritic-stimulus-resolution/check.py \
  audit/research/categorical-third-source-budget-sharpness/replay.py \
  audit/research/angular-quadrature-grid/verify.py \
  audit/research/angular-ray-monotonicity/replay.py \
  audit/research/categorical-state-token/finite.py \
  audit/research/strict-neighbour-count-geometry/check.py \
  audit/research/categorical-third-source-budget-sharpness/replay.py \
  audit/research/nested-categorical-sources/replay.py \
  audit/formal/three-source-original-premises/replay.py; do
  python3 -I -S -B "$checker" --self-test
  python3 -O -I -S -B "$checker" --self-test
done
# Replay both original executable input panels. The saved mathematical proof
# records and the full stock compiler replays have separate checks.
(
  input_work="$(mktemp -d "$FORMAL_TMP_ROOT/pid-rs-categorical-inputs.XXXXXX")"
  trap 'rm -rf -- "$input_work"' EXIT
  state_source="audit/research/categorical-state-arrays/stock"
  table_source="audit/research/categorical-whole-count-input/stock"
  event_source="audit/research/categorical-counted-events"
  for mode in ordinary optimized; do
    reader=(python3)
    if [[ "$mode" == optimized ]]; then reader+=(-O); fi
    reader+=(-I -S -B)
    "${reader[@]}" "$state_source/contract/whole_input.py" "$state_source/original/wire.py" > "$input_work/states.json"
    cmp "$state_source/observed/whole-input.json" "$input_work/states.json"
    "${reader[@]}" "$table_source/contract/reference.py" "$table_source/original/wire.py" > "$input_work/tables.json"
    cmp "$table_source/observed/true-reference.txt" "$input_work/tables.json"
    echo "The 100 state-field inputs and 57 complete table inputs match in $mode Python."
    cap_source="audit/research/categorical-whole-count-input/row-capacity"
    wire="$table_source/original/wire.py"
    wire_sha="de02bbc22fb26c7d94c3cd79af7f4dee075c5096ac3bceab571756a0bd2a0608"
    "${reader[@]}" "$cap_source/count_envelopes.py" > "$input_work/digits.json"
    cmp "$cap_source/digit-envelopes.json" "$input_work/digits.json"
    "${reader[@]}" "$cap_source/endpoint_rows.py" "$wire" "$wire_sha" > "$input_work/variable.json"
    cmp "$cap_source/original-wire-117.json" "$input_work/variable.json"
    "${reader[@]}" "$cap_source/count_one_endpoint.py" "$wire" "$wire_sha" > "$input_work/unit.json"
    cmp "$cap_source/original-wire-125.json" "$input_work/unit.json"
    echo "The three row-capacity records match in $mode Python."
    "${reader[@]}" "$table_source/replay.py" --self-test
    "${reader[@]}" "$event_source/stock/replay.py" --self-test
    "${reader[@]}" "$event_source/missing_query.py" > "$input_work/event-domain.json"
    cmp "$event_source/MISSING-QUERY.json" "$input_work/event-domain.json"
    echo "All six occupied and unoccupied event-domain cases match in $mode Python."
  done
)
# Compare finite rational products and the 651-setting analysis in both Python modes.
(
  result_dir="$(mktemp -d "$FORMAL_TMP_ROOT/pid-rs-decoded-products.XXXXXX")"
  trap 'rm -f -- "$result_dir/examples.json"; rmdir -- "$result_dir"' EXIT
  joined="audit/research/categorical-decoded-inversion"
  for mode in ordinary optimized; do
    reader=(python3)
    if [[ "$mode" == optimized ]]; then reader+=(-O); fi
    reader+=(-I -S -B)
    "${reader[@]}" audit/research/categorical-decoded-cumulative-products/stock/replay.py
    "${reader[@]}" audit/research/categorical-decoded-cumulative-products/stock/replay.py --self-test
    "${reader[@]}" "$joined/stock/replay.py" read
    "${reader[@]}" "$joined/examples/check.py" > "$result_dir/examples.json"
    cmp "$joined/examples/checked.json" "$result_dir/examples.json"
    "${reader[@]}" "$joined/checks/reference.py" > "$result_dir/examples.json"
    cmp "$joined/checks/matrices.json" "$result_dir/examples.json"
    "${reader[@]}" "$joined/checks/small.py" > "$result_dir/examples.json"
    cmp "$joined/checks/small.json" "$result_dir/examples.json"
    "${reader[@]}" "$joined/figures/draw.py"
    "${reader[@]}" audit/research/categorical-decoded-product-checks/check.py
    "${reader[@]}" audit/research/dendritic-stimulus-resolution/check.py --self-test
  done
)

# Check the reference-pattern comparison, sample-size construction and sampling cases.
(
  study="audit/research/categorical-agreement-and-test-size"
  result_dir="$(mktemp -d "$FORMAL_TMP_ROOT/pid-rs-categorical-agreement.XXXXXX")"
  trap 'rm -f -- "$result_dir/main.json" "$result_dir/independent.json" "$result_dir/word.json" "$result_dir/sampling.json"; rmdir -- "$result_dir"' EXIT
  for mode in ordinary optimized; do
    reader=(python3)
    if [[ "$mode" == optimized ]]; then reader+=(-O); fi
    reader+=(-I -S -B)
    "${reader[@]}" "$study/check.py" > "$result_dir/main.json"
    cmp "$study/ordinary.json" "$result_dir/main.json"
    "${reader[@]}" "$study/independent/check.py" "$study/independent/wire.py" --save-encoded-word "$result_dir/word.json" > "$result_dir/independent.json"
    cmp "$study/independent/ORDINARY.json" "$result_dir/independent.json"
    cmp "$study/independent/TEN-KEYS-16-OBSERVATIONS.json" "$result_dir/word.json"
    "${reader[@]}" "$study/sampling.py" > "$result_dir/sampling.json"
    cmp "$study/sampling.json" "$result_dir/sampling.json"
    "${reader[@]}" "$study/noisy-parity/replay.py" | cmp "$study/noisy-parity/replay-expected.json" -
    if [[ "$MODE" == "--cross-toolchain" ]]; then
      "${reader[@]}" "$study/noisy-parity/figures/check.py" --cross-toolchain
    else
      "${reader[@]}" "$study/noisy-parity/figures/check.py"
    fi
  done
)

if [[ "$MODE" == "--exact" ]]; then
  (
    parity_print="$(mktemp -d "$FORMAL_TMP_ROOT/pid-rs-parity-print.XXXXXX")"
    trap 'rm -f -- "$parity_print/report.pdf"; rmdir -- "$parity_print"' EXIT
    python3 -I -S -B audit/research/categorical-agreement-and-test-size/noisy-parity/build.py --output "$parity_print/report.pdf"
    cmp "$parity_print/report.pdf" output/pdf/categorical-agreement-noisy-parity.pdf
  )
fi

# Read the finite count and score records against the selected source files.
(
  order_work="$(mktemp -d "$FORMAL_TMP_ROOT/pid-rs-count-order.XXXXXX")"
  trap 'rm -rf -- "$order_work"' EXIT
  cd "audit/research/categorical-count-order"

  compare_order_record() {
    local expected="$1"
    shift
    "${reader[@]}" "$@" > "$order_work/observed.json"
    cmp "$expected" "$order_work/observed.json"
  }

  compare_chart_record() {
    local kind="$1" expected="$2" work="$3"
    shift 3
    if [[ "$MODE" == "--exact" ]]; then
      compare_order_record "$expected" "$@"
      return
    fi
    if [[ "$kind" == source ]]; then
      set -- "$@" --collect-native-charts "$work"
    fi
    "${reader[@]}" "$@" > "$order_work/observed.json"
    "${reader[@]}" "$ROOT/scripts/check-categorical-figure-replay.py" "$kind" \
      "$expected" "$order_work/observed.json" "$work" figures/count-order-chains.pdf
  }

  for mode in ordinary optimized; do
    reader=(python3)
    if [[ "$mode" == optimized ]]; then reader+=(-O); fi
    reader+=(-I -S -B)
    compare_order_record finite/observed.json finite/replay.py --self-test
    compare_order_record finite/BYTE-ALPHABET.json finite/check_alphabet.py
    compare_order_record single-table/SINGLE-FILE-ORDER.json single-table/replay.py --self-test
    compare_order_record general/RESULT.json general/protected/judge.py general/candidate/partitions.json
    compare_order_record signed/SIGNED.json signed/check.py --self-test
    compare_order_record signed/universal/RESULT.json signed/universal/replay.py --self-test
    compare_order_record signed/two-target/RESULT.json signed/two-target/check.py --self-test
    compare_chart_record source figures/SOURCE-CHECK.json "$order_work/source-$mode" figures/check_source.py
    compare_chart_record independent figures/independent-source-check/original-result.json "$order_work/chart-earlier-$mode" \
      figures/independent-source-check/check.py --contract ../categorical-counted-events/stock/contract \
      --selected finite/words/combined.json --generator figures/history/generate-before-source-check.py.source \
      --work "$order_work/chart-earlier-$mode"
    compare_chart_record independent figures/independent-source-check/corrected-result.json "$order_work/chart-current-$mode" \
      figures/independent-source-check/check.py --contract ../categorical-counted-events/stock/contract \
      --selected finite/words/combined.json --generator figures/generate.py \
      --work "$order_work/chart-current-$mode" --fixed
    compare_order_record signed/two-target/independent/ordinary.json \
      signed/two-target/independent/count_profiles.py signed/two-target
    "${reader[@]}" stock/replay.py
    echo "Eleven categorical count-order records match in $mode Python."
  done
)

# Repeat the two finite comparisons under both interpreter modes.
(
  comparison_work="$(mktemp -d "$FORMAL_TMP_ROOT/pid-rs-target-comparisons.XXXXXX")"
  trap 'rm -f -- "$comparison_work/product-controls.json"; rmdir -- "$comparison_work"' EXIT
  replacement="audit/research/categorical-target-replacement"
  product="audit/research/independent-categorical-order"

  for comparison_mode in ordinary optimized; do
    comparison_reader=(python3)
    if [[ "$comparison_mode" == optimized ]]; then comparison_reader+=(-O); fi
    comparison_reader+=(-I -S -B)
    "${comparison_reader[@]}" audit/research/result-map/guide.py
    "${comparison_reader[@]}" audit/research/statement-proofs/records.py --self-test
    "${comparison_reader[@]}" audit/research/recorded-imaging/printed.py
    "${comparison_reader[@]}" audit/research/result-map/binary/ratios.py \
      | cmp - audit/research/result-map/binary/ratios.json
    "${comparison_reader[@]}" "$replacement/replay.py"
    "${comparison_reader[@]}" "$product/replay.py"
    "${comparison_reader[@]}" "$product/reference/check_controls.py" > "$comparison_work/product-controls.json"
    cmp "$product/observed/controls.json" "$comparison_work/product-controls.json"
    echo "The independent product controls match the stored record in $comparison_mode Python."
    if [[ "$MODE" == "--exact" ]]; then
      "${comparison_reader[@]}" "$replacement/publication-controls.py"
      "${comparison_reader[@]}" "$product/figures/check.py" > /dev/null
      echo "Both source-bound figures passed the original print controls in $comparison_mode Python."
    fi
  done
)

# The strict transcript controls use only the standard library. NumPy is
# required for the full native comparison described by the September run.sh.
python3 -I -S -B audit/evidence/cross-implementation-reverification-2026-09-26/python/checker_self_test_v2_controls.py
python3 -O -I -S -B audit/evidence/cross-implementation-reverification-2026-09-26/python/checker_self_test_v2_controls.py
python3 -I -S -B audit/evidence/cross-implementation-reverification-2026-09-26/python/check_one_lambda_integer.py --self-test
python3 -O -I -S -B audit/evidence/cross-implementation-reverification-2026-09-26/python/check_one_lambda_integer.py --self-test
python3 -I -S -B audit/formal/real-log-library-read/self_test.py
python3 -O -I -S -B audit/formal/real-log-library-read/self_test.py
python3 -I -S -B audit/research/angular-ray-monotonicity/sturm_crossing.py
python3 -O -I -S -B audit/research/angular-ray-monotonicity/sturm_crossing.py

python3 -I -S -B audit/research/signed-log-certificate-enclosure/check.py
python3 -O -I -S -B audit/research/signed-log-certificate-enclosure/check.py
(
  counted_root="$(mktemp -d "$FORMAL_TMP_ROOT/pid-rs-counted-logarithms.XXXXXX")"
  trap 'rm -rf -- "$counted_root"' EXIT
  python3 -I -S -B audit/research/signed-log-certificate-enclosure/counted-examples/replay.py --out "$counted_root/ordinary"
  python3 -O -I -S -B audit/research/signed-log-certificate-enclosure/counted-examples/replay.py --out "$counted_root/optimized"
)

# The sample laws and exact products have no external dependencies.
(
  budget_work="$(mktemp -d "$FORMAL_TMP_ROOT/pid-rs-five-categorical-positions.XXXXXX")"
  trap 'rm -rf -- "$budget_work"' EXIT
  cd audit/research/categorical-third-source-budget-sharpness
  compare_count_record() {
    local expected=$1
    shift
    "$@" > "$budget_work/observed.json"
    cmp "$expected" "$budget_work/observed.json"
  }
  for mode in ordinary optimized; do
    reader=(python3)
    if [[ "$mode" == optimized ]]; then reader+=(-O); fi
    reader+=(-I -S -B)
    compare_count_record ALPHABET-SCOPE.json "${reader[@]}" alphabet_scope.py --self-test
    compare_count_record independent/binary-counts.json "${reader[@]}" independent/independent_count_products.py
    compare_count_record independent/expected.json "${reader[@]}" independent/check_product_family.py
    compare_count_record independent/attainment/binary-census.json "${reader[@]}" independent/attainment/check_finite_attainment.py
    compare_count_record independent/attainment/attaining-family.json "${reader[@]}" independent/attainment/fixed_counts.py
    compare_count_record independent/copy-target/PAIRED-COUNTS.json "${reader[@]}" independent/copy-target/paired_counts.py --reference verify.py --self-test
    compare_count_record independent/copy-target/COPY-SUPPORT.json "${reader[@]}" independent/copy-target/copy_support.py --reference verify.py
    compare_count_record independent/paired-entropy/matched-normal.json "${reader[@]}" independent/paired-entropy/matched_shannon.py
    echo "Eight complete finite categorical records match in $mode Python."
    "${reader[@]}" ../angular-ray-monotonicity/check_ranges.py
  done
)

python3 -I -S -B audit/research/robot-wrist-copied-target/audit_results.py --recorded --self-test
python3 -O -I -S -B audit/research/robot-wrist-copied-target/audit_results.py --recorded --self-test
python3 -I -S -B scripts/check-research-report-publication.py --self-test
python3 -O -I -S -B scripts/check-research-report-publication.py --self-test

# These publications have their own original build or data checks. Validate the
# shipped PDF identities, metadata and printed bylines in both Python modes.
for study in independent-label-shared-exclusions signed-motion-marginal-envelopes \
  recorded-light-and-motion mathematical-foundations-reader categorical-agreement-noisy-parity; do
  python3 -I -S -B scripts/check-research-report-publication.py --study "$study"
  python3 -O -I -S -B scripts/check-research-report-publication.py --study "$study"
done

for study in \
  angular-four-moment-radius angular-truncation-extremum angular-unit-boundary robot-wrist-slope-signs \
  angular-quadrature-grid angular-ray-monotonicity categorical-state-token strict-neighbour-count-geometry nested-categorical-sources signed-log-certificate-enclosure dendritic-stimulus-resolution categorical-third-source-budget-sharpness robot-wrist-copied-target categorical-state-arrays categorical-whole-count-input categorical-counted-events categorical-count-order categorical-target-replacement independent-categorical-order categorical-decoded-inversion categorical-decoded-product-checks categorical-agreement-and-test-size; do
  study_source="audit/research/$study"
  python3 -I -S -B scripts/check-research-report-publication.py --study "$study"
  python3 -O -I -S -B scripts/check-research-report-publication.py --study "$study"
  if [[ "$MODE" == "--exact" ]]; then
    (
      report_dir="$(mktemp -d "$FORMAL_TMP_ROOT/pid-rs-study-pdf.XXXXXX")"
      trap 'rm -f -- "$report_dir/report.pdf"; rmdir -- "$report_dir"' EXIT
      python3 -I -S -B "$study_source/build.py" --output "$report_dir/report.pdf"
      cmp "$report_dir/report.pdf" "output/pdf/$study.pdf"
    )
    echo "Rebuilt and compared every PDF byte for $study."
  fi
done

for check in \
  audit/evidence/normalized-shannon-reports-2026-11-20/check.py \
  audit/research/three-source-six-certificate-observations/check.py \
  audit/research/three-source-six-certificate-observations/controls.py \
  audit/research/three-source-six-certificate-observations/check_schedule.py \
  audit/research/three-source-six-certificate-observations/check_printed.py \
  audit/research/two-source-synergy-bound-example/verify_numbers.py \
  audit/research/two-source-synergy-bound-example/verify_signed_synergy.py; do
  python3 -I -S -B "$check" >/dev/null
  python3 -O -I -S -B "$check" >/dev/null
done
python3 -I -S -B audit/research/two-source-synergy-bound-example/example.py --check >/dev/null
python3 -O -I -S -B audit/research/two-source-synergy-bound-example/example.py --check >/dev/null
python3 -I -S -B audit/evidence/finite-copy-bootstrap-coverage/verify.py >/dev/null
python3 -O -I -S -B audit/evidence/finite-copy-bootstrap-coverage/verify.py >/dev/null
python3 -I -S -B audit/research/three-source-w02/replay.py --check-sources >/dev/null
python3 -O -I -S -B audit/research/three-source-w02/replay.py --check-sources >/dev/null
python3 -I -S -B audit/research/three-source-alphabet-counts/replay_checks.py >/dev/null
python3 -O -I -S -B audit/research/three-source-alphabet-counts/replay_checks.py >/dev/null
python3 -I -S -B audit/research/three-source-supported-states/replay.py
python3 -O -I -S -B audit/research/three-source-supported-states/replay.py
if [[ "$MODE" == "--exact" ]]; then
  python3 -I -S -B audit/research/three-source-alphabet-counts/build_pdf.py --check
  python3 -I -S -B audit/research/three-source-w02/build_pdf.py --check
  python3 -I -S -B audit/research/normalized-shannon-arithmetic/build_pdf.py --check
  python3 -I -S -B audit/research/three-source-six-certificate-observations/build_pdf.py --check
  python3 -I -S -B audit/research/three-source-supported-states/build_pdf.py --check
  python3 -I -S -B audit/research/two-source-synergy-bound-example/build_pdf.py --check
  python3 -I -S -B scripts/build-finite-copy-bootstrap-pdf.py --check
else
  python3 -I -S -B audit/research/three-source-alphabet-counts/build_pdf.py --check-committed
  python3 -I -S -B audit/research/three-source-w02/build_pdf.py --check-committed
  python3 -I -S -B audit/research/normalized-shannon-arithmetic/build_pdf.py --check-committed
  python3 -I -S -B audit/research/three-source-six-certificate-observations/build_pdf.py --check-committed
  python3 -I -S -B audit/research/three-source-supported-states/build_pdf.py --check-committed
  python3 -I -S -B audit/research/two-source-synergy-bound-example/build_pdf.py --check-committed
  python3 -I -S -B scripts/build-finite-copy-bootstrap-pdf.py --check-committed
fi
echo "Checked the supported-state report with $MODE."
python3 -I -S scripts/sync-mathematical-workflow-tex.py --check
python3 -I -S scripts/sync-mathematical-workflow-tex-self-test.py
python3 -O -I -S scripts/sync-mathematical-workflow-tex-self-test.py
scripts/check-formal-pdf-log-self-test.sh
python3 -I -S scripts/compare-formal-pdf-renders-self-test.py
python3 -O -I -S scripts/compare-formal-pdf-renders-self-test.py
scripts/check-mathematical-workflow-pdf-self-test.sh
python3 -I -S -B scripts/prepare-mathematical-workflow-markdown-parser-self-test.py \
  --handoff \
  scripts/check-mathematical-workflow-pdf.sh \
  scripts/check-mathematical-workflow-pdf-self-test.sh \
  scripts/check-formal-pdf-set.sh \
  scripts/check-formal-pdf-set-self-test.sh \
  .github/workflows/ci.yml \
  justfile
python3 -O -I -S -B scripts/prepare-mathematical-workflow-markdown-parser-self-test.py \
  --handoff \
  scripts/check-mathematical-workflow-pdf.sh \
  scripts/check-mathematical-workflow-pdf-self-test.sh \
  scripts/check-formal-pdf-set.sh \
  scripts/check-formal-pdf-set-self-test.sh \
  .github/workflows/ci.yml \
  justfile
scripts/check-pid-discovery-verification-blueprint-pdf-self-test.sh

# The root blueprint has an exact committed-byte relation only.  Cross-toolchain acceptance would
# require a separately reviewed profile, so CI proves that the requested cross mode refuses rather
# than treating text or geometry as a substitute equivalence relation.
if [[ "$MODE" == "--exact" ]]; then
  scripts/check-pid-discovery-verification-blueprint-pdf.sh --exact
else
  if scripts/check-pid-discovery-verification-blueprint-pdf.sh --cross-toolchain; then
    echo "formal PDF set: blueprint cross-toolchain mode unexpectedly accepted" >&2
    exit 1
  else
    BLUEPRINT_CROSS_STATUS=$?
  fi
  if [[ "$BLUEPRINT_CROSS_STATUS" -ne 2 ]]; then
    echo "formal PDF set: blueprint cross-toolchain refusal returned $BLUEPRINT_CROSS_STATUS, expected 2" >&2
    exit 1
  fi
fi

scripts/check-post-publication-custody-pdf-self-test.sh
python3 -I -S -B scripts/check-post-publication-custody.py
python3 -O -I -S -B scripts/check-post-publication-custody.py
python3 -I -S -B scripts/check-post-publication-custody-self-test.py
python3 -O -I -S -B scripts/check-post-publication-custody-self-test.py

if [[ "$MODE" == "--exact" ]]; then
  scripts/check-post-publication-custody-pdf.sh --exact
else
  if scripts/check-post-publication-custody-pdf.sh --cross-toolchain; then
    echo "formal PDF set: custody-receipt cross-toolchain mode unexpectedly accepted" >&2
    exit 1
  else
    CUSTODY_CROSS_STATUS=$?
  fi
  if [[ "$CUSTODY_CROSS_STATUS" -ne 2 ]]; then
    echo "formal PDF set: custody-receipt cross-toolchain refusal returned $CUSTODY_CROSS_STATUS, expected 2" >&2
    exit 1
  fi
fi

scripts/check-certified-sxpid2-assurance-pdf.sh "$MODE"
scripts/check-dependency-colored-sxpid-pdf.sh "$MODE"
scripts/check-ecosystem-compatibility-audit-pdf.sh "$MODE"
scripts/check-exact-log-product-sxpid2-pdf.sh "$MODE"
scripts/check-finite-alphabet-convergence-pdf.sh "$MODE"
scripts/check-formal-tool-adoption-pdf.sh "$MODE"
scripts/check-foundational-sxpid-audit-pdf.sh "$MODE"
scripts/check-ksg-m1a-composite-v6-pdf-portability.sh "$MODE"
scripts/check-ksg-m1a-composite-v6-boundary-pdf.sh "$MODE"
scripts/check-ksg-m1a-composite-v7-boundary-pdf.sh "$MODE"
WORKFLOW_GATE_PATH="${PID_RS_PDF_GATE_PATH:-/opt/homebrew/bin:/opt/homebrew/sbin:/usr/local/bin:/usr/local/sbin:/Library/TeX/texbin:/usr/bin:/bin:/usr/sbin:/sbin}"
WORKFLOW_GATE_TMPDIR="$FORMAL_TMP_ROOT"
WORKFLOW_GATE_XDG_ROOT="$(mktemp -d "$FORMAL_TMP_ROOT/pid-rs-formal-workflow-xdg.XXXXXX")"
WORKFLOW_GATE_XDG_CONFIG="$WORKFLOW_GATE_XDG_ROOT/config"
WORKFLOW_GATE_XDG_CACHE="$WORKFLOW_GATE_XDG_ROOT/cache"
mkdir -m 0700 -- "$WORKFLOW_GATE_XDG_CONFIG" "$WORKFLOW_GATE_XDG_CACHE"
WORKFLOW_GATE_STDERR="$(mktemp "$FORMAL_TMP_ROOT/pid-rs-formal-workflow-stderr.XXXXXX")"
cleanup_workflow_gate_stderr() {
  local status="$1"
  local cleanup_failed=0
  trap - EXIT INT TERM
  case "${WORKFLOW_GATE_STDERR:-}" in
    "$FORMAL_TMP_ROOT"/pid-rs-formal-workflow-stderr.*)
      rm -f -- "$WORKFLOW_GATE_STDERR" || cleanup_failed=1
      ;;
    "") ;;
    *)
      echo "formal PDF set: refusing to remove unexpected workflow diagnostic path" >&2
      cleanup_failed=1
      ;;
  esac
  case "${WORKFLOW_GATE_XDG_ROOT:-}" in
    "$FORMAL_TMP_ROOT"/pid-rs-formal-workflow-xdg.*)
      rm -rf -- "$WORKFLOW_GATE_XDG_ROOT" || cleanup_failed=1
      ;;
    "") ;;
    *)
      echo "formal PDF set: refusing to remove unexpected workflow XDG root" >&2
      cleanup_failed=1
      ;;
  esac
  if [[ "$status" -eq 0 && "$cleanup_failed" -ne 0 ]]; then
    status=1
  fi
  exit "$status"
}
trap 'cleanup_workflow_gate_stderr "$?"' EXIT
trap 'cleanup_workflow_gate_stderr 130' INT
trap 'cleanup_workflow_gate_stderr 143' TERM
if /usr/bin/env -i \
  "PATH=$WORKFLOW_GATE_PATH" \
  "TMPDIR=$WORKFLOW_GATE_TMPDIR" \
  "XDG_CONFIG_HOME=$WORKFLOW_GATE_XDG_CONFIG" \
  "XDG_CACHE_HOME=$WORKFLOW_GATE_XDG_CACHE" \
  LC_ALL=C \
  LANG=C \
  TZ=UTC \
  bash --noprofile --norc scripts/check-mathematical-workflow-pdf.sh "$MODE" \
    2>"$WORKFLOW_GATE_STDERR"; then
  WORKFLOW_GATE_STATUS=0
else
  WORKFLOW_GATE_STATUS=$?
fi
if [[ "$WORKFLOW_GATE_STATUS" -ne 0 || -s "$WORKFLOW_GATE_STDERR" ]]; then
  cat "$WORKFLOW_GATE_STDERR" >&2
  if [[ "$WORKFLOW_GATE_STATUS" -eq 0 ]]; then
    echo "formal PDF set: workflow gate emitted a diagnostic despite status zero" >&2
    exit 1
  fi
  echo "formal PDF set: workflow gate failed with status $WORKFLOW_GATE_STATUS" >&2
  exit "$WORKFLOW_GATE_STATUS"
fi
rm -f -- "$WORKFLOW_GATE_STDERR"
WORKFLOW_GATE_STDERR=""
rm -rf -- "$WORKFLOW_GATE_XDG_ROOT"
WORKFLOW_GATE_XDG_ROOT=""
trap - EXIT INT TERM
scripts/check-support-change-tolerant-sxpid-pdf.sh "$MODE"
scripts/check-mathematical-results-guide-pdf.sh "$MODE"
scripts/check-numerical-assurance-pdf.sh "$MODE"
scripts/check-numerical-assurance-pdf-self-test.sh
scripts/check-pid2-represented-coordinate-assurance-pdf.sh "$MODE"
scripts/check-pid-sensor-placement-and-galadriel-guide-pdf.sh "$MODE"
scripts/check-cross-implementation-reverification-pdf.sh "$MODE"
python3 -I -B scripts/check-stopped-prefix-probability-pdf-self-test.py
python3 -O -I -B scripts/check-stopped-prefix-probability-pdf-self-test.py
scripts/check-stopped-prefix-probability-pdf.sh "$MODE"
scripts/check-fault-tolerant-shared-exclusions-pdf.sh "$MODE"
scripts/check-sxpid3-source-marginal-audit-pdf.sh "$MODE"
scripts/check-two-source-sxpid-count-atom-bridge-pdf.sh "$MODE"
scripts/check-canonical-count-tables-pdf.sh "$MODE"

# The new mean exposition admits exact reviewed bytes only; retain fresh build evidence.
if [[ "$MODE" == "--exact" ]]; then
  MEAN_BUILD_PARENT="$(mktemp -d "$FORMAL_TMP_ROOT/pid-rs-mean-publication.XXXXXX")"
  python3 -I -S -B scripts/build-prefix-mgw-mean-pdf.py --exact --check --work-dir "$MEAN_BUILD_PARENT/build"
else
  if python3 -I -S -B scripts/build-prefix-mgw-mean-pdf.py --cross-toolchain; then
    echo "formal PDF set: mean exposition cross-toolchain mode unexpectedly accepted" >&2
    exit 1
  else
    MEAN_CROSS_STATUS=$?
  fi
  if [[ "$MEAN_CROSS_STATUS" -ne 2 ]]; then
    echo "formal PDF set: mean exposition refusal returned $MEAN_CROSS_STATUS, expected 2" >&2
    exit 1
  fi
fi

# Recorded sensors retain discovery separately from an admitted exact reference.
OCCUPANCY_CONTROL_PARENT="$(mktemp -d "$FORMAL_TMP_ROOT/pid-rs-recorded-sensors-controls.XXXXXX")"
python3 -I -S -B scripts/check-recorded-office-sensors-pdf-self-test.py --work-dir "$OCCUPANCY_CONTROL_PARENT/normal"
python3 -O -I -S -B scripts/check-recorded-office-sensors-pdf-self-test.py --work-dir "$OCCUPANCY_CONTROL_PARENT/optimized"
if [[ "$MODE" == "--exact" ]]; then
  if [[ -z "${PID_RS_OCCUPANCY_TEX_ROOT:-}" ]]; then
    echo "formal PDF set: exact recorded sensors require PID_RS_OCCUPANCY_TEX_ROOT" >&2
    exit 2
  fi
  OCCUPANCY_BUILD_PARENT="$(mktemp -d "$FORMAL_TMP_ROOT/pid-rs-recorded-sensors.XXXXXX")"
  python3 -I -S -B scripts/build-recorded-office-sensors-pdf.py --exact --check --tex-root "$PID_RS_OCCUPANCY_TEX_ROOT" --work-dir "$OCCUPANCY_BUILD_PARENT/build"
else
  if python3 -I -S -B scripts/build-recorded-office-sensors-pdf.py --cross-toolchain; then
    echo "formal PDF set: recorded sensors cross-toolchain mode unexpectedly accepted" >&2
    exit 1
  else
    OCCUPANCY_CROSS_STATUS=$?
  fi
  if [[ "$OCCUPANCY_CROSS_STATUS" -ne 2 ]]; then
    echo "formal PDF set: recorded sensors refusal returned $OCCUPANCY_CROSS_STATUS, expected 2" >&2
    exit 1
  fi
fi

# Finite MGW retains discovery separately from an admitted exact reference.
MGW_FIXED_WORLD_CONTROL_PARENT="$(mktemp -d "$FORMAL_TMP_ROOT/pid-rs-mgw-fixed-world-controls.XXXXXX")"
python3 -I -S -B scripts/check-mgw-fixed-world-pdf-self-test.py --work-dir "$MGW_FIXED_WORLD_CONTROL_PARENT/normal"
python3 -O -I -S -B scripts/check-mgw-fixed-world-pdf-self-test.py --work-dir "$MGW_FIXED_WORLD_CONTROL_PARENT/optimized"
if [[ "$MODE" == "--exact" ]]; then
  if [[ -z "${PID_RS_MGW_FIXED_WORLD_TEX_ROOT:-}" ]]; then
    echo "formal PDF set: exact finite MGW requires PID_RS_MGW_FIXED_WORLD_TEX_ROOT" >&2
    exit 2
  fi
  MGW_FIXED_WORLD_BUILD_PARENT="$(mktemp -d "$FORMAL_TMP_ROOT/pid-rs-mgw-fixed-world.XXXXXX")"
  python3 -I -S -B scripts/build-mgw-fixed-world-pdf.py --exact --check --tex-root "$PID_RS_MGW_FIXED_WORLD_TEX_ROOT" --work-dir "$MGW_FIXED_WORLD_BUILD_PARENT/build"
else
  if python3 -I -S -B scripts/build-mgw-fixed-world-pdf.py --cross-toolchain; then
    echo "formal PDF set: finite MGW cross-toolchain mode unexpectedly accepted" >&2
    exit 1
  else
    MGW_FIXED_WORLD_CROSS_STATUS=$?
  fi
  if [[ "$MGW_FIXED_WORLD_CROSS_STATUS" -ne 2 ]]; then
    echo "formal PDF set: finite MGW refusal returned $MGW_FIXED_WORLD_CROSS_STATUS, expected 2" >&2
    exit 1
  fi
fi

# The finite target-copy note has a committed-source builder. Its exact relation is
# source Markdown/SVG -> same-profile PDF bytes; cross-toolchain equivalence is intentionally
# refused because no reviewed alternate producer profile exists.
python3 -I -S -B scripts/check-finite-target-copy-mgw-pdf-self-test.py
python3 -O -I -S -B scripts/check-finite-target-copy-mgw-pdf-self-test.py
if [[ "$MODE" == "--exact" ]]; then
  if [[ -z "${PID_RS_MGW_TARGET_COPY_TEX_ROOT:-}" ]]; then
    echo "formal PDF set: exact target-copy MGW requires PID_RS_MGW_TARGET_COPY_TEX_ROOT" >&2
    exit 2
  fi
  MGW_TARGET_COPY_BUILD_PARENT="$(mktemp -d "$FORMAL_TMP_ROOT/pid-rs-mgw-target-copy.XXXXXX")"
  python3 -I -S -B scripts/build-finite-target-copy-mgw-pdf.py --check --tex-root "$PID_RS_MGW_TARGET_COPY_TEX_ROOT" --work-dir "$MGW_TARGET_COPY_BUILD_PARENT/build"
else
  if python3 -I -S -B scripts/build-finite-target-copy-mgw-pdf.py --cross-toolchain; then
    echo "formal PDF set: finite target-copy cross-toolchain mode unexpectedly accepted" >&2
    exit 1
  else
    MGW_TARGET_COPY_CROSS_STATUS=$?
  fi
  if [[ "$MGW_TARGET_COPY_CROSS_STATUS" -ne 2 ]]; then
    echo "formal PDF set: finite target-copy refusal returned $MGW_TARGET_COPY_CROSS_STATUS, expected 2" >&2
    exit 1
  fi
fi

# No alternate producer profile relates either bias PDF to a Linux/cross-toolchain build.
# Exact controls and reproduction already ran at the early finite-registration boundary above.
if [[ "$MODE" == "--cross-toolchain" ]]; then
  for BIAS_KIND in full summary; do
    if python3 -I -S -B scripts/build-prefix-mgw-bias-pdf.py --kind "$BIAS_KIND" --cross-toolchain; then
      echo "formal PDF set: $BIAS_KIND bias cross-toolchain mode unexpectedly accepted" >&2
      exit 1
    else
      BIAS_CROSS_STATUS=$?
    fi
    if [[ "$BIAS_CROSS_STATUS" -ne 2 ]]; then
      echo "formal PDF set: $BIAS_KIND bias refusal returned $BIAS_CROSS_STATUS, expected 2" >&2
      exit 1
    fi
  done
fi

# BEGIN DERIVATIVE CROSS REFUSAL
if [[ "$MODE" == "--cross-toolchain" ]]; then
  for DERIVATIVE_KIND in gradient cusp; do
    if python3 -I -S -B scripts/build-mgw-derivative-notes-pdf.py --kind "$DERIVATIVE_KIND" --cross-toolchain; then
      echo "formal PDF set: $DERIVATIVE_KIND derivative-note cross-toolchain mode unexpectedly accepted" >&2
      exit 1
    else
      DERIVATIVE_CROSS_STATUS=$?
    fi
    if [[ "$DERIVATIVE_CROSS_STATUS" -ne 2 ]]; then
      echo "formal PDF set: $DERIVATIVE_KIND derivative-note refusal returned $DERIVATIVE_CROSS_STATUS, expected 2" >&2
      exit 1
    fi
  done
fi
# END DERIVATIVE CROSS REFUSAL

# BEGIN EMBODIED SENSOR CROSS REFUSAL
# Neither sensor publication has an admitted alternate producer relation.
if [[ "$MODE" == "--cross-toolchain" ]]; then
  for EMBODIED_SENSOR_KIND in full overview; do
    if python3 -I -S -B scripts/build-embodied-sensor-pdfs.py --kind "$EMBODIED_SENSOR_KIND" --cross-toolchain; then
      echo "formal PDF set: $EMBODIED_SENSOR_KIND embodied-sensor cross-toolchain mode unexpectedly accepted" >&2
      exit 1
    else
      EMBODIED_SENSOR_CROSS_STATUS=$?
    fi
    if [[ "$EMBODIED_SENSOR_CROSS_STATUS" -ne 2 ]]; then
      echo "formal PDF set: $EMBODIED_SENSOR_KIND embodied-sensor refusal returned $EMBODIED_SENSOR_CROSS_STATUS, expected 2" >&2
      exit 1
    fi
  done
fi
# END EMBODIED SENSOR CROSS REFUSAL

# BEGIN SOURCE COUPLING CROSS REFUSAL
if [[ "$MODE" == "--cross-toolchain" ]]; then
  if python3 -I -S -B scripts/build-source-coupling-compression-pdf.py --cross-toolchain; then
    echo "formal PDF set: source-coupling cross-toolchain mode unexpectedly accepted" >&2
    exit 1
  else
    SOURCE_COUPLING_CROSS_STATUS=$?
  fi
  if [[ "$SOURCE_COUPLING_CROSS_STATUS" -ne 2 ]]; then
    echo "formal PDF set: source-coupling refusal returned $SOURCE_COUPLING_CROSS_STATUS, expected 2" >&2
    exit 1
  fi
fi
# END SOURCE COUPLING CROSS REFUSAL

if [[ "$MODE" == "--exact" ]]; then
  echo "OK: every declared formal paper passed declared same-toolchain typesetting diagnostics; current bias, derivative-note, and embodied-sensor inert source/data controls and source-coupling PDF/controller controls passed in normal and optimized Python; committed-byte relations are exact, including the root blueprint, post-publication custody receipt, and source-coupling report, and the source and renderer-fragment inventories are exact"
else
  echo "OK: every declared paper with a reviewed cross-toolchain profile passed its declared bounded typesetting diagnostics; the root blueprint, post-publication custody receipt, mean exposition, recorded-sensor document, finite MGW paper, target-copy MGW note, full bias paper, bias summary, gradient paper, support-change cusp, embodied-sensor full paper, embodied-sensor overview and source-coupling report intentionally have no accepted cross-toolchain relation, and all thirteen status-2 refusals plus the source and renderer-fragment inventories are exact"
fi
