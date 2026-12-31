"""Exact counterexamples and finite leakage. Python standard library."""
from fractions import Fraction as F
from math import comb, factorial
from itertools import combinations


def elementary(lam,k):
    from math import prod
    return sum(prod(lam[i] for i in I) for I in combinations(range(len(lam)),k))


def examples():
    # Independent vs a shared random classical pure-state source.
    binary = [F(1,2)]*2
    print("One-track level 0 both models: 1/2")
    print("P(00) shared, independent:",F(1,2),F(1,4))
    print("Swap shared, independent:",1,sum(a*a for a in binary))
    print("Single site pure, bare and word-filtered P2:",0,F(1,2))
    # Thoma dust: limiting permutation data of uniform D-level launches.
    for n in (2,3,4,5,10):
        D = 1000000
        e = F(comb(D,n), D**n)
        assert 0 < 1-factorial(n)*e <= F(comb(n,2),D)
    print("Uniform D limit, bare P_n=1/n!, self swap=0.")
    # Shared biased launch and a randomly selected alternative extra mode.
    for rare in (F(1,100), F(1,10000), F(1,10**8)):
        lam = [(1-rare)/4]*4+[rare]
        union = 1-(1-rare)**38
        assert union <= 38*rare
        print("Extra mass",rare,"P5 %.11g; any 38-copy decision gap <= %.11g"%
              (float(elementary(lam,5)),float(union)))


def compressed():
    # Filter first n on an uneven faithful diagonal source of dimension 5.
    lam = [F(i,15) for i in range(1,6)]
    for n in range(1,6):
        e = elementary(lam,n)
        marginal = [w*elementary(lam[:j]+lam[j+1:],n-1)/(n*e)
                    for j,w in enumerate(lam)]
        assert sum(marginal) == 1
        q = sum(u**2 for u in marginal)
        # Outside slot is a selected port of a second filtered block.
        # e_{n+1} for the first n copies with this distinct last input.
        bigger = sum(u*elementary(lam[:j]+lam[j+1:],n)
                     for j,u in enumerate(marginal))/(n+1)
        assert 1-n*q == (n+1)*bigger/e
        assert F(1,5) <= q <= F(1,n)
        print("n",n,"weight",e,"q %.10f; 1-nq %.10f"%(float(q),float(1-n*q)))
    assert q == F(1,5)


if __name__ == "__main__":
    examples()
    compressed()
