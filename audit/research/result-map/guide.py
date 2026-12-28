"""Tie the 103 reader entries to the register, source notes and current guide."""
from pathlib import Path
import json
import re
import sys


HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
GUIDE = ROOT / "audit/formal/latex/mathematical-results-guide-current/print.md.in"
SCOPE = HERE / "SCOPE.md"
INTRO = "## What did a proof or a test establish?"
END = "## How far can four atoms move when one input stops varying?"
PAGES = "\n\n---\n\n"
BATCHES = {
    "A": (4, 4, 4, 3),
    "B": (4, 4),
    "C": (4, 4, 4),
    "D": (4, 4),
    "E": (4, 3, 3),
    "F": (4, 4, 3),
    "G": (4, 4, 4, 3),
    "H": (4, 3),
    "I": (3, 3, 3),
    "J": (4, 4),
}


def require(test, name):
    if test is not True:
        raise ValueError(name)


def section(s, label):
    require(s.count(label) == 1, "section " + label)
    return s.split(label, 1)[1]


def create(topics, source):
    data = json.loads(topics)
    require(list(data) == list(BATCHES), "topic sequence")
    rows = re.split(r"^### ", source, flags=re.MULTILINE)[1:]
    require(len(rows) == 103, "scope size")
    cursor, pages = 0, []
    for letter, batches in BATCHES.items():
        group = data[letter]
        records = group["statements"]
        require(sum(batches) == len(records), "topic length " + letter)
        i = 0
        for size in batches:
            header = f"## {letter}{i+1}–{letter}{i+size}. {group['topic']}"
            page = [header]
            for _ in range(size):
                tag = letter + str(i + 1)
                kind, title, labels = records[i]
                lines = rows[cursor].splitlines()
                require(lines[0] == tag and len(lines) >= 5 and not lines[1] and not lines[3],
                        "entry structure " + tag)
                prefix = f"**{title}.** {kind.capitalize()}. {labels}. [Argument and scope]("
                require(lines[2].startswith(prefix), "heading " + tag)
                link = lines[2][len(prefix):].split(")", 1)[0]
                path = (HERE / link).resolve(strict=True)
                require(path.is_file() and path.is_relative_to(ROOT), "source " + tag)
                short = path.relative_to(ROOT).as_posix()
                note = lines[4].replace("](../../formal/real-log-odd-tail/README.md)",
                                        "](audit/formal/real-log-odd-tail/README.md)")
                require(bool(note) and (len(lines) <= 6 or lines[6].startswith("## ")), "scope " + tag)
                if tag == "C6":
                    note = ("Let $b$ count binary precision steps from zero and let $x$ be the "
                            "series argument in $[0,1/3]$. " + note)
                if tag == "D7":
                    note = "DC-1 is the identifier of this concentration bound. " + note
                if tag == "F4":
                    note = "OR allows either match or both. " + note
                if tag == "J1":
                    note = "MGW denotes Makkeh, Gutknecht and Wibral. " + note
                page.append(f"**{tag}. {title}.** {kind.capitalize()}. {labels}. [Source]({short})\n\n" + note)
                cursor += 1
                i += 1
            pages.append("\n\n".join(page))
    require(cursor == len(rows) and len(pages) == 28, "complete register")
    return PAGES.join(pages)


def compare(guide, body):
    require(guide.count(PAGES + END) == 1, "missing or repeated end marker")
    excerpt = section(guide, INTRO).split(PAGES + END, 1)[0]
    require(excerpt.split(PAGES, 1)[-1] == body, "guide register")


def main():
    raw = (HERE / "topics.json").read_text(encoding="utf-8")
    src = SCOPE.read_text(encoding="utf-8")
    expected = create(raw, src)
    if sys.argv[1:] == ["--print"]:
        print(expected)
        return
    require(len(sys.argv) == 1, "usage")
    guide = GUIDE.read_text(encoding="utf-8")
    compare(guide, expected)
    for old, new, reason in [
        ("### C5\n", "### C4\n", "entry structure C5"),
        ("### H1\n", "", "scope size"),
        ("**Gibbs inequality.** Lemma. P,L.", "**Gibbs inequality.** Lemma. R,L.", "heading A1"),
        ("### E1\n", "### E11\n", "entry structure E1"),
        ("### G15\n", "### G14\n", "entry structure G15"),
        ("### J8\n", "### J7\n", "entry structure J8"),
    ]:
        require(src.count(old) == 1 and old != new, "negative input")
        try:
            create(raw, src.replace(old, new))
        except ValueError as ex:
            require(str(ex) == reason, "different diagnostic")
        else:
            raise ValueError("missed alteration " + reason)
    try:
        compare(guide.replace(PAGES + END, ""), expected)
    except ValueError as ex:
        require(str(ex) == "missing or repeated end marker", "different end diagnostic")
    else:
        raise ValueError("missed deleted register boundary")
    for old, new in (("**C5. ", "**C6. "), ("**G2. ", "**G3. "), ("**A1. ", ""),
                     ("**G14. ", "**G15. "), ("**J6. ", "**J7. ")):
        require(expected.count(old) == 1 and guide.count(expected) == 1, "guide alteration")
        try:
            compare(guide.replace(expected, expected.replace(old, new)), expected)
        except ValueError as ex:
            require(str(ex) == "guide register", "different guide diagnostic")
        else:
            raise ValueError("missed guide change")
    print("103 source entries on 28 pages. Rejected six source changes and six guide changes.")


if __name__ == "__main__":
    main()
