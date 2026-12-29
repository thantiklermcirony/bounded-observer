"""R365. Score a fixed 128-row fresh-bit trial or run exact synthetic checks."""
import argparse
import csv
from fractions import Fraction as F
from math import comb, factorial
from pathlib import Path


N = 128
MISSES = 4


def tail(p, n=N, k=MISSES):
    return sum(comb(n, j)*p**(n-j)*(1-p)**j for j in range(k+1))


def ceiling():
    # At q=pi/2, P = 3/4 - cos(pi/sqrt(2))/4. Rational upper bound via
    # pi < 3.141592654, monotonic cosine and the alternating expansion through x^18.
    z = F(3141592654, 1000000000)**2 / 2
    c = sum((-z)**j/factorial(2*j) for j in range(10))
    assert F(3,4)-c/4 < F(901425, 1000000)
    return F(911425, 1000000)


def evaluate(rows):
    expected = ["trial","bit","guess"]
    if next(rows, None) != expected:
        raise ValueError("expected trial,bit,guess header")
    count = correct = 0
    for row in rows:
        count += 1
        if (len(row) != 3 or row[0] != str(count) or row[1] not in ("0","1")
                or row[2] not in ("0","1","missing")):
            raise ValueError(f"row {count} needs consecutive index, bit 0/1 and guess 0/1/missing")
        correct += int(row[1] == row[2])
    if count != N:
        raise ValueError("need exactly 128 rows, including all missing guesses")
    return correct


def synthetic(misses):
    yield ["trial","bit","guess"]
    for j in range(N):
        bit = str(j % 2)
        yield [str(j+1),bit,"missing" if j<misses else bit]


def checks():
    p = ceiling()
    for i in range(N+1):
        assert evaluate(synthetic(i)) == N-i
    for i in [0, 1, 58, 128]:
        rows=list(synthetic(1))
        del rows[i]
        try:
            evaluate(iter(rows))
        except ValueError:
            pass
        else:
            raise AssertionError(i)
    assert tail(p)<F(1,100) and tail(p,k=5)>F(1,100)
    assert tail(F(99,100)) > F(99,100)
    print("Preselected 124/128 threshold. All 129 scores and four invalid file checks passed.")
    print("Ideal constant ceiling plus 0.01 allowance:",str(p))
    print("False rejection bound %.10f at this ceiling."%float(tail(p)))
    print("Pass probability lower bound %.10f for conditional success at least 0.99."%
          float(tail(F(99,100))))
    print("No laboratory trial. Synthetic inputs only.")


if __name__=="__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions.")
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--csv",type=Path)
    args=parser.parse_args()
    if args.csv:
        try:
            with args.csv.open(encoding="utf-8-sig",newline="") as data:
                score=evaluate(csv.reader(data))
        except (ValueError,OSError,csv.Error) as exc:
            parser.error(str(exc))
        print(f"{score} of 128. Predeclared threshold met: {score>=124}.")
        print("Use only with the separately verified premises of Test.md.")
    else:
        checks()
