"""Numerical examples of conditional residual bounds. No experimental data."""
import numpy as np
from math import sqrt

def adj(A):
    return A.conj().T

def trace(A):
    return np.trace(A).real/len(A)

def close(a,b):
    np.testing.assert_allclose(a,b,atol=2e-10,rtol=2e-10)

def study(gates,q,m,n,c,err=0.,B=0.):
    def T(X):
        return sum(A@X@adj(A) for A in gates)/len(gates)
    def rev(X):
        return sum(adj(A)@X@A for A in gates)/len(gates)
    X = [np.eye(len(gates[0]))]
    for _ in range(n+q):
        X.append(T(X[-1]))
    G = np.zeros((q+1,q+1))
    for j in range(q+1):
        state=X[j]
        for i in range(q+1):
            G[i,j]=trace(state)
            close(G[i,j],trace(X[i]@X[j]))
            state=rev(state)
    a = np.zeros(q+1)
    a[0]=1.
    a[:-1]-=c
    a[1:]+=c
    sq=a@G@a
    R=sum(z*x for z,x in zip(a,X))
    close(sq,trace(R@R))
    r=sqrt(max(0.,sq+err*abs(a).sum()**2))
    A=max(0.,max(np.cumsum(c)-B*np.arange(1,q+1)))/(n-m)
    z=1+A-B
    assert z>0
    sm=trace(X[m])
    exact=trace(X[n])
    bound=((r+sqrt(r*r+4*z*A*sm))/(2*z))**2
    assert exact<=bound+2e-10
    return np.array([G[0,1],G[1,1],r*r,exact,bound])

def demo():
    I=np.eye(2)
    print('Model              s1        G11       r^2      s100     upper')
    # An irrelevant common phase keeps the scalar test exactly dyadic.
    for name,M,c,eps in [('scalar',I*(1+1j)/2,[2],0.),
                        ('scalar noisy',I*(1+1j)/2,[2],1.e-4),
                        ('projector',np.diag([1.,0.]),[1],0.)]:
        values=study([M],1,1,100,c,eps)
        if name=='scalar':
            close(values[-1],1/101)
        print(f'{name:14s}',*(f'{v:9.6f}' for v in values))
    # Exact transition example. Given drops d_n=d_{n+1}=1/5,
    # replacing the paid denominator n-m by n+i+1-m can fail.
    s=np.maximum(0,5-np.arange(8))
    m,n,i=1,3,1
    assert (s[n+i]-s[n+i+1])*(n+i+1-m)>s[m]-s[n]
    rng=np.random.default_rng(437)
    count=0
    for d in (2,3,4):
        for _ in range(36):
            gates=[]
            for _ in range(3):
                A=rng.normal(size=(d,d))+1j*rng.normal(size=(d,d))
                gates.append(A/np.linalg.norm(A,ord=2))
            for B in (0.,.15):
                study(gates,4,2,30,rng.normal(size=4),err=0.,B=B)
                count+=1
    print(count,'signed bounds and forward-reverse Gram tables passed.')

if __name__=='__main__':
    if not __debug__:
        raise RuntimeError('Enable assertions.')
    demo()
