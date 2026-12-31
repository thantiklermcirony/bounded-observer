"""Exact finite charge sets, independent cross-checks of asymptotic construction."""
from itertools import permutations,product
from math import gcd,ceil
from fractions import Fraction as Q

def counts(n):
    return [(i,j,n-i-j) for i in range(n+1) for j in range(n-i+1)]
def add(x,y):return tuple(a+b for a,b in zip(x,y))
def sub(x,y):return tuple(a-b for a,b in zip(x,y))
def rotate(g):return [g[i:]+g[:i] for i in range(3)]
def words(n,g):
    D=rotate(g)
    return {tuple(sum(x*y for x,y in zip(k,t)) for t in zip(*D)) for k in counts(n)}
def total(n,g):
    vals={sum(x*y for x,y in zip(k,g)) for k in counts(n)}
    return {(i,j,-i-j) for i,j in product(vals,repeat=2) if -i-j in vals}
def complete(V,X):
    x=next(iter(X))
    return {t for v in V for t in [add(x,v)] if all(sub(t,w) in V for w in X)}
def permutation_minimum(m):
    return (3*m+1)//2 + int(m==3 or m%8 not in (0,1,3))
def certificate(n,m,j,hits):
    # j entries are 2n-3m minus the desired three total energies.
    for k in hits:
        x=[u+4*a+5*b for u,(a,b,c) in zip(j,rotate(k))]
        assert sum(x)==6*n
        lo=[max(0,ceil(Q(t-n,4))) for t in x]
        hi=[t//5 for t in x]
        if any(l>h for l,h in zip(lo,hi)) or sum(lo)>n or sum(hi)<n:return False
    return True
def block_proof():
    for m in [1,2,3,4,5,6,7,8,11]:
        n=permutation_minimum(m)
        h=2*n-3*m
        assert certificate(n,m,(h,)*3,counts(m))
        print('complete central block',m,'signals',n,'bank triples')
    for m in [2,4,5,6,7]:
        n=(3*m+1)//2
        h=2*n-3*m
        for u in counts(3*h):
            # For the pure-symbol extremes only the lower row bounds are needed.
            assert max(sum(max(0,ceil(Q(a+b-n,4))) for a,b in zip(u,g))
                       for g in rotate((0,4*m,5*m)))>n
    print('All missing residues obstructed by pure-symbol lower bounds.')
def check():
    g=(-3,1,2)
    V={(0,0,0)}
    for n in range(1,13):
        V={add(x,y) for x in V for y in permutations(g)}
        U=total(n,g)
        assert V<=U
        for m in range(1,9):
            C=words(m,g)
            assert len(C)==(m+1)*(m+2)//2
            if n<(3*m+1)//2:
                continue
            if n>2*m:continue
            a,b=complete(U,C),complete(V,C)
            want=(3*m+1)//2+int(m in (2,3,4))
            assert bool(a)==(n>=want)
            assert bool(b)==(n>=permutation_minimum(m))
            if n==want: print('signals',m,'first n',n,'complete sectors at first n',len(a),len(b))
            if n==2*m:assert complete(words(n,g),C)=={(0,0,0)}
    for m in range(5,161):
        n=(3*m+1)//2
        h=2*n-3*m
        for i,j,k in counts(m):
            x=[h+4*i+5*j,h+4*j+5*k,h+4*k+5*i]
            assert sum(t%5 for t in x)<=n and max(t//5+t%5 for t in x)<=n
    print('Total-zero row checks at t=0 through 160 signals.')
def general():
    # Exact interval test for integer row corrections in units (0,a,b).
    tests=0
    for a,b in [(a,b)for b in range(2,11) for a in range(1,b) if gcd(a,b)==1]:
        A,B=a+b,2*b-a
        speed=max(Q(A,B),Q(B,A))
        g=(0,a,b)
        for m in range(1,10):
            n=ceil(speed*m)+3*b
            n+=(-m-n)%3
            s=(n+m)//3
            for k in counts(m):
                # Find shifts with row sum zero, column totals fixed.
                lo=hi=0
                for r in rotate(k):
                    x,y,z=[s-t for t in r]
                    l=max(ceil(Q(-x,b-a)),ceil(Q(-z,a)))
                    h=y//b
                    assert l<=h
                    lo+=l
                    hi+=h
                assert lo<=0<=hi
                tests+=1
    print(tests,'rational gap and count assignments, integer row shifts verified.')
if __name__=='__main__':
    if not __debug__:raise RuntimeError('Enable assertions.')
    check()
    block_proof()
    general()
