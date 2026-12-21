"""Recompute and compare the positive-product calculations and their adverse controls."""
from pathlib import Path
from tempfile import TemporaryDirectory
import subprocess
import sys


def main():
    root=Path(__file__).resolve().parent
    py=[sys.executable,"-I","-S","-B"]+(["-O"] if sys.flags.optimize else [])
    tests=[
        (["reference/judge.py","tables","observed/stock-108.txt"],"observed/three-tables.json"),
        *[([f"independent/size/{name}.py"],f"independent/size/{name}.txt")
          for name in ("check","verify","reflection","follow")],
        (["check_sizes.py"],"observed/size-checks.txt"),
        (["general/check.py"],"observed/two-general-constructions.json"),
        (["reference/check_controls.py"],"observed/controls.json"),
        (["independent/product_tables.py","reference/wire.py"],"independent/ordinary-product.json")]
    for command,record in tests:
        outcome=subprocess.run(py+command,cwd=root,capture_output=True,timeout=35)
        if outcome.returncode!=0 or outcome.stderr or outcome.stdout!=(root/record).read_bytes():
            raise ValueError(f"Exact finite output differs for {command[0]}.")
    with TemporaryDirectory(prefix="positive-product-tables-") as scratch:
        directory=Path(scratch)
        subprocess.run(py+["construct.py",str(directory)],cwd=root,check=True,timeout=35)
        names=sorted(p.name for p in directory.iterdir())
        if names!=["chain-1.json","chain-2.json","chain-3.json"]:
            raise ValueError("Unexpected reconstructed word selection.")
        for name in names:
            if (directory/name).read_bytes()!=(root/"tables"/name).read_bytes():
                raise ValueError(f"Canonical word differs for {name}.")
        compact=directory/"compact"
        subprocess.run(py+["compact.py",str(compact)],cwd=root,check=True,timeout=35)
        for folder in (compact,root/"compact",root/"tables"):
            if sorted(p.name for p in folder.iterdir())!=names:
                raise ValueError(f"Unexpected count words in {folder}.")
        for name in names:
            if (compact/name).read_bytes()!=(root/"compact"/name).read_bytes():
                raise ValueError(f"Smaller word differs for {name}.")
    print("Verified two designs of three words and 108 supplied four-count records each. "
          "Checked 4,683 scalar rank patterns, both original general constructions for n=2,3,4 "
          "and the smaller constructions. Refused the four earlier changes and the 17 size and five row controls.")


if __name__=="__main__":
    main()
