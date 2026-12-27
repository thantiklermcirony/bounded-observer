"""Calibration with a large stay background. All data are synthetic."""
import numpy as np
from math import pi, sqrt, acos, log, ceil
from counts import walk, measurements, one, free

def affinity_loss(x,y):
    # 1 minus the Bernoulli Bhattacharyya coefficient, with no cancellation.
    return .5*( (sqrt(x)-sqrt(y))**2+(sqrt(1-x)-sqrt(1-y))**2 )

def odd(c,p,h,t,n):
    # h = p cos(chi)^2. Compute U(k)^t - (-U(k+pi))^t, without summing paths.
    z=np.exp(2j*np.pi*np.arange(n)/n)
    m=walk(c,p,acos(sqrt(h/p)))
    D=z[:,None,None]*m[1]+np.conj(z[:,None,None])*m[-1]
    X=np.linalg.matrix_power(D+m[0],t)
    Y=np.linalg.matrix_power(D-m[0],t)
    return np.sum(abs(X-Y)**2)/(8*n)

def reference(c):
    x=-2*c*c/(1+2*c*c+sqrt(1+4*c*c))
    return walk(0.,.5,-.5*acos(x))

def data(L):
    c=.6
    p=1/L
    V=reference(.6)
    raw=[]
    for h in (0.,1/L**2):
        U=walk(c,p,acos(sqrt(h/p)))
        a=measurements(U)[-1]
        b=one(U,V)
        d=odd(c,p,h,L,2*L+3)
        if L<=32:
            H=sum(v for x,v in free(U,L)[-1].items() if (x+L)%2)
            assert abs(H-d)<1e-12
        raw.append([a,b,d])
    return np.array(raw)

def limits(n=1024):
    k=np.arange(n)*2*pi/n
    return np.mean(np.sin(.8/np.sqrt(1-.36*np.sin(k)**2))**2)

if __name__=='__main__':
    print("L  solo n    pair n     long n   solo H*L^3   pair H*L^2  long H   long P0   long P1")
    print("n = ceiling(log(.05)/log(affinity)), a sufficient number for both errors <=.05")
    for L in [8,16,32,64,128,256,512,1024,2048,4096]:
        a,b=data(L)
        G=[affinity_loss(x,y) for x,y in zip(a,b)]
        N=[ceil(log(.05)/np.log1p(-z)) for z in G]
        print(f"{L:4d}",*N,*(f"{g:.8f}" for g in (G[0]*L**3,G[1]*L**2,G[2],a[-1],b[-1])))
        assert abs((b[0]-a[0])-4*(1-1/L)*.64/L**2)<1e-12
    print("Positive long-flight limit %.9f"%limits())
    assert abs(a[-1])<.001 and abs(b[-1]-limits())<.002
    assert abs(G[0]*L**3 - .64**2/.6**2)<.003
    # Slow convergence in L^-1/2 for the pair. Test the asymptotic constant
    # at much larger L directly, without simulating a long trial.
    Hinf=.64**2/(4*(1+2*.36+sqrt(1+4*.36)))
    L=2**26
    V=reference(.6)
    A,B=[one(walk(.6,1/L,acos(sqrt(x/L))),V) for x in (0.,1.)]
    large=affinity_loss(A,B)*L**2
    print("Short pair H*L^2 at 2^26 %.9f, limit %.9f"%(large,Hinf))
    assert abs(large-Hinf)<2e-5 and abs(large-Hinf)<abs(G[1]*4096**2-Hinf)

    from cost import paired
    print("Transition of the parity test for p=1/L. H = 1-affinity.")
    print("L      T=L^1/4 rescaled by L^3/T^4    T=sqrt(L) by L    T=L^3/4 by L^2/T^2")
    for L in (256,4096,65536,1048576):
        p=1/L
        row=[]
        for z in (.25,.5,.75):
            t=int(L**z)
            vals=[paired(.6,p,x,t) for x in [pi/2,acos(sqrt(p))]]
            d=affinity_loss(*vals)
            row.append(d*(L**3/t**4 if z<=.5 else L**2/t**2))
        print("%7d"%L,*(f"{v:.9f}" for v in row))
    s=.8
    limits3=[s**3/4,.5*(sqrt(s+1/(2*s))-sqrt(1/(2*s)))**2,s/2]
    print("Limits ",*(f"{v:.9f}" for v in limits3))
    assert np.max(abs(np.array(row)-limits3))<.045
