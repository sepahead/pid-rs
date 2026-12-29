#!/usr/bin/env python3
"""Publish short GitHub chapters from the complete reviewed print source.

The web chapter names are topic names. Every print page belongs to exactly
one chapter. Validate each copy, old bookmark, image and caption in order.
See reading/reproduction.md for the two historical print inputs.
"""
import argparse
from collections import Counter
from hashlib import sha256
import json
from pathlib import Path
import re
import struct
import zlib

ROOT = Path(__file__).resolve().parents[1]
GUIDE = "MATHEMATICAL_RESULTS_GUIDE_CURRENT.md"
PRINT = "audit/formal/latex/mathematical-results-guide-current/print.md.in"
EDITION = "output/pdf/mathematical-results-guide-current.pdf"
ASSETS = "assets/figures/"
BUTTON = "assets/zoom.svg"
RAW = "https://raw.githubusercontent.com/sepahead/pid-rs/main/"
PARTS = (
    (1, "start", "Start with one observation",
     "Work through four equally likely switch settings. Find the two contributions that cancel."),
    (7, "records", "Neurons, robot records and numerical checks",
     "Compare correct answers and probability forecasts. See why a count and a real probability need different checks."),
    (19, "methods", "Definitions, earlier work and project additions",
     "Separate categorical matching from continuous estimation, sampling assumptions and numerical error."),
    (31, "counts", "From three inputs to 108 values",
     "Count the rules, recover the individual contributions and test their signs. See where 168 and 166 enter for four inputs."),
    (38, "events", "Which rows enter the calculation?",
     "Follow one input file through decoding. Find false implications by changing an outcome label."),
    (46, "measurement", "What changes if the recording changes?",
     "Distinguish a missing label, a new label and a new sample. Compare measured light with a later decision."),
    (54, "decisions", "When does the best action change?",
     "Check which information survives storage. Count both kinds of error before comparing the totals."),
    (68, "thresholds", "How many readings must match?",
     "Compare accepting either input with requiring both. Check whether a threshold can reproduce the desired action."),
    (79, "neurons", "How many neural inputs must stay together?",
     "Work through the grouping argument, a failed bound and its replacement."),
    (87, "synergy", "The same contributions can lead to different alarms",
     "Check the assumptions behind the symmetry result and test the loss of each action."),
    (99, "labels", "Which errors can a change of names repair?",
     "Compare two ways of grouping the same cases. Derive a limit on the best one-to-one pairing."),
    (110, "robot", "What can a robot or simulator discard?",
     "Count the errors on 47 transfers. Then check changes to the identity and timing of spikes in a simulation."),
    (119, "fish", "Zebrafish signals and stored forecasts",
     "Test the second reading and the effect of rounding. An extra decimal place can change what a controller can do."),
    (132, "brain", "One face task and three recording methods",
     "Compare two brain signals on the same trials. Keep repeated pictures and the five people distinct."),
    (147, "scans", "Can one brain image supply the labels of another?",
     "Compare ranks at the same positions in a scan at seven tesla. Check the effect of changing the acquisition."),
    (167, "sensors", "Applications, faults and backup sensors",
     "Compare additional readings at the same cost. Separate absent measurements from wrong measurements."),
    (184, "precision", "Can we trust the sign of a very small value?",
     "Separate exact zero, uncertainty about rounding and the error from a finite sample."),
    (209, "scope", "Which parts of 103 statements were checked?",
     "Use each letter and number to find the argument, its evidence and its limits. A letter is a topic, not a proof rating."),
    (238, "binary", "What happens when an input stops varying?",
     "Compute bounds for four contributions. Distinguish a binary input from one with more labels."),
    (246, "recovery", "Can a reduced command record survive a stale field?",
     "Count every possible explanation. Find the smallest label that preserves the requested acceleration, or return only certain answers."),
    (269, "readout", "Can a disagreement bound train a useful controller?",
     "Compare two ways to fit a rule to spikes. Check imitation and position separately, with and without gaps in the observations."),
    (306, "worlds", "Which simulation changed the command?",
     "Disable one feedback path at a time. Find which commands distinguish the settings and when the first difference appears."),
    (326, "room", "Can we tell whether the room is occupied?",
     "Count matches for one light and motion reading. Compare a change in probability, an action and the cost of a mistake."),
)
# Page headings that already had incoming fragment links when the single
# December page stopped rendering. Keep these headings in the index too.
BOOKMARKS = (19, 21, 22, 31, 53, 54, 59, 64, 68, 69, 71, 74, 76, 78, 79, 86,
             87, 88, 92, 101, 103, 109, 119, 122, 138, 142, 170, 174, 175, 176,
             177, 178, 180, 238)
IMAGE = re.compile(r"^!\[([^]\n]+)\]\(([^)\n]+)\)$", re.M)
DISPLAY = re.compile(r"^\$\$\n(.+?)\n\$\$$", re.M | re.S)
INLINE = re.compile(r"\$([^$\n]+)\$")
ZOOM = re.compile(r"\[!\[Zoom in\]\(([^)]+)\)\]\(([^)]+)\)")
TICK = chr(96)


def need(ok, what):
    if not ok:
        raise ValueError(what)


def unique(items):
    record = dict(items)
    need(len(record) == len(items), "duplicate field")
    return record


def read(name):
    file = ROOT / name
    need(file.is_file() and not file.is_symlink() and file.resolve() == file, "source " + name)
    return file.read_bytes()


def sha(data):
    return sha256(data).hexdigest()


def caption(entry, prefix="../", label=None):
    """The preview and button open the same opaque high-resolution drawing."""
    alt = label or entry["caption"]
    words = re.sub(r"\s+", " ", alt).strip()
    need(bool(words) and "]" not in words, "image description")
    filename = ASSETS + entry["image"]
    return (f"![{words}]({prefix}{filename})\n\n"
            f"[![Zoom in]({prefix}{BUTTON})]({RAW}{filename}) "
            f"{words} [Original figure]({prefix}{entry['source']})")


def math(text):
    """Protect set braces and underscores from Markdown. Preserve every TeX token."""
    parts = DISPLAY.split(text)
    need(len(parts) == text.count("$$")+1 and len(parts) % 2, "display delimiters")
    for pos, part in enumerate(parts):
        if pos % 2:
            need("$" not in part and TICK not in part, "display formula")
            parts[pos] = TICK*3 + "math\n" + part + "\n" + TICK*3
        else:
            need(all(line.count("$") % 2 == 0 for line in part.splitlines()), "inline delimiters")
            def wrap(m):
                formula = m[1]
                need(TICK not in formula and formula == formula.strip(), "inline formula")
                return "$" + TICK + formula + TICK + "$"
            parts[pos] = INLINE.sub(wrap, part)
    return "".join(parts)


def web_page(text, figures):
    need("](/" not in text and "](#" not in text, "unexpected link base")
    # Print sources use repository-root paths. The chapter files are one level down.
    text = re.sub(r"\]\((?!https://)(?![^)\n]*\.svg\))", "](../", text)
    text = math(text)
    def image(m):
        need(m[2] in figures, "missing picture " + m[2])
        return caption(figures[m[2]], label=m[1])
    return IMAGE.sub(image, text)


def book(figures):
    src = read(PRINT).decode("utf-8").rstrip()
    pages = src.split("\n\n---\n\n")
    need(len(pages) == 330 and src.count("![") == len(IMAGE.findall(src)) == 47, "print coverage")
    need(1 == PARTS[0][0] and sorted(set(p[0] for p in PARTS)) == [p[0] for p in PARTS],
         "chapter order")
    starts = [p[0] for p in PARTS] + [len(pages) + 1]
    result = {}
    title, author = pages[0].split("\n\n", 2)[:2]
    index = [title, author, (
        "**How much must we record?** A simulated controller sends commands to two worlds. "
        "Given the input, can we infer which feedback paths were active? "
        "The best rule with one fixed record gets at least 12 of 40 cases wrong. "
        "Both records together reduce this to 10. "
        "[Why can the joint contribution still be zero?](reading/worlds.md)"),
        "**Three practical tests.** [Recover a command after export](reading/recovery.md) · "
        "[Find out if better imitation improves control](reading/readout.md) · "
        "[Test the decisions left by rounding a neural forecast](reading/fish.md)",
        "**Start small.** [Find out if a room is occupied](reading/room.md). "
        "One calculation with light and motion separates a change in probability "
        "from a change in action or cost.",
        caption(figures["audit/research/result-map/figures/room-match.svg"], ""),
        "Can the event in a robot log tell us where the part ended up? "
        "Four of six front collisions moved it. In two cases the part was lost. "
        "[Count the errors in all 47 transfers](reading/robot.md). "
        "If you have the full table, counting suffices. "
        "[What can two averages tell you if the table is gone?](reading/labels.md)",
        f"**[Read from the beginning](reading/start.md)** · **[Complete PDF]({EDITION})** · "
        "[All figures](reading/figures.md) · [Earlier links and corrections](MATHEMATICAL_RESULTS_GUIDE.md)",
        "The web chapters follow the printed text in order. Page numbers refer to the PDF. "
        "Choose **Zoom in** under a figure to open the full image. "
        "Use your browser’s zoom control to enlarge a detail.",
        "## Choose a question"]
    index.append(caption(figures["audit/research/partition-agreement/figures/robot-labels.svg"], ""))
    retained = []
    for i, (start, stem, name, question) in enumerate(PARTS):
        end = starts[i + 1]-1
        link = stem + ".md"
        need(start <= end, "empty chapter")
        index.append(f"**[{name}](reading/{link})** · pp. {start}–{end}\n\n{question}")
        links = [f"[Guide](../{GUIDE})", f"[PDF pp. {start}–{end}](../{EDITION})"]
        if i:
            links.insert(0, f"[Previous · {PARTS[i-1][2]}]({PARTS[i-1][1]}.md)")
        if i+1 < len(PARTS):
            links.append(f"[Next · {PARTS[i+1][2]}]({PARTS[i+1][1]}.md)")
        nav = " · ".join(links)
        content = [nav]
        if i:
            content += ["# " + name, question, "[Definitions and a worked example](start.md)"]
        for n in range(start, end+1):
            t = pages[n-1]
            content += ["---", web_page(t, figures)]
            if n in BOOKMARKS:
                header = re.findall(r"^#+ (.+)$", t, re.M)
                need(bool(header), "bookmark heading")
                h = header[{19: 2, 21: 1}.get(n, 0)]
                anchor = re.sub(r"[^\w -]", "", h.lower()).replace(" ", "-")
                retained += ["### " + h, f"[Read the calculation on page {n}](reading/{link}#{anchor})"]
        content += ["---", nav]
        result["reading/"+link] = "\n\n".join(content) + "\n"
    index += ["## Find a calculation by its printed heading", *retained]
    result[GUIDE] = "\n\n".join(index)+"\n"
    need(len(result) == len(PARTS)+1 and len(retained) == 68, "chapter coverage")
    need(max(len(t.encode()) for t in result.values()) < 95000, "oversize guide chapter")
    return result


# These are indices in reading/figures.json, not ranks or theorem identifiers.
GROUPS = (
    ("matching", "Which rows count as a match?",
     "Match means equality to one fixed observation. Implication means that every case "
     "accepted by the first rule must also be accepted by the second. Test the same target value in each comparison.",
     (120, 33, 42, 41, 40, 39, 50, 63, 23, 90, 91)),
    ("feedback", "Can a good copy make a poor controller?",
     "CREBAIN simulates a drone. The NEST simulator supplies spikes, the firing events of model neurons. "
     "Recover a requested acceleration from a table. Trace how two simulated worlds can affect "
     "each other through a controller. Then train a rule to copy commands. "
     "A correct record, a close copy and a small position error are three different objectives.",
     (110, 111, 112, 121, 122, 123, 113, 114, 115, 116, 119, 117, 118)),
    ("counts", "How do counts give individual contributions?",
     "A cumulative value includes all weaker contributions. An atom is the remainder "
     "after removing them once each. Keep the signs. An exact sign for the observed "
     "table alone gives no error probability for a population.",
     (44, 22, 43, 45, 47, 46, 51, 52, 64, 65)),
    ("risk", "Would another reading help?",
     "A bit as an input is a choice between two values. These examples compare extra "
     "information after a first reading, information available only from a combination "
     "and the cost of a wrong action. Each needs its own calculation.",
     (7, 8, 6, 9, 61, 58, 59, 87, 88, 89)),
    ("labels", "Can a controller recover a label?",
     "Keep the same cases in both tables. In a one-to-one pairing a name has at most "
     "one partner on the other side. A prediction can reuse an answer. The last four "
     "diagrams explain how to plan a placement study.",
     (67, 66, 68, 69, 77, 78, 79, 60, 16, 17, 18)),
    ("rooms", "What did the office and room sensors record?",
     "These are different recordings. A bin is a set of readings given one label. "
     "Logarithmic loss is the negative natural logarithm of the probability a forecast "
     "assigns to the actual answer. Lower loss is better.",
     (20, 19, 21, 74, 82, 84, 83, 85, 54)),
    ("brain", "Which neural observations helped?",
     "The first three figures use a simulation. The others use recorded measurements. "
     "A positive gain here means a fall in the average logarithmic loss on the same "
     "cases. A trace is the series of measurements at one recorded location.",
     (57, 55, 56, 71, 73, 72, 70)),
    ("bytes", "Which errors can an exact calculation rule out?",
     "A byte is an integer from 0 to 255. Files record symbols by their byte values. "
     "An interval bounds a number from below and above. Follow decoding and arithmetic separately.",
     (10, 11, 49, 48, 53, 80, 81)),
    ("samples", "What can a short sample tell us?",
     "A prefix is the initial part of a sequence. A retained row passes the target test. "
     "Its rank counts retained rows through that step. A score in the last figure means "
     "the derivative of the logarithm of one row’s probability.",
     (3, 31, 28, 29, 30, 32, 62)),
    ("continuous", "When can a continuous approximation fail?",
     "The first drawings concern small neighbourhoods and counted neighbours. "
     "The last five use a separate angular model with two cosine terms. Their "
     "amplitudes are the two multipliers. A moment is an average of a power. "
     "The approximation uses a finite number of these averages.",
     (4, 86, 35, 34, 37, 36, 38)),
    ("methods", "How do the methods and checks differ?",
     "Read the question before choosing a definition. Some figures describe a proposed "
     "procedure. Use the linked study for its scope and the current guide for the status of a result.",
     (93, 76, 75, 92, 15, 14, 13, 12)),
    ("checks", "How do checks depend on each other?",
     "An obligation is a step a result requires. The first four diagrams describe "
     "the workflow. In the last four, C with a number denotes an earlier revision "
     "and R with that number a record that could be issued only after its checks. "
     "The [handoff](../SESSION_HANDOFF.md) records the final failure.",
     (94, 95, 96, 97, 98, 99, 100, 101)),
    ("versions", "Which drawing should I use?",
     "**The first two drawings here were superseded.** Use the [correct method comparison]"
     "(pictures-methods.md) and [outward motion limits](pictures-rooms.md). The last "
     "six are alternate source drawings. They do not represent additional experiments.",
     (102, 103, 104, 105, 106, 107, 108, 109)),
    ("earlier", "Which earlier drawings were kept?",
     "These versions record earlier work or the appearance of a printed figure. "
     "The original checks still refer to the original files. Use the current guide "
     "before relying on their status or transferring a result.",
     (2, 5, 1, 24, 25, 26, 27)),
)
KEY = (
    "An **input** is a reading. The **target** is the quantity to predict. "
    "Partial information decomposition (PID) separates information into contributions "
    "from groups of inputs. Here **MGW** names the categorical shared exclusions of "
    "[Makkeh, Gutknecht and Wibral](https://arxiv.org/abs/2002.03356v5). "
    "Match every input in at least one group. Count each matching case once. "
    "A **nat** uses natural logarithms. A **bit** as an information unit uses logarithms "
    "to base two. A **signed atom** is an individual contribution that may be negative. "
    "For an example see [one calculation in four cases](start.md)."
)


def gallery(rows):
    order = [n for *_, ids in GROUPS for n in ids]
    need(len(rows) == 123 and sorted(order) == list(range(1, len(rows)+1)), "figure coverage")
    result = {}
    home = ["# Find a figure", "[Mathematical results](../"+GUIDE+") · "
            "[Reproduce the figures](reproduction.md)",
            "Select a question. Under each figure, **Zoom in** opens an opaque image "
            "2,304 pixels wide. Use your browser to enlarge it further. "
            "**Original figure** opens the vector drawing or print figure. "
            "Use **Read the study** for the assumptions and data.", KEY]
    for stem, title, lead, numbers in GROUPS:
        path = "pictures-"+stem+".md"
        home += ["## ["+title+"]("+path+")", lead]
        nav = "[All figures](figures.md) · [Results and definitions](../"+GUIDE+")"
        page = [nav, "# "+title, lead, KEY]
        for n in numbers:
            row = rows[n-1]
            page += ["## "+row["title"]]
            if n in (102, 103):
                page += ["**Do not use these earlier claims.** "+row["caption"]]
            page += [caption(row)+" · [Read the study](../"+row["article"]+")"]
        page.append(nav)
        result["reading/"+path] = "\n\n".join(page)+"\n"
    result["reading/figures.md"] = "\n\n".join(home)+"\n"
    need(len(result) == len(GROUPS)+1, "gallery page coverage")
    return result


def opaque(data, height):
    """Check all PNG chunk boundaries and CRCs. Accept the opaque RGB encoder only."""
    need(data.startswith(b"\x89PNG\r\n\x1a\n"), "PNG signature")
    i = 8
    types = []
    packed = []
    while i < len(data):
        need(i+12 <= len(data), "PNG header")
        size, tag = struct.unpack_from(">I4s", data, i)
        end = i+8+size
        need(end+4 <= len(data), "PNG length")
        need(zlib.crc32(data[i+4:end]) == struct.unpack_from(">I", data, end)[0], "PNG checksum")
        payload = data[i+8:end]
        if tag == b"IHDR":
            need(payload == struct.pack(">IIBBBBB", 2304, height, 8, 2, 0, 0, 0), "PNG shape")
        elif tag == b"IDAT":
            packed.append(payload)
        else:
            need(tag == b"IEND" and not payload, "PNG unexpected data")
        types.append(tag)
        i = end+4
    need(packed and types == [b"IHDR"] + [b"IDAT"]*len(packed) + [b"IEND"], "PNG order")
    stride = 1+3*2304
    decoder = zlib.decompressobj()
    raw = decoder.decompress(b"".join(packed), stride*height+1)
    need(decoder.eof and not decoder.unused_data and not decoder.unconsumed_tail
         and len(raw) == stride*height and max(raw[::stride]) <= 4, "PNG raster")


def load_figures():
    data = read("reading/figures.json")
    rows = json.loads(data, object_pairs_hook=unique)
    need(data == (json.dumps(rows, indent=2, ensure_ascii=False)+"\n").encode(), "figure record spelling")
    lines = read("reading/rendered.tsv").decode().splitlines()
    need(len(rows) == len(lines) == 123, "figure manifest")
    need(sha(read(BUTTON)) == "48a8945c01f45bbdca196fe82c3ffbc710a0cdccad7456147f1d0925233755da",
         "zoom button")
    for row, line in zip(rows, lines, strict=True):
        need(set(row) == {"source", "image", "caption", "article", "title"}, "figure fields")
        need(all(isinstance(v, str) and v.strip() == v and v for v in row.values()), "figure value")
        for field in ("caption", "title"):
            need(not re.search(r"[\n\r<>$|\[\]`\\*]", row[field]), "literal "+field)
        name, height, size, source, image = line.split()
        need(re.fullmatch(r"[a-z0-9][a-z0-9-]*\.png", name) and name == row["image"], "image key")
        need(0 < int(height) <= 10000 and int(size) > 1024, "image dimensions")
        need(row["source"].endswith((".svg", ".pdf")) and sha(read(row["source"])) == source,
             "changed drawing "+name)
        need(row["article"].endswith(".md") and read(row["article"]), "study "+name)
        png = read(ASSETS+name)
        need(len(png) == int(size) and sha(png) == image, "changed PNG "+name)
        opaque(png, int(height))
    need({str(p.relative_to(ROOT)) for p in (ROOT/"audit").rglob("*.svg")} ==
         {r["source"] for r in rows if r["source"].startswith("audit/") and r["source"].endswith(".svg")},
         "vector drawing inventory")
    for k in ("source", "image", "title"):
        need(len({row[k] for row in rows}) == len(rows), "duplicate "+k)
    dark_dir = ROOT / ASSETS / "dark"
    need({p.name for p in (ROOT/ASSETS).iterdir()
          if not p.name.startswith(".") and p != dark_dir} ==
         {r["image"] for r in rows}, "unlisted preview")
    if dark_dir.exists():
        need(dark_dir.is_dir() and not dark_dir.is_symlink(), "dark preview directory")
        need(all(p.is_file() and not p.is_symlink() and p.name.endswith("-dark.svg")
                 for p in dark_dir.iterdir() if not p.name.startswith(".")),
             "unlisted dark preview")
    return rows


ARTICLE_IMAGE = re.compile(
    r"(?m)^(?:"
    r"!\[(?P<md_alt>[^]]+)\]\((?P<md_src>[^)\n]+)\)"
    r"|"
    r'<a href="(?P<href>[^"\n]+)">\n'
    r"<picture>\n"
    r'  <source media="\(prefers-color-scheme: dark\)" srcset="(?P<dark>[^"\n]+)">\n'
    r'  <img alt="(?P<html_alt>[^"\n]+)" src="(?P<html_src>[^"\n]+)">\n'
    r"</picture>\n"
    r"</a>"
    r")$"
)
FIXED = ("MATHEMATICAL_RESULTS_GUIDE.md", "MATHEMATICAL_FOUNDATIONS_2026_11.md")
FOUNDATION = "audit/formal/latex/mathematical-foundations/print.md.in"


def article_button(doc, entry):
    # The print conversion omits this HTML link. The scientific caption and
    # vector image stay in the body of the study. Check this by rebuilding.
    prefix = "../"*len(Path(doc).parent.parts)
    return (f'<a href="{RAW}{ASSETS}{entry["image"]}">'
            f'<img src="{prefix}{BUTTON}" alt="Zoom in" width="100" height="28"></a>')


def articles():
    entries = json.loads(read("reading/locations.json"), object_pairs_hook=unique)
    need(len(entries) == 63 and sum(len(s) for _, s in entries.values()) == 116,
         "article inventory")
    for doc, (role, sources) in entries.items():
        need(role in {"article", "print", "archive"} and sources and doc.endswith(".md"), "article role")
    return entries


def article_views(entries, pictures, texts, insert=False):
    """Add buttons to the reviewed Markdown articles or check their exact placement."""
    out = {}
    for doc, (role, sources) in entries.items():
        text = texts[doc]
        hits = list(ARTICLE_IMAGE.finditer(text))
        need(len(hits) == len(sources) and hits, "article image count "+doc)
        for hit, source in reversed(list(zip(hits, sources, strict=True))):
            if hit.group("md_src") is not None:
                img_src = hit.group("md_src")
            else:
                need(hit.group("href") == hit.group("html_src"), "article picture link "+doc)
                dark_path = (ROOT / Path(doc).parent / hit.group("dark")).resolve()
                need(dark_path.is_file() and dark_path.is_relative_to(ROOT / ASSETS / "dark"),
                     "article dark drawing "+doc)
                img_src = hit.group("html_src")
            dest = (ROOT / Path(doc).parent / img_src).resolve()
            need(source in pictures and dest == ROOT / source, "article drawing "+doc)
            if role != "article":
                continue
            button = "\n\n"+article_button(doc, pictures[source])
            if not text.startswith(button, hit.end()):
                need(insert and not text.startswith('\n\n<a href=', hit.end()), "article caption "+doc)
                text = text[:hit.end()] + button + text[hit.end():]
        need(text.count(BUTTON) == (len(hits) if role == "article" else 0), "article button count "+doc)
        if role == "article":
            out[doc] = text
    return out


def foundation(pictures):
    source = read(FOUNDATION).decode()
    need(source.count("![") == len(IMAGE.findall(source)) == 3, "foundation illustrations")
    parts = re.split(r"(?m)(?=^## \d+\. )", source)
    need(len(parts) == 8, "foundation chapters")
    edition = "output/pdf/mathematical-foundations-reader.pdf"
    index = [math(parts[0].strip()), f"[Complete foundations in print]({edition}) · "
             "[All figures](reading/figures.md) · [Earlier edition and corrections](MATHEMATICAL_RESULTS_GUIDE.md)"]
    pages = {}
    bookmarks = {
        "Five distinct lanes",
        "Lattice positions versus audit coordinates",
        "3.2 Fixed finite-alphabet plug-in convergence",
        "3.3 Support-change-tolerant averaged-Sx continuity",
        "4.1 Dependency-color concentration",
        "5.2 Represented-binary64 and quantizer assurance",
        "A proved population-level transfer, and why it stops there",
        "7.1 A row experiment whose mean approaches an MGW atom",
    }
    for i, part in enumerate(parts[1:], 1):
        need(part.startswith(f"## {i}. "), "foundation order")
        name = f"foundations-{i}.md"
        title, _, rest = part.strip().partition("\n")
        nav = [f"[Foundations](../{FIXED[1]})", f"[Full PDF](../{edition})"]
        if i > 1:
            nav.insert(0, f"[Previous · {i-1}](foundations-{i-1}.md)")
        if i < 7:
            nav.append(f"[Next · {i+1}](foundations-{i+1}.md)")
        bar = " · ".join(nav)
        content = web_page(rest.strip(), pictures)
        pages["reading/"+name] = "\n\n".join((bar, title[1:], content, bar))+"\n"
        index += [title, f"**[Read section {i}](reading/{name})**"]
        for header in re.findall(r"^#{3,4} (.*)$", part, re.M):
            anchor = re.sub(r"[^\w -]", "", header.lower()).replace(" ", "-")
            if header in bookmarks:
                index += ["### "+header, f"[Read the calculation](reading/{name}#{anchor})"]
                bookmarks.remove(header)
            else:
                index += [f"[{header}](reading/{name}#{anchor})"]
    need(not bookmarks, "foundation bookmarks")
    pages[FIXED[1]] = "\n\n".join(index)+"\n"
    return pages


def review_web(doc, content, pictures):
    """A button can open a valid image and still open the wrong one."""
    prefix = "../"*len(Path(doc).parent.parts)
    previews = list(IMAGE.finditer(content))
    links = list(ZOOM.finditer(content))
    need(len(previews) == len(links) == content.count(BUTTON), "button count "+doc)
    by_name = {r["image"]: r for r in pictures.values()}
    for preview, link in zip(previews, links, strict=True):
        name = Path(preview[2]).name
        need(name in by_name and preview[2] == prefix+ASSETS+name, "preview path "+doc)
        need(preview.end()+2 == link.start() and link[1] == prefix+BUTTON, "button position "+doc)
        need(link[2] == RAW+ASSETS+name, "zoom target "+doc)
        expected = caption(by_name[name], prefix, preview[1])
        need(content.startswith(expected, preview.start()), "caption and source "+doc)
    need(len(content.encode()) < 95000, "oversize page "+doc)


def check_pages(expected, actual, pictures):
    need(expected.keys() == actual.keys(), "website coverage")
    for doc, page in actual.items():
        review_web(doc, page, pictures)
        need(page == expected[doc], "stale web text "+doc)


def self_test(expected, pictures, entries, texts):
    def reject(substring, call):
        try:
            call()
        except ValueError as exc:
            need(substring in str(exc), "unexpected diagnostic "+str(exc))
            return
        raise ValueError("missed invalid "+substring)

    doc = "reading/pictures-labels.md"
    original = expected[doc]
    a, b = list(ZOOM.finditer(original))[:2]
    def mutation(reason, before, after):
        need(original.count(before) >= 1 and before != after, "inactive "+reason)
        bad = original.replace(before, after, 1)
        reject(reason, lambda: check_pages(expected, {**expected, doc: bad}, pictures))
    mutation("button count", a[0], "")
    mutation("button position", a[1], "./"+a[1])
    mutation("zoom target", a[2], b[2])
    mutation("zoom target", a[2], "http"+a[2][5:])
    mutation("caption and source", "Original figure", "Wrong source")
    mutation("stale web text", "one-to-one", "unrestricted")
    small = dict(expected)
    del small[doc]
    reject("website coverage", lambda: check_pages(expected, small, pictures))
    page = "README.md"
    row = entries[page][1]
    first = article_button(page, pictures[row[0]])
    second = article_button(page, pictures[row[1]])
    need(first in texts[page] and second in texts[page] and first != second, "article fixture")
    for replacement in ("", second):
        bad = {**texts, page: texts[page].replace(first, replacement, 1)}
        reject("article caption", lambda: article_views(entries, pictures, bad))
    png = read(ASSETS + pictures[row[0]]["image"])
    height = struct.unpack_from(">I", png, 20)[0]
    reject("PNG shape", lambda: opaque(png, height + 1))
    reject("PNG checksum", lambda: opaque(png[:-1]+bytes([png[-1]^1]), height))
    reject("PNG order", lambda: opaque(png[:-12], height))
    reject("inline delimiters", lambda: math("$a and b"))
    reject("display delimiters", lambda: math("$$\na+b\n"))
    print("Rejected 14 invalid examples by their expected diagnostics.")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    mode = parser.add_mutually_exclusive_group(required=True)
    mode.add_argument("--check", action="store_true")
    mode.add_argument("--write", action="store_true")
    args = parser.parse_args()
    rows = load_figures()
    figures = {r["source"]: r for r in rows}
    articles_by_path = articles()
    texts = {name:read(name).decode() for name in articles_by_path}
    annotated = article_views(articles_by_path, figures, texts, insert=args.write)
    expected = {**book(figures), **gallery(rows), **foundation(figures)}
    check_pages(expected, expected, figures)
    if args.write:
        for name, page in {**expected, **annotated}.items():
            dst = ROOT / name
            need(dst == dst.resolve() and not dst.is_symlink(), "unsafe destination")
            if not dst.exists() or dst.read_bytes() != page.encode():
                dst.write_bytes(page.encode())
    files = {str(f.relative_to(ROOT)) for f in (ROOT/"reading").glob("*.md")}
    need(files == {f for f in expected if f.startswith("reading/")} | {"reading/reproduction.md"},
         "unlisted web chapter")
    actual = {name:read(name).decode() for name in expected}
    check_pages(expected, actual, figures)
    texts = {name:read(name).decode() for name in articles_by_path}
    article_views(articles_by_path, figures, texts)
    earlier = read(FIXED[0]).decode()
    review_web(FIXED[0], earlier, figures)
    need(earlier.count(BUTTON) >= 1, "missing guide illustrations")
    self_test(expected, figures, articles_by_path, texts)
    zooms = sum(v.count(BUTTON) for v in [*actual.values(), *texts.values(), earlier])
    print(f"Checked {len(rows)} opaque images, {zooms} buttons, {len(PARTS)} topic chapters, "
          f"{len(GROUPS)} galleries and {len(annotated)} articles.")


if __name__ == "__main__":
    main()
