#!/usr/bin/env bash
set -euo pipefail

ROOT="$(CDPATH='' cd -- "$(dirname "${BASH_SOURCE[0]}")/.." && pwd -P)"
SOURCE="$ROOT/audit/evidence/cross-implementation-reverification-2026-09-26.md"
PDF="$ROOT/output/pdf/cross-implementation-reverification.pdf"
BUILDER="$ROOT/scripts/build-cross-implementation-reverification-pdf.sh"
HEADER="$ROOT/audit/formal/latex/cross-implementation-reverification/publication.tex"
FILTER="$ROOT/audit/formal/latex/cross-implementation-reverification/filter.lua"
TAGPDF_OPENACTION_COMPAT="$ROOT/audit/formal/latex/mathematical-results-guide/tagpdf-openaction-compat.tex"
CHECK_NAME="Cross-implementation re-verification PDF check"
EXPECTED_PAGES="26"
MODE="${1:---exact}"

if [[ $# -gt 1 || ( "$MODE" != "--exact" && "$MODE" != "--cross-toolchain" ) ]]; then
  echo "usage: $0 [--exact|--cross-toolchain]" >&2
  exit 2
fi

for command_name in awk cmp find grep mktemp pdffonts pdfinfo pdftoppm pdftotext python3 rm shasum tr; do
  command -v "$command_name" >/dev/null 2>&1 || {
    echo "$CHECK_NAME failed: missing command: $command_name" >&2
    exit 1
  }
done

required_inputs=(
  "$SOURCE"
  "$PDF"
  "$BUILDER"
  "$HEADER"
  "$FILTER"
  "$TAGPDF_OPENACTION_COMPAT"
)
for required in "${required_inputs[@]}"; do
  [[ -f "$required" && ! -L "$required" ]] || {
    echo "$CHECK_NAME failed: required input is absent, nonregular, or symbolic: $required" >&2
    exit 1
  }
done

tmp_root="$(mktemp -d "${TMPDIR:-/tmp}/pid-rs-cross-implementation-reverification-check.XXXXXX")"
cleanup() {
  rm -rf -- "$tmp_root"
}
trap cleanup EXIT

python3 "$ROOT/scripts/check-markdown-math.py" "$SOURCE"

source_digest_record="$tmp_root/source-digests.txt"
(
  cd "$ROOT"
  shasum -a 256 \
    "audit/evidence/cross-implementation-reverification-2026-09-26.md" \
    "audit/formal/latex/cross-implementation-reverification/publication.tex" \
    "audit/formal/latex/cross-implementation-reverification/filter.lua" \
    "audit/formal/latex/pid-rs-report-tables.sty" \
    "audit/formal/latex/pid-rs-workflow-publication.sty" \
    "audit/formal/latex/mathematical-results-guide/tagpdf-openaction-compat.tex"
) >"$source_digest_record"
expected_trailer_id="$(shasum -a 256 "$source_digest_record" | awk '{print toupper(substr($1, 1, 32))}')"
[[ "$expected_trailer_id" =~ ^[0-9A-F]{32}$ ]] || {
  echo "$CHECK_NAME failed: expected source-derived trailer ID is malformed" >&2
  exit 1
}

rebuilt="$tmp_root/rebuilt.pdf"
"$BUILDER" --output "$rebuilt"

validate_pdf() {
  local candidate="$1"
  local label="$2"
  local info="$tmp_root/$label.pdfinfo"
  local fonts="$tmp_root/$label.pdffonts"
  local text="$tmp_root/$label.txt"
  local normalized_text="$tmp_root/$label-normalized.txt"
  local render_prefix="$tmp_root/$label-page"

  LC_ALL=C pdfinfo "$candidate" >"$info"
  for required_info in \
      "^Pages:[[:space:]]+${EXPECTED_PAGES}$" \
      '^Tagged:[[:space:]]+yes$' \
      '^Suspects:[[:space:]]+no$' \
      '^Form:[[:space:]]+none$' \
      '^JavaScript:[[:space:]]+no$' \
      '^Encrypted:[[:space:]]+no$' \
      '^Page size:[[:space:]]+595\.276 x 841\.89 pts \(A4\)$' \
      '^Page rot:[[:space:]]+0$' \
      '^PDF version:[[:space:]]+1\.7$'; do
    grep -Eq "$required_info" "$info" || {
      echo "$CHECK_NAME failed: $label metadata omitted: $required_info" >&2
      exit 1
    }
  done

  LC_ALL=C pdffonts "$candidate" >"$fonts"
  awk '
    NR > 2 {
      rows += 1
      if ($(NF - 4) != "yes") bad = 1
    }
    END { exit (!rows || bad) }
  ' "$fonts" || {
    cat "$fonts" >&2
    echo "$CHECK_NAME failed: $label has a missing or nonembedded font" >&2
    exit 1
  }

  LC_ALL=C pdftotext -layout "$candidate" "$text"
  LC_ALL=C tr '\f\n\r\t' '    ' <"$text" | LC_ALL=C tr -s ' ' >"$normalized_text"
  for sentinel in \
      'PID-RS TECHNICAL REPORT SERIES' \
      'Percentile indices: defect and fix' \
      'Why the retired binary64 test reported ratios above one' \
      'Exact tests on the seeded laws' \
      '0.9999996544072924' \
      'Why a tolerance cannot certify equality.' \
      'Checking the reason for each refusal' \
    'Correction: intrinsic-dimension provenance' \
      'Rust implementation and computational cost' \
      'Routes considered' \
      'Correction of the equality example' \
      'the centre and leaf are one key' \
      'both loads vanish' \
      'High-precision ratio' \
      'rank need not be uniform' \
      'error of the second sum from one' \
      'order-statistic argument' \
      'Paired Gaussian reference diagnostic' \
      'Reference-only MC SE' \
      'Semantic audit of the formal packages' \
      'cargo test --locked --release -p pid-core --all-features' \
      'Levina and Bickel' \
      'A. Makkeh, A. J. Gutknecht and M. Wibral (2021)'; do
    grep -Fq "$sentinel" "$normalized_text" || {
      echo "$CHECK_NAME failed: $label omitted reviewed text: $sentinel" >&2
      exit 1
    }
  done
  if grep -Eq '\\begin\{|\\end\{|\$\$|\\[[:alpha:]]+|�' "$text"; then
    echo "$CHECK_NAME failed: $label contains raw TeX, replacement glyphs, or stale absence text" >&2
    exit 1
  fi

  python3 -I -B - "$candidate" "$expected_trailer_id" "$EXPECTED_PAGES" <<'PY'
import sys
from urllib.parse import urlparse

import pypdf
from pypdf import PdfReader
from pypdf.generic import ArrayObject, BooleanObject, DictionaryObject, IndirectObject

path = sys.argv[1]
expected_id = bytes.fromhex(sys.argv[2])
expected_pages = int(sys.argv[3])

def dereference(value):
    return value.get_object() if isinstance(value, IndirectObject) else value

def fail(message):
    raise SystemExit(f"cross-implementation re-verification PDF object check failed: {message}")

if pypdf.__version__ != "7.4.2":
    fail(f"unaudited pypdf version: {pypdf.__version__}")
reader = PdfReader(path, strict=True)
if len(reader.pages) != expected_pages:
    fail("page count changed")
root = reader.trailer["/Root"]
if str(root.get("/Lang")) != "en-US":
    fail("catalog language is not en-US")
mark_info = dereference(root.get("/MarkInfo"))
marked = mark_info.get("/Marked") if isinstance(mark_info, DictionaryObject) else None
if not isinstance(marked, BooleanObject) or marked.value is not True:
    fail("tagged-document MarkInfo is absent")
if root.get("/StructTreeRoot") is None:
    fail("structure tree is absent")
for key in ("/AcroForm", "/AA", "/AF", "/Collection", "/Perms"):
    if root.get(key) is not None:
        fail(f"catalog contains forbidden {key}")
names = dereference(root.get("/Names"))
if isinstance(names, DictionaryObject):
    for key in ("/JavaScript", "/EmbeddedFiles"):
        if names.get(key) is not None:
            fail(f"catalog names contain forbidden {key}")

trailer_ids = reader.trailer.get("/ID")
if not isinstance(trailer_ids, ArrayObject) or len(trailer_ids) != 2:
    fail("trailer ID is not a duplicated pair")
actual_ids = []
for value in trailer_ids:
    raw = getattr(value, "original_bytes", None)
    if raw is None and isinstance(value, bytes):
        raw = bytes(value)
    if raw is None:
        fail("trailer ID member is not a byte string")
    actual_ids.append(raw)
if actual_ids != [expected_id, expected_id]:
    fail("trailer ID is not source derived")

open_action = dereference(root.get("/OpenAction"))
if not isinstance(open_action, DictionaryObject) or str(open_action.get("/S")) != "/GoTo":
    fail("catalog OpenAction is not a bounded internal GoTo")
destination = dereference(open_action.get("/D"))
if not isinstance(destination, ArrayObject) or len(destination) != 2 or str(destination[1]) != "/Fit":
    fail("catalog OpenAction destination is malformed")
target = destination[0]
first_page = reader.pages[0].indirect_reference
if not isinstance(target, IndirectObject) or first_page is None:
    fail("catalog OpenAction target is not an indirect page")
if (target.idnum, target.generation) != (first_page.idnum, first_page.generation):
    fail("catalog OpenAction does not target page one")

forbidden_action_kinds = {
    "/ImportData", "/JavaScript", "/Launch", "/Movie", "/Named", "/Rendition",
    "/ResetForm", "/RichMedia", "/SetOCGState", "/Sound", "/SubmitForm", "/Thread",
}
allowed_action_kinds = {"/GoTo", "/GoToR", "/URI"}
action_counts = {kind: 0 for kind in allowed_action_kinds}
expected_repository_uris = {
    "https://github.com/sepahead/pid-rs/blob/main/CITATION.cff",
    "https://github.com/sepahead/pid-rs/blob/main/DEPENDENCY_COLORED_SXPID_CONCENTRATION.md",
    "https://github.com/sepahead/pid-rs/blob/main/PID_MATHEMATICAL_AUDIT_PROTOCOL.md",
    "https://github.com/sepahead/pid-rs/blob/main/SUPPORT_CHANGE_TOLERANT_AVERAGED_SXPID_CONTINUITY.md",
    "https://github.com/sepahead/pid-rs/blob/main/audit/evidence/cross-implementation-reverification-2026-09-26/MANIFEST.json",
    "https://github.com/sepahead/pid-rs/blob/main/audit/evidence/cross-implementation-reverification-2026-09-26/REVIEW.md",
    "https://github.com/sepahead/pid-rs/blob/main/audit/evidence/cross-implementation-reverification-2026-09-26/python/archive/check_one_lambda_binary64_v1.py",
    "https://github.com/sepahead/pid-rs/blob/main/audit/evidence/cross-implementation-reverification-2026-09-26/python/archive/diagnose_one_lambda_binary64_v1.py",
    "https://github.com/sepahead/pid-rs/blob/main/audit/evidence/cross-implementation-reverification-2026-09-26/python/check_continuous.py",
    "https://github.com/sepahead/pid-rs/blob/main/audit/evidence/cross-implementation-reverification-2026-09-26/python/check_discrete.py",
    "https://github.com/sepahead/pid-rs/blob/main/audit/evidence/cross-implementation-reverification-2026-09-26/python/check_one_lambda.py",
    "https://github.com/sepahead/pid-rs/blob/main/audit/evidence/cross-implementation-reverification-2026-09-26/python/check_percentile_index.py",
    "https://github.com/sepahead/pid-rs/blob/main/audit/evidence/cross-implementation-reverification-2026-09-26/python/check_smt_obligations.py",
    "https://github.com/sepahead/pid-rs/blob/main/audit/evidence/cross-implementation-reverification-2026-09-26/python/checker_self_test.py",
    "https://github.com/sepahead/pid-rs/blob/main/audit/evidence/cross-implementation-reverification-2026-09-26/python/checker_self_test_v2.py",
    "https://github.com/sepahead/pid-rs/blob/main/audit/evidence/cross-implementation-reverification-2026-09-26/results/hostile-input-observer-2026-11-25.json",
    "https://github.com/sepahead/pid-rs/blob/main/audit/evidence/cross-implementation-reverification-2026-09-26/results/check_continuous.txt",
    "https://github.com/sepahead/pid-rs/blob/main/audit/evidence/cross-implementation-reverification-2026-09-26/results/check_discrete.txt",
    "https://github.com/sepahead/pid-rs/blob/main/audit/evidence/cross-implementation-reverification-2026-09-26/results/check_one_lambda.txt",
    "https://github.com/sepahead/pid-rs/blob/main/audit/evidence/cross-implementation-reverification-2026-09-26/python/check_one_lambda_integer.py",
    "https://github.com/sepahead/pid-rs/blob/main/audit/evidence/cross-implementation-reverification-2026-09-26/python/exact_local_bound.py",
    "https://github.com/sepahead/pid-rs/blob/main/audit/evidence/cross-implementation-reverification-2026-09-26/FINITE-CONTINUITY.md",
    "https://github.com/sepahead/pid-rs/blob/main/audit/evidence/cross-implementation-reverification-2026-09-26/results/one_lambda_independent.json",
    "https://github.com/sepahead/pid-rs/blob/main/audit/evidence/cross-implementation-reverification-2026-09-26/results/publication-profile-rebuilds.txt",
    "https://github.com/sepahead/pid-rs/blob/main/audit/evidence/cross-implementation-reverification-2026-09-26/results/reproduction-confirmation.txt",
    "https://github.com/sepahead/pid-rs/blob/main/audit/evidence/cross-implementation-reverification-2026-09-26/results/test_suite_0e96b2b.log",
    "https://github.com/sepahead/pid-rs/blob/main/audit/evidence/cross-implementation-reverification-2026-09-26/results/test_suite_d1f401a.log",
    "https://github.com/sepahead/pid-rs/blob/main/audit/evidence/cross-implementation-reverification-2026-09-26/results/timing_0e96b2b.txt",
    "https://github.com/sepahead/pid-rs/blob/main/audit/evidence/cross-implementation-reverification-2026-09-26/rust/audit_dump_continuous.rs",
    "https://github.com/sepahead/pid-rs/blob/main/audit/evidence/cross-implementation-reverification-2026-09-26/rust/audit_dump_discrete.rs",
    "https://github.com/sepahead/pid-rs/blob/main/crates/pid-core/tests/support_change_tolerant_sxpid_oracle.rs",
    "https://github.com/sepahead/pid-rs/blob/main/crates/pid-core/tests/sxpid_gaussian_oracle.rs",
    "https://github.com/sepahead/pid-rs/blob/main/audit/evidence/cross-implementation-reverification-2026-09-26/results/continuous-gaussian-diagnostic-2026-09-27.json",
    'https://github.com/sepahead/pid-rs/blob/main/audit/evidence/cross-implementation-reverification-2026-09-26/results/checker-rejection-correction.json',
}
observed_repository_uris = set()
form_xobjects = set()
for page_index, page in enumerate(reader.pages):
    resources = dereference(page.get("/Resources"))
    xobjects = dereference(resources.get("/XObject")) if isinstance(resources, DictionaryObject) else None
    if isinstance(xobjects, DictionaryObject):
        for value in xobjects.values():
            reference = value if isinstance(value, IndirectObject) else getattr(value, "indirect_reference", None)
            obj = dereference(value)
            if isinstance(obj, DictionaryObject) and str(obj.get("/Subtype")) == "/Form" and isinstance(reference, IndirectObject):
                form_xobjects.add((reference.idnum, reference.generation))
    annotations = dereference(page.get("/Annots"))
    if annotations is None:
        continue
    if not isinstance(annotations, ArrayObject):
        fail(f"page {page_index + 1} annotations are malformed")
    for annotation_ref in annotations:
        annotation = dereference(annotation_ref)
        if not isinstance(annotation, DictionaryObject) or str(annotation.get("/Subtype")) != "/Link":
            fail(f"page {page_index + 1} contains a non-link annotation")
        action = dereference(annotation.get("/A"))
        if action is None:
            if annotation.get("/Dest") is None:
                fail(f"page {page_index + 1} link has neither action nor destination")
            action_counts["/GoTo"] += 1
            continue
        if not isinstance(action, DictionaryObject):
            fail(f"page {page_index + 1} link action is malformed")
        kind = str(action.get("/S"))
        if kind in forbidden_action_kinds or kind not in allowed_action_kinds:
            fail(f"page {page_index + 1} contains forbidden or unknown action {kind}")
        action_counts[kind] += 1
        if kind == "/URI":
            uri = str(action.get("/URI"))
            parsed = urlparse(uri)
            if parsed.scheme == "https" and parsed.netloc:
                if uri.startswith("https://github.com/sepahead/pid-rs/blob/main/"):
                    observed_repository_uris.add(uri)
                continue
            fail(f"page {page_index + 1} contains a non-HTTPS URI")
if len(form_xobjects) != 1:
    fail(f"form XObject inventory changed: {len(form_xobjects)}")
if observed_repository_uris != expected_repository_uris:
    fail(f"repository-navigation URI inventory changed: {sorted(observed_repository_uris)}")
expected_action_counts = {"/GoTo": 0, "/GoToR": 0, "/URI": 56}
if action_counts != expected_action_counts:
    fail(f"navigation inventory changed: {action_counts}")
print(
    "pdf-objects=GO "
    f"pages={len(reader.pages)} forms={len(form_xobjects)} "
    f"goto={action_counts['/GoTo']} uri={action_counts['/URI']} gotor={action_counts['/GoToR']}"
)
PY

  pdftoppm -f 1 -l "$EXPECTED_PAGES" -r 36 -png "$candidate" "$render_prefix" >/dev/null 2>&1
  local rendered_count
  rendered_count="$(find "$tmp_root" -maxdepth 1 -type f -name "$label-page-*.png" -size +0c | wc -l | awk '{print $1}')"
  [[ "$rendered_count" == "$EXPECTED_PAGES" ]] || {
    echo "$CHECK_NAME failed: $label did not render all $EXPECTED_PAGES nonempty pages" >&2
    exit 1
  }
}

validate_pdf "$PDF" committed
validate_pdf "$rebuilt" rebuilt

if [[ "$MODE" == "--exact" ]]; then
  cmp -s "$rebuilt" "$PDF" || {
    echo "$CHECK_NAME failed: committed PDF is stale or not same-toolchain reproducible" >&2
    exit 1
  }
else
  pdftotext -layout "$PDF" "$tmp_root/committed-layout.txt"
  pdftotext -layout "$rebuilt" "$tmp_root/rebuilt-layout.txt"
  cmp -s "$tmp_root/committed-layout.txt" "$tmp_root/rebuilt-layout.txt" || {
    echo "$CHECK_NAME failed: cross-toolchain extracted layout text changed" >&2
    exit 1
  }
  pdfinfo "$PDF" | grep -E '^(Pages|Page size):' >"$tmp_root/committed-geometry.txt"
  pdfinfo "$rebuilt" | grep -E '^(Pages|Page size):' >"$tmp_root/rebuilt-geometry.txt"
  cmp -s "$tmp_root/committed-geometry.txt" "$tmp_root/rebuilt-geometry.txt" || {
    echo "$CHECK_NAME failed: cross-toolchain page geometry changed" >&2
    exit 1
  }
fi

printf 'OK: cross-implementation re-verification PDF mode=%s pages=%s sha256=%s\n' \
  "$MODE" "$EXPECTED_PAGES" "$(shasum -a 256 "$PDF" | awk '{print $1}')"
