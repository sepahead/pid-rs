"""Reproduce the two exact half-amplitude comparisons and the finite regime example."""
from collections import Counter
from fractions import Fraction
from math import comb


def cosine_moment(index):
    return Fraction(comb(2 * index, index), 4**index)


def divisor(index):
    return (2 * index - 1) * 2 * index


def probability_ratios(rows):
    """Return joint mass divided by the product of the two marginal masses."""
    joint = Counter(rows)
    row = Counter(x for x, _ in rows)
    column = Counter(y for _, y in rows)
    total = len(rows)
    return {
        pair: Fraction(count * total, row[pair[0]] * column[pair[1]])
        for pair, count in joint.items()
    }


def main():
    half = Fraction(1, 2)
    upper = 8 * cosine_moment(8) * half**14 / (divisor(8) * (1 - half**2))
    lower = cosine_moment(7) * half**14 / (divisor(7) * Fraction(19, 288))
    if (upper, lower) != (Fraction(143, 268435456), Fraction(297, 278921216)):
        raise ValueError("the rational half-radius bounds changed")
    if not upper < Fraction(1, 10**6) < lower:
        raise ValueError("the strict tolerance does not separate the two bounds")

    by_condition = [
        [(x, x if c == 0 else 1 - x) for x in (0, 1)]
        for c in (0, 1)
    ]
    for rows in by_condition:
        ratios = probability_ratios(rows)
        if len(ratios) != 2 or set(ratios.values()) != {2}:
            raise ValueError("each observed condition must determine a fair target")
    pooled = probability_ratios(by_condition[0] + by_condition[1])
    if len(pooled) != 4 or set(pooled.values()) != {1}:
        raise ValueError("pooling must give four equiprobable pairs")

    # When the same map is used in both conditions, pooling preserves the copy.
    control = probability_ratios(by_condition[0] + by_condition[0])
    if len(control) != 2 or set(control.values()) != {2}:
        raise ValueError("the unchanged-map control must retain dependence")
    print(f"Order seven upper bound {upper}; order six witness lower bound {lower}.")
    print("Likelihood ratios for the finite example: conditional 2, pooled 1, unchanged-map control 2.")


if __name__ == "__main__":
    main()
