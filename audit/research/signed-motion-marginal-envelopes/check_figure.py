"""Check downward and upward five-decimal labels against the original integer intervals."""
import argparse
from decimal import Decimal, ROUND_FLOOR, ROUND_CEILING
from hashlib import sha256
import importlib.util
import json
from pathlib import Path
import subprocess
from xml.etree import ElementTree


ROOT = Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location("motion_figure", ROOT / "draw.py")
draw = importlib.util.module_from_spec(spec)
spec.loader.exec_module(draw)


def check_svg(raw):
    e = ElementTree.fromstring(raw)
    ns = {"s": "http://www.w3.org/2000/svg"}
    labels = [s.text for s in e.findall("s:text", ns)]
    description = e.findtext("s:desc", namespaces=ns) or ""
    result = json.loads((ROOT / "RESULT.json").read_bytes())
    details = json.loads((ROOT / "DETAILS.json").read_bytes())
    scale = Decimal(result["denominator"])
    step = Decimal("0.00001")
    groups = details["cases"]["uci_constant"]["group_mean_change"]
    text = {}
    for name in ("shared", "unique_first", "unique_second", "synergy"):
        lower = Decimal(groups[name][0])/scale
        text[name] = format(lower.quantize(step, rounding=ROUND_FLOOR), "f")
    upper = Decimal(result["cases"]["uci_constant"]["upper"][1])/scale
    text["ceiling"] = format(upper.quantize(step, rounding=ROUND_CEILING), "f")
    for name, label in text.items():
        if label not in labels or label not in description:
            raise ValueError(f"Printed or accessible {name} limit differs from {label}.")
    for name in ("uci_constant", "uci_target"):
        lower, upper = result["cases"][name]["D"]
        label = format((Decimal(lower+upper)/(2*scale)).quantize(step), "f")
        if f"≈{label}" not in labels or f"approximately {label}" not in description:
            raise ValueError("Attained values need an individual approximation sign.")
    return text


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--self-test", action="store_true")
    args = parser.parse_args()
    raw = (ROOT / "figures/motion-groups.svg").read_bytes()
    if draw.chart(ROOT) != raw:
        raise ValueError("Original SVG is not the generator's result.")
    bounds = check_svg(raw)
    physical = subprocess.check_output(["pdftotext", "-layout",
                                         str(ROOT / "figures/motion-groups.pdf"), "-"]).decode()
    for s in [*bounds.values(), "≈0.24800", "≈1.13327"]:
        if s not in physical:
            raise ValueError("Native vector omits " + s)
    refusals = []
    if args.self_test:
        historical = (ROOT / "history/nearest-rounded-figure.svg").read_bytes()
        if sha256(historical).hexdigest() != "9ad12adc23e811616bad455014e092fc7a888b02c4f0632ed14f87d5e9c5909b":
            raise ValueError("The retained first vector changed.")
        for name, candidate in (
                ("actual first vector", historical),
                ("overstated shared limit", raw.replace(b"0.05363", b"0.05364")),
                ("understated ceiling", raw.replace(b"1.71176", b"1.71175")),
                ("approximation sign missing", raw.replace("≈1.13327".encode(), b"1.13327"))):
            try:
                check_svg(candidate)
            except ValueError:
                refusals.append(name)
            else:
                raise ValueError("Altered drawing passed: " + name)
    print(json.dumps({"verified_five_decimal_limits":bounds,"refused":refusals},sort_keys=True))
