"""Exact arithmetic tests for calibrated swaps, in units with beta*g = log(2).
Energies are in multiples of g. The thermometer high:low odds are 1:2.
"""
from fractions import Fraction as F
from math import floor,ceil


def first_inversion(ki, kj, wi, wj, limit):
    for N in range(1, limit+1):
        gap=N*(ki-kj)
        for m in range(floor(gap)-1,ceil(gap)+2):
            ratio=F(wi,wj)**N*F(2)**m  # population of first / second
            if (gap-m)*(ratio-1)>0:
                return N,m,gap-m,ratio
    return None


def main():
    # Exact Gibbs gaps for ranks 4,2,1. Compare all pairs with the ladder.
    for i in range(3):
        for j in range(3):
            assert first_inversion(F(i),F(j),2**(2-i),2**(2-j),128) is None
    print("PASS  Three calibrated levels. All pairs through N=128.")
    # Same matter energy on two differently flagged outcomes.
    x=first_inversion(0,0,1,2,128)
    assert x==(2,1,-1,F(1,2))
    print("PASS  Equal energies, ranks 1 and 2. First inversion (N,m,gap,ratio):",x)
    # Independent sheet-only energy with the same rank on two labels.
    x=first_inversion(F(1,2),0,1,1,128)
    assert x==(3,1,F(1,2),2)
    print("PASS  Gap g/2, equal ranks. First inversion (N,m,gap,ratio):",x)
    # Stress-test an exactly known grid of gaps versus the upper bound.
    count=0
    for N in range(1,25):
        for j in range(-72,73):
            k=F(j,17)
            for d in range(-4,5):
                lo,hi=ceil(N*k)-1,floor(N*k)+1
                if all((N*k-m)*(N*d-m)>=0 for m in (lo,hi)):
                    assert abs(d-k)<=F(1,N)
                    count+=1
    print("PASS ",count,"accepted two-bracket cases obey the bound.")


if __name__=='__main__':
    if not __debug__:
        raise RuntimeError("Run without -O.")
    main()
