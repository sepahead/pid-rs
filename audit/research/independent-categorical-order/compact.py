"""Write the three smaller count tables to an empty directory supplied by the caller."""
from itertools import product
from math import prod
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent / "reference"))
from wire import encode


def compact(index):
    """Rotation starts with match probabilities 3/4, 1/2 and 1/3. Target is fair."""
    factors = ((3, 1), (1, 1), (1, 2))
    rows = []
    for key in product(range(2), repeat=4):
        count = prod(factors[(i-index) % 3][bit] for i, bit in enumerate(key[:3]))
        rows.append((tuple((str(bit),) for bit in key), count))
    return encode(tuple(rows))


if __name__ == "__main__":
    directory = Path(sys.argv[1])
    directory.mkdir()
    for i in range(3):
        with (directory / f"chain-{i+1}.json").open("xb") as dest:
            dest.write(compact(i))
