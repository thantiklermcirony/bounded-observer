"""R364. Score one complete tape. Python 3.11+, standard library only.

    python -B trial.py
    python -B trial.py --file tape.txt
    python -B trial.py --file -
    python -B trial.py --tape 00112233...   (replace with 105 actual digits)
    python -c "print('00112233'*13+'0')" | python -B trial.py --file -

Tape files contain 105 digits 0 to 3 in order, optionally separated by
whitespace. Each digit is one JOINT label. The label names are fixed.
The two decisions are nested. Choose the rule before seeing a tape.
"""
from argparse import ArgumentParser
from decimal import Decimal, localcontext, ROUND_CEILING, ROUND_FLOOR
from fractions import Fraction as F
from itertools import product
from math import comb
from pathlib import Path
import sys


WORDS = {"A": "00112233", "B": "01123221"}
TRAINING = {(word*2)[i:i+9]: (name, i)
            for name, word in WORDS.items() for i in range(8)}


def parse(text):
    tape = "".join(text.split())
    if len(tape) != 105 or any(c not in "0123" for c in tape):
        raise ValueError("expected exactly 105 digits from 0 to 3, with optional whitespace")
    return tape


def score(text):
    """Return (family, zero-based phase, failed edge starts) or None."""
    y = parse(text)
    fit = TRAINING.get(y[:9])
    if fit is None:
        return None
    name, i = fit
    predicted = (WORDS[name]*14)[i:i+105]
    failures = tuple(t for t in range(8, 104) if y[t:t+2] != predicted[t:t+2])
    return name, i, failures


def report(result):
    if result is None:
        print("Inconclusive. The first nine labels fit no permitted rotation. No retraining.")
        return
    name, i, failures = result
    print(f"Training matched {name} ({WORDS[name]}) at zero-based phase {i}.")
    print(f"{96-len(failures)} of 96 timed edges have both endpoints correct.")
    if failures:
        print("Failed edge starts, indexed from zero:", *failures)
    print("Exact rule:", "pass" if not failures else "fail")
    print("At most two misses:", "pass" if len(failures) <= 2 else "fail")
    print("Use the preselected rule. The tape alone cannot certify dimension or isolation.")


def bound(n, drift):
    """Exact conditional upper bound, using at most two missed opportunities."""
    if n not in (1, 2, 3) or not F(0) <= drift <= 1:
        raise ValueError("invalid multiplicity or drift")
    N = 12*n
    k = N-2
    p = min(F(1), F(n-1, n)+F(drift))
    q = F(k, N)
    if p >= q:
        return F(1)
    if p == 0:
        return F(0)
    z = q*(1-p)/(p*(1-q))
    value = (1-p+p*z)**N / z**k
    assert z > 1
    assert value == (p/q)**k * ((1-p)/(1-q))**(N-k)
    # A sanity check only. The drift argument need not assume independent hits.
    tail = sum(comb(N, i)*p**i*(1-p)**(N-i) for i in range(k, N+1))
    assert 0 < tail <= value < 1
    return value


def split(table):
    a, b, c, d = table
    return min(table) > 0 and a*d == b*c


def outward(value, direction=ROUND_CEILING):
    with localcontext() as ctx:
        ctx.prec = 12
        ctx.rounding = direction
        return Decimal(value.numerator) / Decimal(value.denominator)


def spectators(word):
    """All smallest spectator additions reversing the full-space verdict."""
    counts = tuple(word.count(x) for x in "0123")
    for extra in range(1, 5):
        solutions = []
        for more in product(range(extra+1), repeat=4):
            if sum(more) != extra:
                continue
            total = tuple(x+y for x, y in zip(counts, more))
            if split(total) != split(counts):
                solutions.append(total)
        if solutions:
            return extra, solutions
    raise AssertionError("no spectator witness")


def checks():
    assert len(TRAINING) == 16
    base = "00112233"*13+"0"
    assert parse(" \n".join(base)) == base
    for bad in (base[:-1], base+"0", "4"+base[1:], "x"+base[1:]):
        try:
            parse(bad)
        except ValueError:
            continue
        raise AssertionError("malformed tape accepted")
    counts = [0, 0, 0]
    for name, word in WORDS.items():
        for phase in range(8):
            y = "".join(word[(t+phase) % 8] for t in range(105))
            assert score(y) == (name, phase, ())
            # Clock-controlled increments can fake a perfect tape with four
            # source directions, violating the repeated fixed-operation premise.
            state = int(word[phase])
            stream = [str(state)]
            for t in range(104):
                j = (t+phase) % 8
                state = (state + int(word[(j+1) % 8]) - int(word[j])) % 4
                stream.append(str(state))
            assert "".join(stream) == y
            for j in range(105):
                for a in "0123":
                    if y[j] == a:
                        continue
                    result = score(y[:j]+a+y[j+1:])
                    if j < 9:
                        assert result is None
                        counts[0] += 1
                    else:
                        missed = (103,) if j == 104 else (j-1, j)
                        assert result == (name, phase, missed)
                        counts[len(missed)] += 1
            changed = y[:9]+"".join(str((int(x)+1) % 4) for x in y[9:11])+y[11:]
            assert score(changed) == (name, phase, (8, 9, 10))
    assert counts == [432, 48, 4560]
    print("16 rotations. Training errors, one missed edge, two missed edges:", *counts)
    print("All 16 ideal tapes reproduced by a four-state source with timed control.")
    for name, word in WORDS.items():
        extra, tables = spectators(word)
        assert extra == (1 if name == "A" else 4)
        assert len(tables) == (4 if name == "A" else 1)
        for table in tables:
            # The shift remains on the original eight positions. Each added
            # address is fixed, and no extra address is initially populated.
            alphabet = word+"".join(x*(table[int(x)]-word.count(x)) for x in "0123")
            perm = list(range(1, 8))+[0]+list(range(8, 8+extra))
            assert sorted(perm) == list(range(len(alphabet)))
            assert tuple(alphabet.count(x) for x in "0123") == table
            for phase in range(8):
                j, tape = phase, ""
                for _ in range(105):
                    tape += alphabet[j]
                    j = perm[j]
                assert score(tape) == (name, phase, ())
        print(f"{name} first opposite verdict at dimension {8+extra}. Tables:", tables)
    print("Drift, multiplicity, hits needed, trials, Chernoff bound, exact fraction")
    for e in (F(0), F(1, 100), F(1, 20)):
        values = []
        for n in range(1, 4):
            value = bound(n, e)
            assert F(outward(value)) >= value
            print(e, n, 12*n-2, 12*n, outward(value), value)
            values.append(value)
        print(f"Worst conditional bound at drift {e}: {outward(max(values))}")
    eta = F(1, 1000)
    lower = (1-eta)**105 + 96*eta*(1-eta)**104
    assert lower == F(1095*999**104, 1000**105)
    assert lower >= F(outward(lower, ROUND_FLOOR)) > F(98, 100)
    print(f"Independent substitutions at rate {eta}, tolerant pass lower bound: {outward(lower, ROUND_FLOOR)}")
    print("All tapes here are synthetic. No physical trials.")


if __name__ == "__main__":
    parser = ArgumentParser(description=__doc__)
    args = parser.add_mutually_exclusive_group()
    args.add_argument("--tape", help="one 105-digit tape")
    args.add_argument("--file", help="one UTF-8 tape file or - for standard input")
    options = parser.parse_args()
    if options.tape is None and options.file is None:
        if not __debug__:
            parser.error("rerun with Python assertions enabled")
        checks()
    else:
        try:
            data = options.tape
            if options.file is not None:
                data = (sys.stdin.read() if options.file == "-"
                        else Path(options.file).read_text(encoding="utf-8-sig"))
            report(score(data))
        except (OSError, ValueError) as exc:
            parser.error(str(exc))
