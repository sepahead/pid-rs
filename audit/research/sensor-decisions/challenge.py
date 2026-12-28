"""Reject known incorrect results in disposable copies of the finite checks."""
from pathlib import Path
import subprocess
import sys
import tempfile


def mutate(directory, name, old, new, marker):
    for module in ("groups", "pooling", "matched", "complexity", "decoding"):
        script = Path(__file__).with_name(module + ".py")
        content = script.read_text(encoding="utf-8")
        if module == name:
            if content.count(old) != 1:
                raise RuntimeError(("wrong mutation site", old))
            content = content.replace(old, new)
        (directory/script.name).write_text(content, encoding="utf-8")
    option = ["-O"] if sys.flags.optimize else []
    result = subprocess.run([sys.executable, *option, "-I", "-S", "-B", name+".py"],
                            cwd=directory, capture_output=True, text=True, timeout=120)
    last = result.stderr.splitlines()[-1:] or [""]
    if result.returncode != 1 or not last[0].startswith(("ValueError:", "ArithmeticError:")) \
            or marker not in last[0]:
        raise RuntimeError((name, old, marker, result.returncode, result.stderr[-500:]))
    print(name, old, "rejected on", marker)


if __name__ == "__main__":
    tests = [
        ("decoding", "[18, 27, 33]", "[19, 26, 33]", "single-sensor costs"),
        ("matched", "(11, 9)", "(10, 10)", "literal half"),
        ("matched", "7, 16), \"pool counts\"", "6, 16), \"pool counts\"", "pool counts"),
        ("matched", "a_tagged != b_tagged", "a_tagged == b_tagged", "scope of event"),
        ("groups", "0 if a == b else ", "", "conditional sign"),
        ("matched", "min(4*u, 1-4*u)", "min(4*u, 1-3*u)", "hundredths"),
        ("matched", "min(6*u-4, 3-4*u)", "min(6*u-4, 3-3*u)", "hundredths"),
        ("groups", "(-1)**(r+1)", "(-1)**r", "coefficient"),
        ("groups", "return any(all(", "return all(all(", "pooled deviation"),
        ("complexity", "lo / negative[a]**hi", "lo / negative[a]**lo", "group bounds"),
        ("complexity", "hi / negative[a]**lo", "hi / negative[a]**hi", "group bounds"),
        ("complexity", "434109375", "389801984", "upper product"),
        ("pooling", "(-1)**(n + 1) * c", "c", "identity"),
        ("pooling", "q[s] <= pi", "q[s] < pi", "reverse at prior"),
        ("pooling", "0) for s in grid) == 4", "0) for s in cells) == 4", "include empty cells"),
    ]
    if len(tests) != 15:
        raise RuntimeError("challenge census")
    with tempfile.TemporaryDirectory() as work:
        for arguments in tests:
            mutate(Path(work), *arguments)
