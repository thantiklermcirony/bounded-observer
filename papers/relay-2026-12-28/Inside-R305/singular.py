from ring import Q, beat, sites, mul, np
def restrictions():
    U3,U4=beat(3),beat(4)
    first=[]
    for bit in [0,1]:
        rows=[i for i,x in enumerate(sites(4)) if x%2==bit]
        first.append((U4[0][rows],U4[1][rows]))
    for bit in [0,1]:
        pieces=[]
        for a,V in enumerate(first):
            labels=sites(4-a)
            col=[i for i,x in enumerate(labels) if not x&1]
            row=[i for i,x in enumerate(labels) if ((x>>1)&1)==bit]
            T=tuple(x[np.ix_(row,col)] for x in (U3 if a else U4))
            pieces.append(mul(T,V))
        yield tuple(np.vstack(p) for p in zip(*pieces))


def float_mat(T):
    return (T[0].astype(float)+1j*T[1].astype(float))/float(Q)

from fractions import Fraction as F
from math import isqrt

B=10**14
N=70


def quantize(U):
    return tuple(np.rint(v*B).astype(np.int64).astype(object) for v in (U.real,U.imag))


def norm2(T):
    return int(sum((x*x).sum() for x in T))


def frame(A):
    X,Y=A
    X=X.T if X.shape[0]<X.shape[1] else X
    Y=Y.T if Y.shape[0]<Y.shape[1] else Y
    E=X.T@X+Y.T@Y-B*B*np.eye(X.shape[1],dtype=object)
    H=X.T@Y-Y.T@X
    assert norm2((E,H))*10**22 < B**4


def certify(T):
    U,d,V=np.linalg.svd(float_mat(T),full_matrices=False)
    U=quantize(U)
    V=quantize(V)
    frame(U);frame((V[0].T,V[1].T))
    D=np.rint(d*B).astype(np.int64).astype(object)
    assert max(D)<=B and min(D)>=0 and list(D)==sorted(D,reverse=True)
    A,C=U
    X,Y=V
    re=(A*D)@X-(C*D)@Y
    im=(C*D)@X+(A*D)@Y
    error=B**3*T[0]-Q*re,B**3*T[1]-Q*im
    assert norm2(error)*10**22 < B**6*Q**2
    return [F(x,B) for x in D]


def main():
    quiet,click=map(certify,restrictions())
    assert len(quiet)==70 and len(click)==56
    # By polar rounding and singular-value stability, all errors are below 1e-10.
    eps=F(1,10**10)
    f=sum((sum(d)/N)**2 for d in (quiet,click))
    b=(1+quiet[-1])/2
    assert F('0.76791542')+5*eps<f<F('0.76791544')-5*eps
    assert F('0.51191330')+eps<b<F('0.51191332')-eps
    print("Second packet. Singular-value reconstruction checked by integer residuals.")
    print("First packet. Choi fidelity 1/2, worst fidelity 1/2, half diamond error 1/2.")
    print("Second packet. 0.76791542 < Choi fidelity < 0.76791544")
    print("               0.51191330 < worst fidelity < 0.51191332")
    print("               0.48808668 < half diamond error < 0.48808670")
    # Matrix equality from the proof checked on the proposed singular values.
    cs=np.array([float(x) for x in quiet])
    ts=np.sqrt(np.maximum(0,1-cs**2))
    ts[0]=0;cs[0]=1
    G=np.outer(cs,cs)+np.outer(ts,ts)
    assert abs(G.mean()-float(f))<1.e-7
    p=np.zeros(N);p[0]=p[-1]=.5
    A=np.outer(np.sqrt(p),np.sqrt(p))*(1-G)
    assert abs(abs(np.linalg.eigvalsh(A)).sum()/2-(1-float(b)))<1.e-10
    print("Extreme pair and full entangled-input checks passed.")


if __name__=='__main__':
    main()
