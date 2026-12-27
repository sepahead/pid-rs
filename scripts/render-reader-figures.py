#!/usr/bin/env python3
"""Render the web figures, in isolation, using the print colours and a light canvas.

Publication is explicit. Never overwrite the original SVG or PDF. The separate
reader checks the exact embedded source, full-size view and link on each route.
See reading/reproduction.md for the supplied font files and package versions.
"""
import argparse
from hashlib import sha256
from io import BytesIO
import json
import os
from pathlib import Path
import subprocess
import tempfile
from xml.sax.saxutils import escape

from PIL import Image

ROOT = Path(__file__).resolve().parents[1]
FONTS = ROOT / "audit/formal/latex/source-coupling-compression/fonts"
WIDTH = 2304


def render(p, env):
    if p.suffix == ".svg":
        cmd = ["rsvg-convert", "--width", str(WIDTH), "--background-color", "white", str(p)]
    elif p.suffix == ".pdf":
        cmd = ["pdftocairo", "-png", "-singlefile", "-scale-to-x", str(WIDTH),
               "-scale-to-y", "-1", str(p), "-"]
    else:
        raise ValueError(f"unknown source format {p}")
    result = subprocess.run(cmd, check=True, env=env, capture_output=True)
    if result.stderr:
        raise ValueError(f"unexpected renderer output for {p}: {result.stderr[:300]!r}")
    with Image.open(BytesIO(result.stdout)) as im:
        im.load()
        if im.width != WIDTH or im.height < 50 or im.height > 10000:
            raise ValueError(f"unexpected size for {p}: {im.size}")
        if im.convert("RGBA").getchannel("A").getextrema() != (255, 255):
            raise ValueError(f"nonopaque canvas for {p}")
        rgb = im.convert("RGB")
        if not any(low < high for low, high in rgb.getextrema()):
            raise ValueError(f"uniform image for {p}")
        stream = BytesIO()
        rgb.save(stream, format="PNG", compress_level=9)
        return stream.getvalue(), im.height


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--out", type=Path, required=True)
    args = parser.parse_args()
    records = json.loads((ROOT / "reading/figures.json").read_text(encoding="utf-8"))
    if not records:
        raise ValueError("no illustrations")
    args.out.mkdir(exist_ok=False)
    with tempfile.TemporaryDirectory() as work:
        fc = Path(work) / "fonts.conf"
        fc.write_text(
            '<?xml version="1.0"?><fontconfig>'
            f'<dir>{escape(str(FONTS))}</dir>'
            '<dir>/usr/share/fonts/truetype/dejavu</dir>'
            '<dir>/usr/share/fonts/truetype/liberation</dir>'
            '<dir>/usr/share/fonts/truetype/liberation2</dir>'
            '<alias><family>Arial</family><prefer><family>Liberation Sans</family></prefer></alias>'
            '<alias><family>Helvetica</family><prefer><family>Liberation Sans</family></prefer></alias>'
            '<alias><family>Atkinson Hyperlegible</family><prefer><family>DejaVu Sans</family></prefer></alias>'
            '<alias><family>sans-serif</family><prefer><family>DejaVu Sans</family></prefer></alias>'
            f'<cachedir>{escape(work)}/cache</cachedir></fontconfig>', encoding="utf-8")
        env = {**os.environ, "FONTCONFIG_FILE": str(fc), "PANGOCAIRO_BACKEND": "fc"}
        for family in ("Source Sans Pro", "DejaVu Sans", "Liberation Sans", "Latin Modern Math"):
            face = subprocess.check_output(["fc-match", "-f", "%{family}", family], env=env, text=True)
            if family not in face.split(","):
                raise ValueError(f"expected {family}, selected {face}")
        for rec in records:
            name = rec["image"]
            src = ROOT / rec["source"]
            if Path(name).name != name or not name.endswith(".png") or (args.out / name).exists():
                raise ValueError(f"invalid or repeated name {name}")
            if not src.resolve(strict=True).is_relative_to(ROOT) or src.is_symlink():
                raise ValueError(f"invalid drawing {src}")
            data, h = render(src, env)
            (args.out / name).write_bytes(data)
            print(name, h, len(data), sha256(src.read_bytes()).hexdigest(), sha256(data).hexdigest(),
                  sep="\t", flush=True)


if __name__ == "__main__":
    main()
