"""R342. Integer certificates for dimension, plus a finite consistency check."""
from fractions import Fraction
from cmath import exp
from math import pi


def passes(N,D,c,L,h):
    """All arguments after D are rational. L is the probability bound."""
    return (1+((1+h)**N-1)/(D*L))**D >= (1+2*h*c/L)**(2*N)


def witness(N,c,e,h):
    c,e,h=map(Fraction,(c,e,h))
    L=e*e
    d=next(k for k in range(1,2*N+1) if passes(N,k,c,L,h))
    assert d==1 or not passes(N,d-1,c,L,h)
    assert passes(N,2*N,c,L,h)
    print(f"{float(c):.3f}  {float(e):.3f}   {float(L):.6f}   {float(h):.6f}    {d:3d}")


def two_rings(N):
    # Two arms advance once around a length-N clock. Read the sum at position zero.
    # Antisymmetric launch at position zero. The measured port is symmetric.
    K=2*N+1
    phases=[exp(2j*pi*i/K) for i in range(K)]
    for t in range(N+1):
        p=[]
        for z in phases:
            a=[0.0]*N
            b=[0.0]*N
            a[0]=2**-.5
            b[0]=-a[0]
            for _ in range(t):
                a=a[-1:]+a[:-1]
                b=[z*k for k in b[-1:]+b[:-1]]
            p.append(abs(a[0]+b[0])**2/2)
        if t<N:assert max(p)<1e-12
        else:assert abs(sum(v*z**(-N) for z,v in zip(phases,p))/K+.25)<1e-12
    print("Two cyclic arms, N=12. Silent at 0 through 11 and top coefficient -1/4 at 12.")


if __name__=="__main__":
    if not __debug__:raise RuntimeError("Use assertions.")
    print("N=60, one rational h per row. Dimension exclusions use exact fractions.")
    print("c      eps     L          h            D >=")
    for c,hs in [
        (".250",[".00028",".00017",".00018",".00031"]),
        (".245",[".00027",".00125",".00183",".00400"]),
        (".200",[".00176",".00496",".00755",".01460"]),
        (".100",[".00606",".01430",".02175",".03805"])]:
        for e,h in zip((".001",".010",".020",".050"),hs):
            witness(60,c,e,h)
    two_rings(12)

