"""Checks on three-copy mixing and a common pair of real Fourier quadratures."""
from fractions import Fraction as R
from itertools import product
from math import prod

def mm(A,B):
    return [[sum(x*y for x,y in zip(r,c)) for c in zip(*B)] for r in A]
def tr(A): return [list(t) for t in zip(*A)]
def diag(d):return [[x if i==j else 0 for j in range(len(d))] for i,x in enumerate(d)]
def mul(t,A): return [[t*v for v in r] for r in A]
def kron(A,B):return [[x*y for x in r for y in s] for r in A for s in B]
def unit(n):return diag([R(1)]*n)
def run():
    M=[[R(2,3)-int(i==j) for i in range(3)] for j in range(3)]
    assert mm(M,M)==unit(3) and [sum(r) for r in M]==[1]*3
    O=[[0,1],[-1,0]]
    K=[[0,1],[1,0]]
    mix=kron(M,unit(4))
    n=0
    for t,p in product([R(1,9),R(1,4),R(1),R(4),R(9)], [R(1,5),R(1),R(3),R(7,2)]):
        P=diag([t,1/t])
        assert mm(mm(P,K),P)==K
        cost=kron(unit(2),P)
        field=mul(p,kron(O,K))
        # Map canonical (X1,X2,pi1,pi2) to (X1,X2,p*pi2,p*pi1)
        T=[[1,0,0,0],[0,1,0,0],[0,0,0,p],[0,0,p,0]]
        assert mm(mm(T,kron(O,unit(2))),tr(T))==field
        assert mm(mm(tr(T),cost),T)==diag([t,1/t,p*p/t,p*p*t])
        gen=mm(field,cost)
        assert mm(gen,gen)==mul(-p*p,unit(4))
        for B in (field,cost,gen):
            C=kron(unit(3),B)
            assert mm(mm(mix,C),tr(mix))==C
        n+=1
    print(n,"mode calibrations. Canonical coordinates, energy and squared frequency exact.")
    wrong=diag([2,2])
    assert mm(mm(wrong,K),wrong)==mul(4,K)
    assert mm(mm(M,diag([2]*3)),tr(M))==diag([2]*3)
    print("A doubled energy passes mixing. Flux coefficient 4 instead of 1.")
    for depth in range(1,9):
        a=[prod(word) for word in product(M[0],repeat=depth)]
        assert sum(a)==sum(t*t for t in a)==1
        assert max(map(abs,a))==R(2,3)**depth
        assert sum(abs(t**3) for t in a)==R(17,27)**depth
    print("Signed three-port tree through depth 8. Exact moment identities.")
    print("PASS")
if __name__=="__main__":
    if not __debug__:raise RuntimeError("Enable assertions")
    run()
