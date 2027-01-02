"""A4 recurrence audit by pushing whole permutation-orbit masses forward.

Python 3, standard library only. Uses all 120 coordinate permutations as the
symmetry group, without identifying a vector with its negative. Each state
carries the sum over its orbit. Transition multiplicities count destinations
from a single source representative. Equivariance gives the same counts from
every point in that orbit. Division by orbit size recovers each coefficient.
"""
from collections import Counter, defaultdict
from functools import lru_cache
from itertools import permutations
from math import factorial, prod

Z = (0,0,0,0,0)
X = tuple(set(permutations((-1,1,0,0,0))))
Y = tuple(set(permutations((-1,-1,0,1,1))))
assert len(X) == 20 and len(Y) == 30


@lru_cache(None)
def size(x):
    return factorial(5)//prod(factorial(n) for n in Counter(x).values())


@lru_cache(None)
def exits(x, which):
    a,b,c,d,e = x
    counts = Counter(tuple(sorted((a+i,b+j,c+k,d+l,e+m)))
                     for i,j,k,l,m in (X if which == 1 else Y))
    return tuple(counts.items())


def push(row, which):
    result = defaultdict(int)
    for x, mass in row.items():
        if not mass:
            continue
        if which == "A":
            result[x] += 24*mass
            for y, mult in exits(x, 1):
                result[y] += 2*mass*mult
        else:
            assert which == "B"
            for y, mult in exits(x, 1):
                result[y] += 38*mass*mult
            for y, mult in exits(x, 2):
                result[y] += 8*mass*mult
    assert sum(result.values()) == sum(row.values())*(64 if which=="A" else 1000)
    return result


def minus(x, y):
    result = dict(x)
    for k, value in y.items():
        result[k] = result.get(k,0) - value
    return {k:v for k,v in result.items() if v != 0}


def check(row, degree):
    for x, v in row.items():
        assert sum(x)==0 and sum(abs(i) for i in x) <= 2*degree
        assert v % size(x) == 0
        assert row.get(tuple(-i for i in reversed(x)),0)==v
    return {x:v//size(x) for x,v in row.items() if v<0}


def sequence(first_mass, degree, label):
    rows = [{Z:first_mass}, push({Z:1}, "A")]
    for n in range(2,degree+1):
        rows.append(minus(push(rows[-1],"A"),push(rows[-2],"B")))
    for n,row in enumerate(rows):
        neg = check(row,n)
        if label=="H" or n>=13:
            assert not neg, (label,n,neg)
        elif n:
            print(f"{label}{n} negative orbits: {len(neg)}")
            for x,v in sorted(neg.items()):
                print(f"  {x}  size={size(x)}  coefficient={v}")
    print(f"{label}: nonnegative in every orbit at degrees "
          f"{1 if label=='H' else 13} through {degree}")
    return rows


def comparison(T,n,k,r):
    v = T[r]
    for _ in range(k):
        v = push(v,"B")
    diff = minus(T[n], v)
    assert not check(diff,n), (n,k,r)
    print(f"T{n} >= B^{k} T{r}: {len(diff)} strictly positive difference orbits")


def main():
    if not __debug__:
        raise RuntimeError("Run without -O so all assertions execute")
    T = sequence(2,38,"T")
    sequence(1,12,"H")
    for k in range(13):
        comparison(T,26+k,13,k)
    print("All orbit checks passed.")


if __name__ == "__main__":
    main()
