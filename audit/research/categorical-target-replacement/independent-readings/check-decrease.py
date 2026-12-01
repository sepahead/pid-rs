"""Verify the signed derivative factors from the recorded finite success counts."""
from pathlib import Path
import json

def product(first, second):
    coefficients = [0] * (len(first) + len(second) - 1)
    for i, a in enumerate(first):
        for j, b in enumerate(second):
            coefficients[i + j] += a * b
    return coefficients

def derivative_numerator(numerator, power):
    # For f(t)=N(t)/(1+2t)^power, omit only the positive denominator.
    derivative = [i*numerator[i] for i in range(1,len(numerator))]
    combined = product(derivative, [1,2])
    return [a - 2*power*b for a,b in zip(combined,numerator,strict=True)]

def main():
    sampling = Path(__file__).resolve().parents[1] / "sampling.json"
    counts = json.loads(sampling.read_bytes())["by_changed_label_count"]
    first = [1,0,3,2]
    second = [1,0,0,2,6,0,3]
    if product(first,second) != counts:
        raise ValueError("complete finite coefficients")
    first_derivative = derivative_numerator(first,3)
    second_derivative = derivative_numerator(second,6)
    # 3t^4+t^2(1-t)+2t+2 is positive on [0,1].
    factor = [2,2,1,-1,3]
    if first_derivative != [-6,6,0,0] or second_derivative != product([-6,6],factor) + [0]:
        raise ValueError("derivative factorization")
    # At zero both factors are one and dt/de is one third.
    if first_derivative[0] + second_derivative[0] != -18:
        raise ValueError("initial slope after the variable change")
    print("Both exact derivative numerators match. Initial success derivative in e is -6.")

if __name__ == "__main__":
    main()
