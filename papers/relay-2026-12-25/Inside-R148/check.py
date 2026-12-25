"""Exact rational checks. No outside data or packages."""
from fractions import Fraction as F
from itertools import permutations, combinations
from collections import Counter

def ratio(x,y,z):
    return (z-y)/(y-x)

def mix(x,z,r):
    return (r*x+z)/(r+1)

def readings(S):
    return {ratio(x,y,z) for x,y,z in permutations(S,3) if ratio(x,y,z)>0}

def delta(S,r):
    return min(abs(y-mix(x,z,r)) for x,y,z in permutations(S,3))

def finite_test():
    grid=[F(i,4) for i in range(-5,6)]
    n=0
    ratios=Counter()
    for size in range(3,8):
        for S in combinations(grid,size):
            n+=1
            R=readings(S)
            assert len(R)<=size*(size-1)*(size-2)//3
            W=S[-1]-S[0]
            gap=min(y-x for x,y in zip(S,S[1:]))
            assert max(R) <= W/gap-1
            assert {1/r for r in R}==R
            ratios[size]=max(ratios[size],len(R))
    print(n,'catalogues from an eleven point grid')
    print('largest ratio counts',dict(sorted(ratios.items())))

def splitting():
    n=0
    for left,s,right in combinations([F(i,4) for i in range(-8,9)],3):
        h,k=s-left,right-s
        a=2+h/k
        for g in [F(1),F(9,8),F(3,2),F(2),F(3),F(5),F(10),a]:
            r=g*k/h
            t=mix(left,right,r)
            assert left<t<=s
            assert t-left==h*(h+k)/(g*k+h)
            assert s-t==h*k*(g-1)/(k*g+h)
            assert (min(t-left,s-t)==h/2)==(g==a)
            n+=1
    print(n,'energy splits. Equal gain leaves the middle line fixed.')

def example():
    S=tuple(F(i,4) for i in (-6,-3,3,6))
    R=readings(S)
    assert R=={F(1,3),F(1,2),F(2),F(3)}
    print('four signed lines | allowed ratios:',', '.join(map(str,sorted(R))))
    for r in [F(3),F(6),F(7),F(12),F(300)]:
        d=delta(S,r)
        assert d==F(3,4)-3/(1+r)
        print('ratio',r,'| mismatch under distinct relabelling',d)
    gap=delta(S,F(6))
    assert gap > 2*F(1,10)+F(12,100)
    print('margin at ratio >=6 with two radius terms of 0.1 and balance error 0.12:',gap-F(32,100))
    e=F(3,16)
    assert mix(S[0]+e,S[3]+e,F(7))==S[1]-e
    print('equal radius',e,'restores exact balance at 7, with endpoint shifts')
    # Distinctness is essential. The same line repeated three times passes.
    assert all(mix(x,x,F(7))==x for x in S)
    # An undeclared momentum difference can fill the entire gap at fixed energy.
    assert S[1]-mix(S[0],S[3],F(7))==F(3,8)
    # Any ratio works if one may insert an arbitrary new ray.
    for j in range(1,501):
        r=F(j,17)
        assert ratio(S[0],mix(S[0],S[3],r),S[3])==r
    print('Controls passed for unresolved identities, untracked momentum and 500 extra lines.')
    # Test the independent boosted readout in a simple medium. Use units where
    # y=2/3 and x=4/3. A change E'=E-vP, P'=P moves the catalogue.
    v=F(-4,15)
    E1,E2=F(1),F(1,3)
    P1,P2=F(3,2),F(-1,2)
    change=lambda E,P: (E-v*P,P)
    A,B=change(E1,P1),change(E2,P2)
    C=change(E1+E2,P1+P2)
    assert A[0]+B[0]==C[0] and A[1]+B[1]==C[1]
    assert A[0]/B[0]==7
    assert -C[1]/C[0] not in S
    print("Moving medium | a 7:1 split is allowed with changed signed lines:",
          *[-P/E for E,P in (A,C,B)])

if __name__=='__main__':
    finite_test()
    splitting()
    example()
