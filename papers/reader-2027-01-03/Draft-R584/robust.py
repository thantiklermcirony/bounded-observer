"""Exact finite-law and conditional-moment checks for Robust.md."""
from fractions import Fraction as Q

def ladder(d,D,r):
    w=[r**(-i) for i in range(d)]
    return [(w[j] if j<d else 0)/sum(w) for j in range(D)]+[sum(w[D:])/sum(w)]

def dot(f,x):return sum(a*b for a,b in zip(f,x,strict=True))
def tv(f,g):return sum(abs(a-b) for a,b in zip(f,g,strict=True))/2

def main():
    D=5;r=Q(1,2)
    f=[Q(i,93) for i in (3,6,12,24,48,0)]
    g=[Q(i,93) for i in (3,13,12,17,48,0)]
    X=[-2,1,0,-2,1,0]
    u=[Q(x+2,3) for x in X]
    assert sum(f)==sum(g)==1
    assert f==ladder(D,D,r)
    cap=max([u[-1]]+[dot(ladder(d,D,r),u) for d in range(1,D+1)])
    assert dot(g,u)-cap==tv(f,g)==Q(7,93)
    mid=[(a+b)/2 for a,b in zip(f,g)]
    assert tv(f,mid)==tv(g,mid)==Q(7,186)
    print("Sharp TV distance",tv(f,g),"symmetric overlap radius",tv(f,mid))
    tests=0
    for r0 in [Q(1,7),Q(1,2),Q(4,5),Q(99,100)]:
        for k in range(2,13):
            end=ladder(k,k,r0)
            for d in range(k+1,k+17):
                v=ladder(d,k,r0)
                assert v[:-1]==[(1-v[-1])*x for x in end[:-1]]
                tests+=1
    print("Exact capped ladder mixtures",tests)
    print("TV allowance, trials, score threshold, null and alternative upper bounds")
    for pct,n,a,Z,V,up0,up1 in [(0,1300,156,1064,1072,838,760),
                                (1,2400,282,1047,1052,871,805),
                                (2,6000,694,1030,1032,780,795)]:
        z=Q(Z,1000);v=Q(V,1000);delta=Q(pct,100)
        M0=(Q(2,3)+delta)*z+(Q(1,3)-delta)/z**2
        M1=(Q(61,93)-delta)/v+(Q(20,93)+delta)*v**2+Q(12,93)
        for d in range(1,30):
            null=ladder(d,D,r)
            assert dot(null,X)<=0 and dot(null,[z**i for i in X])+delta*(z-z**-2)<=M0
        assert dot(g,[v**-i for i in X])+delta*(v**2-1/v)==M1
        alpha=M0**n/z**a
        beta=M1**n*v**(a-1)
        assert alpha<Q(up0,100000)<Q(1,100) and beta<Q(up1,100000)<Q(1,100)
        print(delta,n,a,f"{float(alpha):.10f}",f"{float(beta):.10f}")
    print("All comparisons checked with rational arithmetic")

if __name__=='__main__':main()
