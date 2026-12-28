"""Exact source convention and a closed 3D family. No simulation archive needed."""
from math import log, exp, isclose
from fractions import Fraction as F


def rows(n):
    # Each 3-sphere is a join of two polygon boundaries.
    # Select one of two triangulations with equal unperturbed mass.
    for a in (4,n//2):
        D=F(2)+F(2*a*(n-a),n)
        for k in (a,n-a):
            d=n-k+2
            shell=k-3
            mid=1+d+F(shell,2)
            yield F(k,2*n),D,d,log(shell)-2/3*log(mid)


def response(n):
    data=list(rows(n))
    base=sum(p*d for p,D,d,g in data)
    within=sum(p*(D-d)*g for p,D,d,g in data)
    missing=sum(p*(base-D)*g for p,D,d,g in data)
    full=sum(p*(base-d)*g for p,D,d,g in data)
    assert isclose(full,within+missing,abs_tol=1.e-10)
    assert sum(p*(D-d)*D for p,D,d,g in data)==0
    v=sum(p*(base-D)**2 for p,D,d,g in data)
    assert sum(p*(base-d)*n*(base-D) for p,D,d,g in data)==n*v
    # beta=1/2. Opposite tilts, including the common quadratic factor
    # which cancels in each expectation.
    for compensated,answer in [(True,within),(False,full)]:
        def val(t):
            mass=[(p*exp(t*((D if compensated else base)-d)),g) for p,D,d,g in data]
            return sum(p*g for p,g in mass)/sum(p for p,g in mass)
        h=.0001/n
        assert isclose((val(h)-val(-h))/(2*h),answer,rel_tol=3.e-7,abs_tol=1.e-8)
    print(f"B={n:5} balanced {within:.6f}, correction {missing:.6f}, single {full:.6f}, retained {within/full:.6f}")


if __name__=='__main__':
    for n in (16,32,100,3000,30000):
        response(n)
    print("10 derivatives and the exact whole-web variance identities passed.")
