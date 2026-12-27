#!/usr/bin/env python3
"""Build a print edition of the same mathematical foundations used in the web view."""
import argparse
import hashlib
import os
from pathlib import Path
import re
import shutil
import subprocess
import tempfile
from xml.sax.saxutils import escape

ROOT = Path(__file__).resolve().parents[1]
STYLE = ROOT / "audit/formal/latex"
HERE = STYLE / "mathematical-foundations"
INPUT = HERE / "print.md.in"
INSTALLED = ROOT / "output/pdf/mathematical-foundations-reader.pdf"


def require(ok, label):
    if not ok:
        raise ValueError(label)


def build(work):
    env = {**os.environ, "TZ": "UTC", "LC_ALL": "C", "SOURCE_DATE_EPOCH": "1798329600",
           "FORCE_SOURCE_DATE": "1", "TEXINPUTS": str(STYLE) + os.pathsep}

    def call(cmd, settings=env):
        out = subprocess.run(cmd, cwd=work, env=settings, capture_output=True)
        if out.returncode or out.stderr:
            raise ValueError(f"{cmd[0]} returned {out.returncode}: {out.stderr[-2000:]!r} {out.stdout[-600:]!r}")
        return out.stdout

    shutil.copyfile(HERE / "publication.tex", work / "publication.tex")
    for folder, name in (("mathematical-results-guide", "common-radius-small-ball-bridge"),
                         ("sxpid3-source-marginal-and-bounded-audit", "audit-coordinate-crosswalk")):
        filename = name + ".pdf"
        shutil.copyfile(STYLE / "figures" / folder / filename, work / filename)
    fonts = STYLE / "source-coupling-compression/fonts"
    conf = work / "fonts.conf"
    conf.write_text('<fontconfig><dir>'+escape(str(fonts))+'</dir><cachedir>'
                    +escape(str(work/"cache"))+'</cachedir></fontconfig>', encoding="utf-8")
    sheet = work / "fonts.css"
    sheet.write_text('text { font-family: "Source Sans Pro"; }\n', encoding="utf-8")
    call(["rsvg-convert", "--format=pdf", "--stylesheet", str(sheet),
          "--output", "methods.pdf", str(ROOT / "reading/methods.svg")],
         {**env, "FONTCONFIG_FILE": str(conf), "PANGOCAIRO_BACKEND": "fc"})
    call(["pandoc", str(INPUT), "--from=markdown", "--to=latex", "--syntax-highlighting=none", "--lua-filter",
          str(HERE / "publication.lua"), "--output", "body.tex"])
    final = work / "publication.pdf"
    snapshots = []
    for _ in range(3):
        call(["lualatex", "--no-shell-escape", "-interaction=nonstopmode", "-halt-on-error",
              "-file-line-error", "publication.tex"])
        snapshots.append(hashlib.sha256(final.read_bytes()).hexdigest())
    require(snapshots[-2] == snapshots[-1], "the last two runs differ")
    log = (work / "publication.log").read_text(encoding="utf-8")
    issues = [line for line in log.splitlines() if re.search(
        r"Warning:|Overfull |Underfull |Missing character:|Undefined control sequence", line)]
    require(not issues, "typesetting problems\n"+"\n".join(issues))
    return final


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    mode = parser.add_mutually_exclusive_group(required=True)
    mode.add_argument("--check", action="store_true")
    mode.add_argument("--output", type=Path)
    args = parser.parse_args()
    with tempfile.TemporaryDirectory() as folder:
        result = build(Path(folder))
        if args.check:
            require(result.read_bytes() == INSTALLED.read_bytes(), "stale foundations PDF")
        else:
            require(not args.output.exists(), "use a new output file")
            shutil.copyfile(result, args.output)
        print("Foundations print", hashlib.sha256(result.read_bytes()).hexdigest())


if __name__ == "__main__":
    main()
