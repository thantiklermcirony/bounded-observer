"""Autocorrelation test for a return check that cannot reveal the logical input."""
from fractions import Fraction as Q
from itertools import combinations
from math import comb,prod,factorial
from bands import build,windows,cost,half

def autocorr(d):
    return tuple(sum(p*d.get(x+j,0) for x,p in d.items()) for j in range(len(d)))

def endpoint(D,n,a):
    M=len(D);b=(n-1)//M
    assert b*M==n-1
    return Q(prod(prod(j*j-(min(D[a])-min(D[g]))**2 for j in range(1,b+1)) for g in D),
             factorial(n-1)**2)

def choose(x,j):
    return Q(prod(x-i for i in range(j)),factorial(j))

def binary():
    for L in range(1,10):
        for a in (Q(1,17),Q(1,5),Q(1,3),Q(3,8),Q(1,2)):
            _,g=min(windows((0,a),2*L+1))
            D=build(g,2*L+1); p=D[0];q=D[a]
            assert list(p.values())==list(q.values())[::-1]
            exact=[choose(L+a,j)*choose(L-a,L-j)/comb(2*L,L) for j in range(L+1)]
            assert list(p.values())==exact
            value=Q((-2)**L,factorial(L)*comb(2*L,L))*prod(a-L+1+2*j for j in range(L))
            assert value==half(0,p)!=0
            assert half(a,q)==(-1)**L*value
            if a==Q(1,2):assert value**2==Q(1,4**L)
            # At even order the contrast is the single highest harmonic times sin^(2L).
            D=build(min(windows((0,a),2*L))[1],2*L)
            A=autocorr(D[0]);B=autocorr(D[a])+(Q(0),)
            assert len(A)==len(B)==L+1
            for j in range(L+1):
                assert B[j]-A[j]==(-1)**(L+j+1)*A[-1]*comb(2*L,L-j)
    print('45 binary cases per parity. Half roots, nonvanishing and even contrast checked.')

def tests():
    tally=0
    for m in range(2,8):
        for s in combinations(range(1,7),m-1):
            P=[Q(i,7) for i in (0,)+s]
            for n in range(2,10):
                for _,g in windows(P,n):
                    D=build(g,n)
                    same=len(set(autocorr(d) for d in D.values()))==1
                    assert same==(m==2 and n%2==1)
                    if (n-1)%m==0:
                        assert all(endpoint(D,n,a)==autocorr(d)[-1] for a,d in D.items())
                    tally+=1
    print(tally,'nontrivial windows tested. Only two-phase odd orders hide the input throughout.')
    for den in range(2,26):
        for k in range(1,den):
            P={Q(0),Q(k,den)}
            S={(a+b)%1 for a in P for b in P}
            assert (len(S)<=2)==(2*k==den)
    print('Two-copy test passed on all 300 nonzero rational phase entries through denominator 25.')
    P={Q(0),Q(1,4)}
    S={(a+b)%1 for a in P for b in P}
    print('Quarter turn order three. Separate timers cost',2*cost(P,3),'joint minimum',cost(S,3))
    for width,g in windows(S,3):
        D=build(g,3)
        print('first level',g[0],'half returns at phases 0,1/4,1/2',
              *[str(half(a,D[a])**2) for a in sorted(S)])
if __name__=='__main__':
    if not __debug__:raise RuntimeError('Enable assertions')
    binary()
    tests()
