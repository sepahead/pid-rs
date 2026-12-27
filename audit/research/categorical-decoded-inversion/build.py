"""Build the native report in a temporary directory. Requires Pandoc and LuaLaTeX."""

import argparse
from pathlib import Path
from xml.sax.saxutils import escape
import os
import re
import shutil
import subprocess
import tempfile


STUDY = Path(__file__).resolve().parent
ROOT = STUDY.parents[2]
TEX_PATH = Path("audit/formal/latex/categorical-decoded-inversion")
LATEX = Path("audit/formal/latex")
ENV = dict(
    os.environ,
    SOURCE_DATE_EPOCH="1798243200",
    TZ="UTC",
    LC_ALL="C",
    max_print_line="800",
)


def latex_body():
    """Use local links in Markdown and public HTTPS destinations in the PDF."""
    source = (
        (STUDY / "README.md")
        .read_text(encoding="utf-8")
        .split("<!-- body -->\n", 1)[1]
    )
    for name in ("count-products", "count-rules", "middle-source", "small-sign"):
        lines = re.findall(r"^!\[.*?\]\(figures/" + name + r"\.svg\)$", source, re.MULTILINE)
        if len(lines) != 1:
            raise ValueError("expected one " + name + " figure")
        figure = (r"\par\smallskip\noindent\makebox[\linewidth][c]{\includegraphics[width=0.94\linewidth]{"
                  + name + r".pdf}}\par")
        source = source.replace(lines[0], figure)
    if re.search(r"^!\[", source, re.MULTILINE):
        raise ValueError("unregistered illustration")

    fragments = []
    for page in source.split("<!-- page -->"):
        result = subprocess.run(
            [
                "pandoc",
                "--from=markdown-implicit_figures-smart+raw_tex+tex_math_dollars",
                "--to=latex",
                "--shift-heading-level-by=-1",
                "--wrap=none",
                "--lua-filter=" + str(STUDY / "links.lua"),
            ],
            input=page.strip(),
            capture_output=True,
            text=True,
            check=True,
            env=ENV,
        ).stdout
        for match in re.finditer(r"\\\((.*?)\\\)|\\\[(.*?)\\\]", result, re.DOTALL):
            formula = match.group(1) if match.group(1) is not None else match.group(2)
            if "https://" in formula or "http://" in formula or r"\href" in formula:
                raise ValueError("unexpected URL inside a printed formula")
        fragments.append(result.rstrip())
    return ("\n\n\\clearpage\n\n".join(fragments) + "\n").encode()


def render(work, names=("count-rules", "middle-source", "small-sign"), source_dir=STUDY / "figures"):
    """Use only the two supplied font files for the additional diagrams."""
    folder = work / "figure-fonts"
    folder.mkdir()
    for face in ("SourceSansPro-Regular.otf", "SourceSansPro-Semibold.otf"):
        shutil.copyfile(work / "fonts" / face, folder / face)
    cfg = work / "figure-fonts.conf"
    cfg.write_text(
        '<?xml version="1.0"?><!DOCTYPE fontconfig SYSTEM "urn:fontconfig:fonts.dtd">'
        f'<fontconfig><dir>{escape(str(folder))}</dir>'
        f'<cachedir>{escape(str(work / "font-cache"))}</cachedir></fontconfig>',
        encoding="utf-8",
    )
    sheet = work / "figure-font.css"
    sheet.write_text('text { font-family: "Source Sans Pro"; }\n', encoding="utf-8")
    env = {**ENV, "FONTCONFIG_FILE": str(cfg), "PANGOCAIRO_BACKEND": "fc"}
    for name in names:
        source = (source_dir / (name + ".svg")).resolve(strict=True)
        subprocess.run(["rsvg-convert", "--format=pdf", "--stylesheet", str(sheet),
                        "--output", str(work / (name + ".pdf")), str(source)],
                       cwd=work, env=env, check=True, timeout=60)


def build(output, assets):
    tex = ROOT / TEX_PATH
    body = latex_body()
    if body != (tex / "body.tex").read_bytes():
        raise ValueError("native body differs from the Markdown rendering")
    with tempfile.TemporaryDirectory(prefix="categorical-decoded-inversion-") as temp:
        work = Path(temp)
        for name in ("publication.tex", "body.tex"):
            shutil.copyfile(tex / name, work / name)
        for name in ("pid-rs-workflow-publication.sty", "pid-rs-report-tables.sty"):
            shutil.copyfile(assets / LATEX / name, work / name)
        shutil.copytree(
            assets / LATEX / "source-coupling-compression/fonts", work / "fonts"
        )
        shutil.copyfile(
            STUDY / "figures/count-products.pdf", work / "count-products.pdf"
        )
        render(work)
        before = None
        for run in range(3):
            proc = subprocess.run(
                [
                    "lualatex",
                    "-no-shell-escape",
                    "-halt-on-error",
                    "-interaction=nonstopmode",
                    "-file-line-error",
                    "-recorder",
                    "publication.tex",
                ],
                cwd=work,
                capture_output=True,
                env=ENV,
            )
            if proc.returncode:
                raise RuntimeError(proc.stdout.decode(errors="replace")[-5000:])
            pdf = (work / "publication.pdf").read_bytes()
            if run == 2 and pdf != before:
                raise ValueError("last two PDF passes differ")
            before = pdf
        log = (work / "publication.log").read_text(errors="replace")
        problems = [
            line
            for line in log.splitlines()
            if any(
                flag in line
                for flag in (
                    "Overfull",
                    "Missing character:",
                    "undefined references",
                    "multiply-defined",
                )
            )
        ]
        if problems:
            raise ValueError("\n".join(problems))
        output.parent.mkdir(parents=True, exist_ok=True)
        output.write_bytes(pdf)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, help="write the standalone report here")
    parser.add_argument(
        "--write-body",
        action="store_true",
        help="regenerate the tracked native body from Markdown",
    )
    parser.add_argument(
        "--assets-root",
        type=Path,
        default=ROOT,
        help="repository containing the shared styles and fonts",
    )
    args = parser.parse_args()
    if args.write_body:
        (ROOT / TEX_PATH / "body.tex").write_bytes(latex_body())
    if args.output:
        build(args.output.resolve(), args.assets_root.resolve())
    if not args.write_body and not args.output:
        parser.error("supply --output or --write-body")


if __name__ == "__main__":
    main()
