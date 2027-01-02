"""Reproduce the two-step float64 example from nasa/SMCPy #58. Pure Python.

This tests the arithmetic in isolation. For the upstream regression and the
actual sampler run see https://github.com/nasa/SMCPy/pull/58.
"""
from math import exp, inf, log


def normalize(logs, *, round_trip):
    peak = max(logs)
    shifted = [value - peak for value in logs]
    weights = [exp(value) for value in shifted]
    total = sum(weights)
    if round_trip:
        return [log(w / total) if w else -inf for w in weights]
    return [value - log(total) for value in shifted]


def combine(logs, update):
    return [x + y for x, y in zip(logs, update, strict=True)]


def example():
    start = [-800.0, 0.0, -inf]
    update = [0.0, -1200.0, 0.0]
    direct = normalize(combine(start, update), round_trip=False)
    split = []
    for mode in (True, False):
        saved = normalize(start, round_trip=mode)
        split.append(normalize(combine(saved, update), round_trip=mode))
    assert direct == split[1] == [0.0, -400.0, -inf]
    assert split[0] == [-inf, 0.0, -inf]
    print("Direct update          ", direct)
    print("Split through weights  ", split[0])
    print("Split through log state", split[1])


if __name__ == "__main__":
    example()
