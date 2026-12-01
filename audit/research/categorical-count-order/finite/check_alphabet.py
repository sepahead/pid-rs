"""Compare a directly inserted byte and the original encoder's one-character token on all 256 byte values."""

from hashlib import sha256
import json
from pathlib import Path
import runpy


HERE = Path(__file__).resolve().parent


def require(condition, reason):
    if not condition:
        raise ValueError(reason)


def main():
    original = HERE / "contract/source/wire.py"
    require(sha256(original.read_bytes()).hexdigest() == "de02bbc22fb26c7d94c3cd79af7f4dee075c5096ac3bceab571756a0bd2a0608", "actual complete-file reader")
    wire = runpy.run_path(str(original))
    alphabet = set(range(48, 58)) | set(range(65, 91)) | set(range(97, 123)) | {45, 46, 58, 95}
    accepted = []
    period_word, period_bytes = None, None
    for value in range(256):
        rows = ((((chr(value),), ("0",), ("0",), ("a",)), 1),)
        word = (wire["PREFIX"] + b'{"count":"1","source_states":[["' + bytes([value]) +
                b'"],["0"],["0"]],"target_state":["a"]}' + wire["SUFFIX"])
        try:
            generated = wire["encode"](rows)
        except ValueError:
            generated = None
        try:
            parsed = wire["decode"](word)
        except ValueError:
            parsed = None
        if value in alphabet:
            require(generated == word and parsed == rows, "missing allowed byte " + str(value))
            accepted.append(value)
            if value == 46:
                period_word, period_bytes = sha256(word).hexdigest(), len(word)
        else:
            require(generated is None and parsed is None, "unexpected token byte " + str(value))
    require(len(accepted) == 66 and period_word is not None, "exact byte alphabet")
    print(json.dumps({"accepted_byte_values": accepted, "admitted": len(accepted), "refused": 256-len(accepted),
                      "first_row_period_input_bytes": period_bytes, "first_row_period_input_sha256": period_word},
                     indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
