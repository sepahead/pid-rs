"""Materialize the immutable field and replace this process with its own original stock judge."""
import argparse
import os
from pathlib import Path
import runpy
import sys

HERE = Path(__file__).resolve().parent


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--lean-root", required=True, type=Path, help="official pinned Lean distribution")
    parser.add_argument("--event-objects", required=True, type=Path, help="13 previous checked objects")
    parser.add_argument("--output", required=True, type=Path, help="new directory for the field and native return")
    args = parser.parse_args()
    build = args.output.resolve()
    supplier = args.lean_root.resolve(strict=True)
    prior = args.event_objects.resolve(strict=True)
    if not supplier.is_dir() or not prior.is_dir():
        parser.error("Both input paths must be existing directories.")
    reader = runpy.run_path(str(HERE / "replay.py"))
    reader["exact_records"]()
    build.mkdir(parents=True, exist_ok=False)
    field = build / "field"
    field.mkdir()
    reader["restore"](field)
    options = ["-I", "-S", "-B"]
    if sys.flags.optimize:
        options.append("-O")
    argv = [sys.executable, *options, str(field / "stock_judge.py"), reader["FIELD"], reader["OFFER"],
            str(HERE / "selected.json"), str(build / "accepted"), str(supplier), str(prior)]
    os.execv(sys.executable, argv)


if __name__ == "__main__":
    main()
