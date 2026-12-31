"""Finite checks for Check.md. Python 3.11 standard library, no data files."""

from fractions import Fraction as F
from itertools import product
from math import comb


def gate(kind, pulse, x):
    """Return (output basis index, amplitude) for one monomial gate."""
    if kind == "quarter":
        return (x, 1j**x) if pulse == "U" else ((x + 1) % 4, 1)
    if kind == "permutation":
        return ((1, 0, 2) if pulse == "U" else (0, 2, 1))[x], 1
    assert kind == "identity"
    return x, 1


def station(kind, selector, control, left, right):
    wires = [left, right]
    amplitude = 1
    for pulse, port, switch in (
        ("V", 1, control),
        ("U", 0, selector),
        ("V", 0, control),
        ("U", 1, selector),
    ):
        if switch:
            wires.reverse()
        wires[port], factor = gate(kind, pulse, wires[port])
        amplitude *= factor
        if switch:
            wires.reverse()
    return tuple(wires), amplitude


def prepare(targets, a_weights=(1, 1), controls=(0, 1)):
    # Register order A, B, C, L1, R1, L2, R2, leaked bit.
    # Use integer Gaussian amplitudes and divide by the squared norm at scoring.
    return {(a, b, c, *targets, 0): a_weights[a]
            for a, b, c in product(range(2), range(2), controls)}


def route(state, kinds, echo=False):
    output = {}
    for (a, b, c, l1, r1, l2, r2, m), v in state.items():
        t1, v1 = station(kinds[0], a ^ echo, c, l1, r1)
        t2, v2 = station(kinds[1], b ^ echo, c, l2, r2)
        output[a, b, c, *t1, *t2, m] = v * v1 * v2
    assert len(output) == len(state)
    return output


def copy_parity(state):
    return {(*key[:-1], key[-1] ^ key[0] ^ key[1]): v
            for key, v in state.items()}


def expect(state, observable):
    value = 0
    norm = 0
    for key, amp in state.items():
        a, b, c, l1, _, l2, _, m = key
        out = list(key)
        sign = (-1)**(a + b)
        if observable in ("XA", "XB"):
            out[int(observable == "XB")] ^= 1
            factor = 1
        elif observable == "parity X":
            out[2] ^= 1
            factor = -sign
        elif observable == "parity -Y":
            out[2] ^= 1
            factor = sign * 1j * (-1)**c
        elif observable == "parity -leak":
            factor = sign * (-1)**m
        else:
            assert observable == "parity -targets"
            assert l1 in (1, 2) and l2 in (1, 2)
            factor = sign * (-1)**(l1 + l2)
        value += state.get(tuple(out), 0).conjugate() * factor * amp
        norm += amp.conjugate() * amp
    # The sums here are small integer Gaussian numbers, exact in binary64.
    assert value == int(value.real) and norm == int(norm.real) and norm.real > 0
    return F(int(value.real), int(norm.real))


def scores(cut, echoed, meter):
    d = expect(cut, meter)
    a, b = expect(echoed, "XA"), expect(echoed, "XB")
    probability = (1 + F(2, 5) * d + F(3, 10) * (a + b)) / 2
    return d, a, b, probability


def report(title, measured, expected):
    assert measured == expected
    print(f"{title}: " + " ".join(map(str, measured)))


def pass_probability(n, p):
    return sum(comb(n, j) * (1 - p)**j * p**(n - j) for j in range(3))


def main():
    print("D  X_A  X_B  success probability")
    kinds = ("quarter", "quarter")
    for targets in product(range(4), repeat=4):
        cut = route(prepare(targets), kinds)
        observed = scores(cut, route(cut, kinds, echo=True), "parity X")
        assert observed == (1, 1, 1, 1)
        assert (expect(cut, "XA"), expect(cut, "XB")) == (0, 0)
    report("quarter, all 256 inputs", observed, (1, 1, 1, 1))
    print("quarter without echo: X_A = X_B = 0")

    zeros = (0, 0, 0, 0)
    kinds = ("identity", "quarter")
    cut = route(prepare(zeros, a_weights=(3, 1)), kinds)
    observed = scores(cut, route(cut, kinds, echo=True), "parity -Y")
    report("sharp null", observed, (F(4, 5), F(3, 5), 1, F(9, 10)))

    kinds = ("identity", "identity")
    cut = copy_parity(route(prepare(zeros), kinds))
    echo = route(cut, kinds, echo=True)
    report("leak remains", scores(cut, echo, "parity -leak"), (1, 0, 0, F(7, 10)))
    report("illicit undo", scores(cut, copy_parity(echo), "parity -leak"),
           (1, 1, 1, 1))

    kinds = ("permutation", "permutation")
    cut = route(prepare(zeros, controls=(0,)), kinds)
    report("real permutations", scores(cut, route(cut, kinds, echo=True),
                                       "parity -targets"), (1, 1, 1, 1))

    # Compare the squared radicals before rounding the null upward.
    p0, p1, bias = F(922, 1000), F(99, 100), F(1, 100)
    diff = 2 * (p0 - bias - F(65, 100))
    assert diff > 0 and diff**2 > F(1, 4) + F(24, 100) * F(1, 10)
    risk, power = pass_probability(80, p0), pass_probability(80, p1)
    assert risk < F(5, 100) and power > F(95, 100)
    print("80 trials, at least 78 successes")
    print(f"binomial upper tail at {p0}: {float(risk):.10f}")
    print(f"binomial upper tail at {p1}: {float(power):.10f}")


if __name__ == "__main__":
    main()
