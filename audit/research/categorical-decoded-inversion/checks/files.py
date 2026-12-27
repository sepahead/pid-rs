"""Generate and run the fixed finite tests in FILES.md. Same arguments as positions.py."""
from hashlib import sha256
import json
from pathlib import Path
import re
import runpy
import subprocess
import sys

HERE = Path(__file__).resolve().parent
DIGESTS = {
    "revealing": "ab2014014194680451daa3b7fb1dc0bc94f0a40986518c4151e642c023e15284",
    "negative": "3c3e8c1779c7f30f07dcd75fbc37aca39eb78de0f4d7fbba1d18335c3bdc5c61",
    "copy": "caca9815edb8ca9b970d7da395ec1e779bb95df72df9f732b87672673958c0de",
    "uneven": "a2283be441dbbd8709fe1132713b8db668e21700c66826577c370749d5a42d92",
}
MASK = ["", ".s1", ".s2", ".s12", ".s3", ".s13", ".s23", ".s123"]
TESTS = {"readSuccess": "A2.read108 raw = some wanted",
         "extraByte": "A2.read108 (raw ++ [10]) = none",
         "swappedLabels": "A2.read108 raw ≠ some swapped"}


def need(ok, what):
    if not ok:
        raise ValueError(what)


def load():
    need(sha256((HERE / "FILES.md").read_bytes()).hexdigest() ==
         "a0ff40a3f3eed0438f259055d8689d1cfa6672b54099fc3ea609a4b65d666da0", "file plan")
    helper = HERE / "positions.py"
    need(sha256(helper.read_bytes()).hexdigest() ==
         "cc8677f43f7608ac11294a13e22065987e77c6609732c8ded6c7d062ce2d977b", "driver input")
    return runpy.run_path(str(helper))


def label(g):
    need(g and all(0 < m < 8 for m in g), "masks")
    return "[" + ", ".join(MASK[m] for m in g) + "]"


def lines(d, registry, literal):
    for level in ("cumulative", "atom"):
        for k, part in enumerate(("informative", "misinformative", "net")):
            for g, row in zip(registry, d[level], strict=True):
                yield f"(.{level}, .{part}, {label(g)}, {literal(row[k])})"


def validate(terms, products, masks, literal):
    need(len(terms) == len(products) == 108 and len(masks) == 18, "coverage")
    for pos, term in enumerate(terms):
        part = (".informative", ".misinformative", ".net")[pos // 18 % 3]
        layer = ".cumulative" if pos < 54 else ".atom"
        left = f"({layer}, {part}, {label(masks[pos % 18])}, "
        need(term.startswith(left), f"incorrect label {pos}")
        need(term[len(left):] == literal(products[pos]) + ")", f"incorrect product {pos}")


def declarations(helper, name, data, masks):
    old = HERE.parent / "examples"
    raw = helper["pinned"](old / (name + ".json"), DIGESTS[name])
    expected = json.loads((old / "checked.json").read_bytes())[name]
    need(len(raw) == expected["bytes"] and raw.endswith(b"\n"), "exact bytes")
    registry = data["matrices"]["3"]["groups"]
    terms = list(lines(data["examples"][name], registry, helper["literal"]))
    check_args = (expected["products"], masks, helper["literal"])
    validate(terms, *check_args)
    body = helper["PRELUDE"] + "def raw : D1Whole.Bytes := " + str(list(raw)) + "\n"
    body += "def wanted : List A2.Coordinate := [\n  " + ",\n  ".join(terms) + "]\n"
    swapped = terms[:]
    swapped[37], swapped[38] = swapped[38], swapped[37]
    need(terms != swapped, "distinct labels")
    changed = terms[:]
    changed[37] = terms[37].removesuffix(")") + " + 1)"
    for alternate, reason in ((swapped, "incorrect label 37"), (changed, "incorrect product 37")):
        try:
            validate(alternate, *check_args)
        except ValueError as exc:
            need(str(exc) == reason, "different failure")
        else:
            raise ValueError("missed " + reason)
    if name == "revealing":
        need(expected["products"][37:39] == ["27/4", "27/4"], "equal products")
        body += "def swapped : List A2.Coordinate := [\n  " + ",\n  ".join(swapped) + "]\n"
    return body


def verify_axioms(log, names, allowed):
    output = log.splitlines()
    need(len(output) == len(names), "all queries")
    for line, name in zip(output, names, strict=True):
        if line != f"'{name}' does not depend on any axioms":
            match = re.fullmatch(rf"'{name}' depends on axioms: \[([^]]+)\]", line)
            need(match and set(match[1].split(", ")) <= allowed, "axioms " + name)


def test_one(bin_dir, modules, out, name, helper):
    out.mkdir()
    helper["inputs"](bin_dir, modules, out)
    data = json.loads((HERE / "matrices.json").read_bytes())
    original = (HERE.parent / "stock/prerequisite/RegistryData.lean").read_text()
    section = original.split("def registryMasks", 1)[1].split("def rowSignature", 1)[0]
    masks = [json.loads(v) for v in re.findall(r"\| (?:\d+|_) => (\[[0-9, ]+\])", section)]
    body = declarations(helper, name, data, masks)
    names = list(TESTS) if name == "revealing" else list(TESTS)[:2]
    base = body + "".join(f"theorem {k} : {TESTS[k]} := by decide +kernel\n" for k in names)
    positive = base + "".join("#print axioms " + k + "\n" for k in names)
    env = {"HOME": str(out), "PATH": str(bin_dir) + ":/usr/bin:/bin", "LEAN_PATH": str(out),
           "LC_ALL": "C", "TZ": "UTC", "LEAN_NUM_THREADS": "1"}

    def execute(key, cmd, code):
        with (out / (key + ".stdout")).open("xb") as stdout, (out / (key + ".stderr")).open("xb") as stderr:
            c = subprocess.run(cmd, cwd=out, env=env, stdout=stdout, stderr=stderr, timeout=300)
        (out / (key + ".exit")).write_text(str(c.returncode) + "\n")
        need(c.returncode == code and (out / (key + ".stderr")).stat().st_size == 0, name + " " + key)
        return (out / (key + ".stdout")).read_text()

    def compile_one(key, source, code):
        src = key + ".lean"
        obj = key + ".olean"
        (out / src).write_text(source)
        cmd = [str(bin_dir / "lean"), "-j", "1", "-M", "690", "-DwarningAsError=true",
               "-R", ".", "-o", obj, src]
        log = execute(key, cmd, code)
        need((out / obj).is_file() == (code == 0), "object " + key)
        return log

    verify_axioms(compile_one("FileCheck", positive, 0), names, helper["SAFE"])
    fresh = execute("fresh", [str(bin_dir / "leanchecker"), "--fresh", "FileCheck"], 0)
    need("error:" not in fresh and "warning:" not in fresh, "fresh")
    if name == "revealing":
        false = "theorem incorrect : A2.read108 raw = some swapped := readSuccess\n"
        log = compile_one("BadLabels", base + false, 1)
        need(re.fullmatch(rf"BadLabels\.lean:{len(base.splitlines()) + 1}:\d+: error: Type mismatch "
                          "readSuccess has type A2.read108 raw = some wanted "
                          "but is expected to have type A2.read108 raw = some swapped",
                          " ".join(log.split())), "label diagnostic")
    print(name, len(names), sha256(positive.encode()).hexdigest(), flush=True)


def main(bin_dir, modules, out):
    helper = load()
    out.mkdir()
    for name in DIGESTS:
        test_one(bin_dir, modules, out / name, name, helper)
    print("All four exact byte lists, 432 labelled products, four extra bytes and a label swap.")


if __name__ == "__main__":
    main(*(Path(x).resolve() for x in sys.argv[1:]))
