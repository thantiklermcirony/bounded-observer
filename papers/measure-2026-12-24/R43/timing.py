"""Check unknown-time record statistics, spectral populations and the earlier clocks."""
from math import sqrt,pi,comb
from fractions import Fraction as F
from itertools import product
from probe import np,plus,kron,G,ops,close,f,T,g
def moment(k):
    return F(comb(6*k,3*k),4**(3*k))
def common(n):
    return sum((-1)**k*comb(n,k)*moment(k) for k in range(n+1))/2
def clock(p):
    W=np.array(list(product([1,-1],repeat=3)))
    sig=np.prod(W,axis=1)
    H=sig/4
    H[[1,7]]-=sig[[1,7]]
    close(sig@H,0)
    U=np.exp(1j*pi*H)
    scores=[]
    for idle in [2,0]:
        pair=W[:,1]*W[:,2-idle]
        w=np.where(pair==1,p,1-p)/2
        amp=w*np.exp(-1j*pi*pair/4)*U
        scores.append(sum(abs(amp[W[:,idle]==b].sum())**2 for b in [1,-1])/2)
    return scores
def check():
    print("n   one unknown phase   independent phases   (optimal success rates)")
    for n in [1,2,4,8,16,32,64,100]:
        e=common(n)
        independent=(1-moment(1))**n/2
        assert e>=independent
        if n>1:assert e>independent
        # A full-period trapezoidal sum with more than 6n samples is exact
        # in exact arithmetic by trigonometric degree.
        grid=np.arange(8*n+1)/(8*n+1)
        close(np.mean((1-np.sin(pi*grid)**6)**n)/2,float(e))
        print("%3d %.10f           %.10f"%(n,float(1-e),float(1-independent)))
    print("inner weight    drive    long-mean best decision    left clock    right clock")
    for N,M in [(3,2),(2,1),(3,1),(4,1),(5,1),(9,1),(19,1)]:
        # Choose the ratio (R+g)/(R-g)=N/M. Integrate over a common period.
        p=N/(N+M)
        a=(N-M)/(4*sqrt(N*M))
        R=sqrt(.25+a*a)
        close((1+a/R)/2,p)
        for shared in [False,True]:
            F0=G(*ops(shared),a)
            e,V=np.linalg.eigh(F0)
            L=V[:,np.abs(e)<R]
            X0=kron(plus[:,None],plus[:,None],np.eye(4))
            close(X0.conj().T@L@L.conj().T@X0,p*np.eye(4))
        b=2*sqrt(N*M)
        samples=np.arange(8*N)*b/(8*N)
        dec=(1+np.mean([f(t,a)**2 for t in samples]))/2
        left,right=clock(p)
        close(left,1)
        close(right,(p*p+(1-p)**2)/2)
        close(dec,(left+right)/2)
        print("%.7f        %.7f        %.9f          %.7f     %.7f"%(p,a,dec,left,right))
    close(clock(.75),[1,5/16])
    close(float(1-common(1)),21/32)
    close(f(T,g)**2,1)
    print("Zero drive gives identical channels. A distinct-frequency average cannot be applied there.")
if __name__=="__main__":
    if not __debug__:raise RuntimeError("Enable assertions")
    check()
