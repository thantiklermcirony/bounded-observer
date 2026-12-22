"""Test quietness with exact integer counts; include a finite-depth trap."""
from fractions import Fraction

def histories(n):
    for a in range(n+1):
        for c in range(n-a+1):
            yield a,c

def exhaustive(delta,limit):
    # Sort by log_2 probability, discarding a common constant.
    # Equal probabilities cannot give positive work by a swap.
    for n in range(1,limit+1):
        ranges={}
        for a,c in histories(n):
            e=(n-a-c)*delta.denominator + (2*delta.denominator+delta.numerator)*c
            lo,hi=ranges.get(a-c,(e,e))
            ranges[a-c]=min(lo,e),max(hi,e)
        cheapest=None
        for key in sorted(ranges):
            lo,hi=ranges[key]
            if cheapest is not None and hi>cheapest:
                return n
            cheapest=min(cheapest,lo) if cheapest is not None else lo
    return None

print("p proportional to (4,2,1), E=(0,1,2+delta)")
print("  delta    k    l    first depth   probability ratio   energy inversion")
for delta in [Fraction(1,2),Fraction(1,5),Fraction(1,20),Fraction(1,50),Fraction(1,1000)]:
    l=1//delta+1
    k=l+1
    # high-probability mixed string 0^k 2^l vs all 1s.
    ratio=Fraction(4**k,2**(k+l))
    inversion=l*(2+delta)-(k+l)
    assert ratio==2 and inversion>0 and (l-1)*delta<=1
    if k+l<=105:
        assert exhaustive(delta,k+l)==k+l
    print(f"{str(delta):>7} {k:4d} {l:4d} {k+l:14d} {str(ratio):>19} {str(inversion):>18}")
assert exhaustive(Fraction(0),60) is None
print("Exact Gibbs control: no inversion through depth 60.")
print("All histograms checked for the first four rows. Last row uses the integer proof.")
