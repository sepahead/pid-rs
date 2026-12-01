"""Read the four canonical count words with the two original source representations."""
import argparse
from hashlib import sha256
import json
from pathlib import Path
import subprocess
import sys
from tempfile import TemporaryDirectory

HERE = Path(__file__).resolve().parent
FIELD = "6f2233533b738df8f859a7c3b36d74d01399723f7b88fa04fe330d446fd6e29e"
OFFERED = "bab5bf0e7fb6b3977ed9c0b31e693c5a6c82ed9cfb6eb5fccffc2f36ed01c0ca"
OBSERVED = "6cf0fc42736f35418f78abc978441226ac6f1f28712c7d055bbce2f61d2de344"


def require(ok, detail):
    if not ok:
        raise ValueError(detail)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--self-test", action="store_true", help="also exercise the original wrong-shaped offer")
    opts=parser.parse_args()
    source=HERE/"contract"
    field=(source/"FROZEN.json").read_bytes()
    valid=(HERE/"selected.json").read_bytes()
    old=(HERE/"wrong-shaped.json").read_bytes()
    final=(HERE/"observed.json").read_bytes()
    require(sha256(field).hexdigest()==FIELD and sha256(valid).hexdigest()==OFFERED and
            sha256(final).hexdigest()==OBSERVED,"original bound finite objects")
    offered=json.loads(valid)
    words=[*((HERE/"words"/f"single-{n}.json").read_bytes() for n in (1,2,3)),(HERE/"words/combined.json").read_bytes()]
    require(words==[x.encode("ascii") for x in [*offered["separate"],offered["combined"]]],"complete word identities")
    with TemporaryDirectory(prefix="finite-count-order-") as scratch:
        dest=Path(scratch)
        (dest/"FROZEN.json").write_bytes(field)
        for name,h in json.loads(field).items():
            incoming=source/(name+".source" if name=="DECISION.md" else name)
            raw=incoming.read_bytes()
            if name in ("source/w02-source.py","source/w02-constructor.py"):
                raw += b"\n"
            require(sha256(raw).hexdigest()==h,"protected finite input "+name)
            target=dest/name
            target.parent.mkdir(parents=True,exist_ok=True)
            target.write_bytes(raw)
        cmd=[sys.executable,"-I","-S","-B"]
        if sys.flags.optimize:cmd.append("-O")
        expected=[*cmd,str(dest/"finite_judge.py"),FIELD]
        if opts.self_test:
            mistake=dest/"original-rejected.json"
            mistake.write_bytes(old)
            proc=subprocess.run([*expected,str(mistake)],capture_output=True)
            require(proc.returncode==1 and not proc.stdout and
                    proc.stderr.rstrip().endswith(b"ValueError: exact four-word submission shape"),"original refusal")
        good=subprocess.run([*expected,str(HERE/"selected.json")],capture_output=True)
    require(good.returncode==0 and not good.stderr and good.stdout==final,"changed finite outcome")
    sys.stdout.buffer.write(good.stdout)


if __name__=="__main__":
    main()
