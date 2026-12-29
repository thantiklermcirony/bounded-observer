"""Exact moment checks. These are algebraic examples, not measured webs."""
from fractions import Fraction as F
from itertools import product


def audit(K,B,a,b):
    # 2 beta = 1. Real amplitudes with unit total statistical weight.
    pref = F(1,len(a)*B)
    L = sum(x*x for x in a)*pref
    V = sum(x*x for x in b)*pref
    R = -sum(x*y for x,y in zip(a,b))*pref
    M = K*R/8
    assert R*R <= L*V and V <= B
    assert (8*M)**6*B <= (K**3*B**2)**2*L**3
    return L,V,R,M


if __name__=="__main__":
    if not __debug__:
        raise RuntimeError("Require assertions.")
    count=0
    for a in product(range(-2,3),repeat=2):
        for n in product(range(-3,4),repeat=2):
            b=[F(2,10)*(x+3*y) for x,y in zip(a,n)]
            L,V,R,M=audit(F(1,4),8,a,b)
            cross=F(sum(x*y for x,y in zip(a,n)),16)
            assert R == -F(2,10)*(L+3*cross)
            count+=1
    print(count,"two-sample cross checks with background 5 and normalization 10.")
    print("B, worst bounded-count mass, fixed-room-response mass, count needed for constant mass")
    for t in (1,2,4,8,16,32):
        B=t**6
        K=F(1,t**4)
        a=[-t**3]
        l,v,r,m=audit(K,B,a,[B])
        assert (l,v,r,m)==(1,B,t**3,F(1,8*t))
        _,_,r2,m2=audit(K,B,a,[t**3])
        assert r2==1 and m2==K/8
        l3,_,_,m3=audit(K,B,[-t**4],[B])
        assert m3==F(1,8) and l3==t**2
        print(B,m,m2,l3)
