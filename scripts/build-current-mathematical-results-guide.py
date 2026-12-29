"""Build the current results guide or verify its source, PDF and navigation profile."""
import argparse
import hashlib
import sys
import os
from pathlib import Path
import re
import shutil
import subprocess
import tempfile
from xml.sax.saxutils import escape


ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
import current_guide

SOURCE = ROOT / "audit/formal/latex/mathematical-results-guide-current/print.md.in"
STYLE = ROOT / "audit/formal/latex"
PROFILE_DIR = STYLE / "mathematical-results-guide-current"
COMMITTED = ROOT / "output/pdf/mathematical-results-guide-current.pdf"
BASE = "https://github.com/sepahead/pid-rs/blob/main/"


def digest(path):
    if path.is_symlink() or not path.is_file():
        raise ValueError(f"expected a direct regular file: {path}")
    return hashlib.sha256(path.read_bytes()).hexdigest()


def command(args, *, work=None, env=None):
    # Each complete TeX pass now typesets 330 pages. The old 120-second
    # budget for 86 pages expired while rendering the 94th page on a busy
    # host. A timeout is still a failure. Keep the shorter limit for readers.
    limit = 600 if args[0] == "lualatex" else 120
    result = subprocess.run(args, cwd=work, env=env, capture_output=True, timeout=limit)
    if result.returncode:
        raise ValueError(result.stderr.decode(errors="replace")[-1800:]
                         + result.stdout.decode(errors="replace")[-2800:])
    return result.stdout.decode(errors="replace")


def inputs(profile):
    for name, expected in profile["inputs"].items():
        if digest(ROOT / name) != expected:
            raise ValueError(f"source differs from the reviewed edition: {name}")


# Each page reference on the first page must end at the right subject.
# For repeated headings name a phrase specific to the study as well.
OPENING = (
    ("pages 110–112", "Can one robot record replace the other?",
     "What does the new bound add on these transfers?"),
    ("Page 167", "Which applications matter most?"),
    ("Pages 7–10", "A stored bit on 651 neuron simulation settings",
     "A software check on measured force and torque"),
    ("pages 31–37", "From a count file to 108 real information values",
     "Can one small-number cutoff preserve the right sign?"),
    ("54–78", "When optimal prediction cannot rank two pooling rules",
     "Six report values can preserve less than five"),
    ("79–86", "How many neural readings must be kept together?",
     "What did the additional mathematics change?"),
    ("87–98", "Does more synergy mean fewer mistakes?",
     "These are constructed populations. There are two categorical inputs"),
    ("99–118", "When is a different name harmless?",
     "expands a table to three integer columns"),
    ("119–166", "Does a second reading improve a forecast?",
     "Which guarantees survive the change of acquisition?"),
    ("Pages 168–183", "Should a platform pay for a second reading?",
     "What exactly did the formal checks establish?"),
    ("Pages 184–207", "Can we trust the sign of a very small contribution?",
     "These checks use finite joint counts and exact rational arithmetic"),
    ("Page 208", "Why the nominal 95% range has coverage 64/81"),
    ("Pages 209–237", "What did a proof or a test establish?",
     "Availability-weighted gain"),
    ("Pages 306–325", "Which simulation changed the command?",
     "The client limits input"),
    ("Pages 326–330", "Can we tell whether the room is occupied?",
     "The exact calculation needs only the eight"),
    ("Pages 238–245", "How far can four atoms move when one input stops varying?",
     "What the binary bound cannot guarantee"),
    ("Pages 246–268", "Can we recover the acceleration a simulator requested?",
     "What does it cost to check the export?"),
    ("Pages 269–305", "Can a bound on disagreement train a useful controller?",
     "What must be stored during and after training?"),
)
CROSS = (
    (6, "on page 2", "What is the information in one observation?"),
    (7, "from page 5", "Why do five terms measure the addition of a third input?"),
    (14, "Page 6", "Which statements transfer to data or software?"),
    (30, "on page 62", "Which part of a report does the proof check?"),
    (64, "on page 54", "When optimal prediction cannot rank two pooling rules"),
    (65, "on page 64", "A worse forecast can retain more information"),
    (66, "on page 65", "A controller with only one threshold can choose differently"),
    (67, "on page 63", "These comparisons use the"),
    (98, "on page 89", "Derive both measures from the same cells"),
)


# Ranges in the maintained entry points. Bind both ends to the printed subject.
PORTALS = (
    ("README.md", "pages 54–60 and 64–67", (54, 60, 64, 67)),
    ("SESSION_HANDOFF.md", "pages 87–98", (87, 98)),
    ("SESSION_HANDOFF.md", "pages 68–86", (68, 86)),
    ("SESSION_HANDOFF.md", "pages 64–67", (64, 67)),
    ("audit/research/independent-categorical-order/EVIDENCE.md", "guide page 43", (43,)),
    ("audit/research/partition-agreement/README.md", "pages 99–118", (99, 118)),
    ("audit/research/recorded-imaging/README.md", "from page 119", (119,)),
    ("audit/research/symmetric-response/README.md", "pages 87–98", (87, 98)),
    ("audit/research/symmetric-response/README.md", "equation on page 93", (93,)),
    ("audit/research/symmetric-response/README.md", "Page 96 derives", (96,)),
    ("audit/research/sensor-decisions/EXTENSION.md", "printed pages 68–86", (68, 86)),
    ("audit/research/sensor-decisions/EXTENSION.md", "calculation on [page 75]", (75,)),
    ("audit/research/sensor-decisions/README.md", "pages 54–63", (54, 63)),
    ("audit/research/sensor-decisions/README.md", "pages 68–78", (68, 78)),
    ("audit/research/sensor-decisions/README.md", "pages 79–85", (79, 85)),
    ("audit/research/sensor-decisions/README.md", "statistical results on page 86", (86,)),
    ("audit/research/result-map/binary/REVIEW.md", "pages 238–245", (238, 245)),
    ("audit/research/wrist-command/REPLAY.md", "pages 246–268", (246, 268)),
    ("audit/research/spiking-readout/REPLAY.md", "pages 269–305", (269, 305)),
    ("audit/research/wrist-command/REPLAY.md", "pages 306–325", (306, 325)),
    ("audit/research/result-map/README.md", "pages 326–330", (326, 330)),
)
SUBJECT = {
    43: "How many independent test tables do we need?",
    54: "When optimal prediction cannot rank two pooling rules",
    60: "Which sensor belongs at the third location?",
    63: "These comparisons use the",
    64: "A worse forecast can retain more information",
    67: "A report is also an observation",
    68: "How many readings must match?",
    75: "Can the controller undo a poor forecast?",
    78: "Six report values can preserve less than five",
    79: "How many neural readings must be kept together?",
    85: "What can the grouped result decide?",
    86: "What did the additional mathematics change?",
    87: "Does more synergy mean fewer mistakes?",
    93: "The same BROJA atoms can conceal an alarm",
    96: "A check on the symmetry assumption",
    98: "on page 89",
    99: "When is a different name harmless?",
    118: OPENING[7][2],
    119: "Does a second reading improve a forecast?",
    238: OPENING[-3][1],
    245: OPENING[-3][2],
    246: OPENING[-2][1],
    268: OPENING[-2][2],
    269: OPENING[-1][1],
    305: OPENING[-1][2],
    306: OPENING[-5][1],
    325: OPENING[-5][2],
    326: OPENING[-4][1],
    330: OPENING[-4][2],
}


def entry_points(pages):
    texts = {name: " ".join((ROOT / name).read_text(encoding="utf-8").split())
             for name, _, _ in PORTALS}
    flat = [" ".join(s.split()) for s in pages]

    def check(selection, contents):
        for name, label, positions in selection:
            if label not in contents[name]:
                raise ValueError(f"missing guide reference in {name}: {label}")
            if tuple(map(int, re.findall(r"\d+", label))) != positions:
                raise ValueError("guide reference numbers")
            for n in positions:
                if n > len(flat) or SUBJECT[n] not in flat[n - 1]:
                    raise ValueError(f"wrong guide topic on page {n}")

    if len(PORTALS) != 21 or {n for _, _, group in PORTALS for n in group} != set(SUBJECT):
        raise ValueError("guide entry roster")
    check(PORTALS, texts)
    for name, label, positions in PORTALS:
        try:
            check([(name, label, positions)], {name: texts[name].replace(label, "old range")})
        except ValueError as exc:
            if str(exc) != f"missing guide reference in {name}: {label}":
                raise
        else:
            raise ValueError("accepted stale guide range")


def references(pages):
    normalized = [" ".join(x.split()) for x in pages]
    for start, label, *destinations in ([(1, *entry) for entry in OPENING] + list(CROSS)):
        numbers = list(map(int, re.findall(r"\d+", label)))
        if start > len(normalized) or normalized[start-1].count(label) != 1:
            raise ValueError(f"missing locator on page {start}: {label}")
        for page, target in zip(numbers, destinations, strict=True):
            if page > len(normalized) or target not in normalized[page-1]:
                raise ValueError(f"wrong destination on page {page}: {target}")


def test_references(pages):
    references(pages)
    entry_points(pages)
    for page, old, new, diagnostic in (
        (1, "Pages 209–237", "Pages 209–236", "missing locator on page 1: Pages 209–237"),
        (245, OPENING[-3][2], "No such result", "wrong destination on page 245: " + OPENING[-3][2]),
        (1, "Pages 246–268", "Pages 246–267", "missing locator on page 1: Pages 246–268"),
        (1, "Pages 269–305", "Pages 269–304", "missing locator on page 1: Pages 269–305"),
        (246, OPENING[-2][1], "Different example", "wrong destination on page 246: " + OPENING[-2][1]),
        (268, OPENING[-2][2], "No such result", "wrong destination on page 268: " + OPENING[-2][2]),
        (269, OPENING[-1][1], "Different example", "wrong destination on page 269: " + OPENING[-1][1]),
        (305, OPENING[-1][2], "No such result", "wrong destination on page 305: " + OPENING[-1][2]),
        (1, "Pages 306–325", "Pages 306–324", "missing locator on page 1: Pages 306–325"),
        (306, OPENING[-5][1], "Different example", "wrong destination on page 306: " + OPENING[-5][1]),
        (325, OPENING[-5][2], "No such result", "wrong destination on page 325: " + OPENING[-5][2]),
        (1, "Pages 326–330", "Pages 326–329", "missing locator on page 1: Pages 326–330"),
        (326, OPENING[-4][1], "Different example", "wrong destination on page 326: " + OPENING[-4][1]),
        (330, OPENING[-4][2], "No such result", "wrong destination on page 330: " + OPENING[-4][2]),
        (1, "Page 167", "Page 131", "missing locator on page 1: Page 167"),
        (65, "on page 64", "on page 57", "missing locator on page 65: on page 64"),
        (54, OPENING[4][1], "Different example", "wrong destination on page 54: " + OPENING[4][1]),
        (118, OPENING[7][2], "Unrelated task", "wrong destination on page 118: " + OPENING[7][2]),
    ):
        changed = [" ".join(x.split()) for x in pages]
        if changed[page-1].count(old) != 1:
            raise ValueError("ambiguous navigation control")
        changed[page-1] = changed[page-1].replace(old, new)
        try:
            references(changed)
        except ValueError as exc:
            if str(exc) != diagnostic:
                raise
        else:
            raise ValueError("accepted stale navigation")


def guide_targets(text):
    """Read the guide's inline links and images. Count balanced parentheses in a DOI."""
    targets = []
    for label in re.finditer(r"\[[^\]\n]+\]\(", text):
        start = label.end()
        depth = 1
        for end in range(start, len(text)):
            c = text[end]
            if c.isspace() or c == "\\":
                raise ValueError("unexpected guide link syntax")
            if c == "(":
                depth += 1
            if c == ")":
                depth -= 1
            if depth == 0:
                if end == start:
                    raise ValueError("empty guide link")
                targets.append(text[start:end])
                break
        else:
            raise ValueError("incomplete guide link")
    if len(targets) != text.count("](") or not targets:
        raise ValueError("guide link coverage")
    return targets


def test_targets():
    doi = "https://doi.org/10.1016/S0021-9800(66)80035-2"
    example = f"[Proof]({doi}). ![Diagram](a.svg) [Proof]({doi})"
    if guide_targets(example) != [doi, "a.svg", doi]:
        raise ValueError("incomplete DOI or lost duplicate")
    for broken, reason in (
        (f"[Proof]({doi}", "incomplete guide link"),
        ("[Proof](a(b)", "incomplete guide link"),
        ("[Proof](a b)", "unexpected guide link syntax"),
        ("[Proof]()", "empty guide link"),
        ("[OK](a) ](b)", "guide link coverage"),
        ("no targets", "guide link coverage"),
    ):
        try:
            guide_targets(broken)
        except ValueError as exc:
            if str(exc) != reason:
                raise
        else:
            raise ValueError("accepted malformed guide link")


# Two measured layout readings of one exact PDF. Only the order in which
# Poppler emits aligned text differs. See web-and-print-2026-12-27.md.
ORDERINGS = {
    51: (("5,888 0.04494 Light + motion 0.222 5,738",
          "5,888 Light + motion 0.222 5,738 0.04494"),),
    123: (("define ̄ 𝑠(𝑑) by", "define 𝑠(𝑑) ̄ by"),
          ("[𝐻( ̄ 𝑠(𝑑𝑖 ))", "[𝐻(𝑠(𝑑 ̄ 𝑖 ))")),
    175: (("𝛽 ̸ ⪯𝛼𝑓 The result", "̸ 𝑓 𝛽⪯𝛼 The result"),),
}


def replace_once(text, old, new):
    if text.count(old) != 1 or old == new:
        raise ValueError(f"review the extraction of {old}")
    return text.replace(old, new)


def readings(rows):
    primary = [row[-1] for row in rows]
    second = primary.copy()
    for number, choices in ORDERINGS.items():
        for old, new in choices:
            second[number - 1] = replace_once(second[number - 1], old, new)
    for index, row in enumerate(rows):
        for phrase in row[:-1]:
            if phrase not in primary[index] or phrase not in second[index]:
                raise ValueError(f"missing reviewed text from page {index + 1}: {phrase}")
    return primary, second


def compare_pages(actual, primary, second):
    if actual != primary and actual != second:
        def differing(expected):
            return [i for i, pair in enumerate(zip(actual, expected, strict=True), 1)
                    if pair[0] != pair[1]]
        raise ValueError(f"unreviewed extracted pages: {differing(primary)}, {differing(second)}")


def test_pages(pages, rows):
    primary, second = readings(rows)
    compare_pages([" ".join(page.split()) for page in pages], primary, second)
    for correct in (primary, second):
        compare_pages(correct, primary, second)
        for page, old, new in (
                (51, "0.04494 ", "0.04495 "),
                (123, "̄", ""),
                (175, "⪯", "⪰"),
                (142, "0.64918", "0.64917"),
                (142, "0.63939 1", "0.63939 0"),
                (123, ORDERINGS[123][0][0], ORDERINGS[123][0][1]),
                (51, ORDERINGS[51][0][0], ORDERINGS[51][0][1]),
                (310, "2,560", "1,280"),
                (313, "114 of 640", "114 of 320"),
                (317, "The first coordinate", "The second coordinate"),
                (318, "four equally weighted", "four unequally weighted"),
                (319, "needs step 54", "needs step 49"),
                (321, "all 60", "only 40"),
                (327, "20/21", "21/20"),
                (328, "three and two", "two and three"),
                (1, "for December 2026", "for December 2026 extra")):
            changed = correct.copy()
            text = correct[page - 1]
            if old == "̄":
                if text.count(old) != 2:
                    raise ValueError("unreviewed number of bars")
                changed[page - 1] = text.replace(old, new, 1)
            else:
                if correct is second and (old, new) in ORDERINGS.get(page, ()):
                    old, new = new, old
                changed[page - 1] = replace_once(text, old, new)
            try:
                compare_pages(changed, primary, second)
            except ValueError as exc:
                if not str(exc).startswith("unreviewed extracted pages:"):
                    raise
            else:
                raise ValueError(f"accepted altered text on page {page}")


def verify(path, profile):
    if digest(path) != profile["pdf_sha256"]:
        raise ValueError("PDF differs from the reviewed edition")
    info = command(["pdfinfo", str(path)])
    fields = dict(line.split(":", 1) for line in info.splitlines() if ":" in line)
    for key, wanted in profile["pdfinfo"].items():
        if fields.get(key, "").strip() != wanted:
            raise ValueError(f"unexpected PDF {key}")
    text = command(["pdftotext", "-layout", str(path), "-"])
    pages = text.rstrip("\f").split("\f")
    if len(pages) != len(profile["page_text"]):
        raise ValueError("unexpected number of extracted pages")
    test_references(SOURCE.read_text(encoding="utf-8").split("\n---\n"))
    test_references(pages)
    test_pages(pages, profile["page_text"])
    font_rows = command(["pdffonts", str(path)]).splitlines()[2:]
    if len(font_rows) != profile["embedded_font_entries"] or not all(
            re.search(r"\byes\s+yes\s+yes\s+\d+\s+\d+\s*$", row) for row in font_rows):
        raise ValueError("expected only embedded subset fonts with Unicode mappings")
    pdf_links = {line.split()[-1] for line in command(["pdfinfo", "-url", str(path)]).splitlines()[1:]
                 if line.strip()}
    test_targets()
    md_links = guide_targets(SOURCE.read_text(encoding="utf-8"))
    if len(md_links) != 698:
        raise ValueError("expected 698 inline links and figures")
    expected = {url if url.startswith("https://") else BASE + url for url in md_links}
    if pdf_links != expected or expected != set(profile["uri_targets"]):
        raise ValueError("PDF, Markdown and reviewed link destinations differ")


def build_figures(work, env):
    """Use the original SVGs with the guide's embedded Source Sans Pro fonts."""
    font_dir = work / "guide-fonts"
    font_dir.mkdir()
    archive = STYLE / "source-coupling-compression/fonts"
    for name in ("SourceSansPro-Regular.otf", "SourceSansPro-Semibold.otf"):
        shutil.copyfile(archive / name, font_dir / name)
    config = work / "guide-fonts.conf"
    config.write_text(
        '<?xml version="1.0"?><!DOCTYPE fontconfig SYSTEM "urn:fontconfig:fonts.dtd">'
        f'<fontconfig><dir>{escape(str(font_dir))}</dir>'
        f'<cachedir>{escape(str(work / "font-cache"))}</cachedir></fontconfig>',
        encoding="utf-8",
    )
    sheet = work / "figure-font.css"
    sheet.write_text('text { font-family: "Source Sans Pro"; }\n', encoding="utf-8")
    render_env = {**env, "FONTCONFIG_FILE": str(config), "PANGOCAIRO_BACKEND": "fc"}
    for study, diagram in (
        ("wrist-command", "wrist-record"),
        ("wrist-command", "wrist-labels"),
        ("wrist-command", "wrist-rejection"),
        ("wrist-command", "world-returns"),
        ("wrist-command", "switch-histories"),
        ("wrist-command", "earliest-fields"),
        ("result-map", "room-match"),
        ("spiking-readout", "readout-step"),
        ("spiking-readout", "readout-grid"),
        ("spiking-readout", "readout-gap"),
        ("spiking-readout", "readout-prices"),
        ("spiking-readout", "readout-availability"),
        ("spiking-readout", "readout-loss"),
        ("spiking-readout", "readout-motion"),
        ("recorded-imaging", "trace-forecast"),
        ("recorded-imaging", "stored-action"),
        ("recorded-imaging", "face-forecast"),
        ("recorded-imaging", "contrast-bands"),
        ("component-bounds", "component-precision"),
        ("partition-agreement", "renaming"),
        ("partition-agreement", "robot-labels"),
        ("categorical-decoded-inversion", "count-rules"),
        ("categorical-decoded-inversion", "middle-source"),
        ("categorical-decoded-inversion", "small-sign"),
        ("partition-agreement", "matching"),
        ("partition-agreement", "spike-agreement"),
        ("symmetric-response", "symmetric-response"),
        ("symmetric-response", "equal-information"),
        ("symmetric-response", "contextual-cost"),
        ("independent-label-shared-exclusions", "label-gap"),
        ("signed-motion-marginal-envelopes", "motion-groups"),
        ("recorded-light-and-motion", "measured-light-and-motion"),
        ("robot-wrist-copied-target", "force-copy-atoms"),
        ("dendritic-stimulus-resolution", "five-contributions"),
        ("categorical-agreement-and-test-size", "query-agreement"),
        ("categorical-agreement-and-test-size/noisy-parity", "counts-and-implications"),
        ("categorical-decoded-inversion", "count-products"),
        ("categorical-count-order", "count-order-chains"),
        ("categorical-target-replacement", "replacement-thresholds"),
        ("independent-categorical-order", "product-source-counts"),
        ("categorical-counted-events", "counted-event-example"),
        ("categorical-whole-count-input", "count-input-boundaries"),
        ("categorical-third-source-budget-sharpness", "copy-target-counts"),
        ("angular-ray-monotonicity", "angular-ray-thresholds"),
        ("strict-neighbour-count-geometry", "counts-and-distances"),
        ("nested-categorical-sources", "partitions-and-margin"),
        ("signed-log-certificate-enclosure", "intervals"),
    ):
        source = ROOT / "audit/research" / study / "figures" / (diagram + ".svg")
        command(["rsvg-convert", "--format=pdf", "--stylesheet", str(sheet),
                 "--output", str(work / (diagram + ".pdf")), str(source)], work=work, env=render_env)


def build(work):
    env = {**os.environ, "TZ": "UTC", "LC_ALL": "C", "SOURCE_DATE_EPOCH": "1795046400",
           "FORCE_SOURCE_DATE": "1", "TEXINPUTS": str(STYLE) + os.pathsep}
    shutil.copyfile(PROFILE_DIR / "publication.tex", work / "publication.tex")
    build_figures(work, env)
    command(["pandoc", str(SOURCE), "--from=markdown", "--to=latex", "--lua-filter",
             str(PROFILE_DIR / "publication.lua"), "--output", "body.tex"], work=work, env=env)
    for _ in range(2):
        command(["lualatex", "--no-shell-escape", "-interaction=nonstopmode", "-halt-on-error",
                 "-file-line-error", "publication.tex"], work=work, env=env)
    log = (work / "publication.log").read_text(errors="replace")
    issues = [line for line in log.splitlines() if re.search(
        r"Warning:|Overfull |Underfull |Missing character:|Undefined control sequence", line)]
    if issues:
        raise ValueError("unreviewed typesetting diagnostics:\n" + "\n".join(issues))
    return work / "publication.pdf"


def main():
    cli = argparse.ArgumentParser(description=__doc__)
    action = cli.add_mutually_exclusive_group(required=True)
    action.add_argument("--check", action="store_true", help="typeset and compare the exact shipped artifact")
    action.add_argument("--check-committed", action="store_true", help="qualify the shipped source and PDF")
    action.add_argument("--output", type=Path, help="write a verified reproduction at this PDF path")
    args = cli.parse_args()
    profile = current_guide.read()
    inputs(profile)
    if args.check_committed:
        verify(COMMITTED, profile)
    else:
        with tempfile.TemporaryDirectory(prefix="pid-results-current-") as tmp:
            generated = build(Path(tmp))
            verify(generated, profile)
            if args.check:
                verify(COMMITTED, profile)
                if generated.read_bytes() != COMMITTED.read_bytes():
                    raise ValueError("rebuilt and committed PDFs differ")
            else:
                dest = args.output.absolute()
                if dest.suffix.lower() != ".pdf" or dest.is_symlink():
                    raise ValueError("output must be a regular PDF path")
                if dest.exists() and digest(dest) != profile["pdf_sha256"]:
                    raise ValueError("output already contains a different file")
                dest.parent.mkdir(parents=True, exist_ok=True)
                with tempfile.NamedTemporaryFile(dir=dest.parent, delete=False) as out:
                    staged = Path(out.name)
                try:
                    shutil.copyfile(generated, staged)
                    staged.chmod(0o644)
                    os.replace(staged, dest)
                finally:
                    staged.unlink(missing_ok=True)
    print("current results guide passed " + ("shipped-object checks." if args.check_committed else "canonical reproduction."))


if __name__ == "__main__":
    main()
