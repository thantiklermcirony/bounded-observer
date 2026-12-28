"""Arithmetic replay of the two-projection extremum."""
from fractions import Fraction as F
from itertools import product
from math import ceil
if not __debug__:raise RuntimeError("Run with assertions.")

def optimum(n,d,k,c):
    plus=min(n*k,d)
    minus=min(n*k,d-plus)
    return (plus*(1+c)+minus*(1-c))/(2*d)

def peak(n,d,c,t):
    if t<=F(n,d):return F(1,d)
    if t<=F(1,2):return t/n
    assert c>0 and t<=(1+c)/2
    return (t-(1-c)/2)/(n*c)

def main():
    count=0
    for n in range(1,7):
        for d in range(2*n,2*n+10):
            for k in range(1,d+2):
                for j in range(6):
                    c=F(j,5)
                    t=optimum(n,d,k,c)
                    assert (t>F(1,2))==(c>0 and 2*n*k>d)
                    # Enumerate every feasible eigenbasis occupancy at small dimensions.
                    choices=((x,y) for x in range(min(n*k,d)+1)
                             for y in range(min(n*k,d-x)+1)
                             if d-x-y<=(d-2*n)*k)
                    extreme=max((x*(1+c)+y*(1-c))/(2*d) for x,y in choices)
                    assert t==extreme
                    assert ceil(d*peak(n,d,c,t))<=k
                    count+=1
    print(count,'finite occupancy checks matched.')
    for d in (8,12,16):
        print('n=4, c=3/5, d=%d:'%d, ' '.join(f'k={k} {optimum(4,d,k,F(3,5))}' for k in (1,2,3,4)))
    for c in (F(0),F(1,2),F(1)):
        for d in (4,7,12):
            for x in range(21):
                t=F(2,d)+((1+c)/2-F(2,d))*F(x,20)
                k=ceil(d*peak(2,d,c,t))
                assert optimum(2,d,k,c)>=t
                assert k==1 or optimum(2,d,k-1,c)<t
    print('189 inverse thresholds checked.')
main()
