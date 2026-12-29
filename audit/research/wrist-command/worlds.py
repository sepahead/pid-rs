"""Recompute three finite comparisons from recorded events and requested accelerations."""
import argparse
import json
from pathlib import Path
import runpy

HERE = Path(__file__).resolve().parent
lib = runpy.run_path(str(HERE / "histories.py"))
dst = runpy.run_path(str(HERE / "destinations.py"))
ch = runpy.run_path(str(HERE / "changes.py"))
sw = runpy.run_path(str(HERE / "switches.py"))
need = lib["need"]
SEALS = {
    "3.10.0": "27519fd882ddedfc1aaf67902db255461048553ebf9069c18116a030d57284d9",
    "3.11.0": "c25c7b1d2e2b221047c4ea2194f393c3a9f3b4b3e6b967880b1eb9c8815ad34e",
}
PLANS = {
    "WORLDS.md": "e11f179964b1a6821b40f235439b54496c65eb0bddd3ef98c47cc4e9ff51c2b3",
    "feedback-plan.md": "a344f97cb09949576098f97250af353eb218ff27c15613736cf233554df2bb4a",
    "feedback-checks.md": "493cef244d74ae4020ccc875c77a479ebc06e205d9c1edb48c16d7144ad9f27a",
    "history-plan.md": "a2bc5c134ab7acf83e9ac9cac8393ae6e1b8811b8d914bef32c413c0b9d6cf1d",
    "field-plan.md": "2edc58b026222f2819370b15550ab0239019fd4844b07d416aba44196533a502",
}


def calculate(runs):
    results = {}
    for build, schedules in runs.items():
        results[build] = dict(destinations=dst["study"](schedules), returns=ch["comparisons"](schedules),
                              switches=sw["study"](schedules))
    return dict(builds=results, equal_records=runs["3.10.0"] == runs["3.11.0"],
                input_sha256=SEALS, study_sha256=PLANS)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true")
    args = parser.parse_args()
    for filename, pin in PLANS.items():
        need(lib["digest"](HERE / filename) == pin, "changed study plan")
    runs = lib["load"](seals=SEALS)
    out = lib["encode"](calculate(runs))+"\n"
    if args.check:
        need((HERE / "worlds.json").read_bytes() == out.encode(), "result mismatch")
        print("Checked 2 builds, 10 schedules, 4 settings, 64 steps, 32 subsets, 1024 choices per build.")
    else:
        print(out, end="")


if __name__ == "__main__":
    main()
