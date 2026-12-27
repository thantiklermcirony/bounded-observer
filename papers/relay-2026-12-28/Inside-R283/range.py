"""Optimal count-only test against every closed memory with given width.
Exact integer survival counts. No sampling. Include all preselection outcomes.
"""
from itertools import product
from fractions import Fraction as F
from walk import weights,best

def advance(v,n):
    w=weights(n)
    return [sum(k*v[i+j-n] for j,k in enumerate(w) if 0<=i+j-n<len(v))
            for i in range(len(v))]

def survival(D,n):
    big,small=[1]*(D+1),[1]*D
    b=0
    while True:
        yield F(sum(big)-sum(small),4**(n*b))
        big,small=advance(big,n),advance(small,n)
        b+=1

def brute(D,n,b):
    w=weights(n)
    count=0
    for path in product(range(-n,n+1),repeat=b):
        hi=lo=s=0
        mass=1
        for x in path:
            s+=x
            hi=max(s,hi)
            lo=min(s,lo)
            mass*=w[x+n]
        if hi-lo<=D:count+=mass
    return F(count,4**(n*b))

def plan(D,n,level=F(1,20)):
    for b,q in enumerate(survival(D,n)):
        if q<=level:return b,q

def main():
    for D in range(7):
        for n in range(1,4):
            seq=survival(D,n)
            for b in range(6):
                assert next(seq)==brute(D,n,b)
            h=sum(best(2*n+D+1,n)[3])
            g=sum(best(2*n+D,n)[3]) if D else 0
            if n==1:assert h-g==(D+1)*(D+2)
    print('126 survival probabilities agree with full path enumeration.')
    print('D width   N outputs/step  first b giving 95% detection   miss probability')
    for D,n in [(0,1),(1,1),(2,1),(4,1),(5,1),(10,1),(20,1),(2,2),(4,4),(10,10)]:
        b,q=plan(D,n)
        print(D,n,b,f'{float(q):.9f}')
if __name__=='__main__':main()
