"""Convert a verified SVG to a searchable PDF with the publication's source font."""
import argparse
from html import escape
import os
from pathlib import Path
import subprocess
import sys
import tempfile

ROOT = Path(__file__).resolve().parent

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--assets-root", type=Path, default=ROOT.parents[2])
    parser.add_argument("--output", type=Path, required=True)
    opts = parser.parse_args()
    fonts = (opts.assets_root / "audit/formal/latex/source-coupling-compression/fonts").resolve()
    if not list(fonts.glob("SourceSansPro-*.otf")):
        raise ValueError("the reviewed Source Sans Pro font files are missing")
    with tempfile.TemporaryDirectory() as name:
        work = Path(name)
        svg = work / "negative-atom.svg"
        subprocess.run([sys.executable, "-I", "-S", "-B", str(ROOT / "draw_example.py"), str(svg)], check=True)
        if svg.read_bytes() != (ROOT / "figures/negative-atom.svg").read_bytes():
            raise ValueError("source figure differs from the actual count calculation")
        cfg = work / "fonts.conf"
        cfg.write_text('<fontconfig><dir>' + escape(str(fonts)) + '</dir><cachedir>' + escape(str(work)) + '</cachedir></fontconfig>', encoding="utf-8")
        env = dict(os.environ, FONTCONFIG_FILE=str(cfg), SOURCE_DATE_EPOCH="1795651200", TZ="UTC")
        subprocess.run(["rsvg-convert", "--format", "pdf", "--output", str(opts.output.resolve()), str(svg)], check=True, env=env)

if __name__ == "__main__":
    main()
